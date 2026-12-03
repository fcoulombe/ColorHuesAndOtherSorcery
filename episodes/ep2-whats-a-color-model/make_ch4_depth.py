#!/usr/bin/env python3
"""Chapter 4 color-depth visual — the values table + the 24-bit
multiplication, built programmatically (Nov 28, 2026).

Replaces the generated clip (backed up as clips/ch4-gen.bak.mp4) whose
baked-in imagery was defective: the whole 10 s clip is dominated by
"1 bit — 2 values" LED panels (and loops ~3.4x across the chapter),
its mid-section garbles text ("8 bits — 256 values" with distorted
glyphs, a mashed "Total Colors = 8+8+8 256= 24-bit color"), and the
channel panels duplicate/mirror (two BLUE cards). Owner direction:
fix ch4 the same way ch5/ch6 were fixed, and give the 1-bit material
no footage of its own — it lives as one clean row of the table.

The visual follows the narration in two acts:

* Act 1 — how many values ONE component may take. A red component
  track starts smooth; on "In a computer" (2.20 s) a tick comb fades
  in under it — a limited set of allowed values. On "each component"
  (3.37 s) a marker starts SNAPPING between integer values, with a
  readout chip ("R = 128") naming each stop. On "That limit is the
  color depth" (7.24 s) the sentence lands under the track. Then the
  table from panels.py builds row by row, each row on its spoken
  number: "1 bit · 2 values · 0 – 1" at 9.54 s, "8 bits · 256 values
  · 0 – 255" at 14.28 s, "16 bits · 65,536 values · 0 – 65,535" at
  20.52 s — each with a density comb (2 dots / 64 ticks / 256 ticks)
  and an accent outline while its sentence is spoken.
* Act 2 — the compounding. On "Add all three components" (24.13 s)
  the scene crossfades to three channel cards (R / G / B, each
  "8 bits · 256 values") staggering in. The arithmetic then builds
  on the spoken words: "8 + 8 + 8" on "eight bits each" (26.11 s),
  completed to "8 + 8 + 8 = 24-bit color" on "24-bit" (28.00 s);
  "256 × 256 × 256" at 29.10 s, completed to "= 16,777,216" on
  "16.7" (30.24 s) while a mosaic of colour swatches fills in under
  it; "≈ 16.7 million possible colors" lands at 31.35 s.

Event times are ASR-measured from the narration audio
(faster-whisper small, word timestamps, Nov 28, 2026; segment time =
raw / ATEMPO) — the enumeration-timing standard from Context.md, NOT
word share: "One" 9.54, "Eight" 14.28, "16" 20.52, "Add" 24.13,
"eight" 26.11, "24-bit" 28.00, "16.7" 30.24.

Output: clips/ch4.mp4 (1280x720, 30 fps, video only), exactly the ch4
segment length (raw narration duration / ATEMPO), so build_umbrella.py
passes it through unlooped. Portrait inherits it from the landscape
segment, like every Ep2 chapter.
"""
import json
import os
import random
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
ACC_TXT = (255, 255, 255)  # in-episode text is white (owner, Nov 29, 2026: orange text removed); ACC stays for shapes only
LINE = (70, 70, 85)
CARD = (22, 22, 32)
RCOL, GCOL, BCOL = (235, 60, 50), (60, 200, 90), (70, 110, 240)

# --- ASR-measured event times (segment seconds) -----------------------
T_TICKS = 2.20        # "In a computer" — the allowed set appears
T_MARKER = 3.37       # "each component" — marker starts snapping
HOP_DT = 0.78
HOP_VALUES = [128, 0, 192, 64, 255, 32, 224, 96]
T_DEPTH = 7.24        # "That limit is the color depth"
T_ROW = {1: 9.54, 8: 14.28, 16: 20.52}   # "One" / "Eight" / "16"
T_XFADE = 24.13       # "Add all three components"
XFADE_D = 0.6
T_CARD = [24.13, 24.45, 24.77]           # R / G / B stagger
T_SUM1 = 26.11        # "eight bits each"
T_SUM2 = 28.00        # "24-bit"
T_PROD1 = 29.10       # just after "color,"
T_PROD2 = 30.24       # "16.7"
T_SUB = 31.35         # "million possible colors"

TRACK = (90, 196, 1190, 244)             # component gradient track
ROWS_Y = [336, 430, 524]
ROW_H = 78
CARDS = [(90, RCOL, "R"), (470, GCOL, "G"), (850, BCOL, "B")]
CARD_Y, CARD_W, CARD_H = 160, 340, 170
MOSAIC_BOX = (90, 624, 1190, 672)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def clamp01(x):
    return min(1.0, max(0.0, x))


def paste_alpha(base, layer, xy, alpha):
    """Paste an RGBA layer onto an RGB base with a global alpha."""
    if alpha <= 0:
        return
    if alpha < 1.0:
        layer = layer.copy()
        a = layer.getchannel("A").point(lambda v: int(v * alpha))
        layer.putalpha(a)
    base.paste(layer, xy, layer)


