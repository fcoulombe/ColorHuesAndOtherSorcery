"""Animated clips for the YCoCg episode — What is YCoCg? (1280x720),
Episode 133, closing the Color Spaces and Models atlas.

Created Dec 30, 2026. Four beats at FULL segment length, 30 fps,
timed from timings.json. Flat 2D on dark panel (10,10,14), coarse
and bold, headlines gated clear of the header overlay for the first
~3.0 s of each beat. All visuals computed (numpy): a computed
photo-like test image (value-noise brightness field under a slow
hue tint) split into real Y / Co / Cg planes by the actual matrix;
the YCoCg-R lifting steps on four stated pixels, inverted exactly;
a chroma-subsample demonstration with computed rebuild errors for
YCoCg and YCbCr; and the authors' reported +0.5 dB gain."""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (10, 10, 14); FG = (240, 240, 235); MUT = (172, 172, 168)
HDR_CLEAR = 3.0   # header pill holds the headline line until ~2.9 s (Dec 27 gate)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255); PURPLE = (190, 120, 255)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.23, 2: 0.19, 3: 0.38}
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

def _band_fit(im, y, s, alpha, size=26, max_w=1170):
    sz = size
    while sz > 17 and tw(F(FB, sz), s) > max_w:
        sz -= 1
    text_a(im, (W / 2, y), s, F(FB, sz), FG, alpha, anchor="mm")

def tw(font, text):
    return _scratch.textlength(text, font=font)

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def _bottom_band():
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 515: a = 0.0
        elif y < 575: a = (y - 515) / 60.0
        elif y <= 640: a = 1.0
        elif y < 675: a = 1.0 - (y - 640) / 35.0
        else: a = 0.0
        prof[y] = a * 120.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")

BAND = _bottom_band()

def _paste_band(im, a):
    if a <= 0: return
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

def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    if sub:
        text_a(im, (cx, box[1] + 34), title, F(FB, 30), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, F(FR, 19), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, F(FB, 32), title_col, alpha, anchor="mm")

# ==================================================================
# REAL computed image + transforms (numpy). The test image is a
# computed "photo-like" pattern: a two-octave value-noise brightness
# field (edges, texture) under a slowly varying hue tint — so, like a
# natural image, its RGB channels are strongly correlated and its
# chroma varies slowly. Every plane, statistic and error readout in
# the beats below is computed from this array (or, in beat 3, from
# the four stated pixels) with the actual YCoCg matrix / lifting
# steps and a BT.601-style YCbCr for the subsampling comparison.
# ==================================================================
def _noise(h, w, gh, gw, rng):
    s = rng.random((gh, gw))
    yy = np.linspace(0, gh - 1, h); xx = np.linspace(0, gw - 1, w)
    y0 = np.floor(yy).astype(int); x0 = np.floor(xx).astype(int)
    y1 = np.minimum(y0 + 1, gh - 1); x1 = np.minimum(x0 + 1, gw - 1)
    fy = (yy - y0)[:, None]; fx = (xx - x0)[None, :]
    return (s[y0][:, x0] * (1 - fx) * (1 - fy) + s[y0][:, x1] * fx * (1 - fy)
            + s[y1][:, x0] * (1 - fx) * fy + s[y1][:, x1] * fx * fy)

def _make_img():
    rng = np.random.default_rng(7)
    h, w = 40, 64
    L = 0.55 * _noise(h, w, 5, 8, rng) + 0.45 * _noise(h, w, 10, 16, rng)
    L = (L - L.min()) / (L.max() - L.min())
    bright = 40 + 200 * L
    yy, xx = np.mgrid[0:h, 0:w]
    tr = 1.0 + 0.18 * np.sin(xx / w * 3.1) + 0.10 * np.cos(yy / h * 2.0)
    tg = 1.0 + 0.15 * np.sin(xx / w * 2.2 + 1.0)
    tb = 1.0 - 0.20 * np.sin(xx / w * 3.1) + 0.12 * np.sin(yy / h * 2.6)
    return np.clip(np.stack([bright * tr, bright * tg, bright * tb],
                            axis=-1), 0, 255)

