"""Animated clips for the HDR in Unity episode — What is HDR in Unity? (1280x720).

Created Dec 30, 2026, with the episode (Ep169, Color in Software
appendix). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: beat 1 builds a scene gradient in
floating point whose values run past 1 (readouts 0.2 / 1.0 / 4.0 /
16.0) and computes a bloom glow from the past-1 region only; beat 2
pushes the same gradient through two computed tonemapping curves
(Neutral-style and ACES-style approximations, labeled schematic) so
everything above the SDR ceiling folds down; beat 3 draws the nit
anchors — Min / Paper White / Max on a log nit axis (0.1-4000) — with
the scene's diffuse white pinned to Paper White while the peak
stretches to Max, plus the ACES preset chips (1000 / 2000 / 4000
nits); beat 4 shows the negotiation: two display cards and an SDR
card receiving the same build, settings detected vs set by hand,
and a UI bar sitting at paper white on all three. Schematic cards
only — no fake screenshots.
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


TAIL_PAD = {1: 0.29, 2: 0.4, 3: 0.31}  # placeholder; mirrors panels.TAIL_PAD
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
# The scene: a computed float gradient (a "sun strip") whose values
# run from 0.02 to 16.0 across the frame — the float buffer of beat 1.
# Display mapping for previews is a plain Reinhard; the DATA the
# demos reason about is the float array itself.
# ==================================================================
PW_SCENE_W = 1140

def _scene_gradient(w=PW_SCENE_W, h=300):
    x = np.linspace(0, 1, w, dtype=np.float32)
    vals = 0.02 * (16.0 / 0.02) ** x          # exponential ramp 0.02..16
    img = np.repeat(vals[None, :, None], h, axis=0)
    img = np.repeat(img, 3, axis=2)
    warm = np.array([1.0, 0.92, 0.78], dtype=np.float32)
    cool = np.array([0.55, 0.68, 1.0], dtype=np.float32)
    tint = cool[None, None, :] * (1 - x[None, :, None]) + warm[None, None, :] * x[None, :, None]
    return (img * tint).astype(np.float32)

SCENE = _scene_gradient()

def _reinhard(arr):
    return arr / (1.0 + arr)

def paste(im, arr, box):
    """Composite a float RGB array (values 0..1) into box."""
    a = (np.clip(arr, 0, 1) * 255).astype(np.uint8)
    if a.ndim == 3 and a.shape[2] == 3:
        a = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])
    sub = Image.fromarray(a, "RGBA").resize(
        (box[2] - box[0], box[3] - box[1]), Image.LANCZOS)
    im.alpha_composite(sub, (box[0], box[1]))


def paste_float(im, arr, box):
    """Paste a float HDR array into box, Reinhard-displayed."""
    paste(im, _reinhard(arr), box)

def label(im, x, y, s, alpha=1.0, size=21, col=None, bold=True, anchor="mm"):
    text_a(im, (x, y), s, _fit_font(bold, size, s, 560), col or FG, alpha, anchor=anchor)

def base():
    return Image.new("RGBA", (W, H), BG + (255,))

READOUTS = [(0.2, "0.2"), (1.0, "1.0"), (4.0, "4.0"), (16.0, "16.0")]

def _x_for_value(v, x0, x1):
    """Frame x of scene value v on the exponential ramp."""
    u = math.log(v / 0.02) / math.log(16.0 / 0.02)
    return x0 + u * (x1 - x0)

# ==================================================================
# BEAT 1 — Rendering Bright Was Already On
# The float buffer: gradient past 1, readouts, bloom from past-1 only.
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    box = (70, 170, 1210, 470)
    if t < a[2]:
        paste_float(im, SCENE, box)
        outline_box(dr, box)
        g = hdr_gate(t)
        text_a(im, (W / 2, 110), "Camera HDR: On — the Float Buffer",
               FB(30), FG, g, anchor="mm")
        if t >= a[1]:
            u = ease_out((t - a[1]) / 0.8)
            for v, lab in READOUTS:
                x = _x_for_value(v, box[0], box[2])
                dr.line((x, box[1], x, box[3]), fill=mix(BG, FG, u), width=2)
                text_a(im, (x, box[3] + 34), lab, FB(26),
                       GOLD if v > 1.0 else FG, u, anchor="mm")
            text_a(im, (W / 2, box[3] + 78),
                   "values past 1 are data, not errors",
                   FR(24), MUT, u, anchor="mm")
    else:
        # bloom: glow computed ONLY from the region where value > 1
        hot = np.clip(SCENE - 1.0, 0, None)
        glow = np.asarray(Image.fromarray(
            (np.clip(hot / 4.0, 0, 1) * 255).astype(np.uint8)).filter(
            ImageFilter.GaussianBlur(18)), dtype=np.float32) / 255.0 * 4.0
        u = ease((t - a[2]) / 1.4)
        disp = _reinhard(SCENE + glow * u)
        paste(im, disp, box)
        outline_box(dr, box)
        x1 = _x_for_value(1.0, box[0], box[2])
        dr.line((x1, box[1], x1, box[3]), fill=GOLD, width=3)
        text_a(im, (x1, box[3] + 34), "1.0", FB(26), GOLD, 1.0, anchor="mm")
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596),
               "Bloom Feeds on the Values That Spill Past One",
               FB(29), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — The Tonemapper Is the SDR Exit
# The same gradient through two computed curves; the SDR ceiling
# folds everything above it down.
# ==================================================================
def _neutral_curve(x):
    """Schematic BT.2390-flavoured range reduction: soft shoulder."""
    return x / (1.0 + x ** 0.85) * (1.0 + 1.0) / 2.0 * 1.35 / (1.0 + x * 0.35)

def _aces_curve(x):
    """Schematic ACES-style filmic curve (rational approximation)."""
    return np.clip(x * (2.51 * x + 0.03) / (x * (2.43 * x + 0.59) + 0.14), 0, 1)

def _curve_panel(im, dr, box, curve, title, sub, reveal):
    xs = np.linspace(0, 1, box[2] - box[0])
    vals = 0.02 * (16.0 / 0.02) ** xs
    out = curve(vals.astype(np.float32))
    strip = np.repeat(out[None, :, None], box[3] - box[1], axis=0)
    strip = np.repeat(strip, 3, axis=2)
    n = max(2, int(reveal * (box[2] - box[0])))
    paste(im, strip[:, :n], (box[0], box[1], box[0] + n, box[3]))
    outline_box(dr, box)
    label(im, (box[0] + box[2]) / 2, box[3] + 30, title, 1.0, 22)
    label(im, (box[0] + box[2]) / 2, box[3] + 58, sub, 1.0, 18, MUT, bold=False)

def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[2]:
        paste_float(im, SCENE, (70, 190, 1210, 440))
        outline_box(dr, (70, 190, 1210, 440))
        g = hdr_gate(t)
        text_a(im, (W / 2, 120), "The Open-Ended Scene", FB(30), FG, g, anchor="mm")
        text_a(im, (W / 2, 520), "brightest value: 16.0 — no SDR screen shows that",
               FR(24), MUT, g, anchor="mm")
    elif t < a[4]:
        u = ease((t - a[2]) / max(a[4] - a[2] - 0.6, 0.6))
        _curve_panel(im, dr, (70, 170, 600, 420), _neutral_curve,
                     "Neutral-Style Curve", "schematic", u)
        _curve_panel(im, dr, (680, 170, 1210, 420), _aces_curve,
                     "ACES-Style Curve", "schematic", u)
        text_a(im, (W / 2, 560),
               "everything above the ceiling folds down — nothing clips flat",
               FR(24), MUT, u, anchor="mm")
    else:
        panel_box(dr, (340, 190, 940, 470))
        text_a(im, (640, 280), "Scene as Computed", FB(27), CYAN, 1.0, anchor="mm")
        arrow(dr, (640, 310), (640, 360))
        text_a(im, (640, 395), "Screen as Built", FB(27), GOLD, 1.0, anchor="mm")
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "The Tonemapper Is the Exit",
               FB(30), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — Use Display in HDR Mode
# Nit anchors on a log axis; diffuse white pinned to Paper White,
# peak stretching to Max; ACES preset chips.
# ==================================================================
NIT_LO, NIT_HI = 0.1, 4000.0

def _nit_x(v, x0, x1):
    u = (math.log10(v) - math.log10(NIT_LO)) / (math.log10(NIT_HI) - math.log10(NIT_LO))
    return x0 + u * (x1 - x0)

def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        g = hdr_gate(t)
        cards = [("HDRP — Player Settings", "Use Display in HDR Mode", 90),
                 ("URP", "Allow HDR Display Output", 490),
                 ("Prerequisite", "Color Space: Linear", 890)]
        for title, sub, x0 in cards:
            _chip(im, dr, (x0, 250, x0 + 300, 400), title, sub, g)
        text_a(im, (W / 2, 500), "one door, two pipelines — and a guard at it",
               FR(24), MUT, g, anchor="mm")
    elif t < a[3]:
        g = 1.0
        x0, x1, y = 90, 1190, 430
        dr.line((x0, y, x1, y), fill=FG, width=3)
        for v in (0.1, 1, 10, 100, 1000, 4000):
            x = _nit_x(v, x0, x1)
            dr.line((x, y - 8, x, y + 8), fill=MUT, width=2)
            text_a(im, (x, y + 32), f"{v:g}", FR(19), MUT, g, anchor="mm")
        text_a(im, (x1, y - 34), "nits (log scale)", FR(20), MUT, g, anchor="rm")
        anchors_ = [(1.0, "Min", CYAN), (200.0, "Paper White", GOLD),
                    (1000.0, "Max", RED)]
        prog = ease((t - a[1]) / max(a[3] - a[1] - 0.8, 0.8))
        for v, lab, col in anchors_:
            x = _nit_x(v, x0, x1)
            dr.line((x, 210, x, y), fill=col, width=3)
            text_a(im, (x, 178), lab, FB(25), col, g, anchor="mm")
            text_a(im, (x, 205), f"{v:g} nits", FR(19), MUT, g, anchor="mm")
        # the scene: diffuse white pinned at Paper White, peak to Max
        pw = _nit_x(200.0, x0, x1); mx = _nit_x(1000.0, x0, x1)
        peak_x = pw + (mx - pw) * prog
        dr.line((x0 + 30, 330, peak_x, 330), fill=FG, width=8)
        dr.ellipse((pw - 9, 321, pw + 9, 339), fill=GOLD)
        text_a(im, (pw, 296), "Diffuse White", FB(21), GOLD, g, anchor="mm")
        text_a(im, (peak_x, 296), "Peak", FB(21), RED, g, anchor="mm")
    else:
        for i, nits in enumerate((1000, 2000, 4000)):
            x0 = 130 + i * 350
            _chip(im, dr, (x0, 260, x0 + 300, 390), "ACES Preset",
                  f"{nits} Nits", 1.0, GOLD)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Tonemapping, Anchored in Nits",
               FB(30), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — Bright Is a Negotiation
# Two HDR displays + the SDR fallback, same build; UI at paper white.
# ==================================================================
def _display_card(im, dr, box, title, lines, ui_u, col):
    panel_box(dr, box)
    cx = (box[0] + box[2]) / 2
    text_a(im, (cx, box[1] + 36), title, _fit_font(True, 24, title, box[2] - box[0] - 20),
           col, 1.0, anchor="mm")
    for i, s in enumerate(lines):
        text_a(im, (cx, box[1] + 78 + i * 30), s,
               _fit_font(False, 19, s, box[2] - box[0] - 20), MUT, 1.0, anchor="mm")
    # scene strip (Reinhard preview) + the UI bar pinned at paper white
    strip = (box[0] + 18, box[1] + 150, box[2] - 18, box[1] + 215)
    sub = SCENE[:, :: max(1, SCENE.shape[1] // (strip[2] - strip[0]))]
    paste(im, _reinhard(sub), strip)
    outline_box(dr, strip)
    uy = box[1] + 248
    dr.rounded_rectangle((box[0] + 18, uy, box[0] + 18 + int((box[2] - box[0] - 36) * ui_u), uy + 20),
                         6, fill=GOLD)
    text_a(im, (cx, uy + 48), "UI at Paper White", FB(18), GOLD, 1.0, anchor="mm")

def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[2]:
        for i, nits in enumerate((1000, 2000, 4000)):
            x0 = 130 + i * 350
            _chip(im, dr, (x0, 250, x0 + 300, 380),
                  "Neutral" if i == 0 else "ACES",
                  "BT.2390 by Default" if i == 0 else f"{nits} Nit Preset",
                  1.0, GOLD if i else CYAN)
        text_a(im, (W / 2, 470), "two modes for the bright output",
               FR(24), MUT, 1.0, anchor="mm")
    elif t < a[4]:
        _display_card(im, dr, (60, 150, 420, 520), "Modest HDR TV",
                      ["Settings: Detected", "Max Reported by Display"], 0.45, CYAN)
        _display_card(im, dr, (460, 150, 820, 520), "Flagship Display",
                      ["Settings: Set by Hand", "Max Declared: 4000 Nits"], 0.45, GOLD)
        _display_card(im, dr, (860, 150, 1220, 520), "SDR Screen",
                      ["Tonemapped Fallback", "The Presentation It Always Made"], 0.45, GREEN)
    else:
        _display_card(im, dr, (240, 170, 600, 540), "Any HDR Display",
                      ["Same Build", "Anchors Negotiated"], 0.45, GOLD)
        _display_card(im, dr, (680, 170, 1040, 540), "Any SDR Screen",
                      ["Same Build", "Tonemapped Presentation"], 0.45, GREEN)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "One Build — Every Screen Negotiates",
               FB(29), FG, 1.0, anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("UNITY-HDR CLIPS DONE")
