#!/usr/bin/env python3
"""Portrait-native animated clips for Episode 11 — DCI-P3 (720x1280).

Portrait design (owner correction, Nov 25, 2026): no persistent panel —
after a brief topic header (added by build.py), the beat's visual fills
the portrait frame. Same animations/timings as make_clips.py, re-laid-out
natively for 720x1280.

NO progressive reveal (visual standard 12, Nov 26, 2026; Ep16 treatment
applied Nov 27, 2026): every information page is COMPLETE from frame 1 —
all labels, coordinate values, the white-point block, the comparison
chips. (Beat 5's device coverage bars were replaced Dec 5, 2026 by the
nested-triangles scale — see b5.) (The narration
highlight ring that used to follow the sentence windows was retired
series-wide Nov 28, 2026.) Genuine demonstrations stay as motion: the gamut
triangles drawing on (beats 2 and 4 — in beat 4 the second outline
landing exactly on the first IS the point) and the triangle travelling
from the cinema screen down to the devices (beat 3). All five beats
render at a native 30 fps for the FULL segment length (duration read
from the production narration), so nothing loops. Frame rendering skips
frames already on disk (deterministic frames — safe resume after an
interrupted render).
DCI-P3 white point: (0.314, 0.351); Display P3 white: D65 (0.3127, 0.3290).
"""
import json
import math
import os
import re
import subprocess
import sys

import numpy as np
from matplotlib.path import Path
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402  (NARR = the spoken text the timings derive from)

CLIPS = os.path.join(HERE, "clips", "portrait")
FRAMES = os.path.join(HERE, "frames_anim_portrait")
os.makedirs(CLIPS, exist_ok=True)
os.makedirs(FRAMES, exist_ok=True)
W, H = 720, 1280
BG = (16, 16, 20)
FG = (240, 240, 235)
MUT = (175, 175, 170)
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)
GRN = (150, 255, 160)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
ATEMPO = 0.92
FPS30 = 30


