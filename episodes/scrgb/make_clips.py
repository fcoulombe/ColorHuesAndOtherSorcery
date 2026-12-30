"""Animated clips for the scRGB episode — What is scRGB? (1280x720),
Episode 132, in the Color Spaces and Models atlas (Ep120–133).

Created Dec 30, 2026, from scratch under the owner's atlas commission.
Four beats rendered at FULL segment length (no looping in the build),
30 fps true unique frames, timed from the ASR sentence anchors in
timings.json. Flat 2D computed diagrams (the Dec 28, 2026 standard) on
the dark panel (10, 10, 14): every number on screen is REAL — the
chromaticity diagram is drawn from tabulated CIE 1931 spectral-locus
points, the sRGB triangle uses the Rec. 709 chromaticities, and the
out-of-gamut example (the 510 nm spectral color) is converted to
linear sRGB / scRGB components with the real matrix in numpy, so its
negative red channel is computed, not illustrated:

  Beat 1 — the sRGB fence: channels clamped to [0, 1], the primary
  triangle, clipping past the fence; the stranger fix.
  Beat 2 — same primaries, same D65: the number line stretches from
  [0, 1] out to -0.5 … +7.5, all linear; a negative component reaches
  the computed 510 nm color outside the triangle.
  Beat 3 — the anchor: 1.0 = 80 nits, 12.5 = 1,000 nits (brightness
  ladder); the two encodings (16-bit linear, code = 8192 v + 4096;
  12-bit scRGB-nl) and the ~80% imaginary share of the volume.
  Beat 4 — where it runs: Vista / GDI+, Windows 7 48-bit, and the
  fp16 scRGB (G10) Windows HDR desktop; the ACEScg bargain; YCoCg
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
TAIL_PAD = {1: 0.47, 2: 0.45, 3: 0.34}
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
# REAL color math: CIE 1931 locus, Rec. 709 / sRGB primaries, D65
# ==================================================================
# CIE 1931 2-degree spectral locus, (x, y) every 10 nm, 380-700 nm.
LOCUS = [
    (0.1741, 0.0050), (0.1738, 0.0049), (0.1733, 0.0048), (0.1726, 0.0048),
    (0.1714, 0.0051), (0.1689, 0.0069), (0.1644, 0.0109), (0.1566, 0.0177),
    (0.1440, 0.0297), (0.1241, 0.0578), (0.0913, 0.1327), (0.0454, 0.2950),
    (0.0082, 0.5384), (0.0139, 0.7502), (0.0743, 0.8338), (0.1547, 0.8059),
    (0.2296, 0.7543), (0.3016, 0.6923), (0.3731, 0.6245), (0.4441, 0.5546),
    (0.5125, 0.4866), (0.5752, 0.4242), (0.6270, 0.3725), (0.6658, 0.3340),
    (0.6915, 0.3083), (0.7079, 0.2920), (0.7190, 0.2809), (0.7260, 0.2740),
    (0.7300, 0.2700), (0.7320, 0.2680), (0.7334, 0.2666), (0.7346, 0.2654),
    (0.7347, 0.2653)]
PRIM = {"R": (0.64, 0.33), "G": (0.30, 0.60), "B": (0.15, 0.06)}
D65 = (0.3127, 0.3290)
M_SRGB2XYZ = np.array([
    [0.41239080, 0.35758434, 0.18048079],
    [0.21263901, 0.71516868, 0.07219232],
    [0.01933082, 0.11919478, 0.95053215]])
M_XYZ2SRGB = np.linalg.inv(M_SRGB2XYZ)

def xy_to_scrgb(x, y, Y=1.0):
    """Linear (sc)RGB components of chromaticity (x, y) at luminance Y,
    computed with the real sRGB matrix."""
    xyz = np.array([x / y * Y, Y, (1 - x - y) / y * Y])
    return xyz @ M_XYZ2SRGB.T

# The worked example: the 510 nm spectral color (on the locus).
EX_XY = LOCUS[13]                      # (0.0743, 0.8338) at 510 nm
EX_RGB = xy_to_scrgb(*EX_XY)           # carries a negative red channel

def _chrom_map(box):
    """Chromaticity axes: x 0..0.80, y 0..0.90 -> pixel box."""
    x0, y0, x1, y1 = box
    def m(px, py):
        return (x0 + (px / 0.80) * (x1 - x0), y1 - (py / 0.90) * (y1 - y0))
    return m

def draw_chromaticity(dr, box, show_triangle=True, example=False):
    m = _chrom_map(box)
    pts = [m(x, y) for x, y in LOCUS]
    dr.line(pts + [m(0.7347, 0.2653), m(0.1741, 0.0050)], fill=MUT, width=3)
    for wl, lab in ((470, "470"), (520, "520"), (600, "600")):
        i = (wl - 380) // 10
        px, py = m(*LOCUS[i])
        dr.ellipse([px - 4, py - 4, px + 4, py + 4], fill=MUT)
    if show_triangle:
        tri = [m(*PRIM["R"]), m(*PRIM["G"]), m(*PRIM["B"])]
        dr.line(tri + [tri[0]], fill=CYAN, width=3)
        for k, c in (("R", RED), ("G", GREEN), ("B", BLUE)):
            px, py = m(*PRIM[k])
            dr.ellipse([px - 6, py - 6, px + 6, py + 6], fill=c)
    wx, wy = m(*D65)
    dr.line([wx - 8, wy, wx + 8, wy], fill=FG, width=2)
    dr.line([wx, wy - 8, wx, wy + 8], fill=FG, width=2)
    if example:
        ex, ey = m(*EX_XY)
        dr.ellipse([ex - 9, ey - 9, ex + 9, ey + 9], outline=GOLD, width=3)

# ==================================================================
# BEAT 1 — The Fence Around sRGB
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[5]:
        text_a(im, (96, 84), "Every channel stops at zero and one",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        # three channel bars, clamped [0, 1], with fence posts
        bx0, bx1 = 150, 740
        for i, (nm, col, val) in enumerate(
                [("R", RED, 0.72), ("G", GREEN, 0.94), ("B", BLUE, 0.45)]):
            y = 210 + i * 110
            text_a(im, (96, y + 22), nm, F(FB, 30), col, 1.0, anchor="mm")
            dr.rectangle([bx0, y, bx1, y + 44], outline=EDGE, width=2)
            dr.rectangle([bx0, y, bx0 + (bx1 - bx0) * val, y + 44], fill=col)
            dr.line([bx0, y - 16, bx0, y + 60], fill=FG, width=4)
            dr.line([bx1, y - 16, bx1, y + 60], fill=FG, width=4)
            if t >= A[4]:
                # the G marker pushes past 1 and clips flat at the post
                u = 0.5 + 0.5 * math.sin((t - A[4]) * 5.0)
                mx = bx0 + (bx1 - bx0) * (1.0 if i != 1 else min(1.0, 0.94 + 0.10 * u))
                if i == 1:
                    dr.line([mx, y - 16, mx, y + 60], fill=GOLD, width=4)
                    text_a(im, (bx1 - 14, y + 22), "clipped", f_sm, GOLD,
                           ease((t - A[4]) / 0.5), anchor="rm")
            text_a(im, (bx0, y + 74), "0", f_sm, MUT, 1.0, anchor="mm")
            text_a(im, (bx1, y + 74), "1", f_sm, MUT, 1.0, anchor="mm")
        # the primary triangle (small, right)
        panel_box(dr, [820, 170, 1210, 560])
        text_a(im, (1015, 204), "The sRGB Triangle", f_lab, FG, 1.0,
               anchor="mm")
        draw_chromaticity(dr, [850, 240, 1180, 520])
        text_a(im, (1015, 592), "No color outside the triangle",
               f_sm, MUT, 1.0, anchor="mm")
        if t >= A[3]:
            _paste_band(im, ease((t - A[3]) / 0.6))
            _band_fit(im, 640, "A sunset outshines it — a laser green escapes it",
                      ease((t - A[3]) / 0.6))
        return im
    # the stranger fix
    text_a(im, (96, 84), "The obvious fix was not the one chosen",
           f_big, FG, ease((t - A[5]) / 0.6))
    panel_box(dr, [240, 200, 700, 330])
    text_a(im, (470, 248), "New Primaries?", F(FB, 34), MUT, 1.0, anchor="mm")
    text_a(im, (470, 296), "A new standard, a new triangle", f_sm, MUT, 1.0,
           anchor="mm")
    dr.line([270, 310, 670, 220], fill=RED, width=5)
    dr.line([270, 220, 670, 310], fill=RED, width=5)
    if t >= A[6]:
        _chip(im, dr, (240, 380, 1040, 500), "Microsoft + Hewlett-Packard",
              "Kept the primaries — stretched the numbers instead",
              ease((t - A[6]) / 0.6))
    return im

# ==================================================================
# BEAT 2 — Same Primaries, Bigger Numbers
# ==================================================================
def _number_line(dr, x0, x1, y, lo, hi, srgb_only_u=1.0):
    """Number line from lo to hi; the sRGB [0,1] segment in cyan, the
    extended territory in gold. srgb_only_u animates the extension."""
    def X(v):
        return x0 + (v - lo) / (hi - lo) * (x1 - x0)
    dr.line([x0, y, x1, y], fill=MUT, width=3)
    ext_l = -0.5 * srgb_only_u
    ext_r = 1.0 + 6.5 * srgb_only_u
    dr.line([X(ext_l), y, X(0.0), y], fill=GOLD, width=7)
    dr.line([X(1.0), y, X(ext_r), y], fill=GOLD, width=7)
    dr.line([X(0.0), y, X(1.0), y], fill=CYAN, width=7)
    for v, lab in ((-0.5, "−0.5"), (0.0, "0"), (1.0, "1"), (7.5, "+7.5")):
        if v < ext_l - 0.01 or v > ext_r + 0.01:
            continue
        dr.line([X(v), y - 12, X(v), y + 12], fill=FG, width=3)
        text_a(dr_im[0], (X(v), y + 38), lab, F(FR, 21), MUT, 1.0, anchor="mm")
    return X

dr_im = [None]

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    dr_im[0] = im
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Same primaries, same white — a bigger number line",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        panel_box(dr, [90, 150, 700, 600])
        text_a(im, (395, 186), "CIE 1931 Chromaticity", f_lab, FG, 1.0,
               anchor="mm")
        draw_chromaticity(dr, [130, 230, 660, 570])
        text_a(im, (352, 446), "D65", f_sm, FG, 1.0, anchor="lm")
        if t >= A[1]:
            _chip(im, dr, (750, 210, 1210, 300), "IEC 61966-2-2",
                  "The scRGB standard, 2003", ease((t - A[1]) / 0.6),
                  title_col=CYAN)
            _chip(im, dr, (750, 330, 1210, 420), "Rec. 709 Primaries",
                  "Identical to sRGB — posts unmoved",
                  ease((t - A[1] - 0.7) / 0.6))
            _chip(im, dr, (750, 450, 1210, 540), "D65 White",
                  "The same reference white", ease((t - A[1] - 1.4) / 0.6),
                  title_col=CYAN)
        return im
    if t < A[4]:
        text_a(im, (96, 84), "The values are linear light — and out of range",
               f_big, FG, ease((t - A[2]) / 0.6))
        u = ease((t - A[2]) / 1.6)
        X = _number_line(dr, 110, 1170, 330, -0.5, 7.5, srgb_only_u=u)
        text_a(im, (X(0.5), 268), "sRGB [0, 1]", f_lab, CYAN, 1.0, anchor="mm")
        if u > 0.6:
            text_a(im, (X(-0.25), 268), "Below zero", f_lab, GOLD,
                   ease((u - 0.6) / 0.4), anchor="mm")
            text_a(im, (X(4.2), 268), "Above one", f_lab, GOLD,
                   ease((u - 0.6) / 0.4), anchor="mm")
        if t >= A[3]:
            _chip(im, dr, (340, 440, 940, 540), "Linear Light",
                  "No gamma curve in the base encoding",
                  ease((t - A[3]) / 0.6))
        return im
    # the negative component buys a real color outside the triangle
    text_a(im, (96, 84), "A negative red reaches a real color outside",
           f_big, FG, ease((t - A[4]) / 0.6))
    panel_box(dr, [90, 150, 640, 600])
    text_a(im, (365, 186), "CIE 1931 Chromaticity", f_lab, FG, 1.0,
           anchor="mm")
    draw_chromaticity(dr, [130, 230, 600, 570], example=True)
    text_a(im, (198, 246), "510 nm", f_sm, GOLD, 1.0, anchor="lm")
    panel_box(dr, [700, 190, 1210, 470])
    text_a(im, (955, 238), "The 510 nm Spectral Color", f_lab, GOLD, 1.0,
           anchor="mm")
    text_a(im, (955, 292), "In scRGB (linear, Y = 1):", f_sm, MUT, 1.0,
           anchor="mm")
    rows = [("R", EX_RGB[0], RED), ("G", EX_RGB[1], GREEN),
            ("B", EX_RGB[2], BLUE)]
    for i, (nm, v, col) in enumerate(rows):
        y = 348 + i * 44
        text_a(im, (760, y), nm, F(FB, 28), col, 1.0, anchor="mm")
        text_a(im, (830, y), f"{v:+.2f}", F(FB, 28),
               RED if v < 0 else FG, 1.0, anchor="lm")
    if t >= A[5]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 640, "Less than no red — plus green and blue — lands outside the fence",
                  ease((t - A[5]) / 0.6))
    return im

# ==================================================================
# BEAT 3 — One Is Eighty Nits
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "White at one is eighty nits — then keep climbing",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        vals = [(0.25, 20), (0.5, 40), (1.0, 80), (2.0, 160),
                (4.0, 320), (8.0, 640), (12.5, 1000)]
        for i, (v, nits) in enumerate(vals):
            y = 190 + i * 62
            wdt = 90 + 620 * (math.log2(v / 0.25) / math.log2(50.0))
            anchor_row = (v == 1.0)
            col = GOLD if anchor_row else CYAN
            dr.rectangle([300, y, 300 + wdt, y + 38], fill=col)
            text_a(im, (280, y + 19), f"{v:g}", F(FB, 24), FG, 1.0,
                   anchor="rm")
            text_a(im, (320 + wdt, y + 19), f"{nits:,} nits", F(FB, 24),
                   GOLD if v == 12.5 else MUT, 1.0, anchor="lm")
            if anchor_row:
                text_a(im, (1030, y + 19), "Anchor: (1, 1, 1)",
                       f_sm, GOLD, 1.0, anchor="lm")
        return im
    if t < A[5]:
        # the two encodings
        text_a(im, (96, 84), "Two encodings carry the range",
               f_big, FG, ease((t - A[2]) / 0.6))
        panel_box(dr, [90, 170, 620, 470])
        text_a(im, (355, 214), "16-Bit Linear", F(FB, 30), GOLD, 1.0,
               anchor="mm")
        text_a(im, (355, 268), "code = 8192 × value + 4096", f_lab, FG, 1.0,
               anchor="mm")
        text_a(im, (355, 322), "Range: −0.5 to just under +7.5", f_sm, MUT,
               1.0, anchor="mm")
        text_a(im, (355, 362), "Per channel, linear light", f_sm, MUT, 1.0,
               anchor="mm")
        if t >= A[4]:
            # the imaginary share: a 10x10 grid, ~80 hollow
            panel_box(dr, [680, 170, 1210, 470])
            text_a(im, (945, 214), "Most of the Volume Is Imaginary",
                   F(FB, 24), PURPLE, 1.0, anchor="mm")
            for r in range(5):
                for c in range(10):
                    k = r * 10 + c
                    x = 730 + c * 46
                    y = 258 + r * 34
                    if k < 40:  # 80 of 100 cells hollow (two rows shown per five)
                        dr.ellipse([x, y, x + 20, y + 20], outline=PURPLE,
                                   width=2)
                    else:
                        dr.ellipse([x, y, x + 20, y + 20], fill=GREEN)
            text_a(im, (945, 446), "About 80% of encodable combinations",
                   f_sm, FG, ease((t - A[4]) / 0.6), anchor="mm")
        if t >= A[3]:
            pass
        return im
    # scRGB-nl
    text_a(im, (96, 84), "Or squeeze it: the nonlinear form",
           f_big, FG, ease((t - A[5]) / 0.6))
    _chip(im, dr, (240, 190, 1040, 300), "scRGB-nl — 12-Bit Nonlinear",
          "The sRGB transfer curve, extended symmetrically below zero",
          ease((t - A[5]) / 0.6))
    # the extended curve: sRGB power curve mirrored to negatives
    ox, oy, sx, sy = 340, 560, 600, 260
    dr.line([ox, oy, ox + sx, oy], fill=MUT, width=2)
    dr.line([ox + sx / 2, oy, ox + sx / 2, oy - sy], fill=MUT, width=2)
    vv = np.linspace(-1.0, 1.0, 200)
    enc = np.sign(vv) * (1.055 * np.power(np.abs(vv), 1 / 2.4) - 0.055)
    enc = np.where(np.abs(vv) <= 0.0031308, 12.92 * vv, enc)
    pts = [(ox + sx * (float(a) + 1) / 2, oy - sy * float(b))
           for a, b in zip(vv, enc)]
    dr.line(pts, fill=CYAN, width=4)
    text_a(im, (ox + sx / 2, oy + 34), "−1 … 0 … +1 (extended)", f_sm, MUT,
           1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — The Desktop Goes Linear
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Born in Windows, raised by it",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        _chip(im, dr, (110, 210, 610, 320), "Windows Vista",
              "First shipped — inside GDI+", ease((t - A[0] - 0.6) / 0.6))
        if t >= A[1]:
            _chip(im, dr, (670, 210, 1170, 320), "Windows 7",
                  "48-bit support arrives", ease((t - A[1]) / 0.6),
                  title_col=CYAN)
            _chip(im, dr, (110, 370, 1170, 470), "Direct3D · WIC · WCS",
                  "Windows Imaging Component · Windows Color System",
                  ease((t - A[1] - 0.8) / 0.6), title_col=FG)
        return im
    if t < A[4]:
        text_a(im, (96, 84), "Today: the HDR desktop itself",
               f_big, FG, ease((t - A[2]) / 0.6))
        # three overlapping "windows" over a bright highlight
        dr.ellipse([520, 250, 760, 490], fill=(255, 244, 200))
        dr.ellipse([565, 295, 715, 445], fill=(255, 252, 235))
        wins = [(150, 200, 560, 430), (420, 280, 830, 510), (700, 190, 1110, 420)]
        for i, (x0, y0, x1, y1) in enumerate(wins):
            dr.rounded_rectangle([x0, y0, x1, y1], 12,
                                 fill=(30, 34, 48), outline=EDGE, width=2)
            dr.rectangle([x0, y0, x1, y0 + 34], fill=(44, 48, 64))
            text_a(im, (x0 + 18, y0 + 17), f"Window {i + 1}", f_sm, FG, 1.0,
                   anchor="lm")
        w_half = word_start(4, 2, 5)     # "half-float"
        if t >= w_half:
            _chip(im, dr, (300, 560, 980, 660), "fp16 scRGB Swapchains — G10",
                  "Linear Rec. 709 primaries, in half float",
                  ease((t - w_half) / 0.6))
        return im
    # the bargain, and the hand-off
    text_a(im, (96, 84), "The same bargain ACEScg made for film",
           f_big, FG, ease((t - A[4]) / 0.6))
    chips = [("Keep the Primaries", "Everyone already has them"),
             ("Stay Linear", "So blending stays correct"),
             ("Let the Numbers Run", "Out of range is the point")]
    for i, (ti, su) in enumerate(chips):
        _chip(im, dr, (110 + i * 360, 220, 430 + i * 360, 330), ti, su,
              ease((t - A[4] - i * 0.5) / 0.6),
              title_col=[GOLD, CYAN, GREEN][i])
    _paste_band(im, ease((t - A[4] - 1.2) / 0.6))
    _band_fit(im, 610, "Next: squeezing pictures — What is YCoCg?",
              ease((t - A[4] - 1.2) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
    print("example 510nm scRGB:", [round(float(v), 3) for v in EX_RGB])
