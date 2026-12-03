#!/usr/bin/env python3
"""Rebuild Episode 1 — Intro from the assets in this folder.

Outputs (out/):
  intro-episode-landscape.mp4 / -with-intro.mp4   (1280x720)
  intro-episode-portrait-native.mp4 / -with-intro.mp4  (720x1280)

Method (same as Episode 2): per beat, loop the beat's clip to the narration
length (narration slowed atempo 0.92, clip audio replaced). Portrait: the
landscape segment is composited as a card into the designed frame from
panels.py, with burned-in captions timed by word share.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402  (draws the portrait frames on import)
import overlays  # noqa: E402  (topic headers + supporting text, retrofit Nov 25, 2026)

OUT = os.path.join(HERE, "out")
SEG = os.path.join(OUT, "seg")
PSEG = os.path.join(OUT, "pseg")
for d in (OUT, SEG, PSEG):
    os.makedirs(d, exist_ok=True)
SHARED = os.path.abspath(os.path.join(HERE, "..", "..", "episode"))
ATEMPO = 0.92


def _loudnorm_stats(path):
    """Integrated loudness / true peak of a file, via loudnorm analysis."""
    out = subprocess.run(
        ["ffmpeg", "-i", path, "-af",
         "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
         "-f", "null", "-"], capture_output=True, text=True)
    err = out.stderr
    i = err.rfind('"input_i"')
    return json.loads(err[err.rfind("{", 0, i):err.index("}", i) + 1])


COMP = "acompressor=threshold=-18dB:ratio=2:attack=20:release=250"
# Gentle delivery compression ahead of loudnorm (owner note, Nov 27,
# 2026): integrated loudness was already matched at -16 LUFS, yet the
# level still wandered between beats -- the takes' delivery dynamics
# differ. A soft 2:1 squeeze above -18 dB evens them out; loudnorm
# after it sets the final level (no makeup gain here). The compressor
# is part of the measured chain too: we measure what we apply.


def loudnorm_fc(audio):
    """Loudness-normalizing filter fragment for one narration file
    (owner note, Nov 26, 2026: voices went up and down in loudness
    between beats). Target: -16 LUFS integrated, true peak <= -1.5 dBTP,
    so every beat of every episode sits at the same level. Three steps:
    (1) measure the narration (atempo applied) and run loudnorm with the
    measured values -- single-pass loudnorm undershoots ~1.5 LU here
    because the narration needs ~+10 LU of gain and its peaks hit the
    true-peak ceiling; (2) loudnorm's dynamic mode still lands ~1 LU
    low, so render that stage to a scratch AAC with the segment encode
    settings, measure the residual in the delivered domain (delivered
    true peaks sit ~3 dB under the ceiling, leaving room) and trim it
    with a fixed gain; (3) fall back to plainer forms if any probe
    cannot be parsed."""
    base = COMP + ",loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000"
    try:
        probe = subprocess.run(
            ["ffmpeg", "-i", audio, "-af",
             f"atempo={ATEMPO},{COMP},loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
             "-f", "null", "-"], capture_output=True, text=True)
        err = probe.stderr
        i = err.rfind('"input_i"')
        m = json.loads(err[err.rfind("{", 0, i):err.index("}", i) + 1])
        ln = ("loudnorm=I=-16:TP=-1.5:LRA=11"
              f":measured_I={m['input_i']}:measured_TP={m['input_tp']}"
              f":measured_LRA={m['input_lra']}"
              f":measured_thresh={m['input_thresh']}"
              f":offset={m['target_offset']}:linear=true")
        frag = COMP + "," + ln + ",aresample=48000"
        tmp = os.path.join(HERE, f".lnprobe-{os.getpid()}.m4a")
        try:
            subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-i", audio, "-af",
                 f"atempo={ATEMPO},{COMP},{ln},aresample=48000",
                 "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
                 tmp], check=True, capture_output=True)
            o = _loudnorm_stats(tmp)
            resid = -16.0 - float(o["input_i"])
            cap = -1.6 - float(o["input_tp"])
            corr = max(0.0, min(resid, cap))
            if corr >= 0.15:
                frag += f",volume={corr:+.2f}dB"
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
        return frag
    except Exception:
        return base

BEAT_CLIP = {1: 1, 2: 7, 3: 2, 4: 3, 5: 6, 6: 4, 7: 6}  # beat -> clips/beatN.mp4
# Scene-A filename overrides (beat -> clips/<name>.mp4). Beat 3: the old
# scene A (beat2.mp4, monitor wall + flipping desk calendar) was replaced
# Nov 27, 2026 — owner: the sequence is nice but a flipping calendar makes
# no sense under narration about decoding/encoding color. beat2-wall.mp4
# is the same monitor wall with no calendar: one landscape image on every
# screen, each in a different color grade. beat2.mp4 stays on disk unused.
BEAT_CLIP_FILE = {3: "beat2-wall"}


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


XFADE = 0.8  # seconds of crossfade covering every loop join


def loop_fc(clip, target, slowed=1.0):
    """filter_complex fragment producing [v]: input 0 (the clip) extended
    to at least `target` seconds with a crossfade at every loop join
    instead of a hard cut (owner note, Nov 26, 2026: a loop restart reads
    as a cut, especially when the segment ends soon after it). `slowed`
    pre-slows the clip (setpts factor) before looping."""
    L = dur(clip) * slowed
    pre = f"setpts={slowed}*PTS," if slowed != 1.0 else ""
    if target <= L + 0.05:
        return f"[0:v]{pre}fps=30[v]"
    n = 2
    while n * L - (n - 1) * XFADE < target:
        n += 1
    parts = [f"[0:v]{pre}fps=30,split={n}"
             + "".join(f"[s{i}]" for i in range(n))]
    cur, curlen = "[s0]", L
    for i in range(1, n):
        lbl = f"[x{i}]"
        parts.append(f"{cur}[s{i}]xfade=transition=fade:"
                     f"duration={XFADE}:offset={curlen - XFADE:.3f}{lbl}")
        cur, curlen = lbl, curlen + L - XFADE
    parts.append(f"{cur}setpts=PTS-STARTPTS[v]")
    return ";".join(parts)


def build_beat2(d_total):
    """Beat 2 is two scenes, not one looped clip (user note, Nov 25, 2026):
    the eye scene under the perception half of the narration, the red
    swatch wall under the hardware-store half. Assets are pre-cut:
    clips/beat7-eye.mp4 (beat7 0-4.2s), clips/beat7-swatch.mp4 (6.0s-end),
    audio-umbrella/beat2a.mp3 / beat2b.mp3 (beat2.mp3 split at the silence after
    "...same as my green?", raw 20.4s). Each scene is slowed 2x and looped
    ~2x instead of the full clip looping 4x."""
    parts = []
    for tag, scene, aud in (("a", "beat7-eye", "beat2a"), ("b", "beat7-swatch", "beat2b")):
        clip = os.path.join(HERE, "clips", scene + ".mp4")
        audio = os.path.join(HERE, "audio-umbrella", aud + ".mp3")
        d = dur(audio) / ATEMPO
        out = os.path.join(SEG, f"seg2{tag}.mp4")
        run(["ffmpeg", "-y", "-i", clip, "-i", audio,
             "-filter_complex",
             loop_fc(clip, d, slowed=2.0) + f";[1:a]atempo={ATEMPO},{loudnorm_fc(audio)}[a]",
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


BEAT_CLIP_B = {1: "beat1b", 3: "beat3b", 4: "beat4b", 5: "beat5b",
               6: "beat6b", 7: "beat7b"}  # beat -> second scene clip


def build_two_scene(beat, clip_a, clip_b, audio, d):
    """Two distinct scenes under one continuous narration (user note,
    Nov 26, 2026: the same sequence looping over and over is annoying).
    First half of the beat shows clip A, second half clip B, so each
    sequence loops roughly half as much as a single stretched clip."""
    half = d / 2
    vids = []
    for tag, src, t in (("a", clip_a, half), ("b", clip_b, d - half)):
        out = os.path.join(SEG, f"seg{beat}{tag}.mp4")
        run(["ffmpeg", "-y", "-i", src,
             "-filter_complex", loop_fc(src, t),
             "-map", "[v]", "-t", f"{t:.3f}", "-an",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30", out])
        vids.append(out)
    lst = os.path.join(SEG, f"seg{beat}join.txt")
    with open(lst, "w") as f:
        for v in vids:
            f.write(f"file '{v}'\n")
    vtrack = os.path.join(SEG, f"seg{beat}v.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         "-c", "copy", vtrack])
    run(["ffmpeg", "-y", "-i", vtrack, "-i", audio,
         "-filter_complex", f"[1:a]atempo={ATEMPO},{loudnorm_fc(audio)}[a]",
         "-map", "0:v", "-map", "[a]", "-t", f"{d:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(SEG, f"seg{beat}.mp4")])
    print(f"beat{beat} two-scene segment done", d)


seg_durs = {}
for beat in range(1, 8):
    clip = os.path.join(HERE, "clips",
                        BEAT_CLIP_FILE.get(beat, f"beat{BEAT_CLIP[beat]}") + ".mp4")
    if beat == 2:
        # audio-umbrella has no beat2.mp3 — beat 2 is beat2a + beat2b only.
        d = (dur(os.path.join(HERE, "audio-umbrella", "beat2a.mp3"))
             + dur(os.path.join(HERE, "audio-umbrella", "beat2b.mp3"))) / ATEMPO
        seg_durs[beat] = d
        build_beat2(d)
        panels.write_ass(beat - 1, d)
        continue
    audio = os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")
    d = dur(audio) / ATEMPO
    seg_durs[beat] = d
    if beat in BEAT_CLIP_B:
        build_two_scene(beat, clip,
                        os.path.join(HERE, "clips", BEAT_CLIP_B[beat] + ".mp4"),
                        audio, d)
        panels.write_ass(beat - 1, d)
        continue
    run(["ffmpeg", "-y", "-i", clip, "-i", audio,
         "-filter_complex", loop_fc(clip, d) + f";[1:a]atempo={ATEMPO},{loudnorm_fc(audio)}[a]",
         "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}",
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
    # Portrait design (revised Nov 25, 2026): NO persistent panel. The clip
    # fills the frame — blurred, darkened fill behind, full-width clip
    # centred — with burned-in captions; overlays.py adds the episode /
    # topic titles briefly at the beat start and brief support chips.
    ass = os.path.join(HERE, "panels", f"beat{beat}.ass").replace(":", "\\:")
    # Caption font (Inter SemiBold) is bundled in build-tools/fonts/ so
    # libass renders identical captions on the VM and the Mac — point
    # the subtitles filter at it explicitly (Nov 27, 2026 caption pilot).
    fontsdir = os.path.abspath(os.path.join(
        HERE, "..", "..", "build-tools", "fonts")).replace(":", "\\:")
    run(["ffmpeg", "-y", "-i",
         os.path.join(SEG, f"seg{beat}.mp4"),
         "-filter_complex",
         "[0:v]split[a][b];"
         "[a]scale=720:1280:force_original_aspect_ratio=increase,"
         "crop=720:1280,gblur=sigma=20,eq=brightness=-0.14[bg];"
         "[b]scale=720:405[fg];[bg][fg]overlay=0:437[v1];"
         f"[v1]subtitles='{ass}':fontsdir='{fontsdir}'[v]",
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



# ---------- episode title card (2.5s, silent, stereo 48k) ----------
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
EP_LABEL = ""  # no episode numbering in the episode itself (owner, Nov 26, 2026)
EP_TITLE = "Colors are complicated"
COVER = os.path.join(HERE, "..", "..", "cover-page-image.png")
FB_T = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf"))
FR_T = ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf"))


def _fit(draw, text, size, maxw):
    while size > 30:
        f = ImageFont.truetype(FB_T, size)
        if draw.textlength(text, font=f) <= maxw:
            return f
        size -= 4
    return ImageFont.truetype(FB_T, size)


def _title_base(W, H):
    cov = Image.open(COVER).convert("RGB")
    sc = max(W / cov.width, H / cov.height)
    cov = cov.resize((round(cov.width * sc), round(cov.height * sc)))
    x = (cov.width - W) // 2; y = (cov.height - H) // 2
    cov = cov.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(7))
    cov = ImageEnhance.Brightness(cov).enhance(0.38)
    return cov


def _title_frame(W, H, k, n):
    im = _title_base(W, H)
    dr = ImageDraw.Draw(im)
    cx = W // 2
    f_series = ImageFont.truetype(FB_T, 25 if W > 800 else 19)
    f_ep = ImageFont.truetype(FR_T, 23 if W > 800 else 18)
    series = "CHAOS"
    tw = dr.textlength(series, font=f_series)
    dr.text((cx - tw / 2, H * 0.36), series, font=f_series, fill=(255, 128, 0))
    tw = dr.textlength(EP_LABEL, font=f_ep)
    dr.text((cx - tw / 2, H * 0.36 + 60), EP_LABEL, font=f_ep, fill=(190, 190, 200))
    maxw = W - 110
    words = EP_TITLE.split()
    lines, cur = [], ""
    f_title = _fit(dr, EP_TITLE, 84 if W > 800 else 58, maxw)
    if dr.textlength(EP_TITLE, font=f_title) > maxw:
        for w_ in words:
            t = (cur + " " + w_).strip()
            if dr.textlength(t, font=f_title) <= maxw:
                cur = t
            else:
                lines.append(cur); cur = w_
        lines.append(cur)
    else:
        lines = [EP_TITLE]
    y = H * 0.36 + 116
    for ln in lines:
        tw = dr.textlength(ln, font=f_title)
        dr.text((cx - tw / 2, y), ln, font=f_title, fill=(245, 245, 245))
        y += f_title.size + 12
    dr.rectangle([cx - 60, y + 8, cx + 60, y + 12], fill=(255, 128, 0))
    fade = min(1.0, k / 15, (n - 1 - k) / 15)
    return ImageEnhance.Brightness(im).enhance(max(0.0, fade))


def make_title(W, H, out):
    n = 120
    fd = os.path.join(HERE, "title_frames_" + ("landscape" if W > H else "portrait"))
    os.makedirs(fd, exist_ok=True)
    for k in range(n):
        _title_frame(W, H, k, n).save(os.path.join(fd, f"{k:03d}.png"))
    run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i",
         os.path.join(fd, "%03d.png"),
         "-ss", "6", "-i", os.path.abspath(os.path.join(HERE, "..", "..", "episode", "dub-intro-melodica.wav")), "-t", "4",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", "-af", "afade=t=out:st=3.2:d=0.8", "-shortest", out])
    print("title done", out, f"{dur(out):.2f}s")


# retired (merged intro card): make_title(1280, 720, os.path.join(HERE, "title-landscape.mp4"))
# retired (merged intro card): make_title(720, 1280, os.path.join(HERE, "title-portrait.mp4"))


def join(parts, out):
    lst = os.path.join(OUT, "join.txt")
    with open(lst, "w") as f:
        for p in parts:
            f.write(f"file '{p}'\\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
    print("joined", out, f"{dur(out):.2f}s")



def with_sting(src, sting, dst):
    lst = os.path.join(OUT, "wi.txt")
    with open(lst, "w") as f:
        f.write(f"file '{sting}'\nfile '{src}'\n")
    sting48 = sting.replace(".mp4", "-48k.mp4")
    if not os.path.exists(sting48):
        run(["ffmpeg", "-y", "-i", sting, "-c:v", "copy", "-c:a", "aac",
             "-b:a", "160k", "-ar", "48000", sting48])
    title = os.path.join(HERE, "title-portrait.mp4" if "portrait" in sting else "title-landscape.mp4")
    with open(lst, "w") as f:
        f.write(f"file '{sting48}'\nfile '{title}'\nfile '{src}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         "-c", "copy", dst])
    print("with-intro done", dst, dur(dst))


def with_sting_outro(src, sting, outro, dst):
    sting48 = sting.replace(".mp4", "-48k.mp4")
    outro48 = outro.replace(".mp4", "-48k.mp4")
    lst = os.path.join(OUT, "wio.txt")
    with open(lst, "w") as f:
        title = os.path.join(HERE, "title-portrait.mp4" if "portrait" in sting else "title-landscape.mp4")
        f.write(f"file '{sting48}'\nfile '{title}'\nfile '{src}'\nfile '{outro48}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         "-c", "copy", dst])
    print("with-intro-outro done", dst, dur(dst))


print("UMBRELLA PLAINS DONE")
