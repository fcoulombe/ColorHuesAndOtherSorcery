"""Animated clips for the Pin Light episode — What is Pin Light? (1280x720).

Created Dec 30, 2026, with the episode (Ep144, Blend Modes atlas).
Four beats rendered at FULL segment length (no looping in the
build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers — a photographic
backdrop plate (the series' neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer — are combined per pixel by
the actual pin-light rule on the same two layers: per channel,
min(Cb, 2Cs) below the seam (Darken fed the doubled source) and
max(Cb, 2(Cs - 0.5)) above it (Lighten fed the doubled excess).
Every demo computes it for real, including the HDR scene, where
the backdrop is scaled out of range to show the doubled candidates
still stopping at one.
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


def darken(back=None, top=None):
    """Darken (Ep135): per channel, min(Cb, Cs)."""
    back = B if back is None else back
    top = T if top is None else top
    return np.minimum(back, top).astype(np.float32)

def lighten(back=None, top=None):
    """Lighten (Ep139): per channel, max(Cb, Cs)."""
    back = B if back is None else back
    top = T if top is None else top
    return np.maximum(back, top).astype(np.float32)

def pin(back=None, top=None):
    """The mode itself: per channel, Darken fed the doubled source
    below the seam; Lighten fed the doubled excess above it —
    min(Cb, 2Cs) for Cs < 0.5, max(Cb, 2(Cs - 0.5)) above. At
    Cs == 0.5 both halves return Cb, so the seam is continuous."""
    back = B if back is None else back
    top = T if top is None else top
    lo = np.minimum(back, 2.0 * top)
    hi = np.maximum(back, 2.0 * (top - 0.5))
    return np.where(top < 0.5, lo, hi).astype(np.float32)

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

def _decision_map(top):
    lum = top.mean(axis=-1)
    disp = np.zeros((*lum.shape, 3), np.float32)
    disp[lum < 0.5] = (0.55, 0.16, 0.10)
    disp[lum >= 0.5] = (0.15, 0.45, 0.65)
    return disp

# ==================================================================
# BEAT 1 — The Parents Swap at the Seam
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _weld_bar(im, dr, 300, "DARKEN", "LIGHTEN")
        text_a(im, (W / 2, 500), "the weld that swaps parents entirely — darken below, lighten above",
               FB(27), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        paste(im, pin(), (70, 190, 600, 488))
        paste(im, _decision_map(T), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "pin light, computed", 1.0)
        label(im, 945, 524, "who decides: darken below, lighten above", 1.0)
        text_a(im, (W / 2, 590), "Darken(Cb, 2Cs) below   ·   Lighten(Cb, 2(Cs − 0.5)) above",
               FR(23), MUT, 1.0, anchor="mm")
    else:
        gray = np.full_like(T, 0.5)
        paste(im, gray, (70, 180, 600, 478))
        paste(im, pin(B, gray), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "a top color of exactly fifty percent gray", 1.0)
        label(im, 945, 514, "the backdrop, untouched", 1.0)
        text_a(im, (W / 2, 590), "Darken(Cb, 1) = Cb   ·   Lighten(Cb, 0) = Cb",
               FR(23), MUT, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — Min Below, Max Above
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        panel_box(dr, (190, 230, 1090, 430))
        text_a(im, (W / 2, 305), "below the seam", FB(26), MUT, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 365), "result = min(Cb, 2Cs)", FB(40), GOLD,
               hdr_gate(t), anchor="mm")
    elif t < a[2]:
        panel_box(dr, (190, 230, 1090, 430))
        text_a(im, (W / 2, 305), "above the seam", FB(26), MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 365), "result = max(Cb, 2Cs − 1)", FB(40), GOLD,
               1.0, anchor="mm")
    elif t < a[3]:
        black = np.zeros_like(T); white = np.ones_like(T)
        paste(im, pin(B, black), (70, 180, 600, 478))
        paste(im, pin(B, white), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "Cs = 0: every channel to black", 1.0, 19)
        label(im, 945, 514, "Cs = 1: every channel to white", 1.0, 19)
        text_a(im, (W / 2, 590), "min(Cb, 0) = 0   ·   max(Cb, 1) = 1",
               FR(23), MUT, 1.0, anchor="mm")
    else:
        cb = (0.70, 0.30, 0.50); cs = (0.30, 0.70, 0.50)
        res = tuple(float(v) for v in pin(np.array([[cb]], np.float32),
                                          np.array([[cs]], np.float32))[0, 0])
        rows = [("R", cb[0], cs[0], res[0], "darkens — min(0.70, 0.60)"),
                ("G", cb[1], cs[1], res[1], "lightens — max(0.30, 0.40)"),
                ("B", cb[2], cs[2], res[2], "on the seam — untouched")]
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
        text_a(im, (W / 2, 660), "one pixel: a channel darkens while another lightens — hues split",
               FR(23), MUT, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — It Selects, It Never Blends
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        full_plate(im, pin())
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "every channel: the backdrop itself, or the doubled top color",
               FB(26), FG, 1.0, anchor="mm")
    elif t < a[2]:
        lo = np.full_like(T, 0.25)
        full_plate(im, pin(B, lo))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "below the seam: nothing brightens — shadows deepen or stay",
               FB(26), FG, 1.0, anchor="mm")
    elif t < a[3]:
        hi = np.full_like(T, 0.75)
        full_plate(im, pin(B, hi))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "above the seam: nothing darkens — highlights lift or stay",
               FB(26), FG, 1.0, anchor="mm")
    else:
        doubled = np.where(T < 0.5, 2.0 * T, 2.0 * T - 1.0)
        res = pin()
        picked = ((np.abs(res - doubled) < 1e-6)
                  & (np.abs(doubled - B) > 1e-6)).any(axis=2)
        disp = B * 0.45
        disp[picked] = (1.0, 0.78, 0.30)
        full_plate(im, disp)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "in gold: where the doubled source wins — the choice flips, tones jump",
               FB(25), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — A Photoshop Native
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _chip(im, dr, (140, 250, 560, 370), "CSS", "not in the spec", 1.0, title_col=RED)
        _chip(im, dr, (720, 250, 1140, 370), "PDF", "not in the blend list", 1.0, title_col=RED)
        text_a(im, (W / 2, 470), "never made it into the web's specification, or PDF",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[2]:
        _chip(im, dr, (240, 230, 1040, 390), "Photoshop", "the contrast group", 1.0)
        text_a(im, (W / 2, 480), "filed with Vivid Light · Linear Light · Hard Mix",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        hdr_back = B * 12.0
        res_hdr = pin(hdr_back, T)
        disp = (res_hdr / 12.0) / (1.0 + res_hdr / 12.0) * 2
        paste(im, pin(), (70, 180, 600, 478))
        paste(im, np.clip(disp, 0, 1), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "in 0–1: a balanced choice", 1.0, 19)
        label(im, 945, 514, "in HDR (×12): lighten cannot lift, darken only crushes", 1.0, 17)
    elif t < a[4]:
        _chip(im, dr, (240, 230, 1040, 390), "Photoshop 32-bit", "not offered", 1.0,
              title_col=RED)
        text_a(im, (W / 2, 480), "kept out of the thirty-two-bit mode",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        panel_box(dr, (190, 230, 1090, 430))
        text_a(im, (W / 2, 310), "Darken below gray · Lighten above gray", FB(32), GOLD,
               1.0, anchor="mm")
        text_a(im, (W / 2, 372), "the parents swap at the seam", FB(25), FG,
               1.0, anchor="mm")
    else:
        panel_box(dr, (190, 210, 1090, 440))
        text_a(im, (W / 2, 300), "every channel forced to black or white", FB(32), FG,
               1.0, anchor="mm")
        text_a(im, (W / 2, 380), "Next: Hard Mix",
               FB(28), GOLD, ease_out((t - a[5]) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("PIN-LIGHT CLIPS DONE")
