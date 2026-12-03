#!/usr/bin/env python3
"""Chapter 6 sky demonstration — bit-depth step-down on a PHOTO + a
GRADIENT RAMP, every named depth held on its spoken word (Nov 28, 2026).

Owner feedback on the previous versions: the old generated clip dwelt on
1-bit imagery, and the first programmatic version (synthetic sky only)
stepped by word share with a minimum hold that pushed 6/5/4 late — and on
a full-range sky the 8 -> 7 -> 6 changes barely register. This rebuild:

* ONE real landscape photograph with a large smooth sky (assets/
  sunset-senkaku.jpg — "Sunset Senkaku" by soica2001, Wikimedia Commons,
  public domain) across the top of the frame, and a clean synthetic
  sunset GRADIENT RAMP beneath it. Both are quantized with the exact
  same per-channel rounding, so the ramp (perfectly smooth, so every
  step is unmistakable) and the photo (posterization creeping into a
  real sky) degrade together.
* Steps land EXACTLY on the spoken numbers, measured from the narration
  audio by ASR word timestamps (faster-whisper small.en, Nov 28, 2026;
  segment time = raw audio time / ATEMPO):
      "8" at 1.65   "7" at 8.83   "6" at 10.13   "5" at 11.15   "4" at 12.20
  Holds: 8 bits 8.8 s, 7 bits 1.30 s, 6 bits 1.02 s, 5 bits 1.04 s,
  4 bits from 12.20 s to the end (21.2 s) — the 4-bit end state also
  covers "That is banding, or posterization" and the whole recap, per
  the owner's direction to cut the 1-bit footage and cover its time
  with the demo instead. No state below 4 bits is ever shown.
* A readout (top-right, same chip style as the overlays) names the
  current depth at every step: "8 bits · 256 levels" ... "4 bits · 16
  levels".

Output: clips/ch6.mp4 (1280x720, 30 fps, video only), exactly the ch6
segment length (raw narration duration / ATEMPO, as build_umbrella.py
computes it), so the build's loop helper passes it through unlooped.
Portrait inherits it from the landscape segment, like every Ep2 chapter.
"""
import json
import os
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1280, 720
FPS = 30
ATEMPO = 0.92
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BG = (9, 9, 13)
MUT = (190, 190, 200)
ACC = (255, 128, 0)

PHOTO = os.path.join(HERE, "assets", "sunset-senkaku.jpg")
PHOTO_CROP_Y = (55, 465)          # source rows: sky + sun + a sea sliver
PHOTO_BOX = (0, 0, 1280, 478)     # where the photo sits in the frame
RAMP_BOX = (36, 512, 1244, 592)   # gradient ramp under the photo

STEPS = [8, 7, 6, 5, 4]
# Segment-second onset of each depth AFTER the first, ASR-measured on the
# spoken number word (see docstring). 8 bits holds from 0.
STEP_ONSETS = {7: 8.826, 6: 10.130, 5: 11.152, 4: 12.196}

# Sunset ramp stops (position, RGB) — the same family as the old sky.
RAMP_STOPS = [(0.00, (46, 34, 92)), (0.35, (120, 52, 120)),
              (0.62, (206, 84, 66)), (0.85, (240, 138, 54)),
              (1.00, (250, 196, 96))]


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def quantize(master, bits):
    """Exact per-channel rounding to 2**bits levels (float 0..255 in/out
    as uint8)."""
    levels = 2 ** bits
    q = np.round(master / 255.0 * (levels - 1)) / (levels - 1) * 255.0
    return np.clip(q, 0, 255).astype(np.uint8)


def photo_master():
    im = Image.open(PHOTO).convert("RGB")
    im = im.crop((0, PHOTO_CROP_Y[0], im.width, PHOTO_CROP_Y[1]))
    im = im.resize((PHOTO_BOX[2] - PHOTO_BOX[0], PHOTO_BOX[3] - PHOTO_BOX[1]),
                   Image.LANCZOS)
    return np.asarray(im).astype(np.float64)


def ramp_master():
    w = RAMP_BOX[2] - RAMP_BOX[0]
    h = RAMP_BOX[3] - RAMP_BOX[1]
    x = np.linspace(0.0, 1.0, w)
    img = np.zeros((h, w, 3))
    for c in range(3):
        img[:, :, c] = np.interp(x, [s[0] for s in RAMP_STOPS],
                                 [s[1][c] for s in RAMP_STOPS])[None, :]
    return img


def frame(photo, ramp, bits):
    im = Image.new("RGB", (W, H), BG)
    im.paste(Image.fromarray(quantize(photo, bits)), (PHOTO_BOX[0], PHOTO_BOX[1]))
    im.paste(Image.fromarray(quantize(ramp, bits)), (RAMP_BOX[0], RAMP_BOX[1]))
    dr = ImageDraw.Draw(im, "RGBA")
    dr.text((RAMP_BOX[0], 484), "Gradient", font=ImageFont.truetype(FR, 24),
            fill=MUT)
    label = f"{bits} bits \u00b7 {2 ** bits} levels"
    f = ImageFont.truetype(FB, 30)
    tw = dr.textlength(label, font=f)
    x1 = W - 36
    x0 = x1 - tw - 36
    dr.rounded_rectangle([x0, 24, x1, 80], 10, fill=(10, 10, 14, 178))
    dr.rectangle([x0, 24, x0 + 6, 80], fill=ACC + (255,))
    dr.text((x0 + 20, 37), label, font=f, fill=(245, 245, 245, 255))
    return im


def main():
    total = dur(os.path.join(HERE, "audio-umbrella", "ch6.mp3")) / ATEMPO
    bounds = [0.0] + [STEP_ONSETS[b] for b in STEPS[1:]] + [total]
    print(f"segment {total:.3f}s; step bounds:",
          {b: round(bounds[i], 3) for i, b in enumerate(STEPS)})
    photo, ramp = photo_master(), ramp_master()
    tmp = os.path.join(HERE, ".ch6demo")
    os.makedirs(tmp, exist_ok=True)
    inputs, filters = [], []
    for i, bits in enumerate(STEPS):
        p = os.path.join(tmp, f"step{bits}.png")
        frame(photo, ramp, bits).save(p)
        d = bounds[i + 1] - bounds[i]
        inputs += ["-loop", "1", "-t", f"{d:.3f}", "-i", p]
        filters.append(f"[{i}:v]fps={FPS},format=yuv420p[v{i}]")
    fc = ";".join(filters) + ";" + "".join(f"[v{i}]" for i in range(len(STEPS))) \
        + f"concat=n={len(STEPS)}:v=1:a=0[v]"
    out = os.path.join(HERE, "clips", "ch6.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs,
                    "-filter_complex", fc, "-map", "[v]",
                    "-c:v", "libx264", "-crf", "16",
                    "-pix_fmt", "yuv420p", "-r", str(FPS),
                    out], check=True)
    print("wrote", out, f"{dur(out):.3f}s")
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)


if __name__ == "__main__":
    main()