IMG = _make_img()
_R, _G, _B = IMG[..., 0], IMG[..., 1], IMG[..., 2]
YPL = (_R + 2 * _G + _B) / 4.0
COPL = _R - _B
CGPL = (2 * _G - _R - _B) / 2.0
CORR = [float(np.corrcoef(a.ravel(), b.ravel())[0, 1])
        for a, b in ((_R, _G), (_R, _B), (_G, _B))]
STD = [float(c.std()) for c in (YPL, COPL, CGPL)]

def _sub2(a):
    s = a.reshape(a.shape[0] // 2, 2, a.shape[1] // 2, 2).mean(axis=(1, 3))
    return s, np.repeat(np.repeat(s, 2, axis=0), 2, axis=1)

def _recon_ycocg():
    _, co2 = _sub2(COPL); _, cg2 = _sub2(CGPL)
    return np.clip(np.stack([YPL - cg2 / 2 + co2 / 2, YPL + cg2 / 2,
                             YPL - cg2 / 2 - co2 / 2], axis=-1), 0, 255)

def _recon_ycbcr():
    y2 = 0.299 * _R + 0.587 * _G + 0.114 * _B
    cb = -0.1687 * _R - 0.3313 * _G + 0.5 * _B
    cr = 0.5 * _R - 0.4187 * _G - 0.0813 * _B
    _, cb2 = _sub2(cb); _, cr2 = _sub2(cr)
    return np.clip(np.stack([y2 + 1.402 * cr2,
                             y2 - 0.34414 * cb2 - 0.71414 * cr2,
                             y2 + 1.772 * cb2], axis=-1), 0, 255)

REC_Y = _recon_ycocg(); REC_C = _recon_ycbcr()
MSE_Y = float(np.mean((IMG - REC_Y) ** 2))
MSE_C = float(np.mean((IMG - REC_C) ** 2))
CO_HALF, _ = _sub2(COPL); CG_HALF, _ = _sub2(CGPL)

def _arr_img(arr, mode="rgb"):
    """numpy plane -> PIL image (native res). Modes: rgb, gray,
    co (orange/blue diverging), cg (green/magenta diverging)."""
    if mode == "rgb":
        a = np.clip(arr, 0, 255).astype(np.uint8)
    elif mode == "gray":
        a = np.clip(arr, 0, 255).astype(np.uint8)
        a = np.stack([a] * 3, axis=-1)
    elif mode == "co":
        v = np.clip(arr / 255.0, -1, 1)
        pos = np.stack([255 * np.clip(v, 0, 1), 140 * np.clip(v, 0, 1),
                        30 * np.clip(v, 0, 1)], axis=-1)
        neg = np.stack([40 * np.clip(-v, 0, 1), 110 * np.clip(-v, 0, 1),
                        255 * np.clip(-v, 0, 1)], axis=-1)
        a = (pos + neg + 40).clip(0, 255).astype(np.uint8)
    else:  # cg
        v = np.clip(arr / 255.0, -1, 1)
        pos = np.stack([50 * np.clip(v, 0, 1), 230 * np.clip(v, 0, 1),
                        90 * np.clip(v, 0, 1)], axis=-1)
        neg = np.stack([230 * np.clip(-v, 0, 1), 60 * np.clip(-v, 0, 1),
                        200 * np.clip(-v, 0, 1)], axis=-1)
        a = (pos + neg + 40).clip(0, 255).astype(np.uint8)
    return Image.fromarray(a, "RGB")

def _paste_arr(im, arr, mode, box):
    p = _arr_img(arr, mode).resize((box[2] - box[0], box[3] - box[1]),
                                   Image.NEAREST)
    im.paste(p, (box[0], box[1]))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle(box, 8, outline=EDGE, width=2)

# one real pixel for beat 2's formulas (rounded to integers first)
PX = tuple(int(round(float(v))) for v in IMG[12, 40])
PY = (PX[0] + 2 * PX[1] + PX[2]) / 4.0
PCO = PX[0] - PX[2]
PCG = (2 * PX[1] - PX[0] - PX[2]) / 2.0

def _fmt(v):
    return f"{v:.0f}" if abs(v - round(v)) < 1e-9 else f"{v:.1f}"

# ==================================================================
# BEAT 1 — Stop Coding Brightness Three Times
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    if t < A[3]:
        text_a(im, (96, 84), "One picture, stored as three brightness copies",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        _paste_arr(im, IMG, "rgb", [96, 150, 544, 430])
        text_a(im, (320, 470), "The Picture (Computed Test Image)", f_lab,
               FG, 1.0, anchor="mm")
        planes = [(_R, "R — Red Channel", RED), (_G, "G — Green Channel", GREEN),
                  (_B, "B — Blue Channel", BLUE)]
        for i, (pl, lab, col) in enumerate(planes):
            x = 600 + i * 0  # planes stacked vertically at right
            box = [640, 130 + i * 185, 872, 285 + i * 185]
            if i == 2:
                box = [640, 500, 872, 655]
            _paste_arr(im, pl, "gray", box)
            text_a(im, (890, (box[1] + box[3]) / 2), lab, f_lab, col, 1.0,
                   anchor="lm")
        if t >= A[1]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 640, "A bright leaf is bright in all three — "
                      "a dark shadow is dark in all three",
                      ease((t - A[1]) / 0.6))
        return im
    if t < A[4]:
        text_a(im, (96, 84), "Compression hates that repetition", f_big, FG,
               ease((t - A[3]) / 0.6))
        text_a(im, (96, 170), "How alike the channels are (correlation, "
               "computed on this image):", f_sm, MUT, 1.0)
        rows = [("R with G", CORR[0]), ("R with B", CORR[1]),
                ("G with B", CORR[2])]
        for i, (lab, v) in enumerate(rows):
            y = 250 + i * 110
            text_a(im, (96, y), lab, f_lab, FG, 1.0)
            dr.rounded_rectangle([330, y - 24, 330 + 700 * v, y + 24], 10,
                                 fill=GOLD if i == 0 else CYAN)
            text_a(im, (330 + 700 * v + 26, y), f"{v:.2f}", F(FB, 28), FG,
                   1.0, anchor="lm")
        _paste_band(im, ease((t - A[3] - 0.8) / 0.6))
        _band_fit(im, 640, "Same brightness, three times — that is the waste",
                  ease((t - A[3] - 0.8) / 0.6))
        return im
    panel_box(dr, [240, 140, 1040, 430])
    text_a(im, (640, 240), "YCoCg", F(FB, 92), GOLD,
           ease((t - A[4]) / 0.7), anchor="mm")
    text_a(im, (640, 322), "Malvar · Sullivan · Srinivasan — Microsoft Research",
           f_lab, FG, ease((t - A[4] - 0.3) / 0.7), anchor="mm")
    text_a(im, (640, 378), "2003", F(FB, 38), CYAN,
           ease((t - A[4] - 0.5) / 0.7), anchor="mm")
    if t >= A[5]:
        _chip(im, dr, (170, 490, 560, 592), "One Brightness Channel",
              "Plus two color channels", ease((t - A[5]) / 0.6))
        _chip(im, dr, (720, 490, 1110, 592), "Like YCbCr — But",
              "Cheap, squeezable, exactly reversible",
              ease((t - A[5] - 0.4) / 0.6), title_col=CYAN)
    return im

# ==================================================================
# BEAT 2 — The Orange and Green Axes
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    if t < A[4]:
        text_a(im, (96, 84), "The whole transform, on one pixel", f_big, FG,
               ease((t - HDR_CLEAR) / 0.8))
        rgb = PX
        dr.rounded_rectangle([96, 170, 330, 404], 12, fill=rgb,
                             outline=EDGE, width=2)
        text_a(im, (213, 442), f"R {PX[0]} · G {PX[1]} · B {PX[2]}", f_lab,
               FG, 1.0, anchor="mm")
        forms = [
            (A[1], f"Y = (R + 2G + B) / 4 = {_fmt(PY)}", "Brightness — green counts double", GOLD),
            (A[2], f"Co = R − B = {PCO}", "The orange axis", (255, 150, 60)),
            (A[3], f"Cg = (2G − R − B) / 2 = {_fmt(PCG)}", "Green vs the average of R and B", GREEN),
        ]
        for i, (a0, s, sub, col) in enumerate(forms):
            if t >= a0:
                _chip(im, dr, (420, 160 + i * 150, 1180, 262 + i * 150), s,
                      sub, ease((t - a0) / 0.6), title_col=col)
        return im
    if t < A[6]:
        text_a(im, (96, 84), "Run it over a whole picture", f_big, FG,
               ease((t - A[4]) / 0.6))
        items = [(IMG, "rgb", "Original", FG),
                 (YPL, "gray", "Y — the picture survives", GOLD),
                 (COPL, "co", "Co — mostly flat", (255, 150, 60)),
                 (CGPL, "cg", "Cg — mostly flat", GREEN)]
        for i, (arr, mode, lab, col) in enumerate(items):
            x = 80 + i * 300
            _paste_arr(im, arr, mode, [x, 190, x + 264, 355])
            text_a(im, (x + 132, 398), lab, f_sm, col, 1.0, anchor="mm")
        stats = (f"Spread (standard deviation) — Y {STD[0]:.0f} · "
                 f"Co {STD[1]:.0f} · Cg {STD[2]:.0f}: the detail sits in Y")
        if t >= A[5]:
            _paste_band(im, ease((t - A[5]) / 0.6))
            _band_fit(im, 610, stats, ease((t - A[5]) / 0.6), size=23)
        return im
    # subsample demonstration (computed for both transforms)
    text_a(im, (96, 84), "Chroma at half resolution still works", f_big, FG,
           ease((t - A[6]) / 0.6))
    _paste_arr(im, CO_HALF, "co", [96, 160, 360, 325])
    text_a(im, (228, 362), "Co at Half Resolution", f_sm, (255, 150, 60),
           1.0, anchor="mm")
    _paste_arr(im, CG_HALF, "cg", [96, 420, 360, 585])
    text_a(im, (228, 622), "Cg at Half Resolution", f_sm, GREEN, 1.0,
           anchor="mm")
    _paste_arr(im, REC_Y, "rgb", [470, 160, 902, 430])
    text_a(im, (686, 468), "Rebuilt from Half-Resolution Chroma", f_lab, FG,
           1.0, anchor="mm")
    if t >= A[7]:
        _chip(im, dr, (470, 520, 902, 622),
              f"Rebuild Error — YCoCg {MSE_Y:.2f} vs YCbCr {MSE_C:.2f}",
              "Mean squared error, computed on this image",
              ease((t - A[7]) / 0.6))
        text_a(im, (990, 300), "The eye forgives", f_lab, FG,
               ease((t - A[7]) / 0.6), anchor="lm")
        text_a(im, (990, 340), "soft color far", f_lab, FG,
               ease((t - A[7]) / 0.6), anchor="lm")
        text_a(im, (990, 380), "sooner than soft", f_lab, FG,
               ease((t - A[7]) / 0.6), anchor="lm")
        text_a(im, (990, 420), "brightness", f_lab, FG,
               ease((t - A[7]) / 0.6), anchor="lm")
    return im

# ==================================================================
# BEAT 3 — Shifts That Undo Themselves
# ==================================================================
PIXELS = [(180, 140, 60), (40, 90, 160), (220, 200, 180), (30, 60, 30)]

def _lift(r, g, b):
    co = r - b; tmp = b + (co >> 1); cg = g - tmp; y = tmp + (cg >> 1)
    return y, co, cg, tmp

def _unlift(y, co, cg):
    tmp = y - (cg >> 1); g = cg + tmp; b = tmp - (co >> 1); r = b + co
    return r, g, b

LIFTED = [_lift(*p) for p in PIXELS]
for _p, _l in zip(PIXELS, LIFTED):
    assert _unlift(_l[0], _l[1], _l[2]) == _p, (_p, _l)

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 20)
    f_mono = F(FB, 23)
    if t < A[4]:
        text_a(im, (96, 84), "YCoCg-R: additions and bit shifts only", f_big,
               FG, ease((t - HDR_CLEAR) / 0.8))
        steps = ["Co = R − B", "tmp = B + (Co >> 1)", "Cg = G − tmp",
                 "Y = tmp + (Cg >> 1)"]
        span = max(0.1, A[4] - A[2])
        for i, s in enumerate(steps):
            a0 = A[2] + span * i / 4.0
            if t >= a0:
                _chip(im, dr, (80, 150 + i * 118, 500, 232 + i * 118), s,
                      "", ease((t - a0) / 0.5))
        # value table for the four pixels, columns appear with the steps
        cols = [("R", [p[0] for p in PIXELS], RED),
                ("G", [p[1] for p in PIXELS], GREEN),
                ("B", [p[2] for p in PIXELS], BLUE),
                ("Co", [l[1] for l in LIFTED], (255, 150, 60)),
                ("tmp", [l[3] for l in LIFTED], MUT),
                ("Cg", [l[2] for l in LIFTED], GREEN),
                ("Y", [l[0] for l in LIFTED], GOLD)]
        reveal = [0, 0, 0, 0, 1, 2, 3]  # step index that reveals the column
        for ci, (lab, vals, col) in enumerate(cols):
            a0 = A[2] + span * reveal[ci] / 4.0 if ci >= 3 else A[1]
            if t < a0:
                continue
            x = 560 + ci * 100
            text_a(im, (x + 42, 168), lab, f_lab, col, 1.0, anchor="mm")
            for ri, v in enumerate(vals):
                y = 250 + ri * 105
                tc = FG
                if ci < 3:
                    dr.rounded_rectangle([x, y - 34, x + 84, y + 34], 8,
                                         fill=PIXELS[ri], outline=EDGE,
                                         width=1)
                    lum = 0.299 * PIXELS[ri][0] + 0.587 * PIXELS[ri][1] \
                        + 0.114 * PIXELS[ri][2]
                    tc = (20, 20, 24) if lum > 150 else FG
                text_a(im, (x + 42, y), f"{v}", f_mono, tc, 1.0, anchor="mm")
        return im
    if t < A[6]:
        text_a(im, (96, 84), "Run the steps backward — exact", f_big, FG,
               ease((t - A[4]) / 0.6))
        for ri, p in enumerate(PIXELS):
            y = 190 + ri * 105
            l = LIFTED[ri]
            dr.rounded_rectangle([96, y - 36, 180, y + 36], 8, fill=p,
                                 outline=EDGE, width=1)
            text_a(im, (260, y), f"Y {l[0]} · Co {l[1]} · Cg {l[2]}",
                   f_mono, FG, 1.0, anchor="lm")
            text_a(im, (700, y), "→", F(FB, 30), GOLD, 1.0, anchor="mm")
            back = _unlift(l[0], l[1], l[2])
            dr.rounded_rectangle([790, y - 36, 874, y + 36], 8, fill=back,
                                 outline=EDGE, width=1)
            text_a(im, (950, y), f"R {back[0]} · G {back[1]} · B {back[2]}",
                   f_mono, FG, 1.0, anchor="lm")
            text_a(im, (1210, y), "Exact", f_lab, GREEN, 1.0, anchor="rm")
        if t >= A[5]:
            _chip(im, dr, (250, 590, 1030, 672),
                  "Float YCbCr Cannot Promise This",
                  "Rounding drift vs a bit-exact round trip",
                  ease((t - A[5]) / 0.6), title_col=CYAN)
        return im
    text_a(im, (96, 84), "The price: one extra bit", f_big, FG,
           ease((t - A[6]) / 0.6))
    _chip(im, dr, (190, 230, 1090, 360), "Chroma Range Grows by One Bit",
          "Co and Cg each need one extra bit of range",
          ease((t - A[6]) / 0.6))
    _chip(im, dr, (190, 420, 1090, 550), "In Exchange: a Lossless Round Trip",
          "No divides, no floats, no drift", ease((t - A[6] - 0.5) / 0.6),
          title_col=CYAN)
    return im

