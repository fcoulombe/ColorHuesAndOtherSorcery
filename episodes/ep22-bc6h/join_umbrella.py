#!/usr/bin/env python3
"""Join step for the Umbrella cut of this episode (CHAOS branding).

Opening is ONE merged intro card (intro-card.mp4 / intro-card-portrait.mp4
in this folder): the series sting with the episode title on the same
screen, 10 s, dub master playing throughout. There is no separate title
card anymore.

Closing is this episode's outro card (outro-card-landscape.mp4 /
outro-card-portrait.mp4 in this folder): the shared series outro
hue-rotated to the episode's golden-angle colour by
build-tools/make_outro_cards.py — the closing mirror of the intro
card's per-episode hue. When no outro card exists, the join falls
back to the shared series outro in ../../episode/. Outputs are
always named with this folder's slug so every
episode's files carry the epN prefix:

  out/<slug>-episode-landscape-with-intro.mp4            card + plain
  out/<slug>-episode-landscape-with-intro-outro.mp4      card + plain + outro
  out/<slug>-episode-portrait-native-with-intro.mp4
  out/<slug>-episode-portrait-native-with-intro-outro.mp4

Plain cuts are discovered by glob (build scripts name them by topic or
by slug); joined outputs always use the slug. All parts are 30 fps /
stereo 48 kHz AAC. The with-intro join is a stream-copy concat; the
with-intro-outro join re-encodes, because the ending is built in the
join (owner note, Nov 27, 2026): the plain's last frame freezes for
HOLD seconds of silence, then dissolves into the outro over XFADE_END
seconds — no more hard cut into the outro screen.

Subtitles: after joining, the episode's 8 SRT files (subtitles/*.<lang>.srt,
timed against the PLAIN cut) are embedded into both joined outputs as
mov_text tracks, shifted by the intro card's duration so they line up
with the joined timeline. English is first and flagged default; every
track carries its ISO 639-2 language tag. Video and audio are stream
copied (no re-encode). If no SRTs exist yet, the join still succeeds
and the outputs simply carry no subtitle tracks.
"""
import glob
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = os.path.basename(HERE)
OUT = os.path.join(HERE, "out")
SHARED = os.path.abspath(os.path.join(HERE, "..", "..", "episode"))

# (filename suffix, ISO 639-2 tag, display title) — English first = default.
LANGS = [("en", "eng", "English"),
         ("es", "spa", "Spanish"),
         ("fr", "fra", "French"),
         ("it", "ita", "Italian"),
         ("pa", "pan", "Punjabi"),
         ("pt-br", "por", "Portuguese (Brazil)"),
         ("pt-pt", "por", "Portuguese (Portugal)"),
         ("zh", "zho", "Chinese")]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-1500:])
        raise SystemExit(f"command failed: {' '.join(cmd[:4])} ...")


def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", p],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def dur_v(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                        "-show_entries", "stream=duration", "-of", "csv=p=0", p],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def dur_a(p):
    # The duration checks must read the AUDIO STREAM's own duration.
    # The container format duration (dur()) follows the video and is
    # blind to a collapsed audio timeline — that blind spot shipped
    # Ep4's broken with-intro-outro on Nov 28, 2026 (video 199.6 s,
    # audio stream 174.2 s, check passed).
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0",
                        "-show_entries", "stream=duration", "-of", "csv=p=0", p],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def find_plain(portrait):
    suffix = "-portrait-native.mp4" if portrait else "-landscape.mp4"
    hits = [p for p in sorted(glob.glob(os.path.join(OUT, "*" + suffix)))
            if "with-intro" not in os.path.basename(p)]
    if len(hits) != 1:
        raise SystemExit(f"expected exactly 1 plain cut ending {suffix}, "
                         f"found: {[os.path.basename(h) for h in hits]}")
    return hits[0]


