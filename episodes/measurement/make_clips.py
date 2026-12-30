"""Animated clips for the Measurement episode — What is Measurement? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
Dec 20, 2026 (Ep89 of the 108-episode order). Four beats rendered at
FULL segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.
The cinematic lab plate carries the opening; the rest is genuinely
diagrammatic and stays drawn: the three-layer "coat", the three
instrument families side by side, the bipartite matching field and
the standard observer curves (schematic shapes — peak positions and
relative heights follow the CIE 1931 table; no numeric values are
printed), the two field sizes, and the conditions checklist.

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


def _fit_text(im, xy, text, path, size, col, alpha, max_w, anchor="mm"):
    """Center-anchored line shrunk until its measured width fits
    max_w (its panel or the frame) — the Dec 29, 2026 fix for the
    beat-2 card footers and the clipped spiky-spectrum line, whose
    strings were wider than the boxes they were drawn in."""
    sz = size
    while sz > 10 and tw(F(path, sz), text) > max_w:
        sz -= 1
    text_a(im, xy, text, F(path, sz), col, alpha, anchor=anchor)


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
# Shared drawing helpers for this episode
# ==================================================================
def _fade(t, t0, d=0.6):
    return ease((t - t0) / d)


def _curve_pts(x0, x1, ybase, yamp, fn, n=90):
    return [(x0 + (x1 - x0) * i / (n - 1),
             ybase - yamp * fn(i / (n - 1))) for i in range(n)]


def _draw_curve(dr, pts, col, u, width=5):
    k = max(2, int(len(pts) * clamp(u)))
    dr.line(pts[:k], fill=col, width=width, joint="curve")


def _spectrum_fn(seed):
    import math as _m
    def fn(u):
        v = (0.45 + 0.30 * _m.sin(u * 9.0 + seed) * _m.exp(-((u - 0.35) ** 2) / 0.08)
             + 0.28 * _m.exp(-((u - 0.72) ** 2) / 0.02)
             + 0.18 * _m.sin(u * 23.0 + seed * 2.0))
        return clamp(v)
    return fn


def _cmf(u, kind):
    """Schematic CIE 1931 color matching function shapes (peak
    positions and relative heights follow the standard table;
    no numeric values are printed on screen)."""
    import math as _m
    def g(c, w, a):
        return a * _m.exp(-((u - c) ** 2) / (2 * w * w))
    if kind == "x":
        return g(0.24, 0.045, 0.32) + g(0.60, 0.085, 1.00)
    if kind == "y":
        return g(0.475, 0.105, 0.94)
    return g(0.26, 0.05, 1.68) * 0.62


# ==================================================================
# BEAT 1 — Every Number Has an Instrument Behind It
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    if t < A[2]:
        pr = _plate("plate-lab.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        _paste_band(im, ease(t / 0.8))
        text_a(im, (W / 2, 636), "Every color number came out of a measurement",
               f_lab, FG, ease(t / 0.8), anchor="mm")
        return im
    if t < A[6]:
        # the coat: three measurements in one
        text_a(im, (110, 84), "One number — three measurements wearing one coat",
               f_big, FG, _fade(t, A[2]))
        rows = [("The light that arrives", CYAN),
                ("The surface or screen it came from", GOLD),
                ("A model of the eye that receives it", GREEN)]
        y = 190
        for i, (lab, col) in enumerate(rows):
            t0 = A[4] + i * (A[5] - A[4]) / 3.0 if A[5] > A[4] else A[4]
            a = _fade(t, t0)
            if a > 0:
                box = (240, y, 1040, y + 96)
                panel_box(dr, box, fill=mix(BG, PANEL, a),
                          edge=mix(BG, col, a))
                dr.rectangle([240, y, 252, y + 96], fill=mix(BG, col, a))
                text_a(im, (290, y + 48), lab, f_lab, FG, a, anchor="lm")
            y += 122
        if t >= A[5]:
            text_a(im, (W / 2, 620), "Change any of the three — the number changes",
                   f_lab, FG, _fade(t, A[5]), anchor="mm")
        return im
    if t < A[7]:
        text_a(im, (W / 2, H / 2), "This episode takes the coat apart.",
               F(FB, 36), FG, _fade(t, A[6]), anchor="mm")
        return im
    text_a(im, (110, 84), "The paperwork", f_big, FG, _fade(t, A[7]))
    chips = [(A[7], "Three families of instruments",
              "And they do not measure the same thing"),
             (A[8], "One fictional observer",
              "Standing behind every reading"),
             (A[9], "The conditions",
              "The light · the angle · the calibration")]
    y = 176
    for t0, ti, su in chips:
        a = _fade(t, t0)
        if a > 0:
            _chip(im, dr, (240, y, 1040, y + 96), ti, su, a)
        y += 122
    if t >= A[10]:
        _paste_band(im, _fade(t, A[10]))
        text_a(im, (W / 2, 636), "A color measurement is a claim with paperwork",
               f_lab, FG, _fade(t, A[10]), anchor="mm")
    return im


# ==================================================================
# BEAT 2 — Three Instruments, Three Questions
# ==================================================================
def _inst_panel(im, dr, x, title, a):
    box = (x, 150, x + 340, 560)
    panel_box(dr, box, fill=mix(BG, PANEL, a), edge=mix(BG, EDGE, a))
    text_a(im, ((box[0] + box[2]) / 2, 186), title, F(FB, 23),
           FG, a, anchor="mm")


def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 24); f_sm = F(FR, 19)
    # ---- panel 1: tristimulus colorimeter (S0-S3) ----
    a1 = _fade(t, A[0])
    _inst_panel(im, dr, 60, "Tristimulus colorimeter", a1)
    if a1 > 0:
        dr.rounded_rectangle([150, 250, 230, 310], 8, fill=mix(BG, GOLD, a1))
        for i, col in enumerate((RED, GREEN, BLUE)):
            cx = 130 + i * 62
            dr.ellipse([cx, 356, cx + 44, 400], outline=mix(BG, col, a1),
                       width=4)
        text_a(im, (230, 452), "X · Y · Z", F(FB, 30), FG, a1, anchor="mm")
        text_a(im, (230, 492), "Three filters imitate the eye", f_sm, MUT,
               a1, anchor="mm")
        _fit_text(im, (230, 528), "Fast · cheap · compares to a target",
                  FR, 19, MUT, a1, 316)
    if t >= A[3]:
        a = _fade(t, A[3])
        pts = _curve_pts(70, 300, 706, 22, _spectrum_fn(1.7))
        _draw_curve(dr, pts, RED, a, 5)
        text_a(im, (W / 2, 690), "", f_sm, MUT, 0)
        _fit_text(im, (230, 636), "Spiky spectrum — the approximation can fail",
                  FB, 20, RED, a, 440)
    # ---- panel 2: spectrophotometer (S4-S6) ----
    if t >= A[4]:
        a2 = _fade(t, A[4])
        _inst_panel(im, dr, 470, "Spectrophotometer", a2)
        if a2 > 0:
            dr.rounded_rectangle([580, 240, 690, 286], 6,
                                 fill=mix(BG, CYAN, a2))
            u = clamp((t - A[5]) / max(0.1, A[6] - A[5])) if t >= A[5] else 0.0
            pts = _curve_pts(512, 778, 470, 150, _spectrum_fn(0.4))
            _draw_curve(dr, pts, CYAN, u)
            dr.line([512, 470, 778, 470], fill=mix(BG, MUT, a2), width=2)
            _fit_text(im, (645, 500), "Reflectance — wavelength by wavelength",
                      FR, 19, MUT, a2, 316)
            if t >= A[6]:
                text_a(im, (645, 530), "The surface's fingerprint", f_sm,
                       FG, _fade(t, A[6]), anchor="mm")
    # ---- panel 3: spectroradiometer (S7) ----
    if t >= A[7]:
        a3 = _fade(t, A[7])
        _inst_panel(im, dr, 880, "Spectroradiometer", a3)
        if a3 > 0:
            cx, cy = 1050, 268
            for k in range(8):
                import math as _m
                ang = k * _m.pi / 4
                dr.line([cx + 26 * _m.cos(ang), cy + 26 * _m.sin(ang),
                         cx + 40 * _m.cos(ang), cy + 40 * _m.sin(ang)],
                        fill=mix(BG, GOLD, a3), width=3)
            dr.ellipse([cx - 20, cy - 20, cx + 20, cy + 20],
                       outline=mix(BG, GOLD, a3), width=4)
            pts = _curve_pts(922, 1188, 470, 150, _spectrum_fn(2.9))
            _draw_curve(dr, pts, GOLD, _fade(t, A[7], 1.2))
            dr.line([922, 470, 1188, 470], fill=mix(BG, MUT, a3), width=2)
            text_a(im, (1050, 500), "The spectrum of the light itself",
                   f_sm, MUT, a3, anchor="mm")
    if t >= A[8]:
        a = _fade(t, A[8])
        for x, lab in ((230, "Imitates the eye"), (645, "Fingerprints the object"),
                       (1050, "Records the light")):
            text_a(im, (x, 596), lab, f_lab, FG, a, anchor="mm")
    if t >= A[9]:
        text_a(im, (W / 2, 668), "Same laboratory bench — three different questions",
               f_lab, GOLD, _fade(t, A[9]), anchor="mm")
    return im


# ==================================================================
# BEAT 3 — The Observer Who Isn't There
# ==================================================================
def _macron_label(im, x, y, letter, col, a):
    text_a(im, (x, y), letter, F(FB, 30), col, a, anchor="mm")
    w = tw(F(FB, 30), letter)
    dr = ImageDraw.Draw(im)
    dr.line([x - w / 2, y - 24, x + w / 2, y - 24],
            fill=tuple(int(c * a) for c in col), width=3)


def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 20)
    if t < A[1]:
        text_a(im, (W / 2, 300), "Behind every number stands a person",
               f_big, FG, _fade(t, A[0]), anchor="mm")
        text_a(im, (W / 2, 352), "who does not exist.", f_big, GOLD,
               _fade(t, A[0], 1.0), anchor="mm")
        return im
    if t < A[3]:
        # bipartite matching field
        cx, cy, r = 430, 360, 130
        a = _fade(t, A[1])
        dr.ellipse([cx - r, cy - r, cx + r, cy + r], outline=mix(BG, FG, a),
                   width=3)
        dr.pieslice([cx - r, cy - r, cx + r, cy + r], 90, 270,
                    fill=mix(BG, (150, 120, 200), a))
        dr.pieslice([cx - r, cy - r, cx + r, cy + r], 270, 90,
                    fill=mix(BG, (200, 170, 90), a))
        text_a(im, (cx, cy + r + 36), "The matching field — two halves must agree",
               f_sm, MUT, a, anchor="mm")
        for i, col in enumerate((RED, GREEN, BLUE)):
            lx = 760 + i * 130
            dr.ellipse([lx, 300, lx + 54, 354], outline=mix(BG, col, a),
                       width=4)
            dr.line([lx + 27, 327, cx + r + 26, cy], fill=mix(BG, col, a),
                    width=2)
        text_a(im, (890, 262), "Three lamps, mixed", f_sm, MUT, a, anchor="mm")
        if t >= A[2]:
            _chip(im, dr, (700, 470, 1180, 566), "17 observers",
                  "Wright 10 · Guild 7", _fade(t, A[2]))
        return im
    if t < A[5]:
        text_a(im, (110, 84), "The 1931 standard observer", f_big, FG,
               _fade(t, A[3]))
        x0, x1, yb = 170, 1110, 560
        dr.line([x0, yb, x1, yb], fill=MUT, width=2)
        dr.line([x0, yb, x0, 190], fill=MUT, width=2)
        text_a(im, (x0, yb + 26), "380", f_sm, MUT, _fade(t, A[3]),
               anchor="mm")
        text_a(im, (x1, yb + 26), "780", f_sm, MUT, _fade(t, A[3]),
               anchor="mm")
        text_a(im, ((x0 + x1) / 2, yb + 26), "wavelength (nm)", f_sm, MUT,
               _fade(t, A[3]), anchor="mm")
        for j, (kind, col, lab) in enumerate(
                (("z", BLUE, "z"), ("y", GREEN, "y"), ("x", RED, "x"))):
            u = clamp((t - A[3] - j * 0.5) / 1.6)
            pts = _curve_pts(x0, x1, yb, 330, lambda q, k=kind: _cmf(q, k))
            _draw_curve(dr, pts, col, ease(u))
            peak_u = {"z": 0.26, "y": 0.475, "x": 0.60}[kind]
            px = x0 + (x1 - x0) * peak_u
            py = yb - 330 * _cmf(peak_u, kind) - 26
            _macron_label(im, px, py, lab, col, ease(u))
        if t >= A[4]:
            text_a(im, (W / 2, 640),
                   "That observer's every value is computed through those curves",
                   f_lab, FG, _fade(t, A[4]), anchor="mm")
        return im
    if t < A[6]:
        a = _fade(t, A[5])
        dr.ellipse([330, 300, 430, 400], outline=mix(BG, CYAN, a), width=4)
        text_a(im, (380, 446), "2°", F(FB, 30), CYAN, a, anchor="mm")
        text_a(im, (380, 486), "A thumbnail at arm's length", f_sm, MUT, a,
               anchor="mm")
        dr.ellipse([700, 190, 1010, 500], outline=mix(BG, GOLD, a), width=4)
        text_a(im, (855, 446 + 100), "10°", F(FB, 30), GOLD, a, anchor="mm")
        text_a(im, (855, 586), "Wide fields — added in 1964", f_sm, MUT, a,
               anchor="mm")
        text_a(im, (110, 84), "Two field sizes — and they do not always agree",
               f_big, FG, a)
        return im
    text_a(im, (W / 2, 300), "The eye inside every measurement",
               f_big, FG, _fade(t, A[6]), anchor="mm")
    text_a(im, (W / 2, 352), "is an average of seventeen people from the 1920s.",
             f_big, FG, _fade(t, A[6]), anchor="mm")
    if t >= A[7]:
        text_a(im, (W / 2, 470), "Instruments get recalibrated.",
               f_lab, MUT, _fade(t, A[7]), anchor="mm")
    if t >= A[8]:
        text_a(im, (W / 2, 516), "The observer is never replaced.",
               f_lab, GOLD, _fade(t, A[8]), anchor="mm")
    return im


# ==================================================================
# BEAT 4 — Conditions, Calibration, and the Fine Print
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 20)
    if t < A[5]:
        text_a(im, (110, 84), "A measurement travels with its conditions",
               f_big, FG, _fade(t, A[0]))
        rows = [(A[1], "Illuminant", "D65 · tungsten · the light in the room"),
                (A[2], "Observer", "2° · 10°"),
                (A[3], "Geometry", "45°/0° · diffuse/8°"),
                (A[4], "Calibration", "White tile · reference lamp")]
        y = 168
        for t0, k, v in rows:
            a = _fade(t, t0)
            if a > 0:
                box = (150, y, 1130, y + 92)
                panel_box(dr, box, fill=mix(BG, PANEL, a),
                          edge=mix(BG, EDGE, a))
                text_a(im, (196, y + 46), k, F(FB, 26), GOLD, a, anchor="lm")
                text_a(im, (520, y + 46), v, f_lab, FG, a, anchor="lm")
            y += 112
        return im
    if t < A[6]:
        a = _fade(t, A[5])
        for x, lab, verdict, col in (
                (120, "Laboratory A", "“Match”", GREEN),
                (680, "Laboratory B", "“Miss”", RED)):
            box = (x, 220, x + 480, 430)
            panel_box(dr, box, fill=mix(BG, PANEL, a), edge=mix(BG, col, a))
            text_a(im, (x + 240, 280), lab, f_lab, FG, a, anchor="mm")
            text_a(im, (x + 240, 356), verdict, F(FB, 40), col, a, anchor="mm")
        text_a(im, (W / 2, 520), "The same paint — and both laboratories are right",
               f_lab, FG, a, anchor="mm")
        text_a(im, (W / 2, 562), "They answered different questions.", f_lab,
               MUT, a, anchor="mm")
        return im
    if t < A[7]:
        a = _fade(t, A[6])
        text_a(im, (W / 2, 300), "Keep the conditions, and the number is portable",
               f_big, FG, a, anchor="mm")
        text_a(im, (W / 2, 356), "Anyone, anywhere, can rebuild the measurement and check it.",
               f_lab, MUT, a, anchor="mm")
        return im
    text_a(im, (110, 84), "The standard for everything that follows", f_big,
           FG, _fade(t, A[7]))
    chips = ["Quality score", "Color difference", "Gamut percentage"]
    x = 90
    for i, c in enumerate(chips):
        a = _fade(t, A[8], 0.6 + i * 0.2)
        _chip(im, dr, (x, 250, x + 340, 346), c, "", a)
        x += 380
    text_a(im, (W / 2, 430), "Each is a measurement wearing a shorter coat.",
           f_lab, MUT, _fade(t, A[8]), anchor="mm")
    if t >= A[10]:
        _paste_band(im, _fade(t, A[10]))
        text_a(im, (W / 2, 636),
               "What, exactly, was measured — under whose light, and whose eye?",
               f_lab, GOLD, _fade(t, A[10]), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
