"""Animated clips for the Aspheric Lens episode \u2014 What is an Aspheric Lens? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
the same day (Ep50). Four beats rendered at FULL segment length
(no looping in the build), 30 fps true unique frames, timed from
the ASR sentence anchors in timings.json.

3D UPGRADE (owner direction, Dec 27, 2026): the flat drawn lens
diagrams are replaced by a genuine numpy 3D renderer (half-res
HDR, tone-mapped, in the scattering / convex-lens pattern). The
element is a real biconvex solid: a spherical entry surface and
an exit surface whose profile is x_sph(r) + DEV * m * (r/AP)^4
\u2014 m = 0 is the true sphere, m = 1 the corrected asphere (DEV
tuned numerically so every traced ray, centre to rim, crosses
the axis at the paraxial focus). The aspheric exit is
intersected numerically (marching + bisection) and refracted
with the analytic gradient normal; the spherical entry is
analytic. Rays accumulate on a real sensor plane, so spherical
aberration reads as a smeared waist and the correction as a
needle point. Beat 1: the opening morph (sphere -> asphere ->
sphere) over the aberrated focus, the grinding blank, and the
committee of spherical elements traced element by element.
Beat 2: the hero element morphing to the asphere at full
aperture, the drawn profile comparison kept as an overlay.
Beat 3: the four manufacturing routes as named panels over a
dim 3D aspheric element. Beat 4: the phone plate, then the
traced six-element phone stack, shrinking to the flagship
pair while the sensor spot stays sharp. All on-screen text,
chips, bands, gating and timings are unchanged from the 2D
version \u2014 visuals only. PIL + numpy + stdlib only (the Mac
build must run this). Plates are read through the PlateReader
below and ping-ponged so there is no loop join.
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
def _font(name, system_path):
    local = os.path.join(HERE, "fonts", name)
    return local if os.path.exists(local) else system_path


FB = _font("DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
FR = _font("DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.33, 2: 0.31, 3: 0.22}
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


# ============================================================
# CINEMATIC PLATE BACKDROP (Dec 28, 2026 — owner redo: "use the
# cinematic"). Every scene is composited over the episode's
# generated cinematic plate: the plate replaces the bare black
# background (smooth luminance key on the scene frame) and is
# graded dark/soft so the computed optics and all text stay
# legible and in the Ep1 photographic register. Narration, text
# wording, gating, timings and durations are untouched.
# ============================================================
from PIL import ImageFilter as _CineIF  # noqa: E402
_CINE_PLATE = os.path.join(CLIPS, "plate-phone.mp4")


class _PlateBG:
    """Sequential looping reader for the cinematic plate, graded."""

    def __init__(self, path, w, h):
        self.w, self.h, self.path = w, h, path
        self.proc = None

    def _open(self):
        vf = (f"scale={self.w}:{self.h}:force_original_aspect_ratio=increase,"
              f"crop={self.w}:{self.h},gblur=sigma=1.3")
        self.proc = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", self.path,
             "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-r", "30", "-"],
            stdout=subprocess.PIPE)

    def next(self):
        n = self.w * self.h * 3
        if self.proc is None:
            self._open()
        buf = self.proc.stdout.read(n)
        if len(buf) < n:
            self._open()
            buf = self.proc.stdout.read(n)
        a = np.frombuffer(buf, dtype=np.uint8).astype(np.float32)
        return a.reshape(self.h, self.w, 3) * 0.46


_PLATE_CACHE = {}


def _cine(im):
    """Composite one rendered scene frame over the cinematic plate."""
    im = im.convert("RGB")
    w, h = im.size
    if (w, h) not in _PLATE_CACHE:
        _PLATE_CACHE[(w, h)] = _PlateBG(_CINE_PLATE, w, h)
    b = _PLATE_CACHE[(w, h)].next()
    a = np.asarray(im).astype(np.float32)
    lum = a.max(axis=2, keepdims=True)
    m = np.clip((lum - 20.0) / 44.0, 0.0, 1.0)
    m = m * m * (3.0 - 2.0 * m)
    return Image.fromarray(np.clip(b * (1.0 - m) + a * m, 0, 255).astype(np.uint8))


def render(idx, fn):
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    fd = os.path.join(FRAMES, f"beat{idx}"); os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd):
        os.remove(os.path.join(fd, old))
    for k in range(n):
        fn(k / FPS).save(os.path.join(fd, f"{k:04d}.png"))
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


def _cap_fit(im, xy, s, alpha, max_w=496):
    """Panel caption (FR 21), shrunk until it fits its card."""
    text_a(im, xy, s, _fit_font(FR, 21, s, max_w), FG, alpha, anchor="mm")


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



# ------------------------------------------------------------------

# ==================================================================
# 3D ENGINE (owner direction, Dec 27, 2026): genuine numpy 3D
# renderer in the scattering / convex-lens pattern — half-res
# HDR, tone-mapped and upscaled, text/chips drawn at full
# resolution afterwards. The element is a real biconvex solid:
# spherical entry surface (analytic), aspheric exit surface
# x = xsph(r) + ASPH_DEV * m * (r/APERT)^4 intersected
# numerically (marching + bisection) with the analytic gradient
# as its normal. ASPH_DEV was tuned numerically: at m = 1 the
# traced axis crossings of rays from centre (h = 0.05) to rim
# (h = 1.38) cluster within ~0.1 of the paraxial focus, against
# a ~1.4-unit spread for the sphere. Rays accumulate on a real
# sensor plane, so the aberration and its correction are
# measured from the geometry, never drawn. No text is baked
# into the scenes.
# ==================================================================
RW, RH = 640, 360
N_GLASS = 1.52
RS = 2.55                      # spherical surface radius
HALF_T = 0.42                  # half the centre thickness
C_OFF = RS - HALF_T            # sphere-centre offset along the axis
APERT = math.sqrt(RS * RS - C_OFF * C_OFF)   # aperture half-height
ASPH_DEV = 0.16                # tuned aspheric departure at the rim

from PIL import ImageFilter


def _xsph(r):
    return np.sqrt(np.maximum(RS * RS - r * r, 0.0)) - C_OFF


def _xf(r, m):
    u = np.clip(r, 0.0, APERT) / APERT
    return _xsph(r) + ASPH_DEV * m * u ** 4


def _xfp(r, m):
    base = -r / np.sqrt(np.maximum(RS * RS - r * r, 1e-9))
    return base + ASPH_DEV * m * 4.0 * r ** 3 / APERT ** 4


_RAY_CACHE = {}


class _Cam:
    def __init__(self, pos, look, fov=50.0):
        self.pos = np.asarray(pos, np.float32)
        fwd = np.asarray(look, np.float32) - self.pos
        fwd = fwd / np.linalg.norm(fwd)
        right = np.cross(fwd, np.array([0, 1, 0], np.float32))
        right = right / np.linalg.norm(right)
        up = np.cross(right, fwd)
        self.fwd, self.right, self.up = fwd, right, up
        self.tanf = math.tan(math.radians(fov) / 2.0)

    def rays(self):
        key = (tuple(np.round(self.pos, 3)), tuple(np.round(self.fwd, 4)),
               round(self.tanf, 4))
        got = _RAY_CACHE.get(key)
        if got is not None:
            return got
        xs = ((np.arange(RW) + 0.5) / RW * 2 - 1) * self.tanf * (RW / RH)
        ys = ((np.arange(RH) + 0.5) / RH * 2 - 1) * self.tanf
        d = (self.fwd[None, None, :]
             + xs[None, :, None] * self.right[None, None, :]
             - ys[:, None, None] * self.up[None, None, :])
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        out = d.astype(np.float32)
        if len(_RAY_CACHE) > 64:
            _RAY_CACHE.clear()
        _RAY_CACHE[key] = out
        return out

    def project(self, P):
        v = np.asarray(P, np.float32) - self.pos
        z = float(v @ self.fwd)
        if z <= 0.05:
            return None
        xn = float(v @ self.right) / (z * self.tanf * (RW / RH))
        yn = float(v @ self.up) / (z * self.tanf)
        return ((xn * 0.5 + 0.5) * W, (0.5 - yn * 0.5) * H, z)


def _cam_lerp(a, b, u):
    u = ease(clamp(u))
    pos = tuple(float(x + (y - x) * u) for x, y in zip(a[0], b[0]))
    look = tuple(float(x + (y - x) * u) for x, y in zip(a[1], b[1]))
    return _Cam(pos, look, a[2] + (b[2] - a[2]) * u)


_SUN = np.array([-0.58, 0.34, 0.55], np.float32)
_SUN = _SUN / np.linalg.norm(_SUN)


def _env(d):
    y = d[..., 1]
    top = np.asarray((0.006, 0.008, 0.013), np.float32)
    hor = np.asarray((0.020, 0.023, 0.030), np.float32)
    bot = np.asarray((0.003, 0.003, 0.005), np.float32)
    up = np.clip(y, 0, 1)[..., None]
    dn = np.clip(-y, 0, 1)[..., None]
    col = hor[None, None, :] * (1 - up - dn) + top[None, None, :] * up \
        + bot[None, None, :] * dn
    ds = np.clip(d @ _SUN, 0, 1)
    col = col + (np.power(ds, 14)[..., None]
                 * np.asarray((0.30, 0.20, 0.08), np.float32)[None, None, :])
    col = col + (np.power(ds, 220)[..., None]
                 * np.asarray((1.5, 1.1, 0.62), np.float32)[None, None, :])
    sb1 = np.array([-0.30, 0.10, 0.95], np.float32)
    sb1 = sb1 / np.linalg.norm(sb1)
    col = col + (np.power(np.clip(d @ sb1, 0, 1), 3.0)[..., None]
                 * np.asarray((0.10, 0.13, 0.17), np.float32)[None, None, :])
    sb2 = np.array([0.85, 0.05, -0.45], np.float32)
    sb2 = sb2 / np.linalg.norm(sb2)
    col = col + (np.power(np.clip(d @ sb2, 0, 1), 4.0)[..., None]
                 * np.asarray((0.05, 0.07, 0.10), np.float32)[None, None, :])
    dc = np.clip(d @ np.asarray((0.65, -0.05, -0.55), np.float32), 0, 1)
    col = col + (np.power(dc, 10)[..., None]
                 * np.asarray((0.03, 0.05, 0.09), np.float32)[None, None, :])
    return col.astype(np.float32)


_SPR = {}


def _sprite(r):
    if r not in _SPR:
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
        d2 = (xx * xx + yy * yy) / float(r * r)
        _SPR[r] = (np.exp(-2.4 * d2)
                   * np.clip(1 - d2, 0, None) ** 2).astype(np.float32)
    return _SPR[r]


def _stamp(glow, x, y, r, col, gain):
    if gain <= 0.001:
        return
    spr = _sprite(r)
    h, w = glow.shape[:2]
    x0, y0 = int(round(x)) - r, int(round(y)) - r
    x1, y1 = x0 + 2 * r + 1, y0 + 2 * r + 1
    sx0, sy0 = max(0, -x0), max(0, -y0)
    sx1, sy1 = 2 * r + 1 - max(0, x1 - w), 2 * r + 1 - max(0, y1 - h)
    if x1 <= 0 or y1 <= 0 or x0 >= w or y0 >= h or sx1 <= sx0 or sy1 <= sy0:
        return
    glow[y0 + sy0:y0 + sy1, x0 + sx0:x0 + sx1] += \
        spr[sy0:sy1, sx0:sx1, None] * (np.asarray(col, np.float32)
                                       * np.float32(gain))


_DITHER = None


def _r3_finish(hdr, exposure=1.12):
    global _DITHER
    img = 1.0 - np.exp(-np.maximum(hdr, 0) * exposure)
    chans = []
    for c in range(3):
        f = Image.fromarray(img[..., c].astype(np.float32)) \
            .resize((W, H), Image.BICUBIC)
        chans.append(np.asarray(f, np.float32))
    arr = np.stack(chans, axis=2)
    if _DITHER is None:
        rng = np.random.RandomState(777)
        _DITHER = (rng.rand(H, W, 1).astype(np.float32) - 0.5) * (1.5 / 255.0)
    out = np.clip((arr + _DITHER) * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGB").convert("RGBA")


# ------------------------------------------------------------------
# Scalar ray tracing (bundle rays), in each lens's local frame
# ------------------------------------------------------------------
def _basis(U):
    U = np.asarray(U, np.float64)
    U = U / np.linalg.norm(U)
    a = np.array([0.0, 0.0, 1.0]) if abs(U[2]) < 0.9 \
        else np.array([0.0, 1.0, 0.0])
    P1 = np.cross(a, U)
    P1 = P1 / np.linalg.norm(P1)
    P2 = np.cross(U, P1)
    return U, P1, P2


def _sph_hit_l(o, d, cen):
    oc = o - cen
    b = float(d @ oc)
    cc = float(oc @ oc) - RS * RS
    disc = b * b - cc
    if disc <= 0:
        return None
    sq = math.sqrt(disc)
    return (-b - sq, -b + sq)


def _refract_l(I, N, eta):
    cosi = -float(I @ N)
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    if k < 0:
        return None
    return eta * I + (eta * cosi - math.sqrt(k)) * N


def _trace_lens_local(o, d, m):
    """Trace one ray through one lens in local units (axis = +x).
    Returns (points, out_dir, hit). The exit surface is solved
    numerically: g(s) = x(s) - xf(r(s)) changes sign inside the
    glass; marching + bisection finds the root."""
    cenA = np.array([C_OFF, 0.0, 0.0])
    cenB = np.array([-C_OFF, 0.0, 0.0])
    hA = _sph_hit_l(o, d, cenA)
    hB = _sph_hit_l(o, d, cenB)
    if hA is None or hB is None:
        return [o], d, False
    t_in = max(hA[0], hB[0])
    t_far = min(hA[1], hB[1])
    if t_in <= 1e-6 or t_in >= t_far:
        return [o], d, False
    cen_in = cenA if hA[0] >= hB[0] else cenB
    p_in = o + d * t_in
    n_in = (p_in - cen_in) / RS
    d_in = _refract_l(d, n_in, 1.0 / N_GLASS)
    if d_in is None:
        return [o], d, False

    def g(s):
        q = p_in + d_in * s
        r = math.hypot(q[1], q[2])
        return q[0] - float(_xf(r, m))

    s_exit = None
    s_prev, g_prev = 0.0, g(0.0)
    s = 0.02
    while s < 4.5:
        gv = g(s)
        if (g_prev > 0) != (gv > 0):
            a, b = s_prev, s
            for _ in range(48):
                mm = 0.5 * (a + b)
                if (g(a) > 0) == (g(mm) > 0):
                    a = mm
                else:
                    b = mm
            s_exit = 0.5 * (a + b)
            break
        s_prev, g_prev = s, gv
        s += 0.02
    if s_exit is None:
        return [o], d, False
    q = p_in + d_in * s_exit
    r = math.hypot(q[1], q[2])
    if r > 1e-6:
        der = float(_xfp(r, m))
        grad = np.array([1.0, -der * q[1] / r, -der * q[2] / r])
    else:
        grad = np.array([1.0, 0.0, 0.0])
    grad = grad / np.linalg.norm(grad)
    n_opp = -grad
    if float(d_in @ n_opp) > 0:
        n_opp = grad
    d_out = _refract_l(d_in, n_opp, N_GLASS)
    if d_out is None:   # TIR: reflect off the surface normal
        d_out = d_in - 2.0 * float(d_in @ grad) * grad
    return [o, p_in, q], d_out, True


def _lens(C0, U, m, s=1.0):
    return {"C0": np.asarray(C0, np.float64),
            "U": np.asarray(U, np.float64), "m": float(m), "s": float(s)}


def _trace_world(org, dirv, lenses, extend=11.0):
    """Trace one ray through every lens in path order. Returns
    (world points, out_dir)."""
    o = np.asarray(org, np.float64)
    d = np.asarray(dirv, np.float64)
    d = d / np.linalg.norm(d)
    pts = [o]
    order = sorted(lenses, key=lambda L: float((L["C0"] - o) @ d))
    for L in order:
        U, P1, P2 = _basis(L["U"])
        s = L["s"]
        v = (o - L["C0"]) / s
        ol = np.array([v @ U, v @ P1, v @ P2])
        dl = np.array([d @ U, d @ P1, d @ P2])
        dl = dl / np.linalg.norm(dl)
        lp, ld, hit = _trace_lens_local(ol, dl, L["m"])
        if not hit:
            continue
        for p in lp[1:]:
            pts.append(L["C0"] + s * (p[0] * U + p[1] * P1 + p[2] * P2))
        o = pts[-1]
        d = ld[0] * U + ld[1] * P1 + ld[2] * P2
        d = d / np.linalg.norm(d)
    pts.append(o + d * extend)
    return pts, d


def _measure_focal(m=0.0):
    pts, d = _trace_world(np.array([-6.0, 0.04, 0.0]),
                          np.array([1.0, 0.0, 0.0]),
                          [_lens((0, 0, 0), (1, 0, 0), m)], extend=0.1)
    p = pts[-2]
    s = -p[1] / d[1]
    return float(p[0] + d[0] * s)


FOCAL = _measure_focal(0.0)


# ------------------------------------------------------------------
# Vectorised camera-ray shading of the same solids
# ------------------------------------------------------------------
def _shade_lenses(org, d, lenses):
    """Per-pixel glass shading over a list of lenses: the nearest
    entry hit wins; its exit is solved numerically against that
    lens's aspheric profile. Returns (hit, col, alpha, td_out)."""
    best_t = np.full((RH, RW), 1e9, np.float32)
    best = None
    for L in lenses:
        C0 = L["C0"].astype(np.float32)
        U = L["U"].astype(np.float32)
        U = U / np.linalg.norm(U)
        s = np.float32(L["s"])
        RSl = RS * s
        cenA = C0 + (C_OFF * s) * U
        cenB = C0 - (C_OFF * s) * U

        def sph(cen):
            oc = org - cen
            b = np.einsum('ijk,k->ij', d, oc.astype(np.float32))
            cc = float(oc @ oc) - RSl * RSl
            disc = b * b - cc
            sq = np.sqrt(np.maximum(disc, 0))
            return -b - sq, -b + sq, disc

        tnA, tfA, dA = sph(cenA)
        tnB, tfB, dB = sph(cenB)
        t_in = np.maximum(tnA, tnB)
        t_far = np.minimum(tfA, tfB)
        hit = (dA > 0) & (dB > 0) & (t_in > 0.05) & (t_in < t_far)
        take = hit & (t_in < best_t)
        if not np.any(take):
            continue
        P = org[None, None, :] + d * np.maximum(t_in, 0)[..., None]
        cen_in = np.where((tnA >= tnB)[..., None], cenA[None, None, :],
                          cenB[None, None, :])
        cand = {"L": L, "C0": C0, "U": U, "s": s, "t_in": t_in,
                "P": P, "cen_in": cen_in, "RSl": RSl}
        if best is None:
            best = cand
            best_t = np.where(take, t_in, best_t)
        else:
            for k in ("P", "cen_in", "t_in"):
                best[k] = np.where(take[..., None] if k != "t_in"
                                   else take, cand[k], best[k])
            best["meta"] = best.get("meta", [])
            # per-pixel winning lens params, stored flat below
            if "win" not in best:
                best["win"] = []
            best["take_last"] = take
            # store candidate stack for the exit solve
            best.setdefault("stack", []).append((take, cand))
            best_t = np.where(take, t_in, best_t)
    if best is None:
        return (np.zeros((RH, RW), bool), None, None, None)
    # Rebuild the winning candidate per pixel from the stack: the
    # first candidate is the base; later takes overwrite.
    stack = best.get("stack")
    if stack:
        base = {k: best[k] for k in ("P", "cen_in", "t_in")}
        # base already includes later overwrites for P/cen_in/t_in
        # via the loop above; lens params need the same treatment:
        C0w = np.broadcast_to(best["C0"], (RH, RW, 3)).copy() \
            if np.ndim(best["C0"]) == 1 else best["C0"]
        Uw = np.broadcast_to(best["U"], (RH, RW, 3)).copy() \
            if np.ndim(best["U"]) == 1 else best["U"]
        sw = np.full((RH, RW), best["s"], np.float32)
        mw = np.full((RH, RW), best["L"]["m"], np.float32)
        for take, cand in stack:
            C0w = np.where(take[..., None], cand["C0"], C0w)
            Uw = np.where(take[..., None], cand["U"], Uw)
            sw = np.where(take, cand["s"], sw)
            mw = np.where(take, cand["L"]["m"], mw)
    else:
        C0w = np.broadcast_to(best["C0"], (RH, RW, 3))
        Uw = np.broadcast_to(best["U"], (RH, RW, 3))
        sw = np.full((RH, RW), best["s"], np.float32)
        mw = np.full((RH, RW), best["L"]["m"], np.float32)
    P = best["P"]
    cen_in = best["cen_in"]
    RSl_w = RS * sw
    N = (P - cen_in) / RSl_w[..., None]
    V = -d
    ndv = np.clip(np.einsum('ijk,ijk->ij', N, V), 0, 1)
    fres = 0.04 + 0.96 * np.power(1.0 - ndv, 5.0)
    eta = np.float32(1.0 / N_GLASS)
    cosi = ndv
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    td = eta * d + (eta * cosi - np.sqrt(np.maximum(k, 0)))[..., None] * N
    # numeric exit: bisect g(t) = axial(t) - s * xf(r(t)/s)
    def gval(t):
        Q = P + td * t[..., None]
        rel = Q - C0w
        a = np.einsum('ijk,ijk->ij', rel, Uw)
        rv = rel - a[..., None] * Uw
        r = np.sqrt(np.sum(rv * rv, axis=2))
        return a - sw * _xf(np.clip(r / np.maximum(sw, 1e-6), 0, APERT),
                            mw), Q, rv, r
    lo = np.zeros((RH, RW), np.float32)
    hi = np.full((RH, RW), 4.5, np.float32) * np.maximum(sw, 0.05) + 0.4
    glo, _, _, _ = gval(lo)
    for _ in range(11):
        mid = 0.5 * (lo + hi)
        gm, _, _, _ = gval(mid)
        same = (gm > 0) == (glo > 0)
        lo = np.where(same, mid, lo)
        hi = np.where(same, hi, mid)
        glo = np.where(same, gm, glo)
    t_exit = 0.5 * (lo + hi)
    _, P2p, rv, r = gval(t_exit)
    rl = r / np.maximum(sw, 1e-6)
    der = _xfp(np.clip(rl, 0, APERT), mw)
    rsafe = np.maximum(r, 1e-6)
    grad = Uw - (der / rsafe)[..., None] * rv
    grad = grad / np.maximum(
        np.linalg.norm(grad, axis=2, keepdims=True), 1e-6)
    N2 = grad
    eta2 = np.float32(N_GLASS)
    cosi2 = np.clip(np.einsum('ijk,ijk->ij', td, N2), 0, 1)
    k2 = 1.0 - eta2 * eta2 * (1.0 - cosi2 * cosi2)
    tir = k2 < 0
    td_out = eta2 * td - (eta2 * cosi2
                          - np.sqrt(np.maximum(k2, 0)))[..., None] * N2
    refl_in = td - 2.0 * np.einsum('ijk,ijk->ij', td, N2)[..., None] * N2
    td_out = np.where(tir[..., None], refl_in, td_out)
    td_out = td_out / np.maximum(
        np.linalg.norm(td_out, axis=2, keepdims=True), 1e-6)
    R = 2.0 * ndv[..., None] * N - V
    R = R / np.maximum(np.linalg.norm(R, axis=2, keepdims=True), 1e-6)
    env_r = _env(R)
    spec = np.power(np.clip(np.einsum('ijk,k->ij', R, _SUN), 0, 1), 90.0)
    wrap = np.clip((np.einsum('ijk,k->ij', N, _SUN) + 0.6) / 1.6, 0, 1)
    thick = np.clip(t_exit, 0, 3)
    body = np.asarray((0.045, 0.095, 0.155), np.float32)[None, None, :] \
        * (0.40 + 1.05 * wrap[..., None]) \
        * np.exp(-thick[..., None]
                 * np.asarray((0.10, 0.05, 0.02), np.float32)[None, None, :])
    rim = np.power(1.0 - ndv, 3.0)
    col = env_r * (fres[..., None] * 2.2) + body \
        + (rim * (0.25 + 0.75 * wrap))[..., None] \
        * np.asarray((0.10, 0.16, 0.24), np.float32)[None, None, :] \
        + (spec * 3.5)[..., None] \
        * np.asarray((1.0, 0.93, 0.78), np.float32)[None, None, :]
    alpha = np.clip(0.26 + 1.05 * fres, 0, 0.94)
    hit = best_t < 1e8
    return hit, col.astype(np.float32), alpha.astype(np.float32), td_out


