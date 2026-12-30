"""Animated clips for the White Balance episode \u2014 What is White Balance?
(1280x720).

Rebuilt Dec 28, 2026 for the Ep64 TRIM (800 -> 626 narration words;
all four beats re-recorded; Beat 3's mixed-light herald sentence and
Beat 4's sunset sentence deleted with their timed overlays \u2014 the
mixed-light plate stays for the sentence that states the failure in
full). Genuine 3D work per the trim doc's 3D note: Beat 1 opens on a
real 3D black-body block in a dark foundry, its glow computed from
Planck's law at each temperature while the camera dollies, with the
drawn kelvin ruler (hedges intact) laid over the still-glowing
render; Beat 2's page panels are a perspective-projected 3D lamplit
room rendered twice \u2014 as the sensor counts it and as chromatic
adaptation discounts it; Beat 3 applies gray-world gains computed
from that render's own average to the render itself, and shows the
lawn failure on a rendered lawn the same way. Beat 4's film and
raw/JPEG panels stay drawn (genuinely diagrammatic). Timed from the
ASR sentence anchors in timings.json. PIL + numpy + stdlib only
(the Mac build must run this).

CINEMATIC REDO (Dec 28, 2026, owner redirect \u2014 "Can't you just
use the cinematic?"): the synthetic renders above are REPLACED by
the Ep1 register \u2014 cinematic photographic plates as the base,
computed elements composited in and graded to match. Beat 1 is
the episode's own forge plate (plate-forge.mp4): the plate's
glowing billet heats through its own animation while its glow is
re-graded, pixel by pixel in the hot region, to the color
COMPUTED from Planck's law at the spoken temperature; the drawn
kelvin ruler (hedges intact) is laid over the same plate,
darkened. Beat 2 is the lamplit-room plate (plate-mixed.mp4) in
two computed treatments of the same plate \u2014 multiplied toward
the 2,700 K lamp's Planck color (the sensor's count) vs von
Kries gains against that lamp color (adaptation's discount).
Beat 3 applies gray-world gains computed from that plate's own
average to the plate itself, and the lawn failure to a
photographic lawn plate (plate-lawn.jpg) graded by its own
computed average. Beat 4's film and raw/JPEG panels stay drawn
(genuinely diagrammatic)."""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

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
TAIL_PAD = {1: 0.36, 2: 0.14, 3: 0.43}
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
    # shrink-to-fit: title/sub never wider than the box
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(FB, 30, title, max_w), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")



# ==================================================================
# Planck's law, computed (kept from the Dec 28, 2026 trim
# production): the black body's color at each temperature is
# COMPUTED from Planck's spectral radiance integrated against
# analytic CIE 1931 color-matching functions (Wyman et al.
# 2013). In the cinematic redo this computed color is the
# element composited INTO the photographic plates (see the
# plate-grade helpers below) — it is no longer rendered as a
# synthetic scene of its own. PIL + numpy + stdlib only, so the
# Mac build runs this unchanged.

def _gauss(x, mu, s1, s2):
    sig = s1 if x < mu else s2
    return math.exp(-0.5 * ((x - mu) / sig) ** 2)


def _cmf(lam):
    """CIE 1931 CMFs, analytic Gaussian fit (Wyman/Sloan/Shirley)."""
    xb = (1.056 * _gauss(lam, 599.8, 37.9, 31.0)
          + 0.362 * _gauss(lam, 442.0, 16.0, 26.7)
          - 0.065 * _gauss(lam, 501.1, 20.4, 26.2))
    yb = (0.821 * _gauss(lam, 568.8, 46.9, 40.5)
          + 0.286 * _gauss(lam, 530.9, 16.3, 31.1))
    zb = (1.217 * _gauss(lam, 437.0, 11.8, 36.0)
          + 0.681 * _gauss(lam, 459.0, 26.0, 13.8))
    return xb, yb, zb


_PLANCK_CACHE = {}

