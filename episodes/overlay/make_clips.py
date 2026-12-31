"""Animated clips for the Overlay episode — What is Overlay? (1280x720).

Created Dec 30, 2026, with the episode (Ep156, Blend Modes atlas). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers — a photographic
backdrop plate (the series’ neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer — are combined per pixel by
the actual W3C overlay rule on the same two layers: keyed to the
BACKDROP, B = 2·Cb·Cs when Cb <= 0.5, else 1 - 2(1-Cb)(1-Cs)
(Multiply doubled below the seam, Screen doubled above it). Every
demo computes it for real, including the HDR scenes, where the same
formula is applied to out-of-range backdrop values to show exactly
how the multiply half falls silent.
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


TAIL_PAD = {1: 0.35, 2: 0.35, 3: 0.35}  # placeholder; mirrors panels.TAIL_PAD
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
_rng = np.random.default_rng(136136)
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

MODES25 = ["Dissolve", "Darken", "Color Burn", "Linear Burn", "Darker Color",
           "Lighten", "Color Dodge", "Lighter Color", "Vivid Light",
           "Linear Light", "Pin Light", "Hard Mix", "Difference", "Exclusion",
           "Subtract", "Divide", "Hue", "Saturation", "Color", "Luminosity",
           "Multiply", "Screen", "Overlay", "Soft Light", "Hard Light"]


def overlay(back=None, top=None):
    """The mode itself: the weld keyed to the BACKDROP (W3C §10.1.4).
    Per channel: Cb <= 0.5 -> 2*Cb*Cs (Multiply doubled);
    Cb > 0.5 -> 1 - 2(1-Cb)(1-Cs) (Screen doubled)."""
    back = B if back is None else back
    top = T if top is None else top
    lo = 2.0 * back * top
    hi = 1.0 - 2.0 * (1.0 - back) * (1.0 - top)
    return np.where(back <= 0.5, lo, hi).astype(np.float32)

def _weld_bar(im, dr, y, axis_lab, lo_lab, hi_lab, alpha=1.0):
    """The weld diagram: a backdrop-value ramp split at the seam.
    The axis is the BACKDROP for Overlay — it is the backdrop's own
    value that chooses which half of the weld fires."""
    x0, x1 = 190, 1090
    grad = np.linspace(0, 1, x1 - x0, dtype=np.float32)
    ramp = np.repeat(np.repeat((grad * 255).astype(np.uint8)[None, :, None], 3, axis=2), 64, axis=0)
    im.alpha_composite(Image.fromarray(ramp, "RGB").convert("RGBA"), (x0, y))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((x0, y, x1, y + 64), 10, outline=EDGE, width=2)
    sx = x0 + (x1 - x0) // 2
    dr.line((sx, y - 14, sx, y + 78), fill=GOLD, width=4)
    text_a(im, (sx, y - 34), "the seam — backdrop at 50%", FB(23), GOLD, alpha, anchor="mm")
    text_a(im, ((x0 + sx) / 2, y + 32), lo_lab, FB(24), FG, alpha, anchor="mm")
    text_a(im, ((sx + x1) / 2, y + 32), hi_lab, FB(24), (20, 20, 26), alpha, anchor="mm")
    text_a(im, (x0, y + 96), axis_lab + ": black", FR(20), MUT, alpha, anchor="lm")
    text_a(im, (x1, y + 96), axis_lab + ": white", FR(20), MUT, alpha, anchor="rm")

def _decision_map(back):
    """Which half fires, per pixel, keyed to the BACKDROP's mean
    channel value (display proxy for the per-channel test)."""
    lum = back.mean(axis=-1)
    disp = np.zeros((*lum.shape, 3), np.float32)
    disp[lum <= 0.5] = (0.55, 0.16, 0.10)
    disp[lum > 0.5] = (0.15, 0.45, 0.65)
    return disp

def _overlay_plot(im, dr, cs_val, highlight=None):
    """Result vs backdrop value for a fixed top color: Multiply
    doubled below the seam, Screen doubled above it — the two
    halves meet at Cb = 0.5, where both return Cs itself."""
    x0, y0, x1, y1 = 150, 120, 1130, 520
    panel_box(dr, (x0, y0, x1, y1))
    cb = np.linspace(0, 1, 200)
    v = np.where(cb <= 0.5, 2 * cb * cs_val,
                 1 - 2 * (1 - cb) * (1 - cs_val))
    pts = [(x0 + 30 + c * (x1 - x0 - 60), y1 - 40 - vv * (y1 - y0 - 90))
           for c, vv in zip(cb, v)]
    dr.line(pts, fill=MUT, width=3)
    if highlight:
        sel = cb <= 0.5 if highlight == 'lo' else cb > 0.5
        pts2 = [p for p, s in zip(pts, sel) if s]
        if len(pts2) > 1:
            dr.line(pts2, fill=GOLD, width=5)
    sx = x0 + 30 + 0.5 * (x1 - x0 - 60)
    dr.line((sx, y0 + 30, sx, y1 - 40), fill=RED, width=2)
    text_a(im, (sx, y1 - 14), "the seam", FB(20), RED, 1.0, anchor="mm")
    text_a(im, (x0 + 30, y0 + 28), f"result vs backdrop, for Cs = {cs_val:.2f}", FB(21), FG,
           1.0, anchor="lm")

# ==================================================================
# BEAT 1 — The Backdrop Decides
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _weld_bar(im, dr, 300, "backdrop", "MULTIPLY, DOUBLED", "SCREEN, DOUBLED")
        text_a(im, (W / 2, 500), "screen, welded to multiply — and the backdrop holds the key",
               FB(27), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        _overlay_plot(im, dr, 0.75, highlight='lo')
        text_a(im, (W / 2, 596), "backdrop at or below fifty percent: twice the backdrop times the top color",
               FB(25), FG, 1.0, anchor="mm")
    elif t < a[3]:
        _overlay_plot(im, dr, 0.75, highlight='hi')
        text_a(im, (W / 2, 596), "backdrop above fifty percent: one minus twice the complements — screen, doubled",
               FB(25), FG, 1.0, anchor="mm")
    else:
        gray = np.full_like(T, 0.5)
        paste(im, gray, (70, 180, 600, 478))
        paste(im, overlay(B, gray), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "a top color of fifty percent gray", 1.0)
        label(im, 945, 514, "the backdrop, untouched", 1.0)
        text_a(im, (W / 2, 590), "2·Cb·0.5 = Cb   ·   1 − 2(1 − Cb)(0.5) = Cb",
               FR(23), MUT, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — Doubled, at the Seam
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        mult = B * T
        scr = 1.0 - (1.0 - B) * (1.0 - T)
        paste(im, mult, (70, 190, 600, 488))
        paste(im, scr, (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "multiply alone: mid-gray dragged down", 1.0, 19)
        label(im, 945, 524, "screen alone: mid-gray lifted", 1.0, 19)
    elif t < a[2]:
        half = np.full_like(B, 0.5)
        paste(im, half, (70, 180, 600, 478))
        paste(im, overlay(half, T), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "backdrop at fifty percent", 1.0)
        label(im, 945, 514, "the result is the top color itself", 1.0)
    elif t < a[3]:
        gray = np.full_like(T, 0.5)
        paste(im, overlay(B, gray), (70, 180, 600, 478))
        paste(im, B, (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "top at fifty percent gray: overlay", 1.0, 19)
        label(im, 945, 514, "the backdrop itself, pixel for pixel", 1.0, 19)
    else:
        panel_box(dr, (190, 230, 1090, 430))
        text_a(im, (W / 2, 300), "the seam belongs to the backdrop", FB(32), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 365), "the invisible value belongs to the top layer", FB(26), FG,
               1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — Contrast Around the Middle
# ==================================================================
def _ramp_strip(im, y, vals, lab):
    x0, x1 = 190, 1090
    strip = np.repeat(np.repeat((vals * 255).astype(np.uint8)[None, :, None], 3, axis=2), 56, axis=0)
    im.alpha_composite(Image.fromarray(strip, "RGB").convert("RGBA"), (x0, y))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((x0, y, x1, y + 56), 10, outline=EDGE, width=2)
    text_a(im, (W / 2, y + 84), lab, FR(21), MUT, 1.0, anchor="mm")

def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        full_plate(im, overlay())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "overlay, computed: dark multiplied down, bright screened up",
               FB(25), FG, 1.0, anchor="mm")
    elif t < a[2]:
        ramp = np.linspace(0, 1, 900, dtype=np.float32)
        topv = np.float32(0.75)
        out = np.where(ramp <= 0.5, 2 * ramp * topv,
                       1 - 2 * (1 - ramp) * (1 - topv)).astype(np.float32)
        _ramp_strip(im, 220, ramp, "the backdrop, black to white")
        _ramp_strip(im, 400, out, "under a fixed top: the ends pull away, the middle holds")
    elif t < a[3]:
        paste(im, B, (70, 180, 600, 478))
        paste(im, overlay(B, B), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "the photograph", 1.0)
        label(im, 945, 514, "overlaid with itself: one contrast pass", 1.0, 19)
    else:
        split = (B <= 0.5).astype(np.int32).sum(axis=-1)
        mask = ((split > 0) & (split < 3))[..., None]
        hl = np.where(mask, np.array([1.0, 0.85, 0.2], np.float32), B * 0.45)
        full_plate(im, hl.astype(np.float32))
        frac = float(((split > 0) & (split < 3)).mean() * 100)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), f"channels disagreeing at the seam: {frac:.0f}% of pixels (lit) — hues shift too",
               FB(25), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — Everywhere but Thirty-Two-Bit
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        chans = []
        for ch in range(3):
            one = np.zeros_like(B); one[..., ch] = B[..., ch]
            topc = np.zeros_like(T); topc[..., ch] = T[..., ch]
            chans.append(overlay(one, topc).sum(axis=-1) / 1.0)
        for i, nm in enumerate(("red channel", "green channel", "blue channel")):
            x0 = 70 + i * 410
            gray = np.repeat(chans[i][..., None], 3, axis=2)
            paste(im, np.clip(gray, 0, 1).astype(np.float32), (x0, 200, x0 + 370, 470))
            label(im, x0 + 185, 506, nm + ", welded alone", 1.0, 18)
        dr = ImageDraw.Draw(im)
        for i in range(3):
            x0 = 70 + i * 410
            outline_box(dr, (x0, 200, x0 + 370, 470))
        text_a(im, (W / 2, 580), "separable: no channel ever consults the whole color",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[2]:
        _chip(im, dr, (90, 230, 420, 350), "PDF", "in the blend list", 1.0)
        _chip(im, dr, (475, 230, 805, 350), "CSS", "in the specification", 1.0)
        _chip(im, dr, (860, 230, 1190, 350), "Photoshop", "the contrast shelf", 1.0)
        text_a(im, (W / 2, 460), "carried into GIMP, Krita and the editors that mirror the shelf",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        _chip(im, dr, (240, 230, 1040, 390), "Photoshop 32-Bit", "overlay is not on the list", 1.0, title_col=RED)
        text_a(im, (W / 2, 480), "normal · dissolve · multiply · lighten · difference · the component modes",
               FR(22), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        hdr = overlay(B * 12.0, T)
        disp = (hdr / 12.0) / (1.0 + hdr / 12.0) * 2
        paste(im, overlay(), (70, 180, 600, 478))
        paste(im, np.clip(disp, 0, 1), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "in 0–1: both halves fire", 1.0, 19)
        label(im, 945, 514, "in HDR (×12): nearly all screen, doubled", 1.0, 19)
        frac = float((B > 0.5).mean() * 100)
        text_a(im, (W / 2, 590), f"even in 0–1, {frac:.0f}% of backdrop channels already sit above the seam",
               FR(23), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        panel_box(dr, (190, 230, 1090, 430))
        text_a(im, (W / 2, 330), "the same weld, softened — a gentler touch",
               FB(30), FG, 1.0, anchor="mm")
    else:
        panel_box(dr, (190, 210, 1090, 440))
        text_a(im, (W / 2, 300), "Multiply below the seam · Screen above it", FB(32), GOLD,
               1.0, anchor="mm")
        text_a(im, (W / 2, 380), "Next: Soft Light",
               FB(26), FG, ease_out((t - a[5]) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("OVERLAY CLIPS DONE")
