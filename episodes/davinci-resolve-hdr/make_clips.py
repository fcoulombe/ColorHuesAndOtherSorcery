"""Animated clips for the HDR in DaVinci Resolve episode — What is
HDR in DaVinci Resolve? (1280x720).

Created Dec 30, 2026, with the episode (Ep163, Color in Software
appendix). Four beats rendered at FULL segment length (no looping
in the build), 30 fps true unique frames, timed from the ASR
sentence anchors in timings.json.

The demos are schematic diagrams, NOT fake app screenshots: the
Ep162 three-menu diagram (input / timeline / output color space
cards) re-aimed at an HDR screen, with a brightness ladder beside
the output card running far past the SDR ceiling (beat 1); the
HDR palette as a tonal-zone diagram — a luminance axis split into
zones, one wheel per zone, and a computed test gradient where
only the moved zone's band responds (beat 2); a waveform-style
scope drawn from a computed gradient, its vertical axis labeled
in nits, with ST 2084 output-peak lines and the hard clip shown
as signal flattening at the chosen peak (beat 3); and one
timeline fanning out to three masters — HDR master, Dolby Vision
trim, SDR trim — with per-master peak readouts while the timeline
itself stays unchanged (beat 4). Plate renderings on the screen
cards are computed display transforms of the same source numbers.

Phase tables index only anchors that exist: every phase boundary
is guarded with `i < len(a)`, and the final phase of each beat
runs to seg_dur().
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
ORANGE = (255, 150, 90)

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


TAIL_PAD = {1: 0.1, 2: 0.35, 3: 0.14}  # mirrors panels.TAIL_PAD (measured)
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

def _until(a, i):
    """Phase boundary a[i], or +inf when that anchor does not exist —
    the guard that keeps every phase table inside the real anchors."""
    return a[i] if i < len(a) else float("inf")

def _prog(t, a, i, dur):
    """Eased 0..1 progress through sentence i (0-based anchor index):
    from a[i] to a[i+1], or to seg_dur for the final sentence."""
    start = a[i] if i < len(a) else 0.0
    end = a[i + 1] if i + 1 < len(a) else dur
    return ease((t - start) / max(end - start, 0.1))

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
# B: the photographic backdrop plate, float 0..1.
# ==================================================================
def _load_backdrop():
    im = Image.open(os.path.join(HERE, "plates", "backdrop.png")).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255.0

B = _load_backdrop()

def tint(arr, gains):
    """Per-channel gain — a clip's private camera tint, computed."""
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

# ------------------------------------------------------------------
# Nit scale (log) shared by the beat 1 ladder and the beat 3 scope.
# ------------------------------------------------------------------
NIT_MIN, NIT_MAX = 10.0, 5000.0

def _nit_frac(nits):
    """Log-scale 0..1 position of a nit value on the 10..5000 ruler."""
    lo, hi = math.log10(NIT_MIN), math.log10(NIT_MAX)
    return clamp((math.log10(max(nits, NIT_MIN)) - lo) / (hi - lo))

def _nit_y(nits, y_top, y_bot):
    return y_bot - _nit_frac(nits) * (y_bot - y_top)

# ==================================================================
# BEAT 1 — The Same Room, a Brighter Screen
# The Ep162 three-menu diagram re-aimed: the output card is now an
# HDR screen, and a brightness ladder beside it runs far past the
# SDR ceiling line.
# ==================================================================
MENU_CARDS_SDR = [("Input Color Space", "What Each Clip Is"),
                  ("Timeline Color Space", "Where the Grade Lives"),
                  ("Output Color Space", "An Ordinary Television")]
MENU_CARDS_HDR = [("Input Color Space", "What Each Clip Is"),
                  ("Timeline Color Space", "Where the Grade Lives"),
                  ("Output Color Space", "An HDR Screen")]
CARD_BOXES = [(60, 250, 400, 400), (470, 250, 810, 400), (880, 250, 1220, 400)]