def F(p, s):
    return ImageFont.truetype(p, s)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def seg_dur(beat):
    return dur(os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")) / ATEMPO + 0.6


# ---- narration-sentence windows (same word-share basis as make_clips) ----
SEG_DUR = {b: dur(os.path.join(HERE, "audio-umbrella", f"beat{b}.mp3")) / ATEMPO
           for b in range(1, 6)}


def _sentences(text):
    parts = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
    out = []
    for s in parts:
        if out and out[-1].endswith("Rec."):
            out[-1] += " " + s  # "Rec. twenty twenty" is one designation
        else:
            out.append(s)
    return out


def windows(beat):
    ss = _sentences(panels.NARR[beat - 1])
    total = sum(len(s.split()) for s in ss)
    out, t = [], 0.0
    for s in ss:
        d = SEG_DUR[beat] * len(s.split()) / total
        out.append((t, t + d))
        t += d
    return out


WIN = {b: windows(b) for b in range(1, 6)}


LOCUS = [(0.174, 0.005), (0.173, 0.005), (0.171, 0.005), (0.164, 0.011), (0.157, 0.018),
         (0.144, 0.030), (0.124, 0.058), (0.091, 0.133), (0.045, 0.295), (0.008, 0.538),
         (0.014, 0.750), (0.074, 0.834), (0.155, 0.806), (0.230, 0.754), (0.302, 0.692),
         (0.373, 0.625), (0.444, 0.555), (0.513, 0.487), (0.575, 0.424), (0.627, 0.373),
         (0.665, 0.335), (0.691, 0.308), (0.707, 0.293), (0.726, 0.274), (0.735, 0.265)]
SRGB = [(0.640, 0.330), (0.300, 0.600), (0.150, 0.060)]
P3 = [(0.680, 0.320), (0.265, 0.690), (0.150, 0.060)]
R2020 = [(0.708, 0.292), (0.170, 0.797), (0.131, 0.046)]  # series standard (Ep10)
# Pointer's gamut boundary (CIE xy) — Pointer (1980); 32-point
# boundary (colour library CCS_POINTER_GAMUT_BOUNDARY). Grades:
# TFTCentral's calculations — Pointer = 47.9% of the xy diagram;
# sRGB 69.4% of Pointer, DCI-P3 86.9%, Rec. 2020 99.9%.
PTR = [(0.659, 0.316), (0.634, 0.351), (0.594, 0.391), (0.557, 0.427),
       (0.523, 0.462), (0.482, 0.491), (0.444, 0.515), (0.409, 0.546),
       (0.371, 0.558), (0.332, 0.573), (0.288, 0.584), (0.242, 0.576),
       (0.202, 0.530), (0.177, 0.454), (0.151, 0.389), (0.151, 0.330),
       (0.162, 0.295), (0.157, 0.266), (0.159, 0.245), (0.142, 0.214),
       (0.141, 0.195), (0.129, 0.168), (0.138, 0.141), (0.145, 0.129),
       (0.145, 0.106), (0.161, 0.094), (0.188, 0.084), (0.252, 0.104),
       (0.324, 0.127), (0.393, 0.165), (0.451, 0.199), (0.508, 0.226)]
D65 = (0.3127, 0.3290)
DCIW = (0.314, 0.351)
OX, OY, SC = 95, 880, 720


def P(x, y):
    return (OX + x * SC, OY - y * SC)


def xy2rgb(x, y):
    if y < 1e-6:
        return (0, 0, 0)
    X = x / y
    Y = 1.0
    Z = (1 - x - y) / y
    r = 3.2406 * X - 1.5372 * Y - 0.4986 * Z
    g = -0.9689 * X + 1.8758 * Y + 0.0415 * Z
    b = 0.0557 * X - 0.2040 * Y + 1.0570 * Z
    m = max(r, g, b, 1e-6)
    r, g, b = r / m, g / m, b / m
    return tuple(int(255 * max(0.0, c) ** (1 / 2.2)) for c in (r, g, b))


def base_chroma():
    arr = np.zeros((H, W, 3), dtype=np.uint8)
    arr[:] = BG
    path = Path(LOCUS)
    xs = np.arange(W)
    gx = (xs - OX) / SC
    for j in range(H):
        yy = (OY - j) / SC
        pts = np.column_stack([gx, np.full_like(gx.astype(float), yy)])
        inside = path.contains_points(pts)
        for i in np.where(inside)[0]:
            arr[j, i] = xy2rgb(gx[i], yy)
    return Image.fromarray(arr)


BASE = base_chroma()


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def name_chip(dr, x, y, w, name, sub, edge, a):
    """Timed name plate for a spoken standard designation (Dec 5, 2026
    standing rule; Ep10 design): dark rounded chip — designation in bold
    white, small caption under it, outline in an episode colour — fading
    and rising in with alpha a (0..1)."""
    if a <= 0:
        return

    def _b(c1, c2):
        return tuple(int(c1[i] + (c2[i] - c1[i]) * a) for i in range(3))
    y = y + int((1 - ease(a)) * 10)
    dr.rounded_rectangle([x, y, x + w, y + 84], 10, fill=_b(BG, (26, 26, 34)),
                         outline=_b(BG, edge), width=3)
    dr.text((x + 24, y + 11), name, font=F(FB, 30), fill=_b(BG, FG))
    dr.text((x + 24, y + 51), sub, font=F(FR, 18), fill=_b(BG, MUT))


def draw_tri(dr, tri, col, width=5, frac=1.0, dots=True):
    pts = [P(x, y) for x, y in tri]
    pts = pts + [pts[0]]
    segs, total = [], 0
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        segs.append((a, b, L))
        total += L
    target, done = total * frac, 0
    for a, b, L in segs:
        if done >= target:
            break
        f = min(1.0, (target - done) / L)
        e = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        dr.line([a, e], fill=col, width=width)
        done += L
    if dots and frac >= 1.0:
        for (px, py), c in zip([P(x, y) for x, y in tri],
                               [(255, 70, 60), (80, 255, 120), (90, 140, 255)]):
            dr.ellipse([px - 10, py - 10, px + 10, py + 10], fill=c,
                       outline=(255, 255, 255), width=3)


def draw_poly(dr, poly, col, width=4, frac=1.0):
    """Closed polygon outline drawn on to `frac` of its perimeter
    (perimeter-walk, for an n-point outline; portrait mapper is P)."""
    pts = [P(x, y) for x, y in poly]
    pts = pts + [pts[0]]
    segs, total = [], 0
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        segs.append((a, b, L))
        total += L
    target, done = total * frac, 0
    for a, b, L in segs:
        if done >= target:
            break
        f = min(1.0, (target - done) / L)
        e = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        dr.line([a, e], fill=col, width=width)
        done += L


def render_long(idx, draw_fn, seconds, base=None):
    """Native 30 fps render at (near) full segment length — no looping.
    draw_fn receives (dr, t, T). Frames already on disk are skipped
    (deterministic frames — safe resume); the encode only runs once
    every frame is present and non-empty."""
    fd = os.path.join(FRAMES, f"beat{idx}")
    os.makedirs(fd, exist_ok=True)
    n = int(seconds * FPS30)
    b = base if base is not None else Image.new("RGB", (W, H), BG)
    for k in range(n):
        fp = os.path.join(fd, f"{k:03d}.png")
        if os.path.exists(fp) and os.path.getsize(fp) > 0:
            continue
        t = k / FPS30
        im = b.copy()
        dr = ImageDraw.Draw(im)
        draw_fn(dr, t, seconds)
        im.save(fp)
    for k in range(n):
        fp = os.path.join(fd, f"{k:03d}.png")
        if not (os.path.exists(fp) and os.path.getsize(fp) > 0):
            raise RuntimeError(f"missing/empty frame {fp} — rerun to resume")
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS30),
                    "-i", os.path.join(fd, "%03d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated long portrait clip", out, f"{seconds:.1f}s")


