"""Animated clips for the Bilateral Filter episode — What is a
Bilateral Filter? (1280x720), Episode 111, the series finale.

Created Dec 21, 2026, from the owner-approved script draft of
Dec 20, 2026. Four beats rendered at FULL segment length (no
looping in the build), 30 fps true unique frames, timed from the
ASR sentence anchors in timings.json. Cinematic-first per the
owner's Dec 14, 2026 ruling: a dark photographic scene (a noisy
wall meeting a door edge, synthesized in numpy so the Mac build
runs this unchanged — PIL + numpy + stdlib only) carries the
scene beats, and the filters shown are REAL: the Gaussian blur
and the bilateral filter are computed on the scene in code, so
the edge smear and the edge preservation on screen are the
actual algorithms, not illustrations of them. Programmatic
overlays carry the information; the two-Gaussian weight diagram,
the sigma dials and the normalization bookkeeping are genuinely
diagrammatic and stay drawn:

  Beat 1 — the noisy scene; the fixed kernel's blur smears the
  door edge (computed Gaussian), the two questions are asked
  over a live neighborhood, and the bilateral result (computed)
  keeps the edge.
  Beat 2 — drawn: the spatial Gaussian's weight grid, the range
  Gaussian's weight grid at an edge, their product, the three
  verdicts (near/similar, near/different, far/identical), the
  three-channel difference, and the per-pixel re-normalization —
  a mosaic of different kernels the one recipe invents.
  Beat 3 — the two sigma dials over the live scene; the range
  sigma slid toward the infinite crossfades the bilateral
  result into the plain Gaussian blur (both computed); the
  cost, the HDR base/detail split (computed), and the
  staircase artifact (computed, quantized bilateral).
  Beat 4 — the family chips on their spoken words, the section's
  five kernels in a row, held to the end of the beat. (The
  series-finale closing scene that originally followed was
  removed with the closing narration lines by the owner's
  Dec 30, 2026 ruling: "Trim the close out entirely.")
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
GREEN = (110, 220, 130); BLUE = (110, 150, 255)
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
TAIL_PAD = {1: 0.43, 2: 0.45, 3: 0.34}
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
# The scene and the REAL filters (numpy, computed once)
# ==================================================================
SW, SH = 640, 360
_rng = np.random.default_rng(108)

def _scene():
    """A wall meeting a door: warm flat wall at left, darker door
    panel at right, one hard vertical edge between them, a soft
    diagonal of light, fine plaster/wood texture."""
    yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
    img = np.zeros((SH, SW, 3), np.float32)
    wall = np.array([0.62, 0.55, 0.46], np.float32)
    door = np.array([0.30, 0.20, 0.13], np.float32)
    edge_x = int(SW * 0.58)
    img[:] = wall
    img[:, edge_x:] = door
    # door inset panels
    for (x0, y0, x1, y1) in [(edge_x + 36, 40, SW - 36, 150),
                             (edge_x + 36, 185, SW - 36, 320)]:
        img[y0:y1, x0:x1] *= 0.82
        img[y0:y0 + 3, x0:x1] *= 1.25
        img[y0:y1, x0:x0 + 3] *= 1.25
    # soft diagonal light, brighter top-left
    light = 0.82 + 0.30 * (1 - (xx / SW) * 0.6) * (1 - (yy / SH) * 0.5)
    img *= light[..., None]
    # low-frequency blotches (plaster / wood grain)
    blot = _rng.random((18, 32, 1)).astype(np.float32)
    blot = np.asarray(Image.fromarray(
        (blot[..., 0] * 255).astype(np.uint8)).resize((SW, SH),
        Image.BILINEAR), np.float32)[..., None] / 255.0
    img *= (0.92 + 0.16 * blot)
    grain = _rng.normal(0, 0.008, (SH, SW, 1)).astype(np.float32)
    return np.clip(img + grain, 0, 1)

def _gauss_blur(img, sigma):
    r = max(1, int(sigma * 3))
    x = np.arange(-r, r + 1, dtype=np.float32)
    k = np.exp(-(x ** 2) / (2 * sigma ** 2)); k /= k.sum()
    out = img.copy()
    for axis in (1, 0):
        pad = np.pad(out, [(r, r) if i == axis else (0, 0) for i in range(2)]
                     + [(0, 0)], mode="edge")
        acc = np.zeros_like(out)
        for j, wgt in enumerate(k):
            sl = [slice(None)] * 3
            sl[axis] = slice(j, j + out.shape[axis])
            acc += wgt * pad[tuple(sl)]
        out = acc
    return out

def _bilateral(img, sigma_s, sigma_r, radius=None):
    r = radius if radius is not None else max(2, int(sigma_s * 2))
    pad = np.pad(img, [(r, r), (r, r), (0, 0)], mode="edge")
    acc = np.zeros_like(img); wsum = np.zeros(img.shape[:2], np.float32)
    cen = img
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            nb = pad[r + dy:r + dy + img.shape[0],
                     r + dx:r + dx + img.shape[1]]
            gs = math.exp(-(dx * dx + dy * dy) / (2 * sigma_s ** 2))
            diff = ((nb - cen) ** 2).sum(axis=2)
            wgt = gs * np.exp(-diff / (2 * sigma_r ** 2))
            acc += nb * wgt[..., None]
            wsum += wgt
    return acc / wsum[..., None]

print("computing scene and filters (numpy) ...", flush=True)
SCENE = _scene()
NOISY = np.clip(SCENE + _rng.normal(0, 0.045, SCENE.shape).astype(np.float32), 0, 1)
GAUSS = _gauss_blur(NOISY, 2.2)
BILAT = _bilateral(NOISY, 3.0, 0.10)
BILAT_WIDE = _bilateral(NOISY, 6.0, 0.16)
STAIR = np.round(BILAT_WIDE * 9) / 9.0
# HDR split demo: the scene re-graded to a wide range, split by the
# bilateral into base + detail (Durand and Dorsey 2002's recipe).
HDR = np.clip(SCENE * 1.6 + 0.12, 0, 1) ** 2.2 * 3.0
HDR_BASE = _bilateral(np.clip(HDR / 3.0, 0, 1), 5.0, 0.06) * 3.0
HDR_DET = HDR / (HDR_BASE + 0.05)
print("filters done", flush=True)

def _frame_img(arr, box):
    """numpy scene -> PIL image fitted into box (bilinear = photographic)."""
    im = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB")
    return im.resize((box[2] - box[0], box[3] - box[1]), Image.BILINEAR)

def _show(im, arr, box, alpha=1.0):
    fg = _frame_img(arr, box).convert("RGBA")
    if alpha < 0.999:
        fg.putalpha(fg.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(fg, (box[0], box[1]))

SCENE_BOX = (70, 118, 1210, 640)
EDGE_X = 70 + int((1210 - 70) * 0.58)

def _edge_profile(arr, y=190):
    return arr[y, :, 0]

# ==================================================================
# BEAT 1 — The Blur That Stops at Edges
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        _show(im, NOISY, SCENE_BOX)
        dr = ImageDraw.Draw(im)
        panel_box(dr, SCENE_BOX, fill=(0, 0, 0, 0), edge=EDGE)
        text_a(im, (96, 84), "A noisy flat wall — and the edge of a door",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        if t >= A[1]:
            dr.line([EDGE_X, 118, EDGE_X, 640], fill=RED, width=3)
            text_a(im, (EDGE_X + 16, 600), "The edge", f_lab, RED,
                   ease((t - A[1]) / 0.6))
        return im
    if t < A[5]:
        # split: noisy (top) -> fixed-kernel blur (bottom), edge smeared
        top = (70, 118, 1210, 372); bot = (70, 386, 1210, 640)
        _show(im, NOISY, top)
        _show(im, GAUSS, bot, ease((t - A[2]) / 1.2))
        dr = ImageDraw.Draw(im)
        text_a(im, (96, 84), "A fixed kernel averages whatever sits under the grid",
               f_big, FG, ease((t - A[2]) / 0.6))
        text_a(im, (96, 138), "Noisy", f_lab, FG, 1.0)
        text_a(im, (96, 392), "Fixed-kernel blur — the edge smears", f_lab,
               GOLD, ease((t - A[2]) / 0.6))
        w_bi = word_start(1, 2, 1)   # "bilateral"
        if t >= w_bi:
            _chip(im, dr, (760, 452, 1170, 540), "Bilateral Filter",
                  "Tomasi and Manduchi, 1998", ease((t - w_bi) / 0.6))
        return im
    if t < A[9]:
        _show(im, NOISY, SCENE_BOX)
        dr = ImageDraw.Draw(im)
        # the neighborhood grid over a pixel at the edge
        gx, gy, cell = EDGE_X - 2 * 34, 330, 34
        for i in range(5):
            for j in range(5):
                dr.rectangle([gx + i * cell, gy + j * cell,
                              gx + (i + 1) * cell, gy + (j + 1) * cell],
                             outline=FG, width=2)
        dr.rectangle([gx + 2 * cell, gy + 2 * cell, gx + 3 * cell,
                      gy + 3 * cell], outline=GOLD, width=5)
        if t >= A[6]:
            text_a(im, (110, 150), "How far away is it?", f_big, CYAN,
                   ease((t - A[6]) / 0.5))
        if t >= A[7]:
            text_a(im, (110, 200), "And how different is it?", f_big, GOLD,
                   ease((t - A[7]) / 0.5))
        if t >= A[8]:
            _paste_band(im, ease((t - A[8]) / 0.6))
            _band_fit(im, 610, "A neighbor earns its say by being close, and by being similar",
                      ease((t - A[8]) / 0.6))
        return im
    # the payoff: bilateral result, edge untouched
    u = ease((t - A[9]) / 1.6)
    _show(im, NOISY * (1 - u) + BILAT * u, SCENE_BOX)
    dr = ImageDraw.Draw(im)
    panel_box(dr, SCENE_BOX, fill=(0, 0, 0, 0), edge=EDGE)
    text_a(im, (96, 84), "The bilateral blur — the edge comes through untouched",
           f_big, FG, ease((t - A[9]) / 0.6))
    dr.line([EDGE_X, 118, EDGE_X, 640], fill=GREEN, width=3)
    return im

# ==================================================================
# BEAT 2 — Two Gaussians, One Weight
# ==================================================================
def _weight_grid(dr, im, cx, cy, cell, weights, a, edge_col=None):
    n = len(weights)
    x0, y0 = cx - n * cell // 2, cy - n * cell // 2
    for i in range(n):
        for j in range(n):
            wgt = weights[j][i]
            c = mix(BG, GOLD, wgt * a)
            dr.rectangle([x0 + i * cell, y0 + j * cell,
                          x0 + (i + 1) * cell, y0 + (j + 1) * cell],
                         fill=c, outline=mix(BG, EDGE, a), width=1)
    dr.rectangle([x0 + 2 * cell, y0 + 2 * cell, x0 + 3 * cell,
                  y0 + 3 * cell], outline=FG, width=3)

def _gauss_grid(kind, at_edge=False):
    g = []
    for j in range(5):
        row = []
        for i in range(5):
            d2 = (i - 2) ** 2 + (j - 2) ** 2
            gs = math.exp(-d2 / (2 * 1.3 ** 2))
            if kind == "spatial":
                row.append(gs)
            elif kind == "range":
                diff = 0.55 if (at_edge and i > 2) else 0.04
                row.append(math.exp(-(diff ** 2) / (2 * 0.18 ** 2)))
            else:  # product
                diff = 0.55 if (at_edge and i > 2) else 0.04
                row.append(gs * math.exp(-(diff ** 2) / (2 * 0.18 ** 2)))
        g.append(row)
    return g

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (110, 84), "Two Gaussians, multiplied", f_big, FG,
               ease((t - HDR_CLEAR) / 0.8))
        _weight_grid(dr, im, 400, 400, 62, _gauss_grid("spatial"),
                     ease((t - A[0]) / 0.8))
        text_a(im, (400, 596), "Spatial Gaussian — falls off with distance",
               f_lab, CYAN, ease((t - A[1]) / 0.6), anchor="mm")
        # bell curve
        pts = []
        for i in range(161):
            x = 700 + i * 3
            pts.append((x, 470 - 190 * math.exp(-((i - 80) / 34) ** 2)))
        dr.line(pts, fill=CYAN, width=4)
        w_sp = word_start(2, 1, 4)   # "spatial"
        if t >= w_sp:
            _chip(im, dr, (760, 130, 1130, 202), "Spatial Gaussian",
                  "The blur episode's bell", ease((t - w_sp) / 0.6))
        return im
    if t < A[4]:
        text_a(im, (110, 84), "A Gaussian over difference itself", f_big, FG,
               ease((t - A[2]) / 0.6))
        _weight_grid(dr, im, 400, 400, 62, _gauss_grid("range", at_edge=True),
                     ease((t - A[2]) / 0.8))
        text_a(im, (400, 596), "At an edge: the far side's weights collapse",
               f_lab, GOLD, ease((t - A[3]) / 0.6), anchor="mm")
        pts = []
        for i in range(161):
            x = 700 + i * 3
            pts.append((x, 470 - 190 * math.exp(-((i - 30) / 30) ** 2)))
        dr.line(pts, fill=GOLD, width=4)
        text_a(im, (700, 520), "Difference →", f_sm, MUT, 1.0)
        _chip(im, dr, (760, 130, 1130, 202), "Range Gaussian",
              "Falls as the difference grows", ease((t - A[2] - 0.4) / 0.6))
        return im
    if t < A[8]:
        text_a(im, (110, 84), "The final weight is the product of the two",
               f_big, FG, ease((t - A[4]) / 0.6))
        _weight_grid(dr, im, 360, 390, 62, _gauss_grid("product", at_edge=True),
                     ease((t - A[4]) / 0.8))
        verdicts = [(5, "Near and similar: full weight", GREEN),
                    (6, "Near but different: strangled by the difference term", RED),
                    (7, "Far but identical: faded by the distance term", CYAN)]
        for si, s, c in verdicts:
            if t >= A[si]:
                y = 190 + (si - 5) * 130
                panel_box(dr, [700, y, 1200, y + 100])
                text_a(im, (950, y + 50), s, f_sm, c,
                       ease((t - A[si]) / 0.6), anchor="mm")
        return im
    if t < A[9]:
        text_a(im, (110, 84), "On a color picture: all three channels together",
               f_big, FG, ease((t - A[8]) / 0.6))
        for i, (c, lab) in enumerate([(RED, "Red"), (GREEN, "Green"),
                                      (BLUE, "Blue")]):
            y = 220 + i * 120
            dr.rectangle([220, y, 220 + 640, y + 54], outline=c, width=3)
            dr.rectangle([220, y, 220 + int(640 * [0.92, 0.88, 0.30][i]),
                          y + 54], fill=c)
            text_a(im, (150, y + 27), lab, f_lab, c, 1.0, anchor="rm")
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 640, "A match in brightness that clashes in hue is discounted too",
                  ease((t - A[8]) / 0.6))
        return im
    if t < A[12]:
        text_a(im, (110, 84), "Re-normalized at every pixel", f_big, FG,
               ease((t - A[9]) / 0.6))
        # weights sum -> divide -> 1.00, per pixel
        for k in range(3):
            x = 180 + k * 340
            panel_box(dr, [x, 200, x + 300, 470])
            g = _gauss_grid("product", at_edge=(k != 1))
            _weight_grid(dr, im, x + 150, 320, 34, g, 1.0)
            text_a(im, (x + 150, 428), "Sum of weights ÷ sum of weights",
                   f_sm, MUT, 1.0, anchor="mm")
        if t >= A[11]:
            _paste_band(im, ease((t - A[11]) / 0.6))
            _band_fit(im, 610, "Each output is the weighted sum, divided by the sum of that pixel's own weights",
                      ease((t - A[11]) / 0.6))
        return im
    # not a convolution: one recipe, millions of kernels
    text_a(im, (110, 84), "Not, strictly, a convolution at all", f_big, FG,
           ease((t - A[12]) / 0.6))
    for j in range(3):
        for i in range(6):
            g = _gauss_grid("product", at_edge=((i + j) % 3 != 0))
            _weight_grid(dr, im, 190 + i * 180, 300 + j * 150, 15, g,
                         ease((t - A[13]) / 0.8))
    return im

# ==================================================================
# BEAT 3 — Two Sigmas, and the Price
# ==================================================================
def _dial(im, dr, x, y, label, frac, col, a=1.0):
    text_a(im, (x, y - 34), label, F(FB, 24), FG, a)
    dr.line([x, y, x + 380, y], fill=MUT, width=4)
    kx = x + int(380 * frac)
    dr.ellipse([kx - 13, y - 13, kx + 13, y + 13], fill=mix(BG, col, a),
               outline=FG, width=2)

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    box = (70, 150, 830, 560)
    if t < A[3]:
        u = clamp((t - A[1]) / max(0.1, A[2] - A[1]))
        arr = NOISY * (1 - ease(u)) + BILAT_WIDE * ease(u) if t >= A[1] else NOISY
        if t >= A[2]:
            arr = BILAT
        _show(im, arr, box)
        dr = ImageDraw.Draw(im)
        text_a(im, (96, 84), "Two dials steer it — one for each Gaussian",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        _dial(im, dr, 880, 260, "Spatial Sigma", 0.35 + 0.4 * math.sin(t * 0.4),
              CYAN)
        _dial(im, dr, 880, 420, "Range Sigma", 0.45, GOLD)
        if t >= A[2]:
            text_a(im, (880, 500), "What counts as an edge", f_sm, GOLD,
                   ease((t - A[2]) / 0.6))
        return im
    if t < A[5]:
        # slide the range sigma to the infinite: bilateral -> Gaussian
        u = ease((t - A[3]) / max(0.1, (A[4] - A[3]) * 1.15))
        _show(im, BILAT * (1 - u) + GAUSS * u, box)
        dr = ImageDraw.Draw(im)
        text_a(im, (96, 84), "Slide the range sigma toward the infinite…",
               f_big, FG, ease((t - A[3]) / 0.6))
        _dial(im, dr, 880, 300, "Range Sigma", 0.15 + 0.85 * u, GOLD)
        text_a(im, (880, 380), "∞", F(FB, 44), GOLD, u)
        if t >= A[4]:
            _paste_band(im, ease((t - A[4]) / 0.6))
            _band_fit(im, 640, "…and it becomes the Gaussian blur — the special case was inside it all along",
                      ease((t - A[4]) / 0.6))
        return im
    if t < A[7]:
        text_a(im, (110, 84), "The costs are real", f_big, FG,
               ease((t - A[5]) / 0.6))
        # no separability: the full grid must be visited, per pixel
        gx, gy, cell = 150, 200, 44
        for j in range(9):
            for i in range(9):
                on = (j * 9 + i) <= int(81 * clamp((t - A[6]) /
                        max(0.1, seg_dur(3) - A[6])) * 1.4) if t >= A[6] else False
                dr.rectangle([gx + i * cell, gy + j * cell,
                              gx + (i + 1) * cell, gy + (j + 1) * cell],
                             fill=mix(BG, RED, 0.75) if on else PANEL,
                             outline=EDGE, width=1)
        text_a(im, (150, 640), "No fixed kernel — no separability shortcut",
               f_lab, RED, ease((t - A[6]) / 0.6) if t >= A[6] else 0.0)
        panel_box(dr, [640, 200, 1180, 470])
        text_a(im, (910, 250), "Direct form: slow", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (910, 310), "Every neighbor, every pixel,", f_sm, MUT,
               1.0, anchor="mm")
        text_a(im, (910, 344), "weights computed on the spot", f_sm, MUT,
               1.0, anchor="mm")
        text_a(im, (910, 420), "Fast approximations became a research industry",
               f_sm, GOLD, ease((t - A[6]) / 0.6) if t >= A[6] else 0.0,
               anchor="mm")
        return im
    if t < A[8]:
        # HDR base/detail split (computed arrays)
        text_a(im, (110, 84), "Splitting an HDR photograph for tone mapping",
               f_big, FG, ease((t - A[7]) / 0.6))
        panels3 = [(np.clip(HDR / 3.0, 0, 1), "HDR photograph"),
                   (np.clip(HDR_BASE / 3.0, 0, 1), "Smooth base layer"),
                   (np.clip(HDR_DET * 0.4, 0, 1), "Detail layer")]
        for i, (arr, lab) in enumerate(panels3):
            b = (70 + i * 400, 200, 70 + i * 400 + 370, 470)
            _show(im, arr, b, ease((t - A[7] - i * 0.5) / 0.8))
            dr = ImageDraw.Draw(im)
            text_a(im, ((b[0] + b[2]) / 2, 510), lab, f_lab, FG,
                   ease((t - A[7] - i * 0.5) / 0.8), anchor="mm")
        w_hdr = word_start(3, 7, 7)   # "high-dynamic-range"
        if t >= w_hdr:
            _chip(im, dr, (830, 560, 1210, 648), "Fast Bilateral, 2002",
                  "Base compressed — detail rides along",
                  ease((t - w_hdr) / 0.6))
        return im
    # artifacts + restraint
    b1 = (70, 170, 620, 560); b2 = (660, 170, 1210, 560)
    _show(im, STAIR, b1)
    _show(im, GAUSS, b2)
    dr = ImageDraw.Draw(im)
    text_a(im, (96, 84), "Pushed hard, it leaves artifacts of its own",
           f_big, FG, ease((t - A[8]) / 0.6))
    text_a(im, (345, 600), "Staircase effect — flat, cartoon-like plateaus",
           f_sm, GOLD, ease((t - A[8]) / 0.6), anchor="mm")
    text_a(im, (935, 600), "Gradient reversal — false edges", f_sm, RED,
           ease((t - A[8]) / 0.6), anchor="mm")
    return im

# ==================================================================
# BEAT 4 — The End of the Kernel (close removed Dec 30, 2026)
# ==================================================================
_KERNELS = [
    ("Convolution Kernel", [[0, 0, 0], [0, 1, 0], [0, 0, 0]]),
    ("Gaussian Blur", [[1, 2, 1], [2, 4, 2], [1, 2, 1]]),
    ("Sharpening", [[0, -1, 0], [-1, 5, -1], [0, -1, 0]]),
    ("Edge Detection", [[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]]),
]

def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (110, 84), "The family did not stop there", f_big, FG,
               ease((t - HDR_CLEAR) / 0.8))
        w_g = word_start(4, 0, 6)    # "guided"
        w_d = word_start(4, 0, 8)    # "domain"
        if t >= w_g:
            _chip(im, dr, (110, 170, 480, 258), "Guided Filter",
                  "Edge-aware, without the artifacts", ease((t - w_g) / 0.6))
        if t >= w_d:
            _chip(im, dr, (520, 170, 890, 258), "Domain Transform",
                  "The edge-aware family grows", ease((t - w_d) / 0.6))
        _chip(im, dr, (930, 170, 1200, 258), "Phone Cameras",
              "And renderers", ease((t - A[0] - 2.0) / 0.8))
        _show(im, BILAT, (110, 300, 1170, 640), ease((t - A[0]) / 1.2))
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 664), "Wherever noise must die and edges must live",
               f_lab, FG, ease((t - A[1]) / 0.6) if t >= A[1] else 0.0)
        return im
    if t >= A[2]:
        text_a(im, (110, 84), "A small grid of fixed numbers",
               f_big, FG, ease((t - A[2]) / 0.6))
        for i, (lab, k) in enumerate(_KERNELS):
            if t < A[2] + i * 0.1:
                continue
            x = 110 + i * 270
            panel_box(dr, [x, 190, x + 240, 430])
            mx = max(max(r) for r in k); mn = min(min(r) for r in k)
            for j in range(3):
                for ii in range(3):
                    v = (k[j][ii] - mn) / max(1e-6, mx - mn)
                    dr.rectangle([x + 45 + ii * 50, 230 + j * 50,
                                  x + 95 + ii * 50, 280 + j * 50],
                                 fill=mix(BG, CYAN, v), outline=EDGE, width=1)
            text_a(im, (x + 120, 396), lab, f_sm, FG, 1.0, anchor="mm")
        # the fifth panel: the bilateral weight map — not fixed numbers
        x = 110 + 4 * 270
        if x + 240 <= 1210:
            pass
        panel_box(dr, [880, 470, 1170, 640])
        _weight_grid(dr, im, 1025, 540, 17, _gauss_grid("product", at_edge=True),
                     ease((t - A[4]) / 0.8) if t >= A[4] else 0.3)
        # shrink-to-fit (Dec 27 M6): the caption must end clear of the
        # fifth card box (left edge x=880) — at 26 px it ran into it.
        _cap = "It blurred; it sharpened; it learned to report the edges"
        _sz = 26
        while _sz > 17 and tw(F(FB, _sz), _cap) > 750:
            _sz -= 1
        text_a(im, (110, 520), _cap,
               F(FB, _sz), FG, ease((t - A[3]) / 0.6) if t >= A[3] else 0.0)
        if t >= A[4]:
            text_a(im, (110, 570), "And it ends with the kernel that writes itself",
                   f_lab, GOLD, ease((t - A[4]) / 0.6))
        return im
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
