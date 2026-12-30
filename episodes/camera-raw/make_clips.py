"""Animated clips for the Camera RAW episode — What is Camera RAW?
(1280x720, 30 fps). New episode, Dec 30, 2026 (Ep54, Cameras).

Visual standard (Dec 28, 2026): flat 2D constructions on a dark panel
for the pipeline/size/development diagrams; every photographic demo is
COMPUTED in numpy/PIL from the episode's real plates (plates/foliage.jpg,
plates/facade.jpg — reused from mitchell-filtering, sidecar notes beside
them): the mosaic is the plate Bayer-sampled (RGGB) one channel per
photosite, the photograph is that mosaic bilinear-demosaiced, white
balance is per-channel gains on the demosaiced render, the negative is
the channel inversion, the prints are computed grades of the same
render. Nothing photographic is drawn or generated here.

Pages are whole from their first frame (no progressive reveal of a
diagram); emphasis follows the narration via timings.json sentence
anchors, and chips are timed to the spoken sentence. In-scene text in
the header-pill zone is gated with hdr_gate() (Dec 27 pattern). Text is
white; color appears only as data (mosaic channels, grades)."""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (12, 12, 16); FG = (240, 240, 235); MUT = (178, 178, 174)
PANEL = (22, 22, 30); EDGE = (92, 92, 108)
CYAN = (90, 200, 255); GOLD = (255, 214, 90)
GREEN = (110, 220, 130); REDC = (255, 92, 80); BLUE = (110, 150, 255)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.33, 2: 0.24, 3: 0.29}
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
def tw(font, s): return _scratch.textlength(s, font=font)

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
    if anchor == "mm": x, y = x - w / 2 + 2, y - h / 2 + 2
    elif anchor == "rm": x, y = x - w + 2, y - h / 2 + 2
    elif anchor == "lm": x, y = x + 2, y - h / 2 + 2
    im.alpha_composite(tmp, (int(x) - 2, int(y) - 2))

HDR_CLEAR = 3.0
def hdr_gate(t, fade=0.8):
    return ease((t - HDR_CLEAR) / fade)

def chip(im, cx, cy, text, font, active=1.0, fill=None):
    """A rounded chip centred at (cx, cy); brightness follows `active`."""
    w = tw(font, text) + 36; h = font.size + 26
    x0, y0 = cx - w / 2, cy - h / 2
    base = PANEL if active < 0.85 else (38, 38, 52)
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([x0, y0, x0 + w, y0 + h], 12, fill=base + (255,),
                         outline=EDGE + (255,), width=2)
    col = fill if fill is not None else (FG if active >= 0.5 else MUT)
    text_a(im, (cx, cy), text, font, col, anchor="mm")
    return w

def arrow(im, x0, x1, y, col=None, width=4):
    col = col or MUT
    dr = ImageDraw.Draw(im)
    dr.line([x0, y, x1, y], fill=col + (255,), width=width)
    dr.polygon([(x1, y), (x1 - 14, y - 8), (x1 - 14, y + 8)], fill=col + (255,))

# ------------------------------------------------------------------
# Computed photography: plate -> Bayer mosaic -> bilinear demosaic.
# ------------------------------------------------------------------
def load_plate(name="foliage.jpg", size=(1280, 720)):
    im = Image.open(os.path.join(HERE, "plates", name)).convert("RGB")
    sc = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    x = (im.width - size[0]) // 2; y = (im.height - size[1]) // 2
    return np.asarray(im.crop((x, y, x + size[0], y + size[1]))).astype(np.float32)

PLATE = load_plate()                      # (720, 1280, 3) float
PLATE_U8 = np.clip(PLATE, 0, 255).astype(np.uint8)

def bayer_mosaic(arr):
    """RGGB Bayer sample: keep exactly one channel per photosite."""
    h, w = arr.shape[:2]
    out = np.zeros_like(arr)
    out[0::2, 0::2, 0] = arr[0::2, 0::2, 0]      # R
    out[0::2, 1::2, 1] = arr[0::2, 1::2, 1]      # G
    out[1::2, 0::2, 1] = arr[1::2, 0::2, 1]      # G
    out[1::2, 1::2, 2] = arr[1::2, 1::2, 2]      # B
    return out