# ---- Beat 1: Pointer's gamut — the measured yardstick (added Dec 6, 2026) ----
# Portrait twin of make_clips.b1: LEAD-IN (Dec 6, 2026, owner review)
# — the beat now opens by naming the subject, and the P3 triangle
# draws in on the diagram as it is named, holds through the question,
# then un-draws before the measurement sequence (no triangle while
# the region is the subject); the measured region draws on over the
# measurement sentences, then the three triangles grade in, one per
# grade sentence, each figure fading in beside its name. Text block
# sits in the beat-4 band (y 990+), clear of the caption box and the
# header.


def b1(dr, t, T):
    w = WIN[1]
    dr.text((36, 160), "CIE 1931 chromaticity — x →, y ↑", font=F(FR, 20), fill=MUT)
    # all text present from frame 1
    dr.text((36, 990), "Pointer's gamut", font=F(FB, 34), fill=FG)
    dr.text((36, 1042), "Measured surface colors · 1980", font=F(FR, 23), fill=MUT)
    dr.text((36, 1078), "47.9% of the CIE 1931 xy diagram", font=F(FR, 23), fill=MUT)
    # lead-in: P3 triangle in as named (sentence 1), held through the
    # question (sentence 2), un-drawn across the back of sentence 3
    d0 = w[0][1] - w[0][0]
    f_in = ease((t - (w[0][0] + 0.30 * d0)) / (0.70 * d0))
    e0 = w[2][0] + 0.45 * (w[2][1] - w[2][0])
    f_out = 1.0 - ease((t - e0) / (w[2][1] - e0)) if t > e0 else 1.0
    f_lead = min(f_in, f_out)
    if f_lead > 0:
        draw_tri(dr, P3, (255, 255, 255), 5, frac=f_lead, dots=False)
    # the measured region draws on across windows 4–5
    f_reg = min(1.0, max(0.0, (t - w[3][0]) / (w[4][1] - w[3][0])))
    if f_reg > 0:
        draw_poly(dr, PTR, (24, 24, 30), 9, frac=f_reg)
        draw_poly(dr, PTR, (245, 245, 250), 4, frac=f_reg)
    grades = [(SRGB, (255, 210, 60), "sRGB", "69.4%", 1128, w[6]),
              (P3, (255, 255, 255), "DCI-P3", "86.9%", 1168, w[7]),
              (R2020, (90, 200, 255), "Rec. 2020", "99.9%", 1208, w[8])]
    for tri, col, name, fig, gy, (a, b) in grades:
        dr.text((36, gy), name, font=F(FB, 25), fill=col)
        if t > a:
            draw_tri(dr, tri, col, 5, frac=min(1, (t - a) / (b - a)),
                     dots=False)
        fa = ease((t - (a + 0.45 * (b - a))) / 0.35)
        if fa > 0:
            fc = tuple(int(BG[i] + (FG[i] - BG[i]) * fa) for i in range(3))
            nx = 36 + dr.textlength(name, font=F(FB, 25)) + 18
            dr.text((nx, gy + 2), fig, font=F(FR, 23), fill=fc)
    if f_reg >= 1.0:
        lx, ly = P(0.30, 0.30)
        dr.text((lx + 2, ly + 2), "Pointer's gamut", font=F(FB, 20),
                fill=(24, 24, 30))
        dr.text((lx, ly), "Pointer's gamut", font=F(FB, 20), fill=FG)


