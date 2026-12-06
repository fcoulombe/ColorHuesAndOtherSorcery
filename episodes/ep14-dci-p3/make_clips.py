#!/usr/bin/env python3
"""Animated programmatic clips for Episode 11 — DCI-P3 (landscape 1280x720).

All visuals are drawn by this code (PIL -> ffmpeg): the diagram itself
animates, no Ken Burns. Chromaticity geometry reuses Episode 5's approach
(CIE 1931 xy locus, xy->rgb fill). Gamut data:
  sRGB  R(0.640,0.330) G(0.300,0.600) B(0.150,0.060)   (series standard)
  DCI-P3 R(0.680,0.320) G(0.265,0.690) B(0.150,0.060)  (Wikipedia, DCI-P3 —
        the article the source tab links; see manifest source-quality note)
  Display P3: same primaries, D65 white point (0.3127, 0.3290).
  DCI-P3 white point: (0.314, 0.351) — the greener theater white.

NO progressive reveal (visual standard 12, Nov 26, 2026; Ep16 treatment
applied Nov 27, 2026): every information page is COMPLETE from frame 1 —
all labels, coordinate values, the spec table, the coverage bars at their
final values. (The narration highlight ring that used to follow the
sentence windows was retired series-wide Nov 28, 2026.) Genuine
demonstrations stay as motion: the gamut triangles drawing on (beats 2
and 4 — in beat 4 the second outline landing exactly on the first IS the
point), the triangle travelling from the cinema screen to the devices
(beat 3), and a marker sweeping the sRGB transfer curve while the
narration covers the transfer (beat 3). All five beats render at a
native 30 fps for the FULL segment length (duration read from the
production narration), so nothing loops. Headers are added by
build_umbrella.py. Frame rendering skips frames already on disk
(deterministic frames — safe resume after an interrupted render).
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

CLIPS = os.path.join(HERE, "clips")
FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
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
    """Segment length the build will produce for this beat (+0.6 s pad so
    the clip never runs short under the narration)."""
    return dur(os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")) / ATEMPO + 0.6


# ---- narration-sentence windows (narration timing) ----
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
    """(start, end) per narration sentence, word-share of the segment —
    the same timing basis as the burned-in captions."""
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
# Pointer's gamut boundary (CIE xy) — Pointer (1980) measured surface
# colors; 32-point boundary as published in the colour library's
# CCS_POINTER_GAMUT_BOUNDARY (Pointer's own data). Coverage grades
# shown in beat 1 are TFTCentral's calculations from that data:
# Pointer = 47.9% of the xy diagram; sRGB covers 69.4% of Pointer,
# DCI-P3 86.9%, Rec. 2020 99.9%.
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
OX, OY, SC = 300, 640, 640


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


def base_chroma(ox=OX, oy=OY, sc=SC):
    arr = np.zeros((H, W, 3), dtype=np.uint8)
    arr[:] = BG
    path = Path(LOCUS)
    xs = np.arange(W)
    gx = (xs - ox) / sc
    for j in range(H):
        yy = (oy - j) / sc
        pts = np.column_stack([gx, np.full_like(gx.astype(float), yy)])
        inside = path.contains_points(pts)
        for i in np.where(inside)[0]:
            arr[j, i] = xy2rgb(gx[i], yy)
    return Image.fromarray(arr)


BASE = base_chroma()
os.makedirs(os.path.join(HERE, "stills"), exist_ok=True)
BASE.save(os.path.join(HERE, "stills", "chroma-base.png"))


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


def draw_tri_m(dr, tri, mapper, col, width=5, frac=1.0, dots=True):
    pts = [mapper(x, y) for x, y in tri]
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
        for (px, py), c in zip([mapper(x, y) for x, y in tri],
                               [(255, 70, 60), (80, 255, 120), (90, 140, 255)]):
            dr.ellipse([px - 11, py - 11, px + 11, py + 11], fill=c,
                       outline=(255, 255, 255), width=3)


def draw_tri(dr, tri, col, width=5, frac=1.0, dots=True):
    draw_tri_m(dr, tri, P, col, width, frac, dots)


def draw_poly(dr, poly, mapper, col, width=4, frac=1.0):
    """Closed polygon outline drawn on to `frac` of its perimeter
    (same perimeter-walk as draw_tri_m, for an n-point outline)."""
    pts = [mapper(x, y) for x, y in poly]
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


def coord_labels(dr, tri, names=("R", "G", "B"), offs=((16, -16), (16, -16), (16, 6))):
    for (x, y), lab, (dx, dy) in zip(tri, names, offs):
        px, py = P(x, y)
        dr.text((px + dx, py + dy), f"{lab} ({x:.2f}, {y:.2f})",
                font=F(FB, 24), fill=FG)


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
    print("animated long clip", out, f"{seconds:.1f}s")


# ---- Beat 1: Pointer's gamut — the measured yardstick (added Dec 6, 2026) ----
# The opening beat (owner decision): why is P3's triangle that size?
# LEAD-IN (Dec 6, 2026, owner review): the beat originally opened on
# that question before P3 had been introduced at all — it now opens
# by naming the subject ("This episode is about P three — the wide
# triangle movies are packaged in"), and the P3 triangle draws in on
# the diagram as it is named, so the question lands on a visible
# triangle. The triangle holds through the question and un-draws
# across the back of "It was not picked at random", clearing the
# diagram before the measurement sequence: Pointer's measured region
# then draws on over the measurement sentences — NO gamut triangle
# while the diagram and the region are the subject (standing locus
# rule). The three triangles grade in afterwards, one per grade
# sentence, each coverage figure fading in beside its name as its
# number is spoken. Text complete from frame 1 (standard 12).


def b1(dr, t, T):
    w = WIN[1]
    # all text present from frame 1
    dr.text((770, 150), "Pointer's gamut", font=F(FB, 46), fill=FG)
    dr.text((770, 215), "Measured surface colors · 1980", font=F(FR, 27), fill=MUT)
    dr.text((770, 255), "47.9% of the CIE 1931 xy diagram", font=F(FR, 27), fill=MUT)
    dr.text((770, 345), "sRGB", font=F(FB, 32), fill=(255, 210, 60))
    dr.text((770, 397), "DCI-P3", font=F(FB, 32), fill=FG)
    dr.text((770, 449), "Rec. 2020", font=F(FB, 32), fill=(90, 200, 255))
    dr.text((60, 665), "CIE 1931 chromaticity — x →, y ↑", font=F(FR, 22), fill=MUT)
    # lead-in: the P3 triangle draws in as it is named in sentence 1
    # (starting ~30% in, where "P three" lands), holds through the
    # question (sentence 2), then un-draws across the back of
    # sentence 3 so the measurement sequence starts triangle-free
    d0 = w[0][1] - w[0][0]
    f_in = ease((t - (w[0][0] + 0.30 * d0)) / (0.70 * d0))
    e0 = w[2][0] + 0.45 * (w[2][1] - w[2][0])
    f_out = 1.0 - ease((t - e0) / (w[2][1] - e0)) if t > e0 else 1.0
    f_lead = min(f_in, f_out)
    if f_lead > 0:
        draw_tri(dr, P3, (255, 255, 255), 5, frac=f_lead, dots=False)
    # demonstration 1: the measured region draws on across the
    # measurement sentence and the naming sentence (windows 4–5)
    f_reg = min(1.0, max(0.0, (t - w[3][0]) / (w[4][1] - w[3][0])))
    if f_reg > 0:
        draw_poly(dr, PTR, P, (24, 24, 30), 9, frac=f_reg)
        draw_poly(dr, PTR, P, (245, 245, 250), 4, frac=f_reg)
    if f_reg >= 1.0:
        lx, ly = P(0.30, 0.30)
        dr.text((lx + 2, ly + 2), "Pointer's gamut", font=F(FB, 22),
                fill=(24, 24, 30))
        dr.text((lx, ly), "Pointer's gamut", font=F(FB, 22), fill=FG)
    # demonstration 2: the grades — one triangle per grade sentence
    grades = [(SRGB, (255, 210, 60), "69.4%", 345, w[6]),
              (P3, (255, 255, 255), "86.9%", 397, w[7]),
              (R2020, (90, 200, 255), "99.9%", 449, w[8])]
    for tri, col, fig, gy, (a, b) in grades:
        if t > a:
            draw_tri(dr, tri, col, 5, frac=min(1, (t - a) / (b - a)),
                     dots=False)
        fa = ease((t - (a + 0.45 * (b - a))) / 0.35)
        if fa > 0:
            fc = tuple(int(BG[i] + (FG[i] - BG[i]) * fa) for i in range(3))
            dr.text((1010, gy + 3), fig, font=F(FR, 27), fill=fc)


# ---- Beat 2: chromaticity — sRGB triangle, then the larger P3 triangle ----
# Page complete from frame 1; the two triangle draw-ons are the
# demonstration.


def b2(dr, t, T):
    # all text present from frame 1
    dr.text((770, 150), "sRGB", font=F(FB, 40), fill=(255, 210, 60))
    coord_labels(dr, P3)
    dr.text((770, 220), "DCI-P3", font=F(FB, 46), fill=FG)
    dr.text((770, 285), "Introduced 2005 · DCI", font=F(FR, 27), fill=MUT)
    dr.text((770, 325), "Part of the DCDM spec", font=F(FR, 27), fill=MUT)
    dr.text((770, 385), "Theatrical distribution", font=F(FR, 27), fill=MUT)
    dr.text((770, 470), "Same idea — much more color", font=F(FB, 28), fill=ACC_TXT)
    dr.text((60, 665), "CIE 1931 chromaticity — x →, y ↑", font=F(FR, 22), fill=MUT)
    # demonstrations: the triangles draw on
    draw_tri(dr, SRGB, (255, 210, 60), 5, frac=min(1, t / 2.5))
    if t > 3.2:
        draw_tri(dr, P3, (255, 255, 255), 6, frac=min(1, (t - 3.2) / 3.0))


# ---- Beat 3: cinema screen -> phone/laptop, the Display P3 repackaging ----
def mini_tri(dr, cx, cy, s, col, frac=1.0):
    # triangle in a local box centred (cx,cy), half-size s, from xy coords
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
    return pts[:3]


def srgb_eotf(x):
    return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4


def b3(dr, t, T):
    # cinema screen (left) — present from frame 1
    dr.rounded_rectangle([70, 170, 520, 470], 10, outline=FG, width=4)
    dr.rectangle([70, 470, 520, 486], fill=(90, 90, 96))
    dr.text((150, 505), "Cinema screen", font=F(FB, 28), fill=FG)
    dr.text((150, 545), "DCI-P3 · dark theater", font=F(FR, 24), fill=MUT)
    # demonstration: the cinema triangle draws on, then travels across
    mini_tri(dr, 295, 320, 105, (255, 255, 255), frac=min(1, t / 2.5))
    u = ease((t - 3.0) / 5.0)
    if 3.0 < t < 8.2:
        cx = 295 + (905 - 295) * u
        mini_tri(dr, cx, 320, 105, ACC)
        dr.text((560, 180), "The same gamut →", font=F(FB, 28), fill=ACC_TXT)
    # phone + laptop (right) — present from frame 1, triangles included
    dr.rounded_rectangle([800, 190, 950, 500], 22, outline=FG, width=4)
    dr.rounded_rectangle([990, 250, 1210, 460], 8, outline=FG, width=4)
    dr.rectangle([1070, 460, 1130, 478], fill=(90, 90, 96))
    mini_tri(dr, 875, 330, 52, (255, 255, 255))
    mini_tri(dr, 1100, 355, 68, (255, 255, 255))
    dr.text((790, 545), "Display P3", font=F(FB, 32), fill=FG)
    dr.text((790, 590), "Apple · wide-gamut displays · D65",
            font=F(FR, 23), fill=MUT)
    # sRGB transfer curve sketch (top right) — complete from frame 1;
    # a marker sweeps it while the narration covers the transfer curve
    x0, y0, x1, y1 = 1005, 165, 1205, 65   # plot box (y0 bottom, y1 top)
    dr.line([x0, y0, x1, y0], fill=MUT, width=2)
    dr.line([x0, y0, x0, y1], fill=MUT, width=2)
    steps = 40
    pts = [(x0 + (i / steps) * (x1 - x0),
            y0 - srgb_eotf(i / steps) * (y0 - y1)) for i in range(steps + 1)]
    dr.line(pts, fill=(90, 200, 255), width=4)
    dr.text((995, 188), "sRGB transfer curve", font=F(FR, 21), fill=MUT)
    a2, b2w = WIN[3][1]
    if a2 <= t < b2w:
        xv = (t - a2) / (b2w - a2)
        mx = x0 + xv * (x1 - x0)
        my = y0 - srgb_eotf(xv) * (y0 - y1)
        dr.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=ACC)
    dr.text((70, 600), "Spec — SMPTE EG 432-1", font=F(FR, 24), fill=MUT)
    dr.text((330, 645), "The P3 on the spec sheet", font=F(FB, 28), fill=ACC_TXT)


# ---- Beat 4: same triangle, different white — the head-to-head ----
OX3, OY3, SC3 = 110, 655, 580


def P3m(x, y):
    return (OX3 + x * SC3, OY3 - y * SC3)


BASE3 = base_chroma(OX3, OY3, SC3)

def b4(dr, t, T):
    # all text and data present from frame 1
    dr.text((600, 118), "DCI-P3", font=F(FB, 42), fill=FG)
    dr.text((600, 176), "Display P3", font=F(FB, 42), fill=ACC_TXT)
    dr.text((600, 228), "One triangle — the same outline",
            font=F(FR, 25), fill=MUT)
    # white points on the diagram (small — the zoom below carries the detail)
    for (x, y), c in ((D65, (255, 255, 255)), (DCIW, GRN)):
        px, py = P3m(x, y)
        dr.ellipse([px - 8, py - 8, px + 8, py + 8], fill=c,
                   outline=(20, 20, 24), width=2)
    # magnified white-point inset — complete from frame 1
    cx, cy, r = 690, 420, 100
    dr.line([P3m(0.3135, 0.340)[0], P3m(0.3135, 0.340)[1], cx - 70, cy + 60],
            fill=MUT, width=2)
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BG,
               outline=FG, width=3)

    def zx(x):
        return cx + (x - 0.3135) * 3800

    def zy(y):
        return cy - (y - 0.340) * 3800
    dr.ellipse([zx(DCIW[0]) - 10, zy(DCIW[1]) - 10,
                zx(DCIW[0]) + 10, zy(DCIW[1]) + 10], fill=GRN)
    dr.ellipse([zx(D65[0]) - 10, zy(D65[1]) - 10,
                zx(D65[0]) + 10, zy(D65[1]) + 10], fill=(255, 255, 255))
    dr.text((zx(DCIW[0]) + 20, zy(DCIW[1]) - 12), "DCI", font=F(FB, 20),
            fill=GRN)
    dr.text((zx(D65[0]) + 20, zy(D65[1]) - 12), "D65", font=F(FB, 20),
            fill=FG)
    dr.text((600, 545), "DCI white (0.314, 0.351)", font=F(FR, 21), fill=GRN)
    dr.text((600, 578), "D65 (0.313, 0.329)", font=F(FR, 21), fill=FG)
    dr.text((600, 611), "White points, magnified", font=F(FR, 20), fill=MUT)
    # spec table (right): White point / Transfer / Lives in — all rows
    # present from frame 1
    rows = [
        ("White point", "DCI-P3 — theater white", "Display P3 — D65"),
        ("Transfer", "DCI-P3 — gamma 2.6", "Display P3 — sRGB curve"),
        ("Lives in", "DCI-P3 — DCP · cinema projector",
         "Display P3 — phone · monitor"),
    ]
    for i, (lab, a, b) in enumerate(rows):
        y = 300 + i * 118
        dr.text((880, y), lab, font=F(FB, 25), fill=ACC_TXT)
        dr.text((880, y + 34), a, font=F(FR, 23), fill=FG)
        dr.text((880, y + 66), b, font=F(FR, 23), fill=FG)
    dr.text((592, 670), "Same triangle — different white, different curve",
            font=F(FB, 25), fill=ACC_TXT)
    # demonstrations: one P3 triangle draws on; the second space's
    # outline lands exactly on top of it
    draw_tri_m(dr, P3, P3m, (255, 255, 255), 6, frac=min(1, t / (0.08 * T)))
    if t > 0.10 * T:
        draw_tri_m(dr, P3, P3m, ACC, 2,
                   frac=min(1, (t - 0.10 * T) / (0.10 * T)), dots=False)
    # X′Y′Z′ name chip (Dec 5, 2026 names audit): the narration says
    # "twelve-bit X Y Z" at word-share 35.0 s into this segment, but the
    # designation appeared nowhere in the visuals (only in captions).
    # Chip it in the empty top-left, clear of the locus, held past the
    # sentence, out before the "Display P3 runs at screen brightness"
    # passage ends.
    _a = ease((t - 35.0) / 0.35)
    if t > 39.5:
        _a = min(_a, 1 - ease((t - 39.5) / 0.6))
    name_chip(dr, 36, 48, 400, "X′Y′Z′", "12-bit · carried in the DCP",
              (255, 80, 110), _a)


# ---- Beat 5: the yardstick — P3 nested between sRGB and Rec. 2020 ----
# REWORKED Dec 5, 2026 (owner's no-front-running rule): the device
# coverage bars (laser-phosphor projector / QLED / Dolby Vision
# mastering) leaned on topics owned by later, unshipped episodes
# (Ep25 / Ep26 / Ep15+Ep19) and are gone. The beat now shows the scale
# itself: the three nested triangles on the same chromaticity diagram
# as beats 1 and 3 — sRGB inside P3 inside Rec. 2020 (both already
# covered: sRGB throughout, Rec. 2020 in Ep10). Legend text is present
# from frame 1 (visual standard 12); the triangles draw on in step
# with the sentences, and P3 takes an orange halo on the closing line.

def b5(dr, t, T):
    w = WIN[5]
    # all text present from frame 1
    dr.text((800, 200), "Rec. 2020", font=F(FB, 32), fill=(90, 200, 255))
    dr.text((800, 252), "DCI-P3", font=F(FB, 32), fill=FG)
    dr.text((800, 304), "sRGB", font=F(FB, 32), fill=(255, 210, 60))
    dr.text((800, 470), "P3 is the bar for wide color",
            font=F(FB, 28), fill=ACC_TXT)
    dr.text((60, 665), "CIE 1931 chromaticity — x →, y ↑",
            font=F(FR, 22), fill=MUT)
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
        render_long(4, b4, seg_dur(4), base=BASE3)
    if not only or 5 in only:
        render_long(5, b5, seg_dur(5), base=BASE)
    print("all animated clips done")


if __name__ == "__main__":
    main()
