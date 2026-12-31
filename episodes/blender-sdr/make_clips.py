"""Animated clips for the SDR in Blender episode — What is SDR in
Blender? (1280x720).

Created Dec 30, 2026, with the episode (Ep164, Color in Software
appendix). Four beats rendered at FULL segment length (no looping
in the build), 30 fps true unique frames, timed from the ASR
sentence anchors in timings.json.

The demos are computed, not drawn: a schematic pipeline diagram
over the backdrop plate (beat 1), one photo texture on a test card
converted against unconverted while data chips pass untouched and
an OpenEXR chip holds values past 1 (beat 2), a high-range
gradient through a plain clipping conversion against a
filmic-style computed S-curve roll-off with curve plots (beat 3),
and a saturated neon gradient pushed toward white under a naive
curve against an AgX-style desaturating path labeled schematic,
plus a PBR Neutral chip (beat 4).
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (12, 12, 16); FG = (240, 240, 235); MUT = (172, 172, 168)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255)

def _font(cands, size):
    for p in cands:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    raise FileNotFoundError(cands)

_DEJA_B = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
           os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf")]
_DEJA = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
         os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf")]
def FB(size): return _font(_DEJA_B, size)
def FR(size): return _font(_DEJA, size)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# The build overlays the beat's header pill over the clip's first
# ~2.9 s; in-scene top-zone text stays at alpha 0 until the pill is
# gone — gate it with hdr_gate().
HDR_CLEAR = 3.0


def hdr_gate(t, fade=0.8):
    return ease((t - HDR_CLEAR) / fade)


TAIL_PAD = {1: 0.27, 2: 0.27, 3: 0.1}  # placeholder; mirrors panels.TAIL_PAD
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

def tw(font, text):
    return _scratch.textlength(text, font=font)

def _band_fit(im, y, s, alpha, size=26, max_w=1170):
    sz = size
    while sz > 17 and tw(FB(sz), s) > max_w:
        sz -= 1
    text_a(im, (W / 2, y), s, FB(sz), FG, alpha, anchor="mm")

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def outline_box(dr, box, edge=EDGE, r=14, width=2):
    """Outline only — for boxes drawn OVER a pasted demo image
    (panel_box would fill over the demo with opaque PANEL)."""
    dr.rounded_rectangle(box, r, outline=edge, width=width)

def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=3)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

def _fit_font(bold, size, text, max_w):
    while size > 10 and tw(FB(size) if bold else FR(size), text) > max_w:
        size -= 1
    return FB(size) if bold else FR(size)

def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(True, 30, title, max_w), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(False, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(True, 32, title, max_w),
               title_col, alpha, anchor="mm")

def _bottom_band():
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 515:
            a = 0.0
        elif y < 575:
            a = (y - 515) / 60.0
        elif y <= 640:
            a = 1.0
        elif y < 675:
            a = 1.0 - (y - 640) / 35.0
        else:
            a = 0.0
        prof[y] = a * 120.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")

BAND = _bottom_band()

def _paste_band(im, a):
    if a <= 0:
        return
    band = BAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))

_TJ = None

def word_start(idx, s, w):
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]



# ==================================================================
# Computed helpers for this episode.
# B: the photographic backdrop plate, float 0..1 (loaded above by
# the scaffolding's plate loader — re-loaded here under the same
# name the scaffolding uses).
# ==================================================================
def _load_backdrop():
    im = Image.open(os.path.join(HERE, "plates", "backdrop.png")).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255.0

B = _load_backdrop()

def tint(arr, gains):
    """Per-channel gain — a tool's private tint, computed."""
    g = np.array(gains, dtype=np.float32)
    return np.clip(arr * g[None, None, :], 0, 1)

def gamma(arr, exp):
    """A power-curve interpretation / conversion, computed."""
    return np.clip(arr, 0, 1) ** np.float32(exp)

def tone(arr, gain, gamma_exp, warmth):
    """One display rendering: gain, curve and warmth, computed."""
    out = gamma(arr, gamma_exp) * np.float32(gain)
    return tint(out, warmth)

def to_img(arr):
    return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")

def paste(im, arr, box):
    sub = to_img(arr).resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS)
    im.alpha_composite(sub, (box[0], box[1]))

def label(im, x, y, s, alpha=1.0, size=21, col=None, bold=True, anchor="mm"):
    text_a(im, (x, y), s, _fit_font(bold, size, s, 560), col or FG, alpha, anchor=anchor)

def base():
    return Image.new("RGBA", (W, H), BG + (255,))