# deterministic dust motes drifting in the beam volume
_MOTE_RNG = np.random.RandomState(4301)
_MOTES = []
for _ in range(90):
    _MOTES.append((_MOTE_RNG.uniform(-6.5, 6.5), _MOTE_RNG.uniform(-2.4, 2.6),
                   _MOTE_RNG.uniform(-1.8, 1.8), _MOTE_RNG.uniform(0, 6.28),
                   _MOTE_RNG.uniform(0.3, 1.0)))


_SCENE_CACHE = {}


def _scene_key(cam, lenses, sensor, focal_glow):
    ck = (tuple(np.round(cam.pos, 2)), tuple(np.round(cam.fwd, 3)),
          round(cam.tanf, 4))
    lk = tuple((tuple(np.round(L["C0"], 2)), tuple(np.round(L["U"], 3)),
                round(L["m"], 3), round(L["s"], 3)) for L in lenses)
    sk = None if sensor is None else (tuple(np.round(sensor[0], 2)),
                                      tuple(np.round(sensor[1], 3)),
                                      float(sensor[2]), float(sensor[3]))
    return (ck, lk, sk, round(float(focal_glow), 2))


def _background(cam, lenses, sensor, focal_glow):
    """The static HDR layers — environment, floor, sensor plane
    and the glass shading (GLASS = lens colour before the ray
    glow is folded in) — cached per (quantised camera, lens
    state): long stretches of every beat are static in these
    layers and only the ray glow animates."""
    key = _scene_key(cam, lenses, sensor, focal_glow)
    got = _SCENE_CACHE.get(key)
    if got is not None:
        return got
    org = cam.pos.astype(np.float64)
    d = cam.rays()
    hdr = _env(d)
    if sensor is not None:
        sc, sU, shw, shh = sensor
        sU, sP1, sP2 = _basis(sU)
        sc = np.asarray(sc, np.float64)
        pn = (-sU).astype(np.float32)
        denom = np.einsum('ijk,k->ij', d, pn)
        tp = ((sc - org) @ pn) / np.where(np.abs(denom) < 1e-6, 1e-6, denom)
        Pp = org[None, None, :] + d * tp[..., None]
        rel = Pp - sc[None, None, :]
        lu = np.einsum('ijk,k->ij', rel, sP1.astype(np.float32))
        lv = np.einsum('ijk,k->ij', rel, sP2.astype(np.float32))
        smask = (tp > 0.05) & (np.abs(lu) < shw) & (np.abs(lv) < shh)
        grad = 0.8 + 0.2 * np.clip(lv / max(shh, 1e-6), -1, 1)
        scol = np.asarray((0.016, 0.020, 0.030), np.float32)[None, None, :] \
            * grad[..., None]
        sen_layer = (smask, scol)
    else:
        sen_layer = None
    light_pt = np.asarray(sensor[0], np.float64) if sensor is not None \
        else lenses[0]["C0"] + lenses[0]["U"] / np.linalg.norm(
            lenses[0]["U"]) * FOCAL * lenses[0]["s"]
    tfloor = (-2.60 - org[1]) / np.where(np.abs(d[..., 1]) < 1e-6, 1e-6,
                                         d[..., 1])
    Pf = org[None, None, :] + d * tfloor[..., None]
    Lv = light_pt[None, None, :] - Pf
    dist = np.sqrt(np.sum(Lv * Lv, axis=2)) + 1e-4
    diff = np.clip(Lv[..., 1] / dist, 0, 1) / (1.0 + dist * dist * 0.22)
    pool = (diff * (0.55 + 0.75 * focal_glow))[..., None] \
        * np.asarray((1.0, 0.80, 0.45), np.float32)[None, None, :]
    C0f = lenses[0]["C0"]
    shad = np.exp(-(((Pf[..., 0] - C0f[0]) ** 2) / 2.6
                    + ((Pf[..., 2] - C0f[2]) ** 2) / 0.9))
    base = np.asarray((0.010, 0.011, 0.015), np.float32)[None, None, :] \
        * (1.0 - 0.55 * shad[..., None]) + pool * 0.16
    dh = d.copy()
    dh[..., 1] = 0.001
    dh = dh / np.maximum(np.linalg.norm(dh, axis=2, keepdims=True), 1e-6)
    envh = _env(dh)
    fogf = (1.0 - np.exp(-np.clip(tfloor, 0, 80) * 0.045))[..., None]
    base = base * (1.0 - fogf) + envh * fogf
    m_floor = (d[..., 1] < -1e-5) & (tfloor > 0.05)
    hdr = np.where(m_floor[..., None], base, hdr)
    if sen_layer is not None:
        smask, scol = sen_layer
        hdr = np.where(smask[..., None], scol, hdr)
    hit, gcol, galpha, td_out = _shade_lenses(cam.pos, d, lenses)
    if gcol is not None:
        through = _env(td_out) * np.asarray((0.82, 0.92, 1.05), np.float32)
        glass = through * (1 - galpha[..., None]) + gcol
    else:
        glass = np.zeros_like(hdr)
        hit = np.zeros((RH, RW), bool)
    if len(_SCENE_CACHE) > 48:
        _SCENE_CACHE.clear()
    out = (hdr, hit, glass)
    _SCENE_CACHE[key] = out
    return out


