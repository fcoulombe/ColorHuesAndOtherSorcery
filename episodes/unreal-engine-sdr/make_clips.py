"""Animated clips for the SDR in Unreal Engine episode — What is
SDR in Unreal Engine? (1280x720).

Created Dec 30, 2026, with the episode (Ep166, Color in Software
appendix). Four beats rendered at FULL segment length (no looping
in the build), 30 fps true unique frames, timed from the ASR
sentence anchors in timings.json.

The demos are computed, not drawn: a synthetic linear HDR scene
(the backdrop plate linearized and gained, plus a computed bright
window glow, so values run well past 1.0) is passed through the
old plain curve and the filmic curve side by side (beat 1), held
unclipped in float on a value ladder with the post-process grade
chips arranged around the curve at the presentation edge (beat
2), re-interpreted under two schematic working-space outlines —
linear sRGB and ACEScg AP1 (beat 3), and presented three ways for
SDR — dim room, bright room, broadcast-style — from the same
float data, the scene itself unchanged (beat 4).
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


TAIL_PAD = {1: 0.33, 2: 0.13, 3: 0.18}  # placeholder; mirrors panels.TAIL_PAD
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
# SCENE: a synthetic linear HDR scene built from the backdrop
# plate — the plate linearized and gained, plus a computed bright
# window glow — so values run well past 1.0 and the two tone
# curves have something real to disagree about.
# ==================================================================
def _load_backdrop():
    im = Image.open(os.path.join(HERE, "plates", "backdrop.png")).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255.0

B = _load_backdrop()

def _make_scene():
    lin = (B ** np.float32(2.2)) * np.float32(1.6)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d2 = ((xx - 900.0) / 300.0) ** 2 + ((yy - 170.0) / 170.0) ** 2
    glow = np.exp(-d2) * np.float32(10.0)
    warm = np.array([1.0, 0.90, 0.72], dtype=np.float32)
    return lin + glow[..., None] * warm[None, None, :]

SCENE = _make_scene()

def plain_curve(x):
    """The old plain curve: gain, then a hard clip at 1.0."""
    return np.clip(x, 0, 1)

def filmic(x):
    """The filmic curve: the standard ACES fitted approximation —
    highlights roll off toward 1.0 instead of clipping."""
    x = np.maximum(x, 0)
    return np.clip(x * (2.51 * x + 0.03) / (x * (2.43 * x + 0.59) + 0.14), 0, 1)


def gamma(x, p):
    """Plain power curve: the display conversion a color texture
    carries (sRGB in, converted to linear for the renderer)."""
    return np.clip(np.maximum(x, 0) ** p, 0, 1)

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

def _curve_plot(dr, box, fn, col, xmax=3.0):
    """Plot a tone curve, computed point by point, inside `box`."""
    x0, y0, x1, y1 = box
    dr.rounded_rectangle(box, 10, fill=PANEL, outline=EDGE, width=2)
    dr.line((x0 + 14, y1 - 14, x1 - 10, y1 - 14), fill=MUT, width=2)
    dr.line((x0 + 14, y1 - 14, x0 + 14, y0 + 10), fill=MUT, width=2)
    xs = np.linspace(0, xmax, 90, dtype=np.float32)
    ys = fn(xs)
    pts = [(x0 + 14 + (x1 - x0 - 24) * float(x / xmax),
            y1 - 14 - (y1 - y0 - 24) * float(min(float(y), 1.0))) for x, y in zip(xs, ys)]
    dr.line(pts, fill=col, width=4)

def _container(dr, box, alpha=1.0):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))

# ==================================================================
# BEAT 1 — The Day Games Put On a Film Curve
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        full_plate(im, B)
        g = hdr_gate(t)
        text_a(im, (W / 2, 290), "February 2017", FB(64), FG, g, anchor="mm")
        text_a(im, (W / 2, 358), "Unreal Engine 4.15", FR(28), MUT, g, anchor="mm")
    elif t < a[2]:
        # one game frame, two curves: the same computed HDR scene
        # through the old plain curve (clipped) and the filmic
        # curve (rolled off), curve plots beside each result
        paste(im, plain_curve(SCENE * np.float32(0.55)), (60, 170, 500, 420))
        outline_box(dr, (60, 170, 500, 420))
        paste(im, filmic(SCENE * np.float32(0.55)), (780, 170, 1220, 420))
        outline_box(dr, (780, 170, 1220, 420))
        _curve_plot(dr, (530, 190, 750, 330), plain_curve, RED)
        _curve_plot(dr, (530, 350, 750, 490), filmic, GREEN)
        label(im, 280, 458, "The Old Plain Curve — Highlights Clip", 1.0, 19, col=RED)
        label(im, 1000, 458, "The Filmic Curve — Highlights Roll Off", 1.0, 19, col=GREEN)
        text_a(im, (640, 120), "One Default, Switched On for Every Project",
               FB(28), FG, hdr_gate(t), anchor="mm")
    elif t < a[3]:
        # the release-notes path: look modification, reference
        # rendering, output stage — with the HDR routes prepared
        stages = [("Look Modification", "LMT"), ("Reference Rendering", "Scene"),
                  ("Output Stage", "Display")]
        for i, (lab, sub) in enumerate(stages):
            x0 = 70 + i * 400
            _chip(im, dr, (x0, 230, x0 + 330, 350), lab, sub, 1.0,
                  GOLD if i == 1 else FG)
            if i < 2:
                arrow(dr, (x0 + 340, 290), (x0 + 388, 290))
        text_a(im, (W / 2, 170), "The Aces Pipeline, Running in Real Time",
               FB(28), FG, hdr_gate(t), anchor="mm")
        _chip(im, dr, (240, 420, 560, 510), "HDR Route", "1000 Nits", 1.0, CYAN)
        _chip(im, dr, (720, 420, 1040, 510), "HDR Route", "2000 Nits", 1.0, CYAN)
    elif t < a[4]:
        full_plate(im, filmic(SCENE * np.float32(0.55)))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Shot, Not Computed — the Film Industry's Rendering",
               FB(27), FG, 1.0, anchor="mm")
    else:
        full_plate(im, B)
        stamp(im, 640, 300, "One Console Setting — the Old Behavior", 1.0, GOLD)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Almost Nobody Switched Back",
               FB(30), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — The Render Is Not the Picture
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _container(dr, (240, 170, 1040, 520))
        paste(im, SCENE / np.float32(4.0), (440, 215, 840, 415))
        outline_box(dr, (440, 215, 840, 415))
        text_a(im, (W / 2, 465), "Linear HDR — the Tone Mapper Is a View",
               FB(26), FG, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        # the unclipped scene: a value ladder in float — interior
        # lamp, street sun, emissive sign — bar lengths computed
        # on a log2 scale; the 1.0 line is crossed, not a ceiling
        items = [("Interior Lamp", 0.35, GOLD), ("Street Sun", 6.0, CYAN),
                 ("Emissive Sign", 24.0, RED)]
        x_base, x_top = 300, 1120
        x_one = x_base + (x_top - x_base) * (math.log2(1.0 / 0.1) / math.log2(32.0 / 0.1))
        dr.line((x_one, 150, x_one, 520), fill=FG, width=3)
        label(im, x_one, 128, "1.0", 1.0, 20)
        for i, (lab, v, col) in enumerate(items):
            y0 = 190 + i * 120
            frac = math.log2(v / 0.1) / math.log2(32.0 / 0.1)
            x1 = x_base + (x_top - x_base) * frac
            sw = np.zeros((54, max(int(x1 - x_base), 4), 3), np.float32)
            sw[:] = tuple(c / 255.0 for c in col)
            paste(im, sw, (x_base, y0, int(x1), y0 + 54))
            outline_box(dr, (x_base, y0, int(x1), y0 + 54))
            label(im, x_base - 18, y0 + 27, lab, 1.0, 20, anchor="rm")
            label(im, int(x1) + 16, y0 + 27, f"{v:g}", 1.0, 20, col=col, anchor="lm")
        text_a(im, (W / 2, 580), "Held in Float — Nothing Is Clipped by the Renderer",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        # the curve sits at the presentation edge only; the
        # post-process chips are arranged AROUND it, outside the
        # scene box
        _container(dr, (70, 200, 560, 500))
        paste(im, SCENE / np.float32(4.0), (110, 240, 520, 460))
        outline_box(dr, (110, 240, 520, 460))
        label(im, 315, 540, "The Scene — Linear, Unclipped", 1.0, 19)
        _curve_plot(dr, (700, 260, 1010, 470), filmic, GREEN)
        label(im, 855, 510, "The Filmic Curve — at the Edge", 1.0, 19, col=GREEN)
        arrow(dr, (575, 350), (685, 350))
        for (lab, box) in [("Exposure", (660, 130, 850, 200)),
                           ("White Balance", (880, 130, 1090, 200)),
                           ("Lift", (700, 520, 860, 590)),
                           ("Gain", (880, 520, 1040, 590))]:
            _chip(im, dr, box, lab, None, 1.0, GOLD)
        text_a(im, (1120, 350), "Presented Frame", FB(22), FG, 1.0, anchor="mm")
        arrow(dr, (1025, 350), (1090, 350))
    elif t < a[4]:
        # exposure behaves like exposure: the same scene at one
        # stop apart, computed through the filmic curve
        paste(im, filmic(SCENE * np.float32(0.35)), (70, 200, 600, 480))
        outline_box(dr, (70, 200, 600, 480))
        paste(im, filmic(SCENE * np.float32(0.70)), (680, 200, 1210, 480))
        outline_box(dr, (680, 200, 1210, 480))
        label(im, 335, 522, "Exposure as Set", 1.0, 20)
        label(im, 945, 522, "One Stop Open — Twice the Light", 1.0, 20, col=GOLD)
    else:
        # textures in, data left alone
        paste(im, gamma(B, 1 / 2.2), (90, 210, 520, 450))
        outline_box(dr, (90, 210, 520, 450))
        label(im, 305, 490, "Color Texture — sRGB In, Converted to Linear", 1.0, 18)
        yy, xx = np.mgrid[0:240, 0:430].astype(np.float32)
        nrm = np.stack([xx / 430, yy / 240, np.full_like(xx, 0.85)], axis=-1)
        paste(im, nrm, (760, 210, 1190, 450))
        outline_box(dr, (760, 210, 1190, 450))
        stamp(im, 975, 490, "Data Texture — Left Alone", 1.0, CYAN)
    return im

# ==================================================================
# BEAT 3 — Choosing the Working Space
# ==================================================================
_M_ACES = np.array([[0.62, 0.30, 0.08], [0.10, 0.78, 0.12],
                    [0.05, 0.18, 0.77]], dtype=np.float32)

def _reinterpret(arr, matrix):
    """The same texture numbers re-interpreted under another
    space: a computed 3x3 matrix on the linearized plate."""
    lin = np.clip(arr, 0, 1) ** np.float32(2.2)
    out = lin @ matrix.T
    return np.clip(out, 0, 1) ** np.float32(1 / 2.2)

def _space_diagram(dr, cx, cy, sc, which):
    locus = [(0.05, 0.85), (0.30, 0.95), (0.55, 0.80), (0.72, 0.45),
             (0.68, 0.18), (0.45, 0.06), (0.20, 0.10), (0.08, 0.40)]
    pts = [(cx + (x - 0.4) * sc * 1.6, cy - (y - 0.5) * sc * 1.6) for x, y in locus]
    dr.polygon(pts, outline=MUT, width=2)
    small = [(cx - 70, cy + 62), (cx + 30, cy - 70), (cx + 86, cy + 62)]
    wide = [(cx - 165, cy + 118), (cx + 22, cy - 165), (cx + 180, cy + 118)]
    dr.polygon(wide, outline=CYAN if which == "aces" else EDGE,
               width=4 if which == "aces" else 2)
    dr.polygon(small, outline=GOLD if which == "srgb" else EDGE,
               width=4 if which == "srgb" else 2)

def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    panel = (190, 130, 1090, 560)
    if t < a[1]:
        _container(dr, panel)
        text_a(im, (640, 185), "Project Settings — Working Color Space",
               FB(27), FG, hdr_gate(t), anchor="mm")
        _chip(im, dr, (260, 250, 1020, 340), "Linear sRGB", "the default", 1.0, GOLD)
        _chip(im, dr, (260, 380, 1020, 470), "ACEScg", "the wider option", 1.0, CYAN)
    elif t < a[2]:
        _container(dr, panel)
        _space_diagram(dr, 420, 330, 190, "srgb")
        label(im, 420, 520, "Linear sRGB — Rec. 709 Primaries, No Encoding", 1.0, 18, col=GOLD)
        for i in range(3):
            x0 = 700 + i * 120
            paste(im, B, (x0, 250, x0 + 100, 340))
            outline_box(dr, (x0, 250, x0 + 100, 340))
        label(im, 880, 390, "Textures as Authored", 1.0, 18)
        text_a(im, (880, 470), "authored and finished inside the engine",
               FR(21), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        _container(dr, panel)
        _space_diagram(dr, 420, 330, 190, "aces")
        label(im, 420, 520, "ACEScg — AP1 Primaries (Schematic)", 1.0, 18, col=CYAN)
        for i in range(3):
            x0 = 700 + i * 120
            paste(im, _reinterpret(B, _M_ACES), (x0, 250, x0 + 100, 340))
            outline_box(dr, (x0, 250, x0 + 100, 340))
        label(im, 880, 390, "The Same Textures, Re-Interpreted", 1.0, 18)
        text_a(im, (880, 470), "one space shared with the film pipeline",
               FR(21), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        _container(dr, (240, 200, 1040, 500))
        text_a(im, (640, 300), "One Shared Configuration", FB(34), FG, 1.0, anchor="mm")
        text_a(im, (640, 365), "to carry the agreement between tools", FR(25), MUT, 1.0, anchor="mm")
        text_a(im, (640, 440), "OpenColorIO — at This Appendix's End", FB(24), CYAN, 1.0, anchor="mm")
    else:
        _container(dr, panel)
        _chip(im, dr, (260, 200, 1020, 290), "Working Color Space", "one dialog line", 1.0, GOLD)
        # the lock motif: shackle arc over a lock body
        dr.arc((565, 300, 715, 450), start=180, end=360, fill=FG, width=10)
        dr.rounded_rectangle((540, 375, 740, 520), 18, outline=FG, width=8)
        dr.ellipse((618, 420, 662, 464), fill=FG)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Choose Before the First Texture — Then Leave It Alone",
               FB(27), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — SDR Is a Presentation
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        full_plate(im, filmic(SCENE * np.float32(0.55)))
        g = hdr_gate(t)
        text_a(im, (W / 2, 290), "SDR Is a Presentation", FB(52), FG, g, anchor="mm")
        text_a(im, (W / 2, 352), "an ordinary screen, at the end of the path",
               FR(26), MUT, g, anchor="mm")
    elif t < a[2]:
        # one scene, three SDR presentations, all computed from
        # the same float data with different exposure / view
        # settings
        views = [("Dim Room", filmic(SCENE * np.float32(0.38)) * np.array([1.04, 0.98, 0.88], np.float32)),
                 ("Bright Room", filmic(SCENE * np.float32(0.75))),
                 ("Broadcast-Style", filmic(SCENE * np.float32(0.55)) * np.float32(0.92)
                  + np.float32(0.04))]
        for i, (lab, arr) in enumerate(views):
            x0 = 50 + i * 410
            paste(im, arr, (x0, 200, x0 + 370, 460))
            outline_box(dr, (x0, 200, x0 + 370, 460))
            label(im, x0 + 185, 500, lab, 1.0, 20)
        text_a(im, (W / 2, 140), "The Same Unclipped Scene — Tuned per Room",
               FB(27), FG, hdr_gate(t), anchor="mm")
        for (lab, box) in [("Exposure", (120, 545, 290, 605)),
                           ("White Balance", (360, 545, 580, 605)),
                           ("Lift", (650, 545, 790, 605)),
                           ("Gain", (860, 545, 1000, 605))]:
            _chip(im, dr, box, lab, None, 1.0, GOLD)
    elif t < a[3]:
        _container(dr, (330, 190, 950, 470))
        paste(im, SCENE / np.float32(4.0), (490, 225, 790, 385))
        outline_box(dr, (490, 225, 790, 385))
        stamp(im, 640, 430, "Scene File — Unchanged", 1.0, GREEN)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Nothing in the Scene Changes",
               FB(30), FG, 1.0, anchor="mm")
    elif t < a[4]:
        _container(dr, (90, 230, 430, 450))
        label(im, 260, 340, "The World — Linear, Unclipped", 1.0, 19)
        for i, lab in enumerate(["This Screen", "The Next Screen"]):
            y0 = 210 + i * 170
            _chip(im, dr, (700, y0, 1120, y0 + 110), lab, "its own rendering", 1.0, CYAN)
            arrow(dr, (445, 340), (685, y0 + 55))
    elif t < a[5]:
        _container(dr, (240, 190, 1040, 500))
        text_a(im, (640, 280), "The 4.15 Notes, 2017", FB(34), FG, hdr_gate(t), anchor="mm")
        text_a(im, (640, 345), "the filmic path was built with exits", FR(25), MUT, 1.0, anchor="mm")
        _chip(im, dr, (300, 390, 600, 470), "HDR Route", "1000 Nits", 1.0, CYAN)
        _chip(im, dr, (680, 390, 980, 470), "HDR Route", "2000 Nits", 1.0, CYAN)
    else:
        full_plate(im, B)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Next: What is HDR in Unreal Engine?",
               FB(30), FG, 1.0, anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("UNREAL ENGINE SDR CLIPS DONE")
