#!/usr/bin/env python3
"""AUDITION build — Episode 1 re-voiced with a British female narrator.

Same pipeline as build.py (identical clips, panels, headers, title cards
and sting/outro joins), with ONLY the narration source swapped:
audio-british/ instead of audio/ (voice avocado_v2:vd2_r8_rep5k_2840_v068_28k_g5k,
picked by the user Nov 26, 2026; the delivered series voice is Helio,
avocado_v2:MAI_03). Outputs land in out-british/ so the delivered Helio
version in out/ is untouched. Also regenerates the English subtitle track
(out-british/intro.en.srt) against the new segment durations, word-share
method like the delivered subtitles. The other 6 languages are NOT
re-timed here — that only happens if the voice is approved series-wide.

Run: python3 build_audition.py
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402  (draws the portrait frames on import)
import overlays  # noqa: E402  (topic headers + supporting text)

AUD = os.path.join(HERE, "audio-british")
OUT = os.path.join(HERE, "out-british")
SEG = os.path.join(OUT, "seg")
PSEG = os.path.join(OUT, "pseg")
ASSDIR = os.path.join(OUT, "ass")
for d in (OUT, SEG, PSEG, ASSDIR):
    os.makedirs(d, exist_ok=True)
SHARED = os.path.abspath(os.path.join(HERE, "..", "..", "episode"))
ATEMPO = 0.92
BEAT_CLIP = {1: 1, 2: 7, 3: 2, 4: 3, 5: 6, 6: 4, 7: 6}  # beat -> clips/beatN.mp4

# Caption .ass files for the audition go to out-british/ass/, NOT panels/,
# so the delivered build's caption files are not overwritten.
panels.PANELS = ASSDIR


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def build_beat2():
    """Two-scene beat 2, identical to build.py's build_beat2() but reading
    narration from audio-british/."""
    parts = []
    for tag, scene, aud in (("a", "beat7-eye", "beat2a"), ("b", "beat7-swatch", "beat2b")):
        clip = os.path.join(HERE, "clips", scene + ".mp4")
        audio = os.path.join(AUD, aud + ".mp3")
        d = dur(audio) / ATEMPO
        out = os.path.join(SEG, f"seg2{tag}.mp4")
        run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", clip, "-i", audio,
             "-filter_complex",
             f"[0:v]setpts=2.0*PTS,fps=30[v];[1:a]atempo={ATEMPO}[a]",
             "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
             "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", out])
        parts.append(out)
    lst = os.path.join(SEG, "seg2join.txt")
    with open(lst, "w") as f:
        for pt in parts:
            f.write(f"file '{pt}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
         os.path.join(SEG, "seg2.mp4")])
    print("beat2 two-scene segment done", dur(os.path.join(SEG, "seg2.mp4")))


seg_durs = {}
for beat in range(1, 8):
    clip = os.path.join(HERE, "clips", f"beat{BEAT_CLIP[beat]}.mp4")
    if beat == 2:
        d = (dur(os.path.join(AUD, "beat2a.mp3"))
             + dur(os.path.join(AUD, "beat2b.mp3"))) / ATEMPO
        seg_durs[beat] = d
        build_beat2()
        panels.write_ass(beat - 1, d)
        continue
    audio = os.path.join(AUD, f"beat{beat}.mp3")
    d = dur(audio) / ATEMPO
    seg_durs[beat] = d
    run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", clip, "-i", audio,
         "-filter_complex", f"[1:a]atempo={ATEMPO}[a]",
         "-map", "0:v", "-map", "[a]", "-t", f"{d:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(SEG, f"seg{beat}.mp4")])
    panels.write_ass(beat - 1, d)
print("landscape segments done")

for beat in range(1, 8):
    overlays.apply_land(os.path.join(SEG, f"seg{beat}.mp4"),
                        os.path.join(SEG, f"seg{beat}r.mp4"), beat - 1)
print("landscape overlays done")

with open(os.path.join(OUT, "concat.txt"), "w") as f:
    for beat in range(1, 8):
        f.write(f"file '{SEG}/seg{beat}r.mp4'\n")
land = os.path.join(OUT, "intro-episode-landscape.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
     os.path.join(OUT, "concat.txt"), "-c", "copy", land])
print("landscape done", dur(land))

for beat in range(1, 8):
    # Portrait design identical to build.py: clip fills the frame (blurred
    # fill behind), burned-in captions from the audition .ass files.
    ass = os.path.join(ASSDIR, f"beat{beat}.ass").replace(":", "\\:")
    run(["ffmpeg", "-y", "-i",
         os.path.join(SEG, f"seg{beat}.mp4"),
         "-filter_complex",
         "[0:v]split[a][b];"
         "[a]scale=720:1280:force_original_aspect_ratio=increase,"
         "crop=720:1280,gblur=sigma=20,eq=brightness=-0.14[bg];"
         "[b]scale=720:405[fg];[bg][fg]overlay=0:437[v1];"
         f"[v1]subtitles='{ass}'[v]",
         "-map", "[v]", "-map", "0:a", "-t", f"{seg_durs[beat]:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(PSEG, f"pseg{beat}.mp4")])
print("portrait segments done")

for beat in range(1, 8):
    overlays.apply_port(os.path.join(PSEG, f"pseg{beat}.mp4"),
                        os.path.join(PSEG, f"pseg{beat}r.mp4"), beat - 1)
print("portrait header overlays done")

with open(os.path.join(OUT, "pconcat.txt"), "w") as f:
    for beat in range(1, 8):
        f.write(f"file '{PSEG}/pseg{beat}r.mp4'\n")
port = os.path.join(OUT, "intro-episode-portrait-native.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
     os.path.join(OUT, "pconcat.txt"), "-c", "copy", port])
print("portrait done", dur(port))

# Title cards: reuse the episode's existing title-landscape.mp4 /
# title-portrait.mp4 (build.py regenerates these deterministically from
# the cover; reusing them changes nothing in the joined output).
TITLE_L = os.path.join(HERE, "title-landscape.mp4")
TITLE_P = os.path.join(HERE, "title-portrait.mp4")


def with_sting_outro(src, sting, outro, title, dst):
    """Join sting + title + episode + outro.

    NOTE: build.py joins with the concat demuxer + stream copy, which
    worked with the sting encodes current at delivery time. The shared
    -48k sting files have since been re-encoded at 24 fps (timebase
    1/12288) vs the episodes' 30 fps (1/15360), and stream-copy concat
    across that mismatch inflates the video stream's timestamps
    (~+54 s of phantom duration; audio stays correct). This audition
    therefore joins with the concat FILTER and a re-encode, normalizing
    fps/sample-rate — output timing is exact. (The filter's aresample
    makes the -48k sting variants unnecessary here; the original sting /
    outro files are used.)

    The four parts are first snapshotted into out-british/joinparts/:
    the shared sting/outro are series-level assets that can be replaced
    independently (e.g. the Nov 26, 2026 CHAOS rebrand rewrote them
    mid-build, which corrupted a join read). A join must run against
    one consistent set of parts.
    """
    parts_dir = os.path.join(OUT, "joinparts")
    os.makedirs(parts_dir, exist_ok=True)
    tag = "port" if "portrait" in dst else "land"
    snap = []
    for i, p in enumerate((sting, title, src, outro)):
        q = os.path.join(parts_dir, f"{tag}{i}.mp4")
        run(["ffmpeg", "-y", "-v", "error", "-i", p, "-c", "copy", q])
        snap.append(q)
    fc = ("[0:v]fps=30,format=yuv420p[v0];[1:v]fps=30,format=yuv420p[v1];"
          "[2:v]fps=30,format=yuv420p[v2];[3:v]fps=30,format=yuv420p[v3];"
          "[0:a]aresample=48000[a0];[1:a]aresample=48000[a1];"
          "[2:a]aresample=48000[a2];[3:a]aresample=48000[a3];"
          "[v0][a0][v1][a1][v2][a2][v3][a3]concat=n=4:v=1:a=1[v][a]")
    run(["ffmpeg", "-y", "-i", snap[0], "-i", snap[1], "-i", snap[2], "-i", snap[3],
         "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", dst])
    print("with-intro-outro done", dst, dur(dst))


with_sting_outro(land, os.path.join(SHARED, "series-intro-sting.mp4"),
                 os.path.join(SHARED, "series-outro-sting.mp4"), TITLE_L,
                 os.path.join(OUT, "intro-episode-landscape-with-intro-outro.mp4"))
with_sting_outro(port, os.path.join(SHARED, "series-intro-sting-portrait.mp4"),
                 os.path.join(SHARED, "series-outro-sting-portrait.mp4"), TITLE_P,
                 os.path.join(OUT, "intro-episode-portrait-native-with-intro-outro.mp4"))
print("JOINS DONE")


# ---------- English subtitles for the audition (word-share, per pipeline) ----------
def srt_time(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


def sentences(text):
    # Split on terminal punctuation, allowing a closing quote before the
    # space ('...right?" That is...') — otherwise beat 1's first two
    # sentences merge into one cue.
    parts = [p.strip() for p in re.split(r"(?<=[.?!])[\"']?\s+", text.strip())]
    parts = [p for p in parts if p]
    # Merge a tiny opening fragment (e.g. '"sRGB.') into the next sentence,
    # matching the delivered English track's cue structure.
    if len(parts) > 1 and len(parts[0].split()) <= 2:
        parts[1] = parts[0] + " " + parts[1]
        parts = parts[1:]
    return [p.strip('"') for p in parts]


measured = [dur(os.path.join(SEG, f"seg{b}r.mp4")) for b in range(1, 8)]
cues, t0 = [], 0.0
for idx, text in enumerate(panels.DISPLAY):
    sents = sentences(text)
    total_words = sum(len(s.split()) for s in sents)
    t = t0
    for s in sents:
        d = measured[idx] * len(s.split()) / total_words
        cues.append((t, t + d, s))
        t += d
    t0 += measured[idx]
srt_path = os.path.join(OUT, "intro.en.srt")
with open(srt_path, "w") as f:
    for i, (a, b, s) in enumerate(cues, 1):
        f.write(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{s}\n\n")
print("SRT done", srt_path, len(cues), "cues, ends", f"{cues[-1][1]:.2f}s")
print("AUDITION BUILD ALL DONE")
