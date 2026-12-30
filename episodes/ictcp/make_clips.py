"""Animated clips for the ICtCp episode \u2014 What is ICtCp? (1280x720),
Episode 126, Color Spaces and Models atlas (position 7 of the section).

Created Dec 30, 2026, in the Dec 29-30 pipeline pattern (CIELAB pilot
machinery). Four beats rendered at FULL segment length (no looping in
the build), 30 fps, timed from the ASR sentence anchors in
timings.json. Flat 2D computed diagrams on a dark panel: every color
and number on screen is a REAL BT.2100 ICtCp conversion computed in
numpy in this file (BT.2020 RGB -> LMS matrix /4096 -> PQ, SMPTE
ST 2084 -> opponent matrix /4096, and the exact inverses):

  Beat 1 \u2014 the YCbCr split (computed Y\u2032/Cb/Cr panels), the leak
  (two colors with the same luma and a computed \u00d72 luminance gap),
  and the Dolby / BT.2100 reveal.
  Beat 2 \u2014 the transform itself: RGB -> LMS for a real sample, the
  matrix grid with its deliberate crosstalk, the PQ curve applied to
  the cone signals, the CT/CP plane with computed hue dots, the
  I = 0.5L\u2032 + 0.5M\u2032 formula and the 0..1 / \u00b10.5 range bars.
  Beat 3 \u2014 near-constant luminance, computed: a hue sweep at fixed I
  (luminance spread printed from the math) against the same sweep at
  fixed Y\u2032; a synthetic HDR scene chroma-subsampled 4:2:0 in both
  spaces with computed brightness-error readouts; the sampling
  formats as chips timed to the spoken words.
  Beat 4 \u2014 \u0394EITP pairs at computed distances 1 / 5 / 15 with the
  BT.2124 formula, the not-a-broadcast-format panel, where ICtCp
  actually lives (pipelines, measurement, Dolby Vision Profile 5's
  IPTPQc2), and the IPT hand-off.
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
TAIL_PAD = {2: 0.16, 3: 0.49}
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
# REAL color math — BT.2100 ICtCp (PQ) and BT.2020 YCbCr, with the
# exact inverses. Integer matrices are BT.2100's own (Dolby's ICtCp
# white paper prints the identical numbers).
# ==================================================================
M1 = 0.1593017578125; M2 = 78.84375
C1 = 0.8359375; C2 = 18.8515625; C3 = 18.6875

def pq_enc(y):
    """Linear light (0..1 = 0..10,000 nits) -> PQ code (ST 2084)."""
    y = np.clip(np.asarray(y, dtype=np.float64), 0.0, 1.0)
    ym = y ** M1
    return ((C1 + C2 * ym) / (1.0 + C3 * ym)) ** M2

def pq_dec(e):
    e = np.clip(np.asarray(e, dtype=np.float64), 1e-12, 1.0)
    em = e ** (1.0 / M2)
    num = np.maximum(em - C1, 0.0)
    return np.where(num > 0, (num / (C2 - C3 * em)) ** (1.0 / M1), 0.0)

M_RGB2LMS = np.array([[1688, 2146, 262],
                      [683, 2951, 462],
                      [99, 309, 3688]], dtype=np.float64) / 4096.0
M_LMSP2IC = np.array([[2048, 2048, 0],
                      [6610, -13613, 7003],
                      [17933, -17390, -543]], dtype=np.float64) / 4096.0
M_IC2LMSP = np.linalg.inv(M_LMSP2IC)
M_LMS2RGB = np.linalg.inv(M_RGB2LMS)

def rgb2ictcp(rgb):
    rgb = np.asarray(rgb, dtype=np.float64)
    return pq_enc(rgb @ M_RGB2LMS.T) @ M_LMSP2IC.T

def ictcp2rgb(ic):
    ic = np.asarray(ic, dtype=np.float64)
    return pq_dec(ic @ M_IC2LMSP.T) @ M_LMS2RGB.T

KB, KR = 0.0593, 0.2627
KG = 1.0 - KB - KR

def rgb2ycbcr(rgb):
    """BT.2020 non-constant-luminance YCbCr, PQ-encoded (BT.2100
    Table 6): luma from the encoded channels, chroma scaled to
    -0.5..+0.5."""
    rp = pq_enc(np.asarray(rgb, dtype=np.float64))
    Y = KR * rp[..., 0] + KG * rp[..., 1] + KB * rp[..., 2]
    Cb = (rp[..., 2] - Y) / (2 * (1 - KB))
    Cr = (rp[..., 0] - Y) / (2 * (1 - KR))
    return np.stack([Y, Cb, Cr], axis=-1)

def ycbcr2rgb(ycc):
    ycc = np.asarray(ycc, dtype=np.float64)
    Y, Cb, Cr = ycc[..., 0], ycc[..., 1], ycc[..., 2]
    rp = np.stack([Y + 2 * (1 - KR) * Cr,
                   Y - (KB * (1 - KB) / KG) * 2 * Cb
                     - (KR * (1 - KR) / KG) * 2 * Cr,
                   Y + 2 * (1 - KB) * Cb], axis=-1)
    return pq_dec(np.clip(rp, 0.0, 1.0))

def lum2020(rgb):
    rgb = np.asarray(rgb, dtype=np.float64)
    return KR * rgb[..., 0] + KG * rgb[..., 1] + KB * rgb[..., 2]

# Display conversion: linear BT.2020 -> XYZ -> sRGB (CIE matrices).
M_2020_XYZ = np.array([[0.636958, 0.144617, 0.168881],
                       [0.262700, 0.677998, 0.059302],
                       [0.000000, 0.028073, 1.060985]])
M_XYZ_SRGB = np.array([[3.2404542, -1.5371385, -0.4985314],
                       [-0.9692660, 1.8760108, 0.0415560],
                       [0.0556434, -0.2040259, 1.0572252]])

def disp_rgb(rgb):
    """One linear BT.2020 color (values may exceed 1) -> display
    sRGB 0..255, soft-clipped by a simple Reinhard shoulder so HDR
    colors stay distinguishable on an SDR frame."""
    rgb = np.asarray(rgb, dtype=np.float64)
    rgb = rgb / (1.0 + np.maximum(rgb, 0.0) * 0.35)
    lin = np.clip(rgb @ M_2020_XYZ.T @ M_XYZ_SRGB.T, 0.0, 1.0)
    srgb = np.where(lin <= 0.0031308, 12.92 * lin,
                    1.055 * np.power(lin, 1 / 2.4) - 0.055)
    return tuple(int(round(c)) for c in np.clip(srgb, 0, 1) * 255)

def disp_img(rgb_img):
    """HxWx3 linear BT.2020 -> PIL RGB image (same display map)."""
    rgb = np.asarray(rgb_img, dtype=np.float64)
    rgb = rgb / (1.0 + np.maximum(rgb, 0.0) * 0.35)
    lin = np.clip(rgb @ M_2020_XYZ.T @ M_XYZ_SRGB.T, 0.0, 1.0)
    srgb = np.where(lin <= 0.0031308, 12.92 * lin,
                    1.055 * np.power(lin, 1 / 2.4) - 0.055)
    return Image.fromarray((np.clip(srgb, 0, 1) * 255).astype(np.uint8),
                           "RGB").convert("RGBA")

def _swatch(dr, box, rgb, edge=EDGE, width=2):
    dr.rounded_rectangle(box, 10, fill=rgb, outline=edge, width=width)

def _arrow(dr, x0, x1, y, col=MUT, width=4):
    dr.line([x0, y, x1, y], fill=col, width=width)
    dr.polygon([(x1, y), (x1 - 14, y - 8), (x1 - 14, y + 8)], fill=col)

# A small synthetic HDR scene (linear BT.2020), computed once: sky
# gradient, a bright sun disk, red flowers, a green foreground band.
def _scene():
    h, w = 90, 160
    yy, xx = np.mgrid[0:h, 0:w]
    base = 0.05 + 0.50 * (xx / w) ** 1.5
    img = np.stack([base * 0.25, base * 0.45, base * 1.0], axis=-1)
    img[(xx - 125) ** 2 + (yy - 28) ** 2 < 120] = [0.95, 0.85, 0.55]
    img[(xx % 32 - 16) ** 2 + (yy - 72) ** 2 < 36] = [0.85, 0.08, 0.05]
    img[yy > 80] = [0.05, 0.35, 0.08]
    return img

SCENE = _scene()

def _sub420(arr):
    """4:2:0 chroma subsampling of an HxWx3 opponent array: channel 0
    untouched, channels 1-2 box-averaged over 2x2 blocks."""
    out = arr.copy()
    h, w = arr.shape[:2]
    for c in (1, 2):
        avg = arr[..., c].reshape(h // 2, 2, w // 2, 2).mean(axis=(1, 3))
        out[..., c] = np.repeat(np.repeat(avg, 2, axis=0), 2, axis=1)
    return out

SCENE_IC_SUB = ictcp2rgb(_sub420(rgb2ictcp(SCENE)))
SCENE_YC_SUB = ycbcr2rgb(_sub420(rgb2ycbcr(SCENE)))
_ERR_IC = np.abs(lum2020(SCENE_IC_SUB) - lum2020(SCENE))
_ERR_YC = np.abs(lum2020(SCENE_YC_SUB) - lum2020(SCENE))
SUB_RATIO = float(_ERR_YC.mean() / max(_ERR_IC.mean(), 1e-12))

# ==================================================================
# BEAT 1 — When HDR Broke YCbCr
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "One Brightness Signal, Two Color Differences",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        src = disp_img(SCENE).resize((300, 169), Image.NEAREST)
        im.alpha_composite(src, (90, 250))
        dr.rounded_rectangle([90, 250, 390, 419], 10, outline=EDGE, width=2)
        text_a(im, (240, 462), "The Picture", f_lab, FG, 1.0, anchor="mm")
        ycc = rgb2ycbcr(SCENE)
        gray = np.clip(ycc[..., 0], 0, 1) ** (1 / 2.2)
        gim = Image.fromarray((gray * 255).astype(np.uint8), "L") \
            .convert("RGBA").resize((220, 124), Image.NEAREST)
        im.alpha_composite(gim, (500, 250))
        dr.rounded_rectangle([500, 250, 720, 374], 10, outline=EDGE, width=2)
        text_a(im, (610, 416), "Luma Y′", f_lab, GOLD, 1.0, anchor="mm")
        text_a(im, (610, 448), "From gamma-encoded RGB", f_sm, MUT, 1.0,
               anchor="mm")
        for k, (name, ch, kind) in enumerate(
                [("Cb — Blue", ycc[..., 1], "cb"),
                 ("Cr — Red", ycc[..., 2], "cr")]):
            false = np.zeros((90, 160, 3))
            v = np.clip(ch + 0.5, 0, 1)
            if kind == "cb":
                false[..., 0] = v * 0.35; false[..., 1] = v * 0.55
                false[..., 2] = v
            else:
                false[..., 0] = v; false[..., 1] = v * 0.35
                false[..., 2] = v * 0.45
            fim = Image.fromarray((false * 255).astype(np.uint8), "RGB") \
                .convert("RGBA").resize((220, 124), Image.NEAREST)
            x = 790 + k * 250
            im.alpha_composite(fim, (x, 250))
            dr.rounded_rectangle([x, 250, x + 220, 374], 10, outline=EDGE,
                                 width=2)
            text_a(im, (x + 110, 416), name, f_lab,
                   CYAN if kind == "cb" else RED, 1.0, anchor="mm")
        _arrow(dr, 400, 488, 334)
        _arrow(dr, 730, 778, 334)
        return im
    if t < A[4]:
        angs = np.linspace(0, 2 * np.pi, 73)[:-1]
        sweep = np.stack([np.full(72, 0.60), 0.15 * np.cos(angs),
                          0.15 * np.sin(angs)], axis=-1)
        lums = lum2020(ycbcr2rgb(sweep))
        i_min, i_max = int(np.argmin(lums)), int(np.argmax(lums))
        c_min = ycbcr2rgb(sweep[i_min]); c_max = ycbcr2rgb(sweep[i_max])
        ratio = float(lums[i_max] / lums[i_min])
        text_a(im, (96, 84), "Same Luma — Different Brightness", f_big, FG,
               ease((t - A[2]) / 0.6))
        for k, (cc, ll) in enumerate([(c_min, lums[i_min]),
                                      (c_max, lums[i_max])]):
            x = 170 + k * 480
            _swatch(dr, [x, 200, x + 380, 410], disp_rgb(cc))
            text_a(im, (x + 190, 452), "Luma Y′ 0.60", f_lab, GOLD, 1.0,
                   anchor="mm")
            text_a(im, (x + 190, 500), f"Luminance {ll * 10000:,.0f} nits",
                   f_lab, FG, 1.0, anchor="mm")
        text_a(im, (640, 556), f"True brightness differs ×{ratio:.1f}",
               F(FB, 28), RED, ease((t - A[2] - 0.7) / 0.6), anchor="mm")
        if t >= A[3]:
            _paste_band(im, ease((t - A[3]) / 0.6))
            _band_fit(im, 640, "Subsample the color, and brightness errors ride along",
                      ease((t - A[3]) / 0.6))
        return im
    panel_box(dr, [290, 170, 990, 470])
    text_a(im, (640, 262), "ICtCp", F(FB, 88), GOLD,
           ease((t - A[4]) / 0.7), anchor="mm")
    text_a(im, (640, 340), "Dolby Laboratories", f_lab, FG,
           ease((t - A[4] - 0.3) / 0.7), anchor="mm")
    text_a(im, (640, 392), "BT.2100 — 2016", F(FB, 40), CYAN,
           ease((t - A[4] - 0.5) / 0.7), anchor="mm")
    if t >= A[5]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 610, "A split rebuilt for HDR television",
                  ease((t - A[5]) / 0.6))
    return im

# ==================================================================
# BEAT 2 — Cones First, Then the Curve
# ==================================================================
_SAMPLE = np.array([0.85, 0.35, 0.15])   # a bright coral, linear BT.2020

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    lms = _SAMPLE @ M_RGB2LMS.T
    lmsp = pq_enc(lms)
    ic = lmsp @ M_LMSP2IC.T
    if t < A[1]:
        text_a(im, (96, 84), "Linear RGB In — Cone Signals Out", f_big,
               FG, ease((t - HDR_CLEAR) / 0.8))
        _swatch(dr, [110, 240, 330, 460], disp_rgb(_SAMPLE))
        text_a(im, (220, 500), "One Pixel", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (220, 534), f"RGB {_SAMPLE[0]:.2f} / {_SAMPLE[1]:.2f} / "
               f"{_SAMPLE[2]:.2f}", f_sm, MUT, 1.0, anchor="mm")
        _arrow(dr, 350, 470, 350)
        panel_box(dr, [480, 262, 700, 438])
        text_a(im, (590, 322), "3 × 3", F(FB, 44), GOLD, 1.0, anchor="mm")
        text_a(im, (590, 372), "Matrix", f_lab, FG, 1.0, anchor="mm")
        _arrow(dr, 710, 810, 350)
        cone_cols = [(255, 140, 110), (130, 230, 140), (120, 150, 255)]
        for k, (nm, v) in enumerate(zip("LMS", lms)):
            y = 200 + k * 130
            dr.ellipse([860, y, 910, y + 50], fill=cone_cols[k],
                       outline=EDGE, width=2)
            text_a(im, (935, y + 25), f"{nm}  {v:.3f}", F(FB, 30), FG, 1.0,
                   anchor="lm")
        text_a(im, (935, 175), "Cone-like signals", f_lab, CYAN, 1.0)
        return im
    if t < A[2]:
        text_a(im, (96, 84), "The Matrix Mixes a Little of Everything",
               f_big, FG, ease((t - A[1]) / 0.6))
        gx, gy, cell, gap = 300, 200, 118, 14
        for r in range(3):
            for c in range(3):
                v = M_RGB2LMS[r, c]
                x, y = gx + c * (cell + gap), gy + r * (cell + gap)
                shade = int(40 + 200 * v)
                col = (shade, shade, shade) if r != c else \
                    (int(60 + 170 * v), int(50 + 120 * v), 60)
                edge = GOLD if r != c else EDGE
                dr.rounded_rectangle([x, y, x + cell, y + cell], 10,
                                     fill=col, outline=edge,
                                     width=3 if r != c else 2)
                text_a(im, (x + cell / 2, y + cell / 2), f"{v:.3f}",
                       F(FB, 26), (10, 10, 14) if v > 0.35 else FG, 1.0,
                       anchor="mm")
        for k, nm in enumerate("RGB"):
            text_a(im, (gx + k * (cell + gap) + cell / 2, gy - 34), nm,
                   f_lab, FG, 1.0, anchor="mm")
        for k, nm in enumerate("LMS"):
            text_a(im, (gx - 44, gy + k * (cell + gap) + cell / 2), nm,
                   f_lab, FG, 1.0, anchor="mm")
        w_four = word_start(2, 1, 6)   # "four"
        if t >= w_four:
            _chip(im, dr, (810, 250, 1190, 350), "≈ 4% Crosstalk",
                  "Straighter constant-hue lines",
                  ease((t - w_four) / 0.6))
        text_a(im, (810, 430), "Gold edges: the mixing terms", f_sm, MUT,
               ease((t - w_four) / 0.6) if t >= w_four else 0.0)
        return im
    if t < A[3]:
        text_a(im, (96, 84), "The HDR Curve, Applied to the Cones", f_big,
               FG, ease((t - A[2]) / 0.6))
        ox, oy, sx, sy = 220, 580, 620, 400
        dr.line([ox, oy, ox + sx, oy], fill=MUT, width=2)
        dr.line([ox, oy, ox, oy - sy], fill=MUT, width=2)
        text_a(im, (ox + sx / 2, oy + 36), "Cone signal in (linear)",
               f_sm, MUT, 1.0, anchor="mm")
        text_a(im, (ox - 24, oy - sy), "PQ out", f_lab, FG, 1.0, anchor="rm")
        tt = np.linspace(0.0, 1.0, 200)
        pts = [(ox + sx * float(a), oy - sy * float(b))
               for a, b in zip(tt, pq_enc(tt))]
        dr.line(pts, fill=GOLD, width=5)
        cone_cols = [(255, 140, 110), (130, 230, 140), (120, 150, 255)]
        for k, (v, vp) in enumerate(zip(lms, lmsp)):
            x, y = ox + sx * float(v), oy - sy * float(vp)
            dr.ellipse([x - 11, y - 11, x + 11, y + 11], fill=cone_cols[k],
                       outline=FG, width=2)
            dy = 26 if k == 1 else -38
            text_a(im, (x + 16, y + dy), f"{'LMS'[k]}′ {vp:.2f}",
                   f_sm, FG, 1.0)
        w_hlg = word_start(2, 2, 8)   # "HLG"
        if t >= w_hlg:
            _chip(im, dr, (880, 220, 1220, 320), "Or HLG",
                  "The other BT.2100 curve", ease((t - w_hlg) / 0.6),
                  title_col=CYAN)
        panel_box(dr, [880, 380, 1220, 480])
        text_a(im, (1050, 416), "PQ = SMPTE ST 2084", f_sm, FG, 1.0,
               anchor="mm")
        text_a(im, (1050, 450), "On L, M and S — not RGB",
               f_sm, MUT, 1.0, anchor="mm")
        return im
    text_a(im, (96, 84), "Rotated Into Intensity and Two Opponent Axes",
           f_big, FG, ease((t - A[3]) / 0.6))
    cx, cy, sc = 400, 390, 620
    dr.line([cx - 250, cy, cx + 250, cy], fill=MUT, width=2)
    dr.line([cx, cy - 200, cx, cy + 200], fill=MUT, width=2)
    text_a(im, (cx + 262, cy), "CT + blue", f_sm, CYAN, 1.0, anchor="lm")
    text_a(im, (cx - 262, cy), "CT − yellow", f_sm, GOLD, 1.0, anchor="rm")
    text_a(im, (cx, cy - 224), "CP + red", f_sm, RED, 1.0, anchor="mm")
    text_a(im, (cx, cy + 230), "CP − green", f_sm, GREEN, 1.0, anchor="mm")
    for k in range(24):
        ang = 2 * math.pi * k / 24
        rgb = np.array([0.5 + 0.45 * math.cos(ang),
                        0.5 + 0.45 * math.cos(ang - 2.09),
                        0.5 + 0.45 * math.cos(ang + 2.09)])
        v = rgb2ictcp(np.clip(rgb, 0.02, 0.98))
        x, y = cx + sc * float(v[1]), cy - sc * float(v[2])
        dr.ellipse([x - 10, y - 10, x + 10, y + 10], fill=disp_rgb(rgb),
                   outline=FG, width=1)
    sx_, sy_ = cx + sc * float(ic[1]), cy - sc * float(ic[2])
    dr.ellipse([sx_ - 14, sy_ - 14, sx_ + 14, sy_ + 14], outline=GOLD,
               width=3)
    text_a(im, (sx_ + 22, sy_), "Our pixel", f_sm, GOLD, 1.0)
    if t >= A[4]:
        panel_box(dr, [730, 170, 1210, 262])
        text_a(im, (970, 216), "I = 0.5 L′ + 0.5 M′", F(FB, 34), GOLD,
               ease((t - A[4]) / 0.6), anchor="mm")
    if t >= A[5]:
        rows = [("I", 0.0, 1.0, float(ic[0]), GOLD),
                ("CT", -0.5, 0.5, float(ic[1]), CYAN),
                ("CP", -0.5, 0.5, float(ic[2]), RED)]
        for k, (nm, lo, hi, v, col) in enumerate(rows):
            y = 330 + k * 110
            text_a(im, (760, y + 24), nm, f_lab, FG, 1.0, anchor="mm")
            dr.rounded_rectangle([830, y, 1180, y + 48], 8, fill=PANEL,
                                 outline=EDGE, width=2)
            mx = 830 + 350 * (v - lo) / (hi - lo)
            dr.line([mx, y - 8, mx, y + 56], fill=col, width=5)
            lab = f"{lo:+.1f} … {v:+.3f} … {hi:+.1f}".replace("+0.0", "0.0")
            text_a(im, (1005, y + 78), lab, f_sm, MUT,
                   ease((t - A[5]) / 0.6), anchor="mm")
    return im

# ==================================================================
# BEAT 3 — Intensity That Stays Put
# ==================================================================
def _sweep_row(im, dr, y0, kind, val, rad, col):
    angs = np.linspace(0, 2 * np.pi, 13)[:-1]
    pts = np.stack([np.full(12, val), rad * np.cos(angs),
                    rad * np.sin(angs)], axis=-1)
    rgbs = ictcp2rgb(pts) if kind == "ic" else ycbcr2rgb(pts)
    lums = lum2020(np.clip(rgbs, 0, 1))
    ratio = float(lums.max() / max(lums.min(), 1e-9))
    for k in range(12):
        x = 110 + k * 88
        _swatch(dr, [x, y0, x + 74, y0 + 74], disp_rgb(rgbs[k]))
        bh = 64 * float(lums[k]) / float(lums.max())
        dr.rectangle([x + 12, y0 + 150 - bh, x + 62, y0 + 150], fill=col)
    return ratio

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Hold I Fixed — Brightness Barely Moves",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        r_ic = _sweep_row(im, dr, 170, "ic", 0.65, 0.20, CYAN)
        text_a(im, (110, 356), f"ICtCp, I = 0.65: luminance spread "
               f"×{r_ic:.2f}", f_lab, CYAN, 1.0)
        if t >= A[1]:
            r_yc = _sweep_row(im, dr, 420, "yc", 0.65, 0.20, GOLD)
            text_a(im, (110, 606), f"YCbCr, Y′ = 0.65: luminance spread "
                   f"×{r_yc:.2f}", f_lab, GOLD,
                   ease((t - A[1]) / 0.6))
            text_a(im, (640, 142), "Same sweep, held at luma instead",
                   f_sm, MUT, ease((t - A[1]) / 0.6), anchor="mm")
        return im
    if t < A[4]:
        text_a(im, (96, 84), "Chroma Subsampled to 4:2:0 — Computed",
               f_big, FG, ease((t - A[2]) / 0.6))
        imgs = [("Original", SCENE), ("YCbCr 4:2:0", SCENE_YC_SUB),
                ("ICtCp 4:2:0", SCENE_IC_SUB)]
        for k, (nm, arr) in enumerate(imgs):
            x = 70 + k * 400
            pim = disp_img(arr).resize((360, 203), Image.NEAREST)
            im.alpha_composite(pim, (x, 190))
            dr.rounded_rectangle([x, 190, x + 360, 393], 10, outline=EDGE,
                                 width=2)
            text_a(im, (x + 180, 430), nm, f_lab,
                   FG if k == 0 else (GOLD if k == 1 else CYAN), 1.0,
                   anchor="mm")
        if t >= A[2] + 0.8:
            text_a(im, (640, 500), f"Mean brightness error after "
                   f"subsampling: ICtCp ×{SUB_RATIO:.1f} lower",
                   F(FB, 27), CYAN, ease((t - A[2] - 0.8) / 0.6),
                   anchor="mm")
        if t >= A[3]:
            _paste_band(im, ease((t - A[3]) / 0.6))
            _band_fit(im, 640, "Bits spent on intensity buy real detail",
                      ease((t - A[3]) / 0.6))
        return im
    text_a(im, (96, 84), "The Sampling Shapes Codecs Already Know", f_big,
           FG, ease((t - A[4]) / 0.6))
    w444 = word_start(3, 4, 9)    # "4:4:4,"
    w422 = word_start(3, 4, 10)   # "4:2:2"
    w420 = word_start(3, 4, 12)   # "4:2:0"
    forms = [(w444, "4:4:4", "Chroma at full resolution"),
             (w422, "4:2:2", "Chroma at half width"),
             (w420, "4:2:0", "Chroma at half width and height")]
    for k, (w0, nm, sub) in enumerate(forms):
        if t < w0:
            continue
        x = 80 + k * 390
        panel_box(dr, [x, 200, x + 350, 470])
        text_a(im, (x + 175, 240), nm, F(FB, 40), GOLD, 1.0, anchor="mm")
        for gy in range(2):
            for gx in range(4):
                px, py = x + 70 + gx * 70, 310 + gy * 70
                dr.ellipse([px - 9, py - 9, px + 9, py + 9], fill=GOLD)
        if nm == "4:4:4":
            spots = [(gx, gy) for gy in range(2) for gx in range(4)]
        elif nm == "4:2:2":
            spots = [(gx, gy) for gy in range(2) for gx in (0, 2)]
        else:
            spots = [(gx, 0) for gx in (0, 2)]
        for gx, gy in spots:
            px, py = x + 70 + gx * 70, 310 + gy * 70
            dr.rectangle([px - 15, py - 15, px + 15, py + 15],
                         outline=CYAN, width=3)
        text_a(im, (x + 175, 512), sub, f_sm, MUT, 1.0, anchor="mm")
    if t >= w444:
        text_a(im, (640, 590), "Gold: intensity samples — Cyan: chroma samples",
               f_sm, FG, ease((t - w444) / 0.6), anchor="mm")
    return im

# ==================================================================
# BEAT 4 — A Ruler Built In
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (96, 84), "Delta E ITP — Distance in ICtCp", f_big,
               FG, ease((t - HDR_CLEAR) / 0.8))
        base = rgb2ictcp(np.array([0.45, 0.30, 0.55]))
        for k, target in enumerate([1, 5, 15]):
            other = base.copy(); other[2] += target / 720.0
            d = other - base; d[1] *= 0.5
            de = 720.0 * float(np.sqrt((d ** 2).sum()))
            y = 180 + k * 130
            _swatch(dr, [120, y, 280, y + 90], disp_rgb(ictcp2rgb(base)))
            _swatch(dr, [310, y, 470, y + 90], disp_rgb(ictcp2rgb(other)))
            dr.rectangle([540, y + 32, 540 + de * 22, y + 58], fill=CYAN)
            text_a(im, (560 + de * 22, y + 45), f"ΔEITP {de:.0f}",
                   F(FB, 28), FG, 1.0, anchor="lm")
        if t >= A[1]:
            panel_box(dr, [120, 585, 1160, 665])
            text_a(im, (640, 625), "ΔEITP = 720 × √( ΔI² + "
                   "(0.5 ΔCT)² + ΔCP² ) — BT.2124",
                   F(FB, 30), GOLD, ease((t - A[1]) / 0.6), anchor="mm")
        if t >= A[2]:
            text_a(im, (120, 150), "≈ 1 — about one just-noticeable "
                   "difference", f_lab, CYAN, ease((t - A[2]) / 0.6))
        return im
    if t < A[4]:
        text_a(im, (96, 84), "It Did Not Replace YCbCr on the Air", f_big,
               FG, ease((t - A[3]) / 0.6))
        panel_box(dr, [170, 210, 640, 470])
        dr.rectangle([230, 260, 580, 400], outline=FG, width=3)
        dr.line([405, 400, 405, 440], fill=FG, width=3)
        dr.line([330, 440, 480, 440], fill=FG, width=3)
        text_a(im, (405, 330), "YCbCr", F(FB, 44), GOLD, 1.0, anchor="mm")
        text_a(im, (405, 512), "Broadcast delivery", f_lab, FG, 1.0,
               anchor="mm")
        panel_box(dr, [700, 210, 1110, 470])
        text_a(im, (905, 300), "ICtCp", F(FB, 44), CYAN, 1.0, anchor="mm")
        text_a(im, (905, 362), "Rarely the format", f_sm, MUT, 1.0,
               anchor="mm")
        text_a(im, (905, 394), "you are handed", f_sm, MUT, 1.0, anchor="mm")
        text_a(im, (905, 512), "Not the delivery format", f_lab, FG, 1.0,
               anchor="mm")
        return im
    if t < A[5]:
        text_a(im, (96, 84), "Where ICtCp Actually Lives", f_big, FG,
               ease((t - A[4]) / 0.6))
        _chip(im, dr, (110, 220, 560, 320), "Inside Pipelines",
              "Processing and conversion", ease((t - A[4]) / 0.6))
        _chip(im, dr, (620, 220, 1070, 320), "Quality Measurement",
              "Delta E ITP scoring", ease((t - A[4] - 0.7) / 0.6),
              title_col=CYAN)
        w_dv = word_start(4, 4, 10)   # "Dolby"
        if t >= w_dv:
            _chip(im, dr, (300, 400, 980, 510), "Dolby Vision Profile 5",
                  "Carries IPTPQc2 — a close relative of ICtCp",
                  ease((t - w_dv) / 0.6), title_col=PURPLE)
        return im
    panel_box(dr, [240, 190, 1040, 450])
    text_a(im, (640, 272), "ICtCp Is IPT, Rebuilt for HDR", F(FB, 42),
           GOLD, ease((t - A[5]) / 0.7), anchor="mm")
    text_a(im, (640, 340), "Television, wide gamut, ten thousand nits",
           f_lab, FG, ease((t - A[5] - 0.3) / 0.7), anchor="mm")
    _chip(im, dr, (440, 500, 840, 590), "Next: IPT",
          "Back to the original", ease((t - A[5] - 0.6) / 0.7),
          title_col=CYAN)
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