def demosaic(arr):
    """Bilinear demosaic: each channel's sampled grid is bilinearly
    interpolated to full frame (the two green grids averaged)."""
    h, w = arr.shape[:2]
    def up(grid):
        im = Image.fromarray(np.clip(grid, 0, 255).astype(np.uint8))
        return np.asarray(im.resize((w, h), Image.BILINEAR)).astype(np.float32)
    r = up(arr[0::2, 0::2, 0])
    b = up(arr[1::2, 1::2, 2])
    g = 0.5 * (up(arr[0::2, 1::2, 1]) + up(arr[1::2, 0::2, 1]))
    return np.stack([r, g, b], axis=2)

MOSAIC = bayer_mosaic(PLATE)
DEMOS = demosaic(MOSAIC)

# A tight crop of the mosaic, shown nearest-neighbour, so the individual
# RGGB photosites read as a mosaic (at full-frame scale the pattern
# aliases back into a dark photograph).
_MOS_CROP = MOSAIC[180:315, 720:960]
_MOS_CROP = _MOS_CROP ** 0.72 * (255.0 / (255.0 ** 0.72))

def to_im(arr):
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")

def gain(arr, gr, gg, gb):
    out = arr.copy()
    out[..., 0] *= gr; out[..., 1] *= gg; out[..., 2] *= gb
    return out

def thumb(arr, wpx):
    im = to_im(arr)
    return im.resize((wpx, round(wpx * im.height / im.width)), Image.LANCZOS)

def grey(arr):
    g = (0.299 * arr[..., 0] + 0.587 * arr[..., 1] + 0.114 * arr[..., 2])
    return np.stack([g, g, g], axis=2)

MOS_BIG = to_im(_MOS_CROP).resize((480, 270), Image.NEAREST)

def panel_base():
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([18, 146, W - 18, H - 18], 18, fill=PANEL + (255,),
                         outline=EDGE + (255,), width=2)
    return im

def label(im, x, y, s, size=24, col=None, bold=True, anchor=None, alpha=1.0):
    text_a(im, (x, y), s, F(FB if bold else FR, size), col or FG, alpha, anchor=anchor)

# ------------------------------------------------------------------
# Beat 1 — The Mosaic, Kept: pipeline construction, whole from frame 1.
# Left: the computed mosaic. Right: the JPEG path (chips in spoken
# order, its copy of the counts greying out as discarded) and the RAW
# path (Counts + Metadata -> Kept).
# ------------------------------------------------------------------
MOS_TH = MOS_BIG
PHOTO_TH = thumb(DEMOS, 470)
MOS_SM = MOS_BIG.resize((132, 74), Image.NEAREST)
MOS_SM_GREY = to_im(grey(_MOS_CROP)).resize((132, 74), Image.NEAREST)
MOS_SM_KEPT = MOS_SM.copy()

