"""Animated clips for the Adobe RGB episode — What is Adobe RGB?
(1280x720), Episode 129, Color Spaces and Models atlas.

Created Dec 30, 2026, from scratch under the owner's atlas commission.
Four beats rendered at FULL segment length (no looping in the build),
30 fps true unique frames, timed from the ASR sentence anchors in
timings.json. Flat 2D computed diagrams (the Dec 28, 2026 standard):
every color on screen is a REAL conversion — primaries matrices are
built from the published xy primaries and the D65 white in numpy, the
chromaticity diagram is drawn from tabulated CIE 1931 spectral-locus
points embedded below, and the profile-trap panels decode the same
code values two ways (Adobe RGB vs read-as-sRGB) so the desaturation
on screen is the actual arithmetic, not an illustration of it:

  Beat 1 — the sRGB triangle inside the locus; the cyan-green hole a
  press can print into; a swatch strip along the green line that
  visibly clips flat where sRGB runs out.
  Beat 2 — THE money visual: red and blue stay, the green primary
  animates from (0.30, 0.60) to (0.21, 0.71) and the triangle morphs;
  then the pure 563/256 power law against sRGB's piecewise curve;
  then the 35.9% -> 52.1% diagram-area readouts.
  Beat 3 — 8-bit banding, computed by quantizing a real gradient two
  ways; the 160 vs 80 cd/m^2 reference whites; output-referred.
  Beat 4 — the profile trap: one grid of Adobe-encoded colors decoded
  correctly vs read as raw sRGB; the web mistake; the ProPhoto
  hand-off. No CMYK press-gamut outline is drawn — no primary point
  set was sourced, so it is omitted rather than invented (source.md).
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
TAIL_PAD = {1: 0.4, 2: 0.23, 3: 0.4}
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
# REAL color math — primaries matrices from xy + D65 (CIE 15 method)
# ==================================================================
def _matrix_from_primaries(R, G, B, Wxy):
    def _xyz(xy):
        x, y = xy
        return np.array([x / y, 1.0, (1 - x - y) / y])
    M = np.column_stack([_xyz(R), _xyz(G), _xyz(B)])
    S = np.linalg.solve(M, _xyz(Wxy))
    return M * S

D65 = (0.3127, 0.3290)
SRGB_R, SRGB_G, SRGB_B = (0.64, 0.33), (0.30, 0.60), (0.15, 0.06)
ADO_R, ADO_G, ADO_B = (0.64, 0.33), (0.21, 0.71), (0.15, 0.06)
M_SRGB = _matrix_from_primaries(SRGB_R, SRGB_G, SRGB_B, D65)
M_ADOBE = _matrix_from_primaries(ADO_R, ADO_G, ADO_B, D65)
M_SRGB_INV = np.linalg.inv(M_SRGB)
GAMMA_ADOBE = 563.0 / 256.0   # 2.19921875 exactly, per the spec

def _srgb_encode(lin):
    lin = np.asarray(lin, dtype=np.float64)
    return np.where(lin <= 0.0031308, 12.92 * lin,
                    1.055 * np.power(np.clip(lin, 0, None), 1 / 2.4) - 0.055)

def _srgb_decode(enc):
    enc = np.asarray(enc, dtype=np.float64)
    return np.where(enc <= 0.04045, enc / 12.92,
                    ((enc + 0.055) / 1.055) ** 2.4)

def xyz_to_srgb255(xyz):
    lin = np.asarray(xyz, dtype=np.float64) @ M_SRGB_INV.T
    enc = _srgb_encode(np.clip(lin, 0, None))
    return tuple(int(round(c)) for c in np.clip(enc, 0, 1) * 255), \
        bool(np.all(lin >= -1e-9) and np.all(lin <= 1 + 1e-9))

def xyy_to_srgb255(x, y, Y):
    xyz = np.array([x / y * Y, Y, (1 - x - y) / y * Y])
    return xyz_to_srgb255(xyz)

def adobe_values_to_display255(enc):
    """Adobe RGB code values -> the sRGB display values a correct,
    profile-honoring viewer shows (decode Adobe gamma + primaries,
    re-encode for the sRGB screen)."""
    lin = np.power(np.asarray(enc, dtype=np.float64), GAMMA_ADOBE)
    xyz = lin @ M_ADOBE.T
    return xyz_to_srgb255(xyz)[0]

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

def draw_locus(im, dr, tri_srgb=True, tri_adobe=None, ghost=False):
    """The chromaticity diagram: filled locus, optional triangles.
    tri_adobe: None, or the (R, G, B) triple to draw in gold."""
    pts = [_pt((x, y)) for _, x, y in LOCUS]
    dr.polygon(pts, fill=(18, 20, 34))
    dr.line(pts + [pts[0]], fill=(205, 205, 215), width=3, joint="curve")
    # wavelength ticks on the locus
    for wl, x, y in LOCUS:
        if wl in (460, 500, 540, 580, 620):
            text_a(im, (_px(x) - 6, _py(y)), str(wl), F(FR, 15), MUT, 1.0,
                   anchor="rm")
    text_a(im, (DX1 - 4, DY1 + 26), "x", F(FB, 20), MUT, 1.0, anchor="mm")
    text_a(im, (_px(0.02), _py(0.86)), "y", F(FB, 20), MUT, 1.0, anchor="mm")
    text_a(im, (_px(0.45), _py(0.10)), "Spectral locus — CIE 1931",
           F(FR, 17), MUT, 1.0, anchor="mm")
    if ghost and tri_srgb:
        g = [_pt(p) for p in (SRGB_R, SRGB_G, SRGB_B)]
        dr.line(g + [g[0]], fill=mix(BG, CYAN, 0.45), width=2)
    if tri_srgb and not ghost:
        g = [_pt(p) for p in (SRGB_R, SRGB_G, SRGB_B)]
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).polygon(g, fill=CYAN + (46,))
        im.alpha_composite(ov)
        dr.line(g + [g[0]], fill=CYAN, width=3)
    if tri_adobe is not None:
        g = [_pt(p) for p in tri_adobe]
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).polygon(g, fill=GOLD + (52,))
        im.alpha_composite(ov)
        dr.line(g + [g[0]], fill=GOLD, width=4)

def _dot(dr, xy, col, r=9):
    x, y = _pt(xy)
    dr.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=FG, width=2)

def _swatch(dr, box, rgb, edge=EDGE, width=2):
    dr.rounded_rectangle(box, 10, fill=rgb, outline=edge, width=width)

# ==================================================================
# BEAT 1 — The Colors the Press Could Print
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "The Press Could Print More Than sRGB",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        draw_locus(im, dr, tri_srgb=True)
        # the hole: locus arc 480..560 nm vs the sRGB B-G edge
        arc = [_pt((x, y)) for wl, x, y in LOCUS if 480 <= wl <= 560]
        hole = arc + [_pt(SRGB_G), _pt((0.2153, 0.295))]
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).polygon(hole, fill=(255, 110, 70, 110))
        im.alpha_composite(ov)
        dr.line(arc, fill=RED, width=3)
        for xy, lab, col in [(SRGB_R, "R", RED), (SRGB_G, "G", GREEN),
                             (SRGB_B, "B", BLUE)]:
            _dot(dr, xy, col)
        _chip(im, dr, (790, 210, 1230, 318), "Outside sRGB",
              "Cyans and greens a press can print",
              ease((t - A[1]) / 0.6) if t >= A[1] else 0.0, title_col=RED)
        _chip(im, dr, (790, 352, 1230, 460), "sRGB",
              "Built for monitors and the web",
              ease((t - A[0] - 0.5) / 0.6), title_col=CYAN)
        return im
    if t < A[3]:
        text_a(im, (96, 84), "The Hole Sits in Cyans and Greens",
               f_big, FG, ease((t - A[2]) / 0.6))
        # strip along the line D65 white -> Adobe green (0.21,0.71),
        # Y=0.25, rendered honestly: the line leaves the sRGB triangle
        # about 42% along, and past that edge the colors clip.
        x0, x1, y0, y1 = 110, 1170, 280, 400
        strip = np.zeros((y1 - y0, x1 - x0, 3), dtype=np.uint8)
        clip_at = None
        for i in range(x1 - x0):
            u = i / (x1 - x0 - 1)
            x = 0.3127 + (0.21 - 0.3127) * u
            y = 0.3290 + (0.71 - 0.3290) * u
            rgb, in_g = xyy_to_srgb255(x, y, 0.25)
            strip[:, i, :] = rgb
            if not in_g and clip_at is None:
                clip_at = i
        im.alpha_composite(Image.fromarray(strip, "RGB").convert("RGBA"),
                           (x0, y0))
        dr.rectangle([x0, y0, x1, y1], outline=EDGE, width=2)
        if clip_at is not None:
            cx = x0 + clip_at
            dr.line([cx, y0 - 26, cx, y1 + 26], fill=RED, width=4)
            text_a(im, (cx, y0 - 58), "sRGB runs out here",
                   f_lab, RED, 1.0, anchor="mm")
            text_a(im, ((cx + x1) / 2, y1 + 58),
                   "Outside — sRGB clips it", f_lab, RED, 1.0, anchor="mm")
            text_a(im, ((x0 + cx) / 2, y1 + 58), "Inside sRGB",
                   f_lab, CYAN, 1.0, anchor="mm")
        text_a(im, (640, 560), "Colors along the line from white (D65) "
               "to Adobe green (0.21, 0.71)",
               f_sm, MUT, 1.0, anchor="mm")
        return im
    panel_box(dr, [240, 180, 1040, 460])
    text_a(im, (640, 272), "Adobe RGB (1998)", F(FB, 72), GOLD,
           ease((t - A[3]) / 0.7), anchor="mm")
    text_a(im, (640, 348), "Adobe Systems — 1998", f_lab, FG,
           ease((t - A[3] - 0.3) / 0.7), anchor="mm")
    text_a(im, (640, 402), "A working space for photography and print",
           f_lab, CYAN, ease((t - A[3] - 0.5) / 0.7), anchor="mm")
    return im

# ==================================================================
# BEAT 2 — One Primary Moves
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Only One Primary Moves",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        draw_locus(im, dr, tri_srgb=True)
        for xy, lab, col in [(SRGB_R, "R (0.64, 0.33)", RED),
                             (SRGB_G, "G (0.30, 0.60)", GREEN),
                             (SRGB_B, "B (0.15, 0.06)", BLUE)]:
            _dot(dr, xy, col)
            x, y = _pt(xy)
            text_a(im, (x + 18, y - 4), lab, F(FB, 19), col, 1.0)
        if t >= A[1]:
            _chip(im, dr, (790, 200, 1230, 292), "Red — Unchanged",
                  "(0.64, 0.33), as in sRGB",
                  ease((t - A[1]) / 0.6), title_col=RED)
            _chip(im, dr, (790, 316, 1230, 408), "Blue — Unchanged",
                  "(0.15, 0.06), as in sRGB",
                  ease((t - A[1] - 0.5) / 0.6), title_col=BLUE)
        return im
    if t < A[4]:
        text_a(im, (96, 84), "Green Jumps Toward the Spectral Locus",
               f_big, FG, ease((t - A[2]) / 0.6))
        u = ease((t - A[2]) / max(0.1, A[3] - A[2]))
        gx = 0.30 + (0.21 - 0.30) * u
        gy = 0.60 + (0.71 - 0.60) * u
        draw_locus(im, dr, tri_srgb=False, ghost=True,
                   tri_adobe=(ADO_R, (gx, gy), ADO_B))
        _dot(dr, SRGB_R, RED); _dot(dr, SRGB_B, BLUE)
        _dot(dr, (gx, gy), GREEN, r=11)
        x, y = _pt((gx, gy))
        text_a(im, (x + 20, y - 6), f"G ({gx:.2f}, {gy:.2f})",
               F(FB, 21), GREEN, 1.0)
        if t >= A[3]:
            _dot(dr, D65, FG, r=7)
            wx, wy = _pt(D65)
            text_a(im, (wx + 16, wy + 22), "D65", F(FB, 19), FG, 1.0)
            _chip(im, dr, (790, 230, 1230, 338), "White Point D65",
                  "(0.3127, 0.3290) — unchanged",
                  ease((t - A[3]) / 0.6), title_col=FG)
        return im
    if t < A[5]:
        text_a(im, (96, 84), "One Pure Power Law: Gamma 563/256",
               f_big, FG, ease((t - A[4]) / 0.6))
        ox, oy, sx, sy = 170, 590, 880, 380
        dr.line([ox, oy, ox + sx, oy], fill=MUT, width=2)
        dr.line([ox, oy, ox, oy - sy], fill=MUT, width=2)
        text_a(im, (ox + sx, oy + 34), "linear in", f_sm, MUT, 1.0,
               anchor="mm")
        text_a(im, (ox - 22, oy - sy), "encoded out", f_sm, MUT, 1.0,
               anchor="rm")
        tt = np.linspace(0.0, 1.0, 240)
        ado = np.power(tt, 1.0 / GAMMA_ADOBE)
        srg = _srgb_encode(tt)
        pa = [(ox + sx * float(a), oy - sy * float(b))
              for a, b in zip(tt, ado)]
        ps = [(ox + sx * float(a), oy - sy * float(b))
              for a, b in zip(tt, srg)]
        dr.line(ps, fill=CYAN, width=3)
        dr.line(pa, fill=GOLD, width=5)
        text_a(im, (ox + 30, oy - sy - 44),
               "Adobe RGB: one power law, 2.1992", F(FB, 22), GOLD, 1.0)
        text_a(im, (ox + sx * 0.40, oy - sy * 0.30),
               "sRGB: piecewise", F(FB, 22), CYAN, 1.0)
        _chip(im, dr, (830, 452, 1230, 544), "No Linear Toe",
              "No straight segment near black",
              ease((t - A[4] - 0.8) / 0.6), title_col=GOLD)
        return im
    # area readouts (published diagram-area figures, source.md)
    text_a(im, (96, 84), "The Triangle Grows by About Half",
           f_big, FG, ease((t - A[5]) / 0.6))
    draw_locus(im, dr, tri_srgb=True, tri_adobe=(ADO_R, ADO_G, ADO_B))
    _dot(dr, ADO_G, GREEN)
    bx, bw = 800, 380
    for i, (lab, pct, col) in enumerate(
            [("sRGB", 35.9, CYAN), ("Adobe RGB", 52.1, GOLD)]):
        y = 250 + i * 150
        text_a(im, (bx, y), lab, f_lab, col, 1.0)
        dr.rectangle([bx, y + 38, bx + bw * pct / 60.0, y + 76],
                     fill=col)
        text_a(im, (bx, y + 92), f"about {pct}% of the diagram",
               f_sm, FG, 1.0)
    text_a(im, (800, 560), "Share of the CIE 1931 xy diagram's",
           f_sm, MUT, 1.0)
    text_a(im, (800, 590), "visible area (diagram-area coverage)",
           f_sm, MUT, 1.0)
    return im

# ==================================================================
# BEAT 3 — Big Enough, Small Enough
# ==================================================================
def _quant_bar(levels, wdt=1040, hgt=110):
    """A cyan->green gradient (real Adobe-linear colors, encoded for
    the sRGB screen) quantized to `levels` code steps: few levels =
    visible bands, 256 = smooth. Computed per column in numpy."""
    xs = np.linspace(0, 1, wdt)
    c0 = np.array([0.05, 0.55, 0.45])   # Adobe-encoded cyan
    c1 = np.array([0.25, 0.85, 0.25])   # Adobe-encoded green
    img = np.zeros((hgt, wdt, 3), dtype=np.uint8)
    for i, u in enumerate(xs):
        enc = c0 + (c1 - c0) * u
        enc = np.round(enc * (levels - 1)) / (levels - 1)
        img[:, i, :] = adobe_values_to_display255(enc)
    return Image.fromarray(img, "RGB").convert("RGBA")

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[1]:
        text_a(im, (96, 84), "Big Enough for the Press",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        draw_locus(im, dr, tri_srgb=True, tri_adobe=(ADO_R, ADO_G, ADO_B))
        _dot(dr, ADO_G, GREEN)
        _chip(im, dr, (790, 240, 1230, 348), "Adobe RGB",
              "The press fits inside",
              ease((t - A[0] - 0.6) / 0.6), title_col=GOLD)
        return im
    if t < A[3]:
        text_a(im, (96, 84), "Wider Still, and Eight Bits Break",
               f_big, FG, ease((t - A[1]) / 0.6))
        im.alpha_composite(_quant_bar(256), (120, 190))
        text_a(im, (120, 336), "Adobe RGB at 8 bits — the gradient holds",
               f_lab, GOLD, 1.0)
        im.alpha_composite(_quant_bar(28), (120, 420))
        text_a(im, (120, 566), "A much wider space at 8 bits — "
               "the same steps, spread thinner: bands",
               f_lab, RED, 1.0)
        return im
    if t < A[4]:
        text_a(im, (96, 84), "A Brighter Reference Display",
               f_big, FG, ease((t - A[3]) / 0.6))
        for i, (lab, val, col) in enumerate(
                [("Adobe RGB reference white", 160, GOLD),
                 ("sRGB reference white", 80, CYAN)]):
            y = 230 + i * 170
            text_a(im, (140, y), lab, f_lab, col, 1.0)
            dr.rectangle([140, y + 30, 140 + val * 5.4, y + 78], fill=col)
            text_a(im, (140 + val * 5.4 + 22, y + 54), f"{val} cd/m²",
                   F(FB, 26), FG, 1.0, anchor="lm")
        return im
    _chip(im, dr, (240, 190, 1040, 320), "Output-Referred",
          "ISO 22028-1 image state", ease((t - A[4]) / 0.6))
    if t >= A[4] + 0.8:
        _chip(im, dr, (240, 360, 1040, 490), "Not Scene-Referred",
              "Rendered colors — not raw scene measurements",
              ease((t - A[4] - 0.8) / 0.6), title_col=CYAN)
    _paste_band(im, ease((t - A[4] - 1.4) / 0.6))
    _band_fit(im, 630, "A working space, not a scene capture",
              ease((t - A[4] - 1.4) / 0.6))
    return im

# ==================================================================
# BEAT 4 — The Profile Trap
# ==================================================================
_GRID = [(0.10, 0.75, 0.55), (0.15, 0.85, 0.30), (0.00, 0.60, 0.70),
         (0.20, 0.90, 0.60), (0.85, 0.25, 0.15), (0.90, 0.60, 0.10),
         (0.25, 0.35, 0.90), (0.60, 0.20, 0.75), (0.05, 0.50, 0.35),
         (0.35, 0.80, 0.20), (0.95, 0.85, 0.20), (0.10, 0.40, 0.90)]

def _grid(im, dr, box, correct):
    x0, y0, x1, y1 = box
    cw = (x1 - x0) / 4; ch = (y1 - y0) / 3
    for i, enc in enumerate(_GRID):
        if correct:
            rgb = adobe_values_to_display255(enc)
        else:  # read as sRGB: the raw code values go straight to screen
            rgb = tuple(int(round(c * 255)) for c in enc)
        cx, cy = x0 + (i % 4) * cw, y0 + (i // 4) * ch
        dr.rectangle([cx + 3, cy + 3, cx + cw - 3, cy + ch - 3], fill=rgb)

def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[1]:
        text_a(im, (96, 84), "Every Program Must Honor the Profile",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        boxes = [(90, 300, 370, 420, "Camera", FG),
                 (500, 300, 780, 420, "Edit", GOLD),
                 (910, 300, 1190, 420, "Print / Web", FG)]
        for x0, y0, x1, y1, lab, col in boxes:
            panel_box(dr, [x0, y0, x1, y1])
            text_a(im, ((x0 + x1) / 2, (y0 + y1) / 2), lab, F(FB, 30),
                   col, 1.0, anchor="mm")
        for x in (382, 792):
            dr.line([x, 360, x + 106, 360], fill=MUT, width=4)
            dr.polygon([(x + 106, 360), (x + 88, 350), (x + 88, 370)],
                       fill=MUT)
        text_a(im, (640, 262), "Adobe RGB", F(FB, 24), GOLD, 1.0,
               anchor="mm")
        _chip(im, dr, (390, 480, 890, 580), "ICC Profile",
              "The label that tells the numbers their space",
              ease((t - A[0] - 0.5) / 0.6))
        return im
    if t < A[3]:
        text_a(im, (96, 84), "Same Numbers, Two Readings",
               f_big, FG, ease((t - A[1]) / 0.6))
        panel_box(dr, [70, 170, 610, 560])
        _grid(im, dr, (86, 226, 594, 544), correct=True)
        text_a(im, (340, 198), "Profile Honored", F(FB, 24), GOLD, 1.0,
               anchor="mm")
        panel_box(dr, [670, 170, 1210, 560])
        _grid(im, dr, (686, 226, 1194, 544), correct=False)
        text_a(im, (940, 198), "Read as sRGB", F(FB, 24), RED, 1.0,
               anchor="mm")
        if t >= A[2]:
            _chip(im, dr, (700, 584, 1180, 668), "Flat and Desaturated",
                  "The wide-gamut colors get squeezed",
                  ease((t - A[2]) / 0.6), title_col=RED)
        return im
    if t < A[4]:
        text_a(im, (96, 84), "The Classic Web Mistake",
               f_big, FG, ease((t - A[3]) / 0.6))
        panel_box(dr, [190, 180, 1090, 470])
        text_a(im, (640, 250), "Edited in Adobe RGB", f_lab, GOLD, 1.0,
               anchor="mm")
        text_a(im, (640, 322), "Posted to the web", f_lab, FG, 1.0,
               anchor="mm")
        text_a(im, (640, 394), "without converting to sRGB first",
               f_lab, RED, 1.0, anchor="mm")
        _paste_band(im, ease((t - A[3] - 0.8) / 0.6))
        _band_fit(im, 620, "…and the careful edit looks dull",
                  ease((t - A[3] - 0.8) / 0.6))
        return im
    _chip(im, dr, (170, 180, 620, 290), "Honor the Profile",
          "Every program in the chain", ease((t - A[4]) / 0.6))
    _chip(im, dr, (660, 180, 1110, 290), "Convert on Export",
          "To sRGB, for the web", ease((t - A[4] - 0.5) / 0.6),
          title_col=CYAN)
    if t >= A[5]:
        _chip(im, dr, (290, 360, 990, 490), "Next: ProPhoto RGB",
              "The maximalist — primaries pushed far past this compromise",
              ease((t - A[5]) / 0.6), title_col=PURPLE)
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