def _render_scene(cam, t, ray_specs, lenses, sensor=None,
                  focal_glow=1.0, exposure=1.12, motes=1.0):
    """Render one 3D frame. lenses: _lens() dicts. sensor: None or
    (centre, U, half_w, half_h) — a dark plane the traced rays
    terminate on, their glow accumulating where they land.
    Returns (full-res RGBA image, info)."""
    BG, hit, GLASS = _background(cam, lenses, sensor, focal_glow)
    sen = None
    if sensor is not None:
        sc, sU, shw, shh = sensor
        sU, sP1, sP2 = _basis(sU)
        sen = (np.asarray(sc, np.float64), sU, sP1, sP2, shw, shh)
    info = {"polys": [], "focal_xy": None, "sensor_hits": []}
    glow = np.zeros((RH, RW, 3), np.float32)
    for spec in ray_specs:
        pts, _d = _trace_world(spec["origin"], spec["dir"], lenses,
                               extend=spec.get("extend", 11.0))
        if sen is not None:
            sc, sU, sP1, sP2, shw, shh = sen
            cut = None
            for i in range(len(pts) - 1):
                a, b = pts[i], pts[i + 1]
                da = float((a - sc) @ sU)
                db = float((b - sc) @ sU)
                if da < 0 <= db and db > da:
                    u = -da / (db - da)
                    cut = (i, a + (b - a) * u)
                    break
            if cut is not None:
                i, p = cut
                pts = pts[:i + 1] + [p]
                rel = p - sc
                if abs(float(rel @ sP1)) < shw and abs(float(rel @ sP2)) < shh:
                    info["sensor_hits"].append(p)
        colf = tuple(c / 255.0 for c in spec["color"])
        proj = [cam.project(p) for p in pts]
        info["polys"].append((proj, spec))
        arc = 0.0
        for i in range(len(pts) - 1):
            pa, pb = proj[i], proj[i + 1]
            if pa is None or pb is None:
                continue
            seglen = math.hypot(pb[0] - pa[0], pb[1] - pa[1])
            steps = max(2, int(seglen / 3.0))
            for s_ in range(steps + 1):
                u = s_ / steps
                x = pa[0] + (pb[0] - pa[0]) * u
                y = pa[1] + (pb[1] - pa[1]) * u
                pulse = 0.78 + 0.34 * math.sin(
                    (arc + seglen * u) * 0.055 - t * 7.0)
                _stamp(glow, x / 2, y / 2, spec.get("width", 4), colf,
                       spec["alpha"] * 0.16 * pulse)
            arc += seglen
        for p in pts[1:-1]:
            pp = cam.project(p)
            if pp:
                _stamp(glow, pp[0] / 2, pp[1] / 2, 5, colf,
                       spec["alpha"] * 0.30)
    for p in info["sensor_hits"]:
        pp = cam.project(p)
        if pp:
            _stamp(glow, pp[0] / 2, pp[1] / 2, 6, (1.0, 0.84, 0.50), 0.55)
            _stamp(glow, pp[0] / 2, pp[1] / 2, 13, (1.0, 0.80, 0.42), 0.16)
    if motes > 0:
        for (mx, my, mz, ph, zz) in _MOTES:
            pp = cam.project((mx + 0.25 * math.sin(0.11 * t + ph),
                              my + 0.20 * math.cos(0.09 * t + ph * 1.7), mz))
            if pp:
                _stamp(glow, pp[0] / 2, pp[1] / 2, 2, (0.55, 0.65, 0.85),
                       0.05 * zz * motes)
    hdr = np.where(hit[..., None], GLASS + glow * 0.45, BG + glow)
    if lenses:
        L0 = lenses[0]
        U0 = L0["U"] / np.linalg.norm(L0["U"])
        fp = L0["C0"] + U0 * FOCAL * L0["s"]
        pp = cam.project(fp)
        if pp:
            info["focal_xy"] = (pp[0], pp[1])
            if sensor is None and focal_glow > 0.003:
                pulse = 0.9 + 0.18 * math.sin(t * 5.1)
                _stamp(hdr, pp[0] / 2, pp[1] / 2, 30, (1.0, 0.82, 0.45),
                       0.55 * focal_glow * pulse)
                _stamp(hdr, pp[0] / 2, pp[1] / 2, 12, (1.0, 0.90, 0.62),
                       0.95 * focal_glow * pulse)
                _stamp(hdr, pp[0] / 2, pp[1] / 2, 5, (1.0, 0.97, 0.88),
                       1.5 * focal_glow)
    im = _r3_finish(hdr, exposure=exposure)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    odr = ImageDraw.Draw(ov)
    for proj, spec in info["polys"]:
        pts2 = [(p[0], p[1]) for p in proj if p is not None]
        if len(pts2) >= 2:
            a = int(120 * spec["alpha"])
            odr.line(pts2, fill=spec["color"] + (a,), width=2)
    im.alpha_composite(ov)
    return im, info