# ---- Beat 2: chromaticity — sRGB triangle, then the larger P3 triangle ----
# Page complete from frame 1; the two triangle draw-ons are the
# demonstration.


def b2(dr, t, T):
    # all text present from frame 1
    dr.text((36, 930), "sRGB", font=F(FB, 36), fill=(255, 210, 60))
    for (x, y), lab, (dx, dy) in zip(P3, ["R", "G", "B"],
                                     [(-200, -14), (14, -12), (14, 6)]):
        px, py = P(x, y)
        dr.text((px + dx, py + dy), f"{lab} ({x:.2f}, {y:.2f})",
                font=F(FB, 22), fill=FG)
    dr.text((36, 990), "DCI-P3", font=F(FB, 44), fill=FG)
    dr.text((36, 1055), "Introduced 2005 · DCI · part of the DCDM spec",
            font=F(FR, 24), fill=MUT)
    dr.text((36, 1095), "Theatrical distribution", font=F(FR, 24), fill=MUT)
    dr.text((36, 1150), "Same idea — much more color", font=F(FB, 26), fill=ACC_TXT)
    dr.text((36, 160), "CIE 1931 chromaticity — x →, y ↑", font=F(FR, 20), fill=MUT)
    # demonstrations: the triangles draw on
    draw_tri(dr, SRGB, (255, 210, 60), 5, frac=min(1, t / 2.5))
    if t > 3.2:
        draw_tri(dr, P3, (255, 255, 255), 6, frac=min(1, (t - 3.2) / 3.0))


def mini_tri(dr, cx, cy, s, col, frac=1.0):
    def lp(x, y):
        return (cx + (x - 0.365) * 2 * s, cy - (y - 0.375) * 2 * s)
    pts = [lp(x, y) for x, y in P3]
    pts = pts + [pts[0]]
    segs, total = [], 0
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        segs.append((a, b, L))
        total += L
    target, done = total * frac, 0
    for a, b, L in segs:
        if done >= target:
            break
        f = min(1.0, (target - done) / L)
        e = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        dr.line([a, e], fill=col, width=4)
        done += L


# ---- Beat 3: cinema screen -> phone/laptop, the Display P3 repackaging ----


