"""Animated clips for the OKLab episode — What is OKLab? (1280x720),
Episode 122, in the Color Spaces and Models atlas.

Created Dec 30, 2026, from scratch under the owner's atlas commission,
following the CIELAB (Ep120) pilot pattern. Four beats rendered at
FULL segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json. Flat 2D
computed diagrams (the Dec 28, 2026 standard): every color on screen
is a REAL conversion — OKLab is computed in numpy in this file from
Björn Ottosson's December 2020 matrices (M1: linear sRGB -> LMS,
signed cube root, M2: LMS' -> Lab), and the CIELAB comparison ramp
uses the real CIE 15 / ISO/CIE 11664-4 transform, so the blue drift
(and its absence) on screen is the actual math, not an illustration:

  Beat 1 — the committee pattern vs one December 2020 blog post.
  Beat 2 — the pipeline computed live on a real color: linear sRGB
  -> M1 -> LMS -> signed cube root (curve drawn from the real
  function, negatives included) -> M2 -> (L, a, b), with the L / a /
  b axes rendered as real OKLab sweeps.
  Beat 3 — constant-hue rising-chroma ramps computed in CIELAB
  (drifts purple) and in OKLab (stays blue); the fitting targets
  (CAM16, IPT / Ebner and Fairchild); an OKLab-mixed gradient vs an
  sRGB-mixed one, both computed.
  Beat 4 — image-processing uses on their spoken words; CSS Color 4
  oklab()/oklch() code with swatches computed from the exact values
  printed; the polar spin into OKLCH for the hand-off.
"""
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
TAIL_PAD = {1: 0.29, 2: 0.53, 3: 0.32}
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

def _swatch(dr, box, rgb, edge=EDGE, width=2):
    dr.rounded_rectangle(box, 10, fill=rgb, outline=edge, width=width)

# ==================================================================
# REAL color math — OKLab (Ottosson, Dec 2020) + CIELAB (CIE 15)
# ==================================================================
M1 = np.array([
    [0.4122214708, 0.5363325363, 0.0514459929],
    [0.2119034982, 0.6806995451, 0.1073969566],
    [0.0883024619, 0.2817188376, 0.6299787005]])
M2 = np.array([
    [0.2104542553, 0.7936177850, -0.0040720468],
    [1.9779984951, -2.4285922050, 0.4505937099],
    [0.0259040371, 0.7827717662, -0.8086757660]])
M1_INV = np.linalg.inv(M1)
M2_INV = np.linalg.inv(M2)

def _cbrt_signed(x):
    return np.sign(x) * np.abs(x) ** (1.0 / 3.0)

def srgb_encode(lin):
    lin = np.asarray(lin, dtype=np.float64)
    return np.where(lin <= 0.0031308, 12.92 * lin,
                    1.055 * np.power(np.clip(lin, 0, None), 1 / 2.4) - 0.055)

def srgb_decode(enc):
    enc = np.asarray(enc, dtype=np.float64)
    return np.where(enc <= 0.04045, enc / 12.92,
                    ((enc + 0.055) / 1.055) ** 2.4)

def lin_to_255(lin):
    return tuple(int(round(c)) for c in np.clip(srgb_encode(lin), 0, 1) * 255)

def oklab_from_lin(lin):
    lms = np.asarray(lin, dtype=np.float64) @ M1.T
    return _cbrt_signed(lms) @ M2.T

def lin_from_oklab(lab):
    lms_ = np.asarray(lab, dtype=np.float64) @ M2_INV.T
    return (lms_ ** 3) @ M1_INV.T

def oklab_swatch(lab):
    """(rgb255, in_gamut) for an OKLab triple."""
    lin = lin_from_oklab(np.array(lab, dtype=np.float64))
    in_g = bool(np.all(lin >= -1e-9) and np.all(lin <= 1 + 1e-9))
    return lin_to_255(lin), in_g

# CIELAB (for the beat-3 comparison ramp), D65 — CIE 15 formulas.
M_SRGB2XYZ = np.array([
    [0.41239080, 0.35758434, 0.18048079],
    [0.21263901, 0.71516868, 0.07219232],
    [0.01933082, 0.11919478, 0.95053215]])
M_XYZ2SRGB = np.linalg.inv(M_SRGB2XYZ)
WHITE_D65 = np.array([0.950489, 1.0, 1.088840])
DELTA = 6.0 / 29.0

