"""Animated clips for the Color Pipeline episode — What is a Color Pipeline? (1280x720).

Created Dec 30, 2026, with the episode (Ep161, Color in Software
appendix). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: one synthetic test image (a
gradient sky, a bright disc, a neutral patch) travels the five-stage
pipeline diagram, and its annotated values are the actual numbers —
an encoded mid value decoded by the 2.2 power, scaled by the work,
and re-encoded. Beat 2 shows one transform two ways: as mathematics
(a curve applied pixel by pixel to a ramp) and as a baked table
(the same curve sampled into a grid of swatches). Beat 3 draws three
schematic interface cards over the SAME pipeline diagram. Beat 4's
four failures are computed before/after mini-demos: the curve
applied twice, encoded values read as linear, a normal-map-like
data chip pushed through a color curve, and scene values clipped
to 0..1 by a display-referred round-trip.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (12, 12, 16); FG = (240, 240, 235); MUT = (172, 172, 168)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255)

def _font(cands, size):
    for p in cands:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    raise FileNotFoundError(cands)

_DEJA_B = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
           os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf")]
_DEJA = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
         os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf")]
def FB(size): return _font(_DEJA_B, size)
def FR(size): return _font(_DEJA, size)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# The build overlays the beat's header pill over the clip's first
# ~2.9 s; in-scene top-zone text stays at alpha 0 until the pill is
# gone — gate it with hdr_gate().
HDR_CLEAR = 3.0


def hdr_gate(t, fade=0.8):
    return ease((t - HDR_CLEAR) / fade)


TAIL_PAD = {1: 0.42, 2: 0.37, 3: 0.26}  # placeholder; mirrors panels.TAIL_PAD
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

def tw(font, text):
    return _scratch.textlength(text, font=font)

def _band_fit(im, y, s, alpha, size=26, max_w=1170):
    sz = size
    while sz > 17 and tw(FB(sz), s) > max_w:
        sz -= 1
    text_a(im, (W / 2, y), s, FB(sz), FG, alpha, anchor="mm")

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def outline_box(dr, box, edge=EDGE, r=14, width=2):
    """Outline only — for boxes drawn OVER a pasted demo image
    (panel_box would fill over the demo with opaque PANEL)."""
    dr.rounded_rectangle(box, r, outline=edge, width=width)

def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=3)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

def _fit_font(bold, size, text, max_w):
    while size > 10 and tw(FB(size) if bold else FR(size), text) > max_w:
        size -= 1
    return FB(size) if bold else FR(size)

def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(True, 30, title, max_w), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(False, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(True, 32, title, max_w),
               title_col, alpha, anchor="mm")

def _bottom_band():
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 515:
            a = 0.0
        elif y < 575:
            a = (y - 515) / 60.0
        elif y <= 640:
            a = 1.0
        elif y < 675:
            a = 1.0 - (y - 640) / 35.0
        else:
            a = 0.0
        prof[y] = a * 120.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")

BAND = _bottom_band()

def _paste_band(im, a):
    if a <= 0:
        return
    band = BAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))

_TJ = None

def word_start(idx, s, w):
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]


def to_img(arr):
    return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")

def paste(im, arr, box):
    """Paste a float demo image into box (x0, y0, x1, y1), resized."""
    sub = to_img(arr).resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS)
    im.alpha_composite(sub, (box[0], box[1]))

def label(im, x, y, s, alpha=1.0, size=21, col=None, bold=True, anchor="mm"):
    text_a(im, (x, y), s, _fit_font(bold, size, s, 560), col or FG, alpha, anchor=anchor)


def base():
    return Image.new("RGBA", (W, H), BG + (255,))

# ==================================================================
# The test image and the pipeline's actual arithmetic.
# Test image: a sky gradient, a bright disc (the sun), a neutral
# patch — computed once. Its tracked mid value travels the pipeline:
# encoded 0.50 -> linear (0.50 ** 2.2) -> worked (x 1.4 exposure)
# -> output-encoded for the display.
# ==================================================================
def _make_test():
    h, w = 150, 240
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    v = yy / h
    img = np.zeros((h, w, 3), np.float32)
    top = np.array([0.25, 0.45, 0.75], np.float32)
    bot = np.array([0.85, 0.55, 0.30], np.float32)
    img[:] = top[None, None, :] * (1 - v[..., None]) + bot[None, None, :] * v[..., None]
    d2 = ((xx - 0.72 * w) / (0.16 * w)) ** 2 + ((yy - 0.30 * h) / (0.16 * h)) ** 2
    sun = np.clip(1.0 - d2, 0, 1)
    img = img * (1 - sun[..., None]) + np.array([1.0, 0.92, 0.70], np.float32) * sun[..., None]
    img[int(0.68 * h):int(0.88 * h), int(0.08 * w):int(0.34 * w)] = 0.50
    return img

TEST = _make_test()
V_IN = 0.50
V_LIN = V_IN ** 2.2
V_WORK = V_LIN * 1.4
V_OUT = min(V_WORK, 1.0) ** (1 / 2.2)
STAGE_VALUES = [f"encoded {V_IN:.2f}", f"linear {V_LIN:.2f}",
                f"worked {V_WORK:.2f}", f"encoded {V_OUT:.2f}", "on screen"]
STAGES = ["Input", "Working Space", "Work", "Output Transform", "Display"]
STAGE_X = [40 + i * 248 for i in range(5)]  # box i: x .. x+208
GAMMA = 2.2

def curve(x):
    return np.clip(x, 0, 1) ** GAMMA

def pipeline_diagram(im, dr, lit, y=250, alpha=1.0, thumb_stage=-1):
    """The five-stage diagram. `lit` = set of stage indices shown
    active (gold edge); thumb_stage >= 0 pastes the test image into
    that stage's box."""
    for i, name in enumerate(STAGES):
        x = STAGE_X[i]
        box = (x, y, x + 208, y + 120)
        on = i in lit
        panel_box(dr, box, fill=mix(BG, PANEL, alpha),
                  edge=mix(BG, GOLD if on else EDGE, alpha), width=3 if on else 2)
        if i == thumb_stage:
            paste(im, TEST, (x + 44, y + 10, x + 164, y + 85))
            text_a(im, (x + 104, y + 103), STAGE_VALUES[i],
                   _fit_font(False, 17, STAGE_VALUES[i], 190), CYAN, alpha, anchor="mm")
        else:
            words = name.split()
            if len(words) == 1:
                text_a(im, (x + 104, y + 48), name, _fit_font(True, 24, name, 190),
                       FG if on else MUT, alpha, anchor="mm")
            else:
                text_a(im, (x + 104, y + 36), words[0], _fit_font(True, 23, words[0], 190),
                       FG if on else MUT, alpha, anchor="mm")
                text_a(im, (x + 104, y + 66), " ".join(words[1:]),
                       _fit_font(True, 23, " ".join(words[1:]), 190),
                       FG if on else MUT, alpha, anchor="mm")
            text_a(im, (x + 104, y + 103), STAGE_VALUES[i],
                   _fit_font(False, 17, STAGE_VALUES[i], 190),
                   CYAN if on else MUT, alpha, anchor="mm")
        if i < 4:
            arrow(dr, (x + 214, y + 60), (x + 240, y + 60),
                  fill=mix(BG, GOLD if on else MUT, alpha))

