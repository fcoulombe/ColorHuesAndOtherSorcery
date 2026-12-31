"""Animated clips for the Color Burn episode — What is Color Burn? (1280x720).

Created Dec 30, 2026, with the episode (Ep136, Blend Modes atlas). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers — a photographic
backdrop plate (the series' neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer — are combined per pixel by
the actual W3C color-burn rule on the same two layers (the
photographic backdrop plate, plates/backdrop.png, and the
synthetic colour-poster top layer): B = 1 - min(1, (1-Cb)/Cs)
with the spec's own pins (Cb == 1 -> 1, checked first; Cs == 0
-> 0). Every demo computes it for real, including the HDR
scenes, where the same formula is applied to out-of-range
values to show exactly how it stops meaning burn.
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


def burn(back=None, top=None):
    """Color Burn, W3C §10.1.8 with the spec's pins in order."""
    back = B if back is None else back
    top = T if top is None else top
    with np.errstate(divide="ignore", invalid="ignore"):
        q = (1.0 - back) / np.maximum(top, 1e-9)
    r = 1.0 - np.minimum(1.0, q)
    r = np.where(top == 0, 0.0, r)
    r = np.where(back == 1, 1.0, r)
    return np.clip(r, 0.0, 1.0).astype(np.float32)

def dodge(back=None, top=None):
    """Color Dodge, W3C §10.1.7 with the spec's pins in order."""
    back = B if back is None else back
    top = T if top is None else top
    with np.errstate(divide="ignore", invalid="ignore"):
        q = back / np.maximum(1.0 - top, 1e-9)
    r = np.minimum(1.0, q)
    r = np.where(top == 1, 1.0, r)
    r = np.where(back == 0, 0.0, r)
    return np.clip(r, 0.0, 1.0).astype(np.float32)

def vivid(back=None, top=None):
    """The mode itself: per channel, burn below the seam with the
    doubled input, dodge above it."""
    back = B if back is None else back
    top = T if top is None else top
    lo = burn(back, 2.0 * top)
    hi = dodge(back, 2.0 * (top - 0.5))
    return np.where(top < 0.5, lo, hi).astype(np.float32)

def _weld_bar(im, dr, y, lo_lab, hi_lab, alpha=1.0):
    """The weld diagram: a top-color ramp split at the seam."""
    x0, x1 = 190, 1090
    grad = np.linspace(0, 1, x1 - x0, dtype=np.float32)
    ramp = np.repeat(np.repeat((grad * 255).astype(np.uint8)[None, :, None], 3, axis=2), 64, axis=0)
    im.alpha_composite(Image.fromarray(ramp, "RGB").convert("RGBA"), (x0, y))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((x0, y, x1, y + 64), 10, outline=EDGE, width=2)
    sx = x0 + (x1 - x0) // 2
    dr.line((sx, y - 14, sx, y + 78), fill=GOLD, width=4)
    text_a(im, (sx, y - 34), "the seam — 50% gray", FB(23), GOLD, alpha, anchor="mm")
    text_a(im, ((x0 + sx) / 2, y + 32), lo_lab, FB(24), FG, alpha, anchor="mm")
    text_a(im, ((sx + x1) / 2, y + 32), hi_lab, FB(24), (20, 20, 26), alpha, anchor="mm")
    text_a(im, (x0, y + 96), "black", FR(20), MUT, alpha, anchor="lm")
    text_a(im, (x1, y + 96), "white", FR(20), MUT, alpha, anchor="rm")

def _decision_map(top):
    """Which parent runs, per pixel (by the top layer's channel
    majority luminance vs the seam) — drawn as burn/dodge zones."""
    lum = top.mean(axis=-1)
    disp = np.zeros((*lum.shape, 3), np.float32)
    disp[lum < 0.5] = (0.55, 0.16, 0.10)
    disp[lum >= 0.5] = (0.15, 0.45, 0.65)
    return disp