def _bundle(offsets, color=GOLD, alpha=1.0, width=4,
            U=(1.0, 0.0, 0.0), C0=(0.0, 0.0, 0.0), dist=7.0, extend=11.0):
    """Parallel bundle specs: offsets are (perp1, perp2) pairs in
    the plane perpendicular to the axis direction U."""
    U, P1, P2 = _basis(U)
    C0 = np.asarray(C0, np.float64)
    specs = []
    for (a, b) in offsets:
        o = C0 - U * dist + P1 * a + P2 * b
        specs.append({"origin": o, "dir": U.copy(), "color": color,
                      "alpha": alpha, "width": width, "extend": extend})
    return specs


def fmark(im, dr, x, y, label, col, alpha=1.0, dy=-26):
    dr.ellipse([x - 6, y - 6, x + 6, y + 6], fill=mix(BG, col, alpha))
    if label:
        text_a(im, (x, y + dy), label, F(FB, 24), col, alpha, anchor="mm")


# ------------------------------------------------------------------
# 2D overlay helpers kept for the genuinely diagrammatic panels
# (beat 3's route cards, beat 2's profile comparison)
# ------------------------------------------------------------------
GLASS = (110, 170, 220)
GLASS_FILL = (70, 110, 150)


def _lens_points(cx, cy, h, wc, we, kind, n=28):
    right, left = [], []
    for i in range(n + 1):
        y = -h + 2 * h * i / n
        u = abs(y) / h
        if kind == "convex":
            w = wc * math.sqrt(max(0.0, 1 - u * u)) + 1.5
        else:
            w = wc + (we - wc) * u * u
        right.append((cx + w, cy + y))
        left.append((cx - w, cy + y))
    return right, left