def _menu_cards(im, dr, cards, alpha=1.0, highlight=-1, flow=-1.0):
    """The three RCM menus as cards over the plate, arrows between
    them; `flow` (0..1) rides a value dot along the arrows."""
    for i, ((title, sub), box) in enumerate(zip(cards, CARD_BOXES)):
        edge = GOLD if i == highlight else EDGE
        _chip(im, dr, box, title, sub, alpha, GOLD if i == highlight else FG)
        if i == highlight:
            outline_box(dr, box, edge=GOLD, width=4)
    for i in range(2):
        x0 = CARD_BOXES[i][2] + 8; x1 = CARD_BOXES[i + 1][0] - 8
        arrow(dr, (x0, 325), (x1, 325), fill=MUT, width=4)
        if flow >= 0:
            fx = x0 + (x1 - x0) * flow
            dr.ellipse((fx - 9, 316, fx + 9, 334), fill=GOLD)

def _ladder(im, dr, x, y_top, y_bot, prog, alpha=1.0):
    """A vertical brightness ladder at x, log-scaled in nits. The
    fill climbs with `prog` to the HDR peak; the SDR ceiling line
    at 100 nits is marked in red and the ladder continues far past
    it to 1000 and 4000 nits."""
    wdt = 54
    outline_box(dr, (x, y_top, x + wdt, y_bot), edge=mix(BG, EDGE, alpha), width=2)
    fill_top = y_bot - prog * _nit_frac(4000.0) * (y_bot - y_top)
    if prog > 0.01:
        ft = max(y_top + 3, min(fill_top, y_bot - 4))
        dr.rectangle((x + 3, ft, x + wdt - 3, y_bot - 3),
                     fill=mix(BG, GOLD, alpha * 0.85))
    for nits, col, lab in ((100, RED, "100 — SDR Ceiling"),
                           (1000, FG, "1000"),
                           (4000, FG, "4000 Nits")):
        y = _nit_y(nits, y_top, y_bot)
        dr.line((x - 10, y, x + wdt + 10, y), fill=col, width=3 if nits == 100 else 2)
        text_a(im, (x + wdt + 22, y), lab, _fit_font(True, 19, lab, 180),
               col, alpha, anchor="lm")
    text_a(im, (x + wdt / 2, y_top - 26), "Brightness", FB(19), FG, alpha, anchor="mm")

def beat1(t):
    a = anchors(1)
    dur = seg_dur(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < _until(a, 1):
        # S1: the room as Ep162 left it — three menus, SDR screen
        full_plate(im, B, 0.55)
        dr = ImageDraw.Draw(im)
        _menu_cards(im, dr, MENU_CARDS_SDR)
        g = hdr_gate(t)
        text_a(im, (W / 2, 130), "The Same Room — Set Up for an Ordinary Television",
               FB(30), FG, g, anchor="mm")
        label(im, 640, 470, "Resolve Color Management — Switched On", g, 22)
    elif t < _until(a, 2):
        # S2: nothing about the room changes — only the screen does
        full_plate(im, B, 0.55)
        dr = ImageDraw.Draw(im)
        u = _prog(t, a, 1, dur)
        cards = MENU_CARDS_SDR if u < 0.5 else MENU_CARDS_HDR
        _menu_cards(im, dr, cards, highlight=2)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Nothing About the Room Changes — Only the Screen Does",
               FB(28), FG, 1.0, anchor="mm")
    elif t < _until(a, 3):
        # S3: processing set for HDR; the ladder beside the output
        # card climbs far past the SDR ceiling
        full_plate(im, B, 0.4)
        dr = ImageDraw.Draw(im)
        for i, (title, sub) in enumerate(MENU_CARDS_HDR):
            box = (60, 150 + i * 120, 600, 240 + i * 120)
            _chip(im, dr, box, title, sub, 1.0, GOLD if i == 2 else FG)
            if i == 2:
                outline_box(dr, box, edge=GOLD, width=4)
            if i < 2:
                arrow(dr, (330, box[3] + 6), (330, box[3] + 24), fill=MUT, width=3)
        u = _prog(t, a, 2, dur)
        _ladder(im, dr, 985, 170, 520, u)
        label(im, 430, 540, "Color Processing — Set for HDR", hdr_gate(t), 22)
    elif t < _until(a, 4):
        # S4: the timeline space stays the wide, roomy one
        cx, cy = 640, 350
        wide = [(cx - 300, cy + 170), (cx, cy - 210), (cx + 300, cy + 170)]
        scr = [(cx - 120, cy + 110), (cx + 10, cy - 60), (cx + 140, cy + 110)]
        dr.polygon(wide, outline=CYAN, width=4)
        dr.polygon(scr, outline=GOLD, width=3)
        label(im, cx, cy + 232, "The Timeline Space — Wide and Roomy", 1.0, 24)
        label(im, cx + 350, cy - 160, "Holds More Than", 1.0, 18, col=CYAN)
        label(im, cx + 350, cy - 132, "Any Single Screen", 1.0, 18, col=CYAN)
        label(im, cx - 330, cy + 40, "One Screen", hdr_gate(t), 18, col=GOLD)
    else:
        # S5 (final phase, runs to seg_dur): the output menu now
        # offers the HDR mastering formats
        full_plate(im, B, 0.45)
        dr = ImageDraw.Draw(im)
        _chip(im, dr, (470, 130, 810, 240), "Output Color Space", "An HDR Screen", 1.0)
        arrow(dr, (640, 250), (640, 300), fill=GOLD, width=4)
        formats = ["Dolby Vision", "HDR10 — ST 2084", "HLG"]
        for i, name in enumerate(formats):
            x0 = 52 + i * 400
            _chip(im, dr, (x0, 320, x0 + 376, 430), name, "Mastering Format", 1.0)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "A Different Class of Deliverable",
               FB(30), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — Grading in Zones
