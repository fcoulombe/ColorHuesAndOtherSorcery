"""Animated clips for the Contrast episode — What is Contrast?
(1280x720). REWORKED Dec 28, 2026 for the Veiling Glare split
(Ep62, 172-episode order): Beats 1+2 trimmed, original Beat 4
re-homed as Beat 3, original Beat 3 moved to What is Veiling
Glare? Beat 1 opened as a genuine-3D street; REDONE the same day under
the owner's cinematic redirect (Dec 28, 2026, 10:47 EST): Beat 1
is now the episode's Dec 20 photographic street plate graded from
fog to full sun, its ratio measured off the plate; Beat 2 reuses
the same photographic scene under the three lightings as graded
plates. The ratio bars and tone curve stay drawn (genuinely
diagrammatic).

Created Dec 20, 2026, from the owner-approved script draft of
the same day (Ep56 of the 101-episode order). Four beats rendered
at FULL segment length (no looping in the build), 30 fps true
unique frames, timed from the ASR sentence anchors in
timings.json. Cinematic plates carry the scene beats per the
owner's Dec 14, 2026 cinematic-first ruling; programmatic
overlays carry the information; the ratio bars, the source
diagrams, the veiling-glare arithmetic and the tone curve are
genuinely diagrammatic and stay drawn: fog, hard sun and glare
carry the world's ratios. The definition keeps its "working
sense" qualifier on screen, exactly as drafted.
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
TAIL_PAD = {1: 0.36, 2: 0.27}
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


# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate().
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    # shrink-to-fit: title/sub never wider than the box
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(FB, 30, title, max_w), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")


# ==================================================================
# Cinematic plates — the Ep1 register (owner redirect, Dec 28, 2026,
# 10:47 EST: "Can't you just use the cinematic?"). The street is the
# episode's own Dec 20 photographic plate (plate-sunshade.mp4 —
# stone street, tree shade, hard sun), graded in light through three
# lightings of the SAME scene: fog / ordinary / hard sun. The ratio
# shown on screen is MEASURED from the graded plate's own linear
# luminance percentiles each frame — the fog-to-sun change is in the
# photography and its grading, not asserted over a synthetic render.
# The ratio bars and the tone curve stay drawn (diagrammatic).
# ==================================================================
from PIL import ImageFilter  # noqa: E402


def _srgb2lin(a):
    return np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)


# (lift, gamma, desat) per lighting, calibrated on the plate itself:
# the fog grade measures ~12:1, the ordinary grade ~90:1 and the
# native hard-sun plate ~6,500:1 (99.9th / 0.1th linear percentiles).
_GRADE_FOG = (0.33, 2.7, 0.42)
_GRADE_ORD = (0.10, 1.6, 0.80)
_GRADE_SUN = (0.0, 1.0, 1.0)


def _lerp3(u, a, b, c):
    """Piecewise fog(0) -> ordinary(0.5) -> hard sun(1) interpolation."""
    if u < 0.5:
        v = u / 0.5
        return a + (b - a) * v
    v = (u - 0.5) / 0.5
    return b + (c - b) * v


def _grade_params(weather):
    return tuple(_lerp3(weather, f, o, s)
                 for f, o, s in zip(_GRADE_FOG, _GRADE_ORD, _GRADE_SUN))


def _measure_ratio(disp):
    """Luminance ratio of a display-space frame (0..255 float array),
    measured in linear light on a downscaled copy."""
    small = disp[::4, ::4].astype(np.float32) / 255.0
    lum = _srgb2lin(small) @ np.array([0.2126, 0.7152, 0.0722],
                                      dtype=np.float32)
    hi = float(np.percentile(lum, 99.9))
    lo = max(1e-6, float(np.percentile(lum, 0.1)))
    return hi / lo


def graded_street(t, weather, punch=0.0):
    """The photographic street under `weather` (0 fog, 0.5 ordinary,
    1 hard sun). Returns (RGBA frame, measured_ratio). `punch`
    (0..1) is the glint state: a harder grade plus a soft sun glint
    blooming on the sunlit stone — composited into the plate and
    measured with everything else from the finished frame."""
    src = _plate("plate-sunshade.mp4", tail_from=0.0).frame(
        _pingpong(t, 0.45)).convert("RGB")
    lift, gamma, desat = _grade_params(weather)
    gamma *= (1.0 - 0.08 * punch)
    a = np.asarray(src).astype(np.float32) / 255.0
    d = lift + (1.0 - lift) * np.power(np.clip(a, 0.0, 1.0), 1.0 / gamma)
    if desat < 0.999:
        lum = (d @ np.array([0.2126, 0.7152, 0.0722],
                            dtype=np.float32))[..., None]
        d = lum + (d - lum) * desat
    d = np.clip(d, 0.0, 1.0)
    if punch > 0.0:  # sun glint bloom on the sunlit stone, in register
        layer = Image.new("L", (W, H), 0)
        ld = ImageDraw.Draw(layer)
        gx, gy, gr = 655, 320, 120
        ld.ellipse([gx - gr, gy - int(gr * 0.7), gx + gr,
                    gy + int(gr * 0.7)], fill=int(200 * punch))
        layer = layer.filter(ImageFilter.GaussianBlur(45))
        la = np.asarray(layer).astype(np.float32) / 255.0
        warm = np.array([1.0, 0.94, 0.82], dtype=np.float32)
        glow = np.clip(la[..., None] * warm, 0.0, 1.0)
        d = 1.0 - (1.0 - d) * (1.0 - glow)  # screen blend, photographic
    ratio = _measure_ratio(d * 255.0)
    im = Image.fromarray((d * 255.0).astype(np.uint8), "RGB").convert("RGBA")
    return im, ratio


def _fmt_ratio(r):
    if r >= 1000:
        return f"{int(round(r, -2)):,} : 1"
    if r >= 100:
        return f"{int(round(r, -1))} : 1"
    return f"{max(2, int(round(r)))} : 1"
# ==================================================================
# BEAT 1 — The Ratio Itself (cinematic opening: the street measured)
# ==================================================================
def beat1(t):
    A = anchors(1)
    if t < A[2]:
        u = ease(t / max(1.0, A[2] * 0.92))
        im, ratio = graded_street(t, u)
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "A street, fog to full sun — the ratio measured",
               F(FB, 32), FG, hdr_gate(t))
        panel_box(dr, (56, 586, 700, 664))
        text_a(im, (378, 612), f"Measured from the plate: {_fmt_ratio(ratio)}",
               _fit_font(FB, 27, f"Measured from the plate: {_fmt_ratio(ratio)}", 620),
               GOLD, ease(min(1.0, t / 0.8)), anchor="mm")
        text_a(im, (378, 642), "Brightest against darkest, in the plate",
               F(FR, 19), MUT, ease(min(1.0, t / 0.8)), anchor="mm")
        return im
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    panel_box(dr, (70, 96, 1210, 640))
    text_a(im, (W / 2, 158), "In the photographer's working sense",
           F(FB, 42), FG, ease((t - A[2]) / 0.6), anchor="mm")
    text_a(im, (W / 2, 220), "Contrast is a scene's spread — a luminance ratio",
           F(FR, 34), FG, ease((t - A[2] - 0.2) / 0.6), anchor="mm")
    text_a(im, (W / 2, 268), "How many times brighter its brightest is than its darkest",
           F(FR, 26), MUT, ease((t - A[2] - 0.4) / 0.6), anchor="mm")
    dr.rectangle([300, 360, 980, 408], fill=(245, 246, 248, 255))
    dr.rectangle([300, 470, 308, 518], fill=(120, 128, 145, 255))
    text_a(im, (W / 2, 566), "100 : 1      1000 : 1      10,000 : 1",
           F(FB, 36), GOLD, ease((t - A[2] - 0.6) / 0.6), anchor="mm")
    w = word_start(1, 3, 13)
    if t >= w:
        _chip(im, dr, (60, 4, 540, 92), "Weber and Michelson",
              "Difference over an average — for an edge",
              ease((t - w) / 0.6))
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "Dynamic range names a capacity. Contrast names the load it is asked to hold",
                  ease((t - A[7]) / 0.6))
    if t >= A[9]:
        text_a(im, (W / 2, 656), "One is the shelf. The other is what you ask it to hold.",
               F(FB, 32), GOLD, ease((t - A[9]) / 0.6), anchor="mm")
    return im


# ==================================================================
# BEAT 2 — The World's Contrast (same street plate, three lightings)
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    if t >= A[6]:
        dr = ImageDraw.Draw(im)
        for i, (lab, spread) in enumerate((("One hard source", False),
                                           ("The source spread", True))):
            cx = 330 + i * 620
            if spread:
                dr.ellipse([cx - 130, 190, cx + 130, 300], fill=(210, 216, 228, 255))
            else:
                dr.ellipse([cx - 34, 220, cx + 34, 288], fill=(255, 226, 150, 255))
            dr.polygon([(cx - 90, 470), (cx + 90, 470), (cx + 40, 330), (cx - 40, 330)],
                       fill=(90, 98, 116, 255))
            dr.polygon([(cx - 90, 470), (cx, 470), (cx - 40, 330), (cx - 20, 330)],
                       fill=(140, 150, 170, 255))
            text_a(im, (cx, 530), lab, F(FB, 31), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 606), "Spread the source and the gap collapses — a tenth of the ratio",
               F(FR, 29), FG, ease((t - A[6]) / 0.6), anchor="mm")
        return im
    weather = 0.5 * ease((t - A[2]) / 0.8) + 0.5 * ease((t - A[3]) / 0.8)
    punch = clamp(ease((t - A[4]) / 0.8) - ease((t - A[5]) / 0.8))
    im, ratio = graded_street(t, weather, punch)
    dr = ImageDraw.Draw(im)
    text_a(im, (1240, 150), f"Measured: {_fmt_ratio(ratio)}", F(FB, 25), GOLD,
           hdr_gate(t) if t < 3.8 else 1.0, anchor="rm")
    bands = [(1, "A foggy morning — might span ten to one"),
             (2, "An ordinary room, lamp side to shadow side — nearer a hundred to one"),
             (3, "Hard sun with shade in the frame — the count runs into the thousands"),
             (4, "Include the sky, or a glint of sun off chrome — ten thousand to one is nothing unusual"),
             (10, "Contrast is the bill that placement pays")]
    cur = None
    for s, txt in bands:
        if t >= A[s]:
            cur = (s, txt)
    if cur is not None:
        s, txt = cur
        _paste_band(im, ease((t - A[s]) / 0.6))
        _band_fit(im, 616, txt, ease((t - A[s]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — After Capture, Contrast Is a Pencil, Not a Source
# (the parent's original Beat 4, re-homed unchanged as a scene)
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    x0, x1, y0, y1 = 330, 950, 170, 540
    dr.line([x0, y1, x1, y1], fill=FG, width=3)
    dr.line([x0, y1, x0, y0], fill=FG, width=3)
    dr.line([x0, y1, x1, y0], fill=MUT + (255,), width=3)
    steep = 0.0
    if t >= A[2]:
        steep = ease(min(1.0, (t - A[2]) / 2.0))
    pts = []
    for i in range(101):
        u = i / 100
        v = u + steep * 0.22 * math.sin(math.pi * u) * (1 - abs(2 * u - 1))
        v = min(1.0, max(0.0, v))
        pts.append((x0 + u * (x1 - x0), y1 - v * (y1 - y0)))
    dr.line(pts, fill=GOLD + (255,), width=5)
    text_a(im, (x0 + 66, y1 - 44), "Toe", F(FR, 26), MUT, 1.0, anchor="mm")
    text_a(im, (x1 - 96, y0 + 26), "Shoulder", F(FR, 26), MUT, 1.0, anchor="mm")
    text_a(im, (W / 2, 110), "Steepen the middle — the midtones spread apart",
           F(FB, 33), FG, ease((t - A[2]) / 0.6) if t >= A[2] else hdr_gate(t), anchor="mm")
    text_a(im, (x1 - 110, y1 + 22), "The captured ratio →", F(FR, 24), MUT, 1.0,
           anchor="mm")
    if t >= A[4] and t < A[7]:
        _paste_band(im, ease((t - A[4]) / 0.6))
        _band_fit(im, 610, "The curve redistributes the ratio the capture kept — it cannot manufacture what was lost",
                  ease((t - A[4]) / 0.6))
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "Light arrives carrying a ratio — the lens taxes it, the exposure places it",
                  ease((t - A[7]) / 0.6))
    if t >= A[9]:
        text_a(im, (W / 2, 656), "It is about what color the light was.",
               F(FB, 34), GOLD, ease((t - A[9]) / 0.6), anchor="mm")
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    print("CLIPS DONE")