def draw_lens(dr, cx, cy, h, wc, we, kind, alpha=1.0, fill=GLASS_FILL):
    right, left = _lens_points(cx, cy, h, wc, we, kind)
    poly = right + left[::-1]
    dr.polygon(poly, fill=mix(BG, fill, alpha))
    dr.line(poly + [poly[0]], fill=mix(BG, GLASS, alpha), width=3)


def _panel(im, dr, box, title, alpha):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    text_a(im, ((box[0] + box[2]) / 2, box[1] + 30), title, F(FB, 25),
           GOLD, alpha, anchor="mm")


# ==================================================================
# 2D CONSTRUCTION REDRAW (Dec 28, 2026 — optics-2d-construction
# standard): every ray/geometric construction now sits on a clean
# dark panel (10, 10, 14) in the section's one diagram language.
# Lenses are TRUE profiles from circular arcs at hero size; the
# spherical-vs-aspheric profile difference is drawn true and large,
# and Beat 2's key visual is the aspheric profile drawn against
# its PARENT SPHERE (the spherical surface's arc extended dashed
# into its full circle, center of curvature marked, radius line
# drawn). Ray fans are traced with real Snell refraction through
# the drawn profiles (2D tracer below): the spherical fan's
# marginal rays cross the axis well short of the paraxial focus;
# the aspheric fan (exit surface departing from its parent sphere,
# tuned departure +19 px at the rim) brings them together.
# The Beat 2 profile-comparison departure is drawn at +26 px
# (exaggerated for legibility, as the old overlay's 26 px was).
# All existing text wording / anchors / gating are preserved;
# the phone plate scene (Beat 4 opening) is unchanged.
# ==================================================================
PANEL_BG = (10, 10, 14)
GLASS_BLUE = (120, 170, 255)
GLASS_EDGE = (200, 220, 255)
AXIS_COL = (172, 172, 168)
SPHERE_DASH = (170, 190, 230)


def _panel_frame():
    return Image.new("RGBA", (W, H), PANEL_BG + (255,))


def _pc(c, a):
    """Colour c at alpha a over the panel ground."""
    return mix(PANEL_BG, c, clamp(a))


def _dashed(dr, pts, fill, width=4, dash=16, gap=12):
    dist = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        if L < 1:
            continue
        s = 0.0
        while s < L:
            step = min(2.0, L - s)
            if ((dist + s + step / 2) % (dash + gap)) < dash:
                dr.line([(x0 + (x1 - x0) * s / L, y0 + (y1 - y0) * s / L),
                         (x0 + (x1 - x0) * (s + step) / L,
                          y0 + (y1 - y0) * (s + step) / L)],
                        fill=fill, width=width)
            s += step
        dist += L


def _dashed_circle(dr, cx, cy, r, fill, width=4, dash=16, gap=12):
    pts = [(cx + r * math.cos(math.radians(a)),
            cy + r * math.sin(math.radians(a))) for a in range(0, 362, 2)]
    _dashed(dr, pts, fill, width, dash, gap)


def _axis(dr, cy, a=1.0, x0=60, x1=1220):
    col = _pc(AXIS_COL, a)
    dr.line([(x0, cy), (x1, cy)], fill=col, width=3)
    dr.polygon([(x1, cy), (x1 - 14, cy - 6), (x1 - 14, cy + 6)], fill=col)


def _lens_outline(cx, cy, R, h, ht=None, dev=0.0, n=48):
    """True biconvex profile from circular arcs. dev = aspheric
    departure of the exit (right) surface at the rim, in px,
    growing as (|y|/h)^4 (positive = rim eased outward, flatter
    slope at the rim). Returns (polygon, left_pts, right_pts)."""
    tc0 = R - math.sqrt(R * R - h * h)
    if ht is None:
        ht = tc0
    left, right = [], []
    for i in range(n + 1):
        y = -h + 2 * h * i / n
        s = math.sqrt(max(R * R - y * y, 0.0))
        left.append((cx - ht + R - s, cy + y))
        right.append((cx + ht - R + s + dev * (abs(y) / h) ** 4, cy + y))
    return right + left[::-1], left, right


def _draw_lens2d(dr, cx, cy, R, h, ht=None, dev=0.0, a=1.0, arrows=True):
    poly, _, _ = _lens_outline(cx, cy, R, h, ht, dev)
    dr.polygon(poly, fill=_pc(GLASS_BLUE, a * 0.37))
    dr.line(poly + [poly[0]], fill=_pc(GLASS_EDGE, a), width=6)
    if arrows:
        ec = _pc(GLASS_EDGE, a)
        dr.polygon([(cx, cy - h - 15), (cx - 7, cy - h + 1),
                    (cx + 7, cy - h + 1)], fill=ec)
        dr.polygon([(cx, cy + h + 15), (cx - 7, cy + h - 1),
                    (cx + 7, cy + h - 1)], fill=ec)
    return poly


def _center_mark(dr, x, y, a=1.0, col=None):
    col = _pc(col or GLASS_EDGE, a)
    dr.line([(x - 9, y), (x + 9, y)], fill=col, width=3)
    dr.line([(x, y - 9), (x, y + 9)], fill=col, width=3)
    dr.ellipse([x - 3, y - 3, x + 3, y + 3], fill=col)


def _focal_mark(dr, im, x, cy, a=1.0):
    col = _pc(GOLD, a)
    dr.line([(x, cy - 9), (x, cy + 9)], fill=col, width=4)
    text_a(im, (x, cy + 28), "F", F(FR, 24), GOLD, a, anchor="mm")


def _ray_arrow(dr, x, y, ang, a=1.0, col=None):
    col = _pc(col or GOLD, a)
    for da in (2.75, -2.75):
        dr.line([(x, y), (x + 13 * math.cos(ang + da),
                          y + 13 * math.sin(ang + da))], fill=col, width=4)


def _draw_ray(dr, pts, a=1.0, width=6):
    if len(pts) < 2 or a <= 0:
        return
    dr.line(pts, fill=_pc(GOLD, a * 0.22), width=12)
    dr.line(pts, fill=_pc(GOLD, a), width=width)


# ------------------------------------------------------------------
# 2D Snell tracer through the drawn profiles (frame coordinates,
# axis horizontal). Entry surface spherical; exit surface carries
# the aspheric departure dev (same convention as _lens_outline).
# ------------------------------------------------------------------
def _refr2(I, Nrm, eta):
    cosi = -(I[0] * Nrm[0] + I[1] * Nrm[1])
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    if k < 0:
        return None
    f = eta * cosi - math.sqrt(k)
    return (eta * I[0] + f * Nrm[0], eta * I[1] + f * Nrm[1])