def planck_rgb(T):
    """Display RGB (0..255) of a black body at temperature T kelvin:
    Planck's spectral radiance integrated over 380-780 nm against
    the CMFs, converted XYZ -> linear sRGB, chromaticity preserved;
    the brightness ramp is a display tonemap of the T^4 power law."""
    key = int(round(T / 25.0))
    if key in _PLANCK_CACHE:
        return _PLANCK_CACHE[key]
    Tc = key * 25.0
    X = Y = Z = 0.0
    lam = 380.0
    while lam <= 780.0:
        l_m = lam * 1e-9
        b = 1.0 / (l_m ** 5 * (math.exp(1.438776877e-2 / (l_m * Tc)) - 1.0))
        xb, yb, zb = _cmf(lam)
        X += b * xb; Y += b * yb; Z += b * zb
        lam += 5.0
    if Y <= 0:
        rgb = (0, 0, 0)
    else:
        X, Z = X / Y, Z / Y
        r = 3.2406 * X - 1.5372 - 0.4986 * Z
        g = -0.9689 * X + 1.8758 + 0.0415 * Z
        bl = 0.0557 * X - 0.2040 + 1.0570 * Z
        mx = max(r, g, bl, 1e-9)
        r, g, bl = max(r, 0.0) / mx, max(g, 0.0) / mx, max(bl, 0.0) / mx
        bright = min(1.0, max(0.0, 0.45 + 0.75 * clamp((Tc - 800.0) / 5800.0)))
        rgb = tuple(int(255 * (c ** (1 / 2.2)) * bright) for c in (r, g, bl))
    _PLANCK_CACHE[key] = rgb
    return rgb


# ==================================================================
# CINEMATIC PLATE GRADES (Dec 28, 2026 redo — the Ep1 register:
# photographic plates as the base; the computed phenomenon —
# Planck's law, von Kries adaptation, gray-world gains — is
# composited INTO the plate as a grade, never shown as a naked
# synthetic render). planck_rgb above stays the computed color
# source. PIL + numpy + stdlib only.
# ==================================================================
def _hot_mask(arr):
    """Mask of the forge plate's glowing metal: red-dominant,
    luminous pixels, blurred — where the computed Planck color
    is composited."""
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    lum = r * 0.2126 + g * 0.7152 + b * 0.0722
    m = np.clip((r - 0.5 * (g + b)) * 2.6, 0.0, 1.0) \
        * np.clip(lum * 2.4, 0.0, 1.0)
    mi = Image.fromarray((m * 255).astype(np.uint8), "L") \
        .filter(ImageFilter.GaussianBlur(7))
    return np.asarray(mi).astype(np.float32) / 255.0


_FORGE_HOT = None


def _forge_base():
    """The forge plate's bright stretch (8.5 s), cached with its
    hot mask — the ruler phase's still-glowing backdrop."""
    global _FORGE_HOT
    if _FORGE_HOT is None:
        fr = _plate("plate-forge.mp4", tail_from=0.0).frame(8.5).convert("RGB")
        arr = np.asarray(fr).astype(np.float32) / 255.0
        _FORGE_HOT = (arr, _hot_mask(arr))
    return _FORGE_HOT


def _forge_graded(src_t, T):
    """The forge plate with its glow re-graded to the computed
    Planck color at temperature T: the plate's own texture and
    luminance survive; the hot metal's chromaticity is pulled
    toward planck_rgb(T), harder as T climbs, and the whole
    scene lifts with the T^4 heat. src_t=None uses the cached
    bright frame."""
    if src_t is None:
        arr0, mask = _forge_base()
        arr = arr0.copy()
    else:
        fr = _plate("plate-forge.mp4", tail_from=0.0) \
            .frame(src_t).convert("RGB")
        arr = np.asarray(fr).astype(np.float32) / 255.0
        mask = _hot_mask(arr)
    P = np.array(planck_rgb(T), dtype=np.float32) / 255.0
    chroma = P / max(float(P.mean()), 1e-4)
    heat = clamp((T - 800.0) / 5800.0)
    s = (0.35 + 0.60 * heat) * mask[..., None]
    arr = arr * (1.0 + (chroma[None, None, :] - 1.0) * s)
    arr = arr * (0.82 + 0.38 * heat)
    return Image.fromarray((np.clip(arr, 0, 1) * 255)
                           .astype(np.uint8), "RGB").convert("RGBA")


_LAMP_N = np.array(planck_rgb(2700), dtype=np.float32) / 255.0
_LAMP_N = _LAMP_N / float(_LAMP_N.max())   # the 2,700 K lamp, max-normalized
_MIXED_GAINS = None


def _mixed_gains():
    """Gray-world gains computed from the room plate's own
    average (green is the reference)."""
    global _MIXED_GAINS
    if _MIXED_GAINS is None:
        fr = _plate("plate-mixed.mp4", tail_from=0.0).frame(5.0).convert("RGB")
        avg = np.asarray(fr).astype(np.float32).reshape(-1, 3).mean(axis=0)
        gains = float(avg.mean()) / np.maximum(avg, 1e-4)
        _MIXED_GAINS = gains / gains[1]
    return _MIXED_GAINS


