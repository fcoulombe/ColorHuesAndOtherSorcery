"""Animated clips for the Darker Color episode — What is Darker Color? (1280x720).

Created Dec 30, 2026, with the episode (Ep138, Blend Modes atlas). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers — a photographic
backdrop plate (the series' neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer — are combined per pixel by
Adobe's darker color rule on the same two layers (the
photographic backdrop plate, plates/backdrop.png, and the
synthetic colour-poster top layer): each colour is weighed WHOLE
by the plain total of its three channels, and the lower-total
colour is kept entire — never the Lum() weighted helper, exactly
as source.md documents the mode and its withheld claims.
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


def dcol(back=None, top=None):
    """The mode itself: the lower-TOTAL color wins, kept entire."""
    back = B if back is None else back
    top = T if top is None else top
    mask = (top.sum(axis=-1) < back.sum(axis=-1))[..., None]
    return np.where(mask, top, back).astype(np.float32)

def _stack(im, dr, x, y, col, total_lab=True, w=300, seg_h=30, total_col=GOLD):
    """A color drawn as its three stacked channel segments: the
    total made visible."""
    cols = [(235, 70, 60), (80, 205, 90), (80, 130, 245)]
    yy = y
    for i in range(3):
        ww = int(w * col[i])
        dr.rounded_rectangle((x, yy, x + ww, yy + seg_h), 5, fill=cols[i])
        text_a(im, (x + w + 16, yy + seg_h / 2), f"{col[i]:.2f}", FR(19), MUT,
               1.0, anchor="lm")
        yy += seg_h + 8
    if total_lab:
        text_a(im, (x, yy + 8), f"total {sum(col):.2f}", FB(22), total_col, 1.0, anchor="lm")
    return yy

BLUE = (0.05, 0.05, 0.90)   # total 1.00 — the audited worked example
GRAY = (0.45, 0.40, 0.35)   # total 1.20

# ==================================================================
# BEAT 1 — The Whole Color on Trial
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    red = (0.85, 0.15, 0.15); cyn = (0.15, 0.85, 0.85)
    if t < a[1]:
        for i, (col, lab) in enumerate(((red, "a warm red"), (cyn, "a cool cyan"),
                                        (tuple(min(red[j], cyn[j]) for j in range(3)),
                                         "darken's verdict: an invented gray"))):
            x = 90 + i * 390
            dr.rounded_rectangle((x, 200, x + 320, 400), 12,
                                 fill=tuple(int(v * 255) for v in col), outline=EDGE, width=2)
            label(im, x + 160, 448, lab, 1.0, 19)
        text_a(im, (W / 2, 545), "three episodes ago: judged one channel at a time",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[3]:
        winner = red if sum(red) < sum(cyn) else cyn
        for i, (col, lab) in enumerate(((red, f"red — total {sum(red):.2f}"),
                                        (cyn, f"cyan — total {sum(cyn):.2f}"),
                                        (winner, "darker color: the red, kept whole"))):
            x = 90 + i * 390
            dr.rounded_rectangle((x, 200, x + 320, 400), 12,
                                 fill=tuple(int(v * 255) for v in col),
                                 outline=GOLD if i == 2 else EDGE, width=2)
            label(im, x + 160, 448, lab, 1.0, 19)
        text_a(im, (W / 2, 545), "the same instinct, the opposite discipline",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        _stack(im, dr, 180, 190, BLUE)
        _stack(im, dr, 760, 190, GRAY)
        label(im, 330, 150, "the backdrop", 1.0, 20)
        label(im, 910, 150, "the top layer", 1.0, 20)
        text_a(im, (W / 2, 545), "each color weighed whole — one number per color",
               FR(24), MUT, 1.0, anchor="mm")
    else:
        paste(im, dcol(), (240, 130, 1040, 580))
        outline_box(dr, (240, 130, 1040, 580))
        label(im, 640, 622, "never a mixture, never a new color — one of the two, kept intact", 1.0)
    return im

# ==================================================================
# BEAT 2 — One Total, One Winner
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        panel_box(dr, (120, 200, 1160, 470))
        text_a(im, (W / 2, 290), "“Compares the total of all channel values for the blend",
               FB(27), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 335), "and base color and displays the lower value color.”",
               FB(27), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 395), "— Adobe, on Darker Color", FR(22), MUT, 1.0, anchor="mm")
    elif t < a[2]:
        for i, (col, lab) in enumerate(((BLUE, "total 1.00 — takes the pixel"),
                                        (GRAY, "total 1.20"))):
            x = 240 + i * 420
            dr.rounded_rectangle((x, 200, x + 340, 380), 12,
                                 fill=tuple(int(v * 255) for v in col),
                                 outline=GOLD if i == 0 else EDGE, width=3 if i == 0 else 2)
            label(im, x + 170, 428, lab, 1.0, 21)
    elif t < a[3]:
        dr.rounded_rectangle((130, 130, 470, 330), 12,
                             fill=tuple(int(v * 255) for v in BLUE), outline=EDGE, width=2)
        dr.rounded_rectangle((810, 130, 1150, 330), 12,
                             fill=tuple(int(v * 255) for v in GRAY), outline=EDGE, width=2)
        _stack(im, dr, 160, 390, BLUE)
        _stack(im, dr, 840, 390, GRAY, total_col=MUT)
        label(im, 300, 100, "a deep blue", 1.0, 20)
        label(im, 980, 100, "a warm gray", 1.0, 20)
    elif t < a[4]:
        dr.rounded_rectangle((240, 150, 500, 330), 10,
                             fill=tuple(int(v * 255) for v in (0.35,)), outline=EDGE, width=2)
        dr.rounded_rectangle((780, 150, 1040, 330), 10,
                             fill=tuple(int(v * 255) for v in (0.90,)), outline=GOLD, width=3)
        label(im, 370, 372, "the gray's blue: 0.35", 1.0, 20)
        label(im, 910, 372, "the winner's blue: 0.90", 1.0, 20)
        text_a(im, (W / 2, 480), "the winner keeps all three channels — it can win while brighter in one",
               FR(24), MUT, 1.0, anchor="mm")
    else:
        full_plate(im, dcol())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "darker is a property of the whole color — never of any single channel",
               FB(26), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — Darker in Total, Brighter in Part
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        for i, (v, lab) in enumerate(((1.0, "white — total 3, the maximum"),
                                      (0.0, "black — total 0, the minimum"))):
            x = 240 + i * 420
            dr.rounded_rectangle((x, 200, x + 340, 380), 12,
                                 fill=tuple(int(c * 255) for c in (v,) * 3), outline=EDGE, width=2)
            label(im, x + 170, 428, lab, 1.0, 20)
        text_a(im, (W / 2, 520), "the neutral color survives the change of discipline",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        white = np.ones_like(T); black = np.zeros_like(T)
        paste(im, dcol(B, white), (70, 180, 600, 478))
        paste(im, dcol(B, black), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "white on top: nothing changes", 1.0)
        label(im, 945, 514, "black on top: wins everywhere", 1.0)
    elif t < a[4]:
        paste(im, np.minimum(B, T), (70, 190, 600, 488))
        paste(im, dcol(), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "Darken: hues can shift", 1.0)
        label(im, 945, 524, "Darker Color: whole colors, transplanted", 1.0)
        text_a(im, (W / 2, 590), "the darkest version of a subject, its relationships untouched",
               FR(23), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        _chip(im, dr, (390, 260, 890, 400), "Photoshop", "directly under Darken", 1.0)
        text_a(im, (W / 2, 480), "the strict sibling", FR(24), MUT, 1.0, anchor="mm")
    else:
        _chip(im, dr, (390, 260, 890, 400), "CSS", "not carried at all", 1.0, title_col=RED)
        text_a(im, (W / 2, 480), "the web's blend list does not carry it", FR(24), MUT,
               1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — A Verdict the Working Space Can Flip
# The audited example (source.md): A = (0.30, 0.30, 0.30), linear
# total 0.90; B = (0.95, 0.02, 0.02), linear total 0.99. Under a
# square-root encoding A totals 1.643 and B totals 1.257 — the
# winner flips. Both verdicts are computed, not asserted.
# ==================================================================
COLA = (0.30, 0.30, 0.30)
COLB = (0.95, 0.02, 0.02)

def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        for i, col in enumerate((COLA, COLB)):
            x = 240 + i * 420
            dr.rounded_rectangle((x, 200, x + 340, 380), 12,
                                 fill=tuple(int(v * 255) for v in col), outline=EDGE, width=2)
            label(im, x + 170, 428, "color A" if i == 0 else "color B", 1.0, 21)
        text_a(im, (W / 2, 290), "?", FB(64), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 520), "the cost of judging wholes: the verdict depends on where you stand",
               FR(24), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        for i, (lab, vals) in enumerate((("encoded", (0.30, 0.70)), ("linear (²·²)", (0.09, 0.49)))):
            x = 200 + i * 480
            win = 0 if vals[0] < vals[1] else 1
            for j, v in enumerate(vals):
                y = 220 + j * 120
                dr.rounded_rectangle((x, y, x + 400, y + 70), 8, fill=(30, 30, 38),
                                     outline=EDGE, width=2)
                dr.rounded_rectangle((x, y, x + int(400 * v), y + 70), 8,
                                     fill=(90, 200, 230) if j == 0 else (230, 190, 90))
                if j == win:
                    dr.rounded_rectangle((x - 4, y - 4, x + 404, y + 74), 10,
                                         outline=GOLD, width=3)
                text_a(im, (x + 416, y + 35), f"{v:.2f}", FR(20), MUT, 1.0, anchor="lm")
            label(im, x + 200, 500, lab, 1.0, 20)
        text_a(im, (W / 2, 580), "a minimum survives any encoding — the same channel wins in both",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        enc_a = tuple(v ** 0.5 for v in COLA); enc_b = tuple(v ** 0.5 for v in COLB)
        rows = [("in linear light", COLA, COLB, "A wins — 0.90 < 0.99"),
                ("encoded (√)", enc_a, enc_b, "B wins — 1.26 < 1.64")]
        for r, (lab, ca, cb_, verdict) in enumerate(rows):
            y = 170 + r * 200
            _stack(im, dr, 150, y, ca, total_lab=False, w=240, seg_h=22)
            _stack(im, dr, 700, y, cb_, total_lab=False, w=240, seg_h=22)
            text_a(im, (150, y + 92), f"total {sum(ca):.2f}", FB(20),
                   GOLD if sum(ca) < sum(cb_) else MUT, 1.0, anchor="lm")
            text_a(im, (700, y + 92), f"total {sum(cb_):.2f}", FB(20),
                   GOLD if sum(cb_) < sum(ca) else MUT, 1.0, anchor="lm")
            text_a(im, (150, y - 34), lab, FB(20), FG, 1.0, anchor="lm")
            text_a(im, (W / 2, y + 140), verdict, FB(22), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 620), "encode the two colors, and their sums can trade places",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        enc_a = tuple(v ** 0.5 for v in COLA); enc_b = tuple(v ** 0.5 for v in COLB)
        win_lin = COLA if sum(COLA) < sum(COLB) else COLB
        win_enc = enc_a if sum(enc_a) < sum(enc_b) else enc_b
        for i, (win, lab) in enumerate(((win_lin, "in a linear pipeline: A"),
                                        (win_enc, "in an encoded editor: B"))):
            x = 240 + i * 420
            dr.rounded_rectangle((x, 200, x + 340, 380), 12,
                                 fill=tuple(int(v * 255) for v in win), outline=GOLD, width=2)
            label(im, x + 170, 428, lab, 1.0, 20)
        text_a(im, (W / 2, 520), "the very same two colors — opposite winners",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[6]:
        hdr = dcol(B * 12.0, T * 12.0)
        disp = hdr / (1.0 + hdr)
        full_plate(im, disp)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "HDR range does not break it — the space it is computed in decides it",
               FB(26), FG, 1.0, anchor="mm")
    else:
        paste(im, B, (70, 190, 600, 488))
        paste(im, T, (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "the same verdicts, run toward the light", 1.0)
        label(im, 945, 524, "Next: Lighten", 1.0)
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("DARKER-COLOR CLIPS DONE")