def _trace_one(px, py, dx, dy, cx, cy, R, h, ht, dev):
    """Trace a ray (point p, unit dir d) through one lens.
    Returns (points_after_entry, out_dir) or None."""
    if ht is None:
        ht = R - math.sqrt(R * R - h * h)
    cen = (cx - ht + R, cy)
    oc = (px - cen[0], py - cen[1])
    b = dx * oc[0] + dy * oc[1]
    c = oc[0] ** 2 + oc[1] ** 2 - R * R
    disc = b * b - c
    if disc <= 0:
        return None
    sq = math.sqrt(disc)
    t_hit = None
    for tt in (-b - sq, -b + sq):
        if tt > 1e-6:
            t_hit = tt
            break
    if t_hit is None:
        return None
    pe = (px + dx * t_hit, py + dy * t_hit)
    ne = ((pe[0] - cen[0]) / R, (pe[1] - cen[1]) / R)
    d = _refr2((dx, dy), ne, 1.0 / 1.52)
    if d is None:
        return None

    def xexit(yrel):
        if abs(yrel) >= R:
            return None
        return cx + ht - R + math.sqrt(R * R - yrel * yrel) \
            + dev * (abs(yrel) / h) ** 4

    def g(s):
        x = pe[0] + d[0] * s
        xe2 = xexit(pe[1] + d[1] * s - cy)
        if xe2 is None:
            return None
        return x - xe2

    s_prev, g_prev = 0.0, g(0.0)
    if g_prev is None:
        return None
    s_exit = None
    s = 0.5
    while s < 900:
        gv = g(s)
        if gv is None:
            return None
        if (g_prev > 0) != (gv > 0):
            lo_, hi_ = s_prev, s
            for _ in range(50):
                mm = 0.5 * (lo_ + hi_)
                if (g(lo_) > 0) == (g(mm) > 0):
                    lo_ = mm
                else:
                    hi_ = mm
            s_exit = 0.5 * (lo_ + hi_)
            break
        s_prev, g_prev = s, gv
        s += 0.5
    if s_exit is None:
        return None
    q = (pe[0] + d[0] * s_exit, pe[1] + d[1] * s_exit)
    yrel = q[1] - cy
    eps = 0.05
    xa, xb = xexit(yrel - eps), xexit(yrel + eps)
    if xa is None or xb is None:
        return None
    dxdy = (xb - xa) / (2 * eps)
    grad = (1.0, -dxdy)
    gl = math.hypot(*grad)
    grad = (grad[0] / gl, grad[1] / gl)
    d2 = _refr2(d, (-grad[0], -grad[1]), 1.52)
    if d2 is None:
        d2 = _refr2(d, grad, 1.52)
    if d2 is None:
        return None
    return (pe, q), d2


def _fan(cx, cy, R, h, ht, dev, heights, x_start=70, stub=110):
    """Parallel bundle from the left through one lens; each exit
    ray is drawn to its axis crossing + a short stub past it.
    Returns (polylines, crossings)."""
    lines, crosses = [], []
    for y0 in heights:
        org = (x_start, cy + y0)
        got = _trace_one(org[0], org[1], 1.0, 0.0, cx, cy, R, h, ht, dev)
        if got is None:
            htv = ht if ht is not None else R - math.sqrt(R * R - h * h)
            lines.append([org, (cx + htv, cy + y0)])
            crosses.append(None)
            continue
        (pe, q), d2 = got
        if abs(d2[1]) < 1e-9:
            end = (q[0] + 700, q[1])
            crosses.append(None)
        else:
            sc = -(q[1] - cy) / d2[1]
            cross = (q[0] + d2[0] * sc, cy)
            end = (cross[0] + d2[0] * stub, cross[1] + d2[1] * stub)
            crosses.append(cross)
        lines.append([org, pe, q, end])
    return lines, crosses


def _meniscus_pts(cx, cy, h, R1, R2, th, n=32):
    """True meniscus (crescent) profile: both surfaces curve the
    same way, front radius R1, back radius R2 > R1."""
    front, back = [], []
    for i in range(n + 1):
        y = -h + 2 * h * i / n
        xf = cx - th / 2 + R1 - math.sqrt(max(R1 * R1 - y * y, 0.0)) \
            - (R1 - math.sqrt(max(R1 * R1 - h * h, 0.0)))
        xb = cx + th / 2 + R2 - math.sqrt(max(R2 * R2 - y * y, 0.0)) \
            - (R2 - math.sqrt(max(R2 * R2 - h * h, 0.0)))
        front.append((xf, cy + y))
        back.append((xb, cy + y))
    return front + back[::-1]


def _stack_polys(xs, fs, sensor_x, heights, x_start=80, cy=360):
    """Thin-lens ray polylines through the stack: the base focal
    lengths fs are scaled by one solved factor so the paraxial
    ray crosses the axis exactly at sensor_x (the stack is a
    corrected system: every height lands on the same point)."""
    def ray(fac, y0):
        pts = [(x_start, cy + y0)]
        y, s, x = y0, 0.0, x_start
        for xi, f in zip(xs, fs):
            y = y + s * (xi - x)
            x = xi
            pts.append((x, cy + y))
            s = s - y / (f / fac)
        if abs(s) < 1e-12:
            return pts, None
        xc = x - y / s
        pts.append((xc, cy))
        return pts, xc

    lo_, hi_ = 0.2, 8.0
    for _ in range(40):
        mid = 0.5 * (lo_ + hi_)
        _, xc = ray(mid, 6.0)
        if xc is None:
            break
        if xc > sensor_x:
            lo_ = mid
        else:
            hi_ = mid
    fac = 0.5 * (lo_ + hi_)
    return [ray(fac, y0)[0] for y0 in heights]