def _f_lab(t):
    t = np.asarray(t, dtype=np.float64)
    return np.where(t > DELTA ** 3, np.cbrt(t),
                    t / (3 * DELTA ** 2) + 4.0 / 29.0)

def _f_lab_inv(ft):
    ft = np.asarray(ft, dtype=np.float64)
    return np.where(ft > DELTA, ft ** 3,
                    3 * DELTA ** 2 * (ft - 4.0 / 29.0))

def cielab_swatch(lab):
    lab = np.asarray(lab, dtype=np.float64)
    fy = (lab[..., 0] + 16) / 116.0
    fx = fy + lab[..., 1] / 500.0
    fz = fy - lab[..., 2] / 200.0
    xyz = np.stack([_f_lab_inv(fx), _f_lab_inv(fy), _f_lab_inv(fz)],
                   axis=-1) * WHITE_D65
    lin = xyz @ M_XYZ2SRGB.T
    in_g = bool(np.all(lin >= -1e-9) and np.all(lin <= 1 + 1e-9))
    return lin_to_255(lin), in_g

# The worked example color for beat 2 (encoded sRGB -> linear -> OKLab).
_EX_ENC = np.array([0.25, 0.55, 0.95])
_EX_LIN = srgb_decode(_EX_ENC)
_EX_LMS = _EX_LIN @ M1.T
_EX_LMS_ = _cbrt_signed(_EX_LMS)
_EX_LAB = _EX_LMS_ @ M2.T

# ==================================================================
# BEAT 1 — A Blog Post, Not a Standard
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (96, 84), "Fixing a color space used to take a committee",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        chips = [(A[0], (110, 250, 430, 350), "1976 — CIELAB",
                  "The committee answer"),
                 (A[1], (480, 250, 800, 350), "A Committee",
                  "Working groups and votes"),
                 (A[2], (850, 250, 1170, 350), "A Standard",
                  "Years, by design")]
        for w0, box, ti, su in chips:
            if t >= w0:
                _chip(im, dr, box, ti, su, ease((t - w0) / 0.6),
                      title_col=CYAN)
        text_a(im, (640, 470), "Bend the space until the geometry matches "
               "the eye — then wait for the world to adopt it",
               f_sm, MUT, ease((t - A[0]) / 0.6) if t >= A[0] else 0.0,
               anchor="mm")
        return im
    if t < A[5]:
        panel_box(dr, [240, 160, 1040, 500])
        text_a(im, (640, 226), "December 2020", F(FB, 54), GOLD,
               ease((t - A[3]) / 0.7), anchor="mm")
        text_a(im, (640, 292), "Björn Ottosson", f_big, FG,
               ease((t - A[3] - 0.3) / 0.7), anchor="mm")
        text_a(im, (640, 352), "A Perceptual Color Space for Image Processing",
               f_lab, CYAN, ease((t - A[3] - 0.6) / 0.7), anchor="mm")
        text_a(im, (640, 420), "One blog post — no standard, no working "
               "group, no vote", f_sm, MUT,
               ease((t - A[4]) / 0.6) if t >= A[4] else 0.0, anchor="mm")
        return im
    text_a(im, (96, 84), "It spread the way good code spreads",
           f_big, FG, ease((t - A[5]) / 0.6))
    words = [("Tried", A[5] + 0.6), ("Measured", A[5] + 1.5),
             ("Kept", A[5] + 2.4)]
    for i, (w_, w0) in enumerate(words):
        if t >= w0:
            x = 160 + i * 340
            _chip(im, dr, (x, 260, x + 300, 350), w_, "",
                  ease((t - w0) / 0.6))
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "What he built, and why it works",
                  ease((t - A[6]) / 0.6))
    return im

