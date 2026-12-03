#!/usr/bin/env python3
"""Title cards + joins for Episode 13 — identical frames/params to
build.py's title code, except the deterministic blurred cover base is
computed ONCE per orientation instead of once per frame (build.py's
per-frame recompute was prohibitively slow on the shared CPU; output
pixels are identical). Then the same -48k stream-copy joins as build.py."""
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SHARED = os.path.abspath(os.path.join(HERE, "..", "..", "episode"))


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "json", path],
                       capture_output=True, text=True)
    return float(json.loads(o.stdout)["format"]["duration"])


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


def make_title(W, H, out):
    cov = Image.open(COVER).convert("RGB")
    sc = max(W / cov.width, H / cov.height)
    cov = cov.resize((round(cov.width * sc), round(cov.height * sc)))
    x = (cov.width - W) // 2
    y = (cov.height - H) // 2
    base = ImageEnhance.Brightness(
        cov.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(7))).enhance(0.38)
    n = 75
    fd = os.path.join(HERE, "title_frames_" + ("landscape" if W > H else "portrait"))
    os.makedirs(fd, exist_ok=True)
    for k in range(n):
        im = base.copy()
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
        f_title = _fit(dr, EP_TITLE, 84 if W > 800 else 58, maxw)
        y2 = H * 0.36 + 96
        tw = dr.textlength(EP_TITLE, font=f_title)
        dr.text((cx - tw / 2, y2), EP_TITLE, font=f_title, fill=(245, 245, 245))
        y2 += f_title.size + 12
        dr.rectangle([cx - 60, y2 + 8, cx + 60, y2 + 12], fill=(255, 128, 0))
        fade = min(1.0, k / 15, (n - 1 - k) / 15)
        ImageEnhance.Brightness(im).enhance(max(0.0, fade)).save(
            os.path.join(fd, f"{k:03d}.png"))
    run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i",
         os.path.join(fd, "%03d.png"),
         "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "2.5",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", "-shortest", out])
    print("title done", out, f"{dur(out):.2f}s", flush=True)


make_title(1280, 720, os.path.join(HERE, "title-landscape.mp4"))
make_title(720, 1280, os.path.join(HERE, "title-portrait.mp4"))

land = os.path.join(OUT, "ep13-sdr-episode-landscape.mp4")
port = os.path.join(OUT, "ep13-sdr-episode-portrait-native.mp4")


def _ensure48(p):
    p48 = p.replace(".mp4", "-48k.mp4")
    if not os.path.exists(p48):
        run(["ffmpeg", "-y", "-i", p, "-c:v", "copy", "-c:a", "aac",
             "-b:a", "160k", "-ar", "48000", p48])
    return p48


def join(parts, name, dst):
    lst = os.path.join(OUT, name)
    with open(lst, "w") as f:
        for p in parts:
            f.write(f"file '{p}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", dst])
    print("joined", dst, dur(dst), flush=True)


sl = _ensure48(os.path.join(SHARED, "series-intro-sting.mp4"))
sp = _ensure48(os.path.join(SHARED, "series-intro-sting-portrait.mp4"))
ol = _ensure48(os.path.join(SHARED, "series-outro-sting.mp4"))
op = _ensure48(os.path.join(SHARED, "series-outro-sting-portrait.mp4"))
tl = os.path.join(HERE, "title-landscape.mp4")
tp = os.path.join(HERE, "title-portrait.mp4")
join([sl, tl, land], "wi.txt", os.path.join(OUT, "ep13-sdr-episode-landscape-with-intro.mp4"))
join([sp, tp, port], "wip.txt", os.path.join(OUT, "ep13-sdr-episode-portrait-native-with-intro.mp4"))
join([sl, tl, land, ol], "wio.txt", os.path.join(OUT, "ep13-sdr-episode-landscape-with-intro-outro.mp4"))
join([sp, tp, port, op], "wiop.txt", os.path.join(OUT, "ep13-sdr-episode-portrait-native-with-intro-outro.mp4"))
print("ALL DONE", flush=True)