def full_plate(im, arr, dim=1.0):
    paste(im, arr * dim, (0, 0, W, H))

def stamp(im, cx, cy, s, alpha=1.0, col=None):
    f = _fit_font(True, 22, s, 300)
    wdt = tw(f, s) + 28
    dr = ImageDraw.Draw(im)
    panel_box(dr, (cx - wdt / 2, cy - 20, cx + wdt / 2, cy + 20),
              fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    text_a(im, (cx, cy), s, f, col or FG, alpha, anchor="mm")

# ==================================================================
# Computed helpers for this episode.
# ==================================================================
def srgb_decode(arr):
    """Display-encoded texture decoded to scene-linear, computed."""
    return np.clip(arr, 0, 1) ** np.float32(2.2)


def srgb_encode(arr):
    """Scene-linear values encoded for display, computed."""
    return np.clip(arr, 0, 1) ** np.float32(1 / 2.2)


def hable(x):
    """A filmic-style S-curve (Hable form), computed per value."""
    x = np.maximum(x, 0.0)
    return np.clip((x * (6.2 * x + 0.5)) / (x * (6.2 * x + 1.7) + 0.06), 0, 1)


def hdr_sky(w=760, h=300):
    """A high-range scene gradient, computed: a sky ramp whose
    linear values run from near black to eight times display white,
    warming as it brightens (values past 1 are the point)."""
    u = np.linspace(0.0, 1.0, w, dtype=np.float32)[None, :, None]
    expo = (8.0 ** u) - 1.0  # 0 .. 7 stops of range, geometric
    deep = np.array([0.02, 0.05, 0.16], np.float32)
    bright = np.array([1.0, 0.92, 0.78], np.float32)
    col = deep[None, None, :] + (bright - deep)[None, None, :] * u
    arr = col * expo[:, :, :]
    return np.repeat(arr, h, axis=0).astype(np.float32)


def curve_plot(im, box, fn, col, alpha=1.0):
    """Draw a computed response curve inside `box`: axes plus the
    polyline of fn sampled over scene values 0..8."""
    dr = ImageDraw.Draw(im)
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    xs = np.linspace(0.0, 8.0, 120, dtype=np.float32)
    ys = fn(xs)
    pts = []
    for x, y in zip(xs, ys):
        px = box[0] + 14 + (box[2] - box[0] - 28) * float(x) / 8.0
        py = box[3] - 14 - (box[3] - box[1] - 28) * float(np.clip(y, 0, 1))
        pts.append((px, py))
    dr.line(pts, fill=col, width=4)
    dr.line([(box[0] + 14, box[3] - 14), (box[2] - 14, box[1] + 14)],
            fill=mix(BG, MUT, alpha), width=1)


def _pipe_box(im, dr, box, title, sub, alpha, edge_col=None):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha),
              edge=mix(BG, edge_col or EDGE, alpha), width=3)
    cx = (box[0] + box[2]) / 2
    text_a(im, (cx, box[1] + 42), title, _fit_font(True, 27, title, box[2] - box[0] - 20),
           FG, alpha, anchor="mm")
    if sub:
        text_a(im, (cx, box[1] + 78), sub, _fit_font(False, 19, sub, box[2] - box[0] - 20),
               MUT, alpha, anchor="mm")


# ==================================================================
# BEAT 1 — The Pipeline Hiding in the Free Tool
# Schematic pipeline over the backdrop plate: image in, scene-linear
# working space, view, display. The working-space chip carries the
# computed name of the space: Linear Rec. 709.
# ==================================================================
PIPE = [(60, 250, 330, 380, "Image In", "Named Color Spaces"),
        (370, 250, 700, 380, "Working Space", "Scene-Linear"),
        (740, 250, 1010, 380, "View", "A Rendering of the Scene"),
        (1050, 250, 1230, 380, "Display", "The Monitor")]


