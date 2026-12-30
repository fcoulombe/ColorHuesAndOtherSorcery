"""Animated clips for the Metamerism episode — What is Metamerism? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
Dec 20, 2026 (Ep92 of the 108-episode order). Four beats rendered at
FULL segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.
The cinematic swatch plate carries beat 1: the daylight plate is
re-graded warm in code for the hallway-bulb phase, and the drawn
swatch pair over it shows the one swatch shifting green — the
plate itself is a scene plate, the pair is the evidence. The rest
is genuinely diagrammatic and stays drawn: spectra collapsing to
three numbers, reflectance curves multiplied by two illuminants
(the flat reference and a spiky LED), and two observer sensitivity
sets. All curves are schematic shapes; no numeric values beyond
the narration's own are printed.

PIL + numpy + stdlib only (the Mac build must run this). Plates are
read through the PlateReader below and ping-ponged so there is no
loop join.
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
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.61, 2: 0.61, 3: 0.61}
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
    """One centered band line, font shrunk until it fits the frame."""
    sz = size
    while sz > 17 and tw(F(FB, sz), s) > max_w:
        sz -= 1
    text_a(im, (W / 2, y), s, F(FB, sz), FG, alpha, anchor="mm")


def tw(font, text):
    return _scratch.textlength(text, font=font)

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

def disp_col(light, scale=8.0):
    return tuple(int(255 * clamp(c / scale)) for c in light)


# ------------------------------------------------------------------
# Generated cinematic plates (Dec 14, 2026 rework, following the
# Ep20 pattern): generated clips in clips/ carry the beats' scene
# phases, read through a PlateReader (ffmpeg rawvideo pipe — PIL +
# numpy + stdlib only, so the Mac build runs this unchanged).
# Programmatic overlays carry the information on top.
class PlateReader:
    """Sequential frame source for one plate clip.

    The render loop asks for frames in increasing source-time order,
    so frames are streamed from an ffmpeg rawvideo pipe and only ever
    read forward. From `tail_from` seconds on, every frame read is
    also cached in memory: looped / ping-ponged tails jump back
    inside that window, and the cache serves those jumps (a pipe
    cannot rewind). Asking for a time before the stream head, outside
    the cache, restarts the pipe.
    """

    def __init__(self, path, tail_from=None):
        self.path = path
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=avg_frame_rate,width,height",
             "-show_entries", "format=duration", "-of", "json", path],
            capture_output=True, text=True)
        info = json.loads(out.stdout)
        st = info["streams"][0]
        self.w, self.h = int(st["width"]), int(st["height"])
        try:
            num, den = st["avg_frame_rate"].split("/")
            self.fps = float(num) / float(den)
        except Exception:
            self.fps = 24.0
        if not (1.0 < self.fps < 120.0):
            self.fps = 24.0
        self.n = max(1, int(round(float(info["format"]["duration"])
                                  * self.fps)))
        self.tail_idx = None if tail_from is None \
            else int(round(tail_from * self.fps))
        self.cache = {}
        self.proc = None
        self.next_idx = 0
        self.cur_idx = -1
        self.cur_img = None

    def _start(self):
        if self.proc is not None:
            try:
                self.proc.kill()
            except Exception:
                pass
        self.proc = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-i", self.path, "-f", "rawvideo",
             "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.next_idx = 0
        self.cur_idx = -1
        self.cur_img = None

    def _read_next(self):
        raw = self.proc.stdout.read(self.w * self.h * 3)
        if len(raw) < self.w * self.h * 3:
            return None
        img = Image.frombytes("RGB", (self.w, self.h), raw)
        idx = self.next_idx
        self.next_idx += 1
        self.cur_idx, self.cur_img = idx, img
        if self.tail_idx is not None and idx >= self.tail_idx:
            self.cache[idx] = img
        return img

    def frame(self, src_t):
        idx = max(0, min(self.n - 1, int(round(src_t * self.fps))))
        if idx in self.cache:
            return self.cache[idx]
        if idx == self.cur_idx:
            return self.cur_img
        if self.proc is None or idx < self.next_idx:
            self._start()
        while self.next_idx <= idx:
            if self._read_next() is None:
                break
        return self.cur_img


_PLATES = {}


def _plate(name, tail_from=None):
    if name not in _PLATES:
        _PLATES[name] = PlateReader(os.path.join(CLIPS, name), tail_from)
    return _PLATES[name]


def _bottom_band():
    """Soft black gradient band across the lower frame: transparent
    above y=515, ramping to alpha 120 by y=575, holding to y=640,
    feathering out by y=675. Keeps lower-frame overlay text legible
    over bright plate footage."""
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


def _wrong_frame(img):
    """A full plate frame read wrong — the wrong_arr treatment (red
    off, brightness off, saturated color muted) applied to footage:
    the same numbers, misunderstood."""
    a = np.asarray(img.convert("RGB")).astype(np.float32) / 255.0
    lum = (a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32))[..., None]
    a = lum + (a - lum) * 0.55
    a[..., 0] *= 0.72
    a = a * 0.92 + 0.10
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), "RGB")


def _top_band():
    """Soft black gradient band across the TOP of the frame (mirror
    of BAND): alpha 110 at the top edge, feathering out by y=200.
    The probe plate's orbit swings bright sky and sun flare through
    the title zone; the band keeps the title legible throughout."""
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 70:
            a = 1.0
        elif y < 200:
            a = 1.0 - (y - 70) / 130.0
        else:
            a = 0.0
        prof[y] = a * 110.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")


TOPBAND = _top_band()


def _paste_top_band(im, a):
    if a <= 0:
        return
    band = TOPBAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))


def _paste_band(im, a):
    """Composite the shared BAND onto im at global alpha a."""
    if a <= 0:
        return
    band = BAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))

# ==================================================================

_TJ = None


def word_start(idx, s, w):
    """Fitted onset of DISPLAY word w of sentence s (0-based) of beat
    idx (1-based), from timings.json word_starts — used to land the
    format-name chips (RGBA16F / OpenEXR / scRGB / ACES) on the
    spoken word, per the series chip rule."""
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]


def _pingpong(t, rate):
    u = (t * rate) % 20.0
    return u if u <= 10.0 else 20.0 - u


def _fit(text, size, max_w, path=FB):
    """Shrink a font size until `text` fits `max_w` px (audit fix:
    chip/card labels were drawn wider than their boxes)."""
    sz = size
    while sz > 12 and tw(F(path, sz), text) > max_w:
        sz -= 1
    return sz


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    max_w = box[2] - box[0] - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title, F(FB, _fit(title, 30, max_w)),
               title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, F(FR, _fit(sub, 19, max_w, FR)),
               MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, F(FB, _fit(title, 32, max_w)),
               title_col, alpha, anchor="mm")



# ==================================================================
# Shared drawing helpers for this episode — spectra, reflectance
# curves, and the warm grade that turns the daylight plate into
# the hallway-bulb version of the same scene
# ==================================================================
def _fade(t, t0, d=0.6):
    return ease((t - t0) / d)


def _warm(img):
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    a[..., 0] = np.clip(a[..., 0] * 1.22 + 14, 0, 255)
    a[..., 1] = np.clip(a[..., 1] * 1.02, 0, 255)
    a[..., 2] = np.clip(a[..., 2] * 0.62, 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGB").convert("RGBA")


def _curve(dr, x0, x1, yb, amp, fn, col, u, width=6, n=90):
    pts = [(x0 + (x1 - x0) * i / (n - 1), yb - amp * fn(i / (n - 1)))
           for i in range(n)]
    k = max(2, int(n * clamp(u)))
    dr.line(pts[:k], fill=col, width=width, joint="curve")


def _spec_a(u):
    import math as _m
    return clamp(0.30 + 0.45 * _m.exp(-((u - 0.30) ** 2) / 0.012)
                 + 0.30 * _m.exp(-((u - 0.62) ** 2) / 0.03)
                 + 0.16 * _m.sin(u * 20.0))


def _spec_b(u):
    import math as _m
    return clamp(0.34 + 0.20 * _m.exp(-((u - 0.22) ** 2) / 0.02)
                 + 0.52 * _m.exp(-((u - 0.48) ** 2) / 0.008)
                 + 0.34 * _m.exp(-((u - 0.80) ** 2) / 0.015))


def _refl_a(u):
    import math as _m
    return clamp(0.42 + 0.30 * _m.sin(u * 6.5 + 0.6)
                 + 0.14 * _m.sin(u * 15.0))


def _refl_b(u):
    import math as _m
    return clamp(0.42 + 0.30 * _m.sin(u * 6.5 + 0.6 + 1.9)
                 + 0.14 * _m.sin(u * 15.0 + 2.2)) * 0.96 + 0.02


def _illum_flat(u):
    return 0.78


def _illum_spiky(u):
    import math as _m
    v = 0.16
    for c, w, a in ((0.16, 0.010, 0.80), (0.38, 0.006, 0.95),
                    (0.55, 0.008, 0.70), (0.78, 0.012, 0.55)):
        v += a * _m.exp(-((u - c) ** 2) / (2 * w * w))
    return clamp(v)


# ==================================================================
# BEAT 1 — The Match That Wasn't
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    pr = _plate("plate-swatches.mp4", tail_from=0.0)
    base = pr.frame(_pingpong(t, 0.45)).convert("RGBA")
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    if t < A[2]:
        im.paste(base, (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        _paste_band(im, ease(t / 0.8))
        text_a(im, (W / 2, 636), "A matched pair — measured the same, ΔE of zero",
               f_lab, FG, ease(t / 0.8), anchor="mm")
        if t >= A[1]:
            _chip(im, dr, (880, 96, 1210, 188), "Under daylight", "A perfect match",
                  _fade(t, A[1]))
        return im
    if t < A[6]:
        wu = ease(clamp((t - A[2]) / 2.2))
        warm = _warm(base.convert("RGB"))
        im.paste(Image.blend(base.convert("RGB"),
                             warm.convert("RGB"), wu).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, 1.0)
        _paste_band(im, 1.0)
        a = _fade(t, A[2])
        # the pair, drawn as the episode's own evidence: one shifts
        sw1 = mix((104, 112, 96), (104, 112, 96), 1.0)
        sw2 = mix((104, 112, 96), (96, 142, 84), wu)
        dr.rounded_rectangle([390, 556, 590, 616], 8, fill=sw1)
        dr.rounded_rectangle([690, 556, 890, 616], 8, fill=sw2)
        text_a(im, (W / 2, 520), "Under the warm hallway light — one swatch is greener",
               f_lab, FG, a, anchor="mm")
        if t >= A[5]:
            text_a(im, (W / 2, 120), "The match itself was conditional — and the condition expired",
                   f_big, GOLD, _fade(t, A[5]), anchor="mm")
        return im
    text_a(im, (110, 84), "Metamers — different spectra, the same three numbers",
           f_big, FG, _fade(t, A[6]))
    x0, x1, yb = 170, 1110, 480
    dr.line([x0, yb, x1, yb], fill=MUT, width=2)
    _curve(dr, x0, x1, yb, 210, _spec_a, CYAN, _fade(t, A[6], 1.2))
    _curve(dr, x0, x1, yb, 210, _spec_b, GOLD, _fade(t, A[6], 1.6))
    text_a(im, (x0, yb + 26), "380", f_sm, MUT, _fade(t, A[6]), anchor="mm")
    text_a(im, (x1, yb + 26), "780", f_sm, MUT, _fade(t, A[6]), anchor="mm")
    if t >= A[7]:
        a = _fade(t, A[7])
        dr.line([640, 520, 640, 566], fill=mix(BG, FG, a), width=3)
        text_a(im, (W / 2, 606), "Same eye response — same X · Y · Z",
               f_lab, FG, a, anchor="mm")
    if t >= A[8]:
        text_a(im, (W / 2, 662),
               "The same answer to one question — asked under one light, by one observer",
               f_sm, MUT, _fade(t, A[8]), anchor="mm")
    return im


# ==================================================================
# BEAT 2 — Three Numbers Cannot Hold a Spectrum
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 20)
    text_a(im, (110, 84), "A spectrum is a long list — hundreds of values",
           f_big, FG, _fade(t, A[0]))
    if t < A[4]:
        # the bar list of a spectrum
        import math as _m
        nb = 46
        for i in range(nb):
            u = i / (nb - 1)
            hgt = 300 * _spec_a(u)
            x = 130 + i * 22
            col = (int(120 + 120 * u), int(200 - 130 * abs(u - 0.45)),
                   int(230 - 170 * u))
            a = _fade(t, A[1], 0.2 + i * 0.012)
            dr.rectangle([x, 470 - hgt, x + 14, 470], fill=mix(BG, col, a))
        dr.line([120, 470, 1160, 470], fill=MUT, width=2)
        if t >= A[2]:
            a = _fade(t, A[2])
            for i, (lab, col) in enumerate((("L", RED), ("M", GREEN), ("S", BLUE))):
                cx = 430 + i * 150
                dr.polygon([(cx, 540), (cx + 54, 540), (cx + 27, 586)],
                           fill=mix(BG, col, a))
            text_a(im, (W / 2, 640), "Three cone types — three weighted sums",
                   f_lab, FG, a, anchor="mm")
        if t >= A[3]:
            a = _fade(t, A[3])
            for i, v in enumerate(("X", "Y", "Z")):
                _chip(im, dr, (380 + i * 150, 250, 500 + i * 150, 330), v, "", a)
            text_a(im, (1010, 290), "", f_lab, FG, 0)
        return im
    if t < A[7]:
        a = _fade(t, A[4])
        text_a(im, (W / 2, 170), "Infinitely many spectra land on the same three sums",
               f_lab, FG, a, anchor="mm")
        for k, fn in enumerate((_spec_a, _spec_b, _refl_a)):
            _curve(dr, 240, 1040, 430, 170, fn,
                   (CYAN, GOLD, GREEN)[k], _fade(t, A[4], 0.5 + k * 0.4))
        dr.line([240, 430, 1040, 430], fill=MUT, width=2)
        for i in range(3):
            cx = 520 + i * 120
            dr.ellipse([cx, 486, cx + 26, 512],
                       fill=(RED, GREEN, BLUE)[i])
        text_a(im, (W / 2, 560), "Metamers are those collisions", f_lab, GOLD,
               _fade(t, A[5]) if t >= A[5] else 0, anchor="mm")
        if t >= A[6]:
            text_a(im, (W / 2, 616), "The guaranteed by-product of seeing in three channels",
                   f_sm, MUT, _fade(t, A[6]), anchor="mm")
        return im
    text_a(im, (W / 2, 190), "A screen never reproduces the sunset's spectrum",
           f_big, FG, _fade(t, A[7]), anchor="mm")
    a = _fade(t, A[8]) if t >= A[8] else 0.0
    if a > 0:
        y = 300
        for i, (lab, col) in enumerate((("R", RED), ("G", GREEN), ("B", BLUE))):
            dr.rectangle([340, y, 340 + int(520 * (0.85 - i * 0.18)), y + 40],
                         fill=mix(BG, col, a))
            text_a(im, (310, y + 20), lab, f_lab, FG, a, anchor="rm")
            y += 66
        text_a(im, (W / 2, 540), "Three lamps, mixed until their three numbers match the sunset's",
               f_lab, FG, a, anchor="mm")
    if t >= A[9]:
        text_a(im, (W / 2, 620), "Every photograph, every display, every print is a metameric match",
               f_lab, GOLD, _fade(t, A[9]), anchor="mm")
    if t >= A[10]:
        text_a(im, (W / 2, 664), "— as long as nobody changes the question",
               f_sm, MUT, _fade(t, A[10]), anchor="mm")
    return im


# ==================================================================
# BEAT 3 — Change the Light
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 20)
    text_a(im, (110, 84), "A surface's color: reflectance × the light falling on it",
           f_big, FG, _fade(t, A[0]))
    test = t >= A[3]
    illum = _illum_spiky if test else _illum_flat
    a = _fade(t, A[1]) if t >= A[1] else _fade(t, A[0])
    # two reflectance curves
    _curve(dr, 150, 620, 330, 120, _refl_a, CYAN, a)
    _curve(dr, 150, 620, 330, 120, _refl_b, GOLD, a)
    dr.line([150, 330, 620, 330], fill=MUT, width=2)
    text_a(im, (385, 366), "Two reflectance curves — different fingerprints",
           f_sm, MUT, a, anchor="mm")
    # the illuminant
    _curve(dr, 700, 1130, 330, 120, illum, FG, a)
    dr.line([700, 330, 1130, 330], fill=MUT, width=2)
    text_a(im, (915, 366), "The test LED — gaps in its spectrum" if test
           else "The reference light", f_sm, MUT, a, anchor="mm")
    text_a(im, (640, 300), "×", F(FB, 44), FG, a, anchor="mm")
    # the products
    pa = lambda u: _refl_a(u) * illum(u)
    pb = lambda u: _refl_b(u) * illum(u)
    _curve(dr, 150, 620, 560, 130, pa, CYAN, a)
    _curve(dr, 150, 620, 560, 130, pb, GOLD, a)
    dr.line([150, 560, 620, 560], fill=MUT, width=2)
    if not test:
        text_a(im, (385, 620), "Same three numbers — a match", f_lab, GREEN,
               a, anchor="mm")
    else:
        # Audit fix (beat 3, 42.1s/82.8s): the line was centre-anchored
        # at x=385, wider than the left zone, so it clipped at the left
        # frame edge; and it stayed live under the CIE index card that
        # lands at A[6] in the same bottom zone. Now: centred on the
        # full frame, shrunk to fit inside it, and gated — it fades
        # out during A[5], clear before the card lands at A[6].
        ra = _fade(t, A[3])
        if t >= A[5]:
            ra *= 1.0 - _fade(t, A[5], 0.8)
        if ra > 0:
            s_red = ("The hidden differences are multiplied by "
                     "light that is there")
            text_a(im, (W / 2, 620), s_red,
                   F(FB, _fit(s_red, 24, W - 110)), RED, ra, anchor="mm")
    if t >= A[4]:
        text_a(im, (915, 470), "Illuminant metamerism", F(FB, 28), RED,
               _fade(t, A[4]), anchor="mm")
        text_a(im, (915, 512), "The daily enemy of anyone who matches materials",
               f_sm, MUT, _fade(t, A[4]), anchor="mm")
    if t >= A[6]:
        aa = _fade(t, A[6])
        box = (700, 556, 1130, 640)
        panel_box(dr, box, fill=mix(BG, PANEL, aa), edge=mix(BG, EDGE, aa))
        # Audit fix (beat 3, 82.8s): both card lines are shrunk to
        # fit inside the card (the sub-line ran past the card's right
        # border to the frame edge).
        card_w = box[2] - box[0] - 24
        s_title = "The CIE special metamerism index"
        s_sub1 = "Recompute under a test light —"
        s_sub2 = "report the ΔE that appears"
        text_a(im, (915, 580), s_title, F(FR, _fit(s_title, 20, card_w, FR)),
               FG, aa, anchor="mm")
        text_a(im, (915, 604), s_sub1, F(FR, _fit(s_sub1, 19, card_w, FR)),
               MUT, aa, anchor="mm")
        text_a(im, (915, 626), s_sub2, F(FR, _fit(s_sub2, 19, card_w, FR)),
               MUT, aa, anchor="mm")
    if t >= A[7]:
        _chip(im, dr, (700, 648, 915, 712), "Low index", "", _fade(t, A[7]))
    if t >= A[8]:
        _chip(im, dr, (925, 648, 1130, 712), "High index", "", _fade(t, A[8]))
    if t >= A[9]:
        text_a(im, (90, 652), "A second condition is not in the light…",
               f_lab, GOLD, _fade(t, A[9]), anchor="lm")
    if t >= A[10]:
        text_a(im, (90, 688), "It is in the viewer.", f_lab, GOLD,
               _fade(t, A[10]), anchor="lm")
    return im


# ==================================================================
# BEAT 4 — Change the Eyes
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 20)
    if t < A[3]:
        text_a(im, (110, 84), "No two people carry the same three cone sensitivities",
               f_big, FG, _fade(t, A[0]))
        # two slightly different sensitivity triples
        for row, (dy, shift, lab) in enumerate(
                ((0, 0.0, "Observer one"), (210, 0.03, "Observer two"))):
            yb = 400 + dy
            dr.line([170, yb, 800, yb], fill=MUT, width=2)
            for kind, col, c0 in (("s", BLUE, 0.24), ("m", GREEN, 0.47),
                                  ("l", RED, 0.60)):
                import math as _m
                fn = lambda u, c=c0 + shift, k=kind: clamp(
                    _m.exp(-((u - c) ** 2) / (2 * (0.055 if k != "m" else 0.085) ** 2)))
                _curve(dr, 170, 800, yb, 120, fn, col, _fade(t, A[0], 0.5 + row * 0.4))
            text_a(im, (850, yb - 60), lab, f_lab, FG, _fade(t, A[0]),
                   anchor="lm")
        if t >= A[1]:
            text_a(im, (W / 2, 668),
                   "The pigments differ slightly · the lens yellows with age · the cone balance varies",
                   f_sm, MUT, _fade(t, A[1]), anchor="mm")
        if t >= A[2]:
            text_a(im, (W / 2, 150), "", f_lab, FG, 0)
        return im
    if t < A[6]:
        a = _fade(t, A[3])
        box = (170, 200, 620, 430)
        panel_box(dr, box, fill=mix(BG, PANEL, a), edge=mix(BG, CYAN, a))
        text_a(im, (395, 262), "The standard observer", F(FB, 28), CYAN, a,
               anchor="mm")
        text_a(im, (395, 316), "The fictional person the whole", f_sm, MUT, a,
               anchor="mm")
        text_a(im, (395, 346), "system measures colors for", f_sm, MUT, a,
               anchor="mm")
        box = (660, 200, 1110, 430)
        panel_box(dr, box, fill=mix(BG, PANEL, a), edge=mix(BG, GOLD, a))
        text_a(im, (885, 262), "Your eyes", F(FB, 28), GOLD, a, anchor="mm")
        text_a(im, (885, 316), "Not him — a different instrument,", f_sm, MUT,
               a, anchor="mm")
        text_a(im, (885, 346), "and neither of you is wrong", f_sm, MUT, a,
               anchor="mm")
        if t >= A[5]:
            text_a(im, (W / 2, 520),
                   "A match certified perfect for him can be a visible miss for you",
                   f_lab, FG, _fade(t, A[5]), anchor="mm")
        return im
    if t < A[7]:
        a = _fade(t, A[6])
        _chip(im, dr, (190, 250, 590, 356), "1931 — the 2° observer", "", a)
        _chip(im, dr, (690, 250, 1090, 356), "1964 — the 10° observer", "", a)
        text_a(im, (W / 2, 430), "Even the standard disagrees with itself",
               f_lab, FG, a, anchor="mm")
        text_a(im, (W / 2, 472), "Field-size metamerism — the same effect in a lab coat",
               f_sm, MUT, a, anchor="mm")
        return im
    text_a(im, (W / 2, 240), "Every match is a three-way contract",
           f_big, FG, _fade(t, A[7]), anchor="mm")
    parts = ["Spectrum", "Light", "Observer"]
    x = 190
    for i, p in enumerate(parts):
        _chip(im, dr, (x, 320, x + 280, 406), p, "", _fade(t, A[8], 0.3 + i * 0.25))
        x += 310
    text_a(im, (W / 2, 470), "It holds only while all three signatures stay on it",
           f_lab, MUT, _fade(t, A[8]), anchor="mm")
    if t >= A[9]:
        text_a(im, (W / 2, 580), "The Paint section mixed pigments to match",
               f_lab, FG, _fade(t, A[9]), anchor="mm")
    if t >= A[10]:
        text_a(im, (W / 2, 636), "Now you know what a match is worth — and what can void it",
               f_lab, GOLD, _fade(t, A[10]), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
