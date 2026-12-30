"""Animated clips for the ProPhoto RGB episode — What is ProPhoto RGB?
(1280x720), Episode 130, Color Spaces and Models atlas.

Created Dec 30, 2026, from scratch under the owner's atlas commission.
Four beats rendered at FULL segment length (no looping in the build),
30 fps true unique frames, timed from the ASR sentence anchors in
timings.json. Flat 2D computed diagrams (the Dec 28, 2026 standard):
every color on screen is a REAL conversion — primaries matrices are
built from the published xy primaries in numpy (CIE 15 method), the
chromaticity diagram is drawn from tabulated CIE 1931 spectral-locus
points embedded below, and the banding panels quantize a real gradient
through the actual ProPhoto encoding (ROMM RGB, ISO 22028-2: D50
white, gamma 1.8 with the linear toe joining at 1/512, Bradford
adaptation to D65 for the sRGB screen):

  Beat 1 — sRGB and Adobe RGB triangles inside the locus; the
  ProPhoto triangle grows past both; Kodak / ROMM / ISO 22028-2.
  Beat 2 — THE money visual: the full diagram. Red on the locus,
  green at its edge, blue OUTSIDE it — the part of the triangle
  beyond the locus is shaded as imaginary territory; D50 vs D65;
  the gamma 1.8 curve with its 1/512 toe.
  Beat 3 — the imaginary share (≈13% of the encodable gamut — a
  gamut share, NOT a diagram-area share; see source.md), the ≈90%
  surface-color coverage, then THE second money visual: one smooth
  gradient encoded in ProPhoto at 8-bit (bands, from real
  quantization) vs 16-bit (smooth).
  Beat 4 — the editing chain: camera -> ProPhoto master -> convert
  down for delivery; the Lightroom develop space; the ACEScg
  hand-off.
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
TAIL_PAD = {1: 0.38, 2: 0.23, 3: 0.23}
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
# REAL color math — primaries matrices from xy (CIE 15 method),
# Bradford chromatic adaptation D50 -> D65 for the sRGB screen
# ==================================================================
def _matrix_from_primaries(R, G, B, Wxy):
    def _xyz(xy):
        x, y = xy
        return np.array([x / y, 1.0, (1 - x - y) / y])
    M = np.column_stack([_xyz(R), _xyz(G), _xyz(B)])
    S = np.linalg.solve(M, _xyz(Wxy))
    return M * S

def _xy2xyz(xy):
    x, y = xy
    return np.array([x / y, 1.0, (1 - x - y) / y])

D50 = (0.3457, 0.3585)
D65 = (0.3127, 0.3290)
SRGB_R, SRGB_G, SRGB_B = (0.64, 0.33), (0.30, 0.60), (0.15, 0.06)
ADO_R, ADO_G, ADO_B = (0.64, 0.33), (0.21, 0.71), (0.15, 0.06)
PRO_R, PRO_G, PRO_B = (0.7347, 0.2653), (0.1596, 0.8404), (0.0366, 0.0001)
M_SRGB = _matrix_from_primaries(SRGB_R, SRGB_G, SRGB_B, D65)
M_SRGB_INV = np.linalg.inv(M_SRGB)
M_PRO = _matrix_from_primaries(PRO_R, PRO_G, PRO_B, D50)

_BRADFORD = np.array([[0.8951, 0.2664, -0.1614],
                      [-0.7502, 1.7135, 0.0367],
                      [0.0389, -0.0685, 1.0296]])
_cone50 = _BRADFORD @ _xy2xyz(D50)
_cone65 = _BRADFORD @ _xy2xyz(D65)
M_ADAPT_50_65 = np.linalg.inv(_BRADFORD) @ np.diag(_cone65 / _cone50) \
    @ _BRADFORD

def _srgb_encode(lin):
    lin = np.asarray(lin, dtype=np.float64)
    return np.where(lin <= 0.0031308, 12.92 * lin,
                    1.055 * np.power(np.clip(lin, 0, None), 1 / 2.4) - 0.055)

def xyz65_to_srgb255(xyz):
    lin = np.asarray(xyz, dtype=np.float64) @ M_SRGB_INV.T
    enc = _srgb_encode(np.clip(lin, 0, None))
    return tuple(int(round(c)) for c in np.clip(enc, 0, 1) * 255)

# ROMM RGB transfer (ISO 22028-2): gamma 1.8; below 1/512 (linear) a
# straight toe of slope 16 joins the curve exactly (enc = 1/32 there,
# since 512^(1/1.8) = 32).
TOE_LIN = 1.0 / 512.0
TOE_ENC = 1.0 / 32.0

def pro_decode(enc):
    enc = np.asarray(enc, dtype=np.float64)
    return np.where(enc < TOE_ENC, enc / 16.0, np.power(enc, 1.8))

def pro_values_to_display255(enc):
    """ProPhoto code values -> sRGB display values (decode ROMM,
    primaries to XYZ/D50, Bradford-adapt to D65, sRGB encode)."""
    lin = pro_decode(enc)
    xyz50 = lin @ M_PRO.T
    xyz65 = xyz50 @ M_ADAPT_50_65.T
    return xyz65_to_srgb255(xyz65)

# CIE 1931 spectral locus, tabulated xy (standard published table,
# ~10 nm steps): (wavelength nm, x, y). The polygon closes along the
# line of purples from 700 nm back to 380 nm.
LOCUS = [
    (380, 0.1741, 0.0050), (390, 0.1736, 0.0049), (400, 0.1733, 0.0048),
    (410, 0.1726, 0.0048), (420, 0.1714, 0.0051), (430, 0.1689, 0.0069),
    (440, 0.1644, 0.0109), (450, 0.1566, 0.0177), (460, 0.1440, 0.0297),
    (470, 0.1241, 0.0578), (480, 0.0913, 0.1327), (490, 0.0454, 0.2950),
    (500, 0.0082, 0.5384), (510, 0.0139, 0.7502), (520, 0.0743, 0.8338),
    (530, 0.1547, 0.8059), (540, 0.2296, 0.7543), (550, 0.3016, 0.6923),
    (560, 0.3731, 0.6245), (570, 0.4441, 0.5547), (580, 0.5125, 0.4866),
    (590, 0.5752, 0.4242), (600, 0.6270, 0.3725), (610, 0.6658, 0.3340),
    (620, 0.6915, 0.3083), (630, 0.7079, 0.2920), (640, 0.7190, 0.2809),
    (650, 0.7260, 0.2740), (660, 0.7300, 0.2700), (670, 0.7327, 0.2673),
    (680, 0.7347, 0.2653), (700, 0.7347, 0.2653),
]

# Diagram geometry: xy window x [-0.02, 0.82], y [-0.03, 0.92].
DX0, DY0, DX1, DY1 = 70, 118, 730, 662

def _px(x):
    return DX0 + (x + 0.02) / 0.84 * (DX1 - DX0)

def _py(y):
    return DY1 - (y + 0.03) / 0.95 * (DY1 - DY0)

def _pt(xy):
    return (_px(xy[0]), _py(xy[1]))

def _tri(im, dr, prims, col, width=3, fill_a=0):
    g = [_pt(p) for p in prims]
    if fill_a:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).polygon(g, fill=col + (fill_a,))
        im.alpha_composite(ov)
    dr.line(g + [g[0]], fill=col, width=width)

def draw_diagram(im, dr, srgb=False, adobe=False, pro=None,
                 imaginary=False):
    """The CIE 1931 xy diagram. `pro`: None or the (R, G, B) triple
    to draw (beat 1 animates it). With `imaginary`, the ProPhoto
    triangle is filled FIRST and the locus re-filled over it, so the
    parts of the triangle outside the locus stay lit in purple —
    imaginary territory, shaded distinctly."""
    pts = [_pt((x, y)) for _, x, y in LOCUS]
    if imaginary and pro is not None:
        g = [_pt(p) for p in pro]
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).polygon(g, fill=(150, 70, 220, 150))
        im.alpha_composite(ov)
    dr.polygon(pts, fill=(18, 20, 34))
    dr.line(pts + [pts[0]], fill=(205, 205, 215), width=3, joint="curve")
    for wl, x, y in LOCUS:
        if wl in (460, 500, 540, 580, 620):
            text_a(im, (_px(x) - 6, _py(y)), str(wl), F(FR, 15), MUT, 1.0,
                   anchor="rm")
    text_a(im, (DX1 - 4, DY1 + 26), "x", F(FB, 20), MUT, 1.0, anchor="mm")
    text_a(im, (DX0 + 8, DY0 - 24), "y", F(FB, 20), MUT, 1.0, anchor="mm")
    text_a(im, (400, DY1 + 40), "Spectral locus — CIE 1931",
           F(FR, 17), MUT, 1.0, anchor="mm")
    if srgb:
        _tri(im, dr, (SRGB_R, SRGB_G, SRGB_B), CYAN, 3, 40)
    if adobe:
        _tri(im, dr, (ADO_R, ADO_G, ADO_B), GOLD, 3, 44)
    if pro is not None:
        _tri(im, dr, pro, PURPLE, 4, 0)

def _dot(dr, xy, col, r=9):
    x, y = _pt(xy)
    dr.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=FG, width=2)

def _swatch(dr, box, rgb, edge=EDGE, width=2):
    dr.rounded_rectangle(box, 10, fill=rgb, outline=edge, width=width)

# ==================================================================
# BEAT 1 — Lose Nothing the Camera Sees
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Adobe RGB Was the Compromise",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        draw_diagram(im, dr, srgb=True, adobe=True)
        _chip(im, dr, (790, 210, 1230, 318), "Adobe RGB",
              "Wide enough for the press",
              ease((t - A[0] - 0.4) / 0.6), title_col=GOLD)
        if t >= A[1]:
            _chip(im, dr, (790, 352, 1230, 460), "sRGB",
                  "Small enough for eight bits",
                  ease((t - A[1]) / 0.6), title_col=CYAN)
        return im
    if t < A[3]:
        text_a(im, (96, 84), "Kodak's Brief: Lose Nothing",
               f_big, FG, ease((t - A[2]) / 0.6))
        u = ease((t - A[2]) / max(0.1, (A[3] - A[2]) * 0.85))
        pro = tuple((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
                    for a, b in zip((ADO_R, ADO_G, ADO_B),
                                    (PRO_R, PRO_G, PRO_B)))
        draw_diagram(im, dr, srgb=True, adobe=True, pro=pro)
        _chip(im, dr, (790, 260, 1230, 368), "Room to Spare",
              "Every camera color, every surface color",
              ease((t - A[2] - 0.5) / 0.6), title_col=PURPLE)
        return im
    panel_box(dr, [190, 160, 1090, 480])
    text_a(im, (640, 252), "ProPhoto RGB", F(FB, 76), PURPLE,
           ease((t - A[3]) / 0.7), anchor="mm")
    text_a(im, (640, 322), "Kodak — standardized as ROMM RGB",
           f_lab, FG, ease((t - A[3] - 0.3) / 0.7), anchor="mm")
    text_a(im, (640, 366), "Reference Output Medium Metric — ISO 22028-2",
           f_sm, MUT, ease((t - A[3] - 0.5) / 0.7), anchor="mm")
    if t >= A[4]:
        _paste_band(im, ease((t - A[4]) / 0.6))
        _band_fit(im, 620, "Hold everything now — decide what an output "
                  "can show later", ease((t - A[4]) / 0.6))
    return im

# ==================================================================
# BEAT 2 — Primaries Past the Edge of Vision
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    pro = (PRO_R, PRO_G, PRO_B)
    if t < A[5]:
        text_a(im, (96, 84), "Three Primaries and a White Point",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        draw_diagram(im, dr, pro=pro, imaginary=(t >= A[3]))
        if t >= A[1]:
            _dot(dr, PRO_R, RED, r=10)
            x, y = _pt(PRO_R)
            text_a(im, (x - 16, y - 6), "R (0.7347, 0.2653)", F(FB, 19),
                   RED, ease((t - A[1]) / 0.6), anchor="rm")
            text_a(im, (x - 16, y + 22), "On the locus", F(FR, 17),
                   MUT, ease((t - A[1] - 0.3) / 0.6), anchor="rm")
        if t >= A[2]:
            _dot(dr, PRO_G, GREEN, r=10)
            x, y = _pt(PRO_G)
            text_a(im, (x + 18, y - 4), "G (0.1596, 0.8404)", F(FB, 19),
                   GREEN, ease((t - A[2]) / 0.6))
        if t >= A[3]:
            pulse = 11 + 3 * math.sin(t * 5.0)
            _dot(dr, PRO_B, BLUE, r=int(pulse))
            x, y = _pt(PRO_B)
            text_a(im, (x + 20, y - 26), "B (0.0366, 0.0001)", F(FB, 19),
                   BLUE, ease((t - A[3]) / 0.6))
            text_a(im, (x + 20, y + 2), "Outside the locus — imaginary",
                   F(FB, 19), PURPLE, ease((t - A[3] - 0.3) / 0.6))
            _chip(im, dr, (800, 470, 1230, 578), "Imaginary Territory",
                  "The shaded part of the triangle",
                  ease((t - A[3] - 0.6) / 0.6), title_col=PURPLE)
        if t >= A[4]:
            _dot(dr, D50, GOLD, r=8)
            _dot(dr, D65, FG, r=6)
            wx, wy = _pt(D50)
            text_a(im, (wx + 16, wy + 30), "D50 (0.3457, 0.3585)",
                   F(FB, 19), GOLD, ease((t - A[4]) / 0.6))
            text_a(im, (wx + 16, wy + 58), "D65 — the screens' white",
                   F(FR, 17), MUT, ease((t - A[4] - 0.4) / 0.6))
        return im
    # gamma 1.8 curve + the toe (sentence 6)
    text_a(im, (96, 84), "Gamma 1.8, With a Straight Toe Near Black",
           f_big, FG, ease((t - A[5]) / 0.6))
    draw_diagram(im, dr, pro=pro)
    _dot(dr, PRO_R, RED); _dot(dr, PRO_G, GREEN); _dot(dr, PRO_B, BLUE)
    panel_box(dr, [790, 150, 1230, 560])
    ox, oy, sx, sy = 830, 500, 350, 290
    dr.line([ox, oy, ox + sx, oy], fill=MUT, width=2)
    dr.line([ox, oy, ox, oy - sy], fill=MUT, width=2)
    text_a(im, (ox + sx - 6, oy - 44), "linear in", f_sm, MUT, 1.0,
           anchor="rm")
    text_a(im, (ox - 16, oy - sy), "encoded", f_sm, MUT, 1.0, anchor="rm")
    tt = np.linspace(0.0, 1.0, 240)
    enc = np.where(tt < TOE_LIN, 16.0 * tt, np.power(tt, 1 / 1.8))
    pts = [(ox + sx * float(a), oy - sy * float(b))
           for a, b in zip(tt, enc)]
    dr.line(pts, fill=PURPLE, width=5)
    text_a(im, (1010, 196), "Gamma 1.8", F(FB, 24), PURPLE, 1.0,
           anchor="mm")
    text_a(im, (1010, 530), "Linear toe below 1/512 ≈ 0.001953",
           F(FR, 18), GOLD, ease((t - A[5] - 0.7) / 0.6), anchor="mm")
    return im

# ==================================================================
# BEAT 3 — The Tax: Imaginary Colors, Sixteen Bits
# ==================================================================
_BAR_CACHE = {}

def _grad_bar(levels, wdt=1040, hgt=110):
    """One smooth dawn-sky gradient (ProPhoto code values) quantized
    to `levels` code steps per channel and converted to the sRGB
    screen through the real ROMM decode: at 256 levels the channels
    advance in flat runs and jumps of up to 7 display levels (the
    staircase traced in beat 3's final segment), at 65536 every step
    is a single level. Computed per column, cached across frames."""
    if (levels, hgt) in _BAR_CACHE:
        return _BAR_CACHE[(levels, hgt)]
    xs = np.linspace(0, 1, wdt)
    # Dawn-sky ramp: the ProPhoto code values of display colors
    # (8, 26, 86) -> (196, 178, 150), computed through the inverse
    # chain (sRGB -> XYZ/D65 -> Bradford -> XYZ/D50 -> ROMM encode).
    c0 = np.array([0.107, 0.085, 0.249])
    c1 = np.array([0.667, 0.643, 0.536])
    img = np.zeros((hgt, wdt, 3), dtype=np.uint8)
    for i, u in enumerate(xs):
        enc = c0 + (c1 - c0) * u
        enc = np.round(enc * (levels - 1)) / (levels - 1)
        img[:, i, :] = pro_values_to_display255(enc)
    out = Image.fromarray(img, "RGB").convert("RGBA")
    _BAR_CACHE[(levels, hgt)] = out
    return out

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (96, 84), "Colors That Do Not Exist",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        draw_diagram(im, dr, pro=(PRO_R, PRO_G, PRO_B), imaginary=True)
        _dot(dr, PRO_B, BLUE, r=10)
        if t >= A[1]:
            _chip(im, dr, (790, 200, 1230, 308), "≈13% Imaginary",
                  "About an eighth of the encodable gamut",
                  ease((t - A[1]) / 0.6), title_col=PURPLE)
        if t >= A[2]:
            bx, bw = 790, 396
            text_a(im, (bx, 400), "Real surface colors covered",
                   f_lab, FG, ease((t - A[2]) / 0.6))
            dr.rectangle([bx, 434, bx + bw * 0.90, 472], fill=GREEN)
            text_a(im, (bx, 506), "≈90% — nearly every color a real "
                   "surface reflects", f_sm, MUT,
                   ease((t - A[2] - 0.3) / 0.6))
        return im
    if t < A[5]:
        text_a(im, (96, 84), "Spread Thin, Eight Bits Break Into Bands",
               f_big, FG, ease((t - A[3]) / 0.6))
        im.alpha_composite(_grad_bar(65536), (120, 180))
        text_a(im, (120, 322), "The gradient itself — smooth",
               f_lab, FG, 1.0)
        if t >= A[4]:
            im.alpha_composite(_grad_bar(256), (120, 400))
            text_a(im, (120, 542), "ProPhoto at 8 bits per channel — "
                   "the steps show as bands", f_lab, RED,
                   ease((t - A[4]) / 0.6))
            text_a(im, (120, 580), "Flat runs, then jumps — the eye "
                   "reads them as contour bands", f_sm, MUT,
                   ease((t - A[4] - 0.4) / 0.6))
        return im
    text_a(im, (96, 84), "Sixteen Bits: Effectively Mandatory",
           f_big, FG, ease((t - A[5]) / 0.6))
    im.alpha_composite(_grad_bar(256, hgt=90), (120, 150))
    text_a(im, (120, 272), "8 bits per channel — bands", f_lab, RED, 1.0)
    im.alpha_composite(_grad_bar(65536, hgt=90), (120, 300))
    text_a(im, (120, 422), "16 bits per channel — smooth", f_lab, GREEN,
           1.0)
    # one channel's codes over a short slice of the ramp,
    # magnified: the 8-bit staircase vs the 16-bit ramp (real codes)
    panel_box(dr, [120, 452, 1160, 566])
    tx0, tx1, ty0, ty1 = 150, 1130, 478, 548
    _c0 = np.array([0.107, 0.085, 0.249])
    _c1 = np.array([0.667, 0.643, 0.536])
    for levels, col in ((256, RED), (65536, GREEN)):
        pts = []
        for k in range(221):
            u = 0.30 + 0.06 * k / 220
            enc = _c0 + (_c1 - _c0) * u
            q = np.round(enc * (levels - 1)) / (levels - 1)
            pts.append((tx0 + (tx1 - tx0) * k / 220,
                        ty1 - (ty1 - ty0) * float(q[2] - 0.330) / 0.028))
        dr.line(pts, fill=col, width=3)
    text_a(im, (150, 482), "Blue channel codes — one slice", F(FR, 17),
           FG, 1.0)
    text_a(im, (150, 508), "of the ramp, magnified", F(FR, 17), MUT, 1.0)
    text_a(im, (1130, 520), "8-bit steps", F(FR, 17), RED, 1.0,
           anchor="rm")
    text_a(im, (1130, 546), "16-bit smooth", F(FR, 17), GREEN, 1.0,
           anchor="rm")
    w_never = word_start(3, 5, 13)   # "never" in the closing sentence
    if t >= w_never:
        _chip(im, dr, (330, 584, 950, 676), "Never Edit ProPhoto in 8-Bit",
              "Adobe's own guidance", ease((t - w_never) / 0.6),
              title_col=GOLD)
    return im

# ==================================================================
# BEAT 4 — A Master Space, Never a Delivery Space
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (96, 84), "At the Top of the Editing Chain",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        boxes = [(70, 280, 330, 400, "Camera", FG),
                 (470, 260, 810, 420, "ProPhoto Master", PURPLE),
                 (950, 200, 1210, 320, "sRGB — Web", CYAN),
                 (950, 360, 1210, 480, "Press Profile", GOLD)]
        for x0, y0, x1, y1, lab, col in boxes:
            panel_box(dr, [x0, y0, x1, y1])
            text_a(im, ((x0 + x1) / 2, (y0 + y1) / 2), lab, F(FB, 26),
                   col, 1.0, anchor="mm")
        for (x0, y0, x1, y1) in [(342, 340, 458, 340), (822, 300, 938, 260),
                                 (822, 380, 938, 420)]:
            dr.line([x0, y0, x1, y1], fill=MUT, width=4)
            dr.polygon([(x1, y1), (x1 - 18, y1 - 9), (x1 - 18, y1 + 9)],
                       fill=MUT)
        text_a(im, (1080, 168), "Delivery: convert down", f_sm, MUT, 1.0,
               anchor="mm")
        if t >= A[1]:
            _chip(im, dr, (330, 500, 950, 608), "Lightroom Develop Space",
                  "ProPhoto primaries + D50 — with a linear tone curve",
                  ease((t - A[1]) / 0.6), title_col=CYAN)
        if t >= A[2]:
            _paste_band(im, ease((t - A[2]) / 0.6))
            _band_fit(im, 648, "No monitor or printer can show most of it",
                      ease((t - A[2]) / 0.6))
        return im
    if t < A[5]:
        _paste_band(im, 1.0)
        _band_fit(im, 330, "Treat it as the negative, not the print",
                  ease((t - A[3]) / 0.6))
        panel_box(dr, [240, 420, 1040, 560])
        text_a(im, (640, 472), "The widest container you keep", f_lab,
               FG, ease((t - A[3] - 0.4) / 0.6), anchor="mm")
        text_a(im, (640, 518), "Every smaller version is made from it",
               f_sm, MUT, ease((t - A[3] - 0.7) / 0.6), anchor="mm")
        return im
    _chip(im, dr, (240, 200, 1040, 330), "Next: ACEScg",
          "Cinema's answer — keep everything, scene-referred",
          ease((t - A[5]) / 0.6), title_col=PURPLE)
    _paste_band(im, ease((t - A[5] - 0.5) / 0.6))
    _band_fit(im, 620, "Stills went wide — past the edge of vision itself",
              ease((t - A[5] - 0.5) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