# ==================================================================
# BEAT 2 — Two Matrices and a Cube Root
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Linear sRGB in — cone responses out",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        _swatch(dr, [110, 250, 330, 470], lin_to_255(_EX_LIN))
        text_a(im, (220, 516), "Linear sRGB", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (220, 552),
               f"{_EX_LIN[0]:.3f}  {_EX_LIN[1]:.3f}  {_EX_LIN[2]:.3f}",
               f_sm, MUT, 1.0, anchor="mm")
        if t >= A[1]:
            text_a(im, (402, 360), "M1 →", F(FB, 40), GOLD,
                   ease((t - A[1]) / 0.5), anchor="mm")
            for i, (nm, v) in enumerate(zip("LMS", _EX_LMS)):
                y = 250 + i * 78
                panel_box(dr, [470, y, 800, y + 62])
                text_a(im, (500, y + 31), nm, F(FB, 28),
                       [RED, GREEN, BLUE][i], 1.0, anchor="lm")
                bw = 200 * clamp(float(v))
                dr.rectangle([560, y + 16, 560 + bw, y + 46],
                             fill=[RED, GREEN, BLUE][i])
                text_a(im, (790, y + 31), f"{v:.3f}", f_sm, FG,
                       ease((t - A[1]) / 0.5), anchor="rm")
            text_a(im, (635, 516), "LMS — long, medium, short cones",
                   f_lab, FG, ease((t - A[1] - 0.4) / 0.6), anchor="mm")
        text_a(im, (1010, 300), "M1 — the first matrix", f_sm, GOLD,
               ease((t - A[1]) / 0.6) if t >= A[1] else 0.0, anchor="mm")
        for r, row in enumerate(M1):
            text_a(im, (1010, 340 + r * 34),
                   "  ".join(f"{v:.4f}" for v in row), F(FR, 20), MUT,
                   ease((t - A[1]) / 0.6) if t >= A[1] else 0.0, anchor="mm")
        return im
    if t < A[4]:
        text_a(im, (96, 84), "The bend: a signed cube root",
               f_big, FG, ease((t - A[2]) / 0.6))
        ox, oy, sx, sy = 640, 390, 460, 230
        dr.line([ox - sx, oy, ox + sx, oy], fill=MUT, width=2)
        dr.line([ox, oy + sy, ox, oy - sy], fill=MUT, width=2)
        xx = np.linspace(-1.0, 1.0, 240)
        yy = _cbrt_signed(xx)
        pts = [(ox + sx * float(a), oy - sy * float(b)) for a, b in zip(xx, yy)]
        dr.line(pts, fill=GOLD, width=5)
        dr.line(pts[:120], fill=RED, width=5)
        text_a(im, (ox - sx + 10, oy + 40), "Negative cone responses",
               f_sm, RED, 1.0)
        text_a(im, (ox + sx - 10, oy - 46), "Cube root, sign carried through",
               f_sm, GOLD, 1.0, anchor="rm")
        if t >= A[3]:
            panel_box(dr, [300, 596, 980, 668])
            text_a(im, (640, 632), "A naive pow(x, 1/3) answers NaN — the "
                   "signed root survives", f_sm, FG,
                   ease((t - A[3]) / 0.6), anchor="mm")
        return im
    if t < A[7]:
        text_a(im, (96, 84), "M2 mixes the bent responses into L, a, b",
               f_big, FG, ease((t - A[4]) / 0.6))
        rows = [("L", f"{_EX_LAB[0]:.3f}", "Lightness — 0 to 1", GOLD),
                ("a", f"{_EX_LAB[1]:+.3f}", "Green to red", GREEN),
                ("b", f"{_EX_LAB[2]:+.3f}", "Blue to yellow", BLUE)]
        for i, (nm, val, sub, col) in enumerate(rows):
            if t >= A[4] + i * 0.35:
                y = 180 + i * 104
                panel_box(dr, [130, y, 700, y + 88])
                text_a(im, (175, y + 44), nm, F(FB, 40), col,
                       ease((t - A[4] - i * 0.35) / 0.5), anchor="mm")
                text_a(im, (250, y + 44), val, F(FB, 34), FG,
                       ease((t - A[4] - i * 0.35) / 0.5), anchor="lm")
                text_a(im, (480, y + 44), sub, f_sm, MUT,
                       ease((t - A[4] - i * 0.35) / 0.5), anchor="lm")
        # the a and b axes as real OKLab sweeps at the example's L
        for i, (lab_fix, vary, nm) in enumerate([
                (np.array([_EX_LAB[0], 0.0, _EX_LAB[2]]), 1, "a sweep"),
                (np.array([_EX_LAB[0], _EX_LAB[1], 0.0]), 2, "b sweep")]):
            y = 200 + i * 190
            for k in range(28):
                v = -0.20 + 0.40 * k / 27
                lab = lab_fix.copy(); lab[vary] = v
                rgb, _ = oklab_swatch(lab)
                x = 790 + k * 15
                dr.rectangle([x, y, x + 14, y + 110], fill=rgb)
            text_a(im, (1000, y + 140), nm, f_sm, MUT, 1.0, anchor="mm")
        return im
    _paste_band(im, ease((t - A[7]) / 0.6))
    _band_fit(im, 610, "Two matrices and a cube root — and it runs "
              "backwards just as cheaply", ease((t - A[7]) / 0.6))
    text_a(im, (640, 300), "sRGB  →  M1  →  Cube Root  →  M2  →  OKLab",
           F(FB, 36), FG, ease((t - A[7]) / 0.6), anchor="mm")
    text_a(im, (640, 356), "Every arrow reverses: the machine is invertible",
           f_lab, MUT, ease((t - A[7] - 0.4) / 0.6), anchor="mm")
    return im

