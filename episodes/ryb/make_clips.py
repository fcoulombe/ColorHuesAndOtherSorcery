#!/usr/bin/env python3
"""Render the four cinematic beats for 'What is RYB?' (Ep87).

Generated photographic plates (artist's palette, vintage print
workshop) carry the scene beats; the drawn core is the RYB wheel
itself — red, yellow, blue with violet, orange, green secondaries —
plus the peacock-blue and carmine reveal. Chips land on the spoken
word via timings.json word starts.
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
    return take_dur(idx) + panels.TAIL_PAD[idx]

def anchors(idx):
    return [s["start"] for s in TIM["beats"][idx - 1]["sentences"]]

def word_start(idx, sent_i, word_i):
    return TIM["beats"][idx - 1]["sentences"][sent_i]["word_starts"][word_i]

def fadein(t, t0, dur=0.7):
    return ease((t - t0) / dur)

# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate().
# (Dec 27, 2026 text-fix pattern M1 — applied at first build.)
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)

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
    """Serves plate frames ping-pong style. Frames are extracted ONCE
    into frames_anim/plate-<name>/ with a single ffmpeg pass (the
    original per-frame -ss extraction cost ~1 s/frame on the VM and
    made a first render take hours); frame selection is identical:
    frame idx of the 24 fps plate stream."""

    def __init__(self, path):
        self.path = path
        self.cache = {}
        self.dur = float(subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", path], capture_output=True,
            text=True).stdout.strip())
        self.n = int(self.dur * 24)
        name = os.path.splitext(os.path.basename(path))[0]
        self.dir = os.path.join(HERE, "frames_anim", f"plate-{name}")
        os.makedirs(self.dir, exist_ok=True)
        if len(os.listdir(self.dir)) < self.n:
            subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-i", path,
                 os.path.join(self.dir, "f%03d.png")], check=True)

    def frame(self, t):
        idx = int(t * 24) % (2 * self.n)
        if idx >= self.n:
            idx = 2 * self.n - 1 - idx
        if idx not in self.cache:
            if len(self.cache) > 240:
                self.cache.clear()
            self.cache[idx] = Image.open(
                os.path.join(self.dir, f"f{idx + 1:03d}.png")).convert("RGB")
        return self.cache[idx].copy()

PLATE_PAL = PlateReader(os.path.join(HERE, "clips", "plate-palette.mp4"))
PLATE_SHOP = PlateReader(os.path.join(HERE, "clips", "plate-workshop.mp4"))

RED = (205, 45, 40)
YEL = (245, 205, 30)
BLU = (40, 80, 190)
ORG = (240, 130, 30)
GRN = (60, 160, 70)
VIO = (130, 60, 170)
WHEEL = [("Red", RED), ("Orange", ORG), ("Yellow", YEL), ("Green", GRN),
         ("Blue", BLU), ("Violet", VIO)]

def wheel(img, cx, cy, r, t, t0, highlight=None):
    d = ImageDraw.Draw(img, "RGBA")
    for i, (name, c) in enumerate(WHEEL):
        a0 = -90 + i * 60
        a = fadein(t, t0 + i * 0.3, 0.4)
        if a <= 0:
            continue
        d.pieslice([cx - r, cy - r, cx + r, cy + r], a0 + 2, a0 + 58,
                   fill=(*c, int(235 * a)))
        lx = cx + (r + 42) * math.cos(math.radians(a0 + 30))
        ly = cy + (r + 42) * math.sin(math.radians(a0 + 30))
        txt(d, (lx, ly), name, F_SMALL, (210, 214, 220, int(255 * a)),
            anchor="mm")
        if highlight == name:
            d.arc([cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10],
                  a0 + 2, a0 + 58, fill=(255, 255, 255, 255), width=5)
    d.ellipse([cx - r * 0.32, cy - r * 0.32, cx + r * 0.32, cy + r * 0.32],
              fill=BG)
    return img

# ---------------------------------------------------------------- beat 1
def beat1(t, dur):
    A = anchors(1)
    img = _darken(PLATE_PAL.frame(t), 0.3)
    if A[1] <= t < A[4]:
        scene = base_bg()
        scene = wheel(scene, W / 2, 370, 185, t, A[1])
        d = ImageDraw.Draw(scene, "RGBA")
        txt(d, (W / 2, 70), "The Wheel from Art Class", F_TITLE,
            (232, 234, 238), anchor="mm")
        img = blend(img, scene, fadein(t, A[1], 0.5))
    if t >= A[4]:
        img = _darken(PLATE_PAL.frame(t), 0.25)
        img = _band(img, W / 2, 620,
                    ["Wrong-ish as physics — immortal as a design"],
                    t, A[5], fonts=[F_SMALL])
    return img

# ---------------------------------------------------------------- beat 2
def beat2(t, dur):
    A = anchors(2)
    img = _darken(PLATE_SHOP.frame(t), 0.35)
    img = _chip(img, W / 2, 150, "Goethe — 1810", t, A[3],
                sub="A phenomenology of color")
    img = _chip(img, W / 2, 620, "Chevreul — 1839", t,
                word_start(2, 4, 0), sub="Simultaneous contrast")
    if t >= A[6]:
        img = _band(img, W / 2, 380,
                    ["A record of how colors behave to an eye —",
                     "and at that, it is superb"],
                    t, A[6], fonts=[F_SMALL, F_SMALL])
    return img

# ---------------------------------------------------------------- beat 3
def beat3(t, dur):
    A = anchors(3)
    img = base_bg()
    # Beat-start headline sits in the header pill's zone (y 26..130):
    # gate it until the pill is gone (pattern M1, Dec 27, 2026).
    g = hdr_gate(t)
    if g > 0:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        txt(od, (W / 2, 80), "The Primaries Were Not What the Labels Said",
            F_TITLE, (232, 234, 238, 255), anchor="mm")
        ov.putalpha(ov.split()[3].point(lambda v: int(v * g)))
        img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(img, "RGBA")
    # peacock blue swatch
    a = fadein(t, A[2], 0.6)
    d.rounded_rectangle([130, 200, 590, 440], radius=10,
                        fill=(0, 145, 190, int(255 * a)))
    txt(d, (360, 490), "Their blue: a peacock blue", F_SMALL,
        (200, 204, 212), anchor="mm")
    txt(d, (360, 530), "A cyan in disguise", F_TINY, (168, 173, 183),
        anchor="mm")
    a2 = fadein(t, A[3], 0.6)
    d.rounded_rectangle([690, 200, 1150, 440], radius=10,
                        fill=(190, 30, 70, int(255 * a2)))
    txt(d, (920, 490), "Their red: a carmine", F_SMALL, (200, 204, 212),
        anchor="mm")
    txt(d, (920, 530), "A red leaning toward magenta", F_TINY,
        (168, 173, 183), anchor="mm")
    img = _chip(img, W / 2, 620, "Process blue · Process red", t, A[4],
                sub="The printers' names confess it")
    if t >= A[6]:
        img = _band(img, W / 2, 130,
                    ["Honest Prussian blue + yellow gives a muddy green —",
                     "the wheel's promises fail with honest paints"],
                    t, A[6], fonts=[F_SMALL, F_TINY])
    return img

# ---------------------------------------------------------------- beat 4
def beat4(t, dur):
    A = anchors(4)
    img = _darken(PLATE_PAL.frame(t), 0.3)
    img = _chip(img, W / 2, 130, "Itten at the Bauhaus — 1961", t,
                word_start(4, 3, 8), sub="The twelve-hue circle, canonized")
    if A[4] <= t < A[6]:
        scene = base_bg()
        scene = wheel(scene, W / 2, 380, 175, t, A[4], highlight="Violet")
        d = ImageDraw.Draw(scene, "RGBA")
        txt(d, (W / 2, 620), "Harmony and contrast live on this wheel",
            F_SMALL, (200, 204, 212), anchor="mm")
        img = blend(img, scene, fadein(t, A[4], 0.5))
    if t >= A[6]:
        img = _darken(PLATE_PAL.frame(t), 0.3)
        img = _band(img, W / 2, 360,
                    ["As physics, the wheel is a fossil.",
                     "As a map of what painters see, it never stopped "
                     "working."],
                    t, A[6], fonts=[F_MID, F_SMALL])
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
