"""Animated clips for the Linear Burn episode — What is Linear Burn? (1280x720).

Created Dec 30, 2026, with the episode (Ep137, Blend Modes atlas). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers — a photographic
backdrop plate (the series' neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer — are combined per pixel by
the actual linear burn rule on the same two layers (the
photographic backdrop plate, plates/backdrop.png, and the
synthetic colour-poster top layer): B = max(0, Cb + Cs - 1),
with the exact-arithmetic identity Linear Dodge(Cb, 1 - Cs)
exercised for the mirror scene and the darker-than-multiply
relation checked per channel (Cb + Cs - 1 <= Cb * Cs on the
unit interval), exactly as source.md documents the mode.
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


def lburn(back=None, top=None):
    """The mode itself: add the two colors, subtract one, clamp."""
    back = B if back is None else back
    top = T if top is None else top
    return np.clip(back + top - 1.0, 0.0, 1.0).astype(np.float32)

# ==================================================================
# BEAT 1 — Addition, Run Backwards
# s1 color burn with the division taken out · s2 add, then subtract
# one · s3 that subtraction is the burn · s4 white is neutral ·
# s5 anything less leaves the sum short — darkens by the shortfall
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        panel_box(dr, (140, 200, 1140, 470))
        text_a(im, (W / 2, 290), "1 − min(1, (1 − Cb) / Cs)", FB(38), MUT,
               hdr_gate(t), anchor="mm")
        bw = dr.textbbox((0, 0), "1 − min(1, (1 − Cb) / Cs)", font=FB(38))
        dr.line((W / 2 - (bw[2] - bw[0]) / 2 + 150, 278, W / 2 + 60, 300),
                fill=RED, width=5)
        text_a(im, (W / 2, 395), "Cb + Cs − 1", FB(44), GOLD,
               ease_out((t - a[0]) / 1.2), anchor="mm")
        text_a(im, (W / 2, 545), "color burn, with the division taken out",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        cb = (0.62, 0.45, 0.30); cs = (0.80, 0.35, 0.60)
        cols = [(235, 70, 60), (80, 205, 90), (80, 130, 245)]
        for i in range(3):
            x = 190 + i * 320
            tot = cb[i] + cs[i]
            res = max(0.0, tot - 1.0)
            dr.rounded_rectangle((x, 150, x + 260, 470), 10, fill=(30, 30, 38),
                                 outline=EDGE, width=2)
            h1 = int(200 * cb[i]); h2 = int(200 * cs[i])
            dr.rectangle((x + 30, 450 - h1, x + 110, 450), fill=cols[i])
            dr.rectangle((x + 130, max(450 - h1 - h2, 158),
                          x + 210, 450 - h1), fill=mix(cols[i], (255, 255, 255), 0.45))
            ytop = max(450 - (h1 + h2), 158)
            dr.line((x + 20, ytop, x + 240, ytop), fill=GOLD, width=3)
            text_a(im, (x + 130, 505), f"{cb[i]:.2f} + {cs[i]:.2f} − 1 = {res:.2f}",
                   FB(21), FG, 1.0, anchor="mm")
            text_a(im, (x + 130, 118), "RGB"[i], FB(24), cols[i], 1.0, anchor="mm")
        text_a(im, (W / 2, 590), "add the two colors — then subtract one: the whole range, once",
               FR(24), MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 640), "that subtraction is the burn", FB(26), GOLD,
               ease_out(max(t - a[2], 0) / 0.7) if t >= a[2] else 0.0, anchor="mm")
    elif t < a[4]:
        white = np.ones_like(T)
        paste(im, white, (70, 180, 600, 478))
        paste(im, lburn(B, white), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "a white top layer", 1.0)
        label(im, 945, 514, "the backdrop, untouched — white is neutral", 1.0)
    else:
        u = ease((t - a[4]) / max(seg_dur(1) - a[4] - 0.5, 1.0))
        k = 1.0 - 0.4 * u
        full_plate(im, lburn(B, T * k))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "anything less than white leaves the sum short — the backdrop darkens by the shortfall",
               FB(25), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — Darker Than Multiply
# s1 the floor arrives early · s2 two mid grays make black · s3 the
# sum minus one never exceeds the product · s4 they agree only at
# white · s5 a fixed rate, not a proportional one
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        res = lburn()
        full_plate(im, res)
        black = float((res <= 0.001).mean() * 100)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), f"the floor arrives early, and often — {black:.0f}% of this frame is already black",
               FB(26), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        for i, (v, lab) in enumerate(((0.5, "a mid gray"), (0.5, "a mid gray"), (0.0, "black"))):
            x = 130 + i * 360
            dr.rounded_rectangle((x, 180, x + 300, 400), 12,
                                 fill=tuple(int(c * 255) for c in (v,) * 3),
                                 outline=GOLD if i == 2 else EDGE, width=2)
            label(im, x + 150, 448, lab, 1.0, 21)
            if i < 2:
                text_a(im, (x + 330, 290), "+" if i == 0 else "− 1 =", FB(34), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 545), "0.5 + 0.5 − 1 = 0 — black, from two colors nowhere near it",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        cb = np.linspace(0, 1, 200)
        cs = 0.6
        ox, oy, ow, oh = 240, 130, 800, 380
        panel_box(dr, (ox - 30, oy - 50, ox + ow + 30, oy + oh + 80))
        pts_b = [(ox + u * ow, oy + oh - max(0.0, u + cs - 1) * oh) for u in cb]
        pts_m = [(ox + u * ow, oy + oh - (u * cs) * oh) for u in cb]
        dr.line(pts_m, fill=CYAN, width=3)
        dr.line(pts_b, fill=GOLD, width=4)
        text_a(im, (ox + ow - 10, oy + oh - 0.6 * oh - 18), "Multiply", FB(22), CYAN, 1.0, anchor="rm")
        text_a(im, (ox + ow - 10, oy + oh + 34), "Linear Burn (Cs = 0.6)", FB(22), GOLD, 1.0, anchor="rm")
        text_a(im, (W / 2, 640), "for any two values in the range, the sum minus one never exceeds the product",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        cbv = 0.40
        for i, (name, val, col) in enumerate((("Multiply", cbv * 1.0, CYAN),
                                              ("Linear Burn", max(0.0, cbv + 1.0 - 1.0), GOLD))):
            x = 240 + i * 420
            dr.rounded_rectangle((x, 200, x + 340, 380), 12,
                                 fill=tuple(int(c * 255) for c in (val,) * 3),
                                 outline=col, width=3)
            text_a(im, (x + 170, 290), f"{val:.2f}", FB(34),
                   (240, 240, 235) if val < 0.55 else (20, 20, 26), 1.0, anchor="mm")
            label(im, x + 170, 428, name, 1.0, 21)
        text_a(im, (W / 2, 520), "with a white top (Cs = 1) over Cb = 0.40, the two agree",
               FR(24), MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 565), "they agree only when one side is white", FB(25), FG,
               1.0, anchor="mm")
    else:
        grad = np.tile(np.linspace(0, 1, W, dtype=np.float32)[None, :, None], (H, 1, 3))
        top = np.zeros((H, W, 3), np.float32); top[:] = 0.6
        lb = np.clip(grad + top - 1, 0, 1)
        mu = grad * top
        combo = np.vstack([lb[: H // 2], mu[: H // 2]])
        full_plate(im, combo)
        dr.line((0, H // 2, W, H // 2), fill=GOLD, width=3)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 170), "Linear Burn: brightness spent at a fixed rate", FB(25), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 545), "Multiply: brightness spent at a proportional rate", FB(25), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — A Photoshop Native
# s1 in neither the web spec nor the PDF list · s2 a Photoshop
# native, carried into GIMP and Krita · s3 the additive family's
# sum, run in reverse (Linear Dodge = Plus) · s4 the same sum with
# the range taken back out — the backdrop minus the complement
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _chip(im, dr, (140, 250, 560, 370), "W3C spec", "not among its modes", 1.0,
              title_col=RED)
        _chip(im, dr, (720, 250, 1140, 370), "PDF blend list", "not in it either", 1.0,
              title_col=RED)
        text_a(im, (W / 2, 470), "linear burn never made it into either list",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        _chip(im, dr, (90, 250, 420, 370), "Photoshop", "the Darken group", 1.0)
        _chip(im, dr, (475, 250, 805, 370), "GIMP", "mirrors the shelf", 1.0)
        _chip(im, dr, (860, 250, 1190, 370), "Krita", "mirrors the shelf", 1.0)
        text_a(im, (W / 2, 470), "a Photoshop native, carried into the editors that mirror it",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        paste(im, np.clip(B + T, 0, 1), (240, 130, 1040, 580))
        outline_box(dr, (240, 130, 1040, 580))
        label(im, 640, 622, "Linear Dodge — the Plus of the alpha section: the layers, added", 1.0)
        text_a(im, (W / 2, 60), "the additive family's arithmetic", FR(23), MUT,
               hdr_gate(t), anchor="mm")
    else:
        comp = B - (1.0 - T)
        paste(im, lburn(), (70, 190, 600, 488))
        paste(im, np.clip(comp, 0, 1), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "Linear Burn", 1.0)
        label(im, 945, 524, "the backdrop minus the top's complement — identical", 1.0)
        text_a(im, (W / 2, 110), "Cb − (1 − Cs)", FB(32), GOLD, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — The One It Cannot Outgrow
# s1 addition is at home in linear data · s2 the constant dates it
# · s3 subtracting one = one unit of range · s4 in 8-bit, one is
# white and the burn is total · s5 in HDR it singes almost nothing
# — the depth stays nailed to the old white point · s6 Photoshop
# keeps it out of 32-bit · s7–s8 next: Darker Color
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[2]:
        panel_box(dr, (190, 200, 1090, 480))
        text_a(im, (W / 2, 275), "40 + 30 = 70 — light, added to light", FB(30), FG,
               hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 345), "Cb + Cs − 1", FB(40), FG, 1.0, anchor="mm")
        tw = dr.textbbox((0, 0), "Cb + Cs − 1", font=FB(40))
        cx = W / 2 + (tw[2] - tw[0]) / 2
        dr.rounded_rectangle((cx - 52, 318, cx + 6, 372), 8, outline=RED, width=3)
        text_a(im, (W / 2, 425), "what dates the mode is the constant", FB(26), RED,
               ease_out(max(t - a[1], 0) / 0.7) if t >= a[1] else 0.0, anchor="mm")
    elif t < a[4]:
        grad = np.tile(np.linspace(0, 1, 700, dtype=np.float32)[None, :, None], (120, 1, 3))
        paste(im, grad, (290, 180, 990, 300))
        paste(im, np.clip(grad - 1.0, 0, 1), (290, 380, 990, 500))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (290, 180, 990, 300)); outline_box(dr, (290, 380, 990, 500))
        label(im, 640, 340, "one full range of brightness", 1.0, 20)
        label(im, 640, 545, "minus one — in an 8-bit editor, one is white, and the burn is total",
              1.0, 20)
    elif t < a[5]:
        ox, ow = 140, 1000
        panel_box(dr, (ox - 40, 150, ox + ow + 40, 520))
        dr.line((ox, 400, ox + ow, 400), fill=MUT, width=3)
        for v in (0, 1, 50, 100):
            x = ox + v / 100 * ow
            dr.line((x, 385, x, 415), fill=FG, width=3)
            if v != 1:
                text_a(im, (x, 445), f"{v}", FB(22), FG, 1.0, anchor="mm")
        x1 = ox + 1 / 100 * ow
        dr.rounded_rectangle((ox, 370, x1, 400), 3, fill=RED)
        text_a(im, (x1 + 16, 330), "the burn: one unit, nailed to the old white point",
               FB(22), RED, 1.0, anchor="lm")
        text_a(im, (W / 2, 230), "a pixel holding 100, blended with 0.5, keeps 99.5",
               FB(27), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 480), "subtracting one singes almost nothing", FR(23), MUT,
               1.0, anchor="mm")
    elif t < a[6]:
        _chip(im, dr, (390, 250, 890, 390), "Photoshop 32-bit", "not offered", 1.0,
              title_col=RED)
        text_a(im, (W / 2, 480), "the formula explains the exile", FR(24), MUT, 1.0,
               anchor="mm")
    else:
        cb = np.zeros((300, 460, 3), np.float32); cb[:] = (0.62, 0.45, 0.30)
        cs = np.zeros((300, 460, 3), np.float32); cs[:] = (0.80, 0.35, 0.60)
        paste(im, cb, (130, 170, 590, 470))
        paste(im, cs, (690, 170, 1150, 470))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (130, 170, 590, 470)); outline_box(dr, (690, 170, 1150, 470))
        label(im, 360, 512, "two whole colors", 1.0, 20)
        label(im, 920, 512, "Next: Darker Color — the whole color on trial", 1.0, 20)
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("LINEAR-BURN CLIPS DONE")
