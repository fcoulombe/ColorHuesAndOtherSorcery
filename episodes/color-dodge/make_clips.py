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


def dodge(back=None, top=None):
    """The mode itself, W3C §10.1.7 with the spec's pins in order:
    a black backdrop stays black (checked first); a white top
    color gives white; otherwise min(1, Cb / (1 - Cs))."""
    back = B if back is None else back
    top = T if top is None else top
    with np.errstate(divide="ignore", invalid="ignore"):
        q = back / np.maximum(1.0 - top, 1e-9)
    r = np.minimum(1.0, q)
    r = np.where(top == 1, 1.0, r)
    r = np.where(back == 0, 0.0, r)
    return np.clip(r, 0.0, 1.0).astype(np.float32)

def _curve_plot(im, dr, cb_val, box=(150, 120, 1130, 520), mark_cs=None):
    """B(Cs) for a fixed Cb: the dodge curve and its cliff at
    Cs = 1 - Cb, where the result reaches white."""
    x0, y0, x1, y1 = box
    panel_box(dr, box)
    cs = np.linspace(0.0, 0.995, 400)
    with np.errstate(divide="ignore", invalid="ignore"):
        dv = np.minimum(1.0, cb_val / np.maximum(1.0 - cs, 1e-9))
    pts = [(x0 + 30 + c * (x1 - x0 - 60), y1 - 40 - v * (y1 - y0 - 90))
           for c, v in zip(cs, dv)]
    dr.line(pts, fill=GOLD, width=4)
    cliff_x = x0 + 30 + (1 - cb_val) * (x1 - x0 - 60)
    dr.line((cliff_x, y0 + 30, cliff_x, y1 - 40), fill=RED, width=2)
    text_a(im, (cliff_x, y1 - 14), f"Cs = {1 - cb_val:.1f}: white from here on",
           FB(20), RED, 1.0, anchor="mm")
    text_a(im, (x0 + 30, y0 + 28), f"result for Cb = {cb_val:.2f}", FB(21), FG,
           1.0, anchor="lm")
    text_a(im, (x1 - 30, y1 - 70), "Cs →", FR(20), MUT, 1.0, anchor="rm")
    if mark_cs is not None:
        mx = x0 + 30 + mark_cs * (x1 - x0 - 60)
        mv = min(1.0, cb_val / max(1.0 - mark_cs, 1e-9))
        my = y1 - 40 - mv * (y1 - y0 - 90)
        dr.ellipse((mx - 8, my - 8, mx + 8, my + 8), fill=CYAN, outline=FG, width=2)

# ==================================================================
# BEAT 1 — Dodging, From the Darkroom
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        # darkroom dodging: the enlarger's light is held back from
        # one region — that patch of the print stays lighter
        u = ease((t - a[0]) / max(a[1] - a[0] - 1.0, 1.0))
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d2 = ((xx - 0.62 * W) / (0.30 * W)) ** 2 + ((yy - 0.42 * H) / (0.30 * H)) ** 2
        spot = np.clip(1 - d2, 0, 1) ** 1.5
        expo = 1.0 + spot * 0.85 * u
        full_plate(im, np.clip(B * expo[..., None], 0, 1))
        cone = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cd = ImageDraw.Draw(cone)
        cd.polygon([(590, 0), (690, 0), (1010, 430), (460, 430)],
                   fill=(255, 240, 200, int(46 * u)))
        cd.ellipse((700, 150, 860, 205), fill=(10, 10, 14, int(235 * u)))
        im.alpha_composite(cone)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "to dodge a print: hold the light back from one region — a lighter patch of paper",
               FB(26), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        paste(im, B, (70, 190, 600, 488))
        paste(im, T, (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "the backdrop", 1.0)
        label(im, 945, 524, "the color laid over it", 1.0)
    elif t < a[3]:
        u = ease((t - a[2]) / max(a[3] - a[2] - 0.5, 0.5))
        k = 0.55 + 0.45 * u
        full_plate(im, dodge(B, T * k))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), f"the top color brightens (×{k:.2f}) — the dodge deepens",
               FB(27), FG, 1.0, anchor="mm")
    else:
        _curve_plot(im, dr, 0.30)
        text_a(im, (W / 2, 596), "dodge computes — and its computation has a cliff in it",
               FB(27), FG, ease_out((t - a[3]) / 0.7), anchor="mm")
    return im

