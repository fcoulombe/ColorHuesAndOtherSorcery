"""Animated clips for the Color episode — What is Color? (1280x720).

Created Dec 30, 2026, with the episode (Ep152, Blend Modes atlas). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers — a photographic
backdrop plate (the series' neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer — are combined per pixel by
the W3C section 10.2 non-separable rule on the same two layers:
Color = SetLum(Cs, Lum(Cb)), built ONLY from the spec's helpers
(Lum, Sat, ClipColor, SetLum, SetSat) — never per-channel math,
exactly as source.md documents the mode and its withheld claims.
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
# The W3C Compositing and Blending Level 1, section 10.2 helpers —
# the non-separable machinery, implemented exactly as specified,
# vectorized over the plate arrays. These four modes (Hue,
# Saturation, Color, Luminosity) have NO per-channel formula: every
# demo below is computed through these helpers and nothing else.
# ==================================================================
def Lum(C):
    """Lum(C) = 0.3*R + 0.59*G + 0.11*B (the Rec. 601 luma weights,
    applied to the working space's own channels)."""
    C = np.asarray(C, dtype=np.float32)
    return 0.3 * C[..., 0] + 0.59 * C[..., 1] + 0.11 * C[..., 2]


def Sat(C):
    """Sat(C) = max(R, G, B) - min(R, G, B)."""
    C = np.asarray(C, dtype=np.float32)
    return C.max(axis=-1) - C.min(axis=-1)


def ClipColor(C):
    """ClipColor(C), spec text: L = Lum(C); n = min channel; x = max
    channel (both taken from the INPUT color); where n < 0 rescale
    about L by L / (L - n); where x > 1 rescale about L by
    (1 - L) / (x - L). The rescaling is about L, so it preserves
    the luminosity exactly."""
    C = np.asarray(C, dtype=np.float32).copy()
    L = Lum(C)[..., None]
    n = C.min(axis=-1, keepdims=True)
    x = C.max(axis=-1, keepdims=True)
    low = (n < 0) & (L > n)
    f_low = np.where(low, L / np.maximum(L - n, 1e-9), 1.0)
    C = np.where(low, L + (C - L) * f_low, C)
    high = (x > 1) & (x > L)
    f_high = np.where(high, (1.0 - L) / np.maximum(x - L, 1e-9), 1.0)
    C = np.where(high, L + (C - L) * f_high, C)
    return C.astype(np.float32)


def SetLum(C, l):
    """SetLum(C, l) = ClipColor(C + (l - Lum(C))): shift every
    channel by the same difference, then clip."""
    C = np.asarray(C, dtype=np.float32)
    l = np.asarray(l, dtype=np.float32)
    d = (l - Lum(C))[..., None]
    return ClipColor(C + d)


def SetSat(C, s):
    """SetSat(C, s), spec text: sort the channels into min / mid /
    max roles; if max > min, mid := (mid - min) * s / (max - min)
    and max := s; else mid := max := 0; min := 0 either way. The
    sorted values are scattered back to their original channels."""
    C = np.asarray(C, dtype=np.float32)
    s = np.asarray(s, dtype=np.float32)
    idx = np.argsort(C, axis=-1)
    cs = np.take_along_axis(C, idx, axis=-1)
    mn, md, mx = cs[..., 0], cs[..., 1], cs[..., 2]
    span = mx - mn
    ok = span > 1e-9
    md2 = np.where(ok, (md - mn) * s / np.maximum(span, 1e-9), 0.0)
    mx2 = np.where(ok, s, 0.0)
    out_sorted = np.stack([np.zeros_like(mn), md2, mx2], axis=-1)
    out = np.empty_like(C)
    np.put_along_axis(out, idx, out_sorted, axis=-1)
    return out.astype(np.float32)


def verify(n=20000, seed=152153):
    """Spec identities on random colors: SetLum lands on the target
    luminosity; SetSat lands on the target saturation for chromatic
    colors; the episode's mode lands on its donor luminosity."""
    rng = np.random.default_rng(seed)
    C = rng.random((n, 3)).astype(np.float32)
    l = rng.random(n).astype(np.float32)
    s = rng.random(n).astype(np.float32)
    e_lum = float(np.abs(Lum(SetLum(C, l)) - l).max())
    chrom = Sat(C) > 0.05
    e_sat = float(np.abs(Sat(SetSat(C[chrom], s[chrom])) - s[chrom]).max())
    e_mode = float(np.abs(Lum(MODE_FN(B, T)) - Lum(DONOR)).max())
    print(f"verify: max |Lum(SetLum(C, l)) - l| = {e_lum:.2e}")
    print(f"verify: max |Sat(SetSat(C, s)) - s| (chromatic) = {e_sat:.2e}")
    print(f"verify: max |Lum(mode result) - Lum(donor)| = {e_mode:.2e}")
    assert e_lum < 2e-4 and e_sat < 2e-4 and e_mode < 2e-4
    return {"lum": e_lum, "sat": e_sat, "mode": e_mode}


def solid(col, shape=(H, W)):
    a = np.zeros(shape + (3,), np.float32)
    a[:] = col
    return a


def gray_map(C):
    """A color's luminosity map, drawn as gray."""
    return np.repeat(Lum(C)[..., None], 3, axis=-1).astype(np.float32)


def shade(col, l):
    """One flat color re-lit to luminosity l, through SetLum."""
    c = np.array([[tuple(col)]], dtype=np.float32)
    return tuple(float(v) for v in SetLum(c, np.array([[l]], dtype=np.float32))[0, 0])


def _weights(im, dr, y=200):
    """The Lum weights drawn as bars: 30 / 59 / 11 of every hundred."""
    for i, (lab, w, col) in enumerate((("Red", 0.30, (235, 70, 60)),
                                       ("Green", 0.59, (80, 205, 90)),
                                       ("Blue", 0.11, (80, 130, 245)))):
        yy = y + i * 92
        dr.rounded_rectangle((170, yy, 170 + int(780 * w), yy + 54), 8, fill=col)
        text_a(im, (990, yy + 27), lab, FB(24), FG, 1.0, anchor="lm")
        text_a(im, (170, yy - 24), "", FR(20), MUT, 1.0, anchor="lm")
    return y + 3 * 92


def color_mode(back=None, top=None):
    """The mode itself (W3C section 10.2): Color = SetLum(Cs, Lum(Cb))
    — the top color, re-lit to the backdrop's luminosity."""
    back = B if back is None else back
    top = T if top is None else top
    return SetLum(top, Lum(back))


def hue_mode(back=None, top=None):
    """Hue (Ep150), for the beat-3 contrast only: the top's hue at
    the BACKDROP's saturation and luminosity."""
    back = B if back is None else back
    top = T if top is None else top
    return SetLum(SetSat(top, Sat(back)), Lum(back))


MODE_FN = color_mode
DONOR = B  # the mode's result carries the backdrop's luminosity

TOPCOL = (0.85, 0.30, 0.20)

# ==================================================================
# BEAT 1 — Hue and Saturation, Wearing the Backdrop's Light
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        paste(im, B, (70, 190, 600, 488))
        paste(im, T, (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "the backdrop: a brightness map", 1.0)
        label(im, 945, 524, "the top layer: hue and saturation", 1.0)
        text_a(im, (W / 2, 596), "saturation handed over one measurement — color hands over two",
               FR(23), MUT, hdr_gate(t), anchor="mm")
    elif t < a[3]:
        for i, g in enumerate((0.25, 0.50, 0.75)):
            col = shade(TOPCOL, g)
            x = 90 + i * 390
            dr.rounded_rectangle((x, 200, x + 320, 380), 12,
                                 fill=tuple(int(v * 255) for v in (g,) * 3), outline=EDGE, width=2)
            dr.rounded_rectangle((x, 420, x + 320, 560), 12,
                                 fill=tuple(int(v * 255) for v in col), outline=GOLD, width=2)
            label(im, x + 160, 640, f"backdrop gray {g:.2f}, wearing the top's color", 1.0, 17)
        text_a(im, (W / 2, 130), "only the backdrop's luminosity stays behind",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        _chip(im, dr, (290, 250, 990, 410), "Color", "SetLum(top, Lum(backdrop))", hdr_gate(t))
        text_a(im, (W / 2, 490), "one move: take the top color, set its luminosity to the backdrop's",
               FR(23), MUT, 1.0, anchor="mm")
    else:
        full_plate(im, color_mode())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "the top's color, re-lit by the backdrop",
               FB(26), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — One Helper, One Special Case
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _weights(im, dr)
        text_a(im, (W / 2, 545), "luminosity weighs the whole color — thirty, fifty-nine, eleven",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        for i, l in enumerate((0.25, 0.50, 0.75)):
            col = shade(TOPCOL, l)
            x = 90 + i * 390
            dr.rounded_rectangle((x, 210, x + 320, 430), 12,
                                 fill=tuple(int(v * 255) for v in col), outline=EDGE, width=2)
            label(im, x + 160, 478, f"the same color, set to {l:.2f}", 1.0, 19)
        text_a(im, (W / 2, 560), "slid whole, then clipped back inside the range",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        _chip(im, dr, (340, 250, 940, 410), "No Single Neutral Color", "a match, pixel by pixel, or nothing", 1.0)
        text_a(im, (W / 2, 490), "a top layer changes nothing only where it already matches the backdrop",
               FR(23), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        paste(im, gray_map(B), (240, 140, 1040, 560))
        outline_box(dr, (240, 140, 1040, 560))
        label(im, 640, 606, "a flat gray top: the backdrop's own luminosity, drawn as gray", 1.0)
    else:
        full_plate(im, gray_map(B))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "drained to its own brightness map — its original color gone",
               FB(26), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — The Colorize Mode
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _chip(im, dr, (390, 250, 890, 410), "Colorize", "the editor's name for the mode", hdr_gate(t))
    elif t < a[3]:
        paste(im, gray_map(B), (40, 200, 420, 470))
        paste(im, T, (450, 200, 830, 470))
        paste(im, color_mode(), (860, 200, 1240, 470))
        dr = ImageDraw.Draw(im)
        for bx in ((40, 200, 420, 470), (450, 200, 830, 470), (860, 200, 1240, 470)):
            outline_box(dr, bx)
        label(im, 230, 512, "a monochrome backdrop", 1.0, 19)
        label(im, 640, 512, "the top layer", 1.0, 19)
        label(im, 1050, 512, "colorized: its light, the top's color", 1.0, 19)
        text_a(im, (W / 2, 590), "light and shadow survive — only the color character is new",
               FR(23), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        backc, topc = (0.50, 0.45, 0.40), TOPCOL
        hb = np.array([[backc]], dtype=np.float32); tp = np.array([[topc]], dtype=np.float32)
        hcol = tuple(float(v) for v in hue_mode(hb, tp)[0, 0])
        ccol = tuple(float(v) for v in color_mode(hb, tp)[0, 0])
        for i, (col, lab) in enumerate(((hcol, "Hue: the backdrop's saturation"),
                                        (ccol, "Color: the top's, full strength"))):
            x = 240 + i * 420
            dr.rounded_rectangle((x, 200, x + 340, 400), 12,
                                 fill=tuple(int(v * 255) for v in col), outline=EDGE, width=2)
            label(im, x + 170, 448, lab, 1.0, 19)
    elif t < a[5]:
        paste(im, hue_mode(), (70, 190, 600, 488))
        paste(im, color_mode(), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "Hue", 1.0)
        label(im, 945, 524, "Color", 1.0)
    else:
        full_plate(im, color_mode())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "the brightness structure is entirely the backdrop's",
               FB(26), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — Whole Colors Only, to the End of the Range
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        c0, c1 = (0.60, 0.30, 0.20), (0.92, 0.30, 0.20)
        for i, (col, lab) in enumerate(((c0, "a color"), (c1, "red alone, raised"))):
            x = 240 + i * 420
            dr.rounded_rectangle((x, 200, x + 340, 400), 12,
                                 fill=tuple(int(v * 255) for v in col), outline=EDGE, width=2)
            label(im, x + 170, 448, lab, 1.0, 20)
        text_a(im, (W / 2, 530), "change one channel alone, and all three properties move",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[3]:
        _chip(im, dr, (120, 220, 600, 380), "Luminosity", "a whole-color property", 1.0)
        _chip(im, dr, (680, 220, 1160, 380), "Saturation", "a whole-color property", 1.0)
        text_a(im, (W / 2, 470), "non-separable: built from whole-color helpers, start to finish",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        _chip(im, dr, (90, 200, 420, 340), "Photoshop", "carries it", 1.0)
        _chip(im, dr, (475, 200, 805, 340), "CSS", "carries it", 1.0)
        _chip(im, dr, (860, 200, 1190, 340), "PDF", "carries it", 1.0)
        _chip(im, dr, (340, 390, 940, 510), "32-Bit", "kept in Photoshop's list", 1.0, title_col=CYAN)
    elif t < a[6]:
        hdr = color_mode(B * 8.0, T * 8.0)
        disp = hdr / (1.0 + hdr)
        full_plate(im, disp)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "on HDR values the clip engages constantly",
               FB(26), FG, 1.0, anchor="mm")
    else:
        paste(im, color_mode(), (240, 140, 1040, 560))
        outline_box(dr, (240, 140, 1040, 560))
        label(im, 640, 606, "Next: Luminosity", 1.0)
    return im


if __name__ == "__main__":
    verify()
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("COLOR CLIPS DONE")