# ==================================================================
# BEAT 1 — Two Modes, Welded at Gray
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _weld_bar(im, dr, 300, "COLOR BURN", "COLOR DODGE")
        text_a(im, (W / 2, 500), "not one mode but two — welded at middle gray",
               FB(28), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        paste(im, vivid(), (70, 190, 600, 488))
        paste(im, _decision_map(T), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "vivid light, computed", 1.0)
        label(im, 945, 524, "who decides: burn below, dodge above", 1.0)
    elif t < a[3]:
        gray = np.full_like(T, 0.5)
        paste(im, gray, (70, 180, 600, 478))
        paste(im, vivid(B, gray), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "a top layer of exactly 50% gray", 1.0)
        label(im, 945, 514, "the backdrop, untouched", 1.0)
        text_a(im, (W / 2, 590), "Burn(Cb, 2×0.5) = Cb   ·   Dodge(Cb, 2×(0.5−0.5)) = Cb",
               FR(23), MUT, 1.0, anchor="mm")
    else:
        full_plate(im, vivid())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "both divisions, both clamps, both cliffs — at double strength",
               FB(27), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — Burn Below, Dodge Above
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _weld_bar(im, dr, 300, "×2", "×2")
        text_a(im, (W / 2, 500), "the construction doubles the distance from the seam",
               FB(28), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        panel_box(dr, (120, 210, 580, 430))
        panel_box(dr, (700, 210, 1160, 430))
        text_a(im, (350, 290), "Cs = 0.25", FB(32), FG, 1.0, anchor="mm")
        text_a(im, (350, 355), "fed to Color Burn as 0.50", FR(23), GOLD, 1.0, anchor="mm")
        text_a(im, (930, 290), "Cs = 0.75", FB(32), FG, 1.0, anchor="mm")
        text_a(im, (930, 355), "fed to Color Dodge as 0.50", FR(23), GOLD, 1.0, anchor="mm")
    elif t < a[3]:
        _weld_bar(im, dr, 190, "burn input 1 → 0", "dodge input 0 → 1")
        text_a(im, (W / 2, 420), "the lower half drives burn from its neutral white to its black end",
               FR(24), MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 462), "the upper half drives dodge from its neutral black to its white end",
               FR(24), MUT, 1.0, anchor="mm")
    else:
        lo = np.full_like(T, 0.05); hi = np.full_like(T, 0.95)
        paste(im, vivid(B, lo), (70, 180, 600, 478))
        paste(im, vivid(B, hi), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "Cs ≈ 0: burns almost everything to the floor", 1.0, 19)
        label(im, 945, 514, "Cs ≈ 1: dodges almost everything to the ceiling", 1.0, 19)
    return im

# ==================================================================
# BEAT 3 — Contrast, Pushed Both Ways
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        panel_box(dr, (150, 220, 1130, 450))
        text_a(im, (W / 2, 310), "“Burns or dodges the colors by increasing or decreasing",
               FB(28), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 352), "the contrast, depending on the blend color.”",
               FB(28), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 405), "— Adobe, on Vivid Light", FR(22), MUT,
               hdr_gate(t), anchor="mm")
    elif t < a[2]:
        cb = (0.45, 0.55, 0.50); cs = (0.30, 0.70, 0.50)
        res = tuple(float(v) for v in vivid(np.array([[cb]], np.float32),
                                            np.array([[cs]], np.float32))[0, 0])
        rows = [("R", cb[0], cs[0], res[0], "burns — fed 0.60"),
                ("G", cb[1], cs[1], res[1], "dodges — fed 0.40"),
                ("B", cb[2], cs[2], res[2], "on the seam — untouched")]
        cols = [(235, 70, 60), (80, 205, 90), (80, 130, 245)]
        for i, (lab, b_, s_, r_, note) in enumerate(rows):
            y = 170 + i * 150
            text_a(im, (120, y + 30), lab, FB(30), cols[i], 1.0, anchor="mm")
            for j, (v, x) in enumerate(((b_, 200), (s_, 560), (r_, 920))):
                dr.rounded_rectangle((x, y, x + 260, y + 60), 8,
                                     fill=tuple(int(c * 255) for c in (v,) * 3),
                                     outline=GOLD if j == 2 else EDGE, width=2)
                text_a(im, (x + 130, y + 30), f"{v:.2f}", FB(24),
                       (240, 240, 235) if v < 0.55 else (20, 20, 26), 1.0, anchor="mm")
            text_a(im, (120, y + 92), note, FR(21), MUT, 1.0, anchor="lm")
        text_a(im, (200, 108), "Cb", FB(22), FG, 1.0, anchor="mm")
        text_a(im, (560, 108), "Cs", FB(22), FG, 1.0, anchor="mm")
        text_a(im, (920, 108), "result", FB(22), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 660), "one pixel: a channel burns while another dodges — hues split",
               FR(23), MUT, 1.0, anchor="mm")
    else:
        res = vivid()
        full_plate(im, res)
        pinned = float(((res <= 0.001) | (res >= 0.999)).mean() * 100)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), f"saturation surges, both ends crush — {pinned:.0f}% of pixels pinned to an end",
               FB(26), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — A Photoshop Native
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _chip(im, dr, (140, 250, 560, 370), "CSS", "not in the spec", 1.0, title_col=RED)
        _chip(im, dr, (720, 250, 1140, 370), "PDF", "not in the blend list", 1.0, title_col=RED)
        text_a(im, (W / 2, 470), "never made it into the web's specification, or PDF",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[2]:
        _chip(im, dr, (240, 230, 1040, 390), "Photoshop", "the contrast group", 1.0)
        text_a(im, (W / 2, 480), "filed beside Overlay · Soft Light · Hard Light",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        _chip(im, dr, (240, 230, 1040, 390), "Photoshop 32-bit", "not offered", 1.0,
              title_col=RED)
        text_a(im, (W / 2, 480), "the weld inherits its parents' limit",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        _weld_bar(im, dr, 280, "COLOR BURN", "COLOR DODGE")
        text_a(im, (W / 2, 480), "a single run from burn to dodge, with a neutral middle",
               FR(24), MUT, 1.0, anchor="mm")
    else:
        panel_box(dr, (240, 200, 1040, 470))
        text_a(im, (W / 2, 300), "Cb + 2Cs − 1", FB(44), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 385), "Next: Linear Light — the weld that spends brightness",
               FB(26), FG, ease_out((t - a[4]) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("VIVID-LIGHT CLIPS DONE")
