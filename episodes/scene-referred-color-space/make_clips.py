"""Animated clips for the Scene-Referred Color Space episode — What is a
Scene-Referred Color Space? (1280x720), Episode 160, Color in
Software appendix.

Created Dec 30, 2026, with the episode (appendix wave). Four beats
rendered at FULL segment length (no looping in the build), 30 fps
true unique frames, timed from the ASR sentence anchors in
timings.json.

The demos are computed, not drawn: one small scene kept as ratios
(lamp / window / sun at 1 / 10 / 1000) is mapped into unbounded
linear values; the display-referred contrast applies a computed
tone curve (v / (1 + v)) and a computed hard clip (min(v, 1)) to
the same log-spaced ramp; the addition demo adds two real lamp
renders as pixel arrays (the sum panel IS A + B); exposure is one
multiply applied to the ladder. Scaffolding mirrors dissolve.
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


TAIL_PAD = {1: 0.44, 2: 0.42, 3: 0.4}  # placeholder; mirrors panels.TAIL_PAD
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


# ==================================================================
# The two layers and the dissolve rule itself.
# B: the photographic backdrop (neon-street plate), float 0..1.
# T: the synthetic colour-poster top layer, float 0..1 — a hue sweep
#    with a warm radial glow and a mid-gray band, so every demo has
#    saturated colour, a highlight and a neutral to work with.
# U: one fixed-seed uniform random field per frame size. Dissolve is
#    selection by U < alpha — per PIXEL, all channels together.
# ==================================================================
def _load_backdrop():
    im = Image.open(os.path.join(HERE, "plates", "backdrop.png")).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255.0

B = _load_backdrop()
_rng = np.random.default_rng(134134)
U = _rng.random((H, W), dtype=np.float32)

def _make_top():
    """The top layer: a sunset-poster gradient (deep violet → magenta
    → orange → gold, top to bottom) with a warm glow disc and a
    mid-gray band low in the frame — saturated colour, a highlight
    and a neutral in one layer, like a colour plate in an editor."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = (yy / H)[..., None]
    stops = [(0.0, (0.10, 0.05, 0.25)), (0.38, (0.52, 0.10, 0.44)),
             (0.68, (0.94, 0.34, 0.14)), (0.88, (1.00, 0.72, 0.34)),
             (1.0, (0.55, 0.22, 0.30))]
    top = np.zeros((H, W, 3), np.float32)
    for (v0, c0), (v1, c1) in zip(stops, stops[1:]):
        m = (v >= v0) & (v <= v1)
        u = np.clip((v - v0) / max(v1 - v0, 1e-6), 0, 1)
        for ch in range(3):
            top[..., ch] = np.where(m[..., 0], c0[ch] + (c1[ch] - c0[ch]) * u[..., 0],
                                    top[..., ch])
    # warm radial glow disc, upper right
    d2 = ((xx - 0.70 * W) / (0.30 * W)) ** 2 + ((yy - 0.34 * H) / (0.30 * H)) ** 2
    glow = np.clip(1.0 - d2, 0, 1) ** 1.5
    warm = np.array([1.0, 0.88, 0.62], dtype=np.float32)
    top = top * (1 - glow[..., None] * 0.85) + warm * (glow[..., None] * 0.85)
    # mid-gray horizontal band near the bottom
    band = (yy > 0.90 * H) & (yy < 0.97 * H)
    top[band] = 0.52
    return top.astype(np.float32)

T = _make_top()

def dissolve(alpha, opacity=1.0, back=None, top=None, u=None):
    """The mode itself: per-pixel selection, probability = alpha *
    opacity. Returns float 0..1 RGB. (For HDR scenes the caller
    passes scaled arrays; selection is range-free.)"""
    back = B if back is None else back
    top = T if top is None else top
    u = U if u is None else u
    sel = (u < alpha * opacity)[..., None]
    return np.where(sel, top, back)

def normal(alpha, opacity=1.0, back=None, top=None):
    back = B if back is None else back
    top = T if top is None else top
    a = (alpha * opacity)[..., None]
    return top * a + back * (1 - a)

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

def full_plate(im, arr, dim=1.0):
    paste(im, arr * dim, (0, 0, W, H))