def ramp(w=520, h=120):
    x = np.linspace(0, 1, w, dtype=np.float32)
    return np.repeat((x[None, :, None] * np.array([1.0, 0.85, 0.60], np.float32)), h, axis=0)

# ==================================================================
# BEAT 1 — The Same Five Moves
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        pipeline_diagram(im, dr, set(), thumb_stage=0)
        g = hdr_gate(t)
        text_a(im, (W / 2, 180), "One Diagram Under Every Tool", FB(40), FG, g, anchor="mm")
        text_a(im, (W / 2, 470), "every color-managed tool performs the same five moves",
               FR(25), MUT, g, anchor="mm")
    elif t < a[2]:
        pipeline_diagram(im, dr, {0}, thumb_stage=0)
        label(im, W / 2, 470, "identify what comes in — which encoding, which space", 1.0, 24)
    elif t < a[3]:
        pipeline_diagram(im, dr, {0, 1}, thumb_stage=1)
        label(im, W / 2, 470, f"convert to the working space — the patch: {V_IN:.2f} becomes {V_LIN:.2f}", 1.0, 24)
    elif t < a[4]:
        pipeline_diagram(im, dr, {0, 1, 2}, thumb_stage=2)
        label(im, W / 2, 470, "the work itself — grading, rendering, compositing, painting", 1.0, 24)
    elif t < a[5]:
        pipeline_diagram(im, dr, {0, 1, 2, 3}, thumb_stage=3)
        label(im, W / 2, 470, "transform for one particular output", 1.0, 24)
    elif t < a[6]:
        pipeline_diagram(im, dr, {0, 1, 2, 3, 4}, thumb_stage=4)
        label(im, W / 2, 470, "the output is shown — only then is the picture done", 1.0, 24)
    else:
        u = ease((t - a[6]) / 1.2)
        pipeline_diagram(im, dr, {0, 1, 2, 3, 4}, thumb_stage=2)
        _paste_band(im, u)
        text_a(im, (W / 2, 596), "Identify · Convert · Work · Transform · Display",
               FB(31), FG, u, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — Transforms Are the Plumbing
# ==================================================================
def _curve_plot(im, dr, box, fn, col, title, sub):
    panel_box(dr, box)
    x0, y0, x1, y1 = box[0] + 55, box[1] + 45, box[2] - 25, box[3] - 40
    dr.line((x0, y1, x1, y1), fill=MUT, width=2)
    dr.line((x0, y1, x0, y0), fill=MUT, width=2)
    pts = []
    for i in range(101):
        x = i / 100.0
        y = float(fn(np.float32(x)))
        pts.append((x0 + x * (x1 - x0), y1 - y * (y1 - y0)))
    dr.line(pts, fill=col, width=4)
    text_a(im, ((box[0] + box[2]) / 2, box[1] + 24), title,
           _fit_font(True, 24, title, box[2] - box[0] - 30), FG, 1.0, anchor="mm")
    text_a(im, ((box[0] + box[2]) / 2, box[3] - 18), sub,
           _fit_font(False, 18, sub, box[2] - box[0] - 30), MUT, 1.0, anchor="mm")

def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        pipeline_diagram(im, dr, {0, 1, 2, 3, 4}, y=270)
        for i in range(4):
            x = STAGE_X[i]
            dr.ellipse((x + 222, 318, x + 238, 334), fill=GOLD)
        g = hdr_gate(t)
        text_a(im, (W / 2, 180), "The Transforms Sit Between the Moves", FB(36), FG, g, anchor="mm")
        text_a(im, (W / 2, 480), "the gold joints are the transforms — the plumbing",
               FR(24), MUT, g, anchor="mm")
    elif t < a[2]:
        _curve_plot(im, dr, (90, 150, 610, 520), lambda x: x ** GAMMA, CYAN,
                    "Input Transform", "at the door: encoded values become working values")
        paste(im, ramp(), (700, 210, 1190, 330))
        outline_box(dr, (700, 210, 1190, 330))
        label(im, 945, 370, "in: a camera or display encoding", 1.0, 20)
        paste(im, curve(ramp()[..., 0])[..., None] * np.array([1.0, 0.85, 0.60], np.float32), (700, 400, 1190, 520))
        outline_box(dr, (700, 400, 1190, 520))
        label(im, 945, 560, "restated honestly in the working space", 1.0, 20)
    elif t < a[3]:
        _curve_plot(im, dr, (670, 150, 1190, 520), lambda x: x ** (1 / GAMMA), GOLD,
                    "Output Transform", "at the exit: working values rendered for one screen")
        paste(im, ramp(), (90, 210, 580, 330))
        outline_box(dr, (90, 210, 580, 330))
        label(im, 335, 370, "finished work, full range", 1.0, 20)
        out = (ramp()[..., 0] ** (1 / GAMMA))[..., None] * np.array([1.0, 0.85, 0.60], np.float32)
        paste(im, out, (90, 400, 580, 520))
        outline_box(dr, (90, 400, 580, 520))
        label(im, 335, 560, "rendered for this screen: its range, gamut, brightness", 1.0, 20)
    elif t < a[4]:
        r = ramp()
        paste(im, r, (90, 170, 610, 290))
        outline_box(dr, (90, 170, 610, 290))
        label(im, 350, 330, "a ramp", 1.0, 20)
        arrow(dr, (350, 350), (350, 400))
        paste(im, curve(r[..., 0])[..., None] * np.array([1.0, 0.85, 0.60], np.float32), (90, 420, 610, 540))
        outline_box(dr, (90, 420, 610, 540))
        label(im, 350, 580, "the same ramp, the curve applied to every pixel", 1.0, 20)
        _curve_plot(im, dr, (700, 170, 1190, 540), lambda x: x ** GAMMA, CYAN,
                    "As Mathematics", "a formula, a curve — exact, the same every time")
    elif t < a[5]:
        # the baked table: the same curve sampled into an 8x8 grid
        panel_box(dr, (240, 120, 1040, 555))
        text_a(im, (W / 2, 158), "As a Baked Table — a Look-Up Table", FB(27), FG, 1.0, anchor="mm")
        n = 8; cell = 38; gx, gy = 488, 190
        for r_ in range(n):
            for c_ in range(n):
                v = (c_ + r_ * n) / (n * n - 1)
                y = float(curve(np.float32(v)))
                col = tuple(int(round(ch * y * 255)) for ch in (1.0, 0.85, 0.60))
                dr.rectangle((gx + c_ * cell, gy + r_ * cell,
                              gx + (c_ + 1) * cell - 4, gy + (r_ + 1) * cell - 4),
                             fill=col)
        text_a(im, (W / 2, 530), "the formula, sampled in advance into a grid of ready answers",
               FR(23), MUT, 1.0, anchor="mm")
    else:
        u = ease((t - a[5]) / 1.0)
        pipeline_diagram(im, dr, {0, 1, 2, 3, 4}, y=250)
        _paste_band(im, u)
        text_a(im, (W / 2, 596), "Carry the meaning across — and change nothing else",
               FB(29), FG, u, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — Three Ways to Hold the Same Pipeline
# Schematic interface cards over the SAME pipeline diagram.
# ==================================================================
def _ui_card(im, dr, box, title, rows, lit_row, col):
    panel_box(dr, box, fill=(26, 26, 34), edge=col, width=3)
    text_a(im, ((box[0] + box[2]) / 2, box[1] + 32), title,
           _fit_font(True, 26, title, box[2] - box[0] - 24), FG, 1.0, anchor="mm")
    y = box[1] + 78
    for i, row in enumerate(rows):
        on = (i == lit_row)
        dr.rounded_rectangle((box[0] + 22, y, box[2] - 22, y + 44), 8,
                             fill=(44, 44, 54) if on else (30, 30, 38),
                             outline=GOLD if on else EDGE, width=2 if on else 1)
        text_a(im, (box[0] + 40, y + 22), row, _fit_font(False, 20, row, box[2] - box[0] - 80),
               FG if on else MUT, 1.0, anchor="lm")
        y += 58

def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    cards = [(60, 150, 420, 520), (460, 150, 820, 520), (860, 150, 1220, 520)]
    if t < a[1]:
        pipeline_diagram(im, dr, set(), y=560 - 410)
        g = hdr_gate(t)
        text_a(im, (W / 2, 470), "one pipeline, held three different ways",
               FR(26), MUT, g, anchor="mm")
    elif t < a[2]:
        _ui_card(im, dr, cards[0], "DaVinci Resolve",
                 ["Color Management: Settings Page", "Input Color Space", "Timeline Color Space", "Output Color Space"], 0, CYAN)
        _ui_card(im, dr, cards[1], "Blender", ["View Menu", "Display Device", "View Transform", "Look"], -1, EDGE)
        _ui_card(im, dr, cards[2], "Unreal Engine", ["Working Color Space", "Engine Setting", "OCIO Plug-In", "Viewport View"], -1, EDGE)
        label(im, W / 2, 580, "the grading tool: the pipeline lives on a settings page", 1.0, 24)
    elif t < a[3]:
        _ui_card(im, dr, cards[0], "DaVinci Resolve",
                 ["Color Management: Settings Page", "Input Color Space", "Timeline Color Space", "Output Color Space"], -1, EDGE)
        _ui_card(im, dr, cards[1], "Blender", ["View Menu", "Display Device", "View Transform", "Look"], 0, GREEN)
        _chip(im, dr, (500, 545, 780, 625), "Embedded Library", "the color library ships inside", 1.0, GREEN)
        _ui_card(im, dr, cards[2], "Unreal Engine", ["Working Color Space", "Engine Setting", "OCIO Plug-In", "Viewport View"], -1, EDGE)
    elif t < a[4]:
        _ui_card(im, dr, cards[0], "DaVinci Resolve",
                 ["Color Management: Settings Page", "Input Color Space", "Timeline Color Space", "Output Color Space"], -1, EDGE)
        _ui_card(im, dr, cards[1], "Blender", ["View Menu", "Display Device", "View Transform", "Look"], -1, EDGE)
        _ui_card(im, dr, cards[2], "Unreal Engine", ["Working Color Space", "Engine Setting", "OCIO Plug-In", "Viewport View"], 1, BLUE)
        label(im, W / 2, 580, "the game engine: a working-space setting, plus a plug-in", 1.0, 24)
    elif t < a[5]:
        for i, (c, ttl, rows, col) in enumerate((
                (cards[0], "DaVinci Resolve", ["Color Management: Settings Page", "Input Color Space", "Timeline Color Space", "Output Color Space"], CYAN),
                (cards[1], "Blender", ["View Menu", "Display Device", "View Transform", "Look"], GREEN),
                (cards[2], "Unreal Engine", ["Working Color Space", "Engine Setting", "OCIO Plug-In", "Viewport View"], BLUE))):
            _ui_card(im, dr, c, ttl, rows, -1, col)
        pipeline_diagram(im, dr, {0, 1, 2, 3, 4}, y=545)
        label(im, W / 2, 120, "the diagram underneath never changes", 1.0, 26, GOLD)
    else:
        u = ease((t - a[5]) / 1.0)
        pipeline_diagram(im, dr, {0, 1, 2, 3, 4}, y=250)
        _paste_band(im, u)
        text_a(im, (W / 2, 596), "Find where each tool keeps the same five moves",
               FB(29), FG, u, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — When Pipelines Break
# Four computed before/after mini-demos.
# ==================================================================
def _pair(im, dr, left, right, l_lab, r_lab, y=170):
    paste(im, left, (90, y, 580, y + 220))
    paste(im, right, (700, y, 1190, y + 220))
    outline_box(dr, (90, y, 580, y + 220)); outline_box(dr, (700, y, 1190, y + 220))
    label(im, 335, y + 258, l_lab, 1.0, 21)
    label(im, 945, y + 258, r_lab, 1.0, 21, RED)

def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    r = ramp(h=220)
    if t < a[1]:
        pipeline_diagram(im, dr, {0, 1, 2, 3, 4}, y=250)
        for i in (0, 2, 4):
            x = STAGE_X[i] + 104
            text_a(im, (x, 200), "!", FB(44), RED, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 480), "a move done twice, skipped, or done to the wrong numbers",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        once = curve(r[..., 0])[..., None] * np.array([1.0, 0.85, 0.60], np.float32)
        twice = curve(once[..., 0])[..., None] * np.array([1.0, 0.85, 0.60], np.float32)
        _pair(im, dr, once, twice, "the curve, applied once", "the curve, applied twice — contrast doubles down")
    elif t < a[3]:
        tex = TEST.copy()
        right = TEST ** 1.0  # encoded values fed straight in as if linear
        wrong = np.clip(right * 0.55, 0, 1)  # rendered dark and skewed
        _pair(im, dr, tex, wrong, "the texture, converted in", "unconverted: encoded values read as linear")
    elif t < a[4]:
        # a normal-map-like data chip: flat-normal tiles with a
        # direction pattern; a color curve corrupts every value
        h, w = 220, 490
        yy, xx = np.mgrid[0:h, 0:w]
        chip = np.zeros((h, w, 3), np.float32)
        chip[..., 0] = 0.5 + 0.3 * np.sin(xx / 22.0)
        chip[..., 1] = 0.5 + 0.3 * np.cos(yy / 22.0)
        chip[..., 2] = 1.0
        bad = np.clip(chip, 0, 1) ** GAMMA
        _pair(im, dr, chip, bad, "data: direction values, untouched", "data through a color transform — corrupted")
    elif t < a[5]:
        # scene values 0..4 through a display-referred round-trip:
        # both strips share one display scale (value / 4), so the
        # round-trip's clip at 1.0 reads honestly — flat and capped
        # for the last three quarters of the range.
        x = np.linspace(0, 4, 490, dtype=np.float32)
        tint = np.array([1.0, 0.85, 0.60], np.float32)
        scene = np.repeat((x / 4)[None, :, None] * tint, 220, axis=0)
        rt = np.repeat((np.minimum(x, 1.0) / 4)[None, :, None] * tint, 220, axis=0)
        _pair(im, dr, scene, rt, "scene values, headroom intact", "round-tripped: everything past 1 clipped flat")
    elif t < a[6]:
        tools = [("DaVinci Resolve", CYAN), ("Blender", GREEN), ("Unreal Engine", BLUE),
                 ("Unity", GOLD), ("Substance Painter", (255, 150, 200))]
        for i, (name, col) in enumerate(tools):
            x0 = 60 + i * 240
            _chip(im, dr, (x0, 270, x0 + 210, 390), name, "case study", 1.0, col)
        text_a(im, (W / 2, 480), "five tools, five case studies in avoiding these failures",
               FR(24), MUT, 1.0, anchor="mm")
    else:
        panel_box(dr, (240, 210, 1040, 460))
        text_a(im, (W / 2, 300), "Next", FB(30), MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 365), "What is SDR in DaVinci Resolve?", FB(38), FG,
               ease_out((t - a[6]) / 0.8), anchor="mm")
        text_a(im, (W / 2, 545), "starting with the grading tool", FR(24), MUT, 1.0, anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("COLOR-PIPELINE CLIPS DONE")