def _room_graded(t, mode, gains_u=0.0):
    """The lamplit-room plate (plate-mixed.mp4) in computed
    treatments of the SAME plate:
      sensor  — multiplied toward the 2,700 K lamp's Planck
                color (what the sensor counts: the page orange);
      adapted — von Kries gains against the same lamp color,
                partially applied (what adaptation discounts);
      gains   — gray-world gains from the plate's own average,
                interpolated by gains_u."""
    fr = _plate("plate-mixed.mp4", tail_from=0.0) \
        .frame(_pingpong(t, 0.45)).convert("RGB")
    arr = np.asarray(fr).astype(np.float32) / 255.0
    if mode == "sensor":
        mult = 1.0 + 0.85 * (_LAMP_N - 1.0)
        arr = arr * mult[None, None, :]
    elif mode == "adapted":
        # von Kries gains against the lamp color, applied where
        # the lamp actually is: weighted per-pixel by warmth
        # (red-over-blue dominance), so the lamplit side is
        # discounted toward neutral while the window's cool
        # side — which adaptation has no reason to touch —
        # keeps its color.
        inv = _LAMP_N[1] / np.maximum(_LAMP_N, 1e-4)
        w = np.clip((arr[..., 0] - arr[..., 2]) * 2.2, 0.0, 1.0)
        mult = 1.0 + (w * 0.75)[..., None] * (inv[None, None, :] - 1.0)
        arr = arr * mult
    elif mode == "gains" and gains_u > 0:
        g = 1.0 + gains_u * (_mixed_gains() - 1.0)
        arr = arr * g[None, None, :]
    return Image.fromarray((np.clip(arr, 0, 1) * 255)
                           .astype(np.uint8), "RGB").convert("RGBA")


_LAWN_ARR = None
_LAWN_GAINS = None


def _lawn_graded(gains_u):
    """The lawn plate (plate-lawn.jpg — a photographic lawn
    filling the frame, a terracotta pot as its warm-tone
    subject): at gains_u=1 the gray-world gains computed from
    the plate's OWN average are applied in full — the grass
    dragged toward gray, the pot pushed the opposite way."""
    global _LAWN_ARR, _LAWN_GAINS
    if _LAWN_ARR is None:
        im = Image.open(os.path.join(CLIPS, "plate-lawn.jpg")).convert("RGB")
        _LAWN_ARR = np.asarray(im).astype(np.float32) / 255.0
        avg = _LAWN_ARR.reshape(-1, 3).mean(axis=0)
        gains = float(avg.mean()) / np.maximum(avg, 1e-4)
        _LAWN_GAINS = gains / gains[1]
    arr = _LAWN_ARR
    if gains_u > 0:
        g = 1.0 + gains_u * (_LAWN_GAINS - 1.0)
        arr = np.clip(arr * g[None, None, :], 0.0, 1.0)
    return Image.fromarray((arr * 255).astype(np.uint8),
                           "RGB").convert("RGBA")


