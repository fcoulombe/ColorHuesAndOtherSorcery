"""Animated clips for the Alpha-to-Coverage episode — What is
Alpha-to-Coverage? (1280x720).

Created Dec 30, 2026, with the episode (Ep112, Anti-Aliasing
section). Four beats rendered at FULL segment length (no looping
in the build), 30 fps true unique frames, timed from the ASR
sentence anchors in timings.json. The coverage on screen is
computed, not drawn: the leaf's true per-pixel coverage is
supersampled from its signed-distance field, the eight sample
positions are interrogated for real, and every resolved pixel is
the actual average of its samples — the mechanism the narration
describes is the mechanism the renderer runs.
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
LEAF = (96, 176, 96); LEAF_DK = (52, 110, 58)
HEDGE = (34, 74, 44); BACKC = (16, 20, 26)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate().
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.38, 2: 0.27, 3: 0.45}  # measured post-record; mirrors panels.TAIL_PAD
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
    """One centered band line, font shrunk until it fits the frame."""
    sz = size
    while sz > 17 and tw(F(FB, sz), s) > max_w:
        sz -= 1
    text_a(im, (W / 2, y), s, F(FB, sz), FG, alpha, anchor="mm")

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)

def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(FB, 30, title, max_w), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")

def _bottom_band():
    """Soft black gradient band across the lower frame (contrast pattern)."""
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
    """Fitted onset of DISPLAY word w of sentence s (0-based) of beat
    idx (1-based), from timings.json word_starts — chips land on the
    spoken word, per the series chip rule."""
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]


# ==================================================================
# The leaf: an ellipse in grid coordinates, interrogated honestly.
# SAMPLES8: the eight sample positions inside one pixel; ORDER8 is
# the dither activation order (scattered, never clumped) used when
# alpha rises; SAMPLES4 / ORDER4 the four-sample counterparts.
# ==================================================================
SAMPLES8 = [(0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75),
            (0.50, 0.125), (0.125, 0.50), (0.875, 0.50), (0.50, 0.875)]
ORDER8 = [0, 5, 3, 6, 1, 4, 2, 7]
SAMPLES4 = [(0.30, 0.30), (0.70, 0.30), (0.30, 0.70), (0.70, 0.70)]
ORDER4 = [0, 3, 1, 2]
_C, _R, _ANG = (5.2, 4.6), (3.4, 2.6), math.radians(-20.0)


def _leaf_in(x, y):
    """True when grid point (x, y) is inside the leaf ellipse."""
    dx, dy = x - _C[0], y - _C[1]
    ca, sa = math.cos(-_ANG), math.sin(-_ANG)
    u, v = dx * ca - dy * sa, dx * sa + dy * ca
    return (u / _R[0]) ** 2 + (v / _R[1]) ** 2 <= 1.0


def _coverage_grid(cw, ch, ss=12):
    """True coverage of the leaf per pixel, supersampled ss x ss."""
    yy, xx = np.mgrid[0:ch * ss, 0:cw * ss]
    xn = (xx + 0.5) / ss
    yn = (yy + 0.5) / ss
    dx, dy = xn - _C[0], yn - _C[1]
    ca, sa = math.cos(-_ANG), math.sin(-_ANG)
    u, v = dx * ca - dy * sa, dx * sa + dy * ca
    inside = (u / _R[0]) ** 2 + (v / _R[1]) ** 2 <= 1.0
    return inside.reshape(ch, ss, cw, ss).mean(axis=(1, 3))


def _plate(cov, cw, ch, px, binary=False):
    """Shaded plate: pixel = background/leaf mix by coverage (or the
    alpha test's all-or-nothing snap when binary=True)."""
    c = (cov >= 0.5).astype(np.float32) if binary else cov
    c = np.clip(c, 0, 1)[..., None]
    img = np.array(BACKC, np.float32) * (1 - c) + \
        np.array(LEAF, np.float32) * c
    im = Image.fromarray(img.astype(np.uint8)).convert("RGBA")
    return im.resize((cw * px, ch * px), Image.NEAREST)


def _zoom_pixel(cov):
    """The plate pixel whose eight real sample points split 3/8 —
    the fraction the narration follows. Returns (gx, gy, mask)."""
    ch, cw = cov.shape
    for gy in range(ch):
        for gx in range(cw):
            mask = [_leaf_in(gx + sx, gy + sy) for sx, sy in SAMPLES8]
            if sum(mask) == 3:
                return gx, gy, mask
    return 0, 0, [False] * 8


# ==================================================================
# BEAT 1 — The Cut That Gets No Blend
# ==================================================================
_COV1 = _coverage_grid(14, 10)
_ZX, _ZY, _ZMASK = _zoom_pixel(_COV1)


def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    cw, ch, px = 14, 10, 56
    x0, y0 = 40, 130
    binary = t >= A[3]
    im.alpha_composite(_plate(_COV1, cw, ch, px, binary=binary), (x0, y0))
    dr.rectangle([x0, y0, x0 + cw * px, y0 + ch * px],
                 outline=EDGE + (255,), width=2)
    # mark the followed pixel on the plate
    dr.rectangle([x0 + _ZX * px, y0 + _ZY * px,
                  x0 + (_ZX + 1) * px, y0 + (_ZY + 1) * px],
                 outline=GOLD + (255,), width=3)
    # zoom panel: the followed pixel, magnified, with its 8 samples
    zx, zy, zs = 880, 150, 300
    panel_box(dr, (zx - 24, zy - 24, zx + zs + 24, zy + zs + 130))
    covv = _COV1[_ZY, _ZX]
    a2c = t >= A[5]
    if binary and not a2c:
        # the test has decided: the pixel is the leaf, or the background
        cell_col = LEAF if covv >= 0.5 else BACKC
    else:
        cell_col = mix(BACKC, LEAF, covv)
    dr.rectangle([zx, zy, zx + zs, zy + zs], fill=cell_col + (255,))
    for k, (sx, sy) in enumerate(SAMPLES8):
        cx, cy = zx + sx * zs, zy + sy * zs
        if binary and not a2c:
            on = covv >= 0.5  # the test: every sample survives, or none
        elif a2c:
            on = ORDER8.index(k) < 3  # alpha-to-coverage: 3 of 8, scattered
        else:
            on = _ZMASK[k]          # the truth: these samples are inside
        col = GOLD if on else (70, 74, 84)
        dr.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=col + (255,))
        dr.ellipse([cx - 13, cy - 13, cx + 13, cy + 13],
                   outline=(20, 20, 24, 255), width=2)
    if a2c:
        lab = "It keeps the fraction:"
        sub = "3 of 8 samples carry the leaf"
    elif binary:
        lab = "The alpha test decides:"
        sub = "every sample survives — or none"
    else:
        lab = "One edge pixel, magnified:"
        sub = "its alpha is a fraction — 3/8 leaf"
    text_a(im, (zx + zs / 2, zy + zs + 48), lab,
           _fit_font(FB, 24, lab, 368), FG, 1.0, anchor="mm")
    text_a(im, (zx + zs / 2, zy + zs + 82), sub, F(FR, 21), MUT, 1.0,
           anchor="mm")
    if A[4] <= t < A[5]:
        _paste_band(im, ease((t - A[4]) / 0.6))
        _band_fit(im, 616, "The test rounds the fraction to all or nothing",
                  ease((t - A[4]) / 0.6))
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 616, "It keeps the fraction — paid out in coverage",
                  ease((t - A[6]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — Alpha Becomes Coverage
# ==================================================================
def _big_pixel(dr, zx, zy, zs, samples, order, alpha, four=False):
    """One magnified pixel: samples light in dither order as alpha
    passes their thresholds. Returns the covered count."""
    dr.rectangle([zx, zy, zx + zs, zy + zs], fill=(22, 24, 30, 255))
    dr.rectangle([zx, zy, zx + zs, zy + zs], outline=EDGE + (255,), width=2)
    n = len(samples)
    count = int(round(alpha * n))
    on = set(order[:count])
    for k, (sx, sy) in enumerate(samples):
        cx, cy = zx + sx * zs, zy + sy * zs
        col = GOLD if k in on else (70, 74, 84)
        r = 17 if four else 15
        dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col + (255,))
        dr.ellipse([cx - r, cy - r, cx + r, cy + r],
                   outline=(20, 20, 24, 255), width=2)
    return count


def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    zx, zy, zs = 90, 170, 320
    # alpha value by narration phase
    if t < A[2]:
        alpha, four = 0.375, False
    elif t < A[3]:
        alpha, four = clamp((t - A[2]) / max(0.1, A[3] - A[2])), False
    elif t < A[4]:
        alpha, four = 1.0, False
    elif t < A[5]:
        alpha, four = 0.0, False
    elif t < A[6]:
        alpha, four = 0.5, True
    else:
        alpha, four = 0.5, False
    samples = SAMPLES4 if four else SAMPLES8
    order = ORDER4 if four else ORDER8
    count = _big_pixel(dr, zx, zy, zs, samples, order, alpha, four)
    text_a(im, (zx + zs / 2, zy + zs + 40),
           f"alpha {alpha:.2f}", F(FB, 26), FG, 1.0, anchor="mm")
    text_a(im, (zx + zs / 2, zy + zs + 74),
           f"{count} of {len(samples)} samples covered", F(FR, 21), MUT,
           1.0, anchor="mm")
    # the ramp the alpha sweeps along
    rx, ry, rw = 520, 210, 620
    grad = np.tile(np.linspace(0, 1, rw, dtype=np.float32), (34, 1))
    gimg = np.array(BACKC, np.float32) * (1 - grad[..., None]) + \
        np.array(LEAF, np.float32) * grad[..., None]
    im.alpha_composite(Image.fromarray(gimg.astype(np.uint8)).convert("RGBA"),
                       (rx, ry))
    dr.rectangle([rx, ry, rx + rw, ry + 34], outline=EDGE + (255,), width=2)
    mx = rx + alpha * rw
    dr.polygon([(mx - 9, ry + 44), (mx + 9, ry + 44), (mx, ry + 34)],
               fill=GOLD + (255,))
    text_a(im, (rx, ry - 16), "alpha 0", F(FR, 19), MUT, 1.0)
    text_a(im, (rx + rw, ry - 16), "alpha 1", F(FR, 19), MUT, 1.0,
           anchor="rm")
    if t >= A[6]:
        # the AND: geometry coverage x alpha mask = written samples
        my = 420
        labels = [("Inside the triangle", [1, 1, 1, 1, 1, 0, 0, 0]),
                  ("Chosen by the alpha", [1, 0, 1, 0, 1, 1, 0, 0])]
        for row, (lab, mask) in enumerate(labels):
            yy = my + row * 64
            text_a(im, (rx, yy + 16), lab, F(FR, 21), FG, 1.0)
            for k in range(8):
                cx = rx + 300 + k * 40
                col = GOLD if mask[k] else (52, 56, 64)
                dr.ellipse([cx - 12, yy + 4, cx + 12, yy + 28],
                           fill=col + (255,))
        yy = my + 2 * 64
        both = [a & b for a, b in zip(labels[0][1], labels[1][1])]
        text_a(im, (rx, yy + 16), "Written, with depth", F(FR, 21), FG, 1.0)
        for k in range(8):
            cx = rx + 300 + k * 40
            col = GREEN if both[k] else (52, 56, 64)
            dr.ellipse([cx - 12, yy + 4, cx + 12, yy + 28],
                       fill=col + (255,))
        text_a(im, (rx + 272, my + 16), "×", F(FB, 24), MUT, 1.0, anchor="mm")
        text_a(im, (rx + 272, my + 64 + 16), "=", F(FB, 24), MUT, 1.0,
               anchor="mm")
    if t < A[2]:
        # the fence itself, drawn as before: a diamond lattice panel
        fx, fy = 520, 320
        panel_box(dr, (fx, fy, 1140, 470))
        lat = Image.new("RGBA", (620, 150), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lat)
        for k in range(-4, 16):
            ld.line([k * 44, 150, k * 44 + 150, 0],
                    fill=(120, 128, 138, 255), width=3)
            ld.line([k * 44, 0, k * 44 + 150, 150],
                    fill=(120, 128, 138, 255), width=3)
        im.alpha_composite(lat, (fx, fy))
        text_a(im, (830, 512), "The fence, drawn exactly as before",
               F(FR, 21), MUT, 1.0, anchor="mm")
    w = word_start(2, 1, 2)  # "alpha-to-coverage"
    if t >= w:
        _chip(im, dr, (700, 88, 1240, 176), "Alpha-to-Coverage",
              "GL_SAMPLE_ALPHA_TO_COVERAGE · AlphaToCoverageEnable",
              ease((t - w) / 0.6) * hdr_gate(t, 0.6))
    if t >= A[7]:
        _chip(im, dr, (700, 300, 1240, 388), "The count is guaranteed",
              "Which samples is not", ease((t - A[7]) / 0.6), title_col=CYAN)
    return im


# ==================================================================
# BEAT 3 — The Resolve Does the Blending
# ==================================================================
def _resolved_plate(cw, ch, px):
    """Per-sample resolve of leaf over hedge over background: every
    pixel is the true average of its eight samples."""
    # each pixel resolved from its eight real sample positions
    offs = np.array(SAMPLES8)
    img = np.zeros((ch, cw, 3), np.float32)
    for (sx, sy) in offs:
        xn = (np.arange(cw)[None, :] + sx) * np.ones((ch, 1))
        yn = (np.arange(ch)[:, None] + sy) * np.ones((1, cw))
        dx, dy = xn - _C[0], yn - _C[1]
        ca, sa = math.cos(-_ANG), math.sin(-_ANG)
        u, v = dx * ca - dy * sa, dx * sa + dy * ca
        leaf = (u / _R[0]) ** 2 + (v / _R[1]) ** 2 <= 1.0
        hx = (xn / cw + yn / ch) > 0.62
        col = np.where(leaf[..., None], np.array(LEAF, np.float32),
                       np.where(hx[..., None], np.array(HEDGE, np.float32),
                                np.array(BACKC, np.float32)))
        img += col
    img /= len(offs)
    im = Image.fromarray(img.astype(np.uint8)).convert("RGBA")
    return im.resize((cw * px, ch * px), Image.NEAREST)


def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t < A[5]:
        cw, ch, px = 16, 11, 52
        x0, y0 = 50, 130
        im.alpha_composite(_resolved_plate(cw, ch, px), (x0, y0))
        dr.rectangle([x0, y0, x0 + cw * px, y0 + ch * px],
                     outline=EDGE + (255,), width=2)
        if t >= A[1]:
            # the resolve arithmetic for the followed edge pixel
            ax, ay = 920, 170
            cols = [LEAF] * 3 + [HEDGE] * 5
            for k, c in enumerate(cols):
                sx = ax + (k % 4) * 56
                sy = ay + (k // 4) * 56
                dr.rectangle([sx, sy, sx + 48, sy + 48], fill=c + (255,))
                dr.rectangle([sx, sy, sx + 48, sy + 48],
                             outline=EDGE + (255,), width=1)
            arrow(dr, (ax + 96, ay + 140), (ax + 96, ay + 168))
            blend = mix(HEDGE, LEAF, 3 / 8)
            dr.rectangle([ax + 48, ay + 176, ax + 144, ay + 224],
                         fill=blend + (255,))
            dr.rectangle([ax + 48, ay + 176, ax + 144, ay + 224],
                         outline=EDGE + (255,), width=1)
            _s = "3/8 leaf, 5/8 what stands behind"
            _sz = 21
            while _sz > 13 and tw(F(FR, _sz), _s) > 260:
                _sz -= 1
            text_a(im, (ax + 96, ay + 232), _s, F(FR, _sz), MUT,
                   ease((t - A[1]) / 0.6), anchor="mm")
        if A[3] <= t < A[4]:
            _paste_band(im, ease((t - A[3]) / 0.6))
            _band_fit(im, 616, "Draw it in either order — the picture is the same",
                      ease((t - A[3]) / 0.6))
        if A[4] <= t < A[5]:
            _paste_band(im, ease((t - A[4]) / 0.6))
            _band_fit(im, 616, "No sorting. No draw order. No special pass.",
                      ease((t - A[4]) / 0.6))
        return im
    # screen-door comparison: whole pixels vs samples inside the pixel
    for side, (bx, lab, sub) in enumerate([
            (70, "Episode 28: Screen-Door", "A pattern of whole pixels"),
            (670, "Alpha-to-Coverage", "A pattern of samples in the pixel")]):
        panel_box(dr, (bx, 150, bx + 540, 560))
        text_a(im, (bx + 270, 196), lab, F(FB, 27), FG, 1.0, anchor="mm")
        text_a(im, (bx + 270, 232), sub, F(FR, 20), MUT, 1.0, anchor="mm")
        gx, gy, cell, n = bx + 45, 270, 25, 18
        for j in range(10):
            for i in range(n):
                cx, cy = gx + i * cell + cell / 2, gy + j * cell + cell / 2
                d2 = ((i - 8.5) / 8.0) ** 2 + ((j - 4.5) / 4.2) ** 2
                a_disc = clamp(1.15 - d2)
                if side == 0:
                    on = ((i * 7 + j * 13) % 16) / 16.0 < a_disc
                    col = LEAF if on else (26, 30, 36)
                    dr.rectangle([gx + i * cell + 2, gy + j * cell + 2,
                                  gx + (i + 1) * cell - 2,
                                  gy + (j + 1) * cell - 2],
                                 fill=col + (255,))
                else:
                    c = mix((26, 30, 36), LEAF, round(a_disc * 8) / 8)
                    dr.rectangle([gx + i * cell + 2, gy + j * cell + 2,
                                  gx + (i + 1) * cell - 2,
                                  gy + (j + 1) * cell - 2],
                                 fill=c + (255,))
    w = word_start(3, 5, 3)  # "screen-door"
    if t >= w:
        _chip(im, dr, (700, 578, 1240, 666), "Screen-Door Transparency",
              "Episode 28 — the same trick, at whole-pixel scale",
              ease((t - w) / 0.6))
    return im


# ==================================================================
# BEAT 4 — Five Levels and a Dither
# ==================================================================
_BAYER4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6],
                    [3, 11, 1, 9], [15, 7, 13, 5]], np.float32) / 16.0