# The HDR palette as a tonal-zone diagram: a luminance axis split
# into zones, one wheel per zone; one zone's exposure control moves
# and only that zone's band of a computed test gradient responds.
# ==================================================================
ZONES = [("Dark", 0.00, 0.25, BLUE),
         ("Shadows", 0.25, 0.50, CYAN),
         ("Light", 0.50, 0.75, GOLD),
         ("Highlights", 0.75, 1.00, ORANGE)]
STRIP_W, STRIP_H = 920, 120
_sx = np.linspace(0.0, 1.0, STRIP_W, dtype=np.float32)
RAMP = np.repeat(_sx[None, :], STRIP_H, axis=0).astype(np.float32)  # the test gradient

def _zone_mask(lo, hi):
    m = ((RAMP >= lo) & (RAMP < hi)).astype(np.float32)
    if hi >= 1.0:
        m = ((RAMP >= lo) & (RAMP <= hi)).astype(np.float32)
    return m

def _gradient(gains):
    """The computed test gradient with one gain per zone: each
    zone's band is scaled by its own gain and nothing else moves."""
    out = RAMP.copy()
    for (name, lo, hi, col), g in zip(ZONES, gains):
        out = out * (1.0 - _zone_mask(lo, hi)) + np.clip(RAMP * g, 0, 1) * _zone_mask(lo, hi)
    return np.repeat(out[..., None], 3, axis=2) * np.array([1.0, 0.98, 0.92], np.float32)

def _wheel(im, dr, cx, cy, r, col, angle, alpha=1.0):
    dr.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=4)
    dr.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=col)
    ex, ey = cx + (r - 12) * math.cos(angle), cy + (r - 12) * math.sin(angle)
    dr.line((cx, cy, ex, ey), fill=col, width=4)
    dr.ellipse((ex - 8, ey - 8, ex + 8, ey + 8), fill=FG)

def _zone_axis(im, dr, x0, x1, y, alpha=1.0):
    """The luminance axis split into the four tonal zones."""
    for name, lo, hi, col in ZONES:
        xa, xb = x0 + lo * (x1 - x0), x0 + hi * (x1 - x0)
        dr.rectangle((xa, y, xb, y + 26), fill=mix(BG, col, alpha * 0.8),
                     outline=mix(BG, EDGE, alpha))
        text_a(im, ((xa + xb) / 2, y + 52), name, _fit_font(True, 20, name, 200),
               col, alpha, anchor="mm")
    text_a(im, (x0, y - 24), "Dark", FR(17), MUT, alpha, anchor="lm")
    text_a(im, (x1, y - 24), "Bright", FR(17), MUT, alpha, anchor="rm")

