#!/usr/bin/env python3
"""Finish Episode 15 build after an interrupted build.py run (Nov 25, 2026).

Verified checkpoint when this was written: headers done, all 7 landscape
segments done, plain landscape concatenated (179.12 s), portrait segments
1-6 done. This script does ONLY the remaining steps, using the same
commands as build.py: pseg7, portrait concat, title cards, sting joins.
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402
OUT = os.path.join(HERE, "out"); SEG = os.path.join(OUT, "seg"); PSEG = os.path.join(OUT, "pseg")
SHARED = os.path.abspath(os.path.join(HERE, "..", "..", "episode"))
HDR_DIR = os.path.join(HERE, "headers")

def run(cmd): subprocess.run(cmd, check=True, capture_output=True)
def dur(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", p], capture_output=True, text=True)
    return float(json.loads(o.stdout)["format"]["duration"])

# seg durations from existing landscape segs
seg_durs = {b: dur(os.path.join(SEG, f"seg{b}.mp4")) for b in range(1, 8)}
print("seg_durs", {k: round(v, 2) for k, v in seg_durs.items()})

# --- pseg7 only ---
beat = 7
pclip = os.path.join(HERE, "clips", "portrait", f"beat{beat}.mp4")
ass = os.path.join(HERE, "panels", f"beat{beat}.ass").replace(":", "\\:")
if not os.path.exists(ass):
    panels.write_ass(beat - 1, seg_durs[beat])
hdr = os.path.join(HDR_DIR, f"header-portrait-beat{beat}.png")
run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", pclip,
     "-i", os.path.join(SEG, f"seg{beat}.mp4"),
     "-loop", "1", "-framerate", "30", "-i", hdr,
     "-filter_complex",
     "[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st=2.6:d=0.3:alpha=1[hdr];"
     f"[0:v][hdr]overlay=0:0[v1];[v1]subtitles='{ass}'[v]",
     "-map", "[v]", "-map", "1:a", "-t", f"{seg_durs[beat]:.3f}",
     "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30",
     "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
     os.path.join(PSEG, f"pseg{beat}.mp4")])
print("pseg7 done")

with open(os.path.join(OUT, "pconcat.txt"), "w") as f:
    for b in range(1, 8):
        f.write(f"file '{PSEG}/pseg{b}.mp4'\n")
port = os.path.join(OUT, "ep15-optics-lenses-episode-portrait-native.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(OUT, "pconcat.txt"), "-c", "copy", port])
print("portrait done", dur(port))
land = os.path.join(OUT, "ep15-optics-lenses-episode-landscape.mp4")
print("landscape", dur(land))

# --- title cards (copied from build.py) ---
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance  # noqa: E402
EP_LABEL = "EPISODE 9"; EP_TITLE = "Optic and Lenses"
COVER = os.path.join(HERE, "..", "..", "cover-page-image.png")
FB_T = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf"))
FR_T = ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf"))

def _fit(draw, text, size, maxw):
    while size > 30:
        f = ImageFont.truetype(FB_T, size)
        if draw.textlength(text, font=f) <= maxw: return f
        size -= 4
    return ImageFont.truetype(FB_T, size)

def _title_base(W, H):
    cov = Image.open(COVER).convert("RGB")
    sc = max(W / cov.width, H / cov.height)
    cov = cov.resize((round(cov.width * sc), round(cov.height * sc)))
    x = (cov.width - W) // 2; y = (cov.height - H) // 2
    return cov.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(7))

def _title_frame(W, H, k, n):
    im = ImageEnhance.Brightness(_title_base(W, H)).enhance(0.38)
    dr = ImageDraw.Draw(im); cx = W // 2
    f_series = ImageFont.truetype(FB_T, 25 if W > 800 else 19)
    f_ep = ImageFont.truetype(FR_T, 23 if W > 800 else 18)
    series = "CHAOS"
    tw = dr.textlength(series, font=f_series); dr.text((cx - tw / 2, H * 0.36), series, font=f_series, fill=(255, 128, 0))
    tw = dr.textlength(EP_LABEL, font=f_ep); dr.text((cx - tw / 2, H * 0.36 + 44), EP_LABEL, font=f_ep, fill=(190, 190, 200))
    maxw = W - 110; f_title = _fit(dr, EP_TITLE, 84 if W > 800 else 58, maxw)
    lines = [EP_TITLE] if dr.textlength(EP_TITLE, font=f_title) <= maxw else []
    if not lines:
        cur = ""
        for w_ in EP_TITLE.split():
            t = (cur + " " + w_).strip()
            if dr.textlength(t, font=f_title) <= maxw: cur = t
            else: lines.append(cur); cur = w_
        lines.append(cur)
    y = H * 0.36 + 96
    for ln in lines:
        tw = dr.textlength(ln, font=f_title); dr.text((cx - tw / 2, y), ln, font=f_title, fill=(245, 245, 245)); y += f_title.size + 12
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
         "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", "-shortest", out])
    print("title done", out, f"{dur(out):.2f}s")

make_title(1280, 720, os.path.join(HERE, "title-landscape.mp4"))
make_title(720, 1280, os.path.join(HERE, "title-portrait.mp4"))

def ensure48(p):
    p48 = p.replace(".mp4", "-48k.mp4")
    if not os.path.exists(p48):
        run(["ffmpeg", "-y", "-i", p, "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", p48])
    return p48

def with_sting(src, sting, dst):
    sting48 = ensure48(sting)
    title = os.path.join(HERE, "title-portrait.mp4" if "portrait" in sting else "title-landscape.mp4")
    lst = os.path.join(OUT, "wi.txt")
    with open(lst, "w") as f: f.write(f"file '{sting48}'\nfile '{title}'\nfile '{src}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", dst])
    print("with-intro done", dst, dur(dst))

def with_sting_outro(src, sting, outro, dst):
    sting48 = ensure48(sting); outro48 = ensure48(outro)
    title = os.path.join(HERE, "title-portrait.mp4" if "portrait" in sting else "title-landscape.mp4")
    lst = os.path.join(OUT, "wio.txt")
    with open(lst, "w") as f: f.write(f"file '{sting48}'\nfile '{title}'\nfile '{src}'\nfile '{outro48}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", dst])
    print("with-intro-outro done", dst, dur(dst))

with_sting(land, os.path.join(SHARED, "series-intro-sting.mp4"), os.path.join(OUT, "ep15-optics-lenses-episode-landscape-with-intro.mp4"))
with_sting(port, os.path.join(SHARED, "series-intro-sting-portrait.mp4"), os.path.join(OUT, "ep15-optics-lenses-episode-portrait-native-with-intro.mp4"))
with_sting_outro(land, os.path.join(SHARED, "series-intro-sting.mp4"), os.path.join(SHARED, "series-outro-sting.mp4"), os.path.join(OUT, "ep15-optics-lenses-episode-landscape-with-intro-outro.mp4"))
with_sting_outro(port, os.path.join(SHARED, "series-intro-sting-portrait.mp4"), os.path.join(SHARED, "series-outro-sting-portrait.mp4"), os.path.join(OUT, "ep15-optics-lenses-episode-portrait-native-with-intro-outro.mp4"))
print("ALL FINISH DONE")