def beat1(t):
    A = anchors(1)
    im = panel_base()
    jpeg_on = 0.55 if t < A[1] else (1.0 if t < A[2] else 0.7)
    raw_on = 1.0 if A[2] <= t else 0.55
    # left: the mosaic itself
    im.alpha_composite(MOS_TH, (40, 196))
    label(im, 279, 176, "The Sensor's Counts", 25, anchor="mm")
    label(im, 279, 500, "One count per photosite, in the mosaic's order",
          20, col=MUT, bold=False, anchor="mm")
    # JPEG path (top right): the four chips in spoken order, 2 x 2
    label(im, 570, 176, "JPEG", 25, anchor="lm")
    steps = [("Demosaic", 665, 222), ("White Balance", 905, 222),
             ("Tone Curve", 665, 284), ("Compress", 905, 284)]
    for s, cx, cy in steps:
        chip(im, cx, cy, s, F(FB, 20), active=jpeg_on)
    label(im, 1090, 253, "→", 30, anchor="mm")
    # the discarded copy of the counts greys out over sentence 2
    u = ease((t - (A[1] + 2.0)) / max(1.0, (A[2] - A[1] - 2.0)))
    dis = Image.blend(MOS_SM.convert("RGBA"), MOS_SM_GREY.convert("RGBA"), u)
    im.alpha_composite(dis, (570, 330))
    label(im, 730, 362, "Finished picture kept", 21, anchor="lm")
    label(im, 730, 396, "Original counts discarded", 21,
          col=MUT if u > 0.5 else FG, anchor="lm")
    # RAW path (bottom right)
    label(im, 570, 470, "RAW", 25, anchor="lm")
    chip(im, 640, 522, "Counts", F(FB, 21), active=raw_on)
    chip(im, 810, 522, "Metadata", F(FB, 21), active=raw_on)
    arrow(im, 890, 990, 522)
    im.alpha_composite(MOS_SM_KEPT, (1000, 485))
    label(im, 1066, 578, "Kept", 23, col=GREEN, anchor="mm")
    # bottom line: not an acronym; makers; DNG (visible whole, gated
    # only where the header pill covers the top zone — this is low).
    s45 = 1.0 if t >= A[3] else 0.55
    label(im, 640, 652, "Not an acronym — the plain word: uncooked.   "
          "Canon · Nikon · Sony: each its own container.   DNG: one open container",
          20, col=FG if s45 > 0.9 else MUT, bold=False, anchor="mm")
    return im

# ------------------------------------------------------------------
# Beat 2 — Numbers with Room to Move: computed banding demo (a smooth
# gradient over a narrow range, quantized at 256 vs 16,384 levels) and
# the computed white-balance demo (same demosaiced plate, two gains).
# ------------------------------------------------------------------
def _gradient(wpx=560, hpx=150):
    """A smooth gradient over a NARROW range (values 100..148): at 256
    levels only ~49 distinct values survive across the panel, so the
    8-bit render bands visibly; at 16,384 levels the same range keeps
    thousands of steps and stays smooth. Both panels below are this
    same gradient, quantized at the labelled level counts."""
    x = np.linspace(0, 1, wpx, dtype=np.float32)[None, :, None]
    y = np.linspace(0, 1, hpx, dtype=np.float32)[:, None, None]
    lo = np.array([100, 108, 128], dtype=np.float32)
    hi = np.array([148, 146, 136], dtype=np.float32)
    arr = lo[None, None, :] * (1 - x) + hi[None, None, :] * x
    arr = arr + 6.0 * (y - 0.5)
    return arr

GRAD = _gradient()
def _quant(arr, levels):
    q = np.floor(arr / 255.0 * (levels - 1) + 0.5) / (levels - 1)
    return q * 255.0

def _stretch(arr):
    """Display stretch (a heavy lift, x3): editing stretches the steps
    between neighbouring levels until they show — at 256 levels the
    lifted steps band; at 16,384 they stay invisible."""
    return np.clip((arr - 96.0) * 3.0 + 30.0, 0, 255)

GRAD_8 = to_im(_stretch(_quant(GRAD, 256))).resize((560, 150))
GRAD_FULL = to_im(_stretch(_quant(GRAD, 16384))).resize((560, 150))
WB_COOL = thumb(gain(DEMOS, 0.82, 0.97, 1.22), 380)
WB_WARM = thumb(gain(DEMOS, 1.22, 1.0, 0.78), 380)

def beat2(t):
    A = anchors(2)
    im = panel_base()
    im.alpha_composite(GRAD_8, (44, 176))
    im.alpha_composite(GRAD_FULL, (676, 176))
    label(im, 324, 352, "8 bits per channel — 256 levels", 22, anchor="mm")
    label(im, 956, 352, "14 bits per photosite — 16,384 levels", 22, anchor="mm")
    label(im, 640, 388, "Counts rise in proportion to the light — twice the photons, twice the number",
          20, col=MUT, bold=False, anchor="mm")
    im.alpha_composite(WB_COOL, (150, 420))
    im.alpha_composite(WB_WARM, (750, 420))
    label(im, 240, 650, "Cooler balance", 20, anchor="mm")
    label(im, 1040, 650, "Warmer balance", 20, anchor="mm")
    if t >= A[4]:
        chip(im, 640, 650, "White balance is metadata, not data", F(FB, 23),
             active=ease((t - A[4]) / 0.6))
    return im

