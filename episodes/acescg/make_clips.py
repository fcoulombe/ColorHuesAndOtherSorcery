"""Animated clips for the ACEScg episode — What is ACEScg? (1280x720),
Episode 131, Color Spaces and Models atlas.

Created Dec 30, 2026, from scratch under the owner's atlas commission.
Four beats rendered at FULL segment length (no looping in the build),
30 fps, timed from the ASR sentence anchors in timings.json. Flat 2D
computed diagrams (the Dec 28, 2026 standard): the CIE xy diagram is
drawn from tabulated CIE 1931 spectral-locus points, the AP0 / AP1
triangles from their real primaries (ST 2065-1 / ACEScg spec), the
linear-vs-gamma blur strips and the same-triplet swatches are computed
in numpy from the primaries matrices derived in this file:

  Beat 1 — many private pipelines tangling, then converging on one
  scene-referred home (ACES) with outputs to any screen.
  Beat 2 — the xy diagram: AP0 (archive, imaginary primaries, D60
  white, half-float OpenEXR) and AP1 (the smaller working triangle).
  Beat 3 — working in ACEScg: light adding, a computed linear-vs-gamma
  blur, the ACEScc / ACEScct log curves with the real toe threshold,
  and the archive / render / grade rule.
  Beat 4 — AP0 <-> AP1 matrix conversion (same white), the relabeling
  error shown as two computed swatches from one triplet, the
  unbounded float scale, and the scRGB hand-off.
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
TAIL_PAD = {1: 0.45, 2: 0.45, 3: 0.42}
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
# ==================================================================
# REAL color math: CIE 1931 locus, AP0 / AP1 primaries (ST 2065-1 /
# ACEScg specification), primaries matrices derived from xy + white.
# ==================================================================
AP0 = [(0.73470, 0.26530), (0.00000, 1.00000), (0.00010, -0.07700)]
AP1 = [(0.713, 0.293), (0.165, 0.830), (0.128, 0.044)]
WHITE_XY = (0.32168, 0.33767)   # ACES white, approximately D60

LOCUS = [(0.1741, 0.0050), (0.1738, 0.0049), (0.1714, 0.0051),
         (0.1644, 0.0109), (0.1440, 0.0297), (0.0913, 0.1327),
         (0.0082, 0.5384), (0.0743, 0.8338), (0.2296, 0.7543),
         (0.3731, 0.6245), (0.5125, 0.4866), (0.6270, 0.3725),
         (0.6915, 0.3083), (0.7190, 0.2809), (0.7300, 0.2700),
         (0.7334, 0.2666), (0.7347, 0.2653)]

M_XYZ2SRGB = np.array([
    [3.2404542, -1.5371385, -0.4985314],
    [-0.9692660, 1.8760108, 0.0415560],
    [0.0556434, -0.2040259, 1.0572252]])


def xy_to_xyz(xy, Y=1.0):
    x, y = xy
    return np.array([x / y * Y, Y, (1 - x - y) / y * Y])


def xyz_to_srgb255(xyz, scale=True):
    lin = np.asarray(xyz, dtype=np.float64) @ M_XYZ2SRGB.T
    if scale and lin.max() > 0:
        lin = lin / lin.max()  # chromaticity swatch: hue at full strength
    srgb = np.where(lin <= 0.0031308, 12.92 * np.clip(lin, 0, None),
                    1.055 * np.power(np.clip(lin, 0, None), 1 / 2.4) - 0.055)
    return tuple(int(round(c)) for c in np.clip(srgb, 0, 1) * 255)


def primaries_matrix(prims, white_xy):
    """RGB->XYZ matrix from primaries + white (standard derivation)."""
    P = np.stack([xy_to_xyz(p) for p in prims], axis=1)  # columns R,G,B at Y=1
    W = xy_to_xyz(white_xy)
    S = np.linalg.solve(P, W)
    return P * S  # scale each primary column


M_AP0 = primaries_matrix(AP0, WHITE_XY)
M_AP1 = primaries_matrix(AP1, WHITE_XY)


def triplet_swatch(M, rgb):
    """Display sRGB (tone-mapped by max) of an RGB triplet under matrix M."""
    xyz = M @ np.array(rgb, dtype=np.float64)
    lin = xyz @ M_XYZ2SRGB.T
    if lin.max() > 1.0:
        lin = lin / lin.max()
    srgb = np.where(lin <= 0.0031308, 12.92 * np.clip(lin, 0, None),
                    1.055 * np.power(np.clip(lin, 0, None), 1 / 2.4) - 0.055)
    return tuple(int(round(c)) for c in np.clip(srgb, 0, 1) * 255)


def lin_gray(v):
    """sRGB display color of a linear gray value v in [0,1]."""
    s = 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055
    c = int(round(min(1.0, max(0.0, s)) * 255))
    return (c, c, c)


# xy plot geometry (beat 2 diagram, also reused small in beat 4)
def _xy_map(xy, box):
    x0, y0, x1, y1 = box
    X = x0 + (xy[0] - (-0.10)) / (0.85 - (-0.10)) * (x1 - x0)
    Y = y1 - (xy[1] - (-0.16)) / (1.06 - (-0.16)) * (y1 - y0)
    return (X, Y)


def draw_xy_diagram(im, dr, box, ap0_a=1.0, ap1_a=0.0, white_a=0.0,
                    labels=True):
    panel_box(dr, box)
    pts = [_xy_map(p, box) for p in LOCUS]
    # locus fill: fan from white point, per-edge computed colors
    wpt = _xy_map(WHITE_XY, box)
    for i in range(len(pts) - 1):
        col = xyz_to_srgb255(xy_to_xyz(LOCUS[i]))
        col = mix(col, BG, 0.35)
        dr.polygon([wpt, pts[i], pts[i + 1]], fill=col)
    dr.line(pts + [pts[0]], fill=FG, width=3)
    if ap0_a > 0:
        tri = [_xy_map(p, box) for p in AP0]
        n = len(tri)
        for i in range(n):
            a, b = tri[i], tri[(i + 1) % n]
            u = min(1.0, max(0.0, ap0_a * n - i))
            if u > 0:
                dr.line([a, (a[0] + (b[0] - a[0]) * u,
                             a[1] + (b[1] - a[1]) * u)], fill=GOLD, width=5)
        if labels and ap0_a >= 0.99:
            text_a(im, _xy_map((0.60, 0.06), box), "AP0", F(FB, 26), GOLD,
                   1.0, anchor="mm")
    if ap1_a > 0:
        tri = [_xy_map(p, box) for p in AP1]
        n = len(tri)
        for i in range(n):
            a, b = tri[i], tri[(i + 1) % n]
            u = min(1.0, max(0.0, ap1_a * n - i))
            if u > 0:
                dr.line([a, (a[0] + (b[0] - a[0]) * u,
                             a[1] + (b[1] - a[1]) * u)], fill=CYAN, width=5)
        if labels and ap1_a >= 0.99:
            text_a(im, _xy_map((0.47, 0.20), box), "AP1", F(FB, 26), CYAN,
                   1.0, anchor="mm")
    if white_a > 0:
        wx, wy = wpt
        dr.ellipse([wx - 8, wy - 8, wx + 8, wy + 8], fill=FG)
        if labels:
            text_a(im, (wx + 14, wy - 16), "D60 White", F(FB, 20), FG,
                   white_a, anchor="lm")


def _headline(im, t, s, col=FG, size=32):
    text_a(im, (96, 84), s, F(FB, size), col, ease((t - HDR_CLEAR) / 0.8))


# ==================================================================
# BEAT 1 — Cinema Needed One Home
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 25); f_sm = F(FR, 20)
    srcs = [("Camera A", (200, 90, 70)), ("Camera B", (80, 160, 200)),
            ("Renderer", (90, 190, 110)), ("Film Scan", (200, 170, 80))]
    ys = [170, 290, 410, 530]
    if t < A[2]:
        _headline(im, t, "Every Device Invented Its Own Numbers")
        outs = [("House One", 250), ("House Two", 400), ("House Three", 550)]
        for (name, col), y in zip(srcs, ys):
            panel_box(dr, (70, y - 42, 330, y + 42))
            dr.rectangle([96, y - 20, 140, y + 20], fill=col)
            text_a(im, (160, y), name, f_lab, FG, 1.0, anchor="lm")
        for name, y in outs:
            panel_box(dr, (950, y - 42, 1210, y + 42))
            text_a(im, (1080, y), name, f_lab, FG, 1.0, anchor="mm")
        # tangled private pipelines: every source to every house, offset
        for i, ((_, col), y) in enumerate(zip(srcs, ys)):
            for j, (_, oy) in enumerate(outs):
                off = (i - 1.5) * 16 + (j - 1) * 10
                dr.line([(330, y), (640, y + off), (950, oy)],
                        fill=mix(col, BG, 0.25), width=3)
        text_a(im, (640, 640), "Private Pipelines, Rebuilt on Every Film",
               f_sm, MUT, 1.0, anchor="mm")
        return im
    # convergence on one home
    u = ease((t - A[2]) / 1.2)
    _headline(im, t, "One Open System — ACES", col=GOLD)
    for (name, col), y in zip(srcs, ys):
        panel_box(dr, (70, y - 42, 330, y + 42))
        dr.rectangle([96, y - 20, 140, y + 20], fill=col)
        text_a(im, (160, y), name, f_lab, FG, 1.0, anchor="lm")
        dr.line([(330, y), (520, 340 + (y - 340) * (1 - u)), (700, 350)],
                fill=mix(col, BG, 0.25), width=3)
    panel_box(dr, (700, 270, 960, 430), fill=mix(PANEL, GOLD, 0.12),
              edge=GOLD, width=3)
    text_a(im, (830, 330), "ACES", F(FB, 44), GOLD, 1.0, anchor="mm")
    text_a(im, (830, 382), "One Common Home", f_sm, FG, 1.0, anchor="mm")
    if t >= A[3]:
        _chip(im, dr, (700, 470, 960, 560), "Scene-Referred",
              "Values proportional to scene light",
              ease((t - A[3]) / 0.6), title_col=CYAN)
    if t >= A[4]:
        outs = [("Television", 240), ("Projector", 350),
                ("Future Screen", 460)]
        for name, y in outs:
            dr.line([(960, 350), (1030, y)], fill=MUT, width=3)
            panel_box(dr, (1030, y - 34, 1245, y + 34))
            text_a(im, (1137, y), name, F(FB, 21), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 2 — Two Triangles, Two Jobs
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    box = (40, 120, 740, 690)
    f_lab = F(FB, 23); f_sm = F(FR, 20)
    if t < A[1]:
        _headline(im, t, "ACES2065-1 — The Archive Encoding")
        draw_xy_diagram(im, dr, box, ap0_a=ease((t - HDR_CLEAR) / 2.0))
        return im
    if t < A[3]:
        _headline(im, t, "AP0 — Imaginary Primaries, Nothing Outside")
        draw_xy_diagram(im, dr, box, ap0_a=1.0,
                        white_a=ease((t - A[2]) / 0.6) if t >= A[2] else 0.0)
        panel_box(dr, (770, 120, 1240, 690))
        rows = [("AP0 Primaries", GOLD),
                ("R  0.73470, 0.26530", FG), ("G  0.00000, 1.00000", FG),
                ("B  0.00010, -0.07700", FG),
                ("White Near D60", CYAN),
                ("0.32168, 0.33767", FG),
                ("Half-Float OpenEXR", CYAN), ("Linear — Scene-Referred", FG)]
        y = 168
        for txt, col in rows:
            big = txt.endswith("Primaries") or txt.startswith("White") \
                or txt.startswith("Half")
            text_a(im, (800, y), txt, f_lab if big else f_sm,
                   col if big else FG, 1.0, anchor="lm")
            y += 52 if big else 40
        return im
    # AP1 joins
    _headline(im, t, "AP1 — The Smaller Triangle You Work In", col=CYAN)
    draw_xy_diagram(im, dr, box, ap0_a=1.0, white_a=1.0,
                    ap1_a=ease((t - A[3]) / 1.6))
    panel_box(dr, (770, 120, 1240, 690))
    rows = [("AP1 Primaries", CYAN),
            ("R  0.713, 0.293", FG), ("G  0.165, 0.830", FG),
            ("B  0.128, 0.044", FG),
            ("Same White — Near D60", GOLD),
            ("Closer to Real Displays", FG),
            ("Still Far Beyond Any Screen", FG)]
    y = 168
    for txt, col in rows:
        big = txt.endswith("Primaries") or txt.startswith("Same")
        text_a(im, (800, y), txt, f_lab if big else f_sm,
               col if big else FG, 1.0, anchor="lm")
        y += 52 if big else 40
    if t >= A[4]:
        _paste_band(im, ease((t - A[4]) / 0.6))
        _band_fit(im, 640, "AP0 Keeps Everything — AP1 Is for Work",
                  ease((t - A[4]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — Working in ACEScg
# ==================================================================
def _blur_strips(im, dr, x, y, w=520):
    """One bright bar blurred two ways: linear light vs gamma-encoded.
    Both strips computed sample by sample."""
    f_sm = F(FR, 19); f_lab = F(FB, 22)
    sig = np.zeros(48); sig[20:28] = 1.0
    ker = np.array([1, 2, 3, 4, 5, 4, 3, 2, 1], dtype=float); ker /= ker.sum()
    lin = np.convolve(sig, ker, mode="same")
    enc = sig ** (1 / 2.2)
    gam = np.convolve(enc, ker, mode="same") ** 2.2
    sw = w / 48.0
    text_a(im, (x, y), "Blur in Linear Light", f_lab, CYAN, 1.0, anchor="lm")
    for i, v in enumerate(lin):
        dr.rectangle([x + i * sw, y + 30, x + (i + 1) * sw + 1, y + 78],
                     fill=lin_gray(float(v)))
    text_a(im, (x + w, y + 54), f"Peak {lin.max():.2f}", f_sm, MUT, 1.0,
           anchor="rm")
    text_a(im, (x, y + 104), "Blur in a Gamma Space", f_lab, RED, 1.0,
           anchor="lm")
    for i, v in enumerate(gam):
        dr.rectangle([x + i * sw, y + 134, x + (i + 1) * sw + 1, y + 182],
                     fill=lin_gray(float(v)))
    text_a(im, (x + w, y + 158), f"Peak {gam.max():.2f} — Energy Lost",
           f_sm, MUT, 1.0, anchor="rm")


def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 24); f_sm = F(FR, 20)
    if t < A[5]:
        _headline(im, t, "ACEScg — Linear, So the Math Behaves", col=CYAN)
        # adding lights: two bars and their true sum
        panel_box(dr, (70, 150, 610, 400))
        text_a(im, (100, 190), "Adding Two Lights", f_lab, FG, 1.0,
               anchor="lm")
        for i, (lab, v) in enumerate([("Light One", 0.40),
                                      ("Light Two", 0.40),
                                      ("Sum", 0.80)]):
            y = 240 + i * 52
            text_a(im, (100, y), lab, f_sm, MUT, 1.0, anchor="lm")
            dr.rectangle([250, y - 16, 250 + 300 * v, y + 16],
                         fill=lin_gray(v))
            text_a(im, (565, y), f"{v:.2f}", f_sm, FG, 1.0, anchor="rm")
        if t >= A[3]:
            panel_box(dr, (660, 150, 1210, 400))
            _blur_strips(im, dr, 690, 185, w=440)
        if t >= A[1]:
            text_a(im, (640, 450),
                   "Adding Adds — Mixing Mixes — Edges Stay Honest",
                   f_lab, GOLD, ease((t - A[1]) / 0.6), anchor="mm")
        return im
    if t < A[6]:
        _headline(im, t, "AP1 Keeps the Math Well-Behaved", col=CYAN)
        _chip(im, dr, (340, 250, 940, 390), "AP0 Primaries Are Extreme",
              "ACEScg (AP1) stays well-behaved",
              ease((t - A[5]) / 0.6), title_col=CYAN)
        return im
    if t < A[7]:
        _headline(im, t, "The Grading Siblings — Film Log Feel", col=GOLD)
        panel_box(dr, (70, 150, 1210, 560))
        # computed curves: pure log vs log with a linear toe at 0.0078125
        xs = np.linspace(0.0005, 1.0, 400)
        toe = 0.0078125
        def cc(x):
            return (np.log2(x) + 9.0) / 9.0
        def cct(x):
            y = cc(x)
            m = x < toe
            y = np.where(m, cc(toe) * x / toe, y)
            return y
        gx0, gy0, gx1, gy1 = 130, 500, 1150, 210
        def gp(x, y):
            return (gx0 + (np.log2(x) + 11.0) / 11.0 * (gx1 - gx0),
                    gy1 + (1 - min(1.0, max(0.0, y))) * (gy0 - gy1))
        for fn, col, lab, ly in ((cc, CYAN, "ACEScc — Pure Log", 250),
                                 (cct, GOLD, "ACEScct — Log + Linear Toe", 300)):
            pts = [gp(float(x), float(fn(x))) for x in xs]
            dr.line(pts, fill=col, width=4)
            text_a(im, (gx1 - 10, ly), lab, f_lab, col, 1.0, anchor="rm")
        tx = gp(toe, 0)[0]
        dr.line([(tx, gy0), (tx, gy1)], fill=MUT, width=2)
        text_a(im, (tx + 12, gy1 + 24), "Toe Below 0.0078125", f_sm, MUT,
               1.0, anchor="lm")
        text_a(im, (130, 540), "Scene Value (Log Scale)", f_sm, MUT, 1.0,
               anchor="lm")
        return im
    _headline(im, t, "The Working Rule", col=GOLD)
    _chip(im, dr, (90, 220, 430, 360), "Archive + Exchange", "ACES2065-1",
          ease((t - A[7]) / 0.6), title_col=GOLD)
    _chip(im, dr, (470, 220, 810, 360), "Render + Composite", "ACEScg",
          ease((t - A[7]) / 0.6), title_col=CYAN)
    _chip(im, dr, (850, 220, 1190, 360), "Grade", "ACEScct",
          ease((t - A[7]) / 0.6), title_col=GREEN)
    _paste_band(im, ease((t - A[7] - 0.8) / 0.6))
    _band_fit(im, 640, "One System — Three Jobs — Three Encodings",
              ease((t - A[7] - 0.8) / 0.6))
    return im


# ==================================================================
# BEAT 4 — Float, With No Ceiling
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 24); f_sm = F(FR, 20)
    if t < A[1]:
        _headline(im, t, "AP0 to AP1 — a Matrix, Not a Loss")
        draw_xy_diagram(im, dr, (70, 150, 560, 620), ap0_a=1.0, ap1_a=1.0,
                        white_a=1.0, labels=True)
        text_a(im, (640, 330), "Same White", f_lab, GOLD, 1.0, anchor="lm")
        text_a(im, (640, 380), "Same Color", f_lab, FG, 1.0, anchor="lm")
        text_a(im, (640, 430), "New Primaries Only", f_lab, FG, 1.0,
               anchor="lm")
        return im
    if t < A[2]:
        _headline(im, t, "Relabeling Without Converting — the Classic Error",
                  size=29)
        trip = (0.40, 0.25, 0.10)
        s_ap1 = triplet_swatch(M_AP1, trip)
        s_ap0 = triplet_swatch(M_AP0, trip)
        panel_box(dr, (110, 190, 590, 470))
        dr.rounded_rectangle([150, 240, 550, 400], 12, fill=s_ap1)
        text_a(im, (350, 215), "Read as ACEScg (AP1)", f_lab, CYAN, 1.0,
               anchor="mm")
        text_a(im, (350, 440), "0.40, 0.25, 0.10", f_sm, MUT, 1.0,
               anchor="mm")
        panel_box(dr, (690, 190, 1170, 470))
        dr.rounded_rectangle([730, 240, 1130, 400], 12, fill=s_ap0)
        text_a(im, (930, 215), "Read as ACES2065-1 (AP0)", f_lab, GOLD, 1.0,
               anchor="mm")
        text_a(im, (930, 440), "0.40, 0.25, 0.10", f_sm, MUT, 1.0,
               anchor="mm")
        _paste_band(im, ease((t - A[1] - 0.6) / 0.6))
        _band_fit(im, 640, "Same Numbers — Different Color",
                  ease((t - A[1] - 0.6) / 0.6))
        return im
    if t < A[3]:
        _headline(im, t, "Floating Point — No Clipping Ceiling")
        panel_box(dr, (70, 170, 1210, 470))
        gx0, gx1, gy = 130, 1080, 330
        vals = [0.01, 0.1, 1.0, 10.0, 100.0]
        dr.line([(gx0, gy), (gx1 + 90, gy)], fill=FG, width=4)
        dr.polygon([(gx1 + 90, gy - 10), (gx1 + 90, gy + 10),
                    (gx1 + 118, gy)], fill=FG)
        for v in vals:
            x = gx0 + (np.log10(v) + 2) / 4.0 * (gx1 - gx0)
            dr.line([(x, gy - 18), (x, gy + 18)], fill=GOLD, width=4)
            text_a(im, (x, gy + 52), f"{v:g}", f_lab, FG, 1.0, anchor="mm")
        x1 = gx0 + 2 / 4.0 * (gx1 - gx0)
        dr.ellipse([x1 - 9, gy - 9, x1 + 9, gy + 9], fill=CYAN)
        text_a(im, (x1, gy - 58), "Perfect Diffuser = 1.0", f_lab, CYAN,
               1.0, anchor="mm")
        text_a(im, (gx1 + 60, gy - 58), "No Ceiling", f_lab, GOLD, 1.0,
               anchor="mm")
        text_a(im, (640, 520), "Bright Scene Elements Run Far Above 1.0",
               f_lab, FG, 1.0, anchor="mm")
        return im
    _headline(im, t, "Cinema's Keep-Everything Answer", col=GOLD)
    _chip(im, dr, (170, 230, 560, 350), "ProPhoto RGB", "Still Photography",
          ease((t - A[3]) / 0.6), title_col=CYAN)
    _chip(im, dr, (720, 230, 1110, 350), "ACES", "Cinema",
          ease((t - A[3]) / 0.6), title_col=GOLD)
    if t >= A[4]:
        _paste_band(im, ease((t - A[4]) / 0.6))
        _band_fit(im, 640, "Next: scRGB — Scene-Linear, From Windows",
                  ease((t - A[4]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