# ==================================================================
# Shared scene data for the four demos. One small scene, kept as
# RATIOS: a lamp, a window and the sun at relative brightness
# 1 / 10 / 1000. Every demo below is computed from these numbers
# (or from real pixel arrays built from them) — nothing is faked
# with a drawn gradient where a value is claimed.
# ==================================================================
LADDER_NAMES = ["Lamp", "Window", "Sun"]
LADDER_VALS = np.array([1.0, 10.0, 1000.0], dtype=np.float64)


def _swatch(v):
    """Display swatch for a scene value: the honest tone map
    v / (1 + v), warmed — a preview only; the stored value is v."""
    m = float(v) / (1.0 + float(v))
    return tuple(int(round(255 * c)) for c in (m, m * 0.93, m * 0.80))


def _log_frac(v, vmax=1000.0):
    return math.log10(max(float(v), 1.0)) / math.log10(vmax)


def _ladder(im, dr, vals, x0=150, y0=170, row_h=110, bar_x=430, bar_max=620,
            alpha=1.0, suffix=""):
    for i, (name, v) in enumerate(zip(LADDER_NAMES, vals)):
        y = y0 + i * row_h
        dr.rounded_rectangle((x0, y, x0 + 190, y + 64), 10,
                             fill=_swatch(v), outline=EDGE, width=2)
        text_a(im, (x0 + 95, y + 32), name, FB(26), (18, 18, 22), alpha, anchor="mm")
        bw = 60 + bar_max * _log_frac(v)
        dr.rounded_rectangle((bar_x, y + 12, bar_x + bw, y + 52), 8,
                             fill=mix(BG, GOLD, alpha), outline=mix(BG, EDGE, alpha), width=2)
        lab = f"Value {v:g}{suffix}"
        font = _fit_font(True, 25, lab, 300)
        tw = dr.textlength(lab, font=font)
        if bar_x + bw + 22 + tw <= 1255:
            text_a(im, (bar_x + bw + 22, y + 32), lab, font, FG, alpha, anchor="lm")
        else:  # long bar + long label: sit inside the bar, right-aligned
            text_a(im, (bar_x + bw - 14, y + 32), lab, font, (18, 18, 22), alpha, anchor="rm")


# ==================================================================
# BEAT 1 — Numbers That Describe the Scene
# A brightness ladder (lamp / window / sun at 1 / 10 / 1000) mapped
# into unbounded linear values; doubling light doubles the number;
# the axis runs past one with no fixed ceiling.
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        full_plate(im, B * 0.82)
        g = hdr_gate(t)
        text_a(im, (W / 2, 268), "Scene-Referred", FB(64), FG, g, anchor="mm")
        text_a(im, (W / 2, 336), "values proportional to the light itself",
               FR(27), MUT, g, anchor="mm")
    elif t < a[3]:
        u = ease_out((t - a[1]) / 0.8)
        _ladder(im, dr, LADDER_VALS, alpha=u)
        text_a(im, (W / 2, 545), "the ratios survive: each step is the real step",
               FR(25), MUT, u, anchor="mm")
    elif t < a[5]:
        u = ease((t - a[3]) / max(a[5] - a[3] - 0.6, 0.6))
        v0 = 1.0
        v = v0 * (1.0 + u)  # the value doubles as the light doubles
        _chip(im, dr, (170, 210, 470, 330), "One Lamp", f"Value {v0:g}", 1.0, CYAN)
        arrow(dr, (490, 270), (640, 270))
        text_a(im, (565, 225), "Light ×2", FB(24), FG, 1.0, anchor="mm")
        _chip(im, dr, (660, 210, 960, 330), "Two Lamps", f"Value {v:g}", 1.0, GOLD)
        text_a(im, (W / 2, 470), "double the light — double the number",
               FB(29), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 515), "linear means the arithmetic keeps the ratio",
               FR(24), MUT, 1.0, anchor="mm")
    else:
        y = 320
        dr.line((90, y, 1150, y), fill=FG, width=3)
        arrow(dr, (1150, y), (1245, y), fill=GOLD, width=4, head=14)
        for v, lab in ((1, "1"), (2, "2"), (10, "10"), (100, "100"), (1000, "1000")):
            x = 110 + 900 * _log_frac(v)
            dr.line((x, y - 14, x, y + 14), fill=FG, width=3)
            text_a(im, (x, y - 48), lab, FB(26), FG, 1.0, anchor="mm")
        dr.line((110, y - 90, 110, y + 90), fill=RED, width=4)
        text_a(im, (118, y + 130), "Where Displays Stop", FB(22), RED, 1.0, anchor="lm")
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Unbounded — No Fixed Ceiling",
               FB(31), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 2 — The Other Kind: Display-Referred
