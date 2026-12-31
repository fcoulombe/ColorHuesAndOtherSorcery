"""Animated clips for the Saturation episode — What is Saturation? (1280x720).

Created Dec 30, 2026, with the episode (Ep151, Blend Modes atlas). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers — a photographic
backdrop plate (the series' neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer — are combined per pixel by
the W3C section 10.2 non-separable saturation rule, implemented
with the spec's own helpers (Lum, Sat, ClipColor, SetLum, SetSat)
exactly as source.md documents them: the backdrop keeps its hue
and luminosity, and its saturation is re-set to the top layer's.
No per-channel math is used anywhere in this mode.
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
_rng = np.random.default_rng(138138)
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

# ==================================================================
# The W3C §10.2 helpers, implemented exactly as specified
# (vectorized over the plate arrays; colors are (..., 3) float).
# These four non-separable modes are NEVER computed per channel:
# luminosity and saturation are properties of the whole color.
# ==================================================================
_LUM_W = np.array([0.3, 0.59, 0.11], dtype=np.float64)


def Lum(C):
    """Lum(C) = 0.3*R + 0.59*G + 0.11*B (Rec. 601 luma weights)."""
    C = np.asarray(C, dtype=np.float64)
    return np.sum(C * _LUM_W, axis=-1)


def Sat(C):
    """Sat(C) = max(R, G, B) - min(R, G, B)."""
    C = np.asarray(C, dtype=np.float64)
    return C.max(axis=-1) - C.min(axis=-1)


def ClipColor(C):
    """ClipColor(C): rescale around L = Lum(C) so no channel is
    below 0 or above 1; both pins preserve Lum(C) by construction.
    n and x are taken from the input color, per the spec text; the
    x > 1 pin applies to the result of the n < 0 pin."""
    C = np.asarray(C, dtype=np.float64).copy()
    L = Lum(C)[..., None]
    n = C.min(axis=-1, keepdims=True)
    x = C.max(axis=-1, keepdims=True)
    neg = n < 0.0
    den1 = np.where(neg & (L - n != 0.0), L - n, 1.0)
    fac1 = np.where(neg, L / den1, 1.0)
    C = np.where(neg, L + (C - L) * fac1, C)
    over = x > 1.0
    den2 = np.where(over & (x - L != 0.0), x - L, 1.0)
    fac2 = np.where(over, (1.0 - L) / den2, 1.0)
    C = np.where(over, L + (C - L) * fac2, C)
    return C


def SetLum(C, l):
    """SetLum(C, l) = ClipColor(C + (l - Lum(C)))."""
    C = np.asarray(C, dtype=np.float64)
    l = np.asarray(l, dtype=np.float64)
    return ClipColor(C + (l - Lum(C))[..., None])


def SetSat(C, s):
    """SetSat(C, s): sort each pixel's channels into min/mid/max
    roles; if max > min: mid := (mid - min) * s / (max - min),
    max := s; else mid := max := 0; min := 0. Implemented with an
    argsort channel permutation per pixel."""
    C = np.asarray(C, dtype=np.float64)
    s = np.asarray(s, dtype=np.float64)
    order = np.argsort(C, axis=-1)                    # ascending roles
    cs = np.take_along_axis(C, order, axis=-1)
    cmin, cmid, cmax = cs[..., 0], cs[..., 1], cs[..., 2]
    chroma = cmax > cmin
    span = np.where(chroma, cmax - cmin, 1.0)
    new_mid = np.where(chroma, (cmid - cmin) * s / span, 0.0)
    new_max = np.where(chroma, s, 0.0)
    new_min = np.zeros_like(cmin)
    sorted_new = np.stack([new_min, new_mid, new_max], axis=-1)
    out = np.empty_like(C)
    np.put_along_axis(out, order, sorted_new, axis=-1)
    return out


def sat_mode(back=None, top=None):
    """The mode itself (W3C §10.2):
    Saturation = SetLum(SetSat(Cb, Sat(Cs)), Lum(Cb)) — the
    backdrop keeps its hue and luminosity; its saturation is
    re-set to the top layer's saturation."""
    back = B if back is None else back
    top = T if top is None else top
    out = SetLum(SetSat(back, Sat(top)), Lum(back))
    return out.astype(np.float32)


def _gray_of(arr):
    """A color's luminosity map as a plain gray image."""
    l = Lum(arr)
    return np.repeat(l[..., None], 3, axis=-1).astype(np.float32)


