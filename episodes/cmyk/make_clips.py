#!/usr/bin/env python3
"""Render the four cinematic beats for 'What is CMYK?' (Ep84).

Generated photographic plates (offset press, halftone rosettes) carry the
scene beats; the rest is drawn programmatically in the series' dark-suite
register: four ink films stacking on white paper, growing halftone dots,
the eight flat colors, the muddy-CMY versus K-black fork, rich black,
and the RGB-to-CMYK territory loss. Chips land on the spoken word via
timings.json word starts.
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels

W, H = 1280, 720
FPS = 30
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_TITLE = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 44)
F_MID = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 30)
F_SMALL = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans.ttf", 26)
F_CHIP = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 27)
F_TINY = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans.ttf", 21)
F_BIG = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 52)

TIM = json.load(open(os.path.join(HERE, "timings.json")))

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def ease(x):
    x = clamp(x); return x * x * (3 - 2 * x)

def lerp(a, b, t):
    return a + (b - a) * t

def blend(base, fg, m):
    return Image.blend(base, fg, clamp(m))

def take_dur(idx):
    p = os.path.join(HERE, "audio-umbrella", f"beat{idx}.mp3")
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "csv=p=0", p],
                         capture_output=True, text=True).stdout.strip()
    return float(out) / TIM["atempo"]

def seg_dur(idx):
    return take_dur(idx) + panels.TAIL_PAD.get(idx, 0.0)

def anchors(idx):
    return [s["start"] for s in TIM["beats"][idx - 1]["sentences"]]

def word_start(idx, sent_i, word_i):
    return TIM["beats"][idx - 1]["sentences"][sent_i]["word_starts"][word_i]

def fadein(t, t0, dur=0.7):
    return ease((t - t0) / dur)

HDR_CLEAR = 3.0  # header pill occupies the top zone until ~2.9 s (M1)


def hdr_gate(t):
    return ease((t - (HDR_CLEAR - 0.4)) / 0.6)


BG = (13, 14, 17)
PAPER = (238, 234, 224)

def base_bg():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(5):
        d.line([(0, 120 + i * 130), (W, 60 + i * 130)],
               fill=(255, 255, 255, 5), width=1)
    return img

def txt(d, xy, s, font, fill, anchor="la"):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)

def _pill(d, box, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=fill,
                        outline=outline, width=width)

def _chip(img, cx, cy, s, t, t0, sub=None):
    if t < t0:
        return img
    a = fadein(t, t0, 0.45)
    d = ImageDraw.Draw(img, "RGBA")
    tw = d.textlength(s, font=F_CHIP)
    pad = 22
    w, h = tw + pad * 2, 52
    box = [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2]
    _pill(d, box, (24, 26, 31, int(235 * a)),
          outline=(200, 205, 215, int(120 * a)), width=1)
    txt(d, (cx, cy + (2 if not sub else -8)), s, F_CHIP,
        (232, 234, 238, int(255 * a)), anchor="mm")
    if sub:
        tw2 = d.textlength(sub, font=F_TINY)
        txt(d, (cx, cy + 20), sub, F_TINY, (168, 173, 183, int(255 * a)),
            anchor="mm")
    return img

BAND = (24, 26, 31)

def _band(img, cx, cy, lines, t, t0, fonts=None, fills=None, gap=44):
    if t < t0:
        return img
    a = fadein(t, t0, 0.6)
    fonts = fonts or [F_MID] * len(lines)
    fills = fills or [(232, 234, 238)] * len(lines)
    d = ImageDraw.Draw(img, "RGBA")
    widths = [d.textlength(s, font=f) for s, f in zip(lines, fonts)]
    w = max(widths) + 72
    h = gap * len(lines) + 34
    box = [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2]
    d.rounded_rectangle(box, radius=14, fill=(*BAND, int(228 * a)))
    for i, (s, f, fl) in enumerate(zip(lines, fonts, fills)):
        txt(d, (cx, cy - h / 2 + 17 + gap * i + gap / 2), s, f,
            (*fl, int(255 * a)), anchor="mm")
    return img

def _topband(img, s, t, t0, sub=None):
    if t < t0:
        return img
    a = fadein(t, t0, 0.6)
    d = ImageDraw.Draw(img, "RGBA")
    tw = d.textlength(s, font=F_MID)
    w = tw + 64
    h = 78 if sub else 62
    d.rounded_rectangle([W / 2 - w / 2, 26, W / 2 + w / 2, 26 + h], radius=12,
                        fill=(*BAND, int(225 * a)))
    txt(d, (W / 2, 26 + (30 if sub else h / 2)), s, F_MID,
        (232, 234, 238, int(255 * a)), anchor="mm")
    if sub:
        txt(d, (W / 2, 26 + 56), sub, F_TINY,
            (168, 173, 183, int(255 * a)), anchor="mm")
    return img

def _darken(img, m):
    if m <= 0:
        return img
    black = Image.new("RGB", (W, H), (0, 0, 0))
    return Image.blend(img, black, clamp(m) * 0.45)

class PlateReader:
    def __init__(self, path):
        self.path = path
        self.cache = {}
        self.dur = float(subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", path], capture_output=True,
            text=True).stdout.strip())
        self.n = int(self.dur * 24)

    def frame(self, t):
        idx = int(t * 24) % (2 * self.n)
        if idx >= self.n:
            idx = 2 * self.n - 1 - idx
        if idx not in self.cache:
            if len(self.cache) > 240:
                self.cache.clear()
            p = subprocess.run(
                ["ffmpeg", "-v", "error", "-ss", f"{idx / 24:.3f}", "-i",
                 self.path, "-frames:v", "1", "-f", "image2pipe", "-vcodec",
                 "ppm", "-"], capture_output=True)
            self.cache[idx] = Image.frombytes(
                "RGB", (1280, 720), p.stdout[15:])
        return self.cache[idx].copy()

PLATE_PRESS = PlateReader(os.path.join(HERE, "clips", "plate-press.mp4"))
PLATE_HALFTONE = PlateReader(os.path.join(HERE, "clips", "plate-halftone.mp4"))

CYAN = (0, 174, 239)
MAGENTA = (236, 0, 140)
YELLOW = (255, 242, 0)
BLACK = (35, 31, 32)

def sub3(a, b):
    """Subtractive multiply of two rgb triples (0..255)."""
    return tuple(int(x * y / 255) for x, y in zip(a, b))

WHITE3 = (255, 255, 255)
C3 = sub3(WHITE3, (160, 235, 255))
M3 = sub3(WHITE3, (255, 170, 220))
Y3 = sub3(WHITE3, (255, 245, 170))
K3 = (70, 66, 64)

def ink_films(img, x0, y0, w, h, passes, t, t0):
    """Four ink films stacking on white paper; passes = list of
    (color, frac) revealed one at a time starting at t0."""
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=10, fill=PAPER)
    col = WHITE3
    layer_h = h / 4
    names = [("C", C3), ("M", M3), ("Y", Y3), ("K", K3)]
    for i, (frac, name_col) in enumerate(zip(passes, names)):
        if frac <= 0:
            continue
        name, c = name_col
        ly = y0 + h - layer_h * (i + 1)
        d.rounded_rectangle([x0 + 8, ly + 4, x0 + 8 + (w - 16) * frac,
                             ly + layer_h - 4], radius=6, fill=(*c, 235))
        col = sub3(col, c)
        txt(d, (x0 - 26, ly + layer_h / 2), name, F_MID,
            (210, 214, 220, 255), anchor="mm")
    return col

# ---------------------------------------------------------------- beat 1
def beat1(t, dur):
    A = anchors(1)
    img = PLATE_PRESS.frame(t)
    img = _darken(img, 0.25)
    d = ImageDraw.Draw(img, "RGBA")
    if t >= A[2]:
        scene = base_bg()
        passes = [clamp((t - A[2] - i * 1.1) / 1.0) for i in range(4)]
        col = ink_films(scene, 330, 210, 620, 300, passes, t, A[2])
        d2 = ImageDraw.Draw(scene, "RGBA")
        txt(d2, (W / 2, 150), "Four Films on White Paper", F_TITLE,
            (232, 234, 238), anchor="mm")
        if passes[3] > 0.9:
            txt(d2, (W / 2, 560), "No ink at all is the white of the sheet",
                F_SMALL, (190, 195, 203), anchor="mm")
        img = blend(img, scene, fadein(t, A[2], 0.6))
    if t >= A[4]:
        img = blend(img, PLATE_PRESS.frame(t), 0.0)
        img = _darken(img, 0.2)
    img = _chip(img, W / 2, 620, "Four-color process", t,
                word_start(1, 5, 9), sub="C  ·  M  ·  Y  ·  K")
    return img

# ---------------------------------------------------------------- beat 2
def dot_field(img, cx, cy, cell, n, frac, color, t, t0):
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([cx - cell * n / 2 - 16, cy - cell * n / 2 - 16,
                         cx + cell * n / 2 + 16, cy + cell * n / 2 + 16],
                        radius=10, fill=PAPER)
    rmax = cell * 0.62
    for gy in range(n):
        for gx in range(n):
            lt = (gx + gy) / (2 * n - 2)
            f = clamp(frac * 1.6 - lt * 0.7)
            r = rmax * math.sqrt(max(f, 0.0))
            if r < 0.8:
                continue
            x = cx + (gx - (n - 1) / 2) * cell
            y = cy + (gy - (n - 1) / 2) * cell
            d.ellipse([x - r, y - r, x + r, y + r], fill=(*color, 255))
    return img

EIGHT = [("White", (245, 242, 235)), ("Cyan", C3), ("Magenta", M3),
         ("Yellow", Y3), ("Red", sub3(M3, Y3)), ("Green", sub3(C3, Y3)),
         ("Blue", sub3(C3, M3)), ("Near black", sub3(sub3(C3, M3), Y3))]

def beat2(t, dur):
    A = anchors(2)
    img = PLATE_HALFTONE.frame(t)
    img = _darken(img, 0.3)
    if A[3] <= t < A[5]:
        scene = base_bg()
        frac = clamp((t - A[3]) / max(A[4] - A[3], 0.1)) * 0.45
        scene = dot_field(scene, W / 2, 380, 34, 13, frac + 0.08,
                          (236, 0, 140), t, A[3])
        d = ImageDraw.Draw(scene, "RGBA")
        txt(d, (W / 2, 110), "Dots, Not Washes", F_TITLE,
            (232, 234, 238), anchor="mm")
        img = blend(img, scene, fadein(t, A[3], 0.5))
        img = _chip(img, W / 2, 640, "Halftoning", t, word_start(2, 4, 0),
                    sub="Dot size carries the tone")
    if A[5] <= t < A[7]:
        scene = base_bg()
        d = ImageDraw.Draw(scene, "RGBA")
        txt(d, (W / 2, 100), "Eight Flat Colors from Three Inks", F_TITLE,
            (232, 234, 238), anchor="mm")
        for i, (name, c) in enumerate(EIGHT):
            x = 150 + (i % 4) * 260
            y = 190 + (i // 4) * 220
            a = fadein(t, A[5] + i * 0.35, 0.4)
            if a <= 0:
                continue
            d.rounded_rectangle([x, y, x + 210, y + 130], radius=8,
                                fill=(*c, int(255 * a)))
            txt(d, (x + 105, y + 158), name, F_SMALL,
                (200, 204, 212, int(255 * a)), anchor="mm")
        img = blend(img, scene, fadein(t, A[5], 0.5))
    if t >= A[7]:
        img = _darken(PLATE_HALFTONE.frame(t), 0.25)
        img = _chip(img, W / 2, 620, "Rosettes", t, word_start(2, 7, 9),
                    sub="The three dot grids interlock")
    return img

# ---------------------------------------------------------------- beat 3
def beat3(t, dur):
    A = anchors(3)
    img = base_bg()
    d = ImageDraw.Draw(img, "RGBA")
    # muddy CMY stack vs K black
    muddy = sub3(sub3(C3, M3), Y3)
    p = clamp((t - A[0]) / 1.2)
    d.rounded_rectangle([140, 220, 560, 470], radius=10,
                        fill=(*muddy, int(255 * p)))
    txt(d, (350, 190), "C + M + Y", F_MID, (210, 214, 220), anchor="mm")
    txt(d, (350, 510), "A muddy brown, not a black", F_SMALL,
        (190, 195, 203), anchor="mm")
    p2 = clamp((t - A[1]) / 1.2)
    d.rounded_rectangle([720, 220, 1140, 470], radius=10,
                        fill=(30, 28, 28, int(255 * p2)))
    txt(d, (930, 190), "K alone", F_MID, (210, 214, 220), anchor="mm")
    txt(d, (930, 510), "One honest black", F_SMALL,
        (190, 195, 203), anchor="mm")
    if A[2] <= t < A[3]:
        img = _band(img, W / 2, 620,
                    ["Three charges against the CMY black:",
                     "It soaks the sheet  ·  It fringes fine detail  ·  It costs"],
                    t, A[2], fonts=[F_SMALL, F_TINY])
    if t < A[4]:
        img = _chip(img, W / 2, 110, "K — the key plate", t,
                    word_start(3, 3, 7),
                    sub="The plate the others register to")
    if t >= A[4]:
        img = _band(img, W / 2, 620,
                    ["Rich black: black ink over a bed of CMY",
                     "Deeper darks where a picture wants them"],
                    t, A[4], fonts=[F_SMALL, F_TINY])
        img = _chip(img, W / 2, 110, "Rich black", t, word_start(3, 4, 17))
    return img

# ---------------------------------------------------------------- beat 4
def beat4(t, dur):
    A = anchors(4)
    img = base_bg()
    d = ImageDraw.Draw(img, "RGBA")
    # two territories: the screen's larger, the press's smaller, offset
    cx, cy = W / 2, 380
    pr = clamp((t - A[1]) / 1.4)
    d.ellipse([cx - 330 * pr, cy - 210 * pr, cx + 330 * pr, cy + 210 * pr],
              outline=(120, 200, 255, 200), width=3)
    txt(d, (cx - 280, cy - 220), "The screen's territory (RGB)", F_SMALL,
        (150, 205, 255), anchor="mm")
    pr2 = clamp((t - A[2]) / 1.4)
    d.ellipse([cx - 215 * pr2 + 60, cy - 140 * pr2 + 25,
               cx + 215 * pr2 + 60, cy + 140 * pr2 + 25],
              outline=(255, 170, 90, 220), width=3)
    if t < A[5]:
        txt(d, (cx + 130, cy + 235), "The press's territory (CMYK)",
            F_SMALL, (255, 190, 120), anchor="mm")
    if t >= A[5]:
        img = _band(img, W / 2, 640,
                    ["A saturated screen green has no press equivalent —",
                     "the conversion serves its nearest printable neighbor"],
                    t, A[5], fonts=[F_SMALL, F_TINY])
    img = _chip(img, W / 2, 110, "ICC profiles", t, word_start(4, 3, 11),
                sub="The treaty, written down")
    if t >= A[7]:
        img = _chip(img, W / 2, 180, "Extended-gamut printing", t, A[7],
                    sub="Orange and green inks join the set")
    return img

BEATS = {1: beat1, 2: beat2, 3: beat3, 4: beat4}

def render(idx, fn):
    dur = seg_dur(idx)
    n = int(dur * FPS)
    out = os.path.join(HERE, "clips", f"beat{idx}.mp4")
    tmp = os.path.join(HERE, "frames_anim", f"beat{idx}")
    os.makedirs(tmp, exist_ok=True)
    for f in range(n):
        img = fn(f / FPS, dur).convert("RGB")
        img.save(os.path.join(tmp, f"f{f:05d}.png"))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(tmp, "f%05d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", str(FPS), out], check=True)
    print("wrote", out, f"{dur:.2f}s")

if __name__ == "__main__":
    for i in [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4]:
        render(i, BEATS[i])
