"""Animated clips for the IPT episode — What is IPT? (1280x720),
Episode 127, Color Spaces and Models atlas (position 8 of the section).

Created Dec 30, 2026, in the Dec 29-30 pipeline pattern (CIELAB pilot
machinery). Four beats rendered at FULL segment length (no looping in
the build), 30 fps, timed from the ASR sentence anchors in
timings.json. Flat 2D computed diagrams on a dark panel (the Dec 28,
2026 standard): every color and number on screen is a REAL conversion
computed in numpy in this file — sRGB <-> XYZ <-> CIELAB (CIE 15 /
ISO/CIE 11664-4) and the full IPT transform of Ebner & Fairchild
(1998): XYZ (D65) -> LMS via the IPT Hunt-Pointer-Estevez variant ->
signed 0.43 power -> the IPT opponent matrix, and its exact inverse:

  Beat 1 — the blue failure: one constant-hue ramp defined in IPT,
  plotted in Lab from real conversions, where it curves toward
  purple off the constant-hue-angle ray; Hung and Berns; the reveal.
  Beat 2 — the letters (I / P / T chips timed to the spoken words),
  the Image Processing Transform reading, the pipeline for a real
  sample (XYZ and LMS readouts computed), the signed 0.43 curve,
  the final matrix and the sample's real positions on the ranges.
  Beat 3 — the money visual: four physical hue ramps (the same XYZ
  colors) plotted in Lab's a*b* plane, where the loci curve, and in
  IPT's P-T plane, where they are straight by construction.
  Beat 4 — no standard status, the descendants (ICtCp, OKLab), the
  deliberate omission (adaptation handled upstream), CAM16 handoff.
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
TAIL_PAD = {1: 0.18, 2: 0.47, 3: 0.18}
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
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(FB, 30, title, box[2] - box[0] - 40), title_col,
               alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, F(FR, 19), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title,
               _fit_font(FB, 32, title, box[2] - box[0] - 40), title_col,
               alpha, anchor="mm")

# ==================================================================
# REAL color math: sRGB <-> XYZ <-> CIELAB (CIE 15 / ISO/CIE 11664-4)
# and the IPT transform (Ebner & Fairchild 1998): XYZ (D65) -> LMS
# via the IPT Hunt-Pointer-Estevez variant -> signed 0.43 power ->
# the IPT opponent matrix. Every swatch, readout and locus on screen
# is computed here, in both directions.
# ==================================================================
M_SRGB2XYZ = np.array([
    [0.41239080, 0.35758434, 0.18048079],
    [0.21263901, 0.71516868, 0.07219232],
    [0.01933082, 0.11919478, 0.95053215]])
M_XYZ2SRGB = np.linalg.inv(M_SRGB2XYZ)
WHITE65 = np.array([0.950489, 1.0, 1.088840])
DELTA = 6.0 / 29.0

def _f(t):
    t = np.asarray(t, dtype=np.float64)
    return np.where(t > DELTA ** 3, np.cbrt(t),
                    t / (3 * DELTA ** 2) + 4.0 / 29.0)

def _f_inv(ft):
    ft = np.asarray(ft, dtype=np.float64)
    return np.where(ft > DELTA, ft ** 3,
                    3 * DELTA ** 2 * (ft - 4.0 / 29.0))

def xyz_to_lab(xyz):
    r = np.asarray(xyz, dtype=np.float64) / WHITE65
    fx, fy, fz = _f(r[..., 0]), _f(r[..., 1]), _f(r[..., 2])
    return np.stack([116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)],
                    axis=-1)

def lab_to_xyz(lab):
    lab = np.asarray(lab, dtype=np.float64)
    fy = (lab[..., 0] + 16) / 116.0
    fx = fy + lab[..., 1] / 500.0
    fz = fy - lab[..., 2] / 200.0
    return np.stack([_f_inv(fx), _f_inv(fy), _f_inv(fz)], axis=-1) * WHITE65

def xyz_to_srgb255(xyz):
    lin = np.asarray(xyz, dtype=np.float64) @ M_XYZ2SRGB.T
    srgb = np.where(lin <= 0.0031308, 12.92 * lin,
                    1.055 * np.power(np.clip(lin, 0, None), 1 / 2.4) - 0.055)
    return tuple(int(round(c)) for c in np.clip(srgb, 0, 1) * 255)

def srgb255_to_xyz(rgb):
    c = np.array(rgb, dtype=np.float64) / 255.0
    lin = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return lin @ M_SRGB2XYZ.T

def in_gamut_xyz(xyz):
    lin = np.asarray(xyz, dtype=np.float64) @ M_XYZ2SRGB.T
    return bool(np.all(lin >= -1e-9) and np.all(lin <= 1 + 1e-9))

# ---- IPT (Ebner & Fairchild 1998) ----
M_HPE = np.array([
    [0.4002, 0.7075, -0.0807],
    [-0.2280, 1.1500, 0.0612],
    [0.0, 0.0, 0.9184]])
M_IPT = np.array([
    [0.4, 0.4, 0.2],
    [4.455, -4.851, 0.396],
    [0.8056, 0.3572, -1.1628]])
M_HPE_INV = np.linalg.inv(M_HPE)
M_IPT_INV = np.linalg.inv(M_IPT)
POW = 0.43

def _spow(x, p=POW):
    x = np.asarray(x, dtype=np.float64)
    return np.sign(x) * np.abs(x) ** p

def xyz_to_ipt(xyz):
    lms = np.asarray(xyz, dtype=np.float64) @ M_HPE.T
    return _spow(lms) @ M_IPT.T, lms

def ipt_to_xyz(ipt):
    lp = np.asarray(ipt, dtype=np.float64) @ M_IPT_INV.T
    lms = _spow(lp, 1.0 / POW)
    return lms @ M_HPE_INV.T

def hue_ramp(theta_deg, I=0.5, cmax=0.40, n=9):
    """One physical ramp: constant hue angle and intensity in IPT,
    chroma rising. Returns per-step dicts with the IPT triple, its
    XYZ, its CIELAB coordinates and its sRGB swatch — the SAME colors
    plotted in both planes in beats 1 and 3."""
    th = math.radians(theta_deg)
    out = []
    for c in np.linspace(0.04, cmax, n):
        ipt = np.array([I, c * math.cos(th), c * math.sin(th)])
        xyz = ipt_to_xyz(ipt)
        out.append({"ipt": ipt, "xyz": xyz, "lab": xyz_to_lab(xyz),
                    "rgb": xyz_to_srgb255(xyz), "gamut": in_gamut_xyz(xyz)})
    return out

RAMPS = {15: hue_ramp(15), 90: hue_ramp(90),
         255: hue_ramp(255), 330: hue_ramp(330)}
BLUE_RAMP = RAMPS[255]
SAMPLE_RGB = (198, 76, 38)
SAMPLE_XYZ = srgb255_to_xyz(SAMPLE_RGB)
SAMPLE_IPT, SAMPLE_LMS = xyz_to_ipt(SAMPLE_XYZ)

def _swatch(dr, box, rgb, edge=EDGE, width=2):
    dr.rounded_rectangle(box, 10, fill=rgb, outline=edge, width=width)

def _fit_font(path, size, text, max_w):
    sz = size
    while sz > 14 and tw(F(path, sz), text) > max_w:
        sz -= 1
    return F(path, sz)

def _plane_axes(dr, ox, oy, xlab, ylab, xr=190, yr=170):
    dr.line([ox - xr, oy, ox + xr, oy], fill=MUT, width=2)
    dr.line([ox, oy - yr, ox, oy + yr], fill=MUT, width=2)
    f = F(FR, 19)
    return f

# ==================================================================
# BEAT 1 — One Job: Hue That Stays Put
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[5]:
        text_a(im, (96, 84), "In CIELAB, Hue Does Not Stay Put",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        panel_box(dr, [90, 180, 770, 660])
        ox, oy, sc = 330, 440, 2.8
        _plane_axes(dr, ox, oy, "+a*", "-b*")
        text_a(im, (ox + 200, oy), "+a*", f_sm, MUT, 1.0, anchor="lm")
        text_a(im, (ox - 200, oy), "-a*", f_sm, MUT, 1.0, anchor="rm")
        text_a(im, (ox, oy - 190), "+b*", f_sm, MUT, 1.0, anchor="mm")
        text_a(im, (ox, oy + 196), "-b* (Blue)", f_sm, BLUE, 1.0,
               anchor="mm")
        # straight constant-hue-angle ray at the ramp's first Lab hue
        lab0 = BLUE_RAMP[0]["lab"]
        ang = math.atan2(lab0[2], lab0[1])
        x1 = ox + 175 * math.cos(ang); y1 = oy + 175 * math.sin(ang)
        for k in range(9):  # dashed ray
            u0, u1 = k / 9, k / 9 + 0.055
            dr.line([ox + 175 * u0 * math.cos(ang),
                     oy + 175 * u0 * math.sin(ang),
                     ox + 175 * u1 * math.cos(ang),
                     oy + 175 * u1 * math.sin(ang)], fill=CYAN, width=3)
        text_a(im, (x1 + 12, y1 + 26), "Constant Hue Angle", f_sm, CYAN, 1.0)
        # the real ramp, plotted in Lab: it curves toward purple
        pts = [(ox + sc * float(p["lab"][1]), oy - sc * float(p["lab"][2]))
               for p in BLUE_RAMP]
        dr.line(pts, fill=PURPLE, width=4)
        for (x, y), p in zip(pts, BLUE_RAMP):
            r = 11 if p["gamut"] else 7
            dr.ellipse([x - r, y - r, x + r, y + r], fill=p["rgb"],
                       outline=FG, width=1)
        text_a(im, (pts[-1][0] + 14, pts[-1][1] - 8),
               "Constant Perceived Hue", f_sm, PURPLE, 1.0)
        text_a(im, (110, 682), "One blue ramp, plotted in Lab — the dots are real conversions",
               f_sm, MUT, 1.0)
        if t >= A[3]:
            panel_box(dr, [810, 210, 1215, 480])
            text_a(im, (1012, 262), "Hung and Berns", F(FB, 30), GOLD,
                   ease((t - A[3]) / 0.6), anchor="mm")
            text_a(im, (1012, 312), "Constant perceived hue,", f_sm, FG,
                   ease((t - A[3]) / 0.6), anchor="mm")
            text_a(im, (1012, 342), "measured in the 1990s", f_sm, FG,
                   ease((t - A[3]) / 0.6), anchor="mm")
            text_a(im, (1012, 392), "The lines draw curved in Lab", f_sm,
                   PURPLE, ease((t - A[3] - 0.4) / 0.6), anchor="mm")
            if t >= A[4]:
                text_a(im, (1012, 440), "Ebner and Fairchild set out to fix it",
                       _fit_font(FR, 20, "Ebner and Fairchild set out to fix it", 380),
                       CYAN, ease((t - A[4]) / 0.6), anchor="mm")
        return im
    panel_box(dr, [250, 185, 1030, 470])
    text_a(im, (640, 290), "IPT", F(FB, 100), GOLD,
           ease((t - A[5]) / 0.7), anchor="mm")
    text_a(im, (640, 385), "Ebner and Fairchild — 1998", f_lab, FG,
           ease((t - A[5] - 0.3) / 0.7), anchor="mm")
    _paste_band(im, ease((t - A[5] - 0.6) / 0.6))
    _band_fit(im, 610, "One job: one hue, one straight line from the neutral axis",
              ease((t - A[5] - 0.6) / 0.6))
    return im

# ==================================================================
# BEAT 2 — Cones, a Power, Opponents
# ==================================================================
def _letter_chip(im, dr, box, letter, name, sub, alpha, col):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    text_a(im, (box[0] + 62, (box[1] + box[3]) / 2), letter, F(FB, 54),
           col, alpha, anchor="mm")
    text_a(im, (box[0] + 118, box[1] + 36), name, F(FB, 28), FG, alpha)
    text_a(im, (box[0] + 118, box[1] + 72), sub, F(FR, 20), MUT, alpha)

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "The Letters Name the Recipe",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        w_i = word_start(2, 1, 0)
        w_p = word_start(2, 1, 6)
        w_t = word_start(2, 1, 22)
        chips = [
            (w_i, (140, 190, 1140, 300), "I", "Intensity",
             "The lightness dimension", GOLD),
            (w_p, (140, 330, 1140, 440), "P", "Protan (Red–Green)",
             "Dominated by the protan response — the dimension protanopes lose",
             RED),
            (w_t, (140, 470, 1140, 580), "T", "Tritan (Yellow–Blue)",
             "Named for the tritan response", BLUE)]
        for w0, box, letter, name, sub, col in chips:
            if t >= w0:
                _letter_chip(im, dr, box, letter, name, sub,
                             ease((t - w0) / 0.6), col)
        return im
    if t < A[3]:
        text_a(im, (96, 84), "It Also Reads: Image Processing Transform",
               f_big, FG, ease((t - A[2]) / 0.6))
        panel_box(dr, [220, 230, 1060, 440])
        text_a(im, (640, 310), "Image Processing Transform", F(FB, 40),
               GOLD, ease((t - A[2]) / 0.6), anchor="mm")
        text_a(im, (640, 372), "Built to be used — gamut mapping first",
               f_lab, FG, ease((t - A[2] - 0.4) / 0.6), anchor="mm")
        return im
    if t < A[5]:
        text_a(im, (96, 84), "From XYZ, Through the Cones",
               f_big, FG, ease((t - A[3]) / 0.6))
        _swatch(dr, [100, 250, 280, 430], SAMPLE_RGB)
        text_a(im, (190, 472), "One Sample Color", f_sm, FG, 1.0,
               anchor="mm")
        panel_box(dr, [350, 230, 640, 450])
        text_a(im, (495, 272), "XYZ (D65)", f_lab, CYAN, 1.0, anchor="mm")
        for i, (nm, v) in enumerate(zip("XYZ", SAMPLE_XYZ)):
            text_a(im, (495, 322 + i * 42), f"{nm} = {v:.4f}", F(FR, 24),
                   FG, 1.0, anchor="mm")
        dr.line([290, 340, 342, 340], fill=GOLD, width=4)
        dr.polygon([(342, 340), (328, 332), (328, 348)], fill=GOLD)
        if t >= A[4]:
            panel_box(dr, [700, 200, 1220, 480])
            text_a(im, (960, 240), "Hunt-Pointer-Estevez Matrix", f_lab,
                   GOLD, ease((t - A[4]) / 0.6), anchor="mm")
            rows = ["L = 0.4002 X + 0.7075 Y − 0.0807 Z",
                    "M = −0.2280 X + 1.1500 Y + 0.0612 Z",
                    "S = 0.9184 Z"]
            for i, r in enumerate(rows):
                text_a(im, (960, 300 + i * 44), r,
                       _fit_font(FR, 22, r, 480), FG,
                       ease((t - A[4] - 0.2 - i * 0.25) / 0.6), anchor="mm")
            lms_txt = "Sample LMS: " + "  ".join(
                f"{nm} {v:.3f}" for nm, v in zip("LMS", SAMPLE_LMS))
            text_a(im, (960, 448), lms_txt, _fit_font(FR, 21, lms_txt, 480),
                   CYAN, ease((t - A[4] - 0.9) / 0.6), anchor="mm")
        return im
    if t < A[6]:
        text_a(im, (96, 84), "The Signed 0.43 Power",
               f_big, FG, ease((t - A[5]) / 0.6))
        ox, oy, sx, sy = 400, 400, 340, 210
        dr.line([ox - sx, oy, ox + sx, oy], fill=MUT, width=2)
        dr.line([ox, oy - sy, ox, oy + sy], fill=MUT, width=2)
        text_a(im, (ox + sx, oy + 32), "Cone response in", f_sm, MUT, 1.0,
               anchor="rm")
        text_a(im, (ox, oy - sy - 26), "Response out", f_sm, MUT, 1.0,
               anchor="mm")
        xs = np.linspace(-1, 1, 200)
        pts = [(ox + sx * float(x), oy - sy * float(_spow(np.array(x))))
               for x in xs]
        dr.line(pts, fill=GOLD, width=5)
        _chip(im, dr, (790, 250, 1210, 350),
              "L′ = sign(L) × |L|^0.43", "The same bend for M′ and S′",
              ease((t - A[5] - 0.5) / 0.6))
        _chip(im, dr, (790, 390, 1210, 490),
              "Sign Kept, Size Compressed", "", ease((t - A[5] - 1.1) / 0.6),
              title_col=CYAN)
        return im
    text_a(im, (96, 84), "The Final Matrix — and the Ranges",
           f_big, FG, ease((t - A[6]) / 0.6))
    forms = ["I = 0.4 L′ + 0.4 M′ + 0.2 S′",
             "P = 4.455 L′ − 4.851 M′ + 0.396 S′",
             "T = 0.8056 L′ + 0.3572 M′ − 1.1628 S′"]
    for i, s in enumerate(forms):
        panel_box(dr, [170, 170 + i * 92, 1110, 244 + i * 92])
        text_a(im, (640, 207 + i * 92), s, F(FB, 32), FG,
               ease((t - A[6] - i * 0.3) / 0.6), anchor="mm")
    bars = [("I", 0.0, 1.0, float(SAMPLE_IPT[0]), GOLD),
            ("P", -1.0, 1.0, float(SAMPLE_IPT[1]), RED),
            ("T", -1.0, 1.0, float(SAMPLE_IPT[2]), BLUE)]
    for i, (nm, lo, hi, v, col) in enumerate(bars):
        y = 492 + i * 62
        text_a(im, (170, y), nm, F(FB, 26), col, 1.0, anchor="mm")
        text_a(im, (215, y), f"{lo:+.0f}" if lo < 0 else "0", f_sm, MUT,
               1.0, anchor="mm")
        dr.line([270, y, 1010, y], fill=EDGE, width=6)
        mx = 270 + (v - lo) / (hi - lo) * 740
        dr.ellipse([mx - 9, y - 9, mx + 9, y + 9], fill=col, outline=FG,
                   width=2)
        text_a(im, (1045, y), f"{hi:+.0f}" if hi > 0 else "1", f_sm, MUT,
               1.0, anchor="mm")
        text_a(im, (1120, y), f"{v:+.2f}", f_sm, FG, 1.0, anchor="mm")
    text_a(im, (640, 692), "The dots are the sample color's real IPT values",
           f_sm, MUT, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — The Test: Straight Lines
# ==================================================================
def _draw_plane(im, dr, box, ramps, mode, title):
    panel_box(dr, box)
    text_a(im, ((box[0] + box[2]) / 2, box[1] + 34), title,
           _fit_font(FB, 26, title, box[2] - box[0] - 40),
           GOLD, 1.0, anchor="mm")
    ox = (box[0] + box[2]) / 2
    oy = (box[1] + box[3]) / 2 + 26
    xr, yr = (box[2] - box[0]) / 2 - 46, (box[3] - box[1]) / 2 - 66
    dr.line([ox - xr, oy, ox + xr, oy], fill=MUT, width=2)
    dr.line([ox, oy - yr, ox, oy + yr], fill=MUT, width=2)
    cols = {15: RED, 90: GREEN, 255: PURPLE, 330: CYAN}
    if mode == "lab":
        sc = min(xr, yr) / 68.0
        for th, ramp in ramps.items():
            pts = [(ox + sc * float(p["lab"][1]),
                    oy - sc * float(p["lab"][2])) for p in ramp]
            dr.line(pts, fill=cols[th], width=5 if th == 255 else 3)
            for (x, y), p in zip(pts, ramp):
                r = 8 if p["gamut"] else 5
                dr.ellipse([x - r, y - r, x + r, y + r], fill=p["rgb"],
                           outline=FG, width=1)
    else:
        sc = min(xr, yr) / 0.43
        for th, ramp in ramps.items():
            pts = [(ox + sc * float(p["ipt"][1]),
                    oy - sc * float(p["ipt"][2])) for p in ramp]
            dr.line([pts[0], pts[-1]], fill=cols[th],
                    width=5 if th == 255 else 3)
            for (x, y), p in zip(pts, ramp):
                r = 8 if p["gamut"] else 5
                dr.ellipse([x - r, y - r, x + r, y + r], fill=p["rgb"],
                           outline=FG, width=1)

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Take a Ramp of One Hue",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        if t >= A[1]:
            span = max(0.1, A[2] - A[1])
            k = 1 + int(7.99 * clamp((t - A[1]) / span))
            for i, p in enumerate(BLUE_RAMP[1:]):
                if i < k:
                    x = 105 + i * 133
                    _swatch(dr, [x, 260, x + 112, 430], p["rgb"])
            text_a(im, (640, 500), "Same hue — only more and more saturated",
                   f_lab, FG, ease((t - A[1]) / 0.6), anchor="mm")
            text_a(im, (640, 545), "Eight steps of one blue ramp, computed in IPT",
                   f_sm, MUT, ease((t - A[1] - 0.4) / 0.6), anchor="mm")
        return im
    if t < A[3]:
        text_a(im, (96, 84), "In Lab, the Line Bends",
               f_big, FG, ease((t - A[2]) / 0.6))
        _draw_plane(im, dr, [240, 170, 1040, 620], RAMPS, "lab",
                    "CIELAB a*b* — Four Ramps, Plotted from Real Conversions")
        return im
    text_a(im, (96, 84), "In IPT, the Same Ramps Run Straight",
           f_big, FG, ease((t - A[3]) / 0.6))
    _draw_plane(im, dr, [55, 165, 615, 540], RAMPS, "lab", "CIELAB a*b*")
    _draw_plane(im, dr, [665, 165, 1225, 540], RAMPS, "ipt", "IPT P–T")
    if t >= A[4]:
        text_a(im, (640, 566), "Fitted to the data: Hung and Berns, and Ebner and Fairchild",
               _fit_font(FB, 22, "Fitted to the data: Hung and Berns, and Ebner and Fairchild", 1100),
               GOLD, ease((t - A[4]) / 0.6), anchor="mm")
    if t >= A[5]:
        chips = [(90, "Lightness — Held"), (480, "Chroma — Held"),
                 (870, "Munsell Spacing — Held")]
        for x, s in chips:
            panel_box(dr, [x, 592, x + 330, 652])
            text_a(im, (x + 165, 622), s, F(FB, 22), FG,
                   ease((t - A[5]) / 0.6), anchor="mm")
    if t >= A[6]:
        text_a(im, (640, 690), "A bent hue line changes the hue it meant to protect",
               _fit_font(FB, 22, "A bent hue line changes the hue it meant to protect", 1100),
               CYAN, ease((t - A[6]) / 0.6), anchor="mm")
    return im

# ==================================================================
# BEAT 4 — A Quiet Legacy
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (96, 84), "IPT Never Became the Standard",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        panel_box(dr, [110, 210, 620, 470])
        text_a(im, (365, 310), "CIELAB", F(FB, 56), GOLD, 1.0, anchor="mm")
        text_a(im, (365, 385), "The industry standard", f_lab, FG, 1.0,
               anchor="mm")
        panel_box(dr, [670, 210, 1170, 470])
        text_a(im, (920, 300), "IPT", F(FB, 48), CYAN, 1.0, anchor="mm")
        if t >= A[1]:
            text_a(im, (920, 368), "No profile system routes through it",
                   _fit_font(FR, 21, "No profile system routes through it", 440),
                   FG, ease((t - A[1]) / 0.6), anchor="mm")
            text_a(im, (920, 404), "Most software has never heard of it",
                   f_sm, MUT, ease((t - A[1] - 0.4) / 0.6), anchor="mm")
        return im
    if t < A[5]:
        text_a(im, (96, 84), "But Its Shape Survived",
               f_big, FG, ease((t - A[3]) / 0.6))
        _chip(im, dr, (140, 210, 1140, 320), "ICtCp",
              "Dolby rebuilt the structure for HDR video — the previous episode",
              ease((t - A[3]) / 0.6))
        if t >= A[4]:
            _chip(im, dr, (140, 360, 1140, 470), "OKLab",
                  "Same architecture: cones, a power, opponent axes",
                  ease((t - A[4]) / 0.6), title_col=CYAN)
        return im
    if t < A[6]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 610, "A long shadow for a space almost nobody ships",
                  ease((t - A[5]) / 0.6), size=30)
        panel_box(dr, [290, 230, 990, 430])
        text_a(im, (640, 305), "IPT", F(FB, 72), GOLD,
               ease((t - A[5]) / 0.6), anchor="mm")
        text_a(im, (640, 378), "1998 — still casting it", f_lab, MUT,
               ease((t - A[5]) / 0.6), anchor="mm")
        return im
    if t < A[7]:
        text_a(im, (96, 84), "A Deliberate Omission",
               f_big, FG, ease((t - A[6]) / 0.6))
        panel_box(dr, [190, 220, 1090, 440])
        text_a(im, (640, 300), "Adaptation Is Handled Before IPT Starts",
               _fit_font(FB, 32, "Adaptation Is Handled Before IPT Starts", 840),
               FG, ease((t - A[6]) / 0.6), anchor="mm")
        text_a(im, (640, 362), "IPT is not a color appearance model", f_lab,
               MUT, ease((t - A[6] - 0.4) / 0.6), anchor="mm")
        return im
    panel_box(dr, [240, 200, 1040, 460])
    text_a(im, (640, 290), "Next: CAM16", F(FB, 64), GOLD,
           ease((t - A[7]) / 0.6), anchor="mm")
    text_a(im, (640, 372), "Modeling the viewing conditions themselves",
           f_lab, FG, ease((t - A[7] - 0.3) / 0.6), anchor="mm")
    _paste_band(im, ease((t - A[7] - 0.5) / 0.6))
    _band_fit(im, 610, "That job is next", ease((t - A[7] - 0.5) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