def verify(n=20000, seed=151151):
    """Check the spec identities on random colors:
    (1) Lum(SetLum(C, l)) == l (ClipColor preserves luminosity);
    (2) Sat(SetSat(C, s)) == s for chromatic C;
    (3) Lum(Saturation result) == Lum(backdrop);
    (4) the full mode with the backdrop as its own top is the
        identity (SetSat shifts Cb so its minimum is 0; SetLum
        restores exactly Lum(Cb), returning Cb);
    (5) ClipColor output stays in [0, 1] and preserves Lum.
    Returns True when every check passes within tolerance."""
    rng = np.random.default_rng(seed)
    C = rng.random((n, 3)) * 1.6 - 0.3          # some out of range
    Cb = rng.random((n, 3))
    Cs = rng.random((n, 3))
    l = rng.random(n)
    s = rng.random(n)
    tol = 1e-9
    e1 = np.max(np.abs(Lum(SetLum(C, l)) - l))
    chroma = Sat(C) > 1e-6
    e2 = np.max(np.abs(Sat(SetSat(C[chroma], s[chroma])) - s[chroma]))
    res = SetLum(SetSat(Cb, Sat(Cs)), Lum(Cb))
    e3 = np.max(np.abs(Lum(res) - Lum(Cb)))
    ident = SetLum(SetSat(Cb, Sat(Cb)), Lum(Cb))
    e4 = np.max(np.abs(ident - Cb))
    # ClipColor's range guarantee is checked on the colors it is
    # actually fed by SetLum: in-range colors shifted to a target
    # luminosity in [0, 1] (the spec's operating assumption).
    Cin = rng.random((n, 3))
    shifted = Cin + (l - Lum(Cin))[..., None]
    cc = ClipColor(shifted)
    e5 = max(0.0 - cc.min(), cc.max() - 1.0)
    e6 = np.max(np.abs(Lum(cc) - Lum(shifted)))
    ok = max(e1, e2, e3, e4, e6) < tol and e5 <= tol
    print(f"verify saturation: Lum(SetLum) err {e1:.3e}; Sat(SetSat) err {e2:.3e}; "
          f"Lum(Saturation) err {e3:.3e}; identity err {e4:.3e}; "
          f"ClipColor range overflow {e5:.3e}, "
          f"Lum drift {e6:.3e} -> {'PASS' if ok else 'FAIL'}")
    return ok