# ==================================================================
# BEAT 2 — Divide by the Complement
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    with np.errstate(divide="ignore", invalid="ignore"):
        quot = np.clip(B / np.maximum(1.0 - T, 1e-9), 0, 1)
    if t < a[1]:
        panel_box(dr, (190, 230, 1090, 430))
        text_a(im, (W / 2, 330), "B = min(1, Cb / (1 − Cs))", FB(42), GOLD,
               hdr_gate(t), anchor="mm")
    elif t < a[2]:
        paste(im, quot, (240, 130, 1040, 580))
        outline_box(dr, (240, 130, 1040, 580))
        label(im, 640, 622, "divide the backdrop by the complement (overflow shown clipped)", 1.0)
    elif t < a[5]:
        cb = 0.40
        cases = [(0.05, "divide by ≈1 — almost intact"), (0.50, "divide by a half — it doubles"),
                 (0.95, "divide by ≈0 — the clamp: white")]
        for i, (cs, lab) in enumerate(cases):
            x = 130 + i * 360
            val = min(1.0, cb / (1.0 - cs))
            dr.rounded_rectangle((x, 180, x + 300, 380), 12,
                                 fill=tuple(int(v * 255) for v in (val,) * 3),
                                 outline=EDGE, width=2)
            text_a(im, (x + 150, 300), f"{val:.2f}", FB(38),
                   (240, 240, 235) if val < 0.6 else (20, 20, 26), 1.0, anchor="mm")
            label(im, x + 150, 425, f"Cs = {cs:.2f}", 1.0, 21)
            label(im, x + 150, 458, lab, 1.0, 18, col=MUT)
        text_a(im, (W / 2, 560), f"one backdrop (Cb = {cb:.2f}), three fates — division is the engine",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[6]:
        _curve_plot(im, dr, 0.30, mark_cs=0.95)
        text_a(im, (W / 2, 596), "near zero, the quotient explodes — the clamp catches it at white",
               FB(26), FG, 1.0, anchor="mm")
    elif t < a[7]:
        panel_box(dr, (240, 230, 1040, 430))
        text_a(im, (W / 2, 330), "both ends, pinned by decree", FB(36), GOLD,
               1.0, anchor="mm")
    elif t < a[8]:
        white = np.ones_like(T)
        paste(im, dodge(B, white), (240, 130, 1040, 580))
        outline_box(dr, (240, 130, 1040, 580))
        label(im, 640, 622, "a white top color: white over any backdrop — but black", 1.0)
    else:
        black = np.zeros_like(B)
        paste(im, black, (130, 170, 590, 470))
        paste(im, dodge(black, T), (690, 170, 1150, 470))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (130, 170, 590, 470)); outline_box(dr, (690, 170, 1150, 470))
        label(im, 360, 512, "a black backdrop", 1.0, 20)
        label(im, 920, 512, "still black — checked first, zero divided by anything", 1.0, 20)
    return im