# The same scene squeezed into a 0..1 box: a computed tone curve
# (v / (1 + v)) beside a computed hard clip (min(v, 1)) on the same
# log-spaced value ramp; past the ceiling, values flatten.
# ==================================================================
RAMP = np.logspace(-2, 3, 560)  # scene values 0.01..1000, log-spaced


def _curve_panel(im, dr, box, mapped, title, col):
    x0, y0, x1, y1 = box
    panel_box(dr, box)
    pts = []
    for i, mv in enumerate(mapped):
        px = x0 + 26 + (x1 - x0 - 52) * i / (len(mapped) - 1)
        py = y1 - 34 - (y1 - y0 - 110) * float(mv)
        pts.append((px, py))
    dr.line(pts, fill=col, width=4)
    ceil_y = y1 - 34 - (y1 - y0 - 110) * 1.0
    dr.line((x0 + 26, ceil_y, x1 - 26, ceil_y), fill=RED, width=2)
    text_a(im, ((x0 + x1) / 2, y0 + 34), title,
           _fit_font(True, 25, title, (x1 - x0) - 30), FG, 1.0, anchor="mm")
    text_a(im, (x1 - 30, ceil_y - 22), "Ceiling 1", FB(19), RED, 1.0, anchor="rm")


def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[2]:
        strip = np.zeros((150, 1060, 3), np.float32)
        for i, v in enumerate(np.logspace(0, 3, 1060)):
            strip[:, i] = np.array(_swatch(v), np.float32) / 255.0
        paste(im, strip, (110, 235, 1170, 385))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (110, 235, 1170, 385))
        g = hdr_gate(t)
        text_a(im, (W / 2, 175), "The Same Scene, Values to 1000",
               FB(30), FG, g, anchor="mm")
        label(im, 640, 440, "Scene-Referred — Room to Breathe", 1.0)
    elif t < a[4]:
        _curve_panel(im, dr, (70, 150, 610, 520), RAMP / (1.0 + RAMP),
                     "Tone Curve — Squeezed", CYAN)
        _curve_panel(im, dr, (670, 150, 1210, 520), np.minimum(RAMP, 1.0) / 1.0,
                     "Hard Clip — Flattened", GOLD)
        text_a(im, (W / 2, 580), "past the ceiling, distinct values land on one white",
               FR(25), MUT, 1.0, anchor="mm")
    else:
        panel_box(dr, (240, 150, 1040, 470))
        text_a(im, (640, 195), "Display-Referred — 0 to 1", FB(30), FG,
               hdr_gate(t), anchor="mm")
        paste(im, B, (290, 235, 700, 430))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (290, 235, 700, 430))
        label(im, 495, 452, "The sRGB Photograph", 1.0, 20)
        dr.rounded_rectangle((760, 235, 990, 330), 10, fill=(255, 255, 255),
                             outline=EDGE, width=2)
        text_a(im, (875, 282), "Clipped White", FB(21), (18, 18, 22), 1.0, anchor="mm")
        text_a(im, (875, 385), "Highlights Flatten Here", FR(20), MUT, 1.0, anchor="mm")
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "The Look Is Already Baked In",
               FB(31), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 3 — Why Work Scene-Referred
# Real pixel arrays: two lamp renders (Gaussian glows on black)
# added together — the sum panel IS A + B; then exposure as one
# multiply (×2) shifting the whole ladder.
# ==================================================================
_gyy, _gxx = np.mgrid[0:300, 0:530].astype(np.float32)


def _lamp(cx):
    d2 = ((_gxx - cx) / 95.0) ** 2 + ((_gyy - 150) / 95.0) ** 2
    g = np.exp(-d2).astype(np.float32)
    warm = np.array([1.0, 0.86, 0.60], dtype=np.float32)
    return g[..., None] * warm