# Duration-check tolerance (both checks below): the v/a check guards
# against a collapsed audio timeline (Ep4 shipped ~25 s short,
# Nov 28, 2026) - a seconds-scale failure. 0.30 s keeps ~100x margin
# under that while absorbing cross-version ffmpeg rounding (Mac
# ffmpeg-full AAC priming ~0.04 s + one xfade frame ~0.03 s; Ep18's
# portrait outro join measured 0.162 s on the Mac vs 0.091 s on the
# VM, Dec 2, 2026, and tripped the old 0.15 s limit on a good file).
def join(parts, dst):
    lst = os.path.join(OUT, ".join.txt")
    with open(lst, "w") as f:
        for p in parts:
            f.write(f"file '{p}'\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", lst, "-c", "copy", dst])
    os.remove(lst)
    dv, da = dur_v(dst), dur_a(dst)
    ok = abs(dv - da) < 0.30
    print(f"{os.path.basename(dst)}: video {dv:.2f}s audio {da:.2f}s "
          f"{'OK' if ok else 'MISMATCH'}")
    if not ok:
        raise SystemExit("duration mismatch: " + dst)


HOLD = 1.0        # s of frozen final frame (+ silence) before the outro
XFADE_END = 0.8   # s crossfade into the outro (series loop-join duration)


def join_with_outro(card, plain, outro, dst):
    """card + plain + outro with a proper ending (owner note, Nov 27,
    2026: the final beat hard-cut to the outro screen — "not only should
    it cross fade but we might need a pause before switching to make it
    a proper end"). The plain's last frame freezes for HOLD seconds
    (audio padded with matching silence), then dissolves into the outro
    over XFADE_END seconds. The freeze is extended by XFADE_END so the
    dissolve's outgoing side is still the frozen frame; the net
    duration grows by exactly HOLD (the fade overlaps the join, it
    does not add time). The outro is silent and the hold is silent, so
    the audio crossfade is silence into silence and the episode body's
    loudness is untouched. A re-encode (xfade cannot stream-copy);
    encode settings match the segment builds.

    The aresample=async=1 on every audio input is load-bearing: the
    plains were assembled by stream-copy segment concat, which left
    small timestamp gaps in their audio (Ep1's plain decodes to
    188.82 s of samples against a 189.12 s timestamped duration —
    ~0.30 s of gaps accumulating at the segment joins). A plain
    decode -> filter -> encode closes those gaps and the narration
    creeps up to ~0.3 s ahead of the picture by the last beat;
    async=1 pads the gaps back as silence and preserves the timeline
    the subtitles and burned captions were timed against."""
    # Normalise the plain first (Nov 28, 2026): the plains are
    # assembled by stream-copy segment concat, and some carry packet
    # timestamps that make the concat FILTER below silently drop the
    # card segment and squash the audio timeline (Ep4: video 199.6 s
    # with the audio's 213.7 s of samples stamped into a 174.2 s
    # span — clicks/pops at ~39 s in timestamp-honouring players).
    # A decode -> re-encode of the video (audio stream-copied)
    # rewrites the timestamps cleanly and the graph then behaves;
    # setpts and remux shortcuts do NOT fix it (both tested). crf 12
    # keeps this pass visually transparent next to the join's own
    # encode.
    norm = dst + ".norm.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", plain,
         "-map", "0:v:0", "-map", "0:a:0",
         "-vf", "fps=30,format=yuv420p",
         "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p",
         "-c:a", "copy", norm])
    cd, pd = dur(card), dur(norm)
    freeze = HOLD + XFADE_END
    offset = cd + pd + HOLD
    fc = (
        f"[0:v]fps=30,format=yuv420p,settb=AVTB[cv];"
        f"[1:v]fps=30,format=yuv420p,settb=AVTB,"
        f"tpad=stop_mode=clone:stop_duration={freeze:.3f}[pv];"
        f"[2:v]fps=30,format=yuv420p,settb=AVTB[ov];"
        f"[cv][pv]concat=n=2:v=1:a=0[body];"
        f"[body][ov]xfade=transition=fade:duration={XFADE_END}:"
        f"offset={offset:.3f}[v];"
        f"[0:a]aresample=48000:async=1[ca];"
        f"[1:a]aresample=48000:async=1,apad=pad_dur={freeze:.3f}[pa];"
        f"[2:a]aresample=48000:async=1[oa];"
        f"[ca][pa]concat=n=2:v=0:a=1[ba];"
        f"[ba][oa]acrossfade=d={XFADE_END}[a]"
    )
    run(["ffmpeg", "-y", "-v", "error", "-i", card, "-i", norm,
         "-i", outro, "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", dst])
    os.remove(norm)
    dv, da = dur_v(dst), dur_a(dst)
    ok = abs(dv - da) < 0.30
    print(f"{os.path.basename(dst)}: video {dv:.2f}s audio {da:.2f}s "
          f"{'OK' if ok else 'MISMATCH'}")
    if not ok:
        raise SystemExit("duration mismatch: " + dst)