def _ramp_bar(rw, rh, levels=None):
    grad = np.tile(np.linspace(0, 1, rw, dtype=np.float32), (rh, 1))
    if levels:
        grad = np.round(grad * levels) / levels
    img = np.array(BACKC, np.float32) * (1 - grad[..., None]) + \
        np.array(LEAF, np.float32) * grad[..., None]
    return Image.fromarray(img.astype(np.uint8)).convert("RGBA")


def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t < A[2]:
        rows = [(150, "The alpha itself", None),
                (300, "At 4 samples: five levels", 4),
                (450, "At 8 samples: nine levels", 8)]
        for y, lab, lev in rows:
            im.alpha_composite(_ramp_bar(760, 56, lev), (90, y))
            dr.rectangle([90, y, 850, y + 56], outline=EDGE + (255,),
                         width=2)
            text_a(im, (890, y + 28), lab, F(FR, 22), FG, 1.0, anchor="lm")
        w = word_start(4, 1, 3)  # "five"
        if t >= w:
            _chip(im, dr, (880, 560, 1240, 648), "4 samples: 5 levels",
                  "0 · 1/4 · 1/2 · 3/4 · 1", ease((t - w) / 0.6))
        return im
    if t < A[3]:
        # the grain: a soft disc, blended vs dithered at 4 samples;
        # the dither phase creeps, so the pattern shimmers
        for side, (bx, lab) in enumerate([(70, "Blended"),
                                          (670, "Alpha-to-coverage, 4x")]):
            panel_box(dr, (bx, 150, bx + 540, 580))
            text_a(im, (bx + 270, 196), lab, F(FB, 26), FG, 1.0,
                   anchor="mm")
            n = 90
            yy, xx = np.mgrid[0:n, 0:n]
            d2 = ((xx - n / 2) / (n * 0.42)) ** 2 + \
                ((yy - n / 2) / (n * 0.42)) ** 2
            a_disc = np.clip(1.2 - d2, 0, 1)
            if side == 0:
                cov = a_disc
            else:
                ph = int((t - A[2]) * 2) % 4
                thr = np.roll(_BAYER4, ph, axis=1)
                bayer = thr[yy % 4, xx % 4]
                cov = np.clip(np.floor(a_disc * 4 + bayer) / 4.0, 0, 1)
            img = np.array((26, 30, 36), np.float32) * (1 - cov[..., None]) \
                + np.array(LEAF, np.float32) * cov[..., None]
            disc = Image.fromarray(img.astype(np.uint8)).resize(
                (450, 330), Image.NEAREST).convert("RGBA")
            im.alpha_composite(disc, (bx + 45, 240))
        _paste_band(im, ease((t - A[2]) / 0.6))
        _band_fit(im, 668, "The dither's grain — and it shimmers as the view moves",
                  ease((t - A[2]) / 0.6))
        return im
    if t < A[4]:
        # two translucent layers share one pixel's samples by depth
        zx, zy, zs = 340, 130, 380
        panel_box(dr, (zx - 30, zy - 30, zx + zs + 30, zy + zs + 120))
        front = {0, 2, 5, 7}
        back = {1, 2, 4, 6}
        cw8 = zs / 4
        for k in range(8):
            cx = zx + (k % 4) * cw8
            cy = zy + (k // 4) * (zs / 2)
            f_on = k in front
            b_on = (k in back) and not f_on  # depth: the front owns its samples
            top = LEAF if f_on else (40, 44, 52)
            bot = (110, 150, 255) if b_on else (40, 44, 52)
            dr.rectangle([cx + 4, cy + 4, cx + cw8 - 4, cy + zs / 4 - 4],
                         fill=top + (255,))
            dr.rectangle([cx + 4, cy + zs / 4 + 4, cx + cw8 - 4,
                          cy + zs / 2 - 4], fill=bot + (255,))
            dr.rectangle([cx + 4, cy + 4, cx + cw8 - 4, cy + zs / 2 - 4],
                         outline=EDGE + (255,), width=1)
        text_a(im, (zx + zs / 2, zy + zs + 44),
               "Front layer (top) owns its samples; the back layer (bottom)",
               F(FR, 22), FG, 1.0, anchor="mm")
        text_a(im, (zx + zs / 2, zy + zs + 76),
               "shows only where the front left a sample free",
               F(FR, 22), MUT, 1.0, anchor="mm")
        return im
    if A[4] <= t < A[5]:
        _paste_band(im, ease((t - A[4]) / 0.6))
        _band_fit(im, 616, "No samples, no coverage to spend",
                  ease((t - A[4]) / 0.6))
    # the levels return, wide and quiet, behind the close
    im.alpha_composite(_ramp_bar(1100, 120, 4), (90, 240))
    dr.rectangle([90, 240, 1190, 360], outline=EDGE + (255,), width=2)
    if t >= A[5]:
        _chip(im, dr, (600, 578, 1180, 670), "Next episode: FXAA",
              "Give up on samples — fix the finished picture",
              ease((t - A[5]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