# ------------------------------------------------------------------
# Beat 3 — The Price of Keeping Everything: drawn size bars (no
# numeric sizes) and the development stage, mosaic + container ->
# developed photograph (plate and its demosaiced render).
# ------------------------------------------------------------------
DEV_MOS = MOS_BIG.resize((300, 169), Image.NEAREST)
DEV_PHOTO = thumb(DEMOS, 310)

def beat3(t):
    A = anchors(3)
    im = panel_base()
    dr = ImageDraw.Draw(im)
    label(im, 60, 186, "JPEG", 24, anchor="lm")
    dr.rounded_rectangle([170, 168, 390, 204], 8, fill=CYAN + (255,))
    label(im, 60, 256, "RAW", 24, anchor="lm")
    dr.rounded_rectangle([170, 238, 1010, 274], 8, fill=GOLD + (255,))
    label(im, 1220, 300, "Commonly several times larger", 21, anchor="rm")
    # development stage
    im.alpha_composite(DEV_MOS, (60, 330))
    label(im, 210, 530, "The mosaic's counts", 20, anchor="mm")
    chip(im, 470, 402, "RAW file", F(FB, 22))
    arrow(im, 545, 640, 402)
    label(im, 592, 356, "Develop", 21, anchor="mm")
    label(im, 565, 452, "Demosaic · Balance · Curve", 18, col=MUT, anchor="mm")
    im.alpha_composite(DEV_PHOTO, (720, 322))
    label(im, 875, 530, "The developed photograph", 20, anchor="mm")
    label(im, 640, 640, "The camera's instant answer, traded for your later one",
          22, col=MUT, bold=False, anchor="mm")
    return im

# ------------------------------------------------------------------
# Beat 4 — The Negative: the plate inverted, held at the base; three
# computed prints (darker / warmer / cooler) fan out from it; the
# close resolves to the full finished photograph.
# ------------------------------------------------------------------
NEG = thumb(255.0 - PLATE, 430)
def _grade(arr, fn):
    return thumb(fn(arr.copy()), 260)
PR_DARK = _grade(DEMOS, lambda a: a * 0.62)
PR_WARM = _grade(DEMOS, lambda a: gain(a, 1.22, 1.0, 0.78))
PR_COOL = _grade(DEMOS, lambda a: gain(a, 0.82, 0.97, 1.22))
FULL = to_im(DEMOS)

def _fan(im, cx, cy, img, ang):
    r = img.rotate(ang, resample=Image.BICUBIC, expand=True)
    dr = ImageDraw.Draw(im)
    im.alpha_composite(r, (int(cx - r.width / 2), int(cy - r.height / 2)))

def beat4(t):
    A = anchors(4)
    im = panel_base()
    im.alpha_composite(NEG, (56, 226))
    label(im, 271, 196, "The Negative", 25, anchor="mm")
    label(im, 271, 500, "The fixed record — untouched", 20, col=MUT, anchor="mm")
    _fan(im, 690, 330, PR_DARK, -9)
    _fan(im, 905, 330, PR_WARM, 0)
    _fan(im, 1115, 330, PR_COOL, 9)
    label(im, 690, 470, "Darker", 20, anchor="mm")
    label(im, 905, 470, "Warmer", 20, anchor="mm")
    label(im, 1115, 470, "Cooler", 20, anchor="mm")
    label(im, 880, 560, "Prints are decisions", 22, anchor="mm")
    label(im, 640, 652, "Every rendering of it revisable", 21, col=MUT,
          bold=False, anchor="mm")
    # close: resolve to the full finished photograph over sentence 5-6
    d = seg_dur(4)
    u = ease((t - A[4]) / max(1.0, d - A[4] - 0.5))
    if u > 0:
        full = FULL.resize((W, H))
        if u < 1.0:
            full.putalpha(full.split()[3].point(lambda v: int(v * u)))
        im.alpha_composite(full, (0, 0))
        if t >= A[5]:
            chip(im, 640, 640, "Next: Exposure", F(FB, 24),
                 active=ease((t - A[5]) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CAMERA-RAW CLIPS DONE")