def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[2]:
        full_plate(im, B)
        g = hdr_gate(t)
        text_a(im, (W / 2, 290), "Blender", FB(66), FG, g, anchor="mm")
        text_a(im, (W / 2, 358), "free, open source — color managed by OpenColorIO",
               FR(26), MUT, g, anchor="mm")
    elif t < a[5]:
        full_plate(im, B * 0.45)
        dr = ImageDraw.Draw(im)
        n_on = 2 if t < a[3] else (3 if t < a[4] else 4)
        for i, (x0, y0, x1, y1, ttl, sub) in enumerate(PIPE):
            if i >= n_on:
                continue
            hot = (i == 2 and t >= a[4])
            _pipe_box(im, dr, (x0, y0, x1, y1), ttl, sub, 1.0,
                      GOLD if hot else None)
            if i > 0:
                arrow(dr, (PIPE[i - 1][2] + 6, 315), (x0 - 8, 315), fill=FG)
        if t >= a[4]:
            text_a(im, (875, 440), "Not the Scene Itself", FB(24), GOLD, 1.0, anchor="mm")
    elif t < a[7]:
        full_plate(im, B * 0.45)
        dr = ImageDraw.Draw(im)
        for i, (x0, y0, x1, y1, ttl, sub) in enumerate(PIPE):
            _pipe_box(im, dr, (x0, y0, x1, y1), ttl, sub, 1.0,
                      CYAN if i == 1 else None)
            if i > 0:
                arrow(dr, (PIPE[i - 1][2] + 6, 315), (x0 - 8, 315), fill=FG)
        stamp(im, 535, 440, "Linear Rec. 709", 1.0, CYAN)
        if t >= a[6]:
            # doubling, computed: one swatch at value v, one at 2v
            for i, v in enumerate((0.18, 0.36)):
                sw = np.zeros((90, 200, 3), np.float32); sw[:] = v
                x0 = 440 + i * 260
                paste(im, srgb_encode(sw), (x0, 500, x0 + 200, 590))
                outline_box(dr, (x0, 500, x0 + 200, 590))
                label(im, x0 + 100, 622, f"Value {v:.2f}" if i == 0 else f"Value {v:.2f} — Doubled", 1.0, 18)
    else:
        full_plate(im, B)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "The Architecture of This Appendix — on a Laptop",
               FB(29), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 2 — Textures In, Renders Out
# One photo texture on a test card twice: decoded into the working
# space (correct) against the same texture used unconverted (the
# view encoding applied on top of display encoding — visibly wrong
# gamma). Data chips pass bit-identical under a Non-Color stamp; an
# OpenEXR chip holds computed values past 1.
# ==================================================================
def _test_card():
    card = B[120:420, 300:700].copy()  # a photographic patch of the plate
    return card


def _normal_map(pw, ph):
    yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float32)
    return np.stack([xx / pw, yy / ph, np.full_like(xx, 0.85)], axis=-1).astype(np.float32)


