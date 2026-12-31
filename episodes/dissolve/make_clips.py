"""Animated clips for the Dissolve episode — What is Dissolve? (1280x720).

Created Dec 30, 2026, with the episode (Ep134, Blend Modes atlas
opener). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: two real layers — a photographic
backdrop plate (the series' neon-street plate, plates/backdrop.png)
and a synthetic colour-poster top layer — are combined per pixel by
the actual dissolve rule: a fixed-seed uniform random field U is
compared against the top layer's alpha, and every pixel is taken
WHOLE from one layer or the other (never per channel, never
averaged), exactly as source.md documents the mode. Where the
narration contrasts Normal mode, the normal alpha composite is
computed alongside, from the same two layers.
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
_rng = np.random.default_rng(134134)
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
# BEAT 1 — The Mode That Refuses to Mix
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        full_plate(im, B * 0.82)
        g = hdr_gate(t)
        text_a(im, (W / 2, 268), "The Blend Modes Atlas", FB(64), FG, g, anchor="mm")
        text_a(im, (W / 2, 336), "how a top layer mixes with what sits beneath it",
               FR(27), MUT, g, anchor="mm")
    elif t < a[2]:
        u = ease_out((t - a[1]) / 0.8)
        paste(im, B, (70, 190, 600, 488))
        paste(im, T, (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "the backdrop", u)
        label(im, 945, 524, "the top layer", u)
        arrow(dr, (640, 300), (640, 380), fill=mix(BG, MUT, u))
        text_a(im, (640, 545), "mix", FB(24), FG, u, anchor="mm")
    elif t < a[3]:
        u = ease_out((t - a[2]) / 0.8)
        cw, chh, gx, gy, x0, y0 = 218, 82, 14, 14, 65, 128
        for i, name in enumerate(MODES25):
            r, c = divmod(i, 5)
            box = (x0 + c * (cw + gx), y0 + r * (chh + gy),
                   x0 + c * (cw + gx) + cw, y0 + r * (chh + gy) + chh)
            first = (i == 0)
            panel_box(dr, box, fill=mix(BG, PANEL, u),
                      edge=mix(BG, GOLD if first else EDGE, u), width=3 if first else 2)
            text_a(im, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), name,
                   _fit_font(True, 24, name, cw - 18),
                   GOLD if first else mix(BG, FG, u * 0.85), u, anchor="mm")
        text_a(im, (W / 2, 660), "twenty-five modes — an episode each",
               FR(24), MUT, u, anchor="mm")
    elif t < a[4]:
        u = ease_out((t - a[3]) / 0.8)
        panel_box(dr, (240, 190, 1040, 500), fill=mix(BG, PANEL, u),
                  edge=mix(BG, EDGE, u))
        _chip(im, dr, (300, 265, 520, 355), "Cb", "backdrop", u, CYAN)
        _chip(im, dr, (300, 375, 520, 465), "Cs", "top layer", u, GOLD)
        arrow(dr, (530, 310), (610, 310), fill=mix(BG, MUT, u))
        arrow(dr, (530, 420), (610, 420), fill=mix(BG, MUT, u))
        panel_box(dr, (620, 265, 760, 465), fill=mix(BG, (34, 34, 44), u),
                  edge=mix(BG, EDGE, u))
        text_a(im, (690, 365), "f", FB(64), FG, u, anchor="mm")
        arrow(dr, (770, 365), (850, 365), fill=mix(BG, MUT, u))
        _chip(im, dr, (860, 300, 1010, 430), "one", "number out", u, GREEN)
        text_a(im, (W / 2, 580), "a small function — computed pixel by pixel",
               FR(25), MUT, u, anchor="mm")
    else:
        u = ease((t - a[4]) / 1.2)
        full_plate(im, dissolve(np.ones((H, W), np.float32), 0.5))
        _paste_band(im, u)
        text_a(im, (W / 2, 596), "Dissolve computes nothing. It deals.",
               FB(31), FG, u, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — A Coin Flip for Every Pixel
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        # the coin: a disc flipping between its two faces
        fl = abs(math.cos(t * 2.4))
        cx, cy, r = 640, 330, 150
        heads = (t * 2.4) % (2 * math.pi) < math.pi
        face = (1.0, 0.83, 0.55) if heads else (0.35, 0.78, 1.0)
        dr.ellipse((cx - r * max(fl, 0.06), cy - r, cx + r * max(fl, 0.06), cy + r),
                   fill=tuple(int(c * 255) for c in face), outline=FG, width=3)
        text_a(im, (cx, cy), "Cs" if heads else "Cb", FB(54), (20, 20, 26),
               1.0, anchor="mm")
        text_a(im, (cx, 545), "for every pixel, a weighted coin",
               FB(28), FG, hdr_gate(t), anchor="mm")
        text_a(im, (cx, 585), "heads — the top color · tails — the backdrop",
               FR(22), MUT, hdr_gate(t), anchor="mm")
    elif t < a[3]:
        # macro pixels: cells flip from backdrop to top, one by one,
        # until the odds (55%) are spent — no cell ever shows a mix
        cols, rows, cw, chh, x0, y0 = 26, 13, 44, 40, 68, 92
        frac = 0.55 * ease((t - a[1]) / max(a[3] - a[1] - 1.0, 0.5))
        order = np.argsort(U[::40, ::40].ravel())  # deterministic flip order
        grid_u = U[::40, ::40][:rows, :cols]
        order = np.argsort(grid_u, axis=None)
        on = np.zeros(rows * cols, bool); on[order[:int(frac * rows * cols)]] = True
        on = on.reshape(rows, cols)
        for r in range(rows):
            for c in range(cols):
                px = B[min(int((r + 0.5) * H / rows), H - 1),
                       min(int((c + 0.5) * W / cols), W - 1)] if not on[r, c] else \
                     T[min(int((r + 0.5) * H / rows), H - 1),
                       min(int((c + 0.5) * W / cols), W - 1)]
                col = tuple(int(v * 255) for v in px)
                dr.rectangle((x0 + c * cw, y0 + r * chh, x0 + (c + 1) * cw - 3,
                              y0 + (r + 1) * chh - 3), fill=col)
        text_a(im, (W / 2, 668), "each pixel: one whole color, or the other — never a mix",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        top_c = tuple(int(v * 255) for v in T[200, 900])
        back_c = tuple(int(v * 255) for v in B[200, 900])
        avg_c = tuple(int(v * 255) for v in (T[200, 900] + B[200, 900]) / 2)
        for x, col, lab in ((240, top_c, "the top color"),
                            (880, back_c, "the backdrop")):
            dr.rounded_rectangle((x, 240, x + 160, 400), 12, fill=col, outline=EDGE, width=2)
            label(im, x + 80, 445, lab, 1.0, 20)
        dr.rounded_rectangle((560, 240, 720, 400), 12, fill=avg_c, outline=EDGE, width=2)
        dr.line((575, 255, 705, 385), fill=RED, width=7)
        dr.line((705, 255, 575, 385), fill=RED, width=7)
        label(im, 640, 445, "the average", 1.0, 20)
        text_a(im, (W / 2, 540), "No average is ever taken.",
               FB(30), FG, ease_out((t - a[3]) / 0.7), anchor="mm")
    elif t < a[5]:
        paste(im, T, (70, 180, 600, 478))
        paste(im, dissolve(np.ones((H, W), np.float32), 1.0), (680, 180, 1210, 478))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 180, 600, 478)); outline_box(dr, (680, 180, 1210, 478))
        label(im, 335, 514, "the top layer", 1.0)
        label(im, 945, 514, "dissolve at 100% — identical", 1.0)
    else:
        u0 = a[5]
        op = 1.0 - 0.65 * ease((t - u0) / max(seg_dur(2) - u0 - 1.2, 1.0))
        full_plate(im, dissolve(np.ones((H, W), np.float32), op))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), f"opacity {int(round(op * 100))}% — holes open, each one pure backdrop",
               FB(28), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 3 — Grain Where the Fade Used to Be
# Panel demos at 530x440: the same feathered shapes composited in
# Normal mode (left) and Dissolve (right), from the same inputs.
# ==================================================================
PW, PH = 530, 440
Bp = np.asarray(Image.fromarray((B * 255).astype(np.uint8)).resize((PW, PH)),
                dtype=np.float32) / 255.0
Tp = np.asarray(Image.fromarray((T * 255).astype(np.uint8)).resize((PW, PH)),
                dtype=np.float32) / 255.0
Up = np.random.default_rng(777).random((PH, PW), dtype=np.float32)
_pyy, _pxx = np.mgrid[0:PH, 0:PW].astype(np.float32)

def _disc_alpha():
    d = np.sqrt((_pxx - 265) ** 2 + (_pyy - 205) ** 2)
    return np.clip(0.5 + (135 - d) / 110.0, 0, 1).astype(np.float32)

def _panel_pair(im, left, right, l_lab, r_lab, ring=False):
    paste(im, left, (70, 130, 70 + PW, 130 + PH))
    paste(im, right, (680, 130, 680 + PW, 130 + PH))
    dr = ImageDraw.Draw(im)
    outline_box(dr, (70, 130, 70 + PW, 130 + PH))
    outline_box(dr, (680, 130, 680 + PW, 130 + PH))
    if ring:
        for x0 in (70, 680):
            dr.ellipse((x0 + 265 - 135, 130 + 205 - 135, x0 + 265 + 135,
                        130 + 205 + 135), outline=GOLD, width=3)
    label(im, 70 + PW // 2, 606, l_lab, 1.0)
    label(im, 680 + PW // 2, 606, r_lab, 1.0)

def beat3(t):
    a = anchors(3)
    im = base()
    warm = np.zeros((PH, PW, 3), np.float32); warm[:] = (1.0, 0.86, 0.62)
    if t < a[2]:
        al = _disc_alpha()
        left = warm * al[..., None] + Bp * (1 - al[..., None])
        right = np.where((Up < al)[..., None], warm, Bp)
        _panel_pair(im, left, right, "Normal — a fade", "Dissolve — a spray",
                    ring=(t >= a[1]))
    elif t < a[3]:
        d = np.abs((_pyy - 0.62 * PH) - 0.45 * (_pxx - 0.5 * PW)) / 1.1
        al = (np.exp(-(d / 30.0) ** 2) * 0.9).astype(np.float32)
        paint = np.zeros((PH, PW, 3), np.float32); paint[:] = 0.96
        left = paint * al[..., None] + Bp * (1 - al[..., None])
        right = np.where((Up < al)[..., None], paint, Bp)
        _panel_pair(im, left, right, "a soft brush, Normal", "a soft brush, Dissolve")
    elif t < a[4]:
        card = Image.new("L", (PW, PH), 0)
        cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((150, 110, 380, 290), 16, fill=255)
        sh = Image.new("L", (PW, PH), 0)
        sd = ImageDraw.Draw(sh)
        sd.rounded_rectangle((176, 140, 406, 320), 16, fill=255)
        sh = sh.filter(ImageFilter.GaussianBlur(16))
        al = (np.asarray(sh, dtype=np.float32) / 255.0) * 0.95
        black = np.zeros((PH, PW, 3), np.float32)
        back = (Bp ** 0.55) * 0.95  # gamma-lifted so a black shadow can read
        left = black * al[..., None] + back * (1 - al[..., None])
        right = np.where((Up < al)[..., None], black, back)
        for arr in (left, right):
            arr[card_arr := (np.asarray(card) > 0)] = 0.97
        _panel_pair(im, left, right, "a shadow, Normal", "a shadow, Dissolve — sand")
    elif t < a[5]:
        stars = np.zeros((H, W), np.float32)
        pts = np.random.default_rng(42).random((900, 2))
        for sx, sy in pts:
            x, y = int(sx * (W - 4)) + 2, int(sy * (H - 4)) + 2
            stars[y - 1:y + 2, x - 1:x + 2] = 1.0
        top = np.repeat(stars[..., None], 3, axis=2)
        full_plate(im, dissolve(np.ones((H, W), np.float32), 0.5,
                                 back=B * 0.12, top=top))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "star fields · noise fades · stippled transitions",
               FB(28), FG, 1.0, anchor="mm")
    else:
        yy, xx = np.mgrid[0:PH, 0:PW]
        fixed = (((xx // 6) + (yy // 6)) % 2 == 0)
        left = np.where(fixed[..., None], Tp, Bp)
        right = np.where((Up < 0.5)[..., None], Tp, Bp)
        _panel_pair(im, left, right, "Episode 28: a fixed pattern of holes",
                    "Dissolve: the pattern, shuffled")
    return im

# ==================================================================
# BEAT 4 — Nothing New Is Ever Created
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[2]:
        u = ease_out((t - a[0]) / 0.8) if t >= a[0] else 1.0
        cands = [((1.0, 1.0, 1.0), "white?"), ((0.5, 0.5, 0.5), "mid gray?"),
                 ((0.0, 0.0, 0.0), "black?")]
        back_crop = B[140:500, 90:1190]
        for i, (col, lab) in enumerate(cands):
            x0 = 90 + i * 380
            top = np.zeros_like(back_crop); top[:] = col
            res = top  # alpha 1: the candidate replaces the backdrop outright
            paste(im, back_crop, (x0, 190, x0 + 340, 286))
            paste(im, res, (x0, 286, x0 + 340, 430))
            outline_box(dr, (x0, 190, x0 + 340, 430))
            dr.line((x0 + 18, 208, x0 + 322, 412), fill=RED, width=6)
            dr.line((x0 + 322, 208, x0 + 18, 412), fill=RED, width=6)
            label(im, x0 + 170, 472, lab, u)
        text_a(im, (W / 2, 560), "no top color leaves the backdrop untouched",
               FR(25), MUT, u, anchor="mm")
    elif t < a[3]:
        # the neutral is absence: a transparency checkerboard
        sq = 26
        chk = np.zeros((220, 220, 3), np.float32)
        yy, xx = np.mgrid[0:220, 0:220]
        chk[:] = (((xx // sq) + (yy // sq)) % 2)[..., None] * 0.35 + 0.55
        paste(im, chk, (180, 210, 400, 430))
        outline_box(dr, (180, 210, 400, 430))
        label(im, 290, 472, "opacity zero", 1.0)
        arrow(dr, (430, 320), (560, 320))
        paste(im, B, (590, 176, 1120, 474))
        outline_box(dr, (590, 176, 1120, 474))
        label(im, 855, 510, "the backdrop, untouched", 1.0)
    elif t < a[4]:
        for x, s, ok in ((250, "darken", False), (640, "selects", True),
                         (1030, "lighten", False)):
            col = GREEN if ok else RED
            text_a(im, (x, 330), s, FB(44), FG, 1.0, anchor="mm")
            if ok:
                dr.ellipse((x - 95, 245, x + 95, 415), outline=GREEN, width=4)
            else:
                dr.line((x - 60, 285, x + 60, 375), fill=RED, width=6)
                dr.line((x + 60, 285, x - 60, 375), fill=RED, width=6)
        text_a(im, (W / 2, 520), "it neither darkens nor lightens — it selects",
               FR(25), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        rng = np.random.default_rng(7)
        for i in range(6):
            y = 130 + i * 88
            cb = tuple(int(v * 255) for v in B[rng.integers(0, H), rng.integers(0, W)])
            cs = tuple(int(v * 255) for v in T[rng.integers(0, H), rng.integers(0, W)])
            res = cb if i % 2 == 0 else cs
            dr.rounded_rectangle((180, y, 300, y + 56), 8, fill=cb, outline=EDGE, width=2)
            dr.rounded_rectangle((490, y, 610, y + 56), 8, fill=cs, outline=EDGE, width=2)
            arrow(dr, (640, y + 28), (790, y + 28))
            dr.rounded_rectangle((820, y, 940, y + 56), 8, fill=res, outline=GOLD, width=2)
        label(im, 240, 92, "backdrop values", 1.0, 20)
        label(im, 550, 92, "top values", 1.0, 20)
        label(im, 880, 92, "the result: copies only", 1.0, 20)
    elif t < a[6]:
        chips = [("Photoshop", True), ("GIMP", True), ("Krita", True),
                 ("CSS", False), ("PDF", False)]
        for i, (name, ok) in enumerate(chips):
            x0 = 60 + i * 240
            box = (x0, 270, x0 + 210, 380)
            panel_box(dr, box, edge=GREEN if ok else EDGE)
            text_a(im, ((box[0] + box[2]) / 2, 312), name,
                   _fit_font(True, 27, name, 180), FG, 1.0, anchor="mm")
            text_a(im, ((box[0] + box[2]) / 2, 352), "yes" if ok else "no",
                   FB(22), GREEN if ok else RED, 1.0, anchor="mm")
        text_a(im, (W / 2, 480), "an editor mode — not a web or PDF mode",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[7]:
        hdr = dissolve(np.ones((H, W), np.float32), 0.5, back=B * 12.0, top=T * 12.0)
        disp = hdr / (1.0 + hdr)  # Reinhard display of the HDR selection
        full_plate(im, disp)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 580), "linear · HDR (backdrop ×12, tone-mapped): the coin flips the same way",
               FB(25), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 622), "a choice needs no headroom — Photoshop offers it in 32-bit",
               FR(22), MUT, 1.0, anchor="mm")
    else:
        panel_box(dr, (240, 200, 1040, 470))
        dr.rounded_rectangle((330, 270, 530, 370), 10,
                             fill=tuple(int(v * 255) for v in (0.62, 0.62, 0.62)), outline=EDGE, width=2)
        dr.rounded_rectangle((750, 270, 950, 370), 10,
                             fill=tuple(int(v * 255) for v in (0.31, 0.31, 0.31)), outline=GOLD, width=4)
        text_a(im, (430, 320), "0.62", FB(36), (20, 20, 26), 1.0, anchor="mm")
        text_a(im, (850, 320), "0.31", FB(36), (235, 235, 230), 1.0, anchor="mm")
        text_a(im, (W / 2, 545), "Next: Darken — the mode with no chance in it at all",
               FB(27), FG, ease_out((t - a[7]) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("DISSOLVE CLIPS DONE")
