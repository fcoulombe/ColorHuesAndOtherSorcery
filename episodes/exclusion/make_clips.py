"""Animated clips for the Exclusion episode \u2014 What is Exclusion? (1280x720).

Created Dec 30, 2026, with the episode (Ep147, Blend Modes atlas). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers \u2014 a photographic
backdrop plate (the series' neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer \u2014 are combined per pixel by
the actual W3C exclusion rule on the same two layers (the
photographic backdrop plate, plates/backdrop.png, and the
synthetic colour-poster top layer): B = Cb + Cs \u2212 2\u00b7Cb\u00b7Cs
per channel (W3C \u00a710.1.12). Every demo computes it for real,
including the fifty-percent-gray signature (a uniform 0.5 top
returns a uniform 0.5 result over any backdrop) and the HDR
scenes, where the same formula is applied to out-of-range values
to show the product term overwhelming the sum.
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
_rng = np.random.default_rng(147147)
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

def excl_mode(back=None, top=None):
    """The mode itself: Cb + Cs \u2212 2\u00b7Cb\u00b7Cs per channel (W3C
    \u00a710.1.12). No clamp is applied \u2014 for HDR inputs the result
    is whatever the arithmetic gives, negative values included."""
    back = B if back is None else back
    top = T if top is None else top
    return (back + top - 2.0 * back * top).astype(np.float32)

def _bars(im, dr, x, y, vals, cols, scale=300, bh=26, gap=10, alpha=1.0):
    """Three channel bars for one colour, values printed at right."""
    for i, (v, c) in enumerate(zip(vals, cols)):
        yy = y + i * (bh + gap)
        dr.rounded_rectangle((x, yy, x + scale, yy + bh), 5,
                             fill=mix(BG, (44, 44, 52), alpha),
                             outline=mix(BG, EDGE, alpha), width=1)
        dr.rounded_rectangle((x, yy, x + int(scale * clamp(v)), yy + bh), 5,
                             fill=mix(BG, c, alpha))
        text_a(im, (x - 14, yy + bh / 2), "RGB"[i], FB(19),
               mix(BG, FG, alpha), alpha, anchor="rm")
        text_a(im, (x + scale + 14, yy + bh / 2), f"{v:.2f}", FR(19),
               mix(BG, MUT, alpha), alpha, anchor="lm")

CHC = [(235, 70, 60), (80, 205, 90), (80, 130, 245)]  # channel colours

def _response_plot(im, dr, box=(150, 120, 1130, 520)):
    """Exclusion's response curves: B as a function of Cb for
    Cs = 0 (the diagonal), Cs = 0.5 (the flat line at 0.5) and
    Cs = 1 (the falling diagonal) \u2014 smooth everywhere, no crease."""
    x0, y0, x1, y1 = box
    panel_box(dr, box)
    cb = np.linspace(0, 1, 200)
    for cs, col, lab in ((0.0, CYAN, "Cs = 0"), (0.5, GOLD, "Cs = 0.5"),
                         (1.0, GREEN, "Cs = 1")):
        bv = cb + cs - 2 * cb * cs
        pts = [(x0 + 30 + u * (x1 - x0 - 60), y1 - 40 - v * (y1 - y0 - 90))
               for u, v in zip(cb, bv)]
        dr.line(pts, fill=col, width=4)
        text_a(im, (x1 - 44, y1 - 40 - float(bv[-1]) * (y1 - y0 - 90)), lab,
               FB(20), col, 1.0, anchor="rm")
    text_a(im, (x0 + 30, y0 + 28), "the result, as the backdrop runs 0 \u2192 1",
           FB(21), FG, 1.0, anchor="lm")

def _altered():
    """The backdrop with one region swapped for poster colours \u2014
    the 'something changed' plate for the forensic demos."""
    out = B.copy()
    yy, xx = np.mgrid[0:H, 0:W]
    disc = ((xx - 880) / 260.0) ** 2 + ((yy - 300) / 190.0) ** 2 < 1.0
    out[disc] = T[disc]
    return out

ALT = _altered()

# ==================================================================
# BEAT 1 \u2014 The Gap, Bent Soft
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        # Difference's folded response for one fixed top: a crease
        # exactly where the two layers meet
        x0, y0, x1, y1 = 150, 120, 1130, 520
        panel_box(dr, (x0, y0, x1, y1))
        cb = np.linspace(0, 1, 200); cs = 0.7
        bv = np.abs(cb - cs)
        pts = [(x0 + 30 + u * (x1 - x0 - 60), y1 - 40 - v * (y1 - y0 - 90))
               for u, v in zip(cb, bv)]
        dr.line(pts, fill=RED, width=4)
        kx = x0 + 30 + cs * (x1 - x0 - 60)
        dr.line((kx, y0 + 30, kx, y1 - 40), fill=MUT, width=2)
        text_a(im, (kx, y1 - 14), "the crease: Cb = Cs", FB(20), MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 596), "Difference: subtract, throw away the sign \u2014 a folded response",
               FB(26), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        _response_plot(im, dr)
        text_a(im, (W / 2, 596), "Exclusion: the same family \u2014 bent smooth, no crease",
               FB(26), FG, 1.0, anchor="mm")
    elif t < a[3]:
        panel_box(dr, (190, 200, 1090, 420))
        text_a(im, (W / 2, 310), "B = Cb + Cs \u2212 2\u00b7Cb\u00b7Cs", FB(42), GOLD,
               1.0, anchor="mm")
    elif t < a[4]:
        px, py = 880, 260
        cb = B[py, px]; cs = T[py, px]
        paste(im, B, (60, 120, 420, 330)); paste(im, T, (60, 390, 420, 600))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (60, 120, 420, 330)); outline_box(dr, (60, 390, 420, 600))
        for y0 in (120, 390):
            dr.ellipse((60 + (px / W) * 360 - 7, y0 + (py / H) * 210 - 7,
                        60 + (px / W) * 360 + 7, y0 + (py / H) * 210 + 7),
                       outline=GOLD, width=3)
        label(im, 240, 356, "Cb", 1.0, 20); label(im, 240, 626, "Cs", 1.0, 20)
        _bars(im, dr, 560, 140, cb, CHC)
        _bars(im, dr, 560, 290, cs, CHC)
        _bars(im, dr, 560, 440, 2 * cb * cs, CHC)
        _bars(im, dr, 560, 570, cb + cs - 2 * cb * cs, CHC)
        label(im, 520, 453, "2CbCs", 1.0, 18, anchor="rm")
        label(im, 520, 583, "result", 1.0, 18, anchor="rm")
    else:
        full_plate(im, excl_mode())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "a gentler comparison \u2014 smooth ground, no cliff of sign",
               FB(28), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 \u2014 The Gray That Ignores the Backdrop
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    black = np.zeros_like(B); white = np.ones_like(B)
    gray = np.full_like(B, 0.5)
    if t < a[1]:
        paste(im, B, (70, 190, 600, 488))
        paste(im, excl_mode(B, black), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "the backdrop", 1.0)
        label(im, 945, 524, "under a black top \u2014 untouched", 1.0)
    elif t < a[2]:
        full_plate(im, excl_mode(B, white))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "a white top: Cb + 1 \u2212 2Cb = 1 \u2212 Cb \u2014 inverted, as with Difference",
               FB(26), FG, 1.0, anchor="mm")
    elif t < a[3]:
        _response_plot(im, dr)
        text_a(im, (W / 2, 596), "the signature lives in the middle: watch the gold line",
               FB(27), FG, 1.0, anchor="mm")
    elif t < a[4]:
        paste(im, B, (60, 170, 420, 470))
        paste(im, gray, (460, 170, 820, 470))
        paste(im, excl_mode(B, gray), (860, 170, 1220, 470))
        dr = ImageDraw.Draw(im)
        for bx in ((60, 170, 420, 470), (460, 170, 820, 470), (860, 170, 1220, 470)):
            outline_box(dr, bx)
        label(im, 240, 506, "any backdrop", 1.0, 20)
        label(im, 640, 506, "a 50% gray top", 1.0, 20)
        label(im, 1040, 506, "50% gray \u2014 exactly", 1.0, 20, col=GOLD)
        text_a(im, (W / 2, 580), "Cb + 0.5 \u2212 Cb = 0.5, at every pixel",
               FB(26), FG, 1.0, anchor="mm")
    else:
        # the backdrop changes underneath; the result never does
        backs = [B, T, 1.0 - B]
        names = ["the photograph", "the poster", "the negative"]
        k = min(2, int((t - a[4]) / max(seg_dur(2) - a[4], 0.1) * 3))
        paste(im, backs[k], (60, 170, 420, 470))
        paste(im, gray, (460, 170, 820, 470))
        paste(im, excl_mode(backs[k], gray), (860, 170, 1220, 470))
        dr = ImageDraw.Draw(im)
        for bx in ((60, 170, 420, 470), (460, 170, 820, 470), (860, 170, 1220, 470)):
            outline_box(dr, bx)
        label(im, 240, 506, names[k], 1.0, 20)
        label(im, 640, 506, "a 50% gray top", 1.0, 20)
        label(im, 1040, 506, "still 50% gray", 1.0, 20, col=GOLD)
    return im

# ==================================================================
# BEAT 3 \u2014 Where the Cousins Part
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _chip(im, dr, (140, 260, 560, 380), "Difference", "identical layers \u2192 black", 1.0)
        _chip(im, dr, (720, 260, 1140, 380), "Exclusion", "identical layers \u2192 a curve", 1.0)
        text_a(im, (W / 2, 480), "the two cousins, asked the same question",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        selfx = 2 * B * (1 - B)
        paste(im, np.abs(B - B), (70, 190, 600, 488))
        paste(im, selfx, (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "Difference: black", 1.0)
        label(im, 945, 524, "Exclusion: 2\u00b7Cb\u00b7(1 \u2212 Cb)", 1.0)
    elif t < a[3]:
        cases = [(0.0, "identical black"), (1.0, "identical white"),
                 (0.5, "identical mid gray")]
        for i, (v, lab) in enumerate(cases):
            x = 130 + i * 360
            res = 2 * v * (1 - v)
            dr.rounded_rectangle((x, 180, x + 300, 340), 12,
                                 fill=tuple(int(c * 255) for c in (v,) * 3),
                                 outline=EDGE, width=2)
            dr.rounded_rectangle((x, 400, x + 300, 560), 12,
                                 fill=tuple(int(c * 255) for c in (res,) * 3),
                                 outline=GOLD, width=3)
            text_a(im, (x + 150, 260), f"{v:.1f}", FB(32),
                   (240, 240, 235) if v < 0.6 else (20, 20, 26), 1.0, anchor="mm")
            text_a(im, (x + 150, 480), f"\u2192 {res:.1f}", FB(32),
                   (240, 240, 235) if res < 0.6 else (20, 20, 26), 1.0, anchor="mm")
            label(im, x + 150, 606, lab, 1.0, 20)
        text_a(im, (W / 2, 90), "sameness, three ways \u2014 only the middle one answers back",
               FR(23), MUT, hdr_gate(t), anchor="mm")
    elif t < a[4]:
        paste(im, np.abs(B - ALT), (70, 190, 600, 488))
        paste(im, excl_mode(B, ALT), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "Difference: the change lights up", 1.0)
        label(im, 945, 524, "Exclusion: no black field to read", 1.0)
    else:
        full_plate(im, excl_mode())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "every response bent toward the middle",
               FB(29), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 \u2014 Built for the Old Range
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        px, py = 880, 260
        cb = B[py, px]; cs = T[py, px]
        _bars(im, dr, 300, 140, cb, CHC)
        label(im, 260, 153, "Cb", 1.0, 20, anchor="rm")
        _bars(im, dr, 300, 300, cs, CHC)
        label(im, 260, 313, "Cs", 1.0, 20, anchor="rm")
        _bars(im, dr, 300, 460, cb + cs - 2 * cb * cs, CHC)
        label(im, 260, 473, "B", 1.0, 20, anchor="rm")
        text_a(im, (W / 2, 620), "sum and product, channel by channel \u2014 separable",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[2]:
        _chip(im, dr, (140, 250, 560, 370), "Photoshop", "the layer list", 1.0)
        _chip(im, dr, (720, 250, 1140, 370), "CSS", "mix-blend-mode: exclusion", 1.0)
        text_a(im, (W / 2, 470), "exposed beside its cousin",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        lit = {"Dissolve", "Darken", "Multiply", "Lighten", "Difference",
               "Hue", "Saturation", "Color", "Luminosity"}
        cw, chh, gx, gy, x0, y0 = 218, 82, 14, 14, 65, 110
        for i, name in enumerate(MODES25):
            r, c = divmod(i, 5)
            box = (x0 + c * (cw + gx), y0 + r * (chh + gy),
                   x0 + c * (cw + gx) + cw, y0 + r * (chh + gy) + chh)
            on = name in lit
            panel_box(dr, box, fill=PANEL if on else BG,
                      edge=RED if name == "Exclusion" else (EDGE if on else (40, 40, 48)),
                      width=3 if name == "Exclusion" else 2)
            text_a(im, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), name,
                   _fit_font(True, 24, name, cw - 18),
                   FG if on else (90, 90, 96), 1.0, anchor="mm")
        text_a(im, (W / 2, 668), "the 32-bit shelf \u2014 Exclusion is not on it",
               FR(23), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        panel_box(dr, (240, 170, 1040, 500))
        text_a(im, (W / 2, 250), "two HDR values of 10, excluded against each other",
               FB(27), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 330), "10 + 10 \u2212 200  =  \u2212180", FB(40), RED,
               1.0, anchor="mm")
        text_a(im, (W / 2, 410), "the product term grows with the square \u2014 and wins",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        hdr = excl_mode(B * 10.0, T * 10.0)
        disp = 0.5 + 0.5 * np.sign(hdr) * (np.abs(hdr) / (1.0 + np.abs(hdr)))
        full_plate(im, disp)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 580), "HDR (\u00d710, signed tone-map): below zero, out of range",
               FB(25), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 622), "the gentle inverter stops being an inverter",
               FR(22), MUT, 1.0, anchor="mm")
    elif t < a[6]:
        panel_box(dr, (190, 210, 1090, 440))
        text_a(im, (W / 2, 300), "max(0, Cb \u2212 Cs)", FB(40), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 380), "Next: Subtract \u2014 removing one layer from the other",
               FB(25), FG, 1.0, anchor="mm")
    else:
        panel_box(dr, (340, 230, 940, 420))
        text_a(im, (W / 2, 325), "Subtract.", FB(44), GOLD,
               ease_out((t - a[6]) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("EXCLUSION CLIPS DONE")