def text_cx(dr, cx, y, text, font, fill):
    dr.text((cx - dr.textlength(text, font=font) / 2, y), text,
            font=font, fill=fill)


# --- Pre-rendered pieces ------------------------------------------------

def track_image():
    x0, y0, x1, y1 = TRACK
    w = x1 - x0
    grad = np.zeros((y1 - y0, w, 3), dtype=np.uint8)
    for c in range(3):
        grad[:, :, c] = np.linspace(0, RCOL[c], w).astype(np.uint8)[None, :]
    im = Image.fromarray(grad)
    dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, w - 1, y1 - y0 - 1], outline=LINE, width=2)
    return im


def ticks_layer():
    """The comb of allowed values under the track (RGBA, full frame)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    x0, x1 = TRACK[0], TRACK[2]
    for i in range(64):
        x = x0 + i * (x1 - x0) / 63
        dr.line([x, 252, x, 268], fill=(150, 150, 160, 255), width=2)
    return im


def depth_label_layer():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(FR, 28)
    f2 = ImageFont.truetype(FB, 28)
    a = "That limit is the "
    dr.text((90, 284), a, font=f1, fill=INK + (255,))
    dr.text((90 + dr.textlength(a, font=f1), 284), "color depth",
            font=f2, fill=ACC_TXT + (255,))
    return im


def row_strip(bits, values, rng, active):
    """One table row (1100 x ROW_H RGBA): bits chip, value count,
    range, and a density comb for the allowed values."""
    im = Image.new("RGBA", (1190 - 90, ROW_H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    outline = ACC if active else LINE
    dr.rounded_rectangle([0, 0, im.width - 1, ROW_H - 1], 10,
                         fill=CARD + (255,), outline=outline,
                         width=3 if active else 2)
    dr.text((28, 21), f"{bits} bit" if bits == 1 else f"{bits} bits",
            font=ImageFont.truetype(FB, 34), fill=ACC_TXT + (255,))
    dr.text((240, 21), values, font=ImageFont.truetype(FB, 34),
            fill=INK + (255,))
    dr.text((622, 24), rng, font=ImageFont.truetype(FR, 28),
            fill=MUT + (255,))
    cx0, cx1, cy = 860, 1070, ROW_H // 2
    if bits == 1:
        f = ImageFont.truetype(FR, 20)
        for x, lab in ((885, "0"), (1045, "1")):
            dr.ellipse([x - 10, cy - 20, x + 10, cy],
                       fill=INK + (255,))
            dr.text((x - dr.textlength(lab, font=f) / 2, cy + 6), lab,
                    font=f, fill=MUT + (255,))
    else:
        n = 64 if bits == 8 else 256
        for i in range(n):
            x = cx0 + i * (cx1 - cx0) / (n - 1)
            dr.line([x, cy - 17, x, cy + 17],
                    fill=(200, 200, 210, 255), width=2 if bits == 8 else 1)
    return im


def card_strip(col, letter):
    im = Image.new("RGBA", (CARD_W, CARD_H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([0, 0, CARD_W - 1, CARD_H - 1], 12,
                         fill=CARD + (255,), outline=col, width=3)
    text_cx(dr, CARD_W / 2, 14, letter, ImageFont.truetype(FB, 62),
            col + (255,))
    text_cx(dr, CARD_W / 2, 90, "8 bits", ImageFont.truetype(FB, 33),
            INK + (255,))
    text_cx(dr, CARD_W / 2, 130, "256 values",
            ImageFont.truetype(FR, 25), MUT + (255,))
    return im


def mosaic_image():
    x0, y0, x1, y1 = MOSAIC_BOX
    rng = random.Random(42)
    im = Image.new("RGB", (x1 - x0, y1 - y0), BG)
    dr = ImageDraw.Draw(im)
    cw, chh = 10, 8
    for r in range((y1 - y0) // chh):
        for c in range((x1 - x0) // cw):
            col = (rng.randint(15, 255), rng.randint(15, 255),
                   rng.randint(15, 255))
            dr.rectangle([c * cw, r * chh, c * cw + cw - 1,
                          r * chh + chh - 1], fill=col)
    return im


TRACK_IMG = track_image()
TICKS = ticks_layer()
DEPTH_LABEL = depth_label_layer()
ROWS = {}
for _bits, _vals, _rng in ((1, "2 values", "0 \u2013 1"),
                           (8, "256 values", "0 \u2013 255"),
                           (16, "65,536 values", "0 \u2013 65,535")):
    for _act in (False, True):
        ROWS[(_bits, _act)] = row_strip(_bits, _vals, _rng, _act)
ROW_ORDER = [1, 8, 16]
CARDS_IMG = [card_strip(col, letter) for _x, col, letter in CARDS]
MOSAIC = mosaic_image()


def marker_value(t):
    k = int((t - T_MARKER) / HOP_DT)
    return HOP_VALUES[min(max(k, 0), len(HOP_VALUES) - 1)]


def act1(t):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    dr.text((90, 148), "One component: red",
            font=ImageFont.truetype(FR, 26), fill=MUT)
    im.paste(TRACK_IMG, (TRACK[0], TRACK[1]))
    paste_alpha(im, TICKS, (0, 0), clamp01((t - T_TICKS) / 0.5))
    if t >= T_MARKER:
        v = marker_value(t)
        x = TRACK[0] + v / 255 * (TRACK[2] - TRACK[0])
        dr.line([x, 186, x, 252], fill=(255, 255, 255), width=3)
        dr.polygon([(x - 7, 172), (x + 7, 172), (x, 186)],
                   fill=(255, 255, 255))
        label = f"R = {v}"
        f = ImageFont.truetype(FB, 30)
        tw = dr.textlength(label, font=f)
        x1 = W - 36
        x0 = x1 - tw - 36
        dr.rounded_rectangle([x0, 24, x1, 80], 10, fill=(10, 10, 14))
        dr.rectangle([x0, 24, x0 + 6, 80], fill=ACC)
        dr.text((x0 + 20, 37), label, font=f, fill=(245, 245, 245))
    paste_alpha(im, DEPTH_LABEL, (0, 0), clamp01((t - T_DEPTH) / 0.35))
    active = None
    for bits in ROW_ORDER:
        if t >= T_ROW[bits]:
            active = bits
    for i, bits in enumerate(ROW_ORDER):
        if t < T_ROW[bits]:
            continue
        strip = ROWS[(bits, bits == active)]
        paste_alpha(im, strip, (90, ROWS_Y[i]),
                    clamp01((t - T_ROW[bits]) / 0.35))
    return im


def act2(t):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    fx = ImageFont.truetype(FB, 44)
    for i, (x, _col, _letter) in enumerate(CARDS):
        a = clamp01((t - T_CARD[i]) / 0.3)
        paste_alpha(im, CARDS_IMG[i], (x, CARD_Y), a)
        if i > 0:
            cx = x - 20
            dr.text((cx - dr.textlength("\u00d7", font=fx) / 2, CARD_Y + 58),
                    "\u00d7", font=fx,
                    fill=tuple(int(c * a) for c in MUT))
    f_sum = ImageFont.truetype(FB, 46)
    full = "8 + 8 + 8 = 24-bit color"
    x0 = (W - dr.textlength(full, font=f_sum)) / 2
    if t >= T_SUM2:
        dr.text((x0, 392), full, font=f_sum, fill=INK)
    elif t >= T_SUM1:
        dr.text((x0, 392), "8 + 8 + 8", font=f_sum, fill=INK)
    f_prod = ImageFont.truetype(FB, 50)
    fullp = "256 \u00d7 256 \u00d7 256 = 16,777,216"
    xp = (W - dr.textlength(fullp, font=f_prod)) / 2
    if t >= T_PROD2:
        dr.text((xp, 478), fullp, font=f_prod, fill=INK)
    elif t >= T_PROD1:
        dr.text((xp, 478), "256 \u00d7 256 \u00d7 256", font=f_prod,
                fill=INK)
    if t >= T_PROD1:
        p = clamp01((t - T_PROD1) / (T_PROD2 - T_PROD1))
        w = int(MOSAIC.width * p)
        if w > 0:
            im.paste(MOSAIC.crop((0, 0, w, MOSAIC.height)),
                     (MOSAIC_BOX[0], MOSAIC_BOX[1]))
    if t >= T_SUB:
        a = clamp01((t - T_SUB) / 0.3)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        text_cx(od, W / 2, 556, "\u2248 16.7 million possible colors",
                ImageFont.truetype(FB, 32), ACC_TXT + (255,))
        paste_alpha(im, ov, (0, 0), a)
    return im


def frame(t):
    if t < T_XFADE:
        return act1(t)
    if t >= T_XFADE + XFADE_D:
        return act2(t)
    a = (t - T_XFADE) / XFADE_D
    return Image.blend(act1(t), act2(t), a)


def main():
    total = dur(os.path.join(HERE, "audio-umbrella", "ch4.mp3")) / ATEMPO
    nframes = int(round(total * FPS))
    print(f"segment {total:.3f}s -> {nframes} frames")
    out = os.path.join(HERE, "clips", "ch4.mp4")
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
         "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p",
         "-r", str(FPS), out], stdin=subprocess.PIPE)
    for k in range(nframes):
        proc.stdin.write(frame(k / FPS).tobytes())
    proc.stdin.close()
    proc.wait()
    print("wrote", out, f"{dur(out):.3f}s")


if __name__ == "__main__":
    main()
