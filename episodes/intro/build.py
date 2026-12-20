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
BEAT_CLIP = {1: 1, 2: 7, 3: 2, 4: 3, 5: 6, 6: 4, 7: 6}  # beat -> clips/beatN.mp4


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def build_beat2(d_total):
    """Beat 2 is two scenes, not one looped clip (user note, Nov 25, 2026):
    the eye scene under the perception half of the narration, the red
    swatch wall under the hardware-store half. Assets are pre-cut:
    clips/beat7-eye.mp4 (beat7 0-4.2s), clips/beat7-swatch.mp4 (6.0s-end),
    audio/beat2a.mp3 / beat2b.mp3 (beat2.mp3 split at the silence after
    "...same as my green?", raw 20.4s). Each scene is slowed 2x and looped
    ~2x instead of the full clip looping 4x."""
    parts = []
    for tag, scene, aud in (("a", "beat7-eye", "beat2a"), ("b", "beat7-swatch", "beat2b")):
        clip = os.path.join(HERE, "clips", scene + ".mp4")
        audio = os.path.join(HERE, "audio", aud + ".mp3")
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
    audio = os.path.join(HERE, "audio", f"beat{beat}.mp3")
    d = dur(audio) / ATEMPO
    seg_durs[beat] = d
    if beat == 2:
        build_beat2(d)
        panels.write_ass(beat - 1, d)
        continue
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
    # Portrait design (revised Nov 25, 2026): NO persistent panel. The clip
    # fills the frame — blurred, darkened fill behind, full-width clip
    # centred — with burned-in captions; overlays.py adds the episode /
    # topic titles briefly at the beat start and brief support chips.
    ass = os.path.join(HERE, "panels", f"beat{beat}.ass").replace(":", "\\:")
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



# ---------- episode title card (2.5s, silent, stereo 48k) ----------
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
EP_LABEL = ""  # no episode numbering in the episode itself (owner, Nov 26, 2026)
EP_TITLE = "Colors are complicated"
COVER = os.path.join(HERE, "..", "..", "cover-page-image.png")
FB_T = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR_T = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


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
    n = 75
    fd = os.path.join(HERE, "title_frames_" + ("landscape" if W > H else "portrait"))
    os.makedirs(fd, exist_ok=True)
    for k in range(n):
        _title_frame(W, H, k, n).save(os.path.join(fd, f"{k:03d}.png"))
    run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i", os.path.join(fd, "%03d.png"),
         "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "2.5",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", "-shortest", out])
    print("title done", out, f"{dur(out):.2f}s")


make_title(1280, 720, os.path.join(HERE, "title-landscape.mp4"))
make_title(720, 1280, os.path.join(HERE, "title-portrait.mp4"))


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


with_sting(land, os.path.join(SHARED, "series-intro-sting.mp4"),
           os.path.join(OUT, "intro-episode-landscape-with-intro.mp4"))
with_sting(port, os.path.join(SHARED, "series-intro-sting-portrait.mp4"),
           os.path.join(OUT, "intro-episode-portrait-native-with-intro.mp4"))
print("ALL DONE")

with_sting_outro(land, os.path.join(SHARED, "series-intro-sting.mp4"),
                 os.path.join(SHARED, "series-outro-sting.mp4"),
                 os.path.join(OUT, "intro-episode-landscape-with-intro-outro.mp4"))
with_sting_outro(port, os.path.join(SHARED, "series-intro-sting-portrait.mp4"),
                 os.path.join(SHARED, "series-outro-sting-portrait.mp4"),
                 os.path.join(OUT, "intro-episode-portrait-native-with-intro-outro.mp4"))
print("OUTRO VERSIONS DONE")