# ==================================================================
# BEAT 1 — Only One Thing Moves
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        paste(im, B, (70, 170, 600, 470))
        paste(im, T, (680, 170, 1210, 470))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 170, 600, 470)); outline_box(dr, (680, 170, 1210, 470))
        label(im, 335, 506, "the backdrop", 1.0)
        label(im, 945, 506, "the top layer", 1.0)
        text_a(im, (W / 2, 580), "Hue moved everything at once — this one moves one thing",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[3]:
        full_plate(im, sat_mode())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "its hue and luminosity stay — its saturation is re-set",
               FB(26), FG, 1.0, anchor="mm")
    elif t < a[4]:
        vivid = sat_mode(B, SetSat(T, np.ones((H, W), dtype=np.float32)).astype(np.float32))
        drained = sat_mode(B, np.full_like(T, 0.5))
        paste(im, vivid, (70, 180, 600, 478))
        paste(im, drained, (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "under a vivid top: vivid", 1.0)
        label(im, 945, 514, "under a gray top: drained", 1.0)
    else:
        _chip(im, dr, (90, 250, 410, 390), "Hue", "kept — the backdrop's", 1.0,
              title_col=CYAN)
        _chip(im, dr, (480, 250, 800, 390), "Luminosity", "kept — the backdrop's", 1.0,
              title_col=CYAN)
        _chip(im, dr, (870, 250, 1190, 390), "Saturation", "from the top layer", 1.0)
        text_a(im, (W / 2, 480), "only their intensity is reassigned",
               FR(24), MUT, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — The Same Helpers, Run Backwards
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        col = np.array([0.20, 0.65, 0.30])
        for i, (v, lab) in enumerate(zip(col, ("red 0.20", "green 0.65", "blue 0.30"))):
            x = 190 + i * 330
            dr.rounded_rectangle((x, 420 - int(220 * v), x + 220, 420), 10,
                                 fill=(235, 70, 60) if i == 0 else
                                 (80, 205, 90) if i == 1 else (80, 130, 245))
            label(im, x + 110, 462, lab, 1.0, 19)
        text_a(im, (W / 2, 545), f"saturation = the spread: {Sat(col):.2f}",
               FR(24), MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 130), "the same helpers — the opposite layer",
               FB(26), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        paste(im, SetSat(B, Sat(T)).astype(np.float32), (240, 140, 1040, 560))
        outline_box(dr, (240, 140, 1040, 560))
        label(im, 640, 602, "SetSat: the backdrop, re-spread to the top layer's saturation", 1.0)
    elif t < a[3]:
        paste(im, sat_mode(), (240, 140, 1040, 560))
        outline_box(dr, (240, 140, 1040, 560))
        label(im, 640, 602, "SetLum: the backdrop's own luminosity restored", 1.0)
    elif t < a[4]:
        panel_box(dr, (100, 230, 1180, 450))
        text_a(im, (W / 2, 315), "Saturation = SetLum(SetSat(Backdrop, Sat(Top)), Lum(Backdrop))",
               FB(26), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 385), "the backdrop is rebuilt — the top only lends a number",
               FR(23), MUT, 1.0, anchor="mm")
    else:
        full_plate(im, sat_mode())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "at exactly the brightness it started with",
               FB(26), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — No Neutral, Only a Match
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    gray_top = np.full_like(T, 0.5)
    full_top = SetSat(T, np.ones((H, W), dtype=np.float32)).astype(np.float32)
    if t < a[1]:
        _chip(im, dr, (390, 260, 890, 400), "Neutral Color", "there is none", 1.0,
              title_col=RED)
        text_a(im, (W / 2, 480), "neutrality is a relationship, not a paint",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        paste(im, B, (70, 180, 600, 478))
        paste(im, sat_mode(B, B), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "the backdrop", 1.0)
        label(im, 945, 514, "under its own saturation map: unchanged", 1.0)
    elif t < a[3]:
        paste(im, B, (70, 180, 600, 478))
        paste(im, sat_mode(B, gray_top), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "the backdrop", 1.0)
        label(im, 945, 514, "under a gray top: grayscale at its luminosity", 1.0)
    elif t < a[4]:
        paste(im, sat_mode(B, full_top), (240, 140, 1040, 560))
        outline_box(dr, (240, 140, 1040, 560))
        label(im, 640, 602, "under a fully saturated top: full saturation, luminosity held", 1.0)
    else:
        full_plate(im, sat_mode(B, full_top))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "the clip step bends hues slightly at the edges — the honest cost",
               FB(25), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — A Spread the Space Can Stretch
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _chip(im, dr, (90, 240, 410, 380), "Photoshop", "beside Hue", 1.0)
        _chip(im, dr, (480, 240, 800, 380), "CSS", "mix-blend-mode: saturation", 1.0)
        _chip(im, dr, (870, 240, 1190, 380), "PDF", "the blend set", 1.0)
        text_a(im, (W / 2, 470), "from the same W3C spec as Hue",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        _chip(im, dr, (290, 250, 990, 400), "32-Bit in Photoshop",
              "Hue, Saturation, Color, Luminosity", 1.0)
        text_a(im, (W / 2, 490), "saturation stands on the thirty-two-bit list too",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        enc = np.sqrt(np.clip(B, 0, 1)); enc_t = np.sqrt(np.clip(T, 0, 1))
        lin_res = sat_mode()
        enc_res = sat_mode(enc, enc_t) ** 2
        paste(im, lin_res, (70, 180, 600, 478))
        paste(im, enc_res.astype(np.float32), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "measured in linear light", 1.0)
        label(im, 945, 514, "measured encoded, then decoded", 1.0)
        text_a(im, (W / 2, 590), "a pure spread — taken on whatever values the space provides",
               FR(23), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        hdr = sat_mode(B * 12.0, T * 12.0)
        disp = (hdr / (1.0 + np.abs(hdr))).astype(np.float32)
        full_plate(im, disp)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "HDR: the spread passes one — the clip step works constantly",
               FB(25), FG, 1.0, anchor="mm")
    elif t < a[5]:
        full_plate(im, sat_mode())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "one component moved — everything else defended",
               FB(26), FG, 1.0, anchor="mm")
    else:
        paste(im, B, (70, 190, 600, 488))
        paste(im, T, (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "hue and luminosity together, from the top", 1.0)
        label(im, 945, 524, "Next: Color", 1.0)
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("SATURATION CLIPS DONE")
