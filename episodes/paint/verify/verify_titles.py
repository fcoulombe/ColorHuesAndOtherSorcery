#!/usr/bin/env python3
"""Verification harness for the Ep17 timed-title fix (Nov 27, 2026).

Builds ONLY beat 6 (landscape + portrait) into verify/titles/ using the
same command structure as build_umbrella.py, then grabs frames at each
new title moment. NOT a full-episode encode. Difference from the
production build, by design: narration audio uses plain atempo
(loudnorm does not affect video frames or timing).
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import panels  # noqa: E402

VDIR = os.path.join(HERE, "verify", "titles")
os.makedirs(VDIR, exist_ok=True)
HDR_DIR = os.path.join(HERE, "headers")
os.makedirs(HDR_DIR, exist_ok=True)
ATEMPO = 0.92
BEAT = 6


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


XFADE = 0.8


def loop_fc(clip, target, slowed=1.0, out="v"):
    L = dur(clip) * slowed
    pre = f"setpts={slowed}*PTS," if slowed != 1.0 else ""
    if target <= L + 0.05:
        return f"[0:v]{pre}fps=30[{out}]"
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
    parts.append(f"{cur}setpts=PTS-STARTPTS[{out}]")
    return ";".join(parts)


from PIL import Image as _Image, ImageDraw as _ImageDraw, ImageFont as _ImageFont  # noqa: E402

_FB = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf"))


def make_header(W, H, text, out):
    im = _Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = _ImageDraw.Draw(im)
    fs = 40 if W > H else 34
    f = _ImageFont.truetype(_FB, fs)
    while dr.textlength(text, font=f) > W - 150 and f.size > 20:
        f = _ImageFont.truetype(_FB, f.size - 2)
    tw = dr.textlength(text, font=f)
    bw = min(tw + 110, W - 70)
    bh = 104 if W > H else 100
    x0 = (W - bw) / 2
    y0 = 26 if W > H else 64
    dr.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 16, fill=(10, 10, 14, 195))
    dr.text(((W - tw) / 2, y0 + 16), text, font=f, fill=(245, 245, 245, 255))
    dr.rectangle([W / 2 - 46, y0 + bh - 22, W / 2 + 46, y0 + bh - 17],
                 fill=(255, 128, 0, 255))
    im.save(out)


# headers exactly as the patched build renders them
for i, htxt in enumerate(panels.TITLES, 1):
    make_header(1280, 720, htxt, os.path.join(HDR_DIR, f"header-landscape-beat{i}.png"))
    make_header(720, 1280, htxt, os.path.join(HDR_DIR, f"header-portrait-beat{i}.png"))
for _beat, _text, _a, _e in panels.TIMED_TITLES:
    _slug = panels.title_slug(_text)
    make_header(1280, 720, _text, os.path.join(HDR_DIR, f"header-landscape-beat{_beat}-{_slug}.png"))
    make_header(720, 1280, _text, os.path.join(HDR_DIR, f"header-portrait-beat{_beat}-{_slug}.png"))
print("headers rendered")

clip = os.path.join(HERE, "clips", f"beat{BEAT}.mp4")
audio = os.path.join(HERE, "audio-umbrella", f"beat{BEAT}.mp3")
d = dur(audio) / ATEMPO
pngs, tfc, vlabel = panels.title_fc("[lv]", BEAT, d, HDR_DIR, "landscape")
args = ["ffmpeg", "-y", "-i", clip, "-i", audio]
for png in pngs:
    args += ["-loop", "1", "-framerate", "30", "-i", png]
args += ["-filter_complex", loop_fc(clip, d, out="lv")
         + f";[1:a]atempo={ATEMPO},aresample=48000[a];" + tfc,
         "-map", vlabel, "-map", "[a]", "-t", f"{d:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(VDIR, f"seg{BEAT}.mp4")]
run(args)
panels.write_ass(BEAT - 1, d)
print(f"landscape seg{BEAT} done", f"{dur(os.path.join(VDIR, f'seg{BEAT}.mp4')):.3f}",
      "expected", f"{d:.3f}")

ass = os.path.join(HERE, "panels", f"beat{BEAT}.ass").replace(":", "\\:")
pngs, tfc, vlabel = panels.title_fc("[v1]", BEAT, d, HDR_DIR, "portrait",
                                    first_input=1)
args = ["ffmpeg", "-y", "-i", os.path.join(VDIR, f"seg{BEAT}.mp4")]
for png in pngs:
    args += ["-loop", "1", "-framerate", "30", "-i", png]
args += ["-filter_complex",
         "[0:v]split[a][b];"
         "[a]scale=720:1280:force_original_aspect_ratio=increase,"
         "crop=720:1280,gblur=sigma=20,eq=brightness=-0.14[bg];"
         "[b]scale=720:405[fg];[bg][fg]overlay=0:437[v1];"
         + tfc + f";{vlabel}subtitles='{ass}'[v]",
         "-map", "[v]", "-map", "0:a", "-t", f"{d:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(VDIR, f"pseg{BEAT}.mp4")]
run(args)
print(f"portrait pseg{BEAT} done", f"{dur(os.path.join(VDIR, f'pseg{BEAT}.mp4')):.3f}")

GRABS = [
    ("seg6.mp4", 10.77, "b6-before-magenta"), ("seg6.mp4", 13.17, "b6-magenta"),
    ("seg6.mp4", 21.82, "b6-yellow"), ("seg6.mp4", 28.18, "b6-black"),
    ("seg6.mp4", 30.58, "b6-after-black"),
    ("pseg6.mp4", 13.17, "port-b6-magenta"), ("pseg6.mp4", 21.82, "port-b6-yellow"),
    ("pseg6.mp4", 28.18, "port-b6-black"),
]
for fn, t, label in GRABS:
    out = os.path.join(VDIR, f"grab-{label}.png")
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i",
         os.path.join(VDIR, fn), "-frames:v", "1", out])
    print("grab", label, f"@{t}s")
print("VERIFY SEGMENTS DONE")
