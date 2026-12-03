#!/usr/bin/env python3
"""Chapter 5 quantization visual — the sampling curve (Nov 28, 2026).

Replaces the generated clip (backed up as clips/ch5-gen.bak.mp4) whose
baked-in panels were wrong and garbled ("1 bits / 4 levels", pseudo-text
sidebar) and which dwelt on 1-bit imagery for the whole chapter while
the narration talks about the staircase. This is a programmatic graph
that animates with the narration:

* Top: a sunset gradient band — the whole signal. A bracket marks one
  thin VALUE slice of it (0.40–0.52), with connector lines fanning out
  to the graph below: the slice, magnified. (A full-range 8-bit
  staircase is 256 steps — drawn truthfully it hugs the curve and its
  steps are sub-pixel; the magnified slice is the standard textbook
  device that lets the SAME true quantization be seen: ~31 real steps
  at 8 bits, 2 at 4 bits.)
* The smooth curve draws in over "The real world is continuous..."
  (0.3–3.6 s). The staircase snaps onto it, drawing left to right over
  "Quantization forces that smooth change onto a staircase"
  (9.6–10.9 s). Three sample points then show values rounding to the
  nearest step (14.2 / 15.3 / 16.4 s) over "Every in-between color is
  rounded to the nearest allowed step". A readout chip ("8 bits · 256
  levels") appears on "Bit depth is the size of that staircase"
  (18.2 s), and on "Fewer bits, coarser steps" (23.54 s) the staircase,
  the band and the readout all drop to 4 bits / 16 levels together.
* Event times are ASR-measured from the narration audio
  (faster-whisper small.en, Nov 28, 2026; segment time = raw / 0.92):
  "staircase" sentence starts 9.46, "rounded" sentence 13.65,
  "Bit depth is the size" 18.20, "Fewer" 23.54.

Output: clips/ch5.mp4 (1280x720, 30 fps, video only), exactly the ch5
segment length (raw narration duration / ATEMPO), so build_umbrella.py
passes it through unlooped. Portrait inherits it from the landscape
segment, like every Ep2 chapter.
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
INK = (240, 240, 245)
MUT = (190, 190, 200)
ACC = (255, 128, 0)
LINE = (70, 70, 85)
CURVE = (255, 220, 90)
GUIDE = (140, 240, 255)

GX0, GX1 = 90, 1190            # graph / band horizontal extent
BAND_Y0, BAND_Y1 = 150, 214    # sunset band
GY0, GY1 = 258, 590            # graph plot area (GY1 = x-axis)
WIN_LO, WIN_HI = 0.40, 0.52    # the magnified value slice
AX_LO, AX_HI = 0.38, 0.54      # graph value axis (padded)

T_CURVE = (0.3, 3.6)           # smooth curve draw-in
T_STAIR = (9.6, 10.9)          # staircase draw-in
T_GUIDES = (14.2, 15.3, 16.4)  # rounding sample points
GUIDES_OFF = (20.3, 21.0)      # guides fade out
T_READOUT = 18.2               # readout chip appears (8 bits)
T_COARSE = 23.543              # "Fewer" — everything drops to 4 bits

PALETTE = [(0.00, (24, 20, 64)), (0.30, (80, 44, 128)),
           (0.55, (168, 58, 110)), (0.75, (228, 92, 58)),
           (0.90, (246, 150, 52)), (1.00, (252, 198, 94))]


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def signal(u):
    """The continuous sunset signal: smoothstep S-curve, 0.08 -> 0.92."""
    return 0.08 + 0.84 * (u * u * (3 - 2 * u))


def qval(v, bits):
    lv = 2 ** bits - 1
    return np.round(v * lv) / lv


def quantize(master, bits):
    levels = 2 ** bits
    q = np.round(master / 255.0 * (levels - 1)) / (levels - 1) * 255.0
    return np.clip(q, 0, 255).astype(np.uint8)


def palette(v):
    return tuple(float(np.interp(v, [s[0] for s in PALETTE],
                                 [s[1][c] for s in PALETTE]))
                 for c in range(3))


def gy(v):
    return GY1 - (v - AX_LO) / (AX_HI - AX_LO) * (GY1 - GY0)


# Slice bounds in u: where the signal crosses the window edges.
_us = np.linspace(0, 1, 20001)
_vs = signal(_us)
U_LO = float(_us[np.argmax(_vs >= WIN_LO)])
U_HI = float(_us[np.argmax(_vs >= WIN_HI)])


def u_of_gx(gx):
    return U_LO + (gx - GX0) / (GX1 - GX0) * (U_HI - U_LO)


def band_image(bits):
    w = GX1 - GX0
    cols = np.array([palette(signal(x / (w - 1))) for x in range(w)])
    img = np.tile(cols[None, :, :], (BAND_Y1 - BAND_Y0, 1, 1))
    return Image.fromarray(quantize(img, bits))


def static_base(bits):
    """Everything that does not move: band, bracket, connectors, axes,
    ticks, captions."""
    im = Image.new("RGB", (W, H), BG)
    im.paste(band_image(bits), (GX0, BAND_Y0))
    dr = ImageDraw.Draw(im)
    bx0 = GX0 + U_LO * (GX1 - GX0)
    bx1 = GX0 + U_HI * (GX1 - GX0)
    dr.rectangle([bx0, BAND_Y0 - 4, bx1, BAND_Y1 + 4], outline=INK, width=2)
    dr.line([bx0, BAND_Y1 + 4, GX0, GY0], fill=(120, 120, 135), width=2)
    dr.line([bx1, BAND_Y1 + 4, GX1, GY0], fill=(120, 120, 135), width=2)
    dr.text((GX0 + 14, BAND_Y0 + 20), "The whole sunset",
            font=ImageFont.truetype(FB, 22), fill=(245, 245, 245))
    for v in (0.40, 0.46, 0.52):
        y = gy(v)
        dr.line([GX0, y, GX1, y], fill=(35, 35, 45), width=1)
        dr.line([GX0 - 8, y, GX0, y], fill=LINE, width=2)
        lab = f"{v:.2f}"
        f = ImageFont.truetype(FR, 22)
        dr.text((GX0 - 16 - dr.textlength(lab, font=f), y - 11), lab,
                font=f, fill=MUT)
    dr.line([GX0, GY0, GX0, GY1], fill=LINE, width=2)
    dr.line([GX0, GY1, GX1, GY1], fill=LINE, width=2)
    dr.text((GX0 + 14, GY0 + 12), "One slice, magnified",
            font=ImageFont.truetype(FR, 22), fill=MUT)
    return im


def readout(im, bits):
    dr = ImageDraw.Draw(im, "RGBA")
    label = f"{bits} bits \u00b7 {2 ** bits} levels"
    f = ImageFont.truetype(FB, 30)
    tw = dr.textlength(label, font=f)
    x1 = W - 36
    x0 = x1 - tw - 36
    dr.rounded_rectangle([x0, 24, x1, 80], 10, fill=(10, 10, 14, 178))
    dr.rectangle([x0, 24, x0 + 6, 80], fill=ACC + (255,))
    dr.text((x0 + 20, 37), label, font=f, fill=(245, 245, 245, 255))


def main():
    total = dur(os.path.join(HERE, "audio-umbrella", "ch5.mp3")) / ATEMPO
    nframes = int(round(total * FPS))
    print(f"segment {total:.3f}s -> {nframes} frames")
    bases = {8: static_base(8), 4: static_base(4)}
    # Pre-drawn geometry.
    curve_pts = []
    for gx in range(GX0, GX1 + 1, 2):
        curve_pts.append((gx, gy(signal(u_of_gx(gx)))))
    stair_pts = {}
    for bits in (8, 4):
        stair_pts[bits] = [(gx, gy(qval(signal(u_of_gx(gx)), bits)))
                           for gx in range(GX0, GX1 + 1)]
    guides = []
    for frac in (0.30, 0.52, 0.74):
        gx = GX0 + frac * (GX1 - GX0)
        v = signal(u_of_gx(gx))
        ys = gy(qval(v, 8))
        # The tread this value rounds to: the contiguous run of the
        # 8-bit staircase at the same height — lit up when the guide
        # lands, so the eye sees WHICH step the value rounds to.
        run = [p[0] for p in stair_pts[8] if abs(p[1] - ys) < 0.6]
        guides.append((gx, gy(v), ys, min(run), max(run)))

    out = os.path.join(HERE, "clips", "ch5.mp4")
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
         "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p",
         "-r", str(FPS), out], stdin=subprocess.PIPE)
    for k in range(nframes):
        t = k / FPS
        bits = 4 if t >= T_COARSE else 8
        im = bases[bits].copy()
        dr = ImageDraw.Draw(im)
        # Staircase (draws in left-to-right), under the curve.
        q = min(1.0, max(0.0, (t - T_STAIR[0]) / (T_STAIR[1] - T_STAIR[0])))
        if q > 0:
            lim = GX0 + q * (GX1 - GX0)
            pts = [p for p in stair_pts[bits] if p[0] <= lim]
            if len(pts) > 1:
                dr.line(pts, fill=(255, 255, 255), width=3)
        # Smooth curve (draws in at the start).
        p = min(1.0, max(0.0, (t - T_CURVE[0]) / (T_CURVE[1] - T_CURVE[0])))
        if p > 0:
            lim = GX0 + p * (GX1 - GX0)
            pts = [pt for pt in curve_pts if pt[0] <= lim]
            if len(pts) > 1:
                dr.line(pts, fill=CURVE, width=3)
        # Rounding guides (fade out before "More bits").
        fade = 1.0
        if t > GUIDES_OFF[0]:
            fade = max(0.0, 1.0 - (t - GUIDES_OFF[0])
                       / (GUIDES_OFF[1] - GUIDES_OFF[0]))
        if fade > 0:
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            for (gx, yc, ys, tx0, tx1), t0 in zip(guides, T_GUIDES):
                if t < t0:
                    continue
                r = min(1.0, (t - t0) / 0.3)
                ymid = yc + (ys - yc) * r
                od.line([gx, yc, gx, ymid], fill=GUIDE + (255,), width=2)
                od.ellipse([gx - 5, yc - 5, gx + 5, yc + 5],
                           fill=GUIDE + (255,))
                if r >= 1.0:
                    od.line([tx0, ys, tx1, ys], fill=GUIDE + (255,), width=5)
                    od.ellipse([gx - 5, ys - 5, gx + 5, ys + 5],
                               fill=GUIDE + (255,))
            if fade < 1.0:
                a = ov.getchannel("A").point(lambda a: int(a * fade))
                ov.putalpha(a)
            im.paste(Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB"),
                     (0, 0))
        if t >= T_READOUT:
            readout(im, bits)
        proc.stdin.write(im.tobytes())
    proc.stdin.close()
    proc.wait()
    print("wrote", out, f"{dur(out):.3f}s")


if __name__ == "__main__":
    main()