def b3(dr, t, T):
    # cinema screen (top) — present from frame 1
    dr.rounded_rectangle([110, 200, 610, 500], 10, outline=FG, width=4)
    dr.rectangle([110, 500, 610, 516], fill=(90, 90, 96))
    dr.text((180, 535), "Cinema screen", font=F(FB, 28), fill=FG)
    dr.text((180, 575), "DCI-P3 · dark theater", font=F(FR, 24), fill=MUT)
    # demonstration: the cinema triangle draws on, then travels down
    mini_tri(dr, 360, 350, 105, (255, 255, 255), frac=min(1, t / 2.5))
    u = ease((t - 3.0) / 5.2)
    if 3.0 < t < 8.4:
        cy = 350 + (880 - 350) * u
        mini_tri(dr, 360, cy, 105, ACC)
        dr.text((215, 640), "The same gamut ↓", font=F(FB, 26), fill=ACC_TXT)
    # phone + laptop — present from frame 1, triangles included
    dr.rounded_rectangle([150, 740, 290, 1020], 22, outline=FG, width=4)
    dr.rounded_rectangle([360, 790, 620, 990], 8, outline=FG, width=4)
    dr.rectangle([460, 990, 520, 1006], fill=(90, 90, 96))
    mini_tri(dr, 220, 870, 48, (255, 255, 255))
    mini_tri(dr, 490, 890, 62, (255, 255, 255))
    dr.text((110, 1055), "Display P3", font=F(FB, 34), fill=FG)
    dr.text((110, 1105), "Apple · wide-gamut displays · D65",
            font=F(FR, 24), fill=MUT)
    dr.text((110, 1145), "sRGB transfer curve · SMPTE EG 432-1",
            font=F(FR, 24), fill=MUT)
    dr.text((80, 1205), "The P3 on the spec sheet", font=F(FB, 24), fill=ACC_TXT)


# ---- Beat 4: same triangle, different white — the head-to-head ----


def b4(dr, t, T):
    dr.text((36, 160), "CIE 1931 chromaticity — x →, y ↑", font=F(FR, 20), fill=MUT)
    # all text and data present from frame 1
    for (x, y), c in ((D65, (255, 255, 255)), (DCIW, GRN)):
        px, py = P(x, y)
        dr.ellipse([px - 8, py - 8, px + 8, py + 8], fill=c,
                   outline=(20, 20, 24), width=2)
    dr.text((36, 938), "One triangle — the same outline",
            font=F(FB, 27), fill=FG)
    dr.text((36, 988), "White points, magnified:", font=F(FR, 22), fill=MUT)
    dr.text((36, 1024), "DCI white (0.314, 0.351) — greener",
            font=F(FR, 23), fill=GRN)
    dr.text((36, 1060), "D65 (0.313, 0.329)", font=F(FR, 23), fill=FG)
    chips = [
        "White point — theater white vs D65",
        "Transfer — gamma 2.6 vs sRGB curve",
        "Lives in — projector vs phone · monitor",
    ]
    for i, chip in enumerate(chips):
        dr.text((36, 1100 + i * 38), chip, font=F(FB, 22), fill=FG)
    # demonstrations: one P3 triangle draws on; the second space's
    # outline lands exactly on top of it
    draw_tri(dr, P3, (255, 255, 255), 6, frac=min(1, t / (0.08 * T)))
    if t > 0.10 * T:
        draw_tri(dr, P3, ACC, 2, frac=min(1, (t - 0.10 * T) / (0.10 * T)),
                 dots=False)
    # magnified white-point inset (top right) — drawn last so its
    # filled disc paints cleanly over the diagram beneath it
    cx, cy, r = 588, 300, 82
    dr.line([321, 635, 520, 365], fill=MUT, width=2)
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BG,
               outline=FG, width=3)

    def zx(x):
        return cx + (x - 0.3135) * 5200

    def zy(y):
        return cy - (y - 0.340) * 5200
    dr.ellipse([zx(DCIW[0]) - 9, zy(DCIW[1]) - 9,
                zx(DCIW[0]) + 9, zy(DCIW[1]) + 9], fill=GRN)
    dr.ellipse([zx(D65[0]) - 9, zy(D65[1]) - 9,
                zx(D65[0]) + 9, zy(D65[1]) + 9], fill=(255, 255, 255))
    dr.text((zx(DCIW[0]) + 16, zy(DCIW[1]) - 10), "DCI", font=F(FB, 18),
            fill=GRN)
    dr.text((zx(D65[0]) + 16, zy(D65[1]) - 10), "D65", font=F(FB, 18),
            fill=FG)
    # X′Y′Z′ name chip (Dec 5, 2026 names audit): the narration says
    # "twelve-bit X Y Z" at word-share 35.0 s into this segment, but the
    # designation appeared nowhere in the visuals (only in captions).
    # Chip it under the persistent beat header (which occupies the
    # top ~150 px of the portrait final for the whole beat), above the
    # locus, clear of the inset and the caption zone, held past the
    # sentence.
    _a = ease((t - 35.0) / 0.35)
    if t > 39.5:
        _a = min(_a, 1 - ease((t - 39.5) / 0.6))
    name_chip(dr, 72, 185, 380, "X′Y′Z′", "12-bit · carried in the DCP",
              (255, 80, 110), _a)