def beat2(t):
    a = anchors(2)
    dur = seg_dur(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < _until(a, 1):
        # S1: a dedicated HDR palette alongside the familiar wheels
        _chip(im, dr, (90, 150, 560, 280), "Familiar Wheels", "The Ordinary Palette", 1.0)
        _chip(im, dr, (720, 150, 1190, 280), "HDR Palette", "A Tool of Its Own", 1.0)
        _wheel(im, dr, 325, 400, 80, MUT, -0.7)
        for i, (name, lo, hi, col) in enumerate(ZONES):
            _wheel(im, dr, 795 + i * 105, 400, 42, col, -2.2 + i * 0.9)
        g = hdr_gate(t)
        text_a(im, (W / 2, 90), "The Color Page Answers with a Tool of Its Own",
               FB(29), FG, g, anchor="mm")
        label(im, 325, 530, "One Wheel per Range", g, 19, col=MUT)
        label(im, 955, 530, "One Wheel per Zone", g, 19, col=GOLD)
    elif t < _until(a, 2):
        # S2: the wheels are split into tonal zones
        _zone_axis(im, dr, 180, 1100, 170)
        for i, (name, lo, hi, col) in enumerate(ZONES):
            cx = 180 + (lo + hi) / 2 * 920
            _wheel(im, dr, cx, 360, 62, col, -2.2 + i * 0.9)
            label(im, cx, 462, name, 1.0, 20, col=col)
        label(im, 640, 90, "Separate Controls for Each Band of Brightness",
              hdr_gate(t), 24)
    elif t < _until(a, 3):
        # S3: the Highlights exposure moves; only that zone's band
        # of the test gradient responds
        u = _prog(t, a, 2, dur)
        gain = 1.0 + 0.9 * (0.5 - 0.5 * math.cos(u * 2 * math.pi))
        paste(im, _gradient([1.0, 1.0, 1.0, gain]), (180, 130, 180 + STRIP_W, 130 + STRIP_H))
        outline_box(dr, (180, 130, 180 + STRIP_W, 130 + STRIP_H))
        _zone_axis(im, dr, 180, 1100, 300)
        cx = 180 + 0.875 * 920
        _wheel(im, dr, cx, 440, 56, ORANGE, -2.4 + u * 2.4)
        # the exposure slider for the Highlights zone
        dr.line((300, 470, 900, 470), fill=MUT, width=4)
        kx = 300 + u * 600
        dr.ellipse((kx - 13, 457, kx + 13, 483), fill=ORANGE, outline=FG, width=2)
        label(im, 600, 530, "Highlights Exposure Moves — the Shadows Stay Put",
              1.0, 22, col=ORANGE)
        label(im, cx, 440 + 84, "Highlights", 1.0, 19, col=ORANGE)
    elif t < _until(a, 4):
        # S4: ordinary grading — one wheel reaches across the whole
        # range and every move is a compromise
        u = _prog(t, a, 3, dur)
        gain = 1.0 + 0.45 * math.sin(u * math.pi)
        paste(im, _gradient([gain, gain, gain, gain]), (180, 130, 180 + STRIP_W, 130 + STRIP_H))
        outline_box(dr, (180, 130, 180 + STRIP_W, 130 + STRIP_H))
        _wheel(im, dr, 640, 400, 78, MUT, -2.2 + u * 1.8)
        label(im, 640, 520, "One Wheel Reaches Across the Whole Range", 1.0, 23)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Every Move Is a Compromise with Everything Else",
               FB(27), FG, 1.0, anchor="mm")
    else:
        # S5 (final phase, runs to seg_dur): the range is divided
        # first, then graded piece by piece
        paste(im, _gradient([0.85, 1.0, 1.1, 1.3]), (180, 130, 180 + STRIP_W, 130 + STRIP_H))
        outline_box(dr, (180, 130, 180 + STRIP_W, 130 + STRIP_H))
        _zone_axis(im, dr, 180, 1100, 300)
        for i, (name, lo, hi, col) in enumerate(ZONES):
            cx = 180 + (lo + hi) / 2 * 920
            _wheel(im, dr, cx, 450, 48, col, -2.2 + i * 0.9)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Divided First — Graded Piece by Piece",
               FB(29), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — Scopes That Read in Nits
