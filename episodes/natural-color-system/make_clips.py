"""Animated clips for the Natural Color System episode — What is the
Natural Color System? (1280x720), Episode 125, Color Spaces and
Models atlas.

Created Dec 30, 2026, in the Dec 29-30 pipeline pattern (CIELAB pilot
machinery). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json. Flat 2D on a dark panel (Dec 28, 2026
standard); the geometry is the real NCS geometry:

  Beat 1 — the six elementary colors (W, S, Y, R, G, B) and Hering's
  three opponent pairs; the exclusivity rule (no reddish-green, no
  bluish-yellow) drawn as crossed gradient bars.
  Beat 2 — one real notation decoded step by step: NCS S 2030-Y90R.
  S = Second Edition; blackness 20; chromaticness 30; whiteness
  100 - 20 - 30 = 50; hue Y90R = 90% toward red. The closing swatch
  is the nuance mix of those exact percentages.
  Beat 3 — the double cone (white apex, black apex, hue circle at
  the equator, Y/R/B/G at the quarters) and the constant-hue
  triangle (W-S-C) with the 2030 point plotted barycentrically
  from w 50 / s 20 / c 30.
  Beat 4 — Sweden: the developers, SS 19102, the Judd Award,
  architecture/paint use, the Munsell contrast, and the Swedish
  flag with its official NCS notations (0580-Y10R, 4055-R95B).
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (10, 10, 14); FG = (240, 240, 235); MUT = (172, 172, 168)
HDR_CLEAR = 3.0   # header pill holds the headline line until ~2.9 s (Dec 27 gate)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255); PURPLE = (190, 120, 255)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.47, 2: 0.29, 3: 0.4}
_SEG_DUR_CACHE = {}

def seg_dur(idx):
    if idx in _SEG_DUR_CACHE:
        return _SEG_DUR_CACHE[idx]
    p = os.path.join(HERE, "audio-umbrella", f"beat{idx}.mp3")
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", p],
                         capture_output=True, text=True)
    d = float(json.loads(out.stdout)["format"]["duration"]) / ATEMPO \
        + TAIL_PAD.get(idx, 0.0)
    _SEG_DUR_CACHE[idx] = d
    return d

_ANCH = {}
def anchors(idx):
    if idx not in _ANCH:
        tj = json.load(open(os.path.join(HERE, "timings.json")))
        _ANCH[idx] = [s["start"] for s in tj["beats"][idx - 1]["sentences"]]
    return _ANCH[idx]

def render(idx, fn):
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    fd = os.path.join(FRAMES, f"beat{idx}"); os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd):
        os.remove(os.path.join(fd, old))
    for k in range(n):
        fn(k / FPS).convert("RGB").save(os.path.join(fd, f"{k:04d}.png"))
        if k % 300 == 0:
            print(f"  beat{idx} frame {k}/{n}", flush=True)
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(fd, "%04d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out, f"({n} frames, {n / FPS:.2f}s)")

_scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))

def text_a(im, xy, text, font, fill, alpha=1.0, anchor=None):
    if alpha <= 0: return
    if alpha >= 0.999 and anchor is None:
        ImageDraw.Draw(im).text(xy, text, font=font, fill=fill); return
    bb = _scratch.textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0] + 4, bb[3] - bb[1] + 4
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-bb[0] + 2, -bb[1] + 2), text, font=font,
                             fill=fill + (255,))
    tmp.putalpha(tmp.split()[3].point(lambda v: int(v * alpha)))
    x, y = xy
    if anchor == "mm":
        x, y = x - w / 2 + 2, y - h / 2 + 2
    elif anchor == "rm":
        x, y = x - w + 2, y - h / 2 + 2
    elif anchor == "lm":
        x, y = x + 2, y - h / 2 + 2
    im.alpha_composite(tmp, (int(x) - 2, int(y) - 2))

def _band_fit(im, y, s, alpha, size=26, max_w=1170):
    sz = size
    while sz > 17 and tw(F(FB, sz), s) > max_w:
        sz -= 1
    text_a(im, (W / 2, y), s, F(FB, sz), FG, alpha, anchor="mm")

def tw(font, text):
    return _scratch.textlength(text, font=font)

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def _bottom_band():
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 515: a = 0.0
        elif y < 575: a = (y - 515) / 60.0
        elif y <= 640: a = 1.0
        elif y < 675: a = 1.0 - (y - 640) / 35.0
        else: a = 0.0
        prof[y] = a * 120.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")

BAND = _bottom_band()

def _paste_band(im, a):
    if a <= 0: return
    band = BAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))

_TJ = None

def word_start(idx, s, w):
    """Fitted onset of DISPLAY word w of sentence s (0-based) of beat
    idx (1-based), from timings.json word_starts — chips land on the
    spoken word, per the series chip rule."""
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]

def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    if sub:
        text_a(im, (cx, box[1] + 34), title, F(FB, 30), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, F(FR, 19), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, F(FB, 32), title_col, alpha, anchor="mm")

def _swatch(dr, box, rgb, edge=EDGE, width=2):
    dr.rounded_rectangle(box, 10, fill=rgb, outline=edge, width=width)

# The six elementary colors (display approximations for the diagrams).
EL = [("W", "White", (245, 245, 240)), ("S", "Black", (22, 22, 26)),
      ("Y", "Yellow", (255, 210, 0)), ("R", "Red", (228, 42, 32)),
      ("G", "Green", (0, 158, 72)), ("B", "Blue", (30, 92, 220))]
ELD = {k: (n, c) for k, n, c in EL}

# The decoded color of S 2030-Y90R as the nuance mix of its own
# percentages: 50% white + 20% black + 30% full hue (Y90R full color).
_FULL_Y90R = (235, 70, 35)
DECODED = tuple(int(round(0.50 * w + 0.20 * s + 0.30 * f))
                for w, s, f in zip((245, 245, 240), (20, 20, 20),
                                   _FULL_Y90R))

# ==================================================================
# BEAT 1 — Six Elementary Colors
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[4]:
        text_a(im, (96, 84), "Six elementary colors", f_big, FG,
               ease((t - HDR_CLEAR) / 0.8))
        for i, (k, name, rgb) in enumerate(EL):
            x = 70 + i * 195
            _swatch(dr, [x, 240, x + 170, 420], rgb)
            if t >= A[3]:
                a = ease((t - A[3]) / 0.6)
                col = (20, 20, 24) if k in ("W", "Y") else FG
                text_a(im, (x + 85, 330), k, F(FB, 54), col, a, anchor="mm")
                text_a(im, (x + 85, 462), name, f_lab, FG, a, anchor="mm")
        if t >= A[2]:
            text_a(im, (640, 560), "Ewald Hering — the 1870s", f_lab, GOLD,
                   ease((t - A[2]) / 0.6), anchor="mm")
        return im
    if t < A[5]:
        text_a(im, (96, 84), "Three opponent pairs", f_big, FG,
               ease((t - A[4]) / 0.6))
        pairs = [("W", "S"), ("G", "R"), ("Y", "B")]
        for i, (a, b) in enumerate(pairs):
            y = 190 + i * 160
            for j, k in enumerate((a, b)):
                x = 240 + j * 560
                _swatch(dr, [x, y, x + 240, y + 110], ELD[k][1])
                col = (20, 20, 24) if k in ("W", "Y") else FG
                text_a(im, (x + 120, y + 55), k, F(FB, 44), col, 1.0,
                       anchor="mm")
            text_a(im, (640, y + 55), "against", f_lab, MUT, 1.0,
                   anchor="mm")
            text_a(im, (1050, y + 55), ELD[a][0] + " – " + ELD[b][0],
                   f_sm, MUT, 1.0, anchor="lm")
        return im
    # exclusivity: crossed gradient bars
    text_a(im, (96, 84), "Opponent means exclusive", f_big, FG,
           ease((t - A[5]) / 0.6))
    for i, (c1, c2, lab) in enumerate([
            ((0, 158, 72), (228, 42, 32), "No Reddish-Green"),
            ((255, 210, 0), (30, 92, 220), "No Bluish-Yellow")]):
        y = 230 + i * 170
        for px in range(760):
            dr.line([260 + px, y, 260 + px, y + 84],
                    fill=mix(c1, c2, px / 759))
        dr.rounded_rectangle([260, y, 1020, y + 84], 10, outline=EDGE,
                             width=2)
        dr.line([260, y, 1020, y + 84], fill=FG, width=6)
        dr.line([260, y + 84, 1020, y], fill=FG, width=6)
        text_a(im, (640, y + 122), lab, f_lab, FG, 1.0, anchor="mm")
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "Every color is described by resemblance",
                  ease((t - A[6]) / 0.6))
    return im

# ==================================================================
# BEAT 2 — Reading a Notation
# ==================================================================
_SEGS = [("NCS ", MUT), ("S", GOLD), ("20", CYAN), ("30", GOLD),
         ("-", MUT), ("Y90R", (255, 150, 80))]

def _notation(im, dr, hi=None):
    f = F(FB, 64)
    widths = [tw(f, s) for s, _ in _SEGS]
    x = (W - sum(widths)) / 2
    for i, ((s, col), wdt) in enumerate(zip(_SEGS, widths)):
        if hi == i:
            dr.rounded_rectangle([x + 1, 170, x + wdt - 1, 256], 10,
                                 outline=col, width=3)
        text_a(im, (x, 196), s, f, col, 1.0)
        x += wdt
    return

def _bar(im, dr, box, frac, col, lab):
    dr.rounded_rectangle(box, 8, outline=EDGE, width=2)
    wdt = (box[2] - box[0]) * frac
    if wdt > 4:
        dr.rounded_rectangle([box[0], box[1], box[0] + wdt, box[3]], 8,
                             fill=col)
    text_a(im, ((box[0] + box[2]) / 2, box[3] + 30), lab, F(FR, 21), MUT,
           1.0, anchor="mm")

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (96, 84), "Reading a notation", f_big, FG,
           ease((t - HDR_CLEAR) / 0.8))
    if t < A[1]:
        _notation(im, dr)
        text_a(im, (640, 420), "A resemblance description, written as a code",
               f_lab, FG, ease((t - HDR_CLEAR) / 0.8), anchor="mm")
        return im
    if t < A[2]:
        _notation(im, dr, hi=1)
        _chip(im, dr, (290, 360, 990, 470), "S — Second Edition",
              "The Standard Atlas Set — 1,950 Colors",
              ease((t - A[1]) / 0.6))
        return im
    if t < A[3]:
        _notation(im, dr, hi=2)
        _chip(im, dr, (290, 340, 990, 436), "20 — Blackness s",
              "How Strongly the Color Resembles Black",
              ease((t - A[2]) / 0.6), title_col=CYAN)
        _bar(im, dr, [290, 500, 990, 536], 0.20, CYAN, "20 of 100")
        return im
    if t < A[4]:
        _notation(im, dr, hi=3)
        _chip(im, dr, (290, 340, 990, 436), "30 — Chromaticness c",
              "Share of the Full, Strongest Color of the Hue",
              ease((t - A[3]) / 0.6))
        _bar(im, dr, [290, 500, 990, 536], 0.30, GOLD, "30 of 100")
        return im
    if t < A[5]:
        _notation(im, dr)
        text_a(im, (640, 400), "Whiteness  w = 100 − 20 − 30 = 50",
               F(FB, 44), FG, ease((t - A[4]) / 0.6), anchor="mm")
        _bar(im, dr, [290, 480, 990, 516], 0.50, (230, 230, 225),
             "Whiteness w = 50 — Half White, by Resemblance")
        return im
    if t < A[6]:
        _notation(im, dr, hi=5)
        # hue split bar: yellow -> red, marker at 90%
        x0, x1, y = 240, 1040, 420
        for px in range(x1 - x0):
            dr.line([x0 + px, y, x0 + px, y + 56],
                    fill=mix((255, 210, 0), (228, 42, 32), px / (x1 - x0)))
        dr.rounded_rectangle([x0, y, x1, y + 56], 8, outline=EDGE, width=2)
        mx = x0 + 0.90 * (x1 - x0)
        dr.line([mx, y - 16, mx, y + 72], fill=FG, width=4)
        text_a(im, (x0, y - 44), "Y — Yellow", f_lab, GOLD, 1.0)
        text_a(im, (x1, y - 44), "R — Red", f_lab, RED, 1.0, anchor="rm")
        text_a(im, (mx, y + 108), "Y90R — 90% Toward Red", f_lab, FG,
               1.0, anchor="mm")
        return im
    # read-back: the decoded swatch with its nuance bars
    _notation(im, dr)
    _swatch(dr, [140, 330, 420, 560], DECODED)
    text_a(im, (280, 596), "The nuance mix of its own numbers", f_sm, MUT,
           1.0, anchor="mm")
    text_a(im, (480, 356), "A light, muted orange-red", f_lab, FG, 1.0)
    _bar(im, dr, [480, 410, 1140, 442], 0.50, (230, 230, 225),
         "Whiteness 50")
    _bar(im, dr, [480, 486, 1140, 518], 0.20, CYAN, "Blackness 20")
    _bar(im, dr, [480, 562, 1140, 594], 0.30, GOLD, "Chromaticness 30")
    return im

# ==================================================================
# BEAT 3 — The Double Cone
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (96, 84), "The double cone", f_big, FG,
           ease((t - HDR_CLEAR) / 0.8))
    # ---- left: the double cone, cross-section ----
    wx, wy = 330, 168          # white apex
    sx, sy = 330, 572          # black apex
    ey = 370                   # equator height
    ex0, ex1 = 140, 520
    dr.polygon([(wx, wy), (ex0, ey), (ex1, ey)], outline=FG, width=3)
    dr.polygon([(sx, sy), (ex0, ey), (ex1, ey)], outline=FG, width=3)
    # equator hue band (Y -> R -> B -> G around the circle, flattened)
    stops = [(255, 210, 0), (228, 42, 32), (30, 92, 220), (0, 158, 72),
             (255, 210, 0)]
    for px in range(ex0, ex1):
        u = (px - ex0) / (ex1 - ex0) * 4
        i = min(3, int(u))
        dr.line([px, ey - 7, px, ey + 7], fill=mix(stops[i], stops[i + 1],
                                                   u - i))
    dr.ellipse([wx - 11, wy - 11, wx + 11, wy + 11], fill=(245, 245, 240),
               outline=EDGE, width=2)
    dr.ellipse([sx - 11, sy - 11, sx + 11, sy + 11], fill=(22, 22, 26),
               outline=FG, width=2)
    text_a(im, (wx - 24, wy), "W — White", f_lab, FG, 1.0, anchor="rm")
    text_a(im, (sx, sy + 42), "S — Black", f_lab, FG, 1.0, anchor="mm")
    if t < A[4]:
        # ---- hue circle (top view), quarters ----
        cx, cy, r = 900, 380, 150
        dr.ellipse([cx - r, cy - r, cx + r, cy + r], outline=EDGE, width=3)
        for k in range(72):
            ang = 2 * math.pi * k / 72 - math.pi / 2
            i = k * 4 // 72
            col = mix(stops[i % 4], stops[i % 4 + 1], (k * 4 % 72) / 72 * 4 % 1)
            x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
            dr.ellipse([x - 7, y - 7, x + 7, y + 7], fill=col)
        for k, (dx, dy, lab) in enumerate([
                (0, -1, "Y"), (1, 0, "R"), (0, 1, "B"), (-1, 0, "G")]):
            x, y = cx + dx * r, cy + dy * r
            dr.ellipse([x - 17, y - 17, x + 17, y + 17], fill=ELD[lab][1],
                       outline=FG, width=2)
            col = (20, 20, 24) if lab == "Y" else FG
            text_a(im, (x, y), lab, F(FB, 24), col, 1.0, anchor="mm")
        text_a(im, (cx, cy + r + 44), "The hue circle — four at the quarters",
               f_sm, MUT, 1.0, anchor="mm")
        if t >= A[3]:
            ang = -math.pi / 2 + 0.90 * (math.pi / 2)
            x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
            dr.ellipse([x - 12, y - 12, x + 12, y + 12], outline=GOLD,
                       width=4)
            text_a(im, (cx, cy - r - 66), "Y90R — nine tenths from Y to R",
                   f_lab, GOLD, ease((t - A[3]) / 0.6), anchor="mm")
        return im
    # ---- right: the constant-hue triangle ----
    Wt, St, Ct = (730, 180), (730, 560), (1150, 370)
    dr.polygon([Wt, St, Ct], outline=FG, width=3)
    # faint nuance grid: lines of constant blackness / chromaticness
    for f_ in (0.25, 0.5, 0.75):
        p1 = (Wt[0] + (St[0] - Wt[0]) * f_, Wt[1] + (St[1] - Wt[1]) * f_)
        p2 = (Wt[0] + (Ct[0] - Wt[0]) * f_, Wt[1] + (Ct[1] - Wt[1]) * f_)
        dr.line([p1, p2], fill=EDGE, width=1)
        p3 = (St[0] + (Ct[0] - St[0]) * f_, St[1] + (Ct[1] - St[1]) * f_)
        p4 = (Wt[0] + (Ct[0] - Wt[0]) * f_, Wt[1] + (Ct[1] - Wt[1]) * f_)
        dr.line([p3, p4], fill=EDGE, width=1)
    for (x, y), lab, col in [(Wt, "W", FG), (St, "S", FG), (Ct, "C", GOLD)]:
        text_a(im, (x + (26 if lab == "C" else -26), y), lab, F(FB, 30),
               col, 1.0, anchor="mm")
    text_a(im, (940, 130), "One hue page — the triangle", f_lab, FG, 1.0,
           anchor="mm")
    text_a(im, (1150, 420), "Full color", f_sm, MUT, 1.0, anchor="mm")
    if t >= A[5]:
        px = 0.50 * Wt[0] + 0.20 * St[0] + 0.30 * Ct[0]
        py = 0.50 * Wt[1] + 0.20 * St[1] + 0.30 * Ct[1]
        dr.ellipse([px - 13, py - 13, px + 13, py + 13], fill=DECODED,
                   outline=FG, width=3)
        text_a(im, (px + 24, py - 30), "S 2030-Y90R", F(FB, 24), GOLD,
               ease((t - A[5]) / 0.6))
        text_a(im, (px + 24, py + 4), "s 20 · c 30 · w 50", f_sm, MUT,
               ease((t - A[5]) / 0.6))
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 640, "Three coordinates, all read by eye",
                  ease((t - A[6]) / 0.6))
    return im

# ==================================================================
# BEAT 4 — Where It Lives
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Developed in Sweden, from 1964", f_big, FG,
               ease((t - HDR_CLEAR) / 0.8))
        panel_box(dr, [190, 220, 1090, 330])
        text_a(im, (640, 275), "Anders Hård · Lars Sivik · Gunnar Tonnquist",
               f_lab, FG, 1.0, anchor="mm")
        if t >= A[1]:
            _chip(im, dr, (140, 400, 620, 510), "SS 19102",
                  "The Swedish National Standard", ease((t - A[1]) / 0.6),
                  title_col=CYAN)
            _chip(im, dr, (660, 400, 1140, 510), "The Judd Award",
                  "For the NCS Work — 1997", ease((t - A[1] - 0.4) / 0.6))
        return im
    if t < A[4]:
        text_a(im, (96, 84), "Its home ground: architecture and paint",
               f_big, FG, ease((t - A[2]) / 0.6))
        w_a = word_start(4, 2, 4)    # "architecture"
        w_p = word_start(4, 2, 6)    # "paint:"
        w_i = word_start(4, 2, 11)   # "interiors"
        chips = [(w_a, (110, 230, 430, 340), "Architecture",
                  "Walls and facades"),
                 (w_p, (480, 230, 800, 340), "Paint",
                  "Specified by notation"),
                 (w_i, (850, 230, 1170, 340), "Interiors",
                  "Across Scandinavia")]
        for w0, box, ti, su in chips:
            if t >= w0:
                _chip(im, dr, box, ti, su, ease((t - w0) / 0.6))
        if t >= A[3]:
            _paste_band(im, ease((t - A[3]) / 0.6))
            _band_fit(im, 610, "No instrument needed — describe what you see",
                      ease((t - A[3]) / 0.6))
        return im
    if t < A[5]:
        text_a(im, (96, 84), "Two roads to a perceptual system", f_big, FG,
               ease((t - A[4]) / 0.6))
        _chip(im, dr, (140, 240, 620, 380), "Munsell",
              "Measured Chips, Arranged", ease((t - A[4]) / 0.6),
              title_col=CYAN)
        _chip(im, dr, (660, 240, 1140, 380), "NCS",
              "Resemblance, Described", ease((t - A[4] - 0.4) / 0.6))
        return im
    # the Swedish flag, specified in NCS
    text_a(im, (96, 84), "Even the flag is specified in it", f_big, FG,
           ease((t - A[5]) / 0.6))
    fx, fy, fw, fh = 150, 230, 480, 300
    blue, yel = (0, 106, 167), (254, 204, 0)
    dr.rectangle([fx, fy, fx + fw, fy + fh], fill=blue)
    dr.rectangle([fx + 150, fy, fx + 204, fy + fh], fill=yel)
    dr.rectangle([fx, fy + 123, fx + fw, fy + 177], fill=yel)
    dr.rectangle([fx, fy, fx + fw, fy + fh], outline=EDGE, width=2)
    _swatch(dr, [720, 250, 800, 330], yel)
    text_a(im, (820, 290), "Yellow — 0580-Y10R", f_lab, FG, 1.0,
           anchor="lm")
    _swatch(dr, [720, 380, 800, 460], blue)
    text_a(im, (820, 420), "Blue — 4055-R95B", f_lab, FG, 1.0,
           anchor="lm")
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 640, "Next: ICtCp — spaces built for signals",
                  ease((t - A[6]) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
