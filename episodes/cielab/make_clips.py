"""Animated clips for the CIELAB episode — What is CIELAB? (1280x720),
Episode 120, opening the Color Spaces and Models atlas.

Created Dec 30, 2026, from scratch under the owner's atlas commission.
Four beats rendered at FULL segment length (no looping in the build),
30 fps true unique frames, timed from the ASR sentence anchors in
timings.json. Flat 2D computed diagrams (the Dec 28, 2026 standard):
every color on screen is a REAL conversion — sRGB <-> XYZ <-> Lab is
computed in numpy in this file (CIE 15 / ISO/CIE 11664-4 formulas,
D65 and D50 whites), so the gray ramps, the hue ring, the Delta E
swatch ladder and the two-white readout are the actual transform,
not illustrations of it:

  Beat 1 — equal steps in Y bunch up perceptually; equal steps in
  L* land evenly; the 1976 CIE answer and the bend itself.
  Beat 2 — the reference white (D65 / D50), the f(t) bend drawn from
  the real piecewise function (cube root + linear patch at delta^3),
  the three formulas, then the a*-b* plane with a computed hue ring.
  Beat 3 — a Delta E ladder (1 / 2 / 4 / 8, computed offsets) with a
  tolerance gate; the industries; Lab as the ICC hub.
  Beat 4 — the blue bend (constant hue angle ray vs the measured
  constant-perceived-hue loci, Hung and Berns 1995 — the curve is a
  labelled schematic of published data; the swatches on it are real
  conversions), the same sample under two whites (both readouts
  computed), CIEDE2000, and the sibling hand-off.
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
TAIL_PAD = {1: 0.49, 2: 0.4, 3: 0.45}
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
# REAL color math (CIE 15 / ISO/CIE 11664-4), D65 + D50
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

def xyz_to_lab(xyz, white="D65"):
    r = np.asarray(xyz, dtype=np.float64) / WHITE[white]
    fx, fy, fz = _f(r[..., 0]), _f(r[..., 1]), _f(r[..., 2])
    return np.stack([116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)],
                    axis=-1)

def lab_to_xyz(lab, white="D65"):
    lab = np.asarray(lab, dtype=np.float64)
    fy = (lab[..., 0] + 16) / 116.0
    fx = fy + lab[..., 1] / 500.0
    fz = fy - lab[..., 2] / 200.0
    return np.stack([_f_inv(fx), _f_inv(fy), _f_inv(fz)], axis=-1) \
        * WHITE[white]

def xyz_to_srgb255(xyz):
    lin = np.asarray(xyz, dtype=np.float64) @ M_XYZ2SRGB.T
    srgb = np.where(lin <= 0.0031308, 12.92 * lin,
                    1.055 * np.power(np.clip(lin, 0, None), 1 / 2.4) - 0.055)
    return tuple(int(round(c)) for c in
                 np.clip(srgb, 0, 1) * 255)

def lab_swatch(lab, white="D65"):
    """(rgb255, in_gamut) for a Lab triple."""
    xyz = lab_to_xyz(np.array(lab, dtype=np.float64), white)
    lin = xyz @ M_XYZ2SRGB.T
    in_g = bool(np.all(lin >= -1e-9) and np.all(lin <= 1 + 1e-9))
    return xyz_to_srgb255(xyz), in_g

def gray_from_Y(Y):
    return xyz_to_srgb255(np.array([0.950489 * Y, Y, 1.088840 * Y]))

def _swatch(dr, box, rgb, edge=EDGE, width=2):
    dr.rounded_rectangle(box, 10, fill=rgb, outline=edge, width=width)

# ==================================================================
# BEAT 1 — A Ruler for Color Difference
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Equal steps in XYZ do not look equal",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        # top row: equal steps in Y (relative luminance)
        text_a(im, (96, 190), "Equal steps in Y", f_lab, CYAN, 1.0)
        for i in range(9):
            Y = 0.04 + i * 0.115
            x = 96 + i * 122
            _swatch(dr, [x, 226, x + 106, 332], gray_from_Y(Y))
            text_a(im, (x + 53, 356), f"Y {Y:.2f}", f_sm, MUT, 1.0,
                   anchor="mm")
        # bottom row: equal steps in L*
        text_a(im, (96, 428), "Equal steps in L*", f_lab, GOLD,
               ease((t - A[1]) / 0.6) if t >= A[1] else 0.0)
        if t >= A[1]:
            for i in range(9):
                L = 8 + i * 10.5
                lab = np.array([L, 0.0, 0.0])
                rgb, _ = lab_swatch(lab)
                x = 96 + i * 122
                _swatch(dr, [x, 464, x + 106, 570], rgb)
                text_a(im, (x + 53, 594), f"L* {L:.0f}", f_sm, MUT, 1.0,
                       anchor="mm")
        return im
    if t < A[4]:
        panel_box(dr, [290, 170, 990, 470])
        text_a(im, (640, 262), "CIELAB", F(FB, 88), GOLD,
               ease((t - A[2]) / 0.7), anchor="mm")
        text_a(im, (640, 340), "CIE — International Commission on Illumination",
               f_lab, FG, ease((t - A[2] - 0.3) / 0.7), anchor="mm")
        text_a(im, (640, 392), "1976", F(FB, 40), CYAN,
               ease((t - A[2] - 0.5) / 0.7), anchor="mm")
        if t >= A[3]:
            _paste_band(im, ease((t - A[3]) / 0.6))
            _band_fit(im, 610, "Equal steps, anywhere in the space, were meant to look equally different",
                      ease((t - A[3]) / 0.6))
        return im
    # the bend: f(t) curve drawing itself
    text_a(im, (96, 84), "It bent XYZ — deliberately", f_big, FG,
           ease((t - A[4]) / 0.6))
    ox, oy, sx, sy = 240, 560, 760, 380
    dr.line([ox, oy, ox + sx, oy], fill=MUT, width=2)
    dr.line([ox, oy, ox, oy - sy], fill=MUT, width=2)
    text_a(im, (ox + sx, oy + 34), "ratio in", f_sm, MUT, 1.0, anchor="mm")
    text_a(im, (ox - 26, oy - sy), "bent value out", f_sm, MUT, 1.0,
           anchor="rm")
    tt = np.linspace(0.001, 1.0, 200)
    fv = _f(tt)
    pts = [(ox + sx * float(a), oy - sy * float(b) / 1.05)
           for a, b in zip(tt, fv)]
    u = clamp((t - A[4]) / max(0.1, (A[6] - A[4]) * 0.9))
    k = max(2, int(len(pts) * ease(u)))
    dr.line(pts[:k], fill=GOLD, width=5)
    if t >= A[5]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 640, "…until the geometry matched the eye",
                  ease((t - A[5]) / 0.6))
    return im

# ==================================================================
# BEAT 2 — Three Numbers, One White
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[1]:
        text_a(im, (96, 84), "Start with the light you call white",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        _swatch(dr, [140, 210, 470, 470], (245, 245, 240))
        text_a(im, (305, 510), "Reference white (Xn, Yn, Zn)", f_lab, FG,
               1.0, anchor="mm")
        _chip(im, dr, (620, 230, 1150, 318), "D65",
              "Daylight — for screens", ease((t - A[0] - 0.8) / 0.6))
        _chip(im, dr, (620, 352, 1150, 440), "D50",
              "The printing industry's white",
              ease((t - A[0] - 1.6) / 0.6), title_col=CYAN)
        return im
    if t < A[4]:
        text_a(im, (96, 84), "One bend for all three ratios: the cube root",
               f_big, FG, ease((t - A[1]) / 0.6))
        ox, oy, sx, sy = 200, 580, 700, 400
        dr.line([ox, oy, ox + sx, oy], fill=MUT, width=2)
        dr.line([ox, oy, ox, oy - sy], fill=MUT, width=2)
        text_a(im, (ox + sx / 2, oy + 36), "t — the ratio X/Xn, Y/Yn or Z/Zn",
               f_sm, MUT, 1.0, anchor="mm")
        text_a(im, (ox - 24, oy - sy), "f(t)", f_lab, FG, 1.0, anchor="rm")
        tt = np.linspace(0.0005, 1.0, 240)
        fv = _f(tt)
        pts = [(ox + sx * float(a), oy - sy * float(b) / 1.05)
               for a, b in zip(tt, fv)]
        dr.line(pts, fill=GOLD, width=5)
        # the linear patch near black, blown up in an inset
        panel_box(dr, [950, 170, 1210, 430])
        text_a(im, (1080, 204), "Near black", f_lab, GOLD, 1.0, anchor="mm")
        ix, iy, isx, isy = 985, 385, 190, 130
        dr.line([ix, iy, ix + isx, iy], fill=MUT, width=2)
        dr.line([ix, iy, ix, iy - isy], fill=MUT, width=2)
        tt2 = np.linspace(0.0005, 0.03, 120)
        fv2 = _f(tt2)
        pts2 = [(ix + isx * float(a) / 0.03,
                 iy - isy * (float(b) - 0.13) / 0.20)
                for a, b in zip(tt2, fv2)]
        dr.line(pts2, fill=GOLD, width=4)
        dx = ix + isx * (DELTA ** 3) / 0.03
        dr.line([dx, iy, dx, iy - isy], fill=RED, width=2)
        text_a(im, (1210, 470), "Below δ³ ≈ 0.008856: a straight line",
               f_sm, FG, ease((t - A[3]) / 0.6) if t >= A[3] else 0.0,
               anchor="rm")
        text_a(im, (1210, 502), "Slope 7.787 — the pieces meet exactly",
               f_sm, MUT, ease((t - A[3]) / 0.6) if t >= A[3] else 0.0,
               anchor="rm")
        return im
    if t < A[6]:
        text_a(im, (96, 84), "From the three bent ratios, the coordinates",
               f_big, FG, ease((t - A[4]) / 0.6))
        forms = ["L* = 116 f(Y/Yn) − 16",
                 "a* = 500 [ f(X/Xn) − f(Y/Yn) ]",
                 "b* = 200 [ f(Y/Yn) − f(Z/Zn) ]"]
        for i, s in enumerate(forms):
            if t >= A[4] + i * 0.4:
                panel_box(dr, [150, 190 + i * 120, 830, 282 + i * 120])
                text_a(im, (490, 236 + i * 120), s, F(FB, 36), FG,
                       ease((t - A[4] - i * 0.4) / 0.6), anchor="mm")
        # L* bar 0..100 (real gray conversions)
        for i in range(20):
            L = i * 5.0
            rgb, _ = lab_swatch(np.array([L, 0.0, 0.0]))
            y = 560 - i * 19
            dr.rectangle([950, y - 18, 1090, y], fill=rgb, outline=EDGE)
        text_a(im, (1020, 596), "L* — 0 to 100", f_lab, FG, 1.0,
               anchor="mm")
        return im
    # the a*-b* plane with a computed hue ring at L* 55
    text_a(im, (96, 84), "Two opponent axes", f_big, FG,
           ease((t - A[6]) / 0.6))
    cx, cy, sc = 600, 400, 3.1
    dr.line([cx - 290, cy, cx + 290, cy], fill=MUT, width=2)
    dr.line([cx, cy - 240, cx, cy + 240], fill=MUT, width=2)
    text_a(im, (cx + 300, cy), "+a* red", f_lab, RED, 1.0, anchor="lm")
    text_a(im, (cx - 300, cy), "−a* green", f_lab, GREEN, 1.0, anchor="rm")
    text_a(im, (cx, cy - 262), "+b* yellow", f_lab, GOLD, 1.0, anchor="mm")
    text_a(im, (cx, cy + 266), "−b* blue", f_lab, BLUE, 1.0, anchor="mm")
    for k in range(36):
        ang = 2 * math.pi * k / 36
        lab = np.array([55.0, 48 * math.cos(ang), 48 * math.sin(ang)])
        rgb, in_g = lab_swatch(lab)
        x, y = cx + sc * lab[1], cy - sc * lab[2]
        r = 13 if in_g else 8
        dr.ellipse([x - r, y - r, x + r, y + r], fill=rgb,
                   outline=FG if in_g else EDGE, width=1)
    text_a(im, (600, 130), "The hue ring at L* 55 — computed, not drawn",
           f_sm, MUT, ease((t - A[7]) / 0.6) if t >= A[7] else 0.0,
           anchor="mm")
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 640, "No color is reddish-green, or bluish-yellow",
                  ease((t - A[8]) / 0.6))
    return im

# ==================================================================
# BEAT 3 — Distance You Can Spend
# ==================================================================
_REF_LAB = np.array([52.0, 58.0, 38.0])   # a mid red

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "A difference becomes one number: ΔE",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        rgb, _ = lab_swatch(_REF_LAB)
        _swatch(dr, [110, 250, 300, 440], rgb)
        text_a(im, (205, 486), "Reference", f_lab, FG, 1.0, anchor="mm")
        for i, de in enumerate([1, 2, 4, 8]):
            lab = _REF_LAB + np.array([0.0, de * 0.8, de * 0.6])
            rgb, _ = lab_swatch(lab)
            x = 390 + i * 215
            _swatch(dr, [x, 250, x + 170, 440], rgb)
            text_a(im, (x + 85, 486), f"ΔE {de}", F(FB, 30), GOLD, 1.0,
                   anchor="mm")
        if t >= A[1]:
            gx = 390 + 2 * 215 - 24   # gate between ΔE 2 and ΔE 4
            dr.line([gx, 210, gx, 520], fill=RED, width=4)
            text_a(im, (gx, 176), "Tolerance: ΔE ≤ 2", f_lab, RED,
                   ease((t - A[1]) / 0.6), anchor="mm")
            text_a(im, (475, 560), "Pass", f_lab, GREEN,
                   ease((t - A[1]) / 0.6), anchor="mm")
            text_a(im, (1030, 560), "The customer complains", f_lab, RED,
                   ease((t - A[1]) / 0.6), anchor="mm")
        return im
    if t < A[4]:
        text_a(im, (96, 84), "The working ruler of the color industries",
               f_big, FG, ease((t - A[2]) / 0.6))
        w_p = word_start(3, 3, 1)    # "paint"
        w_t = word_start(3, 3, 4)    # "textile"
        w_pr = word_start(3, 3, 8)   # "print"
        chips = [(w_p, (110, 220, 430, 308), "Paint", "Plants and coatings"),
                 (w_t, (480, 220, 800, 308), "Textiles", "Mills and dyeing"),
                 (w_pr, (850, 220, 1170, 308), "Print", "Shops and presses")]
        for w0, box, ti, su in chips:
            if t >= w0:
                _chip(im, dr, box, ti, su, ease((t - w0) / 0.6))
        _swatch(dr, [430, 420, 850, 560], lab_swatch(_REF_LAB)[0])
        text_a(im, (640, 610), "One batch, argued in the same numbers — "
               "measured, not shipped", f_sm, MUT,
               ease((t - A[3]) / 0.6) if t >= A[3] else 0.0, anchor="mm")
        return im
    # the ICC hub
    text_a(im, (96, 84), "Lab sits at the center of color management",
           f_big, FG, ease((t - A[4]) / 0.6))
    cx, cy = 640, 400
    dr.ellipse([cx - 105, cy - 105, cx + 105, cy + 105], fill=PANEL,
               outline=GOLD, width=3)
    text_a(im, (cx, cy - 22), "Lab", F(FB, 44), GOLD, 1.0, anchor="mm")
    text_a(im, (cx, cy + 30), "Profile Connection", f_sm, FG, 1.0,
           anchor="mm")
    text_a(im, (cx, cy + 58), "Space", f_sm, FG, 1.0, anchor="mm")
    profs = [("Camera Profile", 190, 200), ("Monitor Profile", 1090, 200),
             ("Printer Profile", 190, 590), ("Scanner Profile", 1090, 590)]
    for lab_s, px, py in profs:
        dr.line([cx, cy, px, py], fill=EDGE, width=3)
        panel_box(dr, [px - 130, py - 34, px + 130, py + 34])
        text_a(im, (px, py), lab_s, f_sm, FG, 1.0, anchor="mm")
    _chip(im, dr, (500, 96, 780, 168), "ICC", "Every profile translates "
          "through the hub", ease((t - A[4] - 0.5) / 0.6))
    return im

# ==================================================================
# BEAT 4 — Where the Ruler Bends
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "In the blues, the ruler bends",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        cx, cy, sc = 420, 430, 4.2
        dr.line([cx - 60, cy, cx + 330, cy], fill=MUT, width=2)
        dr.line([cx, cy + 60, cx, cy - 330], fill=MUT, width=2)
        text_a(im, (cx + 345, cy), "+a*", f_sm, MUT, 1.0, anchor="lm")
        text_a(im, (cx, cy - 352), "−b* (blue)", f_sm, BLUE, 1.0,
               anchor="mm")
        # straight constant-hue-angle ray at 275 degrees
        ang = math.radians(275)
        x1 = cx + sc * 62 * math.cos(ang); y1 = cy - sc * 62 * math.sin(ang)
        dr.line([cx, cy, x1, y1], fill=CYAN, width=3)
        text_a(im, (x1 + 14, y1), "Constant hue angle", f_sm, CYAN, 1.0)
        # perceived-hue loci (schematic of Hung & Berns 1995 data):
        # bends toward purple (+a*) as chroma grows
        pts = []
        for k in range(41):
            c = k / 40 * 62
            bend = 16 * (c / 62) ** 2
            a_ = c * math.cos(ang) + bend
            b_ = c * math.sin(ang)
            pts.append((cx + sc * a_, cy - sc * b_))
        dr.line(pts, fill=PURPLE, width=4)
        text_a(im, (pts[-1][0] + 16, pts[-1][1] + 6),
               "Constant perceived hue (measured, 1995)", f_sm, PURPLE, 1.0)
        # real swatches along the straight ray: they drift purple
        for c in (18, 34, 50):
            lab = np.array([45.0, c * math.cos(ang), c * math.sin(ang)])
            rgb, _ = lab_swatch(lab)
            x, y = cx + sc * lab[1], cy - sc * lab[2]
            dr.ellipse([x - 13, y - 13, x + 13, y + 13], fill=rgb,
                       outline=FG, width=1)
        panel_box(dr, [830, 210, 1200, 430])
        text_a(im, (1015, 262), "Hold the hue angle fixed…", f_lab, FG,
               1.0, anchor="mm")
        text_a(im, (1015, 322), "…and the blue you see", f_sm, MUT, 1.0,
               anchor="mm")
        text_a(im, (1015, 352), "drifts toward purple", f_sm, PURPLE, 1.0,
               anchor="mm")
        text_a(im, (1015, 398), "Hung and Berns, 1995", f_sm, GOLD,
               ease((t - A[1]) / 0.6) if t >= A[1] else 0.0, anchor="mm")
        return im
    if t < A[3]:
        # same sample, two whites — both readouts computed
        xyz = np.array([0.42, 0.30, 0.62])
        lab65 = xyz_to_lab(xyz, "D65"); lab50 = xyz_to_lab(xyz, "D50")
        rgb = xyz_to_srgb255(xyz)
        text_a(im, (96, 84), "The same sample, under two whites",
               f_big, FG, ease((t - A[2]) / 0.6))
        _swatch(dr, [140, 240, 420, 500], rgb)
        text_a(im, (280, 545), "One measured sample", f_lab, FG, 1.0,
               anchor="mm")
        for i, (wn, lab) in enumerate([("D65", lab65), ("D50", lab50)]):
            x = 540 + i * 330
            panel_box(dr, [x, 240, x + 300, 500])
            text_a(im, (x + 150, 292), wn, F(FB, 38),
                   CYAN if i == 0 else GOLD, 1.0, anchor="mm")
            text_a(im, (x + 150, 356),
                   f"L* {lab[0]:.1f}", f_lab, FG, 1.0, anchor="mm")
            text_a(im, (x + 150, 404),
                   f"a* {lab[1]:+.1f}", f_lab, FG, 1.0, anchor="mm")
            text_a(im, (x + 150, 452),
                   f"b* {lab[2]:+.1f}", f_lab, FG, 1.0, anchor="mm")
        _paste_band(im, ease((t - A[2] - 0.8) / 0.6))
        _band_fit(im, 640, "A Lab value quoted alone is half a specification",
                  ease((t - A[2] - 0.8) / 0.6))
        return im
    # patches + the sibling hand-off
    text_a(im, (96, 84), "The patches, and what came next", f_big, FG,
           ease((t - A[3]) / 0.6))
    _chip(im, dr, (150, 200, 620, 300), "CIEDE2000",
          "Better difference formulas on the same axes",
          ease((t - A[3]) / 0.6))
    if t >= A[4]:
        _chip(im, dr, (660, 200, 1130, 300), "CIELUV",
              "The sibling for colors made of light",
              ease((t - A[4]) / 0.6), title_col=CYAN)
    if t >= A[5]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 640, "That sibling is next", ease((t - A[5]) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