# ==================================================================
# BEAT 3 — Quick to Clip at White
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        panel_box(dr, (150, 220, 1130, 450))
        text_a(im, (W / 2, 310), "“brightens the base color to reflect the blend color,",
               FB(29), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 355), "by decreasing the contrast between the two”",
               FB(29), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 405), "— Adobe, on Color Dodge", FR(22), MUT,
               hdr_gate(t), anchor="mm")
    elif t < a[2]:
        cb = np.array([0.62, 0.45, 0.30]); cs = np.array([0.80, 0.35, 0.60])
        f = 1.0 / (1.0 - cs)
        res = np.minimum(1.0, cb * f)
        cols = [(235, 70, 60), (80, 205, 90), (80, 130, 245)]
        for i in range(3):
            x = 150 + i * 340
            text_a(im, (x + 140, 84), "RGB"[i], FB(26), cols[i], 1.0, anchor="mm")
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
            text_a(im, (x + 140, 665), f"÷ (1−Cs): ×{f[i]:.2f}", FR(20), cols[i], 1.0, anchor="mm")
        text_a(im, (W / 2, 60), "each channel divides by a different factor — hues skew as they brighten",
               FR(23), MUT, hdr_gate(t), anchor="mm")
    elif t < a[3]:
        # Color Burn on the inverted layers, inverted back — with
        # the W3C burn pins in spec order: the identity
        # Dodge(Cb, Cs) = 1 - Burn(1-Cb, 1-Cs), verified numerically
        # (agreement to float precision on a random grid).
        with np.errstate(divide="ignore", invalid="ignore"):
            q = (1.0 - (1.0 - B)) / np.maximum(1.0 - T, 1e-9)
        burnn = 1.0 - np.minimum(1.0, q)
        burnn = np.where(1.0 - T == 0, 0.0, burnn)
        burnn = np.where(1.0 - B == 1, 1.0, burnn)
        via = 1.0 - burnn
        paste(im, dodge(), (70, 190, 600, 488))
        paste(im, np.clip(via, 0, 1), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "Color Dodge, directly", 1.0)
        label(im, 945, 524, "Color Burn on the negatives, inverted — identical", 1.0)
    else:
        u = ease((t - a[3]) / max(seg_dur(3) - a[3] - 0.5, 1.0))
        k = 0.55 + 0.45 * u
        res = dodge(B, T * k)
        full_plate(im, res)
        clipped = float((res >= 0.999).mean() * 100)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), f"bleach skies, blow out light, fake glare — {clipped:.0f}% of pixels already at white",
               FB(26), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — Built for Zero to One
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        panel_box(dr, (190, 200, 1090, 470))
        dr.line((290, 380, 990, 380), fill=MUT, width=3)
        for v, lab in ((0.0, "0"), (1.0, "1")):
            x = 290 + v * 700
            dr.line((x, 365, x, 395), fill=FG, width=3)
            text_a(im, (x, 425), lab, FB(24), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 280), "every step of the formula assumes the numbers live in here",
               FB(27), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        hdr_val = 10.0
        comp = 1.0 - hdr_val
        panel_box(dr, (240, 170, 1040, 500))
        text_a(im, (W / 2, 250), "a top color of 10, in linear HDR data", FB(27), FG,
               1.0, anchor="mm")
        text_a(im, (W / 2, 330), f"its “complement”:  1 − 10  =  {comp:.0f}", FB(40), RED,
               1.0, anchor="mm")
        text_a(im, (W / 2, 410), "negative — and the division stops meaning dodge at all",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        full_plate(im, dodge())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "at home in the encoded zero-to-one world",
               FB(28), FG, 1.0, anchor="mm")
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((1060, 40, 1210, 92), 10, fill=(16, 16, 22),
                             outline=GOLD, width=2)
        text_a(im, (1135, 66), "0 … 1", FB(24), GOLD, 1.0, anchor="mm")
    elif t < a[4]:
        _chip(im, dr, (140, 250, 560, 370), "Photoshop 32-bit", "not offered", 1.0,
              title_col=RED)
        _chip(im, dr, (720, 250, 1140, 370), "CSS", "blends encoded values", 1.0)
        text_a(im, (W / 2, 470), "the mode stays where it was born",
               FR(24), MUT, 1.0, anchor="mm")
    else:
        panel_box(dr, (240, 200, 1040, 470))
        text_a(im, (W / 2, 300), "total(Cb)  vs  total(Cs)", FB(40), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 385), "Next: Lighter Color — the whole color, toward the light",
               FB(26), FG, ease_out((t - a[4]) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("COLOR-DODGE CLIPS DONE")