# ==================================================================
# BEAT 3 — Blue Stays Blue
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (96, 84), "Hold the hue fixed — raise the chroma",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        # CIELAB ramp: constant hue angle 272 deg, L* 55, C 8..64
        text_a(im, (96, 176), "CIELAB", f_lab, CYAN, 1.0)
        h = math.radians(272)
        for i, C in enumerate([8, 16, 24, 32, 40, 48, 56, 64]):
            lab = np.array([55.0, C * math.cos(h), C * math.sin(h)])
            rgb, in_g = cielab_swatch(lab)
            x = 96 + i * 136
            _swatch(dr, [x, 216, x + 120, 336], rgb)
            if not in_g:
                text_a(im, (x + 60, 356), "clipped", f_sm, RED, 1.0,
                       anchor="mm")
        text_a(im, (96, 392), "The blue slides toward purple", f_sm, PURPLE,
               ease((t - A[2]) / 0.6) if t >= A[2] else 0.0)
        # OKLab ramp: constant hue angle 264 deg, L 0.62, C 0.03..0.24
        text_a(im, (96, 448), "OKLab", f_lab, GOLD,
               ease((t - A[3] - 0.9) / 0.6) if t >= A[3] - 0.9 else 0.0)
        if t >= A[3] - 0.9:
            h2 = math.radians(264)
            for i, C in enumerate([0.03, 0.06, 0.09, 0.12, 0.15, 0.18,
                                   0.21, 0.24]):
                lab = np.array([0.62, C * math.cos(h2), C * math.sin(h2)])
                rgb, in_g = oklab_swatch(lab)
                x = 96 + i * 136
                _swatch(dr, [x, 488, x + 120, 608], rgb)
                if not in_g:
                    text_a(im, (x + 60, 628), "clipped", f_sm, RED, 1.0,
                           anchor="mm")
        return im
    if t < A[6]:
        text_a(im, (96, 84), "Fitted by numerical optimization",
               f_big, FG, ease((t - A[3]) / 0.6))
        w_cam = word_start(3, 4, 16)   # "CAM16"
        w_ipt = word_start(3, 4, 24)   # "IPT"
        if t >= w_cam:
            _chip(im, dr, (110, 230, 610, 330), "CAM16 Data",
                  "Lightness and chroma targets", ease((t - w_cam) / 0.6))
        if t >= w_ipt:
            _chip(im, dr, (670, 230, 1170, 330), "IPT — Ebner and Fairchild",
                  "Constant-hue measurements", ease((t - w_ipt) / 0.6),
                  title_col=CYAN)
        if t >= A[5]:
            _chip(im, dr, (170, 420, 1110, 510),
                  "Cone Space + Cube Root + Opponent Matrix",
                  "The structure follows IPT", ease((t - A[5]) / 0.6))
        return im
    # computed gradients: OKLab mix vs sRGB mix, red -> blue
    text_a(im, (96, 84), "Gradients cross the middle evenly",
           f_big, FG, ease((t - A[6]) / 0.6))
    c1 = srgb_decode(np.array([0.85, 0.15, 0.10]))
    c2 = srgb_decode(np.array([0.10, 0.30, 0.95]))
    lab1, lab2 = oklab_from_lin(c1), oklab_from_lin(c2)
    for k in range(60):
        u = k / 59
        rgb_ok = lin_to_255(lin_from_oklab(lab1 + (lab2 - lab1) * u))
        rgb_sr = lin_to_255(c1 + (c2 - c1) * u)
        x = 96 + k * 18
        dr.rectangle([x, 220, x + 17, 330], fill=rgb_ok)
        dr.rectangle([x, 420, x + 17, 530], fill=rgb_sr)
    text_a(im, (96, 186), "Mixed in OKLab", f_lab, GOLD, 1.0)
    text_a(im, (96, 386), "Mixed in linear sRGB", f_lab, MUT, 1.0)
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 640, "Blue stays blue", ease((t - A[7]) / 0.6))
    return im

