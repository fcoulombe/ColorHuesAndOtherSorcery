#!/usr/bin/env python3
"""Render the four cinematic beats for 'Why Does Paint Use Yellow
Instead of Green?' (Ep86).

Generated photographic plates (pigment powders, palette mixing) carry
the scene beats; the drawn core is the control panel: three light
channels with one knob each for CMY, and green's two welded knobs.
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

PLATE_PIG = PlateReader(os.path.join(HERE, "clips", "plate-pigments.mp4"))
PLATE_MIX = PlateReader(os.path.join(HERE, "clips", "plate-mixing.mp4"))

RED = (235, 70, 60)
GRN = (80, 205, 110)
BLU = (90, 140, 245)
CH = [("Red light", RED), ("Green light", GRN), ("Blue light", BLU)]

def channels(img, x0, y0, w, levels, t, t0, labels=True):
    """Three channel bars with knob markers; levels = [r, g, b] 0..1."""
    d = ImageDraw.Draw(img, "RGBA")
    bh = 54
    for i, ((name, c), lv) in enumerate(zip(CH, levels)):
        y = y0 + i * 96
        d.rounded_rectangle([x0, y, x0 + w, y + bh], radius=8,
                            fill=(40, 42, 48, 255))
        fw = (w - 8) * clamp(lv)
        if fw > 4:
            d.rounded_rectangle([x0 + 4, y + 4, x0 + 4 + fw, y + bh - 4],
                                radius=6, fill=(*c, 235))
        kx = x0 + 4 + fw
        d.ellipse([kx - 13, y + bh / 2 - 13, kx + 13, y + bh / 2 + 13],
                  fill=(235, 237, 240, 255), outline=(20, 20, 22, 255),
                  width=2)
        if labels:
            txt(d, (x0, y - 12), name, F_TINY, (200, 204, 212), anchor="ls")
    return img

def mix_color(levels):
    r, g, b = (int(255 * clamp(x)) for x in levels)
    return (r, g, b)

# ---------------------------------------------------------------- beat 1
def beat1(t, dur):
    A = anchors(1)
    img = _darken(PLATE_PIG.frame(t), 0.3)
    if t >= A[8]:
        scene = base_bg()
        lv = [1.0, 1.0, 1.0]
        scene = channels(scene, 290, 220, 700, lv, t, A[8])
        d = ImageDraw.Draw(scene, "RGBA")
        txt(d, (W / 2, 130), "White Light Is Three Channels", F_TITLE,
            (232, 234, 238), anchor="mm")
        txt(d, (W / 2, 560), "A primary earns its place by controlling "
            "exactly one", F_SMALL, (190, 195, 203), anchor="mm")
        img = blend(img, scene, fadein(t, A[8], 0.5))
    return img

# ---------------------------------------------------------------- beat 2
def beat2(t, dur):
    A = anchors(2)
    img = base_bg()
    d = ImageDraw.Draw(img, "RGBA")
    if t >= HDR_CLEAR:
        txt(d, (W / 2, 80), "One Knob per Channel", F_TITLE,
            (232, 234, 238), anchor="mm")
    # which knob is being turned this phase
    if t < A[2]:
        lv = [1 - 0.75 * fadein(t, A[1], 1.0), 1, 1]
        who = "Cyan turns down red — and only red"
    elif t < A[3]:
        lv = [0.25, 1 - 0.75 * fadein(t, A[2], 1.0), 1]
        who = "Magenta turns down green — and only green"
    elif t < A[4]:
        lv = [0.25, 0.25, 1 - 0.75 * fadein(t, A[3], 1.0)]
        who = "Yellow turns down blue — and only blue"
    else:
        lv = [0.25, 0.25, 0.25]
        who = "Three primaries, three knobs, no crosstalk"
    img = channels(img, 190, 190, 620, lv, t, 0)
    d = ImageDraw.Draw(img, "RGBA")
    sw = mix_color(lv)
    d.rounded_rectangle([880, 190, 1130, 440], radius=10, fill=sw)
    txt(d, (1005, 480), "What you see", F_SMALL, (200, 204, 212),
        anchor="mm")
    txt(d, (W / 2, 600), who, F_MID, (232, 234, 238), anchor="mm")
    return img

# ---------------------------------------------------------------- beat 3
def beat3(t, dur):
    A = anchors(3)
    img = base_bg()
    d = ImageDraw.Draw(img, "RGBA")
    if t >= HDR_CLEAR:
        txt(d, (W / 2, 80), "Green Grabs Two Knobs at Once", F_TITLE,
            (232, 234, 238), anchor="mm")
    amt = fadein(t, A[1], 1.4) if t < A[8] else 0.85
    lv = [1 - 0.7 * amt, 1.0, 1 - 0.7 * amt]
    img = channels(img, 190, 190, 620, lv, t, 0)
    d = ImageDraw.Draw(img, "RGBA")
    # weld bar linking the red and blue knobs
    if t >= A[3]:
        kx = 190 + 4 + 616 * lv[0]
        d.line([(kx, 217), (kx, 409)], fill=(255, 205, 90, 255), width=7)
        txt(d, (kx + 26, 313), "welded", F_SMALL, (255, 205, 90),
            anchor="lm")
    sw = mix_color(lv)
    d.rounded_rectangle([880, 190, 1130, 440], radius=10, fill=sw)
    txt(d, (1005, 480), "Greener — and darker, and bluer", F_SMALL,
        (200, 204, 212), anchor="mm")
    if A[5] <= t < A[8]:
        img = _band(img, W / 2, 610,
                    ["Cannot lighten green without lightening everything",
                     "Cannot deepen it without dragging red and blue down"],
                    t, A[5], fonts=[F_SMALL, F_SMALL])
    if t >= A[8]:
        img2 = _darken(PLATE_MIX.frame(t), 0.25)
        img = blend(img, img2, fadein(t, A[8], 0.6))
        img = _band(img, W / 2, 620,
                    ["Cyan and yellow overlap — and the green band "
                     "is what survives"], t, A[8], fonts=[F_SMALL])
    return img

# ---------------------------------------------------------------- beat 4
def beat4(t, dur):
    A = anchors(4)
    img = _darken(PLATE_MIX.frame(t), 0.3)
    if A[1] <= t < A[4]:
        scene = base_bg()
        d = ImageDraw.Draw(scene, "RGBA")
        txt(d, (W / 2, 110), "A Tube of Green Is a Premix", F_TITLE,
            (232, 234, 238), anchor="mm")
        d.rounded_rectangle([240, 260, 470, 420], radius=10,
                            fill=(0, 174, 239))
        txt(d, (355, 470), "Cyan", F_SMALL, (200, 204, 212), anchor="mm")
        d.rounded_rectangle([810, 260, 1040, 420], radius=10,
                            fill=(255, 242, 0))
        txt(d, (925, 470), "Yellow", F_SMALL, (200, 204, 212),
            anchor="mm")
        d.polygon([(470, 340), (560, 310), (560, 370)], fill=(200, 204, 212))
        d.polygon([(810, 340), (720, 310), (720, 370)], fill=(200, 204, 212))
        d.rounded_rectangle([565, 285, 715, 395], radius=10,
                            fill=(60, 180, 90))
        txt(d, (640, 470), "Green, ready-made", F_SMALL, (200, 204, 212),
            anchor="mm")
        img = blend(img, scene, fadein(t, A[1], 0.5))
    img = _chip(img, W / 2, 620, "Phthalocyanine blue", t,
                word_start(4, 4, 9), sub="The real cyan, 1930s")
    img = _chip(img, W / 2, 545, "Quinacridone magenta", t,
                word_start(4, 4, 20), sub="The real magenta, 1950s")
    if t >= A[6]:
        img = _band(img, W / 2, 130,
                    ["Yellow stays — not from ignorance,",
                     "but because independence is the job"],
                    t, A[6], fonts=[F_SMALL, F_SMALL])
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
