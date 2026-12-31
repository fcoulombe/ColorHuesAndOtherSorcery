"""Animated clips for the HDR in Unreal Engine episode — What is HDR in
Unreal Engine? (1280x720).

Created Dec 30, 2026, with the episode (Ep167, Color in Software
appendix). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json.

The demos are computed, not drawn: one synthetic scene-linear float
scene (values past 1, sun at 16) is carried through every beat. Beat
1 draws the 2017 filmic path with its two HDR exit ramps beside the
SDR exit. Beat 2 draws the three HDR settings as cards — the literal
console variable names from Epic's HDR Output documentation ride on
the cards, while the narration names the settings in words — beside
a display chip that reports its own capability, with the Game User
Settings clamp computed as a landing on the closest supported value.
Beat 3 computes both output encodings on one brightness ramp: the
ST 2084 PQ curve (the real rational function, evaluated numerically)
against scRGB's straight linear float line. Beat 4 presents the same
float scene three ways — SDR monitor, 1000-nit TV, 2000-nit TV —
with a UI bar held at the same reference-white height on the HDR
screens while the highlights climb.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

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


TAIL_PAD = {1: 0.37, 2: 0.22, 3: 0.31}  # placeholder; mirrors panels.TAIL_PAD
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
    """Sentence onsets (fitted seconds) for beat idx (1-based). ASR
    anchors from timings.json when it exists; before recording, a
    word-share estimate over the segment length so the clips can be
    previewed — the recorded build always has timings.json."""
    if idx not in _ANCH:
        tj_path = os.path.join(HERE, "timings.json")
        if os.path.exists(tj_path):
            tj = json.load(open(tj_path))
            _ANCH[idx] = [s["start"] for s in tj["beats"][idx - 1]["sentences"]]
        else:
            import panels as _panels
            sents = _panels.split_sentences(_panels.DISPLAY[idx - 1])
            tot = sum(len(s.split()) for s in sents)
            d = seg_dur(idx) - TAIL_PAD.get(idx, 0.0)
            out, t0 = [], 0.0
            for s in sents:
                out.append(t0)
                t0 += d * len(s.split()) / tot
            _ANCH[idx] = out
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


def base():
    return Image.new("RGBA", (W, H), BG + (255,))

def label(im, x, y, s, alpha=1.0, size=21, col=None, bold=True, anchor="mm"):
    text_a(im, (x, y), s, _fit_font(bold, size, s, 560), col or FG, alpha, anchor=anchor)

def to_img(arr):
    return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")

def paste(im, arr, box):
    """Paste a float demo image into box (x0, y0, x1, y1), resized."""
    sub = to_img(arr).resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS)
    im.alpha_composite(sub, (box[0], box[1]))


# ==================================================================
# The one float scene every beat presents. Scene-linear values:
# sky 0.05..0.35, hills ~0.12, ground ~0.2, a lamp at 2.5 and a sun
# disc at 16.0 — an unclipped scene in the produced Unreal source's
# sense (emissive surfaces far brighter than one).
# ==================================================================
def _make_scene():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = yy / H
    scene = np.zeros((H, W, 3), np.float32)
    sky = 0.06 + 0.30 * (1 - v)
    scene[..., 0] = sky * 0.75
    scene[..., 1] = sky * 0.88
    scene[..., 2] = sky * 1.15
    hills = v > (0.52 + 0.10 * np.sin(xx / W * 5.1))
    scene[hills] = (0.10, 0.13, 0.10)
    ground = v > 0.78
    scene[ground] = (0.20, 0.16, 0.11)
    d2 = ((xx - 0.72 * W) / (0.16 * W)) ** 2 + ((yy - 0.30 * H) / (0.16 * H)) ** 2
    glow = np.clip(1.0 - d2, 0, 1) ** 2
    scene += glow[..., None] * np.array([0.9, 0.7, 0.4], np.float32)
    sun = d2 < 0.16
    scene[sun] = (16.0, 14.5, 12.0)
    lamp = ((xx - 0.22 * W) ** 2 + (yy - 0.66 * H) ** 2) < (0.018 * W) ** 2
    scene[lamp] = (2.5, 2.1, 1.4)
    return scene

SCENE = _make_scene()

def filmic(x):
    """A filmic-style rolloff (Reinhard shoulder): monotonic, rolls
    highlights off instead of clipping them."""
    return np.clip(x * (1.0 + x / 9.0) / (1.0 + x), 0, 1)

def present(scene, peak_scale, ui_level=None):
    """Present the float scene for a display whose highlight headroom
    is peak_scale x the SDR presentation: the scene is exposed so its
    highlights climb with the peak while midtones stay put."""
    return filmic(scene * peak_scale) / filmic(np.float32(peak_scale)) \
        if False else np.clip(filmic(scene * (0.55 + 0.45 * peak_scale)), 0, 1)


# ==================================================================
# BEAT 1 — Promised in Twenty Seventeen
# The 2017 frame: the filmic path diagram with two exit ramps drawn
# and labeled "HDR · 1000 nits" / "HDR · 2000 nits" beside the SDR
# exit.
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        paste(im, present(SCENE, 1.0) * 0.85, (0, 0, W, H))
        g = hdr_gate(t)
        text_a(im, (W / 2, 268), "February 2017 — Unreal Engine 4.15", FB(52), FG, g, anchor="mm")
        text_a(im, (W / 2, 336), "a film curve at the heart of every Unreal game",
               FR(27), MUT, g, anchor="mm")
    elif t < a[3]:
        u = ease_out((t - a[1]) / 0.8)
        paste(im, present(SCENE, 1.0), (60, 210, 400, 470))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (60, 210, 400, 470))
        label(im, 230, 505, "the scene — linear, unclipped", u, 20)
        arrow(dr, (420, 340), (520, 340), fill=mix(BG, MUT, u))
        _chip(im, dr, (530, 275, 770, 405), "Filmic", "tone mapper", u, GOLD)
        exits = [("SDR", "the standard screen", CYAN, 190),
                 ("HDR · 1000 nits", "route prepared", GREEN, 340),
                 ("HDR · 2000 nits", "route prepared", GOLD, 490)]
        for name, sub, col, cy in exits:
            arrow(dr, (790, 340), (880, cy), fill=mix(BG, MUT, u))
            _chip(im, dr, (890, cy - 52, 1220, cy + 52), name, sub, u, col)
    elif t < a[4]:
        # the curve itself: rolloff vs the clip it replaced
        u = ease_out((t - a[3]) / 0.8)
        panel_box(dr, (240, 150, 1040, 520), fill=mix(BG, PANEL, u),
                  edge=mix(BG, EDGE, u))
        x0, y0, x1, y1 = 330, 470, 970, 210
        dr.line((x0, y0, x1, y0), fill=mix(BG, MUT, u), width=2)
        dr.line((x0, y0, x0, y1), fill=mix(BG, MUT, u), width=2)
        xs = np.linspace(0, 4, 160)
        pts_f = [(x0 + (x1 - x0) * x / 4, y0 - (y0 - y1) * float(filmic(np.float32(x * 2.2))))
                 for x in xs]
        pts_c = [(x0 + (x1 - x0) * x / 4, y0 - (y0 - y1) * min(x / 2.2, 1.0))
                 for x in xs]
        dr.line(pts_c, fill=mix(BG, RED, u), width=3)
        dr.line(pts_f, fill=mix(BG, GOLD, u), width=4)
        label(im, 830, 250, "the filmic curve — rolls off", u, 21, GOLD)
        label(im, 830, 300, "the old curve — clips", u, 21, RED)
        text_a(im, (W / 2, 580), "headroom the curve was preserving",
               FR(25), MUT, u, anchor="mm")
    else:
        u = ease((t - a[4]) / 1.2)
        paste(im, present(SCENE, 1.6), (0, 0, W, H))
        _paste_band(im, u)
        text_a(im, (W / 2, 596), "The SDR picture was never the only destination.",
               FB(31), FG, u, anchor="mm")
    return im


# ==================================================================
# BEAT 2 — Turning On the Bright Output
# Three setting cards (literal cvar names on screen) and a display
# chip that reports its capabilities; the settings clamp to the
# display's closest match: requested 2000 → display 1000 → lands on
# 1000.
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    cards = [("HDR Output", "r.HDR.EnableHDROutput", "ON", GOLD),
             ("Output Device", "r.HDR.Display.OutputDevice", "ST 2084 / scRGB", CYAN),
             ("Color Gamut", "r.HDR.Display.ColorGamut", "Rec. 2020", GREEN)]
    for i, (name, cvar, val, col) in enumerate(cards):
        y0 = 130 + i * 148
        on = a[1 + min(i, 2)] if i < 2 else a[3]
        u = ease_out((t - (a[0] if i == 0 else on)) / 0.7) if t >= (a[0] if i == 0 else on) else 0.0
        if i == 0:
            u = ease_out((t - a[0]) / 0.7)
        box = (60, y0, 700, y0 + 124)
        panel_box(dr, box, fill=mix(BG, PANEL, max(u, 0.25)),
                  edge=mix(BG, col if u > 0.5 else EDGE, 1.0), width=3 if u > 0.5 else 2)
        text_a(im, (92, y0 + 36), name, FB(30), FG, 1.0, anchor="lm")
        text_a(im, (92, y0 + 74), cvar, FR(21), MUT, 1.0, anchor="lm")
        text_a(im, (668, y0 + 62), val, _fit_font(True, 24, val, 300), col, 1.0, anchor="rm")
    # the display chip, reporting itself
    du = ease_out((t - a[3]) / 0.8) if t >= a[3] else 0.0
    if du > 0:
        box = (790, 130, 1220, 300)
        panel_box(dr, box, fill=mix(BG, PANEL, du), edge=mix(BG, CYAN, du), width=3)
        cx = (box[0] + box[2]) / 2
        text_a(im, (cx, box[1] + 42), "The Connected Display", FB(26), FG, du, anchor="mm")
        text_a(im, (cx, box[1] + 88), "reports: up to 1000 nits", FB(28), CYAN, du, anchor="mm")
        text_a(im, (cx, box[1] + 128), "Game User Settings clamp to the closest match",
               _fit_font(False, 19, "Game User Settings clamp to the closest match", 400), MUT, du, anchor="mm")
    # the clamp: requested 2000 travels and lands on 1000
    if t >= a[4]:
        u = ease((t - a[4]) / max(seg_dur(2) - a[4] - 1.0, 1.0))
        y = 640
        dr.line((140, y, 1140, y), fill=MUT, width=3)
        for x, lab, col in ((140, "SDR", CYAN), (640, "1000 nits", GREEN),
                            (1140, "2000 nits", GOLD)):
            dr.line((x, y - 12, x, y + 12), fill=col, width=4)
            text_a(im, (x, y - 38), lab, FB(23), col, 1.0, anchor="mm")
        req_x = 1140 - (1140 - 640) * u
        dr.ellipse((req_x - 13, y - 13, req_x + 13, y + 13), fill=GOLD, outline=FG, width=2)
        text_a(im, (req_x, y + 42), "requested 2000" if u < 0.98 else "setting: 1000",
               FB(23), GOLD, 1.0, anchor="mm")
        if u >= 0.98:
            text_a(im, (W / 2, 520), "the closest match the display supports",
                   FR(25), MUT, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 3 — Two Encodings for Bright
# Both encodings computed on one brightness ramp. PQ: the real
# ST 2084 rational function — code value against absolute nits, the
# codes concentrated at the dark end. scRGB: a straight linear float
# line running past 1.
# ==================================================================
_M1, _M2 = 0.1593017578125, 78.84375
_C1, _C2, _C3 = 0.8359375, 18.8515625, 18.6875

def pq_encode(nits):
    """ST 2084 (PQ) code value for an absolute luminance in nits."""
    ln = np.clip(np.asarray(nits, dtype=np.float64) / 10000.0, 0, 1)
    lp = ln ** _M1
    return (( _C1 + _C2 * lp) / (1.0 + _C3 * lp)) ** _M2

def pq_decode(code):
    """Absolute nits for an ST 2084 (PQ) code value."""
    cp = np.clip(np.asarray(code, dtype=np.float64), 1e-9, 1) ** (1.0 / _M2)
    ln = np.maximum(cp - _C1, 0) / np.maximum(_C2 - _C3 * cp, 1e-9)
    return 10000.0 * ln ** (1.0 / _M1)

def _ramp(n=512):
    """One brightness ramp, scene values 0..4 (log-spaced for the
    plot so both encodings can be read on the same axis)."""
    return np.logspace(-2, np.log10(4.0), n)

def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    ramp = _ramp()
    # --- left panel: PQ ---
    u1 = ease_out((t - a[1]) / 0.8) if t >= a[1] else 0.0
    if u1 > 0:
        panel_box(dr, (50, 120, 615, 560), fill=mix(BG, PANEL, u1),
                  edge=mix(BG, GOLD, u1), width=3)
        text_a(im, (332, 158), "ST 2084 — PQ · Rec. 2020", FB(25), GOLD, u1, anchor="mm")
        # ramp strip encoded in PQ, displayed by its nit value
        codes = pq_encode(ramp / 4.0 * 10000.0 * 0 + ramp * 250.0)  # ramp to 1000 nits
        strip = np.repeat(np.clip(codes, 0, 1)[None, :, None], 34, axis=0)
        strip = np.repeat(strip, 3, axis=2) * np.array([1.0, 0.95, 0.85])
        paste(im, strip.astype(np.float32), (80, 185, 585, 219))
        outline_box(dr, (80, 185, 585, 219))
        # curve: code (y) against log nits (x)
        x0, y0, x1, y1 = 110, 500, 555, 250
        dr.line((x0, y0, x1, y0), fill=mix(BG, MUT, u1), width=2)
        dr.line((x0, y0, x0, y1), fill=mix(BG, MUT, u1), width=2)
        nits = np.logspace(0, 4, 200)
        pts = [(x0 + (x1 - x0) * (np.log10(n) / 4.0),
                y0 - (y0 - y1) * float(pq_encode(np.array([n]))[0])) for n in nits]
        dr.line(pts, fill=mix(BG, GOLD, u1), width=4)
        for n, lab in ((1, "1"), (100, "100"), (10000, "10,000 nits")):
            x = x0 + (x1 - x0) * (np.log10(n) / 4.0)
            text_a(im, (x, y0 + 24), lab, FR(17), MUT, u1, anchor="mm")
        half = float(pq_decode(np.array([0.5]))[0])
        text_a(im, (332, 535), f"code 0.5 ≈ {half:.0f} nits — codes crowd the dark end",
               _fit_font(False, 18, f"code 0.5 ≈ {half:.0f} nits — codes crowd the dark end", 520),
               MUT, u1, anchor="mm")
    # --- right panel: scRGB ---
    u2 = ease_out((t - a[2]) / 0.8) if t >= a[2] else 0.0
    if u2 > 0:
        panel_box(dr, (665, 120, 1230, 560), fill=mix(BG, PANEL, u2),
                  edge=mix(BG, CYAN, u2), width=3)
        text_a(im, (947, 158), "scRGB — Linear Floating Point", FB(25), CYAN, u2, anchor="mm")
        strip = np.repeat(np.clip(ramp / 4.0, 0, 1)[None, :, None], 34, axis=0)
        strip = np.repeat(strip, 3, axis=2) * np.array([0.9, 0.97, 1.0])
        paste(im, strip.astype(np.float32), (695, 185, 1200, 219))
        outline_box(dr, (695, 185, 1200, 219))
        x0, y0, x1, y1 = 725, 500, 1170, 250
        dr.line((x0, y0, x1, y0), fill=mix(BG, MUT, u2), width=2)
        dr.line((x0, y0, x0, y1), fill=mix(BG, MUT, u2), width=2)
        # the straight line: value against scene value, running past 1
        pts = [(x0 + (x1 - x0) * s / 4.0, y0 - (y0 - y1) * min(s, 2.5) / 2.5)
               for s in np.linspace(0, 4, 120)]
        dr.line(pts, fill=mix(BG, CYAN, u2), width=4)
        y_one = y0 - (y0 - y1) * (1.0 / 2.5)
        dr.line((x0, y_one, x1, y_one), fill=mix(BG, RED, u2), width=2)
        text_a(im, (x1 - 6, y_one - 18), "1.0", FB(19), RED, u2, anchor="rm")
        for s, lab in ((0, "0"), (2, "2"), (4, "4 — scene value")):
            x = x0 + (x1 - x0) * s / 4.0
            text_a(im, (x, y0 + 24), lab, FR(17), MUT, u2, anchor="mm")
        text_a(im, (947, 535), "no curve — the values run straight past one",
               _fit_font(False, 18, "no curve — the values run straight past one", 520),
               MUT, u2, anchor="mm")
    if t >= a[3]:
        u = ease_out((t - a[3]) / 0.8)
        text_a(im, (332, 640), "light as an address on a scale", FB(24), GOLD, u, anchor="mm")
    if t >= a[4]:
        u = ease_out((t - a[4]) / 0.8)
        text_a(im, (947, 640), "the numbers themselves", FB(24), CYAN, u, anchor="mm")
    if t < a[1]:
        text_a(im, (W / 2, 330), "Two Encodings for Bright", FB(44), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 385), "they disagree about what a number means",
               FR(25), MUT, hdr_gate(t), anchor="mm")
    return im


# ==================================================================
# BEAT 4 — One Scene, Every Player's Screen
# The same float scene shipped to three player screens: an SDR
# monitor and 1000-nit / 2000-nit TVs. The UI bar rides at the same
# reference-white height on both HDR screens while the highlight
# marker climbs with each screen's peak.
# ==================================================================
def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    screens = [("SDR Monitor", 1.0, CYAN, a[2]),
               ("HDR TV · 1000 Nits", 2.2, GREEN, a[3]),
               ("HDR TV · 2000 Nits", 3.6, GOLD, a[3])]
    for i, (name, peak, col, start) in enumerate(screens):
        x0 = 50 + i * 410
        box = (x0, 170, x0 + 360, 440)
        u = ease_out((t - start) / 0.8) if t >= start else 0.0
        if u <= 0:
            continue
        climb = ease((t - a[3]) / 2.0) if t >= a[3] else 0.0
        disp = present(SCENE, 1.0 + (peak - 1.0) * climb)
        paste(im, disp, box)
        dr = ImageDraw.Draw(im)
        outline_box(dr, box, edge=mix(BG, col, u), width=3)
        label(im, x0 + 180, 478, name, u, 22, col)
        # the UI bar: same reference-white height on every screen
        if t >= a[4]:
            uu = ease_out((t - a[4]) / 0.7)
            bar_y = box[3] - 52
            dr.rounded_rectangle((box[0] + 22, bar_y, box[0] + 190, bar_y + 26), 6,
                                 fill=mix(BG, (235, 235, 230), uu))
            text_a(im, (box[0] + 32, bar_y + 13), "UI", FB(19), (20, 20, 26), uu, anchor="lm")
            # the highlight marker climbs with the peak, the bar does not
            top = box[1] + 18
            mark_y = bar_y - (bar_y - top) * clamp((peak - 1.0) / 2.6) * climb
            dr.line((box[2] - 58, bar_y, box[2] - 58, mark_y), fill=mix(BG, col, uu), width=4)
            dr.ellipse((box[2] - 66, mark_y - 8, box[2] - 50, mark_y + 8),
                       fill=mix(BG, col, uu), outline=FG, width=1)
    if t < a[2]:
        paste(im, present(SCENE, 1.0), (340, 150, 940, 480))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (340, 150, 940, 480))
        g = hdr_gate(t)
        text_a(im, (W / 2, 545), "one game — one scene, shipped whole",
               FB(28), FG, g, anchor="mm")
        if t >= a[1]:
            for (fx, fy), lab in (((0.72, 0.30), "16.0"), ((0.22, 0.66), "2.5"),
                                  ((0.45, 0.88), "0.2")):
                text_a(im, (340 + fx * 600, 150 + fy * 330), lab, FB(22), GOLD,
                       ease_out((t - a[1]) / 0.6), anchor="mm")
    if t >= a[4]:
        _paste_band(im, ease_out((t - a[4]) / 0.8))
        text_a(im, (W / 2, 596), "the interface rides at reference white — the highlights climb",
               _fit_font(True, 27, "the interface rides at reference white — the highlights climb", 1150),
               FG, ease_out((t - a[4]) / 0.8), anchor="mm")
    if t >= a[5]:
        text_a(im, (W / 2, 668), "Next: What is SDR in Unity?",
               FB(25), GOLD, ease_out((t - a[5]) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("UNREAL-ENGINE-HDR CLIPS DONE")