# ==================================================================
# BEAT 4 — Where the Transform Landed
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    if t < A[2]:
        text_a(im, (96, 84), "In their tests, it beat YCbCr", f_big, FG,
               ease((t - HDR_CLEAR) / 0.8))
        text_a(im, (96, 220), "YCbCr", f_lab, FG, 1.0)
        dr.rounded_rectangle([300, 196, 700, 244], 10, fill=MUT)
        text_a(im, (726, 220), "Reference", f_sm, MUT, 1.0, anchor="lm")
        text_a(im, (96, 330), "YCoCg", f_lab, GOLD, 1.0)
        if t >= A[1]:
            dr.rounded_rectangle([300, 306, 940, 354], 10, fill=GOLD)
            text_a(im, (966, 330), "+0.5 dB", F(FB, 28), GOLD, 1.0,
                   anchor="lm")
        _chip(im, dr, (250, 460, 1030, 562), "Coding Gain, Authors' Tests",
              "At much lower computational cost", ease((t - A[1]) / 0.6))
        return im
    if t < A[4]:
        text_a(im, (96, 84), "Where versions of it landed", f_big, FG,
               ease((t - A[2]) / 0.6))
        _chip(im, dr, (110, 190, 620, 292), "HD Photo → JPEG XR",
              "The format built on it", ease((t - A[2]) / 0.6))
        _chip(im, dr, (660, 190, 1170, 292), "H.264-Era Tools",
              "Video coding of the same years", ease((t - A[2] - 0.5) / 0.6),
              title_col=CYAN)
        w_tex = word_start(4, 3, 10)   # "texture"
        w_fb = word_start(4, 3, 13)    # "frame-buffer"
        if t >= w_tex:
            _chip(im, dr, (110, 360, 620, 462), "Texture Compression",
                  "Cheap splits in graphics hardware",
                  ease((t - w_tex) / 0.6), title_col=GREEN)
        if t >= w_fb:
            _chip(im, dr, (660, 360, 1170, 462), "Frame-Buffer Compression",
                  "Saving memory bandwidth", ease((t - w_fb) / 0.6),
                  title_col=GREEN)
        return im
    if t < A[6]:
        text_a(im, (96, 84), "Television kept YCbCr", f_big, FG,
               ease((t - A[4]) / 0.6))
        _chip(im, dr, (190, 220, 1090, 350), "YCbCr Stayed on Television",
              "That empire was already built", ease((t - A[4]) / 0.6))
        if t >= A[5]:
            _chip(im, dr, (190, 410, 1090, 540),
                  "YCoCg Went to Work in Machines",
                  "Wherever a picture must be squeezed exactly",
                  ease((t - A[5]) / 0.6), title_col=CYAN)
        return im
    panel_box(dr, [190, 170, 1090, 430])
    text_a(im, (640, 262), "The Atlas Closes", F(FB, 54), GOLD,
           ease((t - A[6]) / 0.7), anchor="mm")
    text_a(im, (640, 340), "Fourteen ways of writing color down", f_lab, FG,
           ease((t - A[6] - 0.3) / 0.7), anchor="mm")
    text_a(im, (640, 392), "Color Spaces and Models — Episodes 120 to 133",
           f_sm, MUT, ease((t - A[6] - 0.5) / 0.7), anchor="mm")
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 640, "What do we keep, and what do we dare to throw away?",
                  ease((t - A[7]) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
