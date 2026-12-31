"""Animated clips for the Divide episode — What is Divide? (1280x720).

Created Dec 30, 2026, with the episode (Ep149, Blend Modes atlas). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers — a photographic
backdrop plate (the series' neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer — are combined per pixel by
the actual divide rule on the same two layers: B = min(1, Cb / Cs),
with Cs == 0 pinned to white (1) exactly as source.md states the
usual formulation, so no demo ever divides by zero. The flat-field
scenes divide a vignetted copy of the backdrop by the illumination
field that made it, and recover the backdrop.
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


def divide(back=None, top=None):
    """The mode itself: min(1, Cb / Cs) per channel, with Cs == 0
    pinned to white (1) exactly as source.md states the usual
    formulation — a safe divisor under the division and the pin
    applied over it, so no NaNs and no infinities ever appear."""
    back = B if back is None else back
    top = T if top is None else top
    safe = np.where(top == 0, 1.0, top)
    r = np.minimum(1.0, back / safe)
    r = np.where(top == 0, 1.0, r)
    return np.clip(r, 0.0, 1.0).astype(np.float32)

def _dodge_contrast(back=None, top=None):
    """Color Dodge, for the beat-1 divisor contrast only:
    min(1, Cb / (1 - Cs)) — division by the complement."""
    back = B if back is None else back
    top = T if top is None else top
    with np.errstate(divide="ignore", invalid="ignore"):
        q = back / np.maximum(1.0 - top, 1e-9)
    return np.clip(np.minimum(1.0, q), 0.0, 1.0).astype(np.float32)

def _illum():
    """A smooth uneven-illumination field: bright upper right,
    falling off toward the corners — the vignette a blank frame
    would record."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d2 = ((xx - 0.62 * W) / (0.85 * W)) ** 2 + ((yy - 0.38 * H) / (0.85 * H)) ** 2
    f = np.clip(1.05 - 0.55 * d2, 0.45, 1.0)
    return np.repeat(f[..., None], 3, axis=2).astype(np.float32)

