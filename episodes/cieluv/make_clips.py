"""Animated clips for the CIELUV episode — What is CIELUV? (1280x720),
Episode 121, second episode of the Color Spaces and Models atlas.

Created Dec 30, 2026, following the CIELAB pilot's pattern. Four beats
rendered at FULL segment length (no looping in the build), 30 fps true
unique frames, timed from the ASR sentence anchors in timings.json.
Flat 2D computed diagrams (the Dec 28, 2026 standard): every color and
curve on screen is a REAL conversion — sRGB <-> XYZ <-> Lab <-> Luv
computed in numpy in this file (CIE 15 / ISO/CIE 11664-4 and 11664-5
formulas, D65 white), so the shared L* ramp, the u'v' mixture line,
the curved a*b* mixture path and the curved u*v* caveat path are the
actual transforms, not illustrations of them:

  Beat 1 — the two siblings side by side: one shared L* ramp and the
  identical f(t) bend; Lab's opponent plane vs Luv's chromaticity
  plane; the retired 1964 CIEUVW.
  Beat 2 — the u'v' diagram (spectral locus drawn from the tabulated
  CIE 1931 locus, converted point by point to u'v' — no gamut
  triangle), the u*/v* formulas and the factor 13, then the prize:
  a computed straight mixture line in u'v' against the computed
  curved mixture path in a*b*, and the constant-L* caveat drawn from
  real u*v* mixture points.
  Beat 3 — adaptation: Lab's ratio scaling (computed a*b* positions
  of the same samples under D65 vs D50) vs Luv's translation (every
  u'v' point shifts by the same computed vector); a Delta E*uv ladder
  (1 / 2 / 4 / 8, computed offsets) with a tolerance gate; the
  self-luminous industries.
  Beat 4 — Luv's own hue bend (constant hue angle ray vs a labelled
  schematic of perceived-hue drift; swatches on the ray are real
  conversions), the flat-diagram caveat recalled, and the OKLab
  hand-off.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (12, 12, 16); FG = (240, 240, 235); MUT = (172, 172, 168)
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
TAIL_PAD = {1: 0.32, 2: 0.14, 3: 0.29}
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
    if alpha <= 0: return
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
# REAL color math (CIE 15 / ISO/CIE 11664-4 and -5), D65 + D50
# ==================================================================
M_SRGB2XYZ = np.array([
    [0.41239080, 0.35758434, 0.18048079],
    [0.21263901, 0.71516868, 0.07219232],
    [0.01933082, 0.11919478, 0.95053215]])
M_XYZ2SRGB = np.linalg.inv(M_SRGB2XYZ)
WHITE = {"D65": np.array([0.950489, 1.0, 1.088840]),
         "D50": np.array([0.964212, 1.0, 0.825188])}
DELTA = 6.0 / 29.0

def _f(t):
    t = np.asarray(t, dtype=np.float64)
    return np.where(t > DELTA ** 3, np.cbrt(t),
                    t / (3 * DELTA ** 2) + 4.0 / 29.0)

def _f_inv(ft):
    ft = np.asarray(ft, dtype=np.float64)
    return np.where(ft > DELTA, ft ** 3,
                    3 * DELTA ** 2 * (ft - 4.0 / 29.0))

def _Lstar(Y, white="D65"):
    return 116 * _f(np.asarray(Y, dtype=np.float64) / WHITE[white][1]) - 16

def xyz_to_lab(xyz, white="D65"):
    r = np.asarray(xyz, dtype=np.float64) / WHITE[white]
    fx, fy, fz = _f(r[..., 0]), _f(r[..., 1]), _f(r[..., 2])
    return np.stack([116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)],
                    axis=-1)

def xyz_to_uv(xyz):
    """(u', v') chromaticity of XYZ triples."""
    xyz = np.asarray(xyz, dtype=np.float64)
    den = xyz[..., 0] + 15 * xyz[..., 1] + 3 * xyz[..., 2]
    return np.stack([4 * xyz[..., 0] / den, 9 * xyz[..., 1] / den], axis=-1)

def xyz_to_luv(xyz, white="D65"):
    xyz = np.asarray(xyz, dtype=np.float64)
    L = _Lstar(xyz[..., 1], white)
    uv = xyz_to_uv(xyz)
    uvn = xyz_to_uv(WHITE[white])
    return np.stack([L, 13 * L * (uv[..., 0] - uvn[0]),
                     13 * L * (uv[..., 1] - uvn[1])], axis=-1)

def luv_to_xyz(luv, white="D65"):
    luv = np.asarray(luv, dtype=np.float64)
    uvn = xyz_to_uv(WHITE[white])
    L = luv[..., 0]
    up = np.where(L > 0, luv[..., 1] / (13 * np.maximum(L, 1e-9)) + uvn[0], uvn[0])
    vp = np.where(L > 0, luv[..., 2] / (13 * np.maximum(L, 1e-9)) + uvn[1], uvn[1])
    Y = _f_inv((L + 16) / 116.0) * WHITE[white][1]
    X = Y * 9 * up / (4 * vp) if np.isscalar(vp) else Y * (9 * up) / (4 * vp)
    Z = Y * (12 - 3 * up - 20 * vp) / (4 * vp)
    return np.stack([X, Y, Z], axis=-1)

def xyz_to_srgb255(xyz):
    lin = np.asarray(xyz, dtype=np.float64) @ M_XYZ2SRGB.T
    srgb = np.where(lin <= 0.0031308, 12.92 * lin,
                    1.055 * np.power(np.clip(lin, 0, None), 1 / 2.4) - 0.055)
    return tuple(int(round(c)) for c in
                 np.clip(srgb, 0, 1) * 255)

def srgb255_to_xyz(rgb):
    lin = np.array([c / 255.0 for c in rgb], dtype=np.float64)
    lin = np.where(lin <= 0.04045, lin / 12.92,
                   ((lin + 0.055) / 1.055) ** 2.4)
    return lin @ M_SRGB2XYZ.T

def luv_swatch(luv, white="D65"):
    xyz = luv_to_xyz(np.array(luv, dtype=np.float64), white)
    lin = xyz @ M_XYZ2SRGB.T
    in_g = bool(np.all(lin >= -1e-9) and np.all(lin <= 1 + 1e-9))
    return xyz_to_srgb255(xyz), in_g

def gray_from_Y(Y):
    return xyz_to_srgb255(np.array([0.950489 * Y, Y, 1.088840 * Y]))

def _swatch(dr, box, rgb, edge=EDGE, width=2):
    dr.rounded_rectangle(box, 10, fill=rgb, outline=edge, width=width)

# CIE 1931 spectral locus (x, y), tabulated every 20 nm — converted to
# u'v' point by point in the beat 2 diagram. The locus is drawn as the
# locus (plus the line of purples closing it), never a gamut triangle.
LOCUS_XY = [(0.1741, 0.0050), (0.1738, 0.0049), (0.1714, 0.0051),
            (0.1644, 0.0109), (0.1440, 0.0297), (0.0913, 0.1327),
            (0.0082, 0.5384), (0.0743, 0.8338), (0.2296, 0.7543),
            (0.3731, 0.6245), (0.5125, 0.4866), (0.6270, 0.3725),
            (0.6915, 0.3083), (0.7190, 0.2809), (0.7300, 0.2700),
            (0.7334, 0.2666), (0.7347, 0.2653)]

def xy_to_uv(x, y):
    den = -2 * x + 12 * y + 3
    return (4 * x / den, 9 * y / den)

LOCUS_UV = [xy_to_uv(x, y) for x, y in LOCUS_XY]
WHITE_UV = {w: tuple(xyz_to_uv(WHITE[w])) for w in WHITE}

# Two lights used across beats 2 and 4 (real sRGB sources).
LIGHT_A = srgb255_to_xyz((255, 140, 0))    # amber
LIGHT_B = srgb255_to_xyz((0, 120, 255))    # blue

def _mix_xyz(a, b, u):
    return a * (1 - u) + b * u

# ==================================================================
# BEAT 1 — The Sibling Built for Light
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Two siblings, one lightness",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        # one shared L* ramp (identical in Lab and Luv — same numbers)
        for i in range(9):
            L = 8 + i * 10.5
            lab = np.array([L, 0.0, 0.0])
            # gray via Lab inverse is identical for Luv at u*=v*=0
            Y = float(_f_inv((L + 16) / 116.0))
            x = 96 + i * 122
            _swatch(dr, [x, 210, x + 106, 316], gray_from_Y(Y))
            text_a(im, (x + 53, 340), f"L* {L:.0f}", f_sm, MUT, 1.0,
                   anchor="mm")
        _chip(im, dr, (96, 420, 590, 520), "CIELAB",
              "For paint, print and surfaces", 1.0)
        if t >= A[1]:
            _chip(im, dr, (690, 420, 1184, 520), "CIELUV",
                  "For colors that make their own light",
                  ease((t - A[1]) / 0.6), title_col=CYAN)
        return im
    if t < A[4]:
        text_a(im, (96, 84), "The same L* — the identical bend",
               f_big, FG, ease((t - A[2]) / 0.6))
        ox, oy, sx, sy = 200, 580, 700, 400
        dr.line([ox, oy, ox + sx, oy], fill=MUT, width=2)
        dr.line([ox, oy, ox, oy - sy], fill=MUT, width=2)
        text_a(im, (ox + sx / 2, oy + 36), "Y / Yn — luminance over its white",
               f_sm, MUT, 1.0, anchor="mm")
        text_a(im, (ox - 24, oy - sy), "f(t)", f_lab, FG, 1.0, anchor="rm")
        tt = np.linspace(0.0005, 1.0, 240)
        fv = _f(tt)
        pts = [(ox + sx * float(a), oy - sy * float(b) / 1.05)
               for a, b in zip(tt, fv)]
        dr.line(pts, fill=GOLD, width=5)
        panel_box(dr, [950, 210, 1210, 400])
        text_a(im, (1080, 258), "L* =", F(FB, 34), FG, 1.0, anchor="mm")
        text_a(im, (1080, 306), "116 f(Y/Yn) − 16", F(FB, 26), GOLD, 1.0,
               anchor="mm")
        text_a(im, (1080, 356), "Identical in Lab and Luv", f_sm, MUT, 1.0,
               anchor="mm")
        return im
    # sideways differs: opponent plane vs chromaticity plane
    text_a(im, (96, 84), "Sideways, everything differs",
           f_big, FG, ease((t - A[4]) / 0.6))
    # Lab side: opponent cross with a computed hue ring
    cx, cy, sc = 320, 420, 2.6
    dr.line([cx - 200, cy, cx + 200, cy], fill=MUT, width=2)
    dr.line([cx, cy - 180, cx, cy + 180], fill=MUT, width=2)
    text_a(im, (cx, 190), "Lab: opponent axes a*, b*", f_lab, GOLD, 1.0,
           anchor="mm")
    for k in range(24):
        ang = 2 * math.pi * k / 24
        lab = np.array([55.0, 48 * math.cos(ang), 48 * math.sin(ang)])
        # Lab -> XYZ -> sRGB via the pilot's route (recompute inline)
        fy = (lab[0] + 16) / 116.0
        fx, fz = fy + lab[1] / 500.0, fy - lab[2] / 200.0
        xyz = np.array([float(_f_inv(fx)), float(_f_inv(fy)),
                        float(_f_inv(fz))]) * WHITE["D65"]
        rgb = xyz_to_srgb255(xyz)
        x, y = cx + sc * lab[1], cy - sc * lab[2]
        dr.ellipse([x - 10, y - 10, x + 10, y + 10], fill=rgb, outline=FG,
                   width=1)
    # Luv side: the same ring lights plotted in u'v' (computed)
    text_a(im, (880, 190), "Luv: the chromaticity plane u', v'", f_lab,
           CYAN, 1.0, anchor="mm")
    def uvp(uv):
        return (880 + (uv[0] - 0.21) * 1600, 400 - (uv[1] - 0.45) * 1600)
    for k in range(24):
        ang = 2 * math.pi * k / 24
        lab = np.array([55.0, 48 * math.cos(ang), 48 * math.sin(ang)])
        fy = (lab[0] + 16) / 116.0
        fx, fz = fy + lab[1] / 500.0, fy - lab[2] / 200.0
        xyz = np.array([float(_f_inv(fx)), float(_f_inv(fy)),
                        float(_f_inv(fz))]) * WHITE["D65"]
        uv = xyz_to_uv(xyz)
        x, y = uvp(uv)
        if 640 < x < 1230 and 200 < y < 665:
            dr.ellipse([x - 10, y - 10, x + 10, y + 10],
                       fill=xyz_to_srgb255(xyz), outline=FG, width=1)
    wx, wy = uvp(WHITE_UV["D65"])
    dr.ellipse([wx - 7, wy - 7, wx + 7, wy + 7], fill=FG, outline=GOLD,
               width=2)
    text_a(im, (wx + 16, wy), "white", f_sm, MUT, 1.0)
    if t >= A[5]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 640, "CIEUVW (1964) — retired: its diagram warped mixtures",
                  ease((t - A[5]) / 0.6))
    return im

# ==================================================================
# BEAT 2 — Straight Lines for Mixtures
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    # diagram geometry: u' in [0, 0.65], v' in [0, 0.62] -> panel
    ox, oy, sc = 150, 650, 900.0
    def P(uv):
        return (ox + uv[0] * sc, oy - uv[1] * sc)
    if t < A[2]:
        text_a(im, (96, 84), "The 1976 chromaticity diagram: u' and v'",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        dr.line([ox, oy, ox + 0.65 * sc, oy], fill=MUT, width=2)
        dr.line([ox, oy, ox, oy - 0.62 * sc], fill=MUT, width=2)
        text_a(im, (ox + 0.65 * sc, oy + 34), "u'", f_lab, FG, 1.0,
               anchor="mm")
        text_a(im, (ox - 30, oy - 0.62 * sc), "v'", f_lab, FG, 1.0,
               anchor="rm")
        pts = [P(uv) for uv in LOCUS_UV]
        u = clamp((t - 0.4) / 6.0)
        k = max(2, int(len(pts) * ease(u)))
        dr.line(pts[:k], fill=CYAN, width=4)
        if k >= len(pts):
            dr.line([pts[-1], pts[0]], fill=PURPLE, width=3)
            text_a(im, (P((0.30, 0.10))[0], P((0.30, 0.10))[1]),
                   "Line of purples", f_sm, PURPLE, 1.0, anchor="mm")
        wx, wy = P(WHITE_UV["D65"])
        dr.ellipse([wx - 8, wy - 8, wx + 8, wy + 8], fill=FG, outline=GOLD,
                   width=2)
        text_a(im, (wx + 18, wy - 6), "D65 white", f_sm, FG, 1.0)
        for light, nm, col in ((LIGHT_A, "Amber light", GOLD),
                               (LIGHT_B, "Blue light", BLUE)):
            x, y = P(tuple(xyz_to_uv(light)))
            dr.ellipse([x - 11, y - 11, x + 11, y + 11],
                       fill=xyz_to_srgb255(light), outline=FG, width=2)
            text_a(im, (x + 20, y - 8), nm, f_sm, col, 1.0)
        if t >= A[1]:
            _chip(im, dr, (700, 150, 1210, 238), "u' = 4X / (X + 15Y + 3Z)",
                  "", ease((t - A[1]) / 0.6), title_col=CYAN)
            _chip(im, dr, (700, 262, 1210, 350), "v' = 9Y / (X + 15Y + 3Z)",
                  "", ease((t - A[1] - 0.5) / 0.6), title_col=CYAN)
        return im
    if t < A[4]:
        text_a(im, (96, 84), "Coordinates measured from the white",
               f_big, FG, ease((t - A[2]) / 0.6))
        # u*v* plane: a saturated red at L* 55 (computed)
        luv = np.array([55.0, 120.0, 40.0])
        rgb, _ = luv_swatch(luv)
        cx, cy, s2 = 430, 430, 1.55
        dr.line([cx - 260, cy, cx + 222, cy], fill=MUT, width=2)
        dr.line([cx, cy - 260, cx, cy + 200], fill=MUT, width=2)
        text_a(im, (cx + 234, cy), "+u* red", f_lab, RED, 1.0, anchor="lm")
        text_a(im, (cx - 272, cy), "−u* green", f_lab, GREEN, 1.0,
               anchor="rm")
        text_a(im, (cx, cy - 282), "+v* yellow", f_lab, GOLD, 1.0,
               anchor="mm")
        text_a(im, (cx, cy + 226), "−v* blue", f_lab, BLUE, 1.0,
               anchor="mm")
        x, y = cx + s2 * luv[1], cy - s2 * luv[2]
        dr.line([cx, cy, x, y], fill=GOLD, width=3)
        dr.ellipse([x - 14, y - 14, x + 14, y + 14], fill=rgb, outline=FG,
                   width=2)
        text_a(im, (x - 24, y - 8), "One color, at L* 55", f_sm, FG, 1.0,
               anchor="rm")
        _chip(im, dr, (790, 190, 1210, 278), "u* = 13 L* (u' − u'n)",
              "", ease((t - A[2] - 0.4) / 0.6), title_col=CYAN)
        _chip(im, dr, (790, 302, 1210, 390), "v* = 13 L* (v' − v'n)",
              "", ease((t - A[2] - 0.9) / 0.6), title_col=CYAN)
        if t >= A[3]:
            _chip(im, dr, (790, 430, 1210, 540), "The factor 13",
                  "1/13 in u'v' matches ΔL* of 1",
                  ease((t - A[3]) / 0.6))
        return im
    if t < A[6]:
        text_a(im, (96, 84), "Mix two lights: straight here, curved there",
               f_big, FG, ease((t - A[4]) / 0.6))
        # left: u'v' — the mixture path is a straight segment (computed)
        ox2, oy2, s3 = 90, 560, 780.0
        def P2(uv):
            return (ox2 + uv[0] * s3, oy2 - uv[1] * s3)
        text_a(im, (300, 150), "In u'v': a straight line", f_lab, CYAN, 1.0,
               anchor="mm")
        ua, ub = tuple(xyz_to_uv(LIGHT_A)), tuple(xyz_to_uv(LIGHT_B))
        dr.line([P2(ua), P2(ub)], fill=MUT, width=2)
        for k in range(9):
            u_ = k / 8
            uv = tuple(xyz_to_uv(_mix_xyz(LIGHT_A, LIGHT_B, u_)))
            x, y = P2(uv)
            dr.ellipse([x - 10, y - 10, x + 10, y + 10],
                       fill=xyz_to_srgb255(_mix_xyz(LIGHT_A, LIGHT_B, u_)),
                       outline=FG, width=1)
        # right: a*b* — the same mixtures, computed, and the path curves
        cx, cy, s4 = 920, 380, 2.6
        text_a(im, (920, 150), "In Lab's a*b*: the path curves", f_lab,
               GOLD, 1.0, anchor="mm")
        dr.line([cx - 240, cy, cx + 240, cy], fill=MUT, width=2)
        dr.line([cx, cy - 200, cx, cy + 200], fill=MUT, width=2)
        pts = []
        for k in range(25):
            u_ = k / 24
            lab = xyz_to_lab(_mix_xyz(LIGHT_A, LIGHT_B, u_))
            pts.append((cx + s4 * lab[1], cy - s4 * lab[2]))
        dr.line(pts, fill=PURPLE, width=4)
        for k in range(9):
            u_ = k / 8
            lab = xyz_to_lab(_mix_xyz(LIGHT_A, LIGHT_B, u_))
            x, y = cx + s4 * lab[1], cy - s4 * lab[2]
            dr.ellipse([x - 10, y - 10, x + 10, y + 10],
                       fill=xyz_to_srgb255(_mix_xyz(LIGHT_A, LIGHT_B, u_)),
                       outline=FG, width=1)
        if t >= A[5]:
            _paste_band(im, ease((t - A[5]) / 0.6))
            _band_fit(im, 640, "The geometry additive mixing actually follows",
                      ease((t - A[5]) / 0.6))
        return im
    # the caveat: same lights, different lightness — u*v* path curves
    text_a(im, (96, 84), "The warning: straight only at constant L*",
           f_big, FG, ease((t - A[6]) / 0.6))
    dim_B = LIGHT_B * 0.22   # same chromaticity, far lower lightness
    cx, cy, s5 = 620, 400, 1.35
    dr.line([cx - 420, cy, cx + 460, cy], fill=MUT, width=2)
    dr.line([cx, cy - 270, cx, cy + 240], fill=MUT, width=2)
    text_a(im, (cx + 472, cy), "u*", f_lab, FG, 1.0, anchor="lm")
    text_a(im, (cx, cy - 292), "v*", f_lab, FG, 1.0, anchor="mm")
    la = xyz_to_luv(LIGHT_A); lb = xyz_to_luv(dim_B)
    pa = (cx + s5 * la[1], cy - s5 * la[2])
    pb = (cx + s5 * lb[1], cy - s5 * lb[2])
    # ghost: the straight segment the flat diagram promises
    for k in range(21):
        u_ = k / 20
        x = pa[0] + (pb[0] - pa[0]) * u_
        y = pa[1] + (pb[1] - pa[1]) * u_
        if k % 2 == 0:
            dr.ellipse([x - 3, y - 3, x + 3, y + 3], fill=MUT)
    text_a(im, ((pa[0] + pb[0]) / 2, min(pa[1], pb[1]) - 34),
           "The flat diagram's promise", f_sm, MUT, 1.0, anchor="mm")
    pts = []
    for k in range(25):
        u_ = k / 24
        lv = xyz_to_luv(_mix_xyz(LIGHT_A, dim_B, u_))
        pts.append((cx + s5 * lv[1], cy - s5 * lv[2]))
    dr.line(pts, fill=RED, width=4)
    for k in range(9):
        u_ = k / 8
        m = _mix_xyz(LIGHT_A, dim_B, u_)
        lv = xyz_to_luv(m)
        x, y = cx + s5 * lv[1], cy - s5 * lv[2]
        dr.ellipse([x - 10, y - 10, x + 10, y + 10],
                   fill=xyz_to_srgb255(m), outline=FG, width=1)
    text_a(im, (pa[0] + 18, pa[1] - 10),
           f"Amber, L* {la[0]:.0f}", f_sm, GOLD, 1.0)
    text_a(im, (pb[0] + 18, pb[1] - 10),
           f"Blue dimmed, L* {lb[0]:.0f}", f_sm, BLUE, 1.0)
    _paste_band(im, ease((t - A[6] - 1.2) / 0.6) if t >= A[6] + 1.2 else 0.0)
    if t >= A[6] + 1.2:
        _band_fit(im, 640, "Different lightness — and the path curves",
                  ease((t - A[6] - 1.2) / 0.6))
    return im

# ==================================================================
# BEAT 3 — Adaptation by Translation
# ==================================================================
_SAMPLES = [(255, 90, 60), (60, 200, 90), (70, 110, 240), (240, 200, 60)]

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Lab adapts by ratio: a scaling",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        cx, cy, s = 620, 410, 2.7
        dr.line([cx - 330, cy, cx + 330, cy], fill=MUT, width=2)
        dr.line([cx, cy - 250, cx, cy + 230], fill=MUT, width=2)
        text_a(im, (cx, 150), "The same samples in a*b*, under two whites",
               f_sm, MUT, 1.0, anchor="mm")
        for rgb in _SAMPLES:
            xyz = srgb255_to_xyz(rgb)
            l65 = xyz_to_lab(xyz, "D65"); l50 = xyz_to_lab(xyz, "D50")
            x1, y1 = cx + s * l65[1], cy - s * l65[2]
            x2, y2 = cx + s * l50[1], cy - s * l50[2]
            dr.line([x1, y1, x2, y2], fill=GOLD, width=3)
            dr.ellipse([x1 - 12, y1 - 12, x1 + 12, y1 + 12], fill=rgb,
                       outline=CYAN, width=3)
            dr.ellipse([x2 - 12, y2 - 12, x2 + 12, y2 + 12], fill=rgb,
                       outline=GOLD, width=3)
        text_a(im, (250, 640), "Ring: D65", f_sm, CYAN, 1.0, anchor="mm")
        text_a(im, (990, 640), "Ring: D50 — every point moves differently",
               f_sm, GOLD, 1.0, anchor="mm")
        _chip(im, dr, (90, 168, 520, 276), "X/Xn, Y/Yn, Z/Zn",
              "Divide each by its white", ease((t - A[1]) / 0.6) if t >= A[1] else 0.0)
        return im
    if t < A[3]:
        text_a(im, (96, 84), "Luv adapts by translation: one shift for all",
               f_big, FG, ease((t - A[2]) / 0.6))
        ox, oy, sc = 320, 640, 950.0
        def P(uv):
            return (ox + (uv[0] - 0.05) * sc, oy - (uv[1] - 0.10) * sc)
        w65 = WHITE_UV["D65"]; w50 = WHITE_UV["D50"]
        dv = (w50[0] - w65[0], w50[1] - w65[1])
        for rgb in _SAMPLES:
            uv = tuple(xyz_to_uv(srgb255_to_xyz(rgb)))
            x1, y1 = P(uv)
            x2, y2 = P((uv[0] + dv[0], uv[1] + dv[1]))
            dr.line([x1, y1, x2, y2], fill=CYAN, width=3)
            dr.ellipse([x1 - 12, y1 - 12, x1 + 12, y1 + 12], fill=rgb,
                       outline=FG, width=2)
            dr.ellipse([x2 - 12, y2 - 12, x2 + 12, y2 + 12], fill=rgb,
                       outline=CYAN, width=3)
        wx, wy = P(w65)
        dr.ellipse([wx - 8, wy - 8, wx + 8, wy + 8], fill=FG, outline=GOLD,
                   width=2)
        text_a(im, (wx + 18, wy - 8), "White", f_sm, FG, 1.0)
        _chip(im, dr, (700, 150, 1200, 262), "u' − u'n, v' − v'n",
              "Subtract the white — a Judd-type shift",
              ease((t - A[2] - 0.6) / 0.6), title_col=CYAN)
        _paste_band(im, ease((t - A[2] - 1.4) / 0.6) if t >= A[2] + 1.4 else 0.0)
        if t >= A[2] + 1.4:
            _band_fit(im, 640, "Every point moves by the same vector",
                      ease((t - A[2] - 1.4) / 0.6))
        return im
    if t < A[4]:
        text_a(im, (96, 84), "A difference is one number again: ΔE*uv",
               f_big, FG, ease((t - A[3]) / 0.6))
        ref = np.array([55.0, 95.0, 30.0])
        rgb, _ = luv_swatch(ref)
        _swatch(dr, [110, 250, 300, 440], rgb)
        text_a(im, (205, 486), "Reference", f_lab, FG, 1.0, anchor="mm")
        for i, de in enumerate([1, 2, 4, 8]):
            lv = ref + np.array([0.0, de * 0.8, de * 0.6])
            rgb, _ = luv_swatch(lv)
            x = 390 + i * 215
            _swatch(dr, [x, 250, x + 170, 440], rgb)
            text_a(im, (x + 85, 486), f"ΔE {de}", F(FB, 30), GOLD, 1.0,
                   anchor="mm")
        gx = 390 + 2 * 215 - 24
        dr.line([gx, 210, gx, 520], fill=RED, width=4)
        text_a(im, (gx, 176), "Tolerance: ΔE ≤ 2", f_lab, RED, 1.0,
               anchor="mm")
        return im
    # where it wins: self-luminous color
    text_a(im, (96, 84), "Built for colors that make their own light",
           f_big, FG, ease((t - A[4]) / 0.6))
    w_s = word_start(3, 4, 11)    # "screens,"
    w_t = word_start(3, 4, 12)    # "television"
    w_l = word_start(3, 4, 14)    # "lighting,"
    w_lab = word_start(3, 4, 21)  # "Lab"
    chips = [(w_s, (80, 210, 400, 320), "Screens", "Displays and monitors"),
             (w_t, (440, 210, 760, 320), "Television", "Broadcast color"),
             (w_l, (800, 210, 1120, 320), "Lighting", "Lamps and stages")]
    for w0, box, ti, su in chips:
        if t >= w0:
            _chip(im, dr, box, ti, su, ease((t - w0) / 0.6), title_col=CYAN)
    if t >= w_lab:
        _chip(im, dr, (330, 420, 950, 520), "Lab keeps surfaces and print",
              "", ease((t - w_lab) / 0.6))
    return im

# ==================================================================
# BEAT 4 — Differently Uniform
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Its hue lines bend too",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        cx, cy, sc = 420, 430, 1.35
        dr.line([cx - 60, cy, cx + 330, cy], fill=MUT, width=2)
        dr.line([cx, cy + 60, cx, cy - 330], fill=MUT, width=2)
        text_a(im, (cx + 345, cy), "+u*", f_sm, MUT, 1.0, anchor="lm")
        text_a(im, (cx, cy - 352), "−v* (blue)", f_sm, BLUE, 1.0,
               anchor="mm")
        ang = math.radians(275)
        x1 = cx + sc * 150 * math.cos(ang); y1 = cy - sc * 150 * math.sin(ang)
        dr.line([cx, cy, x1, y1], fill=CYAN, width=3)
        text_a(im, (x1 + 14, y1), "Constant hue angle", f_sm, CYAN, 1.0)
        pts = []
        for k in range(41):
            c = k / 40 * 150
            bend = 34 * (c / 150) ** 2
            a_ = c * math.cos(ang) + bend
            b_ = c * math.sin(ang)
            pts.append((cx + sc * a_, cy - sc * b_))
        dr.line(pts, fill=PURPLE, width=4)
        text_a(im, (pts[-1][0] + 16, pts[-1][1] + 6),
               "Constant perceived hue (schematic)", f_sm, PURPLE, 1.0)
        for c in (45, 85, 125):
            luv = np.array([50.0, c * math.cos(ang), c * math.sin(ang)])
            rgb, _ = luv_swatch(luv)
            x, y = cx + sc * luv[1], cy - sc * luv[2]
            dr.ellipse([x - 13, y - 13, x + 13, y + 13], fill=rgb,
                       outline=FG, width=1)
        panel_box(dr, [850, 210, 1210, 430])
        text_a(im, (1030, 262), "Differently uniform", f_lab, GOLD, 1.0,
               anchor="mm")
        text_a(im, (1030, 322), "Not more uniform —", f_sm, MUT, 1.0,
               anchor="mm")
        text_a(im, (1030, 352), "uniform in another way", f_sm, MUT, 1.0,
               anchor="mm")
        if t >= A[1]:
            text_a(im, (1030, 398), "Equal steps still drift", f_sm, FG,
                   ease((t - A[1]) / 0.6), anchor="mm")
        return im
    if t < A[4]:
        text_a(im, (96, 84), "The split that held for decades",
               f_big, FG, ease((t - A[2]) / 0.6))
        _chip(im, dr, (110, 220, 590, 340), "CIELAB",
              "For the surfaces you hold", ease((t - A[2]) / 0.6))
        _chip(im, dr, (690, 220, 1170, 340), "CIELUV",
              "For the lights you watch", ease((t - A[3]) / 0.6)
              if t >= A[3] else 0.0, title_col=CYAN)
        if t >= A[3]:
            _paste_band(im, ease((t - A[3] - 0.8) / 0.6))
            _band_fit(im, 640, "The flat diagram is straight — the space is not",
                      ease((t - A[3] - 0.8) / 0.6))
        return im
    # the OKLab hand-off
    text_a(im, (96, 84), "What came next", f_big, FG,
           ease((t - A[4]) / 0.6))
    _chip(im, dr, (340, 230, 940, 350), "OKLab",
          "2020 — modern data, the opponent shape kept",
          ease((t - A[4]) / 0.6), title_col=PURPLE)
    if t >= A[5]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 640, "That space is OKLab — and it is next",
                  ease((t - A[5]) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