# A waveform-style scope drawn from a computed gradient: the plate's
# luminance, extended to scene nits, plotted per column. The vertical
# axis reads in nits; ST 2084 peak lines mark the ceiling, and signal
# above the chosen peak flattens onto the peak line — the hard clip.
# ==================================================================
PEAKS_ALL = [300, 500, 800, 1000, 2000, 3000, 4000]
PEAKS_SHOWN = [300, 800, 2000, 4000]  # subset drawn as scope lines
CHOSEN_PEAK = 1000
SCOPE_BOX = (190, 120, 1090, 520)  # x0, y_top, x1, y_bot

def _scene_nits():
    """Scene nit value per sampled plate pixel, computed from the
    backdrop's luminance: highlights reach toward 4000 nits, so the
    scope has signal living above the lower peaks to clip."""
    lum = (0.2126 * B[..., 0] + 0.7152 * B[..., 1] + 0.0722 * B[..., 2])
    return (4200.0 * lum ** 2.0 + 5.0).astype(np.float32)

SCENE_NITS = _scene_nits()
_SY, _SX = np.mgrid[0:H:4, 0:W:4]
_PX = (_SX.ravel() / W * (SCOPE_BOX[2] - SCOPE_BOX[0]) + SCOPE_BOX[0]).astype(np.int32)
_PN = SCENE_NITS[::4, ::4].ravel()

