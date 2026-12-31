"""Animated clips for the Hard Mix episode — What is Hard Mix? (1280x720).

Created Dec 30, 2026, with the episode (Ep145, Blend Modes atlas).
Four beats rendered at FULL segment length (no looping in the
build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers — a photographic
backdrop plate (the series' neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer — are combined per pixel by
the actual hard-mix rule on the same two layers: per channel, 0
where VividLight(Cb, Cs) < 0.5, else 1. The module also carries
verify_equivalence(), the numeric check that the threshold form
and the sum form (0 where Cb + Cs < 1, else 1) agree; it runs on
import-free call, not at render time.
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
    """Vivid Light (Ep142): burn below the seam with the doubled
    input, dodge above it."""
    back = B if back is None else back
    top = T if top is None else top
    lo = burn(back, 2.0 * top)
    hi = dodge(back, 2.0 * (top - 0.5))
    return np.where(top < 0.5, lo, hi).astype(np.float32)

def hard_mix(back=None, top=None):
    """The mode itself: Vivid Light's answer, thresholded at 0.5 —
    0 where VividLight(Cb, Cs) < 0.5, else 1, per channel."""
    back = B if back is None else back
    top = T if top is None else top
    return np.where(vivid(back, top) < 0.5, 0.0, 1.0).astype(np.float32)

def hard_mix_sum(back=None, top=None):
    """The equivalent sum form: 0 where Cb + Cs < 1, else 1.
    verify_equivalence() below checks the two forms agree."""
    back = B if back is None else back
    top = T if top is None else top
    return np.where(back + top < 1.0, 0.0, 1.0).astype(np.float32)

def verify_equivalence(n=1500, seed=145145):
    """Numeric check of the episode's central identity, in float64:
    (VividLight(Cb, Cs) < 0.5) vs (Cb + Cs < 1) over a dense random
    grid, plus exact-boundary probes on the line Cb + Cs == 1 and
    the four corners. Returns a report dict; rendering is under
    __main__, so importing this module and calling this is safe."""
    def _burn(b, s):
        with np.errstate(divide="ignore", invalid="ignore"):
            q = (1.0 - b) / np.maximum(s, 1e-12)
        r = 1.0 - np.minimum(1.0, q)
        r = np.where(s == 0, 0.0, r)
        r = np.where(b == 1, 1.0, r)
        return r

    def _dodge(b, s):
        with np.errstate(divide="ignore", invalid="ignore"):
            q = b / np.maximum(1.0 - s, 1e-12)
        r = np.minimum(1.0, q)
        r = np.where(s == 1, 1.0, r)
        r = np.where(b == 0, 0.0, r)
        return r

    def _vivid(b, s):
        return np.where(s < 0.5, _burn(b, 2.0 * s), _dodge(b, 2.0 * (s - 0.5)))

    rng = np.random.default_rng(seed)
    cb = rng.random((n, n)); cs = rng.random((n, n))
    grid_dis = int((((_vivid(cb, cs) < 0.5)) != ((cb + cs) < 1.0)).sum())
    # exact-boundary probes: Cb + Cs == 1 in float64 arithmetic
    pb = np.linspace(0.0, 1.0, 2001)
    ps = 1.0 - pb
    exact = (pb + ps) == 1.0
    pb, ps = pb[exact], ps[exact]
    bnd_dis = int((((_vivid(pb, ps) < 0.5)) != ((pb + ps) < 1.0)).sum())
    bnd_white = int((np.where(_vivid(pb, ps) < 0.5, 0.0, 1.0) == 1.0).sum())
    corners = {}
    for b_, s_ in ((0.0, 0.0), (0.0, 1.0), (1.0, 0.0), (1.0, 1.0), (0.5, 0.5)):
        v = float(_vivid(np.float64(b_), np.float64(s_)))
        corners[(b_, s_)] = (v, 0.0 if v < 0.5 else 1.0,
                             0.0 if (b_ + s_) < 1.0 else 1.0)
    # The boundary claim is a claim of exact arithmetic, and float64
    # division lands a hair either side of 0.5 on the line (see
    # boundary_disagreements above — rounding noise, +-1 ulp). Settle
    # the line itself with rational arithmetic (Fraction): the same
    # burn/dodge weld with the W3C pins, no rounding anywhere.
    from fractions import Fraction as F

    def _burn_q(b, s):
        if b == 1:
            return F(1)
        if s == 0:
            return F(0)
        return 1 - min(F(1), (1 - b) / s)

    def _dodge_q(b, s):
        if b == 0:
            return F(0)
        if s == 1:
            return F(1)
        return min(F(1), b / (1 - s))

    def _vivid_q(b, s):
        return _burn_q(b, 2 * s) if s < F(1, 2) else _dodge_q(b, 2 * (s - F(1, 2)))

    exact_dis = exact_half = 0
    for k in range(2001):
        b_ = F(k, 2000); s_ = 1 - b_
        v = _vivid_q(b_, s_)
        if v == F(1, 2):
            exact_half += 1
        if (v < F(1, 2)) != ((b_ + s_) < 1):
            exact_dis += 1
    corner_q = {}
    for b_, s_ in ((F(0), F(0)), (F(0), F(1)), (F(1), F(0)), (F(1), F(1)),
                   (F(1, 2), F(1, 2))):
        v = _vivid_q(b_, s_)
        corner_q[(float(b_), float(s_))] = (
            float(v), 0.0 if v < F(1, 2) else 1.0,
            0.0 if (b_ + s_) < 1 else 1.0)
    return {"grid_points": int(cb.size), "grid_disagreements": grid_dis,
            "boundary_probes": int(pb.size), "boundary_disagreements": bnd_dis,
            "boundary_white": bnd_white, "corners": corners,
            "boundary_exact_probes": 2001,
            "boundary_exact_disagreements": exact_dis,
            "boundary_exact_vivid_eq_half": exact_half,
            "corners_exact": corner_q}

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

def _thresh_bar(im, dr, y):
    """A value ramp and, directly under it, its posterized form."""
    x0, x1 = 190, 1090
    grad = np.linspace(0, 1, x1 - x0, dtype=np.float32)
    ramp = np.repeat(np.repeat((grad * 255).astype(np.uint8)[None, :, None], 3, axis=2), 54, axis=0)
    im.alpha_composite(Image.fromarray(ramp, "RGB").convert("RGBA"), (x0, y))
    post = np.where(grad < 0.5, 0, 255).astype(np.uint8)
    ramp2 = np.repeat(np.repeat(post[None, :, None], 3, axis=2), 54, axis=0)
    im.alpha_composite(Image.fromarray(ramp2, "RGB").convert("RGBA"), (x0, y + 70))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((x0, y, x1, y + 54), 10, outline=EDGE, width=2)
    dr.rounded_rectangle((x0, y + 70, x1, y + 124), 10, outline=EDGE, width=2)
    sx = x0 + (x1 - x0) // 2
    dr.line((sx, y - 12, sx, y + 136), fill=RED, width=3)
    text_a(im, (sx, y - 32), "50%", FB(23), RED, 1.0, anchor="mm")
    text_a(im, ((x0 + sx) / 2, y + 97), "BLACK", FB(24), FG, 1.0, anchor="mm")
    text_a(im, ((sx + x1) / 2, y + 97), "WHITE", FB(24), (20, 20, 26), 1.0, anchor="mm")

# ==================================================================
# BEAT 1 — Vivid Light, Posterized
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        paste(im, vivid(), (70, 190, 600, 488))
        paste(im, hard_mix(), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "vivid light, computed", 1.0)
        label(im, 945, 524, "hard mix: the same answer, posterized", 1.0)
    elif t < a[2]:
        _thresh_bar(im, dr, 280)
        text_a(im, (W / 2, 500), "below fifty percent: black — at fifty percent or more: white",
               FB(26), FG, 1.0, anchor="mm")
    else:
        full_plate(im, hard_mix())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "no grays · no half tones — two values per channel",
               FB(27), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — The Sum Decides
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        panel_box(dr, (190, 230, 1090, 430))
        text_a(im, (W / 2, 305), "a channel comes out white exactly when", FB(25), MUT,
               hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 368), "Cb + Cs ≥ 1", FB(46), GOLD, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        paste(im, np.clip(B + T, 0, 1), (70, 190, 600, 488))
        paste(im, hard_mix(), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "the sum, per channel", 1.0)
        label(im, 945, 524, "below one: black — at one: white", 1.0)
    else:
        cb = (0.70, 0.30, 0.50); cs = (0.20, 0.80, 0.40)
        res = tuple(float(v) for v in hard_mix(np.array([[cb]], np.float32),
                                               np.array([[cs]], np.float32))[0, 0])
        rows = [("R", cb[0], cs[0], res[0], "sum 0.90 — below one"),
                ("G", cb[1], cs[1], res[1], "sum 1.10 — above one"),
                ("B", cb[2], cs[2], res[2], "sum 0.90 — below one")]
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
        text_a(im, (W / 2, 660), "each channel: zero or one — the closeness of the vote is forgotten",
               FR(23), MUT, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — Eight Colors at Most
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        sw = [("Black", (0, 0, 0)), ("White", (255, 255, 255)),
              ("Red", (255, 0, 0)), ("Green", (0, 255, 0)),
              ("Blue", (0, 0, 255)), ("Cyan", (0, 255, 255)),
              ("Magenta", (255, 0, 255)), ("Yellow", (255, 255, 0))]
        for i, (name, c) in enumerate(sw):
            x = 90 + (i % 4) * 285; y = 200 + (i // 4) * 190
            dr.rounded_rectangle((x, y, x + 250, y + 110), 10, fill=c,
                                 outline=EDGE, width=2)
            text_a(im, (x + 125, y + 148), name, FB(22), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 620), "three channels × two values: the whole palette",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[2]:
        for i, cs_v in enumerate((0.499, 0.501)):
            y = 210 + i * 170
            grad = np.linspace(0, 1, 900, dtype=np.float32)
            out = np.where(grad + cs_v < 1.0, 0, 255).astype(np.uint8)
            bar = np.repeat(np.repeat(out[None, :, None], 3, axis=2), 64, axis=0)
            im.alpha_composite(Image.fromarray(bar, "RGB").convert("RGBA"), (190, y))
            dr = ImageDraw.Draw(im)
            dr.rounded_rectangle((190, y, 1090, y + 64), 10, outline=EDGE, width=2)
            text_a(im, (W / 2, y + 104), f"Cs = {cs_v:.3f} against a backdrop ramp",
                   FR(22), MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 600), "a hair below the line: black — a hair above it: white",
               FB(25), FG, 1.0, anchor="mm")
    elif t < a[3]:
        full_plate(im, hard_mix())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "gradients become hard-edged maps of the sum",
               FB(26), FG, 1.0, anchor="mm")
    else:
        res = hard_mix()
        n_cols = len(np.unique(res.reshape(-1, 3), axis=0))
        panel_box(dr, (150, 220, 1130, 450))
        text_a(im, (W / 2, 312), "contrast with nothing left between its extremes",
               FB(29), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 392), f"this plate, posterized: {n_cols} colors",
               FB(26), GOLD, hdr_gate(t), anchor="mm")
    return im

# ==================================================================
# BEAT 4 — No Neutral Color
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        gray = np.full_like(T, 0.5)
        paste(im, B, (70, 180, 600, 478))
        paste(im, hard_mix(B, gray), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "the backdrop, at a fifty percent gray top", 1.0, 19)
        label(im, 945, 514, "still black or white — never itself", 1.0, 19)
    elif t < a[2]:
        panel_box(dr, (190, 230, 1090, 430))
        text_a(im, (W / 2, 330), "Like Dissolve, the honest answer is: there isn't one",
               FB(28), FG, 1.0, anchor="mm")
    elif t < a[3]:
        _chip(im, dr, (140, 250, 560, 370), "CSS", "not in the spec", 1.0, title_col=RED)
        _chip(im, dr, (720, 250, 1140, 370), "PDF", "not in the blend list", 1.0, title_col=RED)
        text_a(im, (W / 2, 470), "a Photoshop native — carried into the editors that mirror the shelf",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        hdr = hard_mix(B * 12.0, T)
        paste(im, hard_mix(), (70, 180, 600, 478))
        paste(im, hdr, (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "in 0–1: the sum decides", 1.0, 19)
        label(im, 945, 514, "in HDR (×12): the picture collapses toward white", 1.0, 17)
        text_a(im, (W / 2, 590), "Photoshop 32-bit: not offered", FB(24), RED, 1.0, anchor="mm")
    elif t < a[5]:
        panel_box(dr, (190, 230, 1090, 430))
        text_a(im, (W / 2, 330), "from thresholds, the atlas turns to distances",
               FB(28), FG, 1.0, anchor="mm")
    else:
        panel_box(dr, (240, 200, 1040, 470))
        text_a(im, (W / 2, 300), "|Cb − Cs|", FB(44), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 385), "Next: Difference",
               FB(28), FG, ease_out((t - a[5]) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("HARD-MIX CLIPS DONE")