# ==================================================================
# BEAT 1 — The Sphere's Built-In Error (2D constructions on panel)
# ==================================================================
def beat1(t):
    A = anchors(1)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    cy = 380
    im = _panel_frame()
    dr = ImageDraw.Draw(im)
    LCX, LR, LH = 430, 260, 150
    if t < A[4]:
        ga = 1.0 - ease((t - (A[4] - 0.6)) / 0.6) if t > A[4] - 0.6 else 1.0
        _axis(dr, cy, ga)
        _draw_lens2d(dr, LCX, cy, LR, LH, a=ga * ease(t / 0.8))
        # FIX (Dec 29, 2026): label dropped 160 -> 195 (the
        # "Aspheric lens" label's height in beat 2). At y=160 its
        # ink (y 142-167, x 96-303) interleaved with the centred
        # A[2] sub-line's ink (y 126-151, x 271-1009). At y=195
        # the ink is y 177-202: 26 px clear of the sub-line,
        # 50 px above the top ray (y 252), and clear of the
        # dashed parent-sphere arc, which passes >= 25 px above
        # this column (centring the label over the lens at
        # x=430 was rejected: the arc descends to the lens apex
        # straight through that spot).
        text_a(im, (200, 195), "Spherical lens", f_lab, FG,
               ga * ease(t / 0.8), anchor="mm")
        # parent sphere of the exit surface, while curvature is
        # the subject: dashed full circle + center of curvature
        pa = ga * (ease((t - 0.6) / 0.8)
                   - ease((t - 5.9) / 0.6))
        if pa > 0.01:
            ccx = LCX + 47.6 - LR
            _dashed_circle(dr, ccx, cy, LR, _pc(SPHERE_DASH, pa * 0.85),
                           width=4)
            _center_mark(dr, ccx, cy, pa)
        # the traced spherical fan: rim rays cross far short of
        # the paraxial focus — the defect, measured from geometry
        ra = ga * ease((t - 6.5) / 0.8)
        if ra > 0.01:
            lines, crosses = _fan(LCX, cy, LR, LH, None, 0.0,
                                  (0, 50, -50, 95, -95, 128, -128), stub=45)
            for pts in lines:
                _draw_ray(dr, pts, ra)
            for pts in lines[1:2]:
                _ray_arrow(dr, 210, pts[0][1], 0.0, ra)
            _focal_mark(dr, im, LCX + 280, cy, ra)
        text_a(im, (110, 84), "A defect with no alibi", f_big, FG, hdr_gate(t))
        if t >= A[1]:
            text_a(im, (640, cy + 200), "Rim and center never agree on one focus",
                   f_lab, FG, ease((t - A[1]) / 0.6), anchor="mm")
        if t >= A[2]:
            text_a(im, (W / 2, 144), "And yet for centuries, every surface was spherical",
                   f_lab, MUT, ease((t - A[2]) / 0.6), anchor="mm")
        return im
    if t < A[7]:
        # two glass blanks rubbed together: the sphere is what
        # survives — 2D side-profile diagram on the panel: two
        # blanks in cross-section, their facing surfaces wearing
        # into matching spherical arcs (gold), grit between them,
        # sliding arrows showing the rub in every direction
        ga = ease((t - A[4]) / 0.6)
        if t > A[7] - 0.6:
            ga *= 1.0 - ease((t - (A[7] - 0.6)) / 0.6)
        RARC = 647.5
        def _surf_y(x, base):
            dx = x - 640
            return base + (math.sqrt(max(RARC * RARC - dx * dx, 0.0))
                           - math.sqrt(RARC * RARC - 210 * 210))
        top_edge = [(x, _surf_y(x, 330)) for x in range(430, 851, 10)]
        bot_edge = [(x, 760 - _surf_y(x, 330)) for x in range(430, 851, 10)]
        top_poly = [(430, 190), (850, 190)] + top_edge[::-1]
        bot_poly = bot_edge + [(850, 570), (430, 570)]
        dr.polygon(top_poly, fill=_pc(GLASS_BLUE, ga * 0.22))
        dr.line(top_poly + [top_poly[0]], fill=_pc(GLASS_EDGE, ga), width=5)
        dr.polygon(bot_poly, fill=_pc(GLASS_BLUE, ga * 0.22))
        dr.line(bot_poly + [bot_poly[0]], fill=_pc(GLASS_EDGE, ga), width=5)
        dr.line(top_edge, fill=_pc(GOLD, ga), width=7)
        dr.line(bot_edge, fill=_pc(GOLD, ga), width=7)
        rng = np.random.RandomState(7)
        for i in range(42):
            gx = 640 + float(rng.uniform(-150, 150))
            lo = _surf_y(int(gx), 330) + 5
            hi = 760 - _surf_y(int(gx), 330) - 5
            gy = float(rng.uniform(lo, hi)) if hi > lo else 380.0
            dr.ellipse([gx - 2.5, gy - 2.5, gx + 2.5, gy + 2.5],
                       fill=_pc(GOLD if i % 3 else MUT, ga))
        for (ay, sgn) in ((245, 1), (515, -1)):
            dr.line([(500, ay), (780, ay)], fill=_pc(MUT, ga), width=4)
            _ray_arrow(dr, 780 if sgn > 0 else 500, ay, 0.0 if sgn > 0 else math.pi, ga, col=MUT)
            _ray_arrow(dr, 500 if sgn > 0 else 780, ay, math.pi if sgn > 0 else 0.0, ga, col=MUT)
        text_a(im, (110, 84), "A defect with no alibi", f_big, FG, hdr_gate(t))
        text_a(im, (W / 2, 144), "The reason is manufacturing, not preference",
               f_lab, FG, ease((t - A[3]) / 0.6), anchor="mm")
        text_a(im, (640, 610), "Rubbed together with grit, two surfaces wear into matching spheres",
               f_sm, FG, ease((t - A[4]) / 0.6), anchor="mm")
        if t >= A[5]:
            text_a(im, (640, 646), "Grinding makes spheres for free", f_sm,
                   GOLD, ease((t - A[5]) / 0.6), anchor="mm")
        if t >= A[6]:
            text_a(im, (640, 176), "The right curve was known on paper for centuries",
                   f_sm, MUT, ease((t - A[6]) / 0.6), anchor="mm")
        return im
    # the committee of spherical surfaces, traced element by
    # element: four spherical elements bending the bundle by
    # degrees toward a focus no one of them could reach alone
    ga = ease((t - A[7]) / 0.6)
    _axis(dr, cy, ga)
    xs = [300, 520, 740, 960]
    for x in xs:
        _draw_lens2d(dr, x, cy, 1300, 130, ht=18, a=ga)
    lines = []
    for y0 in (0, 45, -45, 90, -90, 120, -120):
        org = (70, cy + y0)
        p, d = org, (1.0, 0.0)
        pts = [org]
        ok = True
        for x in xs:
            got = _trace_one(p[0], p[1], d[0], d[1], x, cy, 1300, 130, 18, 0.0)
            if got is None:
                ok = False
                break
            (pe, q), d = got
            pts += [pe, q]
            p = q
        if ok:
            s_end = (1032 - p[0]) / d[0] if abs(d[0]) > 1e-9 else 0.0
            pts.append((1032, p[1] + d[1] * s_end))
            lines.append(pts)
    for pts in lines:
        _draw_ray(dr, pts, ga)
    if lines:
        _ray_arrow(dr, 180, lines[1][0][1], 0.0, ga)
    # screen at the committee's shared focus
    dr.rectangle([1027, cy - 130, 1037, cy + 130], fill=_pc(PANEL, ga),
                 outline=_pc(EDGE, ga), width=3)
    text_a(im, (1032, cy + 165), "Screen", f_sm, MUT, ga, anchor="mm")
    text_a(im, (110, 84), "A defect with no alibi", f_big, FG, hdr_gate(t))
    text_a(im, (550, cy + 195), "The classic lens — a committee of spherical surfaces",
           f_lab, FG, ease((t - A[7]) / 0.6), anchor="mm")
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "What happened when a surface was finally allowed to be the right shape",
                  ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — A Surface That Changes Its Mind (2D; the parent-sphere
# profile comparison is the key visual, then the traced fan)
# ==================================================================
def beat2(t):
    A = anchors(2)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    cy = 380
    im = _panel_frame()
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Not part of a sphere", f_big, FG, hdr_gate(t))
    # ---- construction 1: the aspheric profile against its
    # parent sphere (sphere first, then the asphere departing)
    g1 = 1.0 - ease((t - (A[2] - 0.6)) / 0.6) if t > A[2] - 0.6 else 1.0
    if g1 > 0.01:
        CCX, CR, PH = 300, 250, 160
        _axis(dr, cy, g1 * ease(t / 0.8), x0=60, x1=900)
        _dashed_circle(dr, CCX, cy, CR, _pc(SPHERE_DASH, g1 * 0.85), width=4)
        _center_mark(dr, CCX, cy, g1)
        # radius line to a point on the arc
        rp = (CCX + math.sqrt(CR * CR - 110 * 110), cy - 110)
        dr.line([(CCX, cy), rp], fill=_pc(SPHERE_DASH, g1 * 0.9), width=3)
        # the spherical surface itself, solid over its parent
        sph = [(CCX + math.sqrt(CR * CR - (y - cy) ** 2), y)
               for y in range(cy - PH, cy + PH + 1, 4)]
        dr.line(sph, fill=_pc(GLASS_EDGE, g1), width=6)
        text_a(im, (225, 182), "Spherical arc", f_sm, MUT,
               g1 * ease(t / 0.8), anchor="mm")
        # the asphere departing from the parent sphere, rim first
        aa = g1 * ease((t - A[1]) / 0.8)
        if aa > 0.01:
            asp = [(x + 26 * (abs(y - cy) / PH) ** 4, y) for (x, y) in sph]
            dr.line(asp, fill=_pc(CYAN, aa), width=6)
            text_a(im, (790, cy - 168), "Aspheric profile — flatter at the rim",
                   f_sm, CYAN, g1 * ease((t - A[1]) / 0.6), anchor="mm")
            text_a(im, (790, cy + 295), "Curvature: one value at the center, another at the rim",
                   f_sm, FG, g1 * ease((t - A[1]) / 0.6), anchor="mm")
    # ---- construction 2: the traced aspheric fan — every ray
    # to one focus, at full aperture
    g2 = ease((t - A[2]) / 0.6) if t >= A[2] else 0.0
    if g2 > 0.01:
        LCX, LR, LH = 430, 260, 150
        _axis(dr, cy, g2)
        _draw_lens2d(dr, LCX, cy, LR, LH, dev=19, a=g2)
        text_a(im, (LCX, 195), "Aspheric lens", f_lab, FG, g2, anchor="mm")
        lines, crosses = _fan(LCX, cy, LR, LH, None, 19.0,
                              (0, 50, -50, 95, -95, 128, -128))
        for pts in lines:
            _draw_ray(dr, pts, g2)
        _ray_arrow(dr, 210, lines[1][0][1], 0.0, g2)
        fx = LCX + 280
        _focal_mark(dr, im, fx, cy, g2 * ease((t - A[2]) / 0.6))
        dr.ellipse([fx - 6, cy - 6, fx + 6, cy + 6], fill=_pc(GOLD, g2))
        text_a(im, (fx + 30, cy + 120), "One focus — at full aperture", F(FB, 24),
               GOLD, g2 * ease((t - A[2]) / 0.6), anchor="mm")
    if t >= A[3]:
        _chip(im, dr, (120, 560, 620, 648),
              "One asphere does the work of several",
              "Smaller, lighter — and often faster",
              ease((t - A[3]) / 0.6))
    if t >= A[5]:
        text_a(im, (930, 130), "The sphere: one number — its radius", f_lab,
               MUT, ease((t - A[5]) / 0.6), anchor="mm")
    if t >= A[6]:
        text_a(im, (930, 172), "The asphere: a formula — and it can be aimed",
               f_lab, CYAN, ease((t - A[6]) / 0.6), anchor="mm")
    return im


_ROUTE_CACHE = {}


def _route_plate(im, fname, slot, alpha):
    """Cinematic photographic plate pasted into a beat-3 panel slot
    (Dec 31, 2026 — owner direction: the four manufacturing routes
    shown, not symbolized; the pictograms are gone). Cover-crops
    the still to the slot, fades it in on the panel's own alpha,
    thin edge in the panel idiom. Panel layout, gold headers and
    captions are exactly as before."""
    if alpha <= 0.003:
        return
    x0, y0, x1, y1 = [int(v) for v in slot]
    w, h = x1 - x0, y1 - y0
    key = (fname, w, h)
    if key not in _ROUTE_CACHE:
        src = Image.open(os.path.join(CLIPS, fname)).convert("RGB")
        s = max(w / src.width, h / src.height)
        r = src.resize((max(w, round(src.width * s)),
                        max(h, round(src.height * s))), Image.LANCZOS)
        cx, cy = (r.width - w) // 2, (r.height - h) // 2
        _ROUTE_CACHE[key] = r.crop((cx, cy, cx + w, cy + h))
    tile = _ROUTE_CACHE[key]
    if alpha < 0.999:
        tile = Image.blend(Image.new("RGB", (w, h), PANEL_BG), tile,
                           alpha)
    im.paste(tile, (x0, y0))
    dr = ImageDraw.Draw(im)
    dr.rectangle([x0, y0, x1 - 1, y1 - 1],
                 outline=mix(PANEL_BG, EDGE, alpha), width=2)


# ==================================================================
# BEAT 3 — Making the Unround (the four routes as named panels on
# the clean panel ground; wording, boxes and anchors unchanged.
# Dec 31, 2026: each panel's pictogram is replaced by a cinematic
# photographic plate of the actual process, in the same slot.)
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = _panel_frame()
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Four routes to the unround", f_big, FG, hdr_gate(t))
    boxes = [(90, 150, 610, 400), (670, 150, 1190, 400),
             (90, 430, 610, 680), (670, 430, 1190, 680)]
    if t >= A[1]:
        a = ease((t - A[1]) / 0.7)
        _panel(im, dr, boxes[0], "Ground and polished", a)
        _route_plate(im, "plate-grind.png", (108, 198, 592, 350), a)
        _cap_fit(im, (350, 372), "Computer-guided tools — one surface at a time, priced like it", a)
    if t >= A[2]:
        a = ease((t - A[2]) / 0.7)
        _panel(im, dr, boxes[1], "Molded glass", a)
        _route_plate(im, "plate-mold-glass.png", (688, 198, 1172, 350), a)
        _cap_fit(im, (930, 372), "Softened glass, pressed into an aspheric mold", a)
    if t >= A[3]:
        a = ease((t - A[3]) / 0.7)
        _panel(im, dr, boxes[2], "Molded plastic", a)
        _route_plate(im, "plate-mold-plastic.png", (108, 478, 592, 630), a)
        _cap_fit(im, (350, 656), "Injection-molded — almost free, a softer material", a)
    if t >= A[4]:
        a = ease((t - A[4]) / 0.7)
        _panel(im, dr, boxes[3], "The hybrid", a)
        _route_plate(im, "plate-hybrid.png", (688, 478, 1172, 630), a)
        _cap_fit(im, (930, 656), "A polymer skin in the aspheric curve, on spherical glass", a)
    if t >= A[5]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 610, "The asphere is never free — it is bought where its correction is worth most",
                  ease((t - A[5]) / 0.6))
    return im


