"""Animated clips for the Darken episode — What is Darken? (1280x720).

Created Dec 30, 2026, with the episode (Ep135, Blend Modes atlas). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers — a photographic
backdrop plate (the series' neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer — are combined per pixel by
the actual darken rule: a per-channel minimum of the same two
layers (the photographic backdrop plate, plates/backdrop.png, and
the synthetic colour-poster top layer). Every demo computes
np.minimum(B, T) for real; the worked channel examples use the
audited value pairs fixed in source.md, so narration and pixels
agree exactly.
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
_rng = np.random.default_rng(135135)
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


def dark(back=None, top=None):
    """The mode itself: per-channel minimum."""
    back = B if back is None else back
    top = T if top is None else top
    return np.minimum(back, top)

def _bars(im, dr, x, y, vals, cols, win=None, scale=300, bh=26, gap=10, alpha=1.0):
    """Three channel bars for one colour; win = index of the winning
    (smaller) channel side, ringed in gold when set."""
    for i, (v, c) in enumerate(zip(vals, cols)):
        yy = y + i * (bh + gap)
        dr.rounded_rectangle((x, yy, x + scale, yy + bh), 5,
                             fill=mix(BG, (44, 44, 52), alpha),
                             outline=mix(BG, EDGE, alpha), width=1)
        dr.rounded_rectangle((x, yy, x + int(scale * v), yy + bh), 5,
                             fill=mix(BG, c, alpha))
        text_a(im, (x - 14, yy + bh / 2), "RGB"[i], FB(19),
               mix(BG, FG, alpha), alpha, anchor="rm")
        text_a(im, (x + scale + 14, yy + bh / 2), f"{v:.2f}", FR(19),
               mix(BG, MUT, alpha), alpha, anchor="lm")
        if win is not None and win == i:
            dr.rounded_rectangle((x - 4, yy - 4, x + scale + 4, yy + bh + 4), 8,
                                 outline=mix(BG, GOLD, alpha), width=3)

CHC = [(235, 70, 60), (80, 205, 90), (80, 130, 245)]  # channel colours

# ==================================================================
# BEAT 1 — The Smaller Number Wins
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        paste(im, B, (70, 190, 600, 488))
        paste(im, T, (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "the backdrop — Cb", 1.0)
        label(im, 945, 524, "the top layer — Cs", 1.0)
        text_a(im, (640, 339), "min", FB(34), FG, hdr_gate(t), anchor="mm")
    elif t < a[3]:
        # one pixel, three verdicts: sample a marked point of both layers
        px, py = 880, 260
        cb = B[py, px]; cs = T[py, px]
        paste(im, B, (60, 120, 420, 330)); paste(im, T, (60, 390, 420, 600))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (60, 120, 420, 330)); outline_box(dr, (60, 390, 420, 600))
        dr.ellipse((60 + (px / W) * 360 - 7, 120 + (py / H) * 210 - 7,
                    60 + (px / W) * 360 + 7, 120 + (py / H) * 210 + 7), outline=GOLD, width=3)
        dr.ellipse((60 + (px / W) * 360 - 7, 390 + (py / H) * 210 - 7,
                    60 + (px / W) * 360 + 7, 390 + (py / H) * 210 + 7), outline=GOLD, width=3)
        label(im, 240, 356, "Cb", 1.0, 20); label(im, 240, 626, "Cs", 1.0, 20)
        res = np.minimum(cb, cs)
        win = [0 if cb[i] <= cs[i] else 1 for i in range(3)]
        _bars(im, dr, 560, 150, cb, CHC, None)
        _bars(im, dr, 560, 300, cs, CHC, None)
        for i in range(3):
            yy = 150 + i * 36
            pass
        # winner rings: ring the smaller bar of each channel pair
        for i in range(3):
            ytop = 150 + i * 36; ybot = 300 + i * 36
            wy = ytop if win[i] == 0 else ybot
            dr.rounded_rectangle((556, wy - 4, 560 + 304, wy + 30), 8,
                                 outline=GOLD, width=3)
        _bars(im, dr, 560, 470, res, CHC, None)
        label(im, 520, 483, "min", 1.0, 20, anchor="rm")
        text_a(im, (W / 2, 668), "in each channel, the smaller number wins",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        avg = tuple(int(v * 255) for v in (B[300, 800] + T[300, 800]) / 2)
        dr.rounded_rectangle((560, 240, 720, 400), 12, fill=avg, outline=EDGE, width=2)
        dr.line((575, 255, 705, 385), fill=RED, width=7)
        dr.line((705, 255, 575, 385), fill=RED, width=7)
        label(im, 640, 445, "the average", 1.0, 20)
        text_a(im, (W / 2, 540), "Nothing is averaged. Nothing is scaled.",
               FB(30), FG, ease_out((t - a[3]) / 0.7), anchor="mm")
    else:
        u = ease((t - a[4]) / max(seg_dur(1) - a[4] - 0.5, 1.0))
        res = dark()
        full = to_img(B)
        im.paste(full, (0, 0))
        x = int(W * u)
        if x > 0:
            im.alpha_composite(to_img(res).crop((0, 0, x, H)), (0, 0))
        dr = ImageDraw.Draw(im)
        dr.line((x, 0, x, H), fill=GOLD, width=3)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "assembled from the darkest material on offer",
               FB(29), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — A Minimum, Three Times Over
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    red = (0.85, 0.15, 0.15); cyn = (0.15, 0.85, 0.85)
    res = tuple(min(red[i], cyn[i]) for i in range(3))
    if t < a[2]:
        for x, col, lab in ((150, red, "a warm red"), (830, cyn, "a cool cyan")):
            dr.rounded_rectangle((x, 130, x + 300, 330), 12,
                                 fill=tuple(int(v * 255) for v in col), outline=EDGE, width=2)
            label(im, x + 150, 372, lab, 1.0, 21)
        _bars(im, dr, 190, 430, red, CHC, None, scale=260)
        _bars(im, dr, 870, 430, cyn, CHC, None, scale=260)
        text_a(im, (W / 2, 640), "three channels — three separate verdicts",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[3]:
        for x, col in ((150, red), (830, cyn)):
            dr.rounded_rectangle((x, 110, x + 300, 280), 12,
                                 fill=tuple(int(v * 255) for v in col), outline=EDGE, width=2)
        u = ease_out((t - a[2]) / 1.0)
        dr.rounded_rectangle((490, 380, 790, 550), 12,
                             fill=mix(BG, tuple(int(v * 255) for v in res), u),
                             outline=mix(BG, GOLD, u), width=3)
        for i in range(3):
            text_a(im, (300 + i * 0, 0), "", FB(1), FG, 0)  # no-op keep
        label(im, 640, 592, "(0.15, 0.15, 0.15) — a dark gray", u, 21)
        text_a(im, (W / 2, 650), "a color that exists in neither layer",
               FB(26), FG, u, anchor="mm")
        arrow(dr, (300, 290), (560, 375), fill=mix(BG, MUT, u))
        arrow(dr, (980, 290), (720, 375), fill=mix(BG, MUT, u))
    elif t < a[4]:
        cb = (0.70, 0.40, 0.20); cs = (0.30, 0.60, 0.50)
        mn = tuple(min(cb[i], cs[i]) for i in range(3))
        _bars(im, dr, 200, 170, cb, CHC, None, scale=340)
        label(im, 160, 183, "Cb", 1.0, 20, anchor="rm")
        _bars(im, dr, 200, 320, cs, CHC, None, scale=340)
        label(im, 160, 333, "Cs", 1.0, 20, anchor="rm")
        _bars(im, dr, 200, 470, mn, CHC, None, scale=340)
        label(im, 160, 483, "min", 1.0, 20, anchor="rm")
        text_a(im, (W / 2, 640), "the result never exceeds either input — it can only darken, or hold",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        dr.rounded_rectangle((490, 200, 790, 420), 14, fill=(255, 255, 255),
                             outline=GOLD, width=3)
        text_a(im, (W / 2, 480), "white — the atlas's first true neutral color",
               FB(28), FG, ease_out((t - a[4]) / 0.7), anchor="mm")
    else:
        white = np.ones_like(T)
        paste(im, white, (70, 180, 600, 478))
        paste(im, dark(B, white), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "a white top layer", 1.0)
        label(im, 945, 514, "the backdrop, untouched", 1.0)
    return im

# ==================================================================
# BEAT 3 — The Background That Loses
# The top layer: dark line work on white (a signature-like scribble,
# a star, a flourish — drawn marks, no letters). Under Darken the
# white can never win a minimum, so the marks land on the photo
# with their paper already gone.
# ==================================================================
def _art_layer():
    im = Image.new("RGB", (W, H), (255, 255, 255))
    dr = ImageDraw.Draw(im)
    ink = (18, 18, 34)
    xs = np.linspace(180, 700, 260)
    ys = 400 + 60 * np.sin(xs / 52.0) * np.exp(-((xs - 440) / 330) ** 2) \
         + 26 * np.sin(xs / 17.0)
    dr.line(list(zip(xs, ys)), fill=ink, width=7)
    xs2 = np.linspace(300, 640, 200)
    ys2 = 470 + 18 * np.sin(xs2 / 23.0)
    dr.line(list(zip(xs2, ys2)), fill=ink, width=5)
    cx, cy, r1, r2 = 950, 300, 95, 38
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        r = r1 if i % 2 == 0 else r2
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    dr.line(pts + [pts[0]], fill=ink, width=6)
    dr.ellipse((880, 470, 1020, 545), outline=ink, width=6)
    return np.asarray(im).astype(np.float32) / 255.0

ART = _art_layer()

def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        paste(im, ART, (70, 150, 600, 570))
        paste(im, B, (680, 150, 1210, 570))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 150, 600, 570)); outline_box(dr, (680, 150, 1210, 570))
        label(im, 335, 606, "dark marks on white paper", 1.0)
        label(im, 945, 606, "the photograph", 1.0)
    elif t < a[2]:
        full_plate(im, dark(B, ART))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "the white never wins — the marks land, the paper is gone",
               FB(28), FG, 1.0, anchor="mm")
    elif t < a[3]:
        full_plate(im, dark(B, ART) * 0.8)
        chips = [("signatures", ""), ("sketches", ""), ("stamps", "")]
        for i, (name, _) in enumerate(chips):
            _chip(im, dr, (120 + i * 360, 300, 440 + i * 360, 400), name,
                  "no mask", 1.0)
        text_a(im, (W / 2, 480), "darken's everyday career",
               FR(24), MUT, 1.0, anchor="mm")
    else:
        _chip(im, dr, (140, 250, 560, 370), "Photoshop", "the Darken group", 1.0)
        _chip(im, dr, (720, 250, 1140, 370), "CSS", "mix-blend-mode: darken", 1.0)
        text_a(im, (W / 2, 470), "the namesake of its group — and the web has it too",
               FR(24), MUT, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — A Verdict No Encoding Can Change
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[2]:
        # one pair of values, three transfer curves: the order survives
        ox, oy, ow, oh = 240, 130, 800, 400
        panel_box(dr, (ox - 30, oy - 50, ox + ow + 30, oy + oh + 90))
        curves = [("linear", lambda x: x, CYAN), ("gamma", lambda x: x ** (1 / 2.2), GOLD),
                  ("PQ-like", lambda x: np.log1p(x * 12) / np.log1p(12), GREEN)]
        for name, f, col in curves:
            pts = [(ox + u * ow, oy + oh - float(f(u)) * oh)
                   for u in np.linspace(0, 1, 60)]
            dr.line(pts, fill=col, width=3)
        for v, col in ((0.30, CYAN), (0.70, GOLD)):
            dr.ellipse((ox + v * ow - 8, oy + oh + 8, ox + v * ow + 8, oy + oh + 24),
                       fill=col)
        text_a(im, (ox + 0.30 * ow, oy + oh + 52), "0.30", FB(22), CYAN, 1.0, anchor="mm")
        text_a(im, (ox + 0.70 * ow, oy + oh + 52), "0.70", FB(22), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 640), "every honest transfer curve preserves the order of two numbers",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        def verdict_map(bb, tt):
            winb = (bb < tt).all(axis=-1)
            wint = (tt < bb).all(axis=-1)
            split = ~(winb | wint)
            disp = bb * 0.22
            disp[winb] = (0.10, 0.55, 0.65)
            disp[wint] = (0.62, 0.48, 0.10)
            disp[split] = (0.42, 0.42, 0.42)
            return disp
        lin_b, lin_t = B ** 2.2, T ** 2.2
        same = np.array_equal((B < T), (lin_b < lin_t))
        for x0, bb, tt, ttl in ((70, B, T, "encoded values"),
                                (680, lin_b, lin_t, "linear light")):
            paste(im, verdict_map(bb, tt), (x0, 190, x0 + 530, 488))
            outline_box(dr, (x0, 190, x0 + 530, 488))
            label(im, x0 + 265, 524, ttl, 1.0)
        text_a(im, (340, 580), "backdrop wins", FB(21), (90, 200, 230), 1.0, anchor="mm")
        text_a(im, (640, 580), "split verdict", FB(21), (190, 190, 190), 1.0, anchor="mm")
        text_a(im, (940, 580), "top wins", FB(21), (230, 190, 90), 1.0, anchor="mm")
        text_a(im, (W / 2, 640), "the verdict map is identical in both spaces"
               if same else "verdict maps differ", FR(23), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        hdr = dark(B * 12.0, T * 12.0)
        disp = hdr / (1.0 + hdr)
        full_plate(im, disp)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 580), "HDR (×12, tone-mapped): of two values, one is smaller — at any range",
               FB(25), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 622), "no ceiling, no clamp — Photoshop offers Darken in 32-bit",
               FR(22), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        lit = {"Dissolve", "Darken", "Multiply", "Lighten", "Difference",
               "Hue", "Saturation", "Color", "Luminosity"}
        names = ["Dissolve", "Darken", "Color Burn", "Linear Burn", "Darker Color",
                 "Lighten", "Color Dodge", "Lighter Color", "Vivid Light",
                 "Linear Light", "Pin Light", "Hard Mix", "Difference", "Exclusion",
                 "Subtract", "Divide", "Hue", "Saturation", "Color", "Luminosity",
                 "Multiply", "Screen", "Overlay", "Soft Light", "Hard Light"]
        cw, chh, gx, gy, x0, y0 = 218, 82, 14, 14, 65, 110
        for i, name in enumerate(names):
            r, c = divmod(i, 5)
            box = (x0 + c * (cw + gx), y0 + r * (chh + gy),
                   x0 + c * (cw + gx) + cw, y0 + r * (chh + gy) + chh)
            on = name in lit
            panel_box(dr, box, fill=PANEL if on else BG,
                      edge=GOLD if name == "Darken" else (EDGE if on else (40, 40, 48)),
                      width=3 if name == "Darken" else 2)
            text_a(im, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), name,
                   _fit_font(True, 24, name, cw - 18),
                   FG if on else (90, 90, 96), 1.0, anchor="mm")
        text_a(im, (W / 2, 668), "the 32-bit shelf — most of this atlas is not on it",
               FR(23), MUT, 1.0, anchor="mm")
    else:
        panel_box(dr, (190, 210, 1090, 440))
        text_a(im, (W / 2, 300), "1 − min(1, (1 − Cb) / Cs)", FB(40), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 380), "Next: Color Burn — arithmetic with a cliff in it",
               FB(26), FG, ease_out((t - a[5]) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("DARKEN CLIPS DONE")