def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    card = _test_card()
    if t < a[1]:
        full_plate(im, B)
        g = hdr_gate(t)
        text_a(im, (W / 2, 300), "The Everyday Discipline", FB(46), FG, g, anchor="mm")
        text_a(im, (W / 2, 362), "is the studio discipline", FR(27), MUT, g, anchor="mm")
    elif t < a[2]:
        correct = srgb_encode(srgb_decode(card))       # converted, then viewed
        wrong = srgb_encode(card)                        # unconverted, then viewed
        paste(im, correct, (80, 170, 580, 430)); outline_box(dr, (80, 170, 580, 430))
        paste(im, wrong, (700, 170, 1200, 430)); outline_box(dr, (700, 170, 1200, 430))
        label(im, 330, 468, "Converted to the Working Space", 1.0, 20, col=GREEN)
        label(im, 950, 468, "Left Unconverted — Wrong Gamma", 1.0, 20, col=RED)
        text_a(im, (W / 2, 540), "the same photo texture, on the same test card",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        yy, xx = np.mgrid[0:150, 0:240]
        mask = (((xx // 30) + (yy // 30)) % 2)[..., None].repeat(3, axis=2).astype(np.float32) * 0.9
        rough = np.repeat((xx / 240.0)[..., None], 3, axis=2).astype(np.float32)
        chips = [("Normal Map", _normal_map(240, 150)), ("Roughness Map", rough), ("Mask", mask)]
        for i, (lab, arr) in enumerate(chips):
            x0 = 70 + i * 400
            paste(im, arr, (x0, 210, x0 + 330, 380)); outline_box(dr, (x0, 210, x0 + 330, 380))
            label(im, x0 + 165, 416, lab, 1.0, 20)
            stamp(im, x0 + 165, 472, "Non-Color — Untouched", 1.0, CYAN)
        text_a(im, (W / 2, 545), "data that is not color is flagged, and no transform touches it",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        sky = hdr_sky(700, 240)
        paste(im, srgb_encode(hable(sky * 0.12)), (290, 190, 990, 430))
        outline_box(dr, (290, 190, 990, 430))
        stamp(im, 640, 478, "OpenEXR — Floating Point, Values Past 1", 1.0, GOLD)
        text_a(im, (W / 2, 540), "the render is kept scene-linear — nothing rendered away",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[6]:
        paste(im, srgb_encode(srgb_decode(card)), (80, 190, 580, 430))
        outline_box(dr, (80, 190, 580, 430))
        sky = hdr_sky(500, 240)
        paste(im, srgb_encode(hable(sky * 0.12)), (700, 190, 1200, 430))
        outline_box(dr, (700, 190, 1200, 430))
        label(im, 330, 468, "PNG — the View Applied on the Way Out", 1.0, 18)
        label(im, 950, 468, "EXR — the Scene Survives", 1.0, 18, col=GOLD)
    else:
        full_plate(im, B)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "The File Outlives the Display",
               FB(30), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 3 — Filmic: Teaching the View Manners
# A high-range gradient through (a) a plain conversion — highlights
# clip flat — and (b) a filmic-style computed S-curve roll-off, with
# the two response curves plotted beside the images.
# ==================================================================
def _plain_view(sky):
    return srgb_encode(np.clip(sky, 0, 1))


def _filmic_view(sky):
    return hable(sky * np.float32(0.16))[..., :] if False else np.stack(
        [hable(sky[..., c] * 0.16) for c in range(3)], axis=-1)


def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    sky = hdr_sky()
    if t < a[1]:
        full_plate(im, B)
        g = hdr_gate(t)
        text_a(im, (W / 2, 300), "The Plain Conversion", FB(46), FG, g, anchor="mm")
        text_a(im, (W / 2, 362), "Blender's standard view, for years", FR(27), MUT, g, anchor="mm")
    elif t < a[2]:
        paste(im, _plain_view(sky), (110, 180, 1170, 470)); outline_box(dr, (110, 180, 1170, 470))
        label(im, 640, 512, "Highlights Clip Flat — Skies to White, Lamps to Blobs", 1.0, 21, col=RED)
    elif t < a[3]:
        _container = (240, 180, 1040, 500)
        panel_box(dr, _container)
        text_a(im, (W / 2, 290), "2017 — Troy Sobotka", FB(38), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 352), "Filmic", FB(52), GOLD, 1.0, anchor="mm")
        text_a(im, (W / 2, 420), "a different view transform", FR(25), MUT, 1.0, anchor="mm")
    elif t < a[5]:
        paste(im, _plain_view(sky), (60, 150, 610, 400)); outline_box(dr, (60, 150, 610, 400))
        paste(im, _filmic_view(sky), (670, 150, 1220, 400)); outline_box(dr, (670, 150, 1220, 400))
        label(im, 335, 436, "Plain Conversion", 1.0, 20, col=RED)
        label(im, 945, 436, "Filmic-Style Roll-Off", 1.0, 20, col=GREEN)
        curve_plot(im, (60, 480, 610, 640), lambda x: np.clip(x, 0, 1), RED)
        curve_plot(im, (670, 480, 1220, 640), lambda x: hable(x * 0.16), GREEN)
        label(im, 335, 668, "The Curve: a Hard Ceiling", 1.0, 17)
        label(im, 945, 668, "The Curve: a Gentle Shoulder", 1.0, 17)
    elif t < a[7]:
        paste(im, _filmic_view(sky), (190, 170, 1090, 470)); outline_box(dr, (190, 170, 1090, 470))
        text_a(im, (W / 2, 540), "The Renderer Had Not Changed — the View Had",
               FB(27), FG, 1.0, anchor="mm")
    elif t < a[8]:
        text_a(im, (W / 2, 320), "The Render Is Not the Picture", FB(44), FG, hdr_gate(t), anchor="mm")
    else:
        full_plate(im, _filmic_view(B * 3.0))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "The Picture Is the Render, Rendered",
               FB(30), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 4 — AgX, the Current View
# A saturated neon-style gradient pushed toward white: under a
# naive per-channel curve its hue path bends (plotted); under an
# AgX-style computed approximation the path desaturates straight
# toward white — labeled Schematic on screen. A PBR Neutral chip
# serves the product-work sentence.
# ==================================================================
NEON = np.array([1.0, 0.10, 0.03], np.float32)  # a saturated neon red-orange


def _neon_ramp(w=520, h=230):
    u = np.linspace(0.0, 1.0, w, dtype=np.float32)[None, :, None]
    expo = ((16.0 ** u) - 1.0) / 15.0  # 0..1 of a 16x push
    arr = NEON[None, None, :] * (expo * 16.0)[:, :, :]
    return np.repeat(arr, h, axis=0).astype(np.float32)


def _naive_view(arr):
    """Per-channel curve: each channel rolls off on its own, so the
    hue bends on the way to white — computed."""
    return np.stack([hable(arr[..., c] * 0.10) for c in range(3)], axis=-1)


def _agx_style(arr):
    """AgX-style approximation, computed and labeled schematic: the
    S-curve acts on the push, and saturation drains as the value
    climbs, so the color heads straight toward white."""
    inten = arr.max(axis=-1, keepdims=True)
    v = hable(inten * np.float32(0.10))
    base = np.clip(arr / np.maximum(inten, 1e-6), 0, 1)
    keep = np.clip(1.0 - v * 0.85, 0.12, 1.0)
    return np.clip(base * v * keep + v * (1.0 - keep), 0, 1)


def _hue_path(im, box, view_fn, col):
    """Plot the (red, green) path of the neon color under `view_fn`
    as its push grows — bending for the naive curve, straight for
    the desaturating path. Computed from the same functions."""
    dr = ImageDraw.Draw(im)
    panel_box(dr, box)
    pts = []
    for e in np.linspace(0.05, 16.0, 60, dtype=np.float32):
        px = (NEON * e).reshape(1, 1, 3)
        out = view_fn(px)[0, 0]
        x = box[0] + 16 + (box[2] - box[0] - 32) * float(out[0])
        y = box[3] - 16 - (box[3] - box[1] - 32) * float(out[1])
        pts.append((x, y))
    dr.line(pts, fill=col, width=4)
    dr.ellipse((box[2] - 26, box[1] + 10, box[2] - 14, box[1] + 22), fill=FG)
    label(im, box[2] - 44, box[1] + 34, "White", 1.0, 15)


def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    ramp = _neon_ramp()
    if t < a[1]:
        paste(im, _naive_view(ramp), (190, 180, 1090, 440)); outline_box(dr, (190, 180, 1090, 440))
        _hue_path(im, (880, 470, 1090, 640), _naive_view, RED)
        label(im, 480, 500, "Pushed to White, the Hue Wanders", 1.0, 21, col=RED)
        label(im, 480, 540, "through hues never in the scene", 1.0, 19, col=MUT)
    elif t < a[2]:
        paste(im, _naive_view(ramp), (60, 150, 610, 380)); outline_box(dr, (60, 150, 610, 380))
        paste(im, _agx_style(ramp), (670, 150, 1220, 380)); outline_box(dr, (670, 150, 1220, 380))
        label(im, 335, 414, "Naive Curve — Hue Bends", 1.0, 19, col=RED)
        label(im, 945, 414, "AgX — Toward White", 1.0, 19, col=GREEN)
        _hue_path(im, (60, 460, 610, 630), _naive_view, RED)
        _hue_path(im, (670, 460, 1220, 630), _agx_style, GREEN)
        stamp(im, 945, 668, "AgX Path: Schematic", 1.0, CYAN)
        stamp(im, 335, 668, "Some 16.5 Stops of Range", 1.0, GOLD)
    elif t < a[3]:
        panel_box(dr, (240, 200, 1040, 480))
        text_a(im, (W / 2, 300), "Filmic Remains", FB(40), FG, 1.0, anchor="mm")
        stamp(im, 640, 372, "Deprecated", 1.0, GOLD)
        text_a(im, (W / 2, 432), "so old files still match themselves", FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        sw = np.zeros((170, 300, 3), np.float32); sw[:] = (0.72, 0.24, 0.10)
        paste(im, sw, (180, 210, 480, 380)); outline_box(dr, (180, 210, 480, 380))
        paste(im, sw, (800, 210, 1100, 380)); outline_box(dr, (800, 210, 1100, 380))
        label(im, 330, 420, "The sRGB Color Fed In", 1.0, 19)
        label(im, 950, 420, "The Rendered Material", 1.0, 19)
        arrow(dr, (500, 295), (780, 295), fill=FG)
        stamp(im, 640, 500, "PBR Neutral — Khronos Group", 1.0, CYAN)
    elif t < a[5]:
        panel_box(dr, (240, 200, 1040, 480))
        text_a(im, (W / 2, 300), "The Configuration Can Be Swapped", FB(34), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 362), "for a studio's own — the machinery of this appendix's finale",
               FR(23), MUT, 1.0, anchor="mm")
    elif t < a[6]:
        sky = hdr_sky(700, 240)
        paste(im, _plain_view(sky), (290, 190, 990, 430)); outline_box(dr, (290, 190, 990, 430))
        label(im, 640, 478, "The Render Holds More Than an SDR Screen Can Show", 1.0, 21)
    else:
        full_plate(im, B)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Next: What is HDR in Blender?",
               FB(30), FG, 1.0, anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("BLENDER SDR CLIPS DONE")
