"""Animated clips for the Blender HDR episode — What is HDR in
Blender? (1280x720).

Created Dec 30, 2026, with the episode (Ep165, Color in Software
appendix). Four beats rendered at FULL segment length (no looping
in the build), 30 fps true unique frames, timed from the ASR
sentence anchors in timings.json.

The demos are computed, not drawn: a scene value ladder is built
from computed log-spaced values with the episode's stops (diffuse
white at 1, a lamp at 10, a sun disc at 1000), the SDR view's
ceiling line drawn at 1 with the data above it still rendered and
labeled as kept (beat 1); two bright values are added in float
versus added after clipping to 1, the sums computed either way
(beat 2, first half), and the same ladder is rendered through a
computed False Color band mapping — black / blue / cyan / green /
yellow / red / white (beat 2, second half); a display menu of
display-device chips (sRGB / Display P3 / Rec. 2100 PQ /
Rec. 2100 HLG) and view chips (AgX / ACES) is drawn over the same
scene, the HDR chips extending the ladder's visible range
(beat 3); and the scene is packaged into a float OpenEXR file
chip (values listed past 1) that travels to a grading-suite
card, beside a PNG chip showing the baked SDR view (beat 4).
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


TAIL_PAD = {1: 0.29, 2: 0.42, 3: 0.22}  # placeholder; mirrors panels.TAIL_PAD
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
# The scene ladder: log-spaced scene-linear values from 0.1 to
# 1000 across the frame width. Stops (the episode's own): diffuse
# white at 1, a lamp at 10, a sun disc at 1000. The SDR ceiling
# sits at 1; everything above it is data the view compresses but
# the render keeps.
# ==================================================================
def _load_backdrop():
    im = Image.open(os.path.join(HERE, "plates", "backdrop.png")).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255.0

B = _load_backdrop()

LOG_MIN, LOG_MAX = -1.0, 3.0  # scene values 0.1 .. 1000

def x_of_value(v):
    """Frame x of a scene value on the log ladder (strip 90..1190)."""
    return 90 + (math.log10(v) - LOG_MIN) / (LOG_MAX - LOG_MIN) * 1100

def ladder_array(w=1100, h=170):
    """The computed ladder strip: brightness = log position, so
    each decade takes equal width and the stops land exactly."""
    xs = np.linspace(LOG_MIN, LOG_MAX, w, dtype=np.float32)
    g = ((xs - LOG_MIN) / (LOG_MAX - LOG_MIN))[None, :, None]
    return np.repeat(g, h, axis=0).repeat(3, axis=2).astype(np.float32)

def sdr_array(w=1100, h=170):
    """The same ladder through the SDR view: values at or below 1
    keep their relative spacing compressed into the lower part of
    the strip; everything above 1 piles up at flat white."""
    xs = np.linspace(LOG_MIN, LOG_MAX, w, dtype=np.float32)
    v = 10.0 ** xs
    g = np.where(v <= 1.0, 0.55 * (xs - LOG_MIN) / 1.0, 1.0)
    out = g[None, :, None]
    return np.repeat(out, h, axis=0).repeat(3, axis=2).astype(np.float32)

FC_STOPS = [(0.00, (0, 0, 0)), (0.18, (0, 0, 255)), (0.38, (0, 255, 255)),
            (0.55, (0, 255, 0)), (0.72, (255, 255, 0)), (0.88, (255, 0, 0)),
            (1.00, (255, 255, 255))]

def false_color(u):
    """Computed False Color band mapping of a normalized intensity
    u in 0..1: piecewise interpolation through the documented
    heat-map bands black / blue / cyan / green / yellow / red /
    white, in that order."""
    u = np.clip(u, 0, 1).astype(np.float32)
    out = np.zeros(u.shape + (3,), dtype=np.float32)
    for (u0, c0), (u1, c1) in zip(FC_STOPS, FC_STOPS[1:]):
        m = (u >= u0) & (u <= u1)
        f = np.where(u1 > u0, (u - u0) / max(u1 - u0, 1e-6), 0.0)
        for ch in range(3):
            out[..., ch] = np.where(m, (c0[ch] + (c1[ch] - c0[ch]) * f) / 255.0, out[..., ch])
    return out

def fc_array(w=1100, h=170):
    xs = np.linspace(0, 1, w, dtype=np.float32)
    band = false_color(xs)
    return np.repeat(band[None, :, :], h, axis=0).astype(np.float32)

def to_img(arr):
    return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")

def paste(im, arr, box):
    sub = to_img(arr).resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS)
    im.alpha_composite(sub, (box[0], box[1]))

def label(im, x, y, s, alpha=1.0, size=21, col=None, bold=True, anchor="mm"):
    text_a(im, (x, y), s, _fit_font(bold, size, s, 620), col or FG, alpha, anchor=anchor)

def base():
    return Image.new("RGBA", (W, H), BG + (255,))

def full_plate(im, arr, dim=1.0):
    paste(im, arr * dim, (0, 0, W, H))

def stamp(im, cx, cy, s, alpha=1.0, col=None):
    f = _fit_font(True, 22, s, 340)
    wdt = tw(f, s) + 28
    dr = ImageDraw.Draw(im)
    panel_box(dr, (cx - wdt / 2, cy - 20, cx + wdt / 2, cy + 20),
              fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    text_a(im, (cx, cy), s, f, col or FG, alpha, anchor="mm")

STOPS = [(1.0, "Diffuse White — 1"), (10.0, "Lamp — 10"), (1000.0, "Sun Disc — 1000")]

def draw_ladder(im, dr, y0=250, h=170, ceiling=True, kept=False):
    paste(im, ladder_array(), (90, y0, 1190, y0 + h))
    outline_box(dr, (90, y0, 1190, y0 + h))
    for v, lab in STOPS:
        x = x_of_value(v)
        dr.line((x, y0 - 14, x, y0 + h + 14), fill=FG, width=3)
        label(im, x, y0 + h + 44, lab, 1.0, 20)
    if ceiling:
        x = x_of_value(1.0)
        dr.line((x, y0 - 46, x, y0 + h + 14), fill=RED, width=5)
        label(im, x, y0 - 72, "SDR Ceiling — 1", 1.0, 21, col=RED)
    if kept:
        xm = (x_of_value(1.0) + 1190) / 2
        stamp(im, xm, y0 + h // 2, "Kept — Still in the Data", 1.0, GOLD)

# ==================================================================
# BEAT 1 — The Render Was Always HDR
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        draw_ladder(im, dr, ceiling=False)
        text_a(im, (W / 2, 150), "Scene Values — Past One", FB(40), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 596), "The Views Were a Compression — Not the Data",
               FB(26), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        draw_ladder(im, dr, ceiling=True)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "The Render Underneath Was Never SDR",
               FB(30), FG, 1.0, anchor="mm")
    elif t < a[3]:
        draw_ladder(im, dr, ceiling=True)
        text_a(im, (W / 2, 150), "One Is a Reference Point — Not a Ceiling",
               FB(34), FG, hdr_gate(t), anchor="mm")
    elif t < a[4]:
        draw_ladder(im, dr, ceiling=True)
        text_a(im, (W / 2, 596), "All Stored — All Real", FB(28), FG, 1.0, anchor="mm")
    elif t < a[5]:
        paste(im, ladder_array(), (90, 170, 1190, 300)); outline_box(dr, (90, 170, 1190, 300))
        label(im, 640, 140, "The Scene — Full Range", 1.0, 22)
        paste(im, sdr_array(), (90, 400, 1190, 530)); outline_box(dr, (90, 400, 1190, 530))
        x = x_of_value(1.0)
        dr.line((x, 386, x, 544), fill=RED, width=5)
        label(im, 640, 570, "The SDR View — Compressed for Your Eyes Only", 1.0, 22)
    else:
        draw_ladder(im, dr, ceiling=True, kept=True)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Above the Line — Still There, Exactly as Rendered",
               FB(28), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — Headroom You Can Spend
# ==================================================================
def _value_chip(im, dr, box, value, cap, alpha=1.0, clipped=False):
    g = min(math.log10(max(value, 1.0)) / 3.0, 1.0) if not clipped else 1.0
    sw = np.zeros((box[3] - box[1], box[2] - box[0], 3), np.float32)
    sw[:] = (0.25 + 0.75 * g,) * 3
    paste(im, sw, box)
    outline_box(dr, box, edge=RED if clipped else EDGE)
    label(im, (box[0] + box[2]) / 2, (box[1] + box[3]) / 2, cap, alpha, 24)

def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        full_plate(im, B)
        text_a(im, (W / 2, 300), "Headroom Is Working Room", FB(46), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        # float addition, computed: 6 + 7 = 13, past 1, cleanly
        _value_chip(im, dr, (110, 230, 400, 400), 6.0, "Lamp — 6")
        _value_chip(im, dr, (490, 230, 780, 400), 7.0, "Lamp — 7")
        _value_chip(im, dr, (870, 230, 1160, 400), 13.0, "Sum — 13")
        text_a(im, (445, 315), "+", FB(44), FG, 1.0, anchor="mm")
        text_a(im, (825, 315), "=", FB(44), FG, 1.0, anchor="mm")
        label(im, 640, 480, "In Float, Values Past One Add", 1.0, 24, col=GREEN)
    elif t < a[3]:
        # the same addition after clipping to 1, computed: both
        # inputs collapse to 1 and the sum carries nothing extra
        _value_chip(im, dr, (110, 230, 400, 400), 1.0, "Clipped — 1", clipped=True)
        _value_chip(im, dr, (490, 230, 780, 400), 1.0, "Clipped — 1", clipped=True)
        _value_chip(im, dr, (870, 230, 1160, 400), 1.0, "Flat White — 1", clipped=True)
        text_a(im, (445, 315), "+", FB(44), FG, 1.0, anchor="mm")
        text_a(im, (825, 315), "=", FB(44), FG, 1.0, anchor="mm")
        label(im, 640, 480, "Clipped First — the Detail Between Them Is Gone", 1.0, 23, col=RED)
    elif t < a[4]:
        for i, lab in enumerate(["Compositing", "Glare", "Exposure"]):
            x0 = 110 + i * 370
            _chip(im, dr, (x0, 240, x0 + 320, 380), lab, "float keeps the range", 1.0)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Work in Float — the Scene Can Still Be Re-Lit",
               FB(28), FG, 1.0, anchor="mm")
    elif t < a[5]:
        # False Color: the ladder through the computed band mapping
        paste(im, fc_array(), (90, 230, 1190, 420)); outline_box(dr, (90, 230, 1190, 420))
        for u, lab in [(0.02, "Black"), (0.22, "Blue"), (0.42, "Cyan"), (0.58, "Green"),
                       (0.76, "Yellow"), (0.90, "Red"), (0.99, "White")]:
            label(im, 90 + u * 1100, 462, lab, 1.0, 18)
        text_a(im, (W / 2, 150), "False Color — Scene Intensity as a Heat Map",
               FB(32), FG, hdr_gate(t), anchor="mm")
        label(im, 640, 530, "Dark End to Bright End — Where the Range Sits", 1.0, 21)
    else:
        paste(im, fc_array(), (90, 230, 1190, 420)); outline_box(dr, (90, 230, 1190, 420))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Not a Look — a Meter", FB(30), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — New Displays, New Views
# ==================================================================
DEVICES = [("sRGB", False), ("Display P3", False), ("Rec. 2100 PQ", True), ("Rec. 2100 HLG", True)]
VIEWS = ["AgX", "ACES 1.3", "ACES 2.0"]

def _menu_chip(im, dr, box, title, alpha, hdr=False):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha),
              edge=mix(BG, GOLD if hdr else EDGE, alpha), width=3 if hdr else 2)
    cx = (box[0] + box[2]) / 2; cy = (box[1] + box[3]) / 2
    text_a(im, (cx, cy), title, _fit_font(True, 26, title, (box[2] - box[0]) - 20),
           GOLD if hdr else FG, alpha, anchor="mm")

def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        paste(im, sdr_array(), (190, 250, 1090, 420)); outline_box(dr, (190, 250, 1090, 420))
        text_a(im, (W / 2, 180), "Nowhere to Go", FB(40), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 490), "every screen showed the compressed view",
               FR(25), MUT, 1.0, anchor="mm")
    elif t < a[2]:
        label(im, 640, 130, "Display Device — Current Blender", 1.0, 26)
        for i, (name, hdr) in enumerate(DEVICES):
            x0 = 70 + i * 295
            _menu_chip(im, dr, (x0, 220, x0 + 265, 320), name, 1.0, hdr)
        label(im, 640, 400, "HDR Devices Listed Alongside the Familiar Ones", 1.0, 21, col=GOLD)
        paste(im, ladder_array(), (190, 460, 1090, 560)); outline_box(dr, (190, 460, 1090, 560))
    elif t < a[3]:
        for i, (name, hdr) in enumerate(DEVICES):
            x0 = 70 + i * 295
            _menu_chip(im, dr, (x0, 170, x0 + 265, 270), name, 1.0, hdr)
        # HDR chips extend the visible range of the same ladder:
        # SDR strip compresses past 1; the PQ strip keeps climbing
        paste(im, sdr_array(), (90, 330, 620, 440)); outline_box(dr, (90, 330, 620, 440))
        label(im, 355, 478, "sRGB View — Compressed", 1.0, 19)
        paste(im, ladder_array(), (660, 330, 1190, 440)); outline_box(dr, (660, 330, 1190, 440))
        label(im, 925, 478, "Rec. 2100 PQ View — Range Kept", 1.0, 19, col=GOLD)
    elif t < a[4]:
        paste(im, ladder_array(), (190, 230, 1090, 430)); outline_box(dr, (190, 230, 1090, 430))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "A View Computed for a Screen That Can Spend It",
               FB(28), FG, 1.0, anchor="mm")
    elif t < a[5]:
        label(im, 640, 150, "View — Current Manuals", 1.0, 26)
        for i, name in enumerate(VIEWS):
            x0 = 130 + i * 350
            _menu_chip(im, dr, (x0, 240, x0 + 310, 350), name, 1.0, i > 0)
        label(im, 640, 430, "AgX — and ACES Views Beside It", 1.0, 21)
    else:
        label(im, 640, 150, "Working Space — Wider Options", 1.0, 26)
        for i, (name, wide) in enumerate([("Linear Rec. 709", False), ("Linear Rec. 2020", True), ("ACEScg", True)]):
            x0 = 90 + i * 370
            _menu_chip(im, dr, (x0, 240, x0 + 330, 350), name, 1.0, wide)
        label(im, 640, 430, "The Scene Itself — Aimed Wider", 1.0, 21, col=GOLD)
    return im

# ==================================================================
# BEAT 4 — Out the Door in EXR
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _chip(im, dr, (140, 230, 560, 400), "OpenEXR", "scene-linear float", 1.0, GOLD)
        _chip(im, dr, (720, 230, 1140, 400), "PNG", "the view, baked", 1.0)
        text_a(im, (W / 2, 160), "The Right Container", FB(38), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        _chip(im, dr, (240, 180, 1040, 330), "OpenEXR", "always stored scene-linear — no view baked in", 1.0, GOLD)
        vals = ["0.04", "0.4", "1.0", "10", "1000"]
        for i, v in enumerate(vals):
            x = 190 + i * 225
            stamp(im, x, 440, v, 1.0, GOLD if i >= 3 else None)
        label(im, 640, 530, "The Scene's Numbers — Past One Included", 1.0, 22)
    elif t < a[3]:
        # PNG chip: the baked SDR view of the same ladder
        paste(im, sdr_array(), (340, 210, 940, 380)); outline_box(dr, (340, 210, 940, 380))
        stamp(im, 640, 440, "PNG", 1.0)
        label(im, 640, 520, "The View Applied — the Range Compressed", 1.0, 22)
        label(im, 640, 560, "Finished for One Ordinary Screen", 1.0, 20, col=MUT)
    elif t < a[4]:
        # the EXR chip travels to the grading suite
        u = ease_out((t - a[3]) / max(a[4] - a[3], 0.1))
        x0 = int(90 + u * 430)
        _chip(im, dr, (x0, 250, x0 + 300, 390), "OpenEXR", "0.4 · 1 · 10 · 1000", 1.0, GOLD)
        arrow(dr, (420, 320), (830, 320), fill=MUT)
        _chip(im, dr, (860, 210, 1210, 430), "DaVinci Resolve", "grading suite — HDR finish", 1.0, CYAN)
        label(im, 640, 510, "The Scene Arrives Intact", 1.0, 23)
    elif t < a[5]:
        _chip(im, dr, (90, 250, 390, 390), "Blender Render", "scene-linear", 1.0)
        arrow(dr, (400, 320), (840, 320))
        _chip(im, dr, (860, 210, 1210, 430), "DaVinci Resolve", "grading suite — HDR finish", 1.0, CYAN)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Renderer to Grader — Never Squeezed",
               FB(29), FG, 1.0, anchor="mm")
    else:
        full_plate(im, B)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Next: What is SDR in Unreal Engine?",
               FB(29), FG, 1.0, anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("BLENDER HDR CLIPS DONE")