# ==================================================================
# BEAT 1 — Light Has a Temperature, and the Scale Runs Backwards
# ==================================================================
def beat1(t):
    A = anchors(1)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        # Cinematic opening: the forge plate's billet heats
        # through its own animation (dull red to bright orange)
        # while its glow is re-graded to the color computed from
        # Planck's law at each spoken temperature.
        u = clamp(t / max(A[2], 0.01))
        T = 900.0 + (6600.0 - 900.0) * ease(u)
        im = _forge_graded(_pingpong(t, 0.45), T)
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Heat it, and it glows", f_big, FG, hdr_gate(t))
        text_a(im, (110, 648), f"{int(round(T)):,} K", f_lab, GOLD,
               ease(t / 0.8))
        w_bb = word_start(1, 1, 4)   # "black" (body)
        if t >= w_bb:
            _chip(im, dr, (690, 120, 1215, 208), "Black body",
                  "A perfect absorber \u2014 its glow depends on temperature alone",
                  ease((t - w_bb) / 0.6))
        return im
    # ---- the kelvin ruler, drawn over the still-glowing plate ----
    T2 = 1800.0 + 5200.0 * clamp((t - A[2]) / max(seg_dur(1) - A[2], 0.01))
    bg = _forge_graded(None, T2)
    arr = (np.asarray(bg.convert("RGB")).astype(np.float32) * 0.30)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "The kelvin ruler \u2014 color named by temperature", f_big,
           FG, ease((t - A[2]) / 0.6))
    x0, x1, y = 140, 1140, 400
    dr.line([x0, y, x1, y], fill=FG, width=3)
    stops = [(0.02, "<2,000 K", "Candle flame", 1800),
             (0.16, "\u22482,700 K", "Household bulb", 2700),
             (0.24, "\u22483,200 K", "Studio tungsten", 3200),
             (0.52, "\u22485,600 K", "Noon daylight", 5600),
             (0.64, "\u22486,500 K", "Overcast sky", 6500),
             (0.85, "Higher still", "Open shade", 8000)]
    for i, (u, kv, lab, Tk) in enumerate(stops):
        a = ease((t - A[2] - i * 0.55) / 0.6)
        if a <= 0:
            continue
        x = x0 + (x1 - x0) * u
        dr.ellipse([x - 13, y - 13, x + 13, y + 13],
                   fill=mix(BG, planck_rgb(Tk), a))
        if i % 2:
            kv_y, lab_y = y - 92, y + 84
            dr.line([x, y - 76, x, y - 16], fill=mix(BG, MUT, a), width=2)
            dr.line([x, y + 16, x, y + 68], fill=mix(BG, MUT, a), width=2)
        else:
            kv_y, lab_y = y - 44, y + 40
        text_a(im, (x, kv_y), kv, f_lab, FG, a, anchor="mm")
        text_a(im, (x, lab_y), lab, f_sm, MUT, a, anchor="mm")
    if t >= A[5]:
        text_a(im, (240, 520), "\u201cWarm\u201d light", f_lab, (240, 150, 70),
               ease((t - A[5]) / 0.6))
        text_a(im, (240, 552), "Cold on the ruler", f_sm, MUT,
               ease((t - A[5]) / 0.6))
        text_a(im, (1040, 520), "\u201cCool\u201d light", f_lab, (170, 195, 240),
               ease((t - A[5]) / 0.6), anchor="mm")
        text_a(im, (1040, 552), "The hottest of all", f_sm, MUT,
               ease((t - A[5]) / 0.6), anchor="mm")
    if t >= A[6]:
        text_a(im, (W / 2, 648), "Warm and cool describe the room \u2014 kelvin describes the furnace",
               f_lab, GOLD, ease((t - A[6]) / 0.6), anchor="mm")
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "LEDs and fluorescent tubes get a correlated color temperature \u2014 plus a tint the number cannot say",
                  ease((t - A[7]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — Your Eye Cheats, and the Sensor Refuses To
# ==================================================================
def beat2(t):
    A = anchors(2)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[4]:
        # The lamplit-room plate as adaptation shows it: the
        # page reads white (von Kries gains against the lamp).
        im = _room_graded(t, "adapted")
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Why does the white page still look white?", f_big,
               FG, hdr_gate(t))
        w_ca = word_start(2, 3, 2)   # "chromatic" (adaptation)
        if t >= w_ca:
            _chip(im, dr, (790, 496, 1210, 584), "Chromatic adaptation",
                  "Your visual system discounts the light's color",
                  ease((t - w_ca) / 0.6))
        if t >= A[2]:
            _paste_band(im, ease((t - A[2]) / 0.6))
            _band_fit(im, 610, "Your visual system estimates the light \u2014 and discounts it, continuously",
                      ease((t - A[2]) / 0.6))
        return im
    if t < A[7]:
        # The same plate as the sensor counts it: multiplied
        # toward the lamp's Planck color — the page orange.
        im = _room_graded(t, "sensor")
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[4]) / 0.8))
        text_a(im, (110, 84), "The sensor has no such reflex", f_big, FG,
               ease((t - A[4]) / 0.6))
        if t >= A[5]:
            _paste_band(im, ease((t - A[5]) / 0.6))
            text_a(im, (640, 560), "It counts photons through red, green and blue filters \u2014 and reports what arrived",
                   f_lab, FG, ease((t - A[5]) / 0.6), anchor="mm")
        if t >= A[6]:
            text_a(im, (640, 610), "Photograph it set for daylight, and the file says orange \u2014 because, at the sensor, it was",
                   f_sm, MUT, ease((t - A[6]) / 0.6), anchor="mm")
        return im
    arr = (np.asarray(_room_graded(t, "adapted").convert("RGB")).astype(np.float32) * 0.45)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "White balance \u2014 the camera's substitute", f_big, FG,
           ease((t - A[7]) / 0.6))
    text_a(im, (W / 2, 330), "An estimate of the light's color \u2014 and a correction that removes it",
           f_lab, GOLD, ease((t - A[7]) / 0.6), anchor="mm")
    text_a(im, (W / 2, 380), "So things neutral in the world come out neutral in the file",
           f_lab, FG, ease((t - A[7] - 0.5) / 0.6), anchor="mm")
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "Everything else is how the estimate is made \u2014 and the interesting ways it fails",
                  ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — The Correction Is Three Volume Knobs
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (110, 84), "Three volume knobs", f_big, FG, hdr_gate(t))
        chans = [("Red", (225, 90, 70), 0.45), ("Green \u2014 the reference",
                 (90, 190, 110), 0.62), ("Blue", (90, 140, 235), 0.95)]
        for i, (lab, col, val) in enumerate(chans):
            y = 250 + i * 110
            text_a(im, (180, y + 22), lab, f_lab, FG, 1.0)
            dr.rounded_rectangle([520, y, 1080, y + 44], 10,
                                 fill=(40, 48, 62), outline=EDGE, width=2)
            dr.rounded_rectangle([520 + 560 * val - 14, y - 6,
                                  520 + 560 * val + 14, y + 50], 8, fill=col)
        if t >= A[1]:
            text_a(im, (W / 2, 610), "Green as the reference \u2014 blue multiplied up, red down, until neutral reads equal",
                   f_lab, FG, ease((t - A[1]) / 0.6), anchor="mm")
        if t >= A[2]:
            text_a(im, (W / 2, 655), "Three volume knobs, set once for the whole picture",
                   f_sm, GOLD, ease((t - A[2]) / 0.6), anchor="mm")
        return im
    if t < A[5]:
        # Gray world on the room plate: the gains are computed
        # from this plate's own average and applied to it live.
        gu = ease((t - A[4]) / 1.2) if t >= A[4] else 0.0
        im = _room_graded(t, "gains", gains_u=gu)
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[3]) / 0.8))
        text_a(im, (110, 84), "The craft is in the estimating", f_big, FG,
               ease((t - A[3]) / 0.6))
        if t >= A[4]:
            _paste_band(im, ease((t - A[4]) / 0.6))
            text_a(im, (640, 560), "Average the whole scene \u2014 it should come out gray",
                   f_lab, FG, ease((t - A[4]) / 0.6), anchor="mm")
        w_gw = word_start(3, 4, 15)   # "gray" (world assumption)
        if t >= w_gw:
            _chip(im, dr, (650, 96, 1210, 184), "Gray world assumption",
                  "Whatever tint the average has must be the light's",
                  ease((t - w_gw) / 0.6))
        return im
    if t < A[6]:
        # The lawn failure, on the photographic lawn plate:
        # gray-world gains computed from the plate's own average,
        # applied in full.
        lu = ease((t - A[5] - 1.0) / 1.5)
        im = _lawn_graded(lu)
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[5]) / 0.8))
        text_a(im, (110, 84), "The craft is in the estimating", f_big, FG,
               ease((t - A[5]) / 0.6))
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 610, "Fill the frame with green lawn \u2014 the camera drags the grass toward gray, skin the other way",
                  ease((t - A[5]) / 0.6))
        return im
    if t < A[7]:
        pr = _plate("plate-mixed.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[6]) / 0.8))
        text_a(im, (110, 84), "Mixed light \u2014 the failure no setting fixes", f_big,
               FG, ease((t - A[6]) / 0.8))
        dr.line([640, 150, 640, 560], fill=(255, 255, 255), width=3)
        text_a(im, (330, 590), "Neutralize the lamp\u2026", f_lab, FG, 1.0,
               anchor="mm")
        text_a(im, (950, 590), "\u2026or the window. Never both.", f_lab, FG, 1.0,
               anchor="mm")
        return im
    panel_box(dr, [440, 200, 840, 480])
    dr.rectangle([490, 250, 790, 430], fill=(128, 128, 128))
    text_a(im, (640, 340), "18% gray", f_big, (20, 20, 20), 1.0, anchor="mm")
    text_a(im, (110, 84), "The professional's gray card", f_big, FG,
           ease((t - A[7]) / 0.6))
    text_a(im, (W / 2, 560), "Held up in the scene's own light", f_lab, FG,
           ease((t - A[7]) / 0.6), anchor="mm")
    text_a(im, (W / 2, 610), "Measure the light \u2014 do not infer it", f_lab, GOLD,
           ease((t - A[7] - 0.5) / 0.6), anchor="mm")
    return im


# ==================================================================
# BEAT 4 — Where the Decision Lives: Film, Raw, and the Right to
# Change Your Mind
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (110, 84), "Film: the decision lived in the material", f_big,
               FG, hdr_gate(t))
        panel_box(dr, [170, 200, 590, 470])
        panel_box(dr, [690, 200, 1110, 470])
        dr.ellipse([270, 250, 490, 420], outline=(170, 195, 240), width=4)
        text_a(im, (380, 505), "Daylight-balanced film", f_lab, FG, 1.0,
               anchor="mm")
        dr.ellipse([790, 250, 1010, 420], outline=(240, 150, 70), width=4)
        text_a(im, (900, 505), "Tungsten-balanced film", f_lab, FG, 1.0,
               anchor="mm")
        if t >= A[1]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "Choose wrong — live with the cast, or fight it with a gel over the lens",
                      ease((t - A[1]) / 0.6))
        return im
    if t < A[5]:
        text_a(im, (110, 84), "Digital moved the decision — the file decides where",
               f_big, FG, ease((t - A[2]) / 0.6))
        panel_box(dr, [140, 190, 610, 480])
        panel_box(dr, [670, 190, 1140, 480])
        text_a(im, (375, 240), "Raw", f_big, CYAN, 1.0, anchor="mm")
        # panel lines shrink-to-fit inside the 470 px card (M6 draw-site
        # rule): "Balance written down as a note" measures 463 px at
        # FB 26 — edge-to-edge in the card before the fix
        text_a(im, (375, 320), "Balance written down as a note",
               _fit_font(FB, 26, "Balance written down as a note", 446), FG,
               1.0, anchor="mm")
        text_a(im, (375, 360), "Gains applied later, at conversion",
               _fit_font(FR, 21, "Gains applied later, at conversion", 446),
               MUT, 1.0, anchor="mm")
        text_a(im, (375, 400), "Re-decidable, freely",
               _fit_font(FR, 21, "Re-decidable, freely", 446), GREEN, 1.0,
               anchor="mm")
        w_raw = word_start(4, 3, 2)   # "raw"
        if t >= w_raw:
            # M3: chip moved off the headline line (headline ink ends
            # x=1046) into the verified-empty space below the cards
            _chip(im, dr, (830, 500, 1200, 588), "Raw",
                  "White balance recorded — not applied",
                  ease((t - w_raw) / 0.6))
        if t >= A[4]:
            text_a(im, (905, 240), "JPEG", f_big, (240, 150, 70),
                   ease((t - A[4]) / 0.6), anchor="mm")
            text_a(im, (905, 320), "Gains applied before saving",
                   _fit_font(FB, 26, "Gains applied before saving", 446), FG,
                   ease((t - A[4]) / 0.6), anchor="mm")
            text_a(im, (905, 360), "Baked into the pixels",
                   _fit_font(FR, 21, "Baked into the pixels", 446), MUT,
                   ease((t - A[4]) / 0.6), anchor="mm")
            text_a(im, (905, 400), "Nudgeable — never truly re-decided",
                   _fit_font(FR, 21, "Nudgeable — never truly re-decided", 446),
                   (255, 120, 110), ease((t - A[4]) / 0.6), anchor="mm")
        return im
    if t < A[7]:
        pr = _plate("plate-mixed.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[5]) / 0.8))
        text_a(im, (110, 84), "Neutrality is a target, not a law", f_big, FG,
               ease((t - A[5]) / 0.8))
        # The sunset example was deleted with its sentence (Ep64
        # trim); the window-light line is this scene's only band line
        # and the last of the scene, so it keeps the open gate.
        if t >= A[6]:
            _paste_band(im, ease((t - A[6]) / 0.6))
            _band_fit(im, 610, "Balance for the window \u2014 let the lamplight go theatrical orange",
                      ease((t - A[6]) / 0.6))
        return im
    text_a(im, (W / 2, 300), "Color is an interpretation", f_big, GOLD,
           ease((t - A[7]) / 0.7), anchor="mm")
    text_a(im, (W / 2, 350), "White balance is the camera admitting it \u2014 and handing it to you",
           f_lab, FG, ease((t - A[7] - 0.4) / 0.6), anchor="mm")
    if t >= A[8]:
        text_a(im, (W / 2, 470), "Light steered, counted, and finally interpreted",
               f_lab, MUT, ease((t - A[8]) / 0.6), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
