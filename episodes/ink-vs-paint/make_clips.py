#!/usr/bin/env python3
"""Render the four cinematic beats for 'What is the Difference Between
Ink and Paint?' (Ep85).

Generated photographic plates (fountain pen, loaded brush) carry the
scene beats; the rest is drawn in the series' dark-suite register: the
mark-versus-film fork, dissolved dye versus suspended pigment, latex
coalescence, and the same ink behaving differently on two papers.
Chips land on the spoken word via timings.json word starts.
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

TIM = json.load(open(os.path.join(HERE, "timings.json")))

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def ease(x):
    x = clamp(x); return x * x * (3 - 2 * x)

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

PLATE_PEN = PlateReader(os.path.join(HERE, "clips", "plate-pen.mp4"))
PLATE_BRUSH = PlateReader(os.path.join(HERE, "clips", "plate-brush.mp4"))

INDIGO = (38, 52, 120)
CRIMSON = (168, 32, 52)

# ---------------------------------------------------------------- beat 1
def beat1(t, dur):
    A = anchors(1)
    img = _darken(PLATE_PEN.frame(t), 0.3)
    if A[6] <= t < A[10]:
        scene = base_bg()
        d = ImageDraw.Draw(scene, "RGBA")
        # left: a mark — a line drawn INTO a surface
        a = fadein(t, A[6], 0.5)
        d.rounded_rectangle([110, 210, 580, 470], radius=10, fill=PAPER)
        d.line([(160, 420), (300, 260), (430, 380), (530, 280)],
               fill=(*INDIGO, int(255 * a)), width=7)
        txt(d, (345, 165), "Ink — a mark", F_MID, (210, 214, 220),
            anchor="mm")
        txt(d, (345, 520), "The surface still shows through", F_SMALL,
            (190, 195, 203), anchor="mm")
        # right: a film — a slab laid OVER a surface
        a2 = fadein(t, A[8], 0.5)
        d.rounded_rectangle([700, 300, 1170, 470], radius=6,
                            fill=(120, 118, 112, 255))
        d.rounded_rectangle([700, 218, 1170, 300], radius=6,
                            fill=(*CRIMSON, int(255 * a2)))
        txt(d, (935, 165), "Paint — a film", F_MID, (210, 214, 220),
            anchor="mm")
        txt(d, (935, 520), "A new surface of its own", F_SMALL,
            (190, 195, 203), anchor="mm")
        img = blend(img, scene, fadein(t, A[6], 0.5))
    if t >= A[10]:
        img = _darken(PLATE_PEN.frame(t), 0.25)
        img = _band(img, W / 2, 620,
                    ["A stain with a shape — or a skin with a color"],
                    t, A[10], fonts=[F_SMALL])
    return img

# ---------------------------------------------------------------- beat 2
def vessel(img, x0, y0, w, h, mode, t, seed=0):
    """mode 'dye': uniform tint; mode 'pigment': grains, some settling."""
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=10,
                        outline=(150, 156, 166, 200), width=2)
    if mode == "dye":
        d.rounded_rectangle([x0 + 4, y0 + 30, x0 + w - 4, y0 + h - 4],
                            radius=8, fill=(58, 74, 150, 160))
    else:
        rng = np.random.default_rng(seed)
        d.rounded_rectangle([x0 + 4, y0 + 30, x0 + w - 4, y0 + h - 4],
                            radius=8, fill=(70, 66, 60, 90))
        for i in range(240):
            gx = x0 + 14 + rng.random() * (w - 28)
            settle = clamp((t * 6 - i % 40) / 60.0)
            gy = y0 + 44 + rng.random() * (h - 90) * (1 - settle * 0.55) \
                + settle * (h - 120) * rng.random() * 0.4
            r = 2.2 + rng.random() * 2.4
            d.ellipse([gx - r, gy - r, gx + r, gy + r],
                      fill=(196, 60, 70, 235))
    return img

def beat2(t, dur):
    A = anchors(2)
    img = base_bg()
    d = ImageDraw.Draw(img, "RGBA")
    if t >= HDR_CLEAR:
        txt(d, (W / 2, 100), "Dissolved, or Suspended", F_TITLE,
            (232, 234, 238), anchor="mm")
    img = vessel(img, 150, 190, 420, 330, "dye", t)
    img = vessel(img, 710, 190, 420, 330, "pigment", t, seed=7)
    d = ImageDraw.Draw(img, "RGBA")
    txt(d, (360, 565), "Dye — dissolved, molecule by molecule", F_SMALL,
        (200, 204, 212), anchor="mm")
    txt(d, (920, 565), "Pigment — solid grains, suspended", F_SMALL,
        (200, 204, 212), anchor="mm")
    if A[4] <= t < A[7]:
        img = _band(img, W / 2, 655,
                    ["Dye travels and bleeds — pigment parks on the surface"],
                    t, A[4], fonts=[F_TINY])
    if t >= A[7]:
        img = _band(img, W / 2, 655,
                    ["Paint is pigment's home: it absorbs and scatters"],
                    t, A[7], fonts=[F_SMALL])
    return img

# ---------------------------------------------------------------- beat 3
def beat3(t, dur):
    A = anchors(3)
    img = _darken(PLATE_BRUSH.frame(t), 0.3)
    if A[1] <= t < A[5]:
        scene = base_bg()
        d = ImageDraw.Draw(scene, "RGBA")
        txt(d, (W / 2, 100), "Pigment + Binder → Film", F_TITLE,
            (232, 234, 238), anchor="mm")
        # recipe stack
        rows = [("Pigment — the color", (196, 60, 70)),
                ("Binder — the glue that stays", (96, 140, 190)),
                ("Thinner — leaves as it dries", (150, 156, 166))]
        for i, (name, c) in enumerate(rows):
            y = 190 + i * 100
            a = fadein(t, A[1] + i * 0.8, 0.5)
            if a <= 0:
                continue
            d.rounded_rectangle([290, y, 990, y + 72], radius=8,
                                fill=(*c, int(200 * a)))
            txt(d, (640, y + 36), name, F_SMALL,
                (240, 242, 245, int(255 * a)), anchor="mm")
        img = blend(img, scene, fadein(t, A[1], 0.5))
    if A[5] <= t:
        scene = base_bg()
        d = ImageDraw.Draw(scene, "RGBA")
        txt(d, (W / 2, 100), "Latex: Particles Merge into a Film", F_TITLE,
            (232, 234, 238), anchor="mm")
        # polymer beads coalescing as water leaves
        merge = clamp((t - A[5]) / max(dur - A[5] - 1.0, 0.1))
        rng = np.random.default_rng(3)
        d.rounded_rectangle([240, 200, 1040, 520], radius=10, fill=PAPER)
        for i in range(46):
            bx = 280 + rng.random() * 720
            by = 240 + rng.random() * 240
            r = 16 + rng.random() * 14 + merge * 16
            d.ellipse([bx - r, by - r, bx + r, by + r],
                      fill=(120, 150, 200, 150))
        if merge > 0.75:
            txt(d, (W / 2, 580), "One continuous skin", F_SMALL,
                (200, 204, 212), anchor="mm")
        img = blend(img, scene, fadein(t, A[5], 0.5))
    img = _chip(img, W / 2, 640, "Film former", t, word_start(3, 0, 10),
                sub="What paint has and ink mostly does not")
    return img

# ---------------------------------------------------------------- beat 4
def beat4(t, dur):
    A = anchors(4)
    img = base_bg()
    d = ImageDraw.Draw(img, "RGBA")
    if t >= HDR_CLEAR:
        txt(d, (W / 2, 95), "The Same Ink, Two Papers", F_TITLE,
            (232, 234, 238), anchor="mm")
    # same ink patch on bright vs dull paper
    a = fadein(t, A[1], 0.6)
    d.rounded_rectangle([130, 180, 590, 480], radius=10,
                        fill=(250, 248, 242))
    d.rounded_rectangle([690, 180, 1150, 480], radius=10,
                        fill=(196, 188, 168))
    if a > 0:
        d.rounded_rectangle([230, 260, 490, 400], radius=8,
                            fill=(*INDIGO, int(255 * a)))
        d.rounded_rectangle([790, 260, 1050, 400], radius=8,
                            fill=(64, 70, 118, int(255 * a)))
    txt(d, (360, 525), "Bright, coated sheet", F_SMALL, (200, 204, 212),
        anchor="mm")
    txt(d, (920, 525), "Dull, thirsty sheet", F_SMALL, (200, 204, 212),
        anchor="mm")
    if A[6] <= t < A[8]:
        img = _band(img, W / 2, 620,
                    ["A paint's film hides what is under it —",
                     "its color answers to the film, not the wall"],
                    t, A[6], fonts=[F_SMALL, F_TINY])
    if t >= A[8]:
        img = _band(img, W / 2, 620,
                    ["Ink colors a surface — paint replaces it"],
                    t, A[8], fonts=[F_MID])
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
