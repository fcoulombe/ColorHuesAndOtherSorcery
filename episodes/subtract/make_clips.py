"""Animated clips for the Subtract episode — What is Subtract? (1280x720).

Created Dec 30, 2026, with the episode (Ep148, Blend Modes atlas). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers — a photographic
backdrop plate (the series' neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer — are combined per pixel by
the actual subtract rule on the same two layers: B = max(0, Cb - Cs),
with the PDF spelling 1 - min(1, (1 - Cb) + Cs) computed alongside
in beat 3 and shown to land on identical pixels, exactly as
source.md proves the two forms are the same arithmetic.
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
_rng = np.random.default_rng(137137)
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


def subtract(back=None, top=None):
    """The mode itself: the backdrop minus the top color, floored
    at zero, per channel — max(0, Cb - Cs)."""
    back = B if back is None else back
    top = T if top is None else top
    return np.clip(back - top, 0.0, 1.0).astype(np.float32)

def subtract_pdf(back=None, top=None):
    """The PDF spelling of the same mode: 1 - min(1, (1 - Cb) + Cs).
    Algebraically identical to subtract() (source.md proves the two
    cases); the beat-3 demo runs both and shows the same pixels."""
    back = B if back is None else back
    top = T if top is None else top
    return np.clip(1.0 - np.minimum(1.0, (1.0 - back) + top), 0.0, 1.0).astype(np.float32)

def exclusion(back=None, top=None):
    """The previous mode, for the beat-1 contrast: Cb + Cs - 2*Cb*Cs."""
    back = B if back is None else back
    top = T if top is None else top
    return np.clip(back + top - 2.0 * back * top, 0.0, 1.0).astype(np.float32)

# ==================================================================
# BEAT 1 — Plain Subtraction
# s1 exclusion softened difference; subtract drops the softening
# s2 take the backdrop and subtract the top color · s3 whatever
# falls below zero stops at zero · s4 the whole formula: no
# division, no complement, no weld · s5 exclusion kept a share of
# both layers; subtract keeps only what the top cannot cancel ·
# s6 the arithmetic of taking light away
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        panel_box(dr, (170, 210, 1110, 460))
        text_a(im, (W / 2, 300), "Cb + Cs − 2·Cb·Cs", FB(36), MUT,
               hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 385), "Cb − Cs, floored at 0", FB(44), GOLD,
               ease_out((t - a[0]) / 1.2), anchor="mm")
        text_a(im, (W / 2, 545), "exclusion, with the softening dropped — exactly what the name says",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[2]:
        cb = (0.62, 0.45, 0.30); cs = (0.25, 0.35, 0.60)
        cols = [(235, 70, 60), (80, 205, 90), (80, 130, 245)]
        for i in range(3):
            x = 190 + i * 320
            res = max(0.0, cb[i] - cs[i])
            dr.rounded_rectangle((x, 150, x + 260, 470), 10, fill=(30, 30, 38),
                                 outline=EDGE, width=2)
            h1 = int(200 * cb[i]); h2 = int(200 * cs[i])
            dr.rectangle((x + 30, 450 - h1, x + 110, 450), fill=cols[i])
            dr.rectangle((x + 130, 450 - int(200 * res), x + 210, 450),
                         fill=mix(cols[i], (255, 255, 255), 0.45))
            dr.line((x + 130, 450 - h2, x + 210, 450 - h2), fill=RED, width=3)
            text_a(im, (x + 130, 505), f"{cb[i]:.2f} − {cs[i]:.2f} = {res:.2f}",
                   FB(21), FG, 1.0, anchor="mm")
            text_a(im, (x + 130, 118), "RGB"[i], FB(24), cols[i], 1.0, anchor="mm")
        text_a(im, (W / 2, 590), "take the backdrop, channel by channel — subtract the top color",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        grad = np.tile(np.linspace(0, 1, W, dtype=np.float32)[None, :, None], (H, 1, 3))
        top = np.zeros((H, W, 3), np.float32); top[:] = 0.55
        full_plate(im, subtract(grad, top))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "whatever would fall below zero stops at zero — floored at black",
               FB(26), FG, 1.0, anchor="mm")
    elif t < a[4]:
        _chip(im, dr, (90, 250, 420, 370), "No Division", "", 1.0, title_col=CYAN)
        _chip(im, dr, (475, 250, 805, 370), "No Complement", "", 1.0, title_col=CYAN)
        _chip(im, dr, (860, 250, 1190, 370), "No Weld", "", 1.0, title_col=CYAN)
        text_a(im, (W / 2, 470), "that is the whole formula", FR(24), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        paste(im, exclusion(), (70, 190, 600, 488))
        paste(im, subtract(), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "Exclusion — a share of both layers", 1.0)
        label(im, 945, 524, "Subtract — only what the top cannot cancel", 1.0)
    else:
        full_plate(im, subtract())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "the arithmetic of taking light away — and nothing else",
               FB(27), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — Black Is Neutral, White Erases
# s1 black is neutral · s2 white subtracts a full range: black
# everywhere · s3 0.60 under 0.25 lands at 0.35 · s4 it only ever
# darkens · s5 the floor eats the overshoot
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        black = np.zeros_like(T)
        paste(im, B, (70, 190, 600, 488))
        paste(im, subtract(B, black), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "the backdrop", 1.0)
        label(im, 945, 524, "under a black top — untouched: black is neutral", 1.0)
    elif t < a[2]:
        white = np.ones_like(T)
        paste(im, white, (70, 190, 600, 488))
        paste(im, subtract(B, white), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "a white top layer", 1.0)
        label(im, 945, 524, "black everywhere — a full range, subtracted", 1.0)
    elif t < a[3]:
        for i, (v, lab) in enumerate(((0.60, "the backdrop: 0.60"), (0.25, "the top color: 0.25"),
                                      (0.35, "what is left: 0.35"))):
            x = 130 + i * 360
            dr.rounded_rectangle((x, 180, x + 300, 400), 12,
                                 fill=tuple(int(c * 255) for c in (v,) * 3),
                                 outline=GOLD if i == 2 else EDGE, width=2)
            text_a(im, (x + 150, 290), f"{v:.2f}", FB(34),
                   (240, 240, 235) if v < 0.55 else (20, 20, 26), 1.0, anchor="mm")
            label(im, x + 150, 448, lab, 1.0, 21)
            if i < 2:
                text_a(im, (x + 330, 290), "−" if i == 0 else "=", FB(34), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 545), "the gap between the two colors, kept",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        ox, oy, ow, oh = 240, 130, 800, 380
        panel_box(dr, (ox - 30, oy - 50, ox + ow + 30, oy + oh + 80))
        cs = np.linspace(0, 1, 200)
        pts = [(ox + u * ow, oy + oh - max(0.0, 0.6 - u) * oh) for u in cs]
        dr.line(pts, fill=GOLD, width=4)
        dr.line((ox, oy + oh - 0.6 * oh, ox + ow, oy + oh - 0.6 * oh), fill=CYAN, width=2)
        text_a(im, (ox + ow - 10, oy + oh - 0.6 * oh - 18), "the backdrop (Cb = 0.60)", FB(22), CYAN, 1.0, anchor="rm")
        text_a(im, (ox + ow - 10, oy + oh + 34), "Subtract — never above the backdrop", FB(22), GOLD, 1.0, anchor="rm")
        text_a(im, (W / 2, 640), "subtracting can never add light — the mode only ever darkens",
               FR(24), MUT, 1.0, anchor="mm")
    else:
        res = subtract()
        full_plate(im, res)
        black = float((res <= 0.001).mean() * 100)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), f"the floor eats the overshoot — {black:.0f}% of this frame is already black",
               FB(26), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — A Photoshop Native, Also in PDF
# s1 separable: channels pulled down by different amounts · s2 a
# Photoshop native, and a PDF mode · s3 the PDF spelling, the long
# way round · s4 the two spellings land on the same pixels · s5
# the mirroring editors carry it; the web spec leaves it out
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        cb = np.array([0.62, 0.45, 0.30]); cs = np.array([0.25, 0.35, 0.60])
        res = np.maximum(0.0, cb - cs)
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
            text_a(im, (x + 140, 665), f"− {cs[i]:.2f}, its own amount", FR(20), cols[i], 1.0, anchor="mm")
        text_a(im, (W / 2, 60), "each channel subtracted on its own — hues shift as they darken",
               FR(23), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        _chip(im, dr, (140, 250, 560, 370), "Photoshop", "a native mode", 1.0)
        _chip(im, dr, (720, 250, 1140, 370), "PDF blend list", "in it", 1.0)
        text_a(im, (W / 2, 470), "a passport its cousin Linear Burn never got",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        panel_box(dr, (140, 230, 1140, 430))
        text_a(im, (W / 2, 330), "1 − min(1, (1 − Cb) + Cs)", FB(42), GOLD,
               1.0, anchor="mm")
        text_a(im, (W / 2, 480), "the same arithmetic, written the long way round",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        paste(im, subtract(), (70, 190, 600, 488))
        paste(im, subtract_pdf(), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "max(0, Cb − Cs)", 1.0)
        label(im, 945, 524, "the PDF spelling — identical pixels", 1.0)
    else:
        _chip(im, dr, (90, 250, 420, 370), "GIMP", "mirrors the shelf", 1.0)
        _chip(im, dr, (475, 250, 805, 370), "Krita", "mirrors the shelf", 1.0)
        _chip(im, dr, (860, 250, 1190, 370), "Web spec", "not in it", 1.0,
              title_col=RED)
        text_a(im, (W / 2, 470), "carried by the editors that mirror Photoshop — left out of the web",
               FR(24), MUT, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — At Home in Linear Data
# s1 subtraction is native arithmetic in linear data · s2 the
# floor is the only violence, and HDR pipelines skip it · s3 the
# un-floored subtraction is how difference mattes are computed ·
# s4 Photoshop keeps it out of 32-bit · s5 the simplest darkener
# in the atlas · s6 next: Divide
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        panel_box(dr, (190, 200, 1090, 480))
        text_a(im, (W / 2, 275), "40 − 15 = 25 — light, minus light", FB(30), FG,
               hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 345), "Cb − Cs", FB(40), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 425), "no constant from the old range, welded in",
               FB(26), FG, 1.0, anchor="mm")
    elif t < a[2]:
        ox, ow = 140, 1000
        panel_box(dr, (ox - 40, 150, ox + ow + 40, 520))
        dr.line((ox, 400, ox + ow, 400), fill=MUT, width=3)
        for v in (-0.5, 0.0, 0.5, 1.0):
            x = ox + (v + 0.5) / 1.5 * ow
            dr.line((x, 385, x, 415), fill=FG, width=3)
            text_a(im, (x, 445), f"{v:+.1f}" if v else "0", FB(22), FG, 1.0, anchor="mm")
        xz = ox + 0.5 / 1.5 * ow
        dr.line((xz, 300, xz, 415), fill=RED, width=4)
        text_a(im, (xz + 16, 330), "the floor at zero — the only violence",
               FB(22), RED, 1.0, anchor="lm")
        text_a(im, (W / 2, 230), "below zero, an answer can still mean something",
               FB(27), FG, 1.0, anchor="mm")
    elif t < a[3]:
        dim = B * 0.85
        matte = np.clip((B - dim) * 4.0, 0, 1)
        paste(im, dim, (70, 190, 600, 488))
        paste(im, matte, (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "the same scene, a little dimmer", 1.0)
        label(im, 945, 524, "their un-floored difference, amplified — a matte", 1.0)
    elif t < a[4]:
        _chip(im, dr, (390, 250, 890, 390), "Photoshop 32-bit", "not offered", 1.0,
              title_col=RED)
        text_a(im, (W / 2, 480), "in the editor, the mode stays in the encoded world",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        full_plate(im, subtract())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "take away the top color — keep whatever is left",
               FB(27), FG, 1.0, anchor="mm")
    else:
        panel_box(dr, (240, 200, 1040, 470))
        text_a(im, (W / 2, 300), "Cb / Cs", FB(40), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 385), "Next: Divide — division by the source itself",
               FB(26), FG, ease_out((t - a[5]) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("SUBTRACT CLIPS DONE")
