"""Animated clips for the SDR in Substance Painter episode — What is
SDR in Substance Painter? (1280x720).

Created Dec 30, 2026, with the episode (Ep170, Color in Software
appendix). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

Schematic cards only (the appendix register: no photographic plate
carries these demos). Beat 1's demo is computed, not drawn: a painted
swatch patch is shown as authored on the monitor, then the SAME
values are reinterpreted as linear inside the renderer card and
re-encoded for display with the exact sRGB encode — the mismatch is
the arithmetic, not an artist's impression. Beats 2-4 are diagrams
of the documented machinery: the Legacy fixed pipeline with its
config-shaped hole, the 7.4 engine/config menus and the config.ocio
chip the project gains, and the channel split with the $colorSpace
export stamp.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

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


TAIL_PAD = {1: 0.1, 2: 0.31, 3: 0.46}  # placeholder; mirrors panels.TAIL_PAD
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
# The painted patch and the reinterpretation arithmetic (beat 1).
# PATCH: a painted swatch field — the approved red (0.72, 0.18, 0.12)
# with a painterly falloff across the card, stored as sRGB-encoded
# values, exactly what the painter picked by eye.
# REINTERPRETED: the renderer takes those same stored values as
# LINEAR, then its output is encoded back to sRGB for the screen
# (the exact sRGB encode) — every pixel lands brighter and washed.
# ==================================================================
def _srgb_encode(c):
    c = np.clip(c, 0.0, 1.0)
    return np.where(c <= 0.0031308, 12.92 * c,
                    1.055 * np.power(c, 1.0 / 2.4) - 0.055)


def _make_patch():
    yy, xx = np.mgrid[0:300, 0:470].astype(np.float32)
    fall = 0.82 + 0.18 * (1.0 - xx / 470.0) - 0.10 * (yy / 300.0)
    base = np.array([0.72, 0.18, 0.12], dtype=np.float32)
    patch = base[None, None, :] * fall[..., None]
    # a worn stripe and a rust fleck, so the patch reads as painted
    stripe = (np.abs(yy - 0.62 * 300) < 7)
    patch[stripe] *= 0.72
    fleck = ((xx - 350) ** 2 + (yy - 80) ** 2) < 26 ** 2
    patch[fleck] = np.array([0.45, 0.26, 0.10], dtype=np.float32)
    return np.clip(patch, 0, 1).astype(np.float32)


PATCH = _make_patch()
REINTERPRETED = _srgb_encode(PATCH).astype(np.float32)
PICKED = (0.72, 0.18, 0.12)


def _dashed(dr, box, fill, dash=16, gap=10, width=3):
    x0, y0, x1, y1 = box
    for (ax, ay, bx, by) in ((x0, y0, x1, y0), (x1, y0, x1, y1),
                             (x1, y1, x0, y1), (x0, y1, x0, y0)):
        L = max(abs(bx - ax), abs(by - ay))
        n = int(L // (dash + gap)) + 1
        for i in range(n):
            u0 = i * (dash + gap) / L
            u1 = min(u0 + dash / L, 1.0)
            dr.line([(ax + (bx - ax) * u0, ay + (by - ay) * u0),
                     (ax + (bx - ax) * u1, ay + (by - ay) * u1)],
                    fill=fill, width=width)


def _swatch_grid(im, dr, x0, y0, picked_idx=7):
    cols = [(0.45, 0.26, 0.10), (0.20, 0.35, 0.55), (0.30, 0.45, 0.25),
            (0.55, 0.50, 0.45), (0.15, 0.15, 0.18), (0.65, 0.55, 0.20),
            (0.35, 0.20, 0.45), PICKED, (0.75, 0.70, 0.65),
            (0.25, 0.55, 0.60), (0.50, 0.35, 0.20), (0.10, 0.30, 0.35)]
    for i, c in enumerate(cols):
        r, cc = divmod(i, 4)
        box = (x0 + cc * 74, y0 + r * 74, x0 + cc * 74 + 62, y0 + r * 74 + 62)
        dr.rounded_rectangle(box, 8, fill=tuple(int(v * 255) for v in c),
                             outline=GOLD if i == picked_idx else EDGE,
                             width=4 if i == picked_idx else 2)


# ==================================================================
# BEAT 1 — The Painter's Problem
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[2]:
        panel_box(dr, (120, 110, 1160, 560))
        text_a(im, (W / 2, 152), "The Viewport — A Model Being Painted",
               FB(28), FG, hdr_gate(t), anchor="mm")
        _swatch_grid(im, dr, 170, 210)
        paste(im, PATCH, (520, 200, 990, 500))
        outline_box(dr, (520, 200, 990, 500))
        text_a(im, (1015, 290), "the exact red,", FR(24), MUT, 1.0, anchor="lm")
        text_a(im, (1015, 326), "picked by eye", FR(24), MUT, 1.0, anchor="lm")
        text_a(im, (755, 532), "0.72 · 0.18 · 0.12", FB(24), GOLD, 1.0, anchor="mm")
    elif t < a[4]:
        u = ease((t - a[2]) / max(a[4] - a[2], 0.5))
        panel_box(dr, (80, 190, 470, 470))
        text_a(im, (275, 330), "Painter", FB(34), FG, 1.0, anchor="mm")
        panel_box(dr, (810, 190, 1200, 470))
        text_a(im, (1005, 330), "The Renderer", FB(34), FG, 1.0, anchor="mm")
        x = 500 + u * 280
        dr.rounded_rectangle((x, 285, x + 130, 375), 10,
                             fill=tuple(int(v * 255) for v in PICKED),
                             outline=GOLD, width=3)
        text_a(im, (565 + u * 280, 415), "the texture", FR(22), MUT, 1.0, anchor="mm")
        arrow(dr, (500, 250), (790, 250), fill=MUT)
        text_a(im, (645, 222), "export", FB(23), FG, 1.0, anchor="mm")
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "lit by lights the painter never saw",
               FB(28), FG, 1.0, anchor="mm")
    else:
        paste(im, PATCH, (70, 150, 540, 450))
        paste(im, REINTERPRETED, (740, 150, 1210, 450))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 150, 540, 450)); outline_box(dr, (740, 150, 1210, 450))
        label(im, 305, 486, "on the monitor — as approved", 1.0)
        label(im, 975, 486, "in the renderer — same values, read as linear", 1.0)
        label(im, 305, 524, "0.72 · 0.18 · 0.12", 1.0, 20, GOLD)
        label(im, 975, 524, "0.72 · 0.18 · 0.12", 1.0, 20, GOLD)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "the red that was approved is not the red that renders",
               FB(29), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 2 — Legacy: The Fixed Assumption
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        panel_box(dr, (290, 200, 990, 470))
        text_a(im, (W / 2, 292), "Legacy", FB(58), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 352), "the default engine", FR(26), MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 408), "one fixed assumption, kept from before",
               FR(24), FG, hdr_gate(t), anchor="mm")
    elif t < a[3]:
        u = ease_out((t - a[1]) / 0.8)
        steps = [("sRGB", "color textures in"), ("Linear sRGB", "the work happens here"),
                 ("Display", "gamma correction applied")]
        for i, (name, sub) in enumerate(steps):
            x0 = 60 + i * 410
            _chip(im, dr, (x0, 240, x0 + 360, 380), name, sub, u,
                  CYAN if i == 1 else GOLD)
            if i < 2:
                arrow(dr, (x0 + 368, 310), (x0 + 402, 310), fill=mix(BG, MUT, u))
        text_a(im, (W / 2, 480), "predefined — built into the program",
               FR(25), MUT, u, anchor="mm")
        text_a(im, (W / 2, 545), "ASSUMED, NOT DECLARED",
               FB(34), RED, u, anchor="mm")
    else:
        panel_box(dr, (150, 150, 700, 520))
        text_a(im, (425, 200), "The Project", FB(30), FG, 1.0, anchor="mm")
        text_a(im, (425, 300), "textures · channels · work", FR(24), MUT, 1.0, anchor="mm")
        _dashed(dr, (830, 210, 1090, 400), mix(BG, RED, 0.9))
        text_a(im, (960, 272), "config", FR(24), RED, 1.0, anchor="mm")
        text_a(im, (960, 308), "file", FR(24), RED, 1.0, anchor="mm")
        text_a(im, (960, 362), "— none —", FB(26), RED, 1.0, anchor="mm")
        text_a(im, (960, 440), "nothing declares", FR(21), MUT, 1.0, anchor="mm")
        text_a(im, (960, 468), "what the numbers mean", FR(21), MUT, 1.0, anchor="mm")
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "an assumption cannot travel with it — a declaration can",
               FB(28), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 3 — Twenty Twenty-One: Painter Learns Configurations
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        text_a(im, (W / 2, 250), "November 2021", FB(64), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 330), "Painter 7.4 arrives", FB(36), GOLD, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 396), "carrying OCIO — version two", FR(27), MUT,
               hdr_gate(t), anchor="mm")
    elif t < a[2]:
        u = ease_out((t - a[1]) / 0.8)
        text_a(im, (W / 2, 168), "Choose the Color Management Engine",
               FB(30), FG, u, anchor="mm")
        for i, (name, sub) in enumerate([("Legacy", "the fixed assumption"),
                                         ("OpenColorIO", "works from a configuration"),
                                         ("Adobe ACE", "Adobe's own engine")]):
            x0 = 60 + i * 410
            _chip(im, dr, (x0, 250, x0 + 360, 400), name, sub, u,
                  GOLD if i == 1 else FG)
    elif t < a[3]:
        u = ease_out((t - a[2]) / 0.8)
        text_a(im, (W / 2, 150), "The Configurations Adobe Ships",
               FB(30), FG, u, anchor="mm")
        cfgs = [("Substance", "working space: Linear"),
                ("ACES 1.0.3", "working space: ACEScg"),
                ("ACES 1.2", "working space: ACEScg"),
                ("Custom", "the studio's own")]
        for i, (name, sub) in enumerate(cfgs):
            r, c = divmod(i, 2)
            x0, y0 = 90 + c * 570, 210 + r * 170
            _chip(im, dr, (x0, y0, x0 + 520, y0 + 130), name, sub, u, CYAN)
    else:
        u = ease((t - a[3]) / max(seg_dur(3) - a[3] - 0.6, 0.5))
        panel_box(dr, (240, 170, 1040, 500))
        text_a(im, (W / 2, 225), "The Project", FB(32), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 300), "textures · channels · work", FR(24), MUT, 1.0, anchor="mm")
        x = 240 + u * 400
        dr.rounded_rectangle((x, 360, x + 300, 440), 12, fill=(34, 34, 44),
                             outline=GOLD, width=3)
        text_a(im, (x + 150, 400), "config.ocio", FB(28), GOLD, 1.0, anchor="mm")
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "the declaration travels with the work",
               FB(29), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 4 — Not Every Channel Is Color
# ==================================================================
COLOR_CH = ["Base Color", "Diffuse", "Coat Color", "Scattering", "Transmissive"]
DATA_CH = ["Roughness", "Metalness", "Normal", "Ambient Occlusion"]


def _ch_chip(im, dr, box, name, alpha, col):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    text_a(im, (cx, (box[1] + box[3]) / 2), name,
           _fit_font(True, 24, name, (box[2] - box[0]) - 20), col, alpha, anchor="mm")


def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[2]:
        panel_box(dr, (330, 92, 950, 640))
        text_a(im, (W / 2, 128), "One Texture Set — Every Channel",
               FB(26), FG, hdr_gate(t), anchor="mm")
        names = COLOR_CH + DATA_CH
        for i, name in enumerate(names):
            y0 = 152 + i * 52
            _ch_chip(im, dr, (370, y0, 910, y0 + 44), name, 1.0,
                     CYAN if i < len(COLOR_CH) else MUT)
    elif t < a[4]:
        # color channels route THROUGH the transform; data routes AROUND
        for i, name in enumerate(COLOR_CH):
            y0 = 110 + i * 62
            _ch_chip(im, dr, (50, y0, 330, y0 + 50), name, 1.0, CYAN)
            _ch_chip(im, dr, (950, y0, 1230, y0 + 50), name, 1.0, CYAN)
        panel_box(dr, (470, 180, 810, 330), fill=(34, 34, 44), edge=GOLD, width=3)
        text_a(im, (640, 240), "Color", FB(28), GOLD, 1.0, anchor="mm")
        text_a(im, (640, 282), "Transform", FB(28), GOLD, 1.0, anchor="mm")
        for i in range(len(COLOR_CH)):
            y = 135 + i * 62
            arrow(dr, (340, y), (462, 255), fill=CYAN, width=2, head=8)
            arrow(dr, (818, 255), (942, y), fill=CYAN, width=2, head=8)
        for i, name in enumerate(DATA_CH):
            y0 = 470 + i * 56
            _ch_chip(im, dr, (50, y0, 330, y0 + 46), name, 1.0, MUT)
            _ch_chip(im, dr, (950, y0, 1230, y0 + 46), name, 1.0, MUT)
            arrow(dr, (340, y0 + 23), (942, y0 + 23), fill=MUT, width=2, head=8)
        text_a(im, (640, 400), "data passes around it — untouched",
               FR(23), MUT, 1.0, anchor="mm")
    elif t < a[6]:
        text_a(im, (W / 2, 190), "The Viewport: A Display Transform, Switchable per View",
               FB(27), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 300), "At Export: The Color Space Is Set per Bit Depth",
               FB(27), FG, 1.0, anchor="mm")
        panel_box(dr, (140, 380, 1140, 480))
        pre = "housing_basecolor_"
        stamp = "$colorSpace" if t < a[6] - 1.2 else "sRGB"
        col = GOLD if stamp == "$colorSpace" else GREEN
        full = pre + stamp + ".png"
        text_a(im, (W / 2, 430), full, _fit_font(True, 34, full, 950), FG, 1.0, anchor="mm")
        tw_stamp = tw(FB(34), stamp)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "the file announces its own meaning",
               FB(29), FG, 1.0, anchor="mm")
    else:
        panel_box(dr, (190, 220, 1090, 460))
        text_a(im, (W / 2, 310), "Next: What is HDR in Substance Painter?",
               FB(33), FG, ease_out((t - a[6]) / 0.8), anchor="mm")
        text_a(im, (W / 2, 372), "the same painter, with the lights turned all the way up",
               FR(24), MUT, ease_out((t - a[6]) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("SUBSTANCE-PAINTER-SDR CLIPS DONE")