TS = re.compile(r"^(\d{2}):(\d{2}):(\d{2}),(\d{3})\s+-->\s+"
                r"(\d{2}):(\d{2}):(\d{2}),(\d{3})(.*)$")


def shift_srt(src, dst, offset_s):
    off = int(round(offset_s * 1000))

    def fmt(h, m, s, ms):
        t = ((int(h) * 60 + int(m)) * 60 + int(s)) * 1000 + int(ms) + off
        hh, rem = divmod(t, 3600000)
        mm, rem = divmod(rem, 60000)
        ss, ms2 = divmod(rem, 1000)
        return f"{hh:02d}:{mm:02d}:{ss:02d},{ms2:03d}"

    with open(src, encoding="utf-8-sig") as f:
        lines = f.read().splitlines()
    out = []
    for ln in lines:
        m = TS.match(ln)
        if m:
            g = m.groups()
            out.append(f"{fmt(*g[:4])} --> {fmt(*g[4:8])}{g[8]}")
        else:
            out.append(ln)
    with open(dst, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


def embed_subs(dst, offset_s):
    """Mux the episode's SRTs into dst as mov_text tracks, shifted by
    offset_s (the intro card). No-op when subtitles/ has no SRTs."""
    found = []
    for suf, iso, title in LANGS:
        hits = sorted(glob.glob(os.path.join(
            HERE, "subtitles", f"*.{suf}.srt")))
        if hits:
            found.append((hits[0], iso, title))
    if not found:
        print(f"{os.path.basename(dst)}: no subtitles found, skipped")
        return
    tmpdir = os.path.join(OUT, ".subs-tmp")
    os.makedirs(tmpdir, exist_ok=True)
    shifted = []
    for i, (src, iso, title) in enumerate(found):
        sp = os.path.join(tmpdir, f"sub{i}.srt")
        shift_srt(src, sp, offset_s)
        shifted.append(sp)
    tmp = dst + ".subs.mp4"
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", dst]
    for sp in shifted:
        cmd += ["-i", sp]
    cmd += ["-map", "0"]
    for i in range(len(shifted)):
        cmd += ["-map", f"{i + 1}:0"]
    cmd += ["-c", "copy", "-c:s", "mov_text"]
    for i, (src, iso, title) in enumerate(found):
        cmd += [f"-metadata:s:s:{i}", f"language={iso}",
                f"-metadata:s:s:{i}", f"title={title}"]
    cmd += ["-disposition:s:0", "default", tmp]
    run(cmd)
    os.replace(tmp, dst)
    for sp in shifted:
        os.remove(sp)
    os.rmdir(tmpdir)
    print(f"{os.path.basename(dst)}: embedded {len(found)} subtitle "
          f"tracks ({', '.join(t for _, _, t in found)})")


def main():
    os.makedirs(OUT, exist_ok=True)
    for portrait in (False, True):
        plain = find_plain(portrait)
        card = os.path.join(HERE, "intro-card-portrait.mp4" if portrait
                            else "intro-card.mp4")
        if not os.path.exists(card):
            raise SystemExit("missing merged intro card: " + card)
        # Outro: prefer this episode's own outro card (the shared
        # outro hue-rotated to the episode's golden-angle colour,
        # build-tools/make_outro_cards.py); fall back to the shared
        # series outro when no local card exists.
        outro = os.path.join(HERE, "outro-card-portrait.mp4" if portrait
                             else "outro-card-landscape.mp4")
        if not os.path.exists(outro):
            outro = os.path.join(
                SHARED, "series-outro-sting-portrait-48k.mp4"
                if portrait else "series-outro-sting-48k.mp4")
        stem = os.path.join(OUT, f"{SLUG}-episode-" +
                            ("portrait-native" if portrait else "landscape"))
        offset = dur(card)
        wi = stem + "-with-intro.mp4"
        wio = stem + "-with-intro-outro.mp4"
        join([card, plain], wi)
        embed_subs(wi, offset)
        join_with_outro(card, plain, outro, wio)
        embed_subs(wio, offset)
    print("JOIN DONE", SLUG)
    return 0


if __name__ == "__main__":
    sys.exit(main())