# ==================================================================
# BEAT 1 — Division by the Source Itself
# s1 divide the backdrop by the top color itself · s2 the formula
# in one line · s3 color dodge divides by the complement instead ·
# s4 same family, different divisor, different temper · s5 a top
# color of zero is pinned to white by decree
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        full_plate(im, divide())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "the backdrop, divided by the top color itself",
               FB(27), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        panel_box(dr, (190, 230, 1090, 430))
        text_a(im, (W / 2, 330), "B = min(1, Cb / Cs)", FB(42), GOLD,
               1.0, anchor="mm")
        text_a(im, (W / 2, 480), "the formula, in one line — overflow pinned to one",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        paste(im, divide(), (70, 190, 600, 488))
        paste(im, _dodge_contrast(), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "Divide: Cb / Cs — the source itself", 1.0)
        label(im, 945, 524, "Color Dodge: Cb / (1 − Cs) — the complement", 1.0)
    elif t < a[4]:
        ox, oy, ow, oh = 240, 130, 800, 380
        panel_box(dr, (ox - 30, oy - 50, ox + ow + 30, oy + oh + 80))
        cs = np.linspace(0.03, 1.0, 300)
        pts = [(ox + (1 - u) * ow, oy + oh - min(1.0, 0.4 / u) * oh) for u in cs]
        dr.line(pts, fill=GOLD, width=4)
        text_a(im, (ox + 30, oy + 40), "small divisor — the quotient explodes", FB(22), RED, 1.0, anchor="lm")
        text_a(im, (ox + ow - 10, oy + oh + 34), "the result for Cb = 0.40, as Cs falls", FB(22), GOLD, 1.0, anchor="rm")
        text_a(im, (W / 2, 640), "no complement stands by to soften the blow",
               FR(24), MUT, 1.0, anchor="mm")
    else:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d2 = ((xx - 0.5 * W) / (0.22 * W)) ** 2 + ((yy - 0.5 * H) / (0.22 * H)) ** 2
        top2 = T.copy()
        top2[d2 < 1.0] = 0.0
        paste(im, divide(B, top2), (240, 130, 1040, 580))
        outline_box(dr, (240, 130, 1040, 580))
        label(im, 640, 622, "a top color of exactly zero — white, by decree", 1.0)
    return im

# ==================================================================
# BEAT 2 — White Is Neutral
# s1 white is neutral: divide by one · s2 0.20 under 0.50 lands
# at 0.40 · s3 every divisor below one lightens · s4 a half
# doubles, a quarter quadruples — the pin arrives early · s5 most
# of the range clipped at white
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        white = np.ones_like(T)
        paste(im, B, (70, 190, 600, 488))
        paste(im, divide(B, white), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "the backdrop", 1.0)
        label(im, 945, 524, "divided by white — unchanged: white is neutral", 1.0)
    elif t < a[2]:
        for i, (v, lab) in enumerate(((0.20, "the backdrop: 0.20"), (0.50, "the top color: 0.50"),
                                      (0.40, "what comes out: 0.40"))):
            x = 130 + i * 360
            dr.rounded_rectangle((x, 180, x + 300, 400), 12,
                                 fill=tuple(int(c * 255) for c in (v,) * 3),
                                 outline=GOLD if i == 2 else EDGE, width=2)
            text_a(im, (x + 150, 290), f"{v:.2f}", FB(34),
                   (240, 240, 235) if v < 0.55 else (20, 20, 26), 1.0, anchor="mm")
            label(im, x + 150, 448, lab, 1.0, 21)
            if i < 2:
                text_a(im, (x + 330, 290), "÷" if i == 0 else "=", FB(34), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 545), "dim going in, brighter coming out",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        grad = np.tile(np.linspace(0, 1, W, dtype=np.float32)[None, :, None], (H, 1, 3))
        half = np.zeros((H, W, 3), np.float32); half[:] = 0.5
        combo = np.vstack([grad[: H // 2], divide(grad, half)[: H // 2]])
        full_plate(im, combo)
        dr.line((0, H // 2, W, H // 2), fill=GOLD, width=3)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 170), "the backdrop, as it was", FB(25), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 545), "divided by 0.5 — every value doubled, none darkened", FB(25), FG, 1.0, anchor="mm")
    elif t < a[4]:
        cb = 0.30
        cases = [(0.50, "a half — it doubles: 0.60"), (0.25, "a quarter — it quadruples: pinned at 1.00")]
        for i, (cs, lab) in enumerate(cases):
            x = 240 + i * 420
            val = min(1.0, cb / cs)
            dr.rounded_rectangle((x, 200, x + 340, 380), 12,
                                 fill=tuple(int(v * 255) for v in (val,) * 3),
                                 outline=GOLD if i == 1 else EDGE, width=3)
            text_a(im, (x + 170, 290), f"{val:.2f}", FB(34),
                   (240, 240, 235) if val < 0.55 else (20, 20, 26), 1.0, anchor="mm")
            label(im, x + 170, 428, f"Cs = {cs:.2f}", 1.0, 21)
            label(im, x + 170, 462, lab, 1.0, 18, col=MUT)
        text_a(im, (W / 2, 545), "one backdrop (Cb = 0.30) — the white pin arrives early",
               FR(24), MUT, 1.0, anchor="mm")
    else:
        res = divide()
        full_plate(im, res)
        clipped = float((res >= 0.999).mean() * 100)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), f"most of the range, clipped — {clipped:.0f}% of this frame is already at white",
               FB(26), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — The Flat-Field Fix
# s1 separable: channels scaled by different factors · s2 flat-
# field correction: divide by a blurred copy, or a blank frame ·
# s3 illumination is multiplicative — dividing cancels it · s4 a
# Photoshop native; the web spec and the PDF list leave it out
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    illum = _illum()
    if t < a[1]:
        cb = np.array([0.62, 0.45, 0.30]); cs = np.array([0.80, 0.35, 0.60])
        res = np.minimum(1.0, cb / cs)
        cols = [(235, 70, 60), (80, 205, 90), (80, 130, 245)]
        for i in range(3):
            x = 150 + i * 340
            text_a(im, (x + 140, 84), "RGB"[i], FB(26), cols[i], hdr_gate(t), anchor="mm")
            dr.rounded_rectangle((x, 120, x + 280, 260), 10,
                                 fill=tuple(int(v * 255) for v in (cb[i],) * 3), outline=EDGE, width=2)
            dr.rounded_rectangle((x, 300, x + 280, 440), 10,
                                 fill=tuple(int(v * 255) for v in (cs[i],) * 3), outline=EDGE, width=2)
            dr.rounded_rectangle((x, 480, x + 280, 620), 10,
                                 fill=tuple(int(v * 255) for v in (res[i],) * 3), outline=GOLD, width=2)
            text_a(im, (x + 140, 190), f"Cb {cb[i]:.2f}", FB(24),
                   (240, 240, 235) if cb[i] < 0.55 else (20, 20, 26), 1.0, anchor="mm")
            text_a(im, (x + 140, 370), f"Cs {cs[i]:.2f}", FB(24),
                   (240, 240, 235) if cs[i] < 0.55 else (20, 20, 26), 1.0, anchor="mm")
            text_a(im, (x + 140, 550), f"→ {res[i]:.2f}", FB(24),
                   (240, 240, 235) if res[i] < 0.55 else (20, 20, 26), 1.0, anchor="mm")
            text_a(im, (x + 140, 665), f"÷ Cs: ×{1.0 / cs[i]:.2f}", FR(20), cols[i], 1.0, anchor="mm")
        text_a(im, (W / 2, 60), "each channel divided by its own divisor — hues shift as they brighten",
               FR(23), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        scene = np.clip(B * illum, 0, 1)
        paste(im, scene, (40, 200, 400, 470))
        paste(im, illum, (460, 200, 820, 470))
        paste(im, divide(scene, illum), (880, 200, 1240, 470))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (40, 200, 400, 470)); outline_box(dr, (460, 200, 820, 470))
        outline_box(dr, (880, 200, 1240, 470))
        label(im, 220, 512, "a photo, unevenly lit", 1.0, 19)
        label(im, 640, 512, "the blank frame: the light itself", 1.0, 19)
        label(im, 1060, 512, "divided — the scene, standing even", 1.0, 19)
        text_a(im, (430, 335), "÷", FB(36), FG, 1.0, anchor="mm")
        text_a(im, (850, 335), "=", FB(36), FG, 1.0, anchor="mm")
    elif t < a[3]:
        scene = np.clip(B * illum, 0, 1)
        full_plate(im, divide(scene, illum))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "illumination multiplies in — dividing it back out cancels it",
               FB(26), FG, 1.0, anchor="mm")
    else:
        _chip(im, dr, (90, 250, 420, 370), "Photoshop", "a native mode", 1.0)
        _chip(im, dr, (475, 250, 805, 370), "Web spec", "not in it", 1.0,
              title_col=RED)
        _chip(im, dr, (860, 250, 1190, 370), "PDF blend list", "not in it", 1.0,
              title_col=RED)
        text_a(im, (W / 2, 470), "carried by the editors that mirror Photoshop's shelf",
               FR(24), MUT, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — A Ratio That Survives HDR
# s1 a ratio of two HDR values is itself meaningful · s2 its
# answer is a pure ratio, not a brightness · s3 division stays
# well defined on linear values — flat-fielding lives there ·
# s4 Photoshop keeps it out of 32-bit · s5 the atlas leaves
# channel-by-channel arithmetic behind · s6 next: Hue
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        panel_box(dr, (190, 200, 1090, 480))
        text_a(im, (W / 2, 275), "80 / 40 = 2 — a ratio, at any scale", FB(30), FG,
               hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 345), "Cb / Cs", FB(40), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 425), "no constant from the old range, welded in",
               FB(26), FG, 1.0, anchor="mm")
    elif t < a[2]:
        paste(im, divide(), (70, 190, 600, 488))
        paste(im, divide(B * 4.0, T * 4.0), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "the layers, as recorded", 1.0)
        label(im, 945, 524, "both layers ×4 — the same answer: a pure ratio", 1.0)
    elif t < a[3]:
        illum = _illum()
        scene = np.clip(B * illum, 0, 1)
        paste(im, divide(scene, illum), (240, 130, 1040, 580))
        outline_box(dr, (240, 130, 1040, 580))
        label(im, 640, 622, "flat-fielding, done on linear values — before any encoding", 1.0)
    elif t < a[4]:
        _chip(im, dr, (390, 250, 890, 390), "Photoshop 32-bit", "not offered", 1.0,
              title_col=RED)
        text_a(im, (W / 2, 480), "inside the editor, the mode stays home in the encoded world",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        full_plate(im, divide())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "channel by channel — the last arithmetic of its kind in this atlas",
               FB(26), FG, 1.0, anchor="mm")
    else:
        cb = np.zeros((300, 460, 3), np.float32); cb[:] = (0.62, 0.45, 0.30)
        paste(im, cb, (410, 170, 870, 470))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (410, 170, 870, 470))
        label(im, 640, 512, "Next: Hue — the whole color, judged as a whole", 1.0, 20)
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("DIVIDE CLIPS DONE")
