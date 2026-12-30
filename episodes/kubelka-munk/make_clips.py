#!/usr/bin/env python3
"""Render the four cinematic beats for 'What is Kubelka-Munk?' (Ep88).

Generated photographic plates (paint tinting, spectrophotometer lab)
carry the scene beats; the drawn core is the two-flux diagram and the
remission function F(R) = (1 - R)^2 / 2R = K/S, which the script
reserves for the screen. Chips land on the spoken word via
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
F_FORM = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 40)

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

PLATE_TINT = PlateReader(os.path.join(HERE, "clips", "plate-tint.mp4"))
PLATE_LAB = PlateReader(os.path.join(HERE, "clips", "plate-lab.mp4"))

# ---------------------------------------------------------------- beat 1
def beat1(t, dur):
    A = anchors(1)
    img = _darken(PLATE_TINT.frame(t), 0.3)
    img = _chip(img, W / 2, 130, "Kubelka & Munk — 1931", t, A[1],
                sub="The model that agrees with paint")
    if A[3] <= t:
        scene = base_bg()
        d = ImageDraw.Draw(scene, "RGBA")
        txt(d, (W / 2, 90), "How Thick Before the Underneath Vanishes?",
            F_TITLE, (232, 234, 238), anchor="mm")
        # striped substrate progressively hidden by a growing coat
        for i in range(9):
            c = (30, 30, 34) if i % 2 == 0 else (215, 212, 205)
            d.rectangle([240 + i * 89, 470, 240 + (i + 1) * 89, 560],
                        fill=c)
        thick = clamp((t - A[3]) / max(dur - A[3] - 0.5, 0.1))
        hh = 40 + thick * 240
        d.rounded_rectangle([240, 470 - hh, 1040, 470], radius=6,
                            fill=(178, 44, 52))
        txt(d, (W / 2, 610), "The coat, growing", F_SMALL,
            (200, 204, 212), anchor="mm")
        img = blend(img, scene, fadein(t, A[3], 0.5))
        img = _chip(img, W / 2, 150, "Hiding power", t,
                    word_start(1, 4, 9),
                    sub="Obscuring a contrasting background")
    return img

# ---------------------------------------------------------------- beat 2
def beat2(t, dur):
    A = anchors(2)
    img = base_bg()
    d = ImageDraw.Draw(img, "RGBA")
    if t >= HDR_CLEAR:
        txt(d, (W / 2, 75), "Two Rivers of Light", F_TITLE,
            (232, 234, 238), anchor="mm")
    # film slab with particle field
    d.rounded_rectangle([300, 170, 980, 560], radius=10,
                        outline=(150, 156, 166, 200), width=2)
    rng = np.random.default_rng(11)
    for i in range(120):
        gx = 320 + rng.random() * 640
        gy = 190 + rng.random() * 350
        r = 2.5 + rng.random() * 3
        d.ellipse([gx - r, gy - r, gx + r, gy + r],
                  fill=(210, 205, 195, 200))
    # downward flux (amber) and upward flux (pale blue), exchanging
    flow = (t * 60) % 44
    for x in range(380, 620, 44):
        yy = 190 + ((x + flow) % 340)
        d.polygon([(x, yy), (x - 9, yy - 16), (x + 9, yy - 16)],
                  fill=(255, 190, 90, 230))
    for x in range(680, 920, 44):
        yy = 540 - ((x + flow) % 340)
        d.polygon([(x, yy), (x - 9, yy + 16), (x + 9, yy + 16)],
                  fill=(150, 200, 255, 230))
    txt(d, (490, 600), "Downward flux", F_SMALL, (255, 200, 110),
        anchor="mm")
    txt(d, (790, 600), "Upward flux", F_SMALL, (170, 210, 255),
        anchor="mm")
    if t >= A[5]:
        img = _band(img, W / 2, 655,
                    ["K — how strongly it absorbs      S — how strongly "
                     "it scatters"], t, A[5], fonts=[F_TINY])
    img = _chip(img, W / 2, 130, "Two fluxes, two constants", t,
                word_start(2, 6, 1))
    return img

# ---------------------------------------------------------------- beat 3
def beat3(t, dur):
    A = anchors(3)
    img = base_bg()
    d = ImageDraw.Draw(img, "RGBA")
    if t >= HDR_CLEAR:
        txt(d, (W / 2, 90), "One Ratio Runs the Film", F_TITLE,
            (232, 234, 238), anchor="mm")
    if t >= A[3]:
        img = _band(img, W / 2, 250, ["F(R) = (1 − R)² / 2R  =  K / S"],
                    t, A[3], fonts=[F_FORM])
        img = _band(img, W / 2, 340,
                    ["The remission function: measure the reflectance, "
                     "read off the ratio"], t, A[3] + 0.8,
                    fonts=[F_TINY])
    if A[5] <= t < A[7]:
        d = ImageDraw.Draw(img, "RGBA")
        # two ingredient columns adding into the mixture's K/S
        for i, (lab, frac) in enumerate([("Pigment A", 0.62),
                                         ("Pigment B", 0.38)]):
            x = 330 + i * 330
            a = fadein(t, A[5] + i * 0.5, 0.5)
            if 220 * frac * a < 14:
                continue
            d.rounded_rectangle([x, 560 - 220 * frac * a, x + 200, 560],
                                radius=6, fill=(150, 90, 170, 230))
            txt(d, (x + 100, 595), lab, F_SMALL, (200, 204, 212),
                anchor="mm")
        txt(d, (W / 2, 648), "Absorptions add — scatterings add", F_SMALL,
            (210, 214, 220), anchor="mm")
    if t >= A[7]:
        img2 = _darken(PLATE_TINT.frame(t), 0.25)
        img = blend(img, img2, fadein(t, A[7], 0.6))
        img = _band(img, W / 2, 620,
                    ["Prediction: the color of any mixture,",
                     "before a single can is opened"],
                    t, A[7], fonts=[F_SMALL, F_SMALL])
    return img

# ---------------------------------------------------------------- beat 4
def beat4(t, dur):
    A = anchors(4)
    img = _darken(PLATE_LAB.frame(t), 0.3)
    if A[4] <= t < A[8]:
        scene = base_bg()
        d = ImageDraw.Draw(scene, "RGBA")
        txt(d, (W / 2, 110), "The Limits, Honestly", F_TITLE,
            (232, 234, 238), anchor="mm")
        rows = ["A two-flux approximation of a three-dimensional mess",
                "Constants assumed independent and well-behaved",
                "Known to fail in strongly absorbing materials"]
        for i, s in enumerate(rows):
            a = fadein(t, A[4] + i * 1.1, 0.5)
            if a <= 0:
                continue
            txt(d, (W / 2, 240 + i * 90), s, F_SMALL,
                (205, 209, 216, int(255 * a)), anchor="mm")
        img = blend(img, scene, fadein(t, A[4], 0.5))
    if t >= A[8]:
        img = _darken(PLATE_LAB.frame(t), 0.3)
        img = _band(img, W / 2, 360,
                    ["Paint began as light being taken away.",
                     "It ends as light being accounted for —",
                     "two numbers per pigment, and the accounts balance."],
                    t, A[8], fonts=[F_MID, F_MID, F_SMALL])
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
