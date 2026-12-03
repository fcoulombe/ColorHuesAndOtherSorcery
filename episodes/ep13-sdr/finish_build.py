#!/usr/bin/env python3
"""Resume helper: build.py was killed by a service restart (SIGTERM) while
encoding portrait segment 4 (Nov 26, 2026). Landscape + portrait segs 1-3
were complete and verified on disk. This script performs ONLY the
remaining steps of build.py, with identical parameters: pseg4 -> portrait
concat -> title cards -> sting/outro joins. build.py remains the
from-scratch entry point."""
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SEG = os.path.join(OUT, "seg")
PSEG = os.path.join(OUT, "pseg")
SHARED = os.path.abspath(os.path.join(HERE, "..", "..", "episode"))


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


seg_durs = {b: dur(os.path.join(SEG, f"seg{b}.mp4")) for b in range(1, 5)}
beat = 4
ass = os.path.join(HERE, "panels", f"beat{beat}.ass").replace(":", "\\:")
hdr = os.path.join(HERE, "headers", f"header-portrait-beat{beat}.png")
run(["ffmpeg", "-y", "-i", os.path.join(SEG, f"seg{beat}.mp4"),
     "-loop", "1", "-framerate", "30", "-i", hdr,
     "-filter_complex",
     "[0:v]split[a][b];"
     "[a]scale=720:1280:force_original_aspect_ratio=increase,"
     "crop=720:1280,gblur=sigma=20,eq=brightness=-0.14[bg];"
     "[b]scale=720:405[fg];[bg][fg]overlay=0:437[v0];"
     "[1:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,"
     "fade=t=out:st=2.6:d=0.3:alpha=1[hdr];[v0][hdr]overlay=0:0[v1];"
     f"[v1]subtitles='{ass}'[v]",
     "-map", "[v]", "-map", "0:a", "-t", f"{seg_durs[beat]:.3f}",
     "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
     "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
     os.path.join(PSEG, f"pseg{beat}.mp4")])
print("pseg4 done", dur(os.path.join(PSEG, "pseg4.mp4")))

with open(os.path.join(OUT, "pconcat.txt"), "w") as f:
    for b in range(1, 5):
        f.write(f"file '{PSEG}/pseg{b}.mp4'\n")
port = os.path.join(OUT, "ep13-sdr-episode-portrait-native.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
     os.path.join(OUT, "pconcat.txt"), "-c", "copy", port])
print("portrait done", dur(port))
land = os.path.join(OUT, "ep13-sdr-episode-landscape.mp4")

# ---------- title cards (same code as build.py) ----------
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance  # noqa: E402
EP_LABEL = "EPISODE 13"
EP_TITLE = "What is SDR?"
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
    x = (cov.width - W) // 2
    y = (cov.height - H) // 2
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
    dr.text((cx - tw / 2, H * 0.36 + 44), EP_LABEL, font=f_ep, fill=(190, 190, 200))
    maxw = W - 110
    f_title = _fit(dr, EP_TITLE, 84 if W > 800 else 58, maxw)
    lines = [EP_TITLE]
    y = H * 0.36 + 96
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
    run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i",
         os.path.join(fd, "%03d.png"),
         "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "2.5",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", "-shortest", out])
    print("title done", out, f"{dur(out):.2f}s")


make_title(1280, 720, os.path.join(HERE, "title-landscape.mp4"))
make_title(720, 1280, os.path.join(HERE, "title-portrait.mp4"))


def _ensure48(p):
    p48 = p.replace(".mp4", "-48k.mp4")
    if not os.path.exists(p48):
        run(["ffmpeg", "-y", "-i", p, "-c:v", "copy", "-c:a", "aac",
             "-b:a", "160k", "-ar", "48000", p48])
    return p48


def with_sting(src, sting, dst):
    sting48 = _ensure48(sting)
    title = os.path.join(HERE, "title-portrait.mp4" if "portrait" in sting
                         else "title-landscape.mp4")
    lst = os.path.join(OUT, "wi.txt")
    with open(lst, "w") as f:
        f.write(f"file '{sting48}'\nfile '{title}'\nfile '{src}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         "-c", "copy", dst])
    print("with-intro done", dst, dur(dst))


def with_sting_outro(src, sting, outro, dst):
    sting48 = _ensure48(sting)
    outro48 = _ensure48(outro)
    title = os.path.join(HERE, "title-portrait.mp4" if "portrait" in sting
                         else "title-landscape.mp4")
    lst = os.path.join(OUT, "wio.txt")
    with open(lst, "w") as f:
        f.write(f"file '{sting48}'\nfile '{title}'\nfile '{src}'\nfile '{outro48}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         "-c", "copy", dst])
    print("with-intro-outro done", dst, dur(dst))


with_sting(land, os.path.join(SHARED, "series-intro-sting.mp4"),
           os.path.join(OUT, "ep13-sdr-episode-landscape-with-intro.mp4"))
with_sting(port, os.path.join(SHARED, "series-intro-sting-portrait.mp4"),
           os.path.join(OUT, "ep13-sdr-episode-portrait-native-with-intro.mp4"))
with_sting_outro(land, os.path.join(SHARED, "series-intro-sting.mp4"),
                 os.path.join(SHARED, "series-outro-sting.mp4"),
                 os.path.join(OUT, "ep13-sdr-episode-landscape-with-intro-outro.mp4"))
with_sting_outro(port, os.path.join(SHARED, "series-intro-sting-portrait.mp4"),
                 os.path.join(SHARED, "series-outro-sting-portrait.mp4"),
                 os.path.join(OUT, "ep13-sdr-episode-portrait-native-with-intro-outro.mp4"))
print("ALL DONE")