# ==================================================================
# BEAT 4 — Where OKLab Lives Now
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Built for image processing — and used",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        w_g = word_start(4, 1, 0)    # "Gradients,"
        w_b = word_start(4, 1, 1)    # "blending,"
        w_r = word_start(4, 1, 2)    # "resizing,"
        chips = [(w_g, (110, 240, 430, 330), "Gradients", "Even in-between steps"),
                 (w_b, (480, 240, 800, 330), "Blending", "Mixing without mud"),
                 (w_r, (850, 240, 1170, 330), "Resizing", "Resampling color images")]
        for w0, box, ti, su in chips:
            if t >= w0:
                _chip(im, dr, box, ti, su, ease((t - w0) / 0.6))
        c1 = srgb_decode(np.array([0.95, 0.75, 0.15]))
        c2 = srgb_decode(np.array([0.10, 0.55, 0.90]))
        lab1, lab2 = oklab_from_lin(c1), oklab_from_lin(c2)
        for k in range(60):
            u = k / 59
            rgb = lin_to_255(lin_from_oklab(lab1 + (lab2 - lab1) * u))
            x = 96 + k * 18
            dr.rectangle([x, 430, x + 17, 520], fill=rgb)
        text_a(im, (640, 566), "One gradient, mixed in OKLab", f_sm, MUT,
               1.0, anchor="mm")
        return im
    if t < A[5]:
        text_a(im, (96, 84), "The web adopted it outright",
               f_big, FG, ease((t - A[2]) / 0.6))
        panel_box(dr, [130, 180, 1150, 400])
        sw1, _ = oklab_swatch(np.array([0.65, 0.10, -0.12]))
        _h = math.radians(264)
        sw2, _ = oklab_swatch(np.array(
            [0.70, 0.15 * math.cos(_h), 0.15 * math.sin(_h)]))
        _swatch(dr, [170, 206, 290, 286], sw1)
        text_a(im, (320, 246), "color: oklab(0.65 0.10 -0.12);",
               F(FB, 30), FG, 1.0)
        _swatch(dr, [170, 306, 290, 386], sw2)
        text_a(im, (320, 346), "color: oklch(0.70 0.15 264);",
               F(FB, 30), FG, 1.0)
        w_css = word_start(4, 2, 5)    # "CSS"
        w_dt = word_start(4, 2, 18)    # "design"
        w_gl = word_start(4, 2, 21)    # "libraries" (graphics at 20)
        chips = [(w_css, (110, 460, 430, 550), "CSS Color 4",
                  "Native in every browser"),
                 (w_dt, (480, 460, 800, 550), "Design Tools",
                  "Adopted since 2021"),
                 (w_gl, (850, 460, 1170, 550), "Graphics Libraries",
                  "Adopted since 2021")]
        for w0, box, ti, su in chips:
            if t >= w0:
                _chip(im, dr, box, ti, su, ease((t - w0) / 0.6))
        return im
    # the polar spin: a-b plane, radius = chroma, angle = hue
    text_a(im, (96, 84), "Spin the box into polar coordinates",
           f_big, FG, ease((t - A[5]) / 0.6))
    cx, cy, sc = 560, 410, 620.0
    dr.line([cx - 300, cy, cx + 300, cy], fill=MUT, width=2)
    dr.line([cx, cy - 250, cx, cy + 250], fill=MUT, width=2)
    text_a(im, (cx + 312, cy), "+a", f_lab, GREEN, 1.0, anchor="lm")
    text_a(im, (cx, cy - 272), "-b", f_lab, BLUE, 1.0, anchor="mm")
    lab = np.array([0.68, 0.09, -0.13])
    rgb, _ = oklab_swatch(lab)
    px, py = cx + sc * lab[1], cy - sc * lab[2]
    dr.line([cx, cy, px, py], fill=GOLD, width=4)
    dr.ellipse([px - 16, py - 16, px + 16, py + 16], fill=rgb,
               outline=FG, width=2)
    ang = math.degrees(math.atan2(lab[2], lab[1])) % 360
    chroma = float(np.hypot(lab[1], lab[2]))
    text_a(im, (930, 300), f"Chroma {chroma:.3f}", f_lab, GOLD, 1.0,
           anchor="mm")
    text_a(im, (930, 344), f"Hue {ang:.0f}°", f_lab, CYAN, 1.0, anchor="mm")
    if t >= A[6]:
        _chip(im, dr, (830, 480, 1180, 580), "OKLCH",
              "That sibling is next", ease((t - A[6]) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
