"""Animated clips for the Working Color Space episode — What is a
Working Color Space? (1280x720).

Created Dec 30, 2026, with the episode (Ep159, Color in Software
appendix opener). Four beats rendered at FULL segment length (no
looping in the build), 30 fps true unique frames, timed from the
ASR sentence anchors in timings.json.

The demos are computed, not drawn: one photographic plate
(plates/backdrop.png) is passed through computed per-tool tints
and gamma interpretations (beat 1), landed inside a schematic
working-space container whose value ladder doubles exactly
(beat 2), converted at a door by a real power-curve input
transform while data chips pass through bit-identical (beat 3),
and rendered from the same source numbers through three
different computed display transforms — television, phone and
projector (beat 4).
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


TAIL_PAD = {1: 0.33, 2: 0.1, 3: 0.48}  # placeholder; mirrors panels.TAIL_PAD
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
# BEAT 1 — One Shot, Five Tools
# ==================================================================
STAGES = ["Filmed", "Painted", "Graded", "Composited", "Delivered"]
GAINS = [(1.16, 0.90, 0.80), (0.85, 1.06, 1.16), (1.02, 0.84, 1.20),
         (0.90, 1.16, 0.92), (1.20, 1.10, 0.84)]

def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        full_plate(im, B)
        g = hdr_gate(t)
        text_a(im, (W / 2, 300), "One Shot", FB(64), FG, g, anchor="mm")
        text_a(im, (W / 2, 368), "a single shot in a modern production",
               FR(27), MUT, g, anchor="mm")
    elif t < a[2]:
        # five stages, five computed private tints of the same plate
        u = ease_out((t - a[1]) / 0.8)
        for i, (lab, gn) in enumerate(zip(STAGES, GAINS)):
            x0 = 52 + i * 240
            paste(im, tint(B, gn), (x0, 210, x0 + 216, 420))
            outline_box(dr, (x0, 210, x0 + 216, 420))
            label(im, x0 + 108, 452, lab, u, 20)
        text_a(im, (W / 2, 545), "the same shot, crossing five tools",
               FR(25), MUT, u, anchor="mm")
    elif t < a[3]:
        # same numbers, different meanings: one RGB triplet read
        # through three different computed gamma interpretations
        trip = np.array([0.62, 0.31, 0.18], dtype=np.float32)
        for i, exp in enumerate((1.0, 1 / 2.2, 2.2)):
            sw = np.zeros((150, 300, 3), np.float32); sw[:] = gamma(trip, exp)
            x0 = 110 + i * 380
            paste(im, sw, (x0, 220, x0 + 300, 370))
            outline_box(dr, (x0, 220, x0 + 300, 370))
            label(im, x0 + 150, 410, f"Read as Power {exp:.2f}" if i else "The Numbers Themselves", 1.0, 19)
        text_a(im, (W / 2, 520), "same numbers — different ideas of what they mean",
               FR(25), MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 560), "0.62 · 0.31 · 0.18", FB(24), FG, 1.0, anchor="mm")
    elif t < a[4]:
        paste(im, B, (70, 190, 600, 488))
        paste(im, gamma(tint(B, (1.18, 0.88, 0.78)), 1.35), (680, 190, 1210, 488))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 190, 600, 488)); outline_box(dr, (680, 190, 1210, 488))
        label(im, 335, 524, "The Shot as Sent", 1.0)
        label(im, 945, 524, "The Shot as Opened Next Door", 1.0, 19)
    elif t < a[5]:
        full_plate(im, gamma(tint(B, (1.18, 0.88, 0.78)), 1.35))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "No Shared Agreement — the Colors Drift",
               FB(30), FG, 1.0, anchor="mm")
    else:
        u = ease((t - a[5]) / 1.2)
        full_plate(im, B)
        _paste_band(im, u)
        text_a(im, (W / 2, 596), "One Declared Space — Agreed Before Work Starts",
               FB(29), FG, u, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — One Space to Work In
# ==================================================================
def _container(dr, box, alpha=1.0):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))

def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _container(dr, (240, 170, 1040, 520))
        text_a(im, (W / 2, 320), "The Working Color Space", FB(42), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 380), "one declared space", FR(26), MUT, hdr_gate(t), anchor="mm")
    elif t < a[2]:
        _container(dr, (140, 150, 1140, 540))
        # the math, computed: two light swatches add to a third
        c1 = np.array([0.42, 0.20, 0.06], np.float32)
        c2 = np.array([0.10, 0.28, 0.30], np.float32)
        for i, c in enumerate((c1, c2, np.clip(c1 + c2, 0, 1))):
            sw = np.zeros((140, 220, 3), np.float32); sw[:] = c
            x0 = 230 + i * 330
            paste(im, sw, (x0, 230, x0 + 220, 370))
            outline_box(dr, (x0, 230, x0 + 220, 370))
        text_a(im, (395, 300), "+", FB(44), FG, 1.0, anchor="mm")
        text_a(im, (725, 300), "=", FB(44), FG, 1.0, anchor="mm")
        label(im, 340, 410, "Light One", 1.0, 19); label(im, 670, 410, "Light Two", 1.0, 19)
        label(im, 1000, 410, "Added, Blended, Graded", 1.0, 18)
        text_a(im, (W / 2, 490), "the one space where the math happens",
               FR(25), MUT, 1.0, anchor="mm")
    elif t < a[3]:
        # linear ladder: values doubling cleanly, step heights
        # computed on a log2 scale so each doubling is one step
        vals = [0.25, 0.5, 1.0, 2.0, 4.0]
        for i, v in enumerate(vals):
            step = int(round(math.log2(v / 0.25)))  # 0..4, computed
            x0 = 190 + i * 190; y1 = 540; y0 = y1 - 70 - step * 78
            sw = np.zeros((max(y1 - y0, 4), 130, 3), np.float32)
            sw[:] = (min(v / 4.0, 1.0),) * 3
            paste(im, sw, (x0, y0, x0 + 130, y1))
            outline_box(dr, (x0, y0, x0 + 130, y1))
            label(im, x0 + 65, y1 + 34, f"{v:g}", 1.0, 22)
        text_a(im, (W / 2, 150), "Linear: Doubling the Light Doubles the Numbers",
               FB(30), FG, hdr_gate(t), anchor="mm")
    elif t < a[4]:
        # schematic space diagram: a chromaticity-style locus with
        # a small screen triangle inside a wide working triangle
        cx, cy, sc = 640, 380, 300
        locus = [(0.05, 0.85), (0.30, 0.95), (0.55, 0.80), (0.72, 0.45),
                 (0.68, 0.18), (0.45, 0.06), (0.20, 0.10), (0.08, 0.40)]
        pts = [(cx + (x - 0.4) * sc * 1.6, cy - (y - 0.5) * sc * 1.6) for x, y in locus]
        dr.polygon(pts, outline=FG, width=3)
        small = [(cx - 90, cy + 80), (cx + 40, cy - 90), (cx + 110, cy + 80)]
        wide = [(cx - 210, cy + 150), (cx + 30, cy - 210), (cx + 230, cy + 150)]
        dr.polygon(wide, outline=CYAN, width=4)
        dr.polygon(small, outline=GOLD, width=3)
        label(im, cx, cy + 235, "Wide: Room for Cameras and Renderers", 1.0, 21)
        label(im, cx + 300, cy - 150, "A Smaller Screen", 1.0, 18, col=GOLD)
        label(im, cx - 300, cy - 190, "The Working Space", 1.0, 18, col=CYAN)
    elif t < a[5]:
        _container(dr, (240, 170, 1040, 520))
        dr.rectangle((240, 470, 1040, 520), fill=EDGE)
        text_a(im, (W / 2, 300), "Chosen Once", FB(44), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 360), "for the whole production", FR(26), MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 495), "The Foundation", FB(22), FG, 1.0, anchor="mm")
    elif t < a[6]:
        _container(dr, (120, 190, 600, 500))
        _container(dr, (680, 190, 1160, 500))
        label(im, 360, 540, "Results Built on the Old Choice", 1.0, 18)
        label(im, 920, 540, "The New Choice", 1.0, 18)
        arrow(dr, (610, 345), (670, 345))
        text_a(im, (W / 2, 596 - 0), "", FB(1), FG, 0.0, anchor="mm")
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Change It Midway — Everything Must Be Understood Again",
               FB(26), FG, 1.0, anchor="mm")
    else:
        _container(dr, (240, 170, 1040, 520))
        sw = np.zeros((120, 260, 3), np.float32); sw[:] = (0.95, 0.55, 0.18)
        paste(im, sw, (510, 220, 770, 340))
        outline_box(dr, (510, 220, 770, 340))
        text_a(im, (W / 2, 300 - 190), "", FB(1), FG, 0.0, anchor="mm")
        label(im, 640, 390, "Aces", 1.0, 30)
        text_a(im, (W / 2, 445), "a worked example: the working space declared up front",
               FR(24), MUT, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — Everything Converts at the Door
# ==================================================================
def _normal_map(pw, ph):
    yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float32)
    nx = xx / pw; ny = yy / ph
    out = np.stack([nx, ny, np.full_like(nx, 0.85)], axis=-1)
    return out.astype(np.float32)

def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    door = (590, 130, 690, 560)
    if t < a[1]:
        dr.rectangle(door, outline=FG, width=5)
        text_a(im, (640, 105), "The Door", FB(30), FG, hdr_gate(t), anchor="mm")
        _container(dr, (730, 190, 1180, 500))
        label(im, 955, 345, "The Working Space", hdr_gate(t), 22)
        paste(im, B, (110, 250, 430, 440)); outline_box(dr, (110, 250, 430, 440))
        label(im, 270, 480, "Arriving Assets", hdr_gate(t), 20)
    elif t < a[3]:
        dr.rectangle(door, outline=FG, width=5)
        assets = [("Camera File", B), ("Texture", gamma(B, 0.6)), ("Rendered Image", tint(B, (1.05, 1.0, 0.92)))]
        conv = gamma(B, 1 / 2.2)  # the input transform, computed
        for i, (lab, arr) in enumerate(assets):
            y0 = 130 + i * 170
            paste(im, arr, (90, y0, 330, y0 + 130)); outline_box(dr, (90, y0, 330, y0 + 130))
            label(im, 210, y0 + 152, lab, 1.0, 18)
            paste(im, conv, (950, y0, 1190, y0 + 130)); outline_box(dr, (950, y0, 1190, y0 + 130))
            stamp(im, 1070, y0 + 152, "Converted", 1.0, GREEN)
            arrow(dr, (350, y0 + 65), (570, y0 + 65))
            arrow(dr, (710, y0 + 65), (930, y0 + 65))
        text_a(im, (640, 300), "Input Transform", FB(24), FG, 1.0, anchor="mm")
        if t >= a[2]:
            text_a(im, (640, 345), "declared, not guessed — the meaning is named",
                   FR(21), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        text_a(im, (W / 2, 300), "But Not Everything Is Color", FB(44), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 365), "some of what arrives describes surfaces, not light",
               FR(25), MUT, hdr_gate(t), anchor="mm")
    else:
        dr.rectangle(door, outline=FG, width=5)
        # data chips: computed mask, normal map, roughness gradient
        yy, xx = np.mgrid[0:150, 0:240]
        mask = (((xx // 30) + (yy // 30)) % 2)[..., None].repeat(3, axis=2).astype(np.float32) * 0.9
        rough = np.repeat((xx / 240.0)[..., None], 3, axis=2).astype(np.float32)
        chips = [("Mask", mask), ("Normal Map", _normal_map(240, 150)), ("Roughness", rough)]
        for i, (lab, arr) in enumerate(chips):
            y0 = 120 + i * 180
            paste(im, arr, (100, y0, 340, y0 + 140)); outline_box(dr, (100, y0, 340, y0 + 140))
            paste(im, arr, (940, y0, 1180, y0 + 140)); outline_box(dr, (940, y0, 1180, y0 + 140))
            label(im, 220, y0 + 162, lab, 1.0, 18)
            stamp(im, 1060, y0 + 162, "Unconverted", 1.0, CYAN)
            arrow(dr, (360, y0 + 70), (920, y0 + 70))
        if t >= a[5]:
            _paste_band(im, 1.0)
            text_a(im, (W / 2, 596), "Convert the Color — Spare the Data",
                   FB(30), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — The Rendering Is the Last Step
# ==================================================================
TOOLS = ["DaVinci Resolve", "Blender", "Unreal Engine", "Unity", "Substance Painter"]

def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _container(dr, (240, 170, 1040, 520))
        paste(im, B, (440, 230, 840, 430)); outline_box(dr, (440, 230, 840, 430))
        text_a(im, (W / 2, 480), "No Screen in Here", FB(26), FG, 1.0, anchor="mm")
    elif t < a[2]:
        # timeline: work stays in the space until the very end
        dr.line((120, 360, 1160, 360), fill=FG, width=4)
        for i, lab in enumerate(["Work", "Work", "Work", "Transform — Once"]):
            x = 190 + i * 300
            dr.ellipse((x - 12, 348, x + 12, 372), fill=FG if i < 3 else GOLD)
            label(im, x, 300, lab, 1.0, 19, col=GOLD if i == 3 else None)
        label(im, 640, 440, "The Rendering Is the Last Step", 1.0, 24)
    elif t < a[3]:
        # one source, three computed display renderings
        screens = [("Television", tone(B, 0.95, 1 / 2.2, (1.0, 1.0, 1.0)), (70, 190, 470, 440)),
                   ("Phone", tone(B, 1.08, 1 / 2.4, (0.94, 1.0, 1.10)), (520, 230, 760, 440)),
                   ("Projector", tone(B, 0.82, 1 / 2.0, (1.10, 1.02, 0.88)), (810, 190, 1210, 440))]
        for lab, arr, box in screens:
            paste(im, arr, box); outline_box(dr, box)
            label(im, (box[0] + box[2]) // 2, box[3] + 36, lab, 1.0, 21)
        text_a(im, (W / 2, 545), "the same finished numbers — a rendering for each screen",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        text_a(im, (W / 2, 120), "First the Concepts", FB(28), FG, hdr_gate(t), anchor="mm")
        for i, name in enumerate(TOOLS):
            x0 = 52 + i * 240
            box = (x0, 230, x0 + 216, 340)
            panel_box(dr, box)
            text_a(im, (x0 + 108, 285), name, _fit_font(True, 23, name, 192), FG, 1.0, anchor="mm")
            label(im, x0 + 108, 372, "SDR / HDR Pair", 1.0, 16, col=MUT)
        _chip(im, dr, (440, 440, 840, 540), "OpenColorIO", "the final stop", 1.0, FG)
    else:
        full_plate(im, B)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Next: What is a Scene-Referred Color Space?",
               FB(28), FG, 1.0, anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("WORKING COLOR SPACE CLIPS DONE")