LAMP_A = _lamp(190)
LAMP_B = _lamp(340)
LAMP_SUM = LAMP_A + LAMP_B  # the computed addition the beat claims


def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[2]:
        # singles shown at half scale so the sum (next phase) can be
        # honestly brighter on the same display scale
        paste(im, LAMP_A * 0.5, (70, 150, 600, 450))
        paste(im, LAMP_B * 0.5, (680, 150, 1210, 450))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 150, 600, 450)); outline_box(dr, (680, 150, 1210, 450))
        label(im, 335, 490, "Lamp One", 1.0)
        label(im, 945, 490, "Lamp Two", 1.0)
    elif t < a[4]:
        paste(im, LAMP_A * 0.5, (40, 170, 380, 362))
        paste(im, LAMP_B * 0.5, (470, 170, 810, 362))
        paste(im, LAMP_SUM * 0.5, (900, 170, 1240, 362))
        dr = ImageDraw.Draw(im)
        for bx in ((40, 170, 380, 362), (470, 170, 810, 362), (900, 170, 1240, 362)):
            outline_box(dr, bx)
        text_a(im, (428, 266), "+", FB(44), FG, 1.0, anchor="mm")
        text_a(im, (858, 266), "=", FB(44), FG, 1.0, anchor="mm")
        label(im, 210, 402, "Lamp One", 1.0, 20)
        label(im, 640, 402, "Lamp Two", 1.0, 20)
        label(im, 1070, 402, "Both — Added", 1.0, 20)
        text_a(im, (W / 2, 520), "two lamps render, added, equal both lamps lit",
               FR(25), MUT, 1.0, anchor="mm")
    else:
        u = ease((t - a[4]) / max(seg_dur(3) - a[4] - 0.8, 0.8))
        vals = LADDER_VALS * (1.0 + u)  # exposure: one multiply, ×1 → ×2
        _ladder(im, dr, vals, suffix=f"  (×{1.0 + u:.1f})")
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Exposure — One Multiply Shifts Everything",
               FB(29), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 4 — Where You Have Already Met It
# A family portrait: ACEScg and scRGB (later ACES2065-1 and the
# OCIO scene_linear role) inside the scene-referred tent; the
# display-referred sRGB photograph outside it; an arrow forward
# to the pipeline diagram motif.
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    tent = (70, 120, 830, 560)
    if t < a[5]:
        dr.rounded_rectangle(tent, 22, fill=PANEL, outline=GOLD, width=3)
        text_a(im, ((tent[0] + tent[2]) / 2, tent[1] + 42), "Scene-Referred",
               FB(34), GOLD, hdr_gate(t), anchor="mm")
        _chip(im, dr, (120, 210, 440, 330), "ACEScg", "Cinema Working Space", 1.0, CYAN)
        _chip(im, dr, (460, 210, 780, 330), "scRGB", "Float, for High Dynamic Range", 1.0, GREEN)
        if t >= a[3]:
            _chip(im, dr, (120, 360, 440, 480), "ACES2065-1", "The Archive Encoding", 1.0, GOLD)
            _chip(im, dr, (460, 360, 780, 480), "OCIO", "The scene_linear Role", 1.0, BLUE)
        paste(im, B, (880, 210, 1210, 405))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (880, 210, 1210, 405))
        label(im, 1045, 448, "sRGB Photo — Display-Referred", 1.0, 20)
        text_a(im, (1045, 500), "Outside the Tent", FR(21), MUT, 1.0, anchor="mm")
    else:
        steps = ["Input", "Working Space", "Work", "Output", "Display"]
        x = 60
        for i, s in enumerate(steps):
            box = (x, 250, x + 205, 350)
            panel_box(dr, box, edge=GOLD if i == 1 else EDGE)
            text_a(im, ((box[0] + box[2]) / 2, 300), s,
                   _fit_font(True, 24, s, 180), FG, 1.0, anchor="mm")
            if i < len(steps) - 1:
                arrow(dr, (x + 212, 300), (x + 238, 300))
            x += 243
        text_a(im, (W / 2, 190), "One Diagram for Every Tool",
               FB(32), FG, hdr_gate(t), anchor="mm")
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Next — What Is a Color Pipeline?",
               FB(31), FG, 1.0, anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("SCENE-REFERRED-COLOR-SPACE CLIPS DONE")