# ==================================================================
# BEAT 4 — The Phone in Your Pocket (phone plate scene kept; the
# stack is a 2D construction on the panel; final-beat exit per
# the standard: everything tied to the construction fades out
# from the last sentence's anchor, the closing line stands alone)
# ==================================================================
def _beat4_stack(t, A):
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    cy = 360
    im = _panel_frame()
    dr = ImageDraw.Draw(im)
    xs = [320, 410, 500, 590, 680, 770]
    sen_x = 1010
    u_shrink = ease((t - A[5]) / 2.0) if t >= A[5] else 0.0
    ga0 = ease((t - A[2]) / 0.6)
    _axis(dr, cy, ga0, x0=60, x1=1180)
    # sensor
    dr.rectangle([sen_x - 5, cy - 90, sen_x + 5, cy + 90],
                 fill=_pc(PANEL, ga0), outline=_pc(EDGE, ga0), width=3)
    text_a(im, (926, cy + 84), "Sensor", f_sm, MUT, ga0, anchor="mm")
    # elements: meniscus / biconvex alternating true profiles;
    # four stand from A[2], all six from A[4]
    pos = []
    for i, x in enumerate(xs):
        if not (t >= A[4] or i < 4):
            pos.append(None)
            continue
        a_in = ease((t - (A[4] if i >= 4 else A[2])) / 0.6)
        yoff, shrink_a = 0.0, 1.0
        if i in (0, 1, 4, 5):
            yoff = (1 if i % 2 == 0 else -1) * u_shrink * 300
            shrink_a = 1.0 - u_shrink
        x2 = x + (u_shrink * 110 if i in (2, 3) else 0)
        pos.append((x2, yoff, a_in * shrink_a))
    def draw_elems(alpha_scale=1.0):
        for i, p in enumerate(pos):
            if p is None:
                continue
            x2, yoff, ea = p
            ea *= alpha_scale
            if ea <= 0.01:
                continue
            if i % 2 == 0:
                poly = _meniscus_pts(x2, cy + yoff, 75, 130, 210, 16)
            else:
                poly, _, _ = _lens_outline(x2, cy + yoff, 190, 75)
            dr.polygon(poly, fill=_pc(GLASS_BLUE, ea * 0.37))
            dr.line(poly + [poly[0]], fill=_pc(GLASS_EDGE, ea), width=4)
    # rays through the full stack from A[4], fading as the
    # flagship shrink begins; the surviving pair re-traced after
    if t >= A[4]:
        ra = ease((t - A[4]) / 0.6) * (1.0 - u_shrink)
        if ra > 0.01:
            for pts in _stack_polys(xs, [260, -420, 300, 520, -380, 240],
                                    sen_x, (0, 28, -28, 56, -56), cy=cy):
                _draw_ray(dr, pts, ra, width=5)
    if t >= A[5] and u_shrink >= 1.0:
        ra = ease((t - (A[5] + 2.2)) / 0.6)
        if ra > 0.01:
            pair_xs = [500 + 110, 590 + 110]
            for pts in _stack_polys(pair_xs, [300, 520], sen_x,
                                    (0, 28, -28, 56, -56), cy=cy):
                _draw_ray(dr, pts, ra, width=5)
    draw_elems()
    text_a(im, (110, 84), "A stack only a few millimetres tall", f_big, FG,
           ease((t - A[2]) / 0.6))
    if t >= A[3]:
        text_a(im, (600, cy - 140), "No room for the committee of spheres", f_lab,
               FG, ease((t - A[3]) / 0.6), anchor="mm")
    if t >= A[4]:
        text_a(im, (600, cy + 150), "Five, six, seven elements — essentially every surface aspheric",
               f_lab, CYAN, ease((t - A[4]) / 0.6), anchor="mm")
    if t >= A[5]:
        _chip(im, dr, (760, 110, 1180, 198), "Flagship camera lenses",
              "One or two aspheres — hand-carryable at full aperture",
              ease((t - A[5]) / 0.6))
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "The sphere reigned because it was the shape manufacturing could make",
                  ease((t - A[6]) / 0.6))
    return im


def beat4(t):
    A = anchors(4)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        im = Image.new("RGBA", (W, H), BG + (255,))
        pr = _plate("plate-phone.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "First owned in disc players — worth most in a telephone",
               f_big, FG, hdr_gate(t))
        return _cine(im)
    sc = _beat4_stack(t, A)
    if t >= A[7]:
        fade = 1.0 - ease((t - A[7]) / 1.5)
        im = Image.blend(_panel_frame(), sc, clamp(fade))
        dr = ImageDraw.Draw(im)
        text_a(im, (W / 2, 560), "Manufacturing catches up with geometry — next, the elements move",
               f_lab, GOLD, ease((t - A[7]) / 0.6), anchor="mm")
        return im
    return sc




if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