# ---- Beat 5: the yardstick — P3 nested between sRGB and Rec. 2020 ----
# REWORKED Dec 5, 2026 (owner's no-front-running rule): the device
# coverage bars (laser-phosphor projector / QLED / Dolby Vision
# mastering) leaned on topics owned by later, unshipped episodes
# (Ep25 / Ep26 / Ep15+Ep19) and are gone. The beat now shows the scale
# itself: the three nested triangles on the same chromaticity diagram
# as beats 1 and 3 — sRGB inside P3 inside Rec. 2020 (both already
# covered: sRGB throughout, Rec. 2020 in Ep10). Labels present from
# frame 1 (visual standard 12); the triangles draw on in step with
# the sentences, and P3 takes an orange halo on the closing line.


def b5(dr, t, T):
    w = WIN[5]
    dr.text((36, 160), "CIE 1931 chromaticity — x →, y ↑", font=F(FR, 20), fill=MUT)
    # all labels present from frame 1, in the beat-1/3 text-block band
    dr.text((36, 990), "DCI-P3 — the yardstick", font=F(FB, 30), fill=FG)
    dr.text((36, 1045), "sRGB — inside it", font=F(FB, 26), fill=(255, 210, 60))
    dr.text((36, 1095), "Rec. 2020 — well outside it", font=F(FB, 26), fill=(90, 200, 255))
    dr.text((36, 1150), "P3 is the bar for wide color", font=F(FB, 26), fill=ACC_TXT)
    # sentence 2: sRGB is named at ~60% of the sentence, Rec. 2020 at
    # ~92% — start each draw-on just ahead of its mention
    s2 = w[1][0] + 0.45 * (w[1][1] - w[1][0])
    s3 = w[1][0] + 0.78 * (w[1][1] - w[1][0])
    if t > s3:
        draw_tri(dr, R2020, (90, 200, 255), 5,
                 frac=min(1, (t - s3) / 2.2), dots=False)
    if t > s2:
        draw_tri(dr, SRGB, (255, 210, 60), 5,
                 frac=min(1, (t - s2) / 2.2), dots=False)
    # sentence 3: P3 takes the yardstick halo — an orange underlay
    # grows in under its white outline over the first 0.8 s
    if t > w[2][0]:
        hw = 6 + int(5 * ease((t - w[2][0]) / 0.8))
        if hw > 6:
            draw_tri(dr, P3, ACC, hw, frac=1.0, dots=False)
    # sentence 1: the P3 triangle itself draws on
    draw_tri(dr, P3, (255, 255, 255), 6, frac=min(1, t / 3.0))


def main():
    only = [int(a) for a in sys.argv[1:]]
    if not only or 1 in only:
        render_long(1, b1, seg_dur(1), base=BASE)
    if not only or 2 in only:
        render_long(2, b2, seg_dur(2), base=BASE)
    if not only or 3 in only:
        render_long(3, b3, seg_dur(3))
    if not only or 4 in only:
        render_long(4, b4, seg_dur(4), base=BASE)
    if not only or 5 in only:
        render_long(5, b5, seg_dur(5), base=BASE)
    print("all animated portrait clips done")


if __name__ == "__main__":
    main()
