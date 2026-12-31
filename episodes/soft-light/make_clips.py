"""Animated clips for the Soft Light episode — What is Soft Light? (1280x720).

Created Dec 30, 2026, with the episode (Ep157, Blend Modes atlas). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers — a photographic
backdrop plate (the series’ neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer — are combined per pixel by
BOTH published soft-light rules on the same two layers: the W3C /
PDF form (with its D(Cb) helper — a cubic into a square root) and
the Pegtop form, computed side by side, with their amplified
difference and their response curves. Soft Light is the disputed
mode: the demos show the disagreement itself, measured on these
plates, and the HDR scene applies the same formulas to
out-of-range backdrop values to show what the old-range pieces do
past one.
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


def _D(cb):
    """The W3C helper D(Cb): the cubic ((16Cb - 12)Cb + 4)Cb for
    Cb <= 0.25, the square root of Cb above it. The two pieces meet
    at Cb = 0.25, where both return 0.5 (checked in
    check_shared_points)."""
    cb = np.asarray(cb, dtype=np.float32)
    return np.where(cb <= 0.25, ((16.0 * cb - 12.0) * cb + 4.0) * cb,
                    np.sqrt(np.clip(cb, 0, None))).astype(np.float32)

def soft_light_w3c(back=None, top=None):
    """Published form 1 — the specification answer (W3C Compositing
    and Blending L1 section 10.1.10, from ISO 32000 PDF), keyed to
    the SOURCE: Cs <= 0.5 -> Cb - (1 - 2Cs)*Cb*(1 - Cb);
    Cs > 0.5 -> Cb + (2Cs - 1)*(D(Cb) - Cb). What browsers
    implement."""
    back = B if back is None else back
    top = T if top is None else top
    lo = back - (1.0 - 2.0 * top) * back * (1.0 - back)
    hi = back + (2.0 * top - 1.0) * (_D(back) - back)
    return np.where(top <= 0.5, lo, hi).astype(np.float32)

def soft_light_pegtop(back=None, top=None):
    """Published form 2 — the Pegtop formula:
    B = (1 - 2Cs)*Cb^2 + 2Cs*Cb. One smooth curve, no seam, no
    helper. GIMP's default and the form most shader libraries
    copy."""
    back = B if back is None else back
    top = T if top is None else top
    return ((1.0 - 2.0 * top) * back ** 2 + 2.0 * top * back).astype(np.float32)

# The measured disagreement on THIS episode's own plates — the
# numbers beat 3's narration and the amplified-difference caption
# quote. Computed once, here, from the two formulas above.
_DIFF = np.abs(soft_light_w3c() - soft_light_pegtop())
DIFF_MAX = float(_DIFF.max())
DIFF_MEAN = float(_DIFF.mean())

def check_shared_points():
    """Verify, numerically, the anchors the narration states: both
    forms give Cb^2 at Cs = 0, both return Cb at Cs = 0.5, the W3C
    form lands on D(Cb) at Cs = 1 while Pegtop lands on
    1 - (1 - Cb)^2, and D is continuous at Cb = 0.25."""
    cb = np.linspace(0, 1, 401, dtype=np.float32)
    out = {
        "w3c_cs0_vs_cb2": float(np.abs(soft_light_w3c(cb, 0.0) - cb ** 2).max()),
        "pegtop_cs0_vs_cb2": float(np.abs(soft_light_pegtop(cb, 0.0) - cb ** 2).max()),
        "w3c_cs_half_vs_cb": float(np.abs(soft_light_w3c(cb, 0.5) - cb).max()),
        "pegtop_cs_half_vs_cb": float(np.abs(soft_light_pegtop(cb, 0.5) - cb).max()),
        "w3c_cs1_vs_D": float(np.abs(soft_light_w3c(cb, 1.0) - _D(cb)).max()),
        "pegtop_cs1_vs_screenish": float(
            np.abs(soft_light_pegtop(cb, 1.0) - (1.0 - (1.0 - cb) ** 2)).max()),
        "D_join_gap": float(abs(float(_D(np.float32(0.25)))
                                - float(np.sqrt(np.float32(0.25))))),
        "plate_diff_max": DIFF_MAX,
        "plate_diff_mean": DIFF_MEAN,
    }
    return out

def _headline(im, t, s):
    """Top-zone headline for a beat's FIRST scene: y < 130, so its
    alpha is hdr_gate(t) — it stays invisible until the build's
    header pill is gone (the fleet's HDR-gate rule)."""
    text_a(im, (W / 2, 104), s, FB(30), GOLD, hdr_gate(t), anchor="mm")

def _plot(im, dr, series, title, seam_x=None, seam_lab="the seam"):
    """Response-curve panel: series is a list of (xs, ys, color,
    width) sampled on the unit square; an optional vertical seam
    marker at seam_x."""
    x0, y0, x1, y1 = 150, 120, 1130, 520
    panel_box(dr, (x0, y0, x1, y1))
    for xs, ys, col, wd in series:
        pts = [(x0 + 30 + float(x) * (x1 - x0 - 60),
                y1 - 40 - float(y) * (y1 - y0 - 90))
               for x, y in zip(xs, ys)]
        dr.line(pts, fill=col, width=wd)
    if seam_x is not None:
        sx = x0 + 30 + seam_x * (x1 - x0 - 60)
        dr.line((sx, y0 + 30, sx, y1 - 40), fill=RED, width=2)
        text_a(im, (sx, y1 - 14), seam_lab, FB(20), RED, 1.0, anchor="mm")
    text_a(im, (x0 + 30, y0 + 28), title, FB(21), FG, 1.0, anchor="lm")

def _ramp_strip(im, y, vals, lab):
    x0, x1 = 190, 1090
    strip = np.repeat(np.repeat((np.clip(vals, 0, 1) * 255).astype(np.uint8)[None, :, None], 3, axis=2), 56, axis=0)
    im.alpha_composite(Image.fromarray(strip, "RGB").convert("RGBA"), (x0, y))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((x0, y, x1, y + 56), 10, outline=EDGE, width=2)
    text_a(im, (W / 2, y + 84), lab, FR(21), MUT, 1.0, anchor="mm")

# ==================================================================
# BEAT 1 — One Name, Three Answers
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        full_plate(im, soft_light_w3c())
        _paste_band(im, 1.0)
        _headline(im, t, "Soft Light — the gentlest weld")
        text_a(im, (W / 2, 596), "soft light, computed: overlay's weld with its edges softened",
               FB(25), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        ramp = np.linspace(0, 1, 900, dtype=np.float32)
        dark = soft_light_w3c(ramp, np.float32(0.25))
        lite = soft_light_w3c(ramp, np.float32(0.75))
        _ramp_strip(im, 170, ramp, "the backdrop, black to white")
        _ramp_strip(im, 330, dark, "under a darker top (Cs = 0.25): the ramp leans down")
        _ramp_strip(im, 490, lite, "under a brighter top (Cs = 0.75): the ramp leans up")
    elif t < a[3]:
        gray = np.full_like(T, 0.5)
        paste(im, gray, (70, 180, 600, 478))
        paste(im, soft_light_w3c(B, gray), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "a top color of fifty percent gray", 1.0)
        label(im, 945, 514, "the backdrop, untouched", 1.0)
    elif t < a[4]:
        _chip(im, dr, (90, 230, 420, 350), "The Specification", "one published answer", 1.0)
        _chip(im, dr, (475, 230, 805, 350), "The Challenger", "a second, simpler one", 1.0)
        _chip(im, dr, (860, 230, 1190, 350), "The Holdout", "never published at all", 1.0, title_col=RED)
        text_a(im, (W / 2, 460), "three authorities, three answers — for one mode",
               FR(24), MUT, 1.0, anchor="mm")
    else:
        panel_box(dr, (190, 210, 1090, 470))
        text_a(im, (W / 2, 275), "W3C and PDF — published", FB(28), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 340), "Pegtop — published", FB(28), CYAN, 1.0, anchor="mm")
        text_a(im, (W / 2, 405), "Photoshop — never published", FB(28), RED, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — The Specification's Answer
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    cb = np.linspace(0, 1, 200, dtype=np.float32)
    if t < a[1]:
        _headline(im, t, "The specification's answer")
        _chip(im, dr, (240, 230, 600, 350), "W3C", "the compositing document", 1.0)
        _chip(im, dr, (680, 230, 1040, 350), "PDF", "inherited from ISO 32000", 1.0)
        text_a(im, (W / 2, 460), "this weld is keyed to the top color — the seam sits on Cs",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        v = soft_light_w3c(cb, np.float32(0.25))
        _plot(im, dr, [(cb, v, GOLD, 5)], "result vs backdrop, for Cs = 0.25 (below the seam)",
              seam_x=None)
        text_a(im, (W / 2, 596), "Cs at or below 0.5:  Cb − (1 − 2Cs)·Cb·(1 − Cb)",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        v = soft_light_w3c(cb, np.float32(0.75))
        _plot(im, dr, [(cb, v, GOLD, 5)], "result vs backdrop, for Cs = 0.75 (above the seam)",
              seam_x=None)
        text_a(im, (W / 2, 596), "Cs above 0.5:  Cb + (2Cs − 1)·(D(Cb) − Cb)",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        d = _D(cb)
        _plot(im, dr, [(cb, d, CYAN, 5)], "the helper D(Cb): a cubic below a quarter, a square root above it",
              seam_x=0.25, seam_lab="Cb = 0.25")
        text_a(im, (W / 2, 596), "D(Cb) = ((16Cb − 12)Cb + 4)Cb  ·  then √Cb — both return 0.5 at the join",
               FR(23), MUT, 1.0, anchor="mm")
    else:
        v0 = soft_light_w3c(cb, np.float32(0.0))
        _plot(im, dr, [(cb, cb ** 2, MUT, 3), (cb, v0, GOLD, 5)],
              "at Cs = 0, the specification's answer is the backdrop squared",
              seam_x=None)
        text_a(im, (W / 2, 596), "the gold curve lies on the gray parabola: Cb squared, exactly",
               FR(24), MUT, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — The Challenger, Measured
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    cb = np.linspace(0, 1, 200, dtype=np.float32)
    if t < a[1]:
        _headline(im, t, "The challenger: Pegtop")
        v25 = soft_light_pegtop(cb, np.float32(0.25))
        v75 = soft_light_pegtop(cb, np.float32(0.75))
        _plot(im, dr, [(cb, v25, CYAN, 4), (cb, v75, CYAN, 4),
                       (cb, cb, MUT, 2)],
              "Pegtop's response family — one smooth curve per top color", seam_x=None)
        text_a(im, (W / 2, 596), "Pegtop:  (1 − 2Cs)·Cb² + 2Cs·Cb",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        _chip(im, dr, (240, 230, 600, 350), "GIMP", "Pegtop is the default", 1.0)
        _chip(im, dr, (680, 230, 1040, 350), "Shader Libraries", "Pegtop is the copied form", 1.0)
        text_a(im, (W / 2, 460), "one smooth curve — no seam, no helper curve",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        paste(im, soft_light_w3c(), (70, 180, 600, 478))
        paste(im, soft_light_pegtop(), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "the specification (W3C)", 1.0)
        label(im, 945, 514, "the challenger (Pegtop)", 1.0)
        text_a(im, (W / 2, 590), "the same two layers under both forms — the anchors agree, and it shows",
               FR(23), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        w = soft_light_w3c(cb, np.float32(0.75))
        p = soft_light_pegtop(cb, np.float32(0.75))
        _plot(im, dr, [(cb, w, GOLD, 5), (cb, p, CYAN, 5)],
              "at Cs = 0.75: gold W3C, cyan Pegtop — they part in the highlights",
              seam_x=None)
        text_a(im, (W / 2, 596), "at a white top they land apart: D(Cb) against 1 − (1 − Cb)²",
               FR(24), MUT, 1.0, anchor="mm")
    else:
        paste(im, np.clip(_DIFF * 8.0, 0, 1), (70, 150, 1210, 520))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 150, 1210, 520))
        text_a(im, (W / 2, 580),
               f"|W3C − Pegtop| × 8, computed on these plates: max {DIFF_MAX * 100:.1f}%, "
               f"mean {DIFF_MEAN * 100:.2f}% of the scale",
               FB(24), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — A Family Resemblance, Not a Function
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _headline(im, t, "The holdout: Photoshop")
        _chip(im, dr, (240, 230, 1040, 390), "Photoshop", "its formula was never published", 1.0,
              title_col=RED)
        text_a(im, (W / 2, 480), "the program that made the mode famous keeps its own answer",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        cb = np.float32(0.75)
        cs = np.linspace(0, 1, 200, dtype=np.float32)
        w = soft_light_w3c(cb, cs)
        p = soft_light_pegtop(cb, cs)
        _plot(im, dr, [(cs, w, GOLD, 5), (cs, p, CYAN, 5)],
              "result vs top color at Cb = 0.75 — both published forms cross smoothly",
              seam_x=0.5)
        text_a(im, (W / 2, 596), "the reported kink at the seam is Photoshop's — neither published form has it",
               FR(23), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        chans = []
        for ch in range(3):
            one = np.zeros_like(B); one[..., ch] = B[..., ch]
            topc = np.zeros_like(T); topc[..., ch] = T[..., ch]
            chans.append(soft_light_w3c(one, topc)[..., ch])
        for i, nm in enumerate(("red channel", "green channel", "blue channel")):
            x0 = 70 + i * 410
            gray = np.repeat(chans[i][..., None], 3, axis=2)
            paste(im, np.clip(gray, 0, 1).astype(np.float32), (x0, 180, x0 + 370, 450))
            label(im, x0 + 185, 486, nm + ", blended alone", 1.0, 18)
        dr = ImageDraw.Draw(im)
        for i in range(3):
            x0 = 70 + i * 410
            outline_box(dr, (x0, 180, x0 + 370, 450))
        text_a(im, (W / 2, 560), "separable: no channel ever consults the whole color",
               FR(24), MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 610), "and Photoshop's thirty-two-bit list does not include soft light",
               FB(23), RED, 1.0, anchor="mm")
    elif t < a[4]:
        hdr = soft_light_w3c(B * 12.0, T)
        disp = (hdr / 12.0) / (1.0 + hdr / 12.0) * 2
        paste(im, soft_light_w3c(), (70, 180, 600, 478))
        paste(im, np.clip(disp, 0, 1), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "in 0–1: the weld as designed", 1.0, 19)
        label(im, 945, 514, "in HDR (×12): the old-range pieces, stretched", 1.0, 19)
        text_a(im, (W / 2, 590), "a square root, a cubic, a squared term — arithmetic that still runs past one",
               FR(23), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        panel_box(dr, (190, 230, 1090, 430))
        text_a(im, (W / 2, 300), "a family resemblance, not a function", FB(32), GOLD,
               1.0, anchor="mm")
        text_a(im, (W / 2, 365), "one name — a browser, GIMP and Photoshop each render it their own way",
               FB(24), FG, 1.0, anchor="mm")
    else:
        panel_box(dr, (190, 210, 1090, 440))
        text_a(im, (W / 2, 300), "Three answers · one gentlest weld", FB(32), GOLD,
               1.0, anchor="mm")
        text_a(im, (W / 2, 380), "Next: Hard Light",
               FB(26), FG, ease_out((t - a[5]) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    print("shared-point checks:", check_shared_points())
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("SOFT LIGHT CLIPS DONE")