def _scope_base(im, dr, alpha=1.0):
    x0, yt, x1, yb = SCOPE_BOX
    panel_box(dr, (x0 - 20, yt - 20, x1 + 20, yb + 20),
              fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    for nits in (100, 1000, 4000):
        y = _nit_y(nits, yt, yb)
        dr.line((x0, y, x1, y), fill=mix(BG, EDGE, alpha), width=1)
        text_a(im, (x0 - 28, y), f"{nits}", _fit_font(True, 20, f"{nits}", 90),
               FG, alpha, anchor="rm")
    text_a(im, (x0 - 28, yt - 44), "Nits", FB(21), GOLD, alpha, anchor="rm")
    dr.line((x0, yt, x0, yb), fill=mix(BG, MUT, alpha), width=2)
    dr.line((x0, yb, x1, yb), fill=mix(BG, MUT, alpha), width=2)

def _waveform(im, peak=None, reveal=1.0):
    """Draw the computed waveform into the scope. With `peak` set,
    every sample above the peak is drawn ON the peak line in red —
    the signal flattened at the ceiling."""
    x0, yt, x1, yb = SCOPE_BOX
    sw, sh = x1 - x0, yb - yt
    arr = np.zeros((sh, sw, 3), np.float32)
    nits = _PN if peak is None else np.minimum(_PN, np.float32(peak))
    frac = (np.log10(np.maximum(nits, NIT_MIN)) - math.log10(NIT_MIN)) \
        / (math.log10(NIT_MAX) - math.log10(NIT_MIN))
    ys = (yb - frac * sh).astype(np.int32)
    ys = np.clip(ys - yt, 0, sh - 1)
    xs = np.clip(_PX - x0, 0, sw - 1)
    keep = xs < int(sw * reveal)
    arr[ys[keep], xs[keep]] = (0.35, 0.85, 0.5)
    if peak is not None:
        over = (_PN > peak) & keep
        if np.any(over):
            for dy in (-1, 0, 1):  # a 3-row red band ON the peak line
                arr[np.clip(ys[over] + dy, 0, sh - 1), xs[over]] = (1.0, 0.36, 0.31)
    sub = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")
    im.alpha_composite(sub, (x0, yt))

def _peak_line(im, dr, peak, col=GOLD, width=4, label_text=None):
    x0, yt, x1, yb = SCOPE_BOX
    y = _nit_y(peak, yt, yb)
    dr.line((x0, y, x1, y), fill=col, width=width)
    text_a(im, (x1 + 28, y), label_text or f"{peak} Nits",
           _fit_font(True, 19, label_text or f"{peak} Nits", 150), col, 1.0, anchor="lm")
    return y

def beat3(t):
    a = anchors(3)
    dur = seg_dur(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < _until(a, 1):
        # S1: a brighter ruler — nits, not relative steps
        _scope_base(im, dr)
        _waveform(im)
        g = hdr_gate(t)
        text_a(im, (W / 2, 62), "A Brighter Screen Needs a Brighter Ruler",
               FB(29), FG, g, anchor="mm")
        label(im, 640, 580, "The Scale Reads in Nits — the Unit of Real Light",
              g, 22, col=GOLD)
    elif t < _until(a, 2):
        # S2: the waveform climbs the nit scale; the top is populated
        _scope_base(im, dr)
        _waveform(im, reveal=_prog(t, a, 1, dur))
        yt = SCOPE_BOX[1]
        y1000 = _nit_y(1000, SCOPE_BOX[1], SCOPE_BOX[3])
        dr = ImageDraw.Draw(im)
        outline_box(dr, (SCOPE_BOX[0], yt, SCOPE_BOX[2], y1000), edge=GOLD, width=3)
        label(im, 640, 580, "How Much of the Picture Lives Near the Top",
              1.0, 22, col=GOLD)
    elif t < _until(a, 3):
        # S3: the output settings draw the ceiling
        _scope_base(im, dr)
        _waveform(im)
        dr = ImageDraw.Draw(im)
        u = _prog(t, a, 2, dur)
        x0, yt, x1, yb = SCOPE_BOX
        y = _nit_y(CHOSEN_PEAK, yt, yb)
        dr.line((x0, y, x0 + (x1 - x0) * u, y), fill=GOLD, width=5)
        label(im, 640, 580, "Then the Output Settings Draw the Ceiling", 1.0, 23)
    elif t < _until(a, 4):
        # S4: the manual's fixed ST 2084 peaks, offered as a row;
        # a subset also drawn as lines on the scope behind
        _scope_base(im, dr)
        _waveform(im)
        dr = ImageDraw.Draw(im)
        for p in PEAKS_SHOWN:
            _peak_line(im, dr, p, col=MUT, width=2, label_text=f"{p}")
        _peak_line(im, dr, CHOSEN_PEAK, col=GOLD, width=4)
        # peak chips along the top (this phase starts long after
        # the header pill has cleared)
        for i, p in enumerate(PEAKS_ALL):
            x0 = 60 + i * 168
            chosen = (p == CHOSEN_PEAK)
            box = (x0, 24, x0 + 150, 84)
            panel_box(dr, box, fill=PANEL, edge=GOLD if chosen else EDGE,
                      width=4 if chosen else 2)
            text_a(im, ((box[0] + box[2]) / 2, 54), f"{p} Nits",
                   _fit_font(True, 19, f"{p} Nits", 140),
                   GOLD if chosen else FG, 1.0, anchor="mm")
        label(im, 640, 580, "ST 2084 — the Fixed Peaks the Manual Offers", 1.0, 22)
    elif t < _until(a, 5):
        # S5: the chosen peak imposes a hard clip — the peak line
        # descends from 4000 to the chosen 1000 and the signal above
        # it flattens onto the line as it passes
        u = _prog(t, a, 4, dur)
        peak_now = 4000.0 * (float(CHOSEN_PEAK) / 4000.0) ** u
        _scope_base(im, dr)
        _waveform(im, peak=peak_now)
        dr = ImageDraw.Draw(im)
        _peak_line(im, dr, peak_now, col=RED, width=4,
                   label_text=f"{int(round(peak_now))} Nits")
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Signal Above the Peak Is Cut Off Flat at the Ceiling",
               FB(27), FG, 1.0, anchor="mm")
    else:
        # S6 (final phase, runs to seg_dur): choose the peak the
        # mastering screen can actually reach
        _scope_base(im, dr)
        _waveform(im, peak=float(CHOSEN_PEAK))
        dr = ImageDraw.Draw(im)
        _peak_line(im, dr, CHOSEN_PEAK, col=GOLD, width=4)
        stamp(im, 640, 90, "Mastering Screen Reaches 1000 Nits", 1.0, GOLD)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "The Clip Becomes a Decision, Not an Accident",
               FB(28), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — One Grade, Every Master
# One timeline fanning out to three masters with per-master peak
# readouts; the timeline card is drawn identically in every phase.
# ==================================================================
MASTERS = [("HDR Master", "Peak 1000 Nits", (1.0, 1 / 2.2, (1.0, 1.0, 1.0)), 1000),
           ("Dolby Vision Trim", "Analysis, Then a Trim", (0.92, 1 / 2.1, (1.02, 1.0, 0.97)), 1000),
           ("SDR Trim", "Peak 100 Nits", (0.82, 1 / 2.4, (0.97, 1.0, 1.05)), 100)]

def _fan(im, dr, highlight=-1):
    """One timeline card fanning out to the three master cards;
    the timeline card is drawn identically whatever is highlighted,
    each master carrying its own peak readout chip."""
    _chip(im, dr, (60, 260, 400, 420), "Timeline", "The Grade — Unchanged", 1.0)
    for i, (name, sub, (gain, gexp, warm), peak) in enumerate(MASTERS):
        y0 = 80 + i * 180
        x0 = 880
        arr = tone(B, gain, gexp, warm)
        paste(im, arr, (x0, y0, x0 + 300, y0 + 140))
        outline_box(dr, (x0, y0, x0 + 300, y0 + 140),
                    edge=GOLD if i == highlight else EDGE, width=4 if i == highlight else 2)
        label(im, x0 + 150, y0 - 20, name, 1.0, 19,
              col=GOLD if i == highlight else FG)
        stamp(im, x0 + 150, y0 + 70, f"{peak} Nits", 1.0, GOLD if i == highlight else FG)
        arrow(dr, (420, 340), (860, y0 + 70), fill=GOLD if i == highlight else MUT, width=3)

def beat4(t):
    a = anchors(4)
    dur = seg_dur(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < _until(a, 1):
        # S1: the grade is made once, in the timeline
        _chip(im, dr, (340, 240, 940, 400), "The Timeline Grade", "Made Once", 1.0)
        g = hdr_gate(t)
        text_a(im, (W / 2, 130), "The Payoff This Room Was Built For",
               FB(31), FG, g, anchor="mm")
        label(im, 640, 470, "Every Master Is Derived from It", g, 23)
    elif t < _until(a, 2):
        # S2: the HDR master leaves at its chosen peak
        _fan(im, dr, highlight=0)
        label(im, 640, 90, "The HDR Master — the Full Range the Timeline Held",
              hdr_gate(t), 23, col=GOLD)
    elif t < _until(a, 3):
        # S3: Dolby Vision — an analysis, then a supervised trim
        _fan(im, dr, highlight=1)
        stamp(im, 560, 52, "Analysis", 1.0, CYAN)
        arrow(dr, (640, 52), (730, 52), fill=CYAN, width=3)
        stamp(im, 810, 52, "Trim", 1.0, GOLD)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "A Supervised Adjustment — Not a Second Grade",
               FB(28), FG, 1.0, anchor="mm")
    elif t < _until(a, 4):
        # S4: an SDR trim off the same timeline, for the ordinary TV
        _fan(im, dr, highlight=2)
        label(im, 640, 90, "The SDR Trim — for the Ordinary Television",
              hdr_gate(t), 23, col=CYAN)
    elif t < _until(a, 5):
        # S5: one set of decisions, several destinations
        _fan(im, dr)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "One Set of Decisions — None Re-Graded from Scratch",
               FB(27), FG, 1.0, anchor="mm")
    else:
        # S6 (final phase, runs to seg_dur): the handoff to Blender
        full_plate(im, B)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Next: Blender — the Tool That Costs Nothing at All",
               FB(28), FG, 1.0, anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("DAVINCI RESOLVE HDR CLIPS DONE")
