"""Animated clips for the Diffraction episode — What is Diffraction? (1280x720).

Created Dec 20, 2026, from the owner-approved script draft of the
same day (Ep38 of the 101-episode order). Four beats rendered at
FULL segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.
Cinematic plates carry the scene beats per the owner's Dec 14,
2026 cinematic-first ruling; programmatic overlays carry the
information.

Dec 26, 2026 REWORK (owner rulings, Color chat): the episode was
trimmed (800 -> 603 narration words; camera-aperture material cut,
plan: doc-review/diffraction-trim-plan-2026-12-26.md) and every
weak visual was rebuilt as a COMPUTED wave field. The wave fields
are analytic Huygens sums: every point of an opening is a point
source (the narration's own model), the steady-state complex field
is precomputed once per scene state at half resolution, and each
frame evaluates Re(U e^{-iwt}) — amplitude rendered as glowing
light on darkness. A full wave-equation sim was rejected on
performance grounds: the Huygens sum is exact for this geometry
(monochromatic steady state, thin screen) and costs one complex
field per aperture state instead of a time-stepped grid.

  Beat 1 — tidy rays (kept), then the Huygens field through a
  gap: narrow gap fan, doorway-wide gap (fan squeezed to a
  sliver), pinhole (spread takes over), aperture morphs timed to
  the sentences; diffraction chip on its spoken word.
  Beat 2 — the slit landing pattern as the true sinc^2 profile
  rendered as light landing on a screen (computed glow, side
  lobes at their true relative heights); the true Airy pattern
  (intensity (2 J1(x)/x)^2, J1 by numerical integration) and the
  star plate KEPT from the original production.
  Beat 3 — the grating as a six-wavelength Huygens field: white
  plane wave in, orders out at the grating-equation angles
  sin(theta) = m * lambda / d with the scene's own d and lambdas
  (second order cuts off for red, as it should); the CD plate is
  KEPT; the spectrograph / measurement tail is a detector-scale
  sequence — sharp emission lines landing on a ruled scale,
  refraction's smeared sort shown soft against diffraction's
  precise lines.
  Beat 4 — NEW (the beat was rebuilt by the trim): two computed
  Airy disks drift together until their overlap merges them into
  one smudge — the diffraction limit — with the F-Number pointer
  carried as a chip.

Dec 27, 2026 OPENING REWORK (owner ruling: "Diffraction needs
better intro 3d animation sequence"): the flat tidy-rays opening
of beat 1 (three gold lines on black) is replaced by a genuine
3D sequence — a volumetric ray vignette (mirror bounce, glass
block bend, one ray spearing the slit) that dissolves as a
physical light-SHEET wave train arrives, passes the slit and
fans into the geometric shadow, the camera craning up to the
top-down framing the 2D Huygens scene then takes over (a 1 s
crossfade lands the handoff at A[2]). Same day, the beat-2 Airy
scene's bottom annotations were re-staged: the two y=610 band
lines no longer draw on top of each other past A[5], and the
side notes move up and leave before the 84% line arrives.

PIL + numpy + stdlib only (the Mac build must run this). Plates
are read through the PlateReader below and ping-ponged so there
is no loop join.
"""
import json, math, os, subprocess, sys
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
def _easea(u):
    u = np.clip(u, 0.0, 1.0); return u * u * (3 - 2 * u)
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))

# Header-pill gate (M1 fix, Dec 27, 2026 sweep): build_umbrella
# overlays the topic header pill for the first ~2.9 s of every beat;
# a beat-start headline drawn from t=0 ghosts through the pill and
# its orange rule strikes through the glyphs. Beat-start headlines
# hold at zero alpha until the pill clears, then ease in.
HDR_CLEAR = 3.0


def hdr_gate(t):
    if t < HDR_CLEAR - 0.5:
        return 0.0
    if t >= HDR_CLEAR:
        return 1.0
    return ease((t - (HDR_CLEAR - 0.5)) / 0.5)


FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.43, 2: 0.19, 3: 0.27}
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
# Shared: the true Airy profile, J1 by numerical integration
# ==================================================================
def _airy_img(size=360, scale=26.0, col=(235, 240, 255)):
    """Radial Airy disk image: intensity (2 J1(x)/x)^2, x = r/scale."""
    th = np.linspace(0, np.pi, 241)
    dth = th[1] - th[0]
    yy, xx = np.mgrid[0:size, 0:size]
    r = np.sqrt((xx - size / 2) ** 2 + (yy - size / 2) ** 2) / scale
    xs = np.unique(np.round(r.ravel(), 3))
    prof = np.empty(len(xs))
    for i, x in enumerate(xs):
        if x < 1e-6:
            prof[i] = 1.0
            continue
        v = np.cos(x * np.sin(th) - th)
        j1 = (v.sum() - 0.5 * (v[0] + v[-1])) * dth / np.pi
        prof[i] = (2 * j1 / x) ** 2
    inten = np.interp(r, xs, prof)
    a = np.zeros((size, size, 4), dtype=np.uint8)
    for c in range(3):
        a[..., c] = col[c]
    alpha = np.clip(inten, 0, 1) ** 0.55 * 255
    # Radial feather to zero at the tile edge: the Airy tail is
    # still ~6% at the rim, which pasted as a hard square edge
    # (visible tile rectangles in the Dec 26 proofs). The feather
    # starts past the second ring (d = 0.80 of half-size), where
    # the tail is already under 3% — no visible pattern is lost.
    d = (r * scale) / (size / 2.0)
    feather = np.ones_like(d)
    m = (d > 0.80) & (d < 1.0)
    feather[m] = 0.5 * (1 + np.cos(np.pi * (d[m] - 0.80) / 0.20))
    feather[d >= 1.0] = 0.0
    a[..., 3] = (alpha * feather).astype(np.uint8)
    return Image.fromarray(a, "RGBA")

_AIRY = None
def airy():
    global _AIRY
    if _AIRY is None:
        _AIRY = _airy_img()
    return _AIRY


# ==================================================================
# Wave-field engine (Dec 26, 2026 rework) — analytic Huygens sums.
# The steady-state complex field U of a monochromatic wave through
# a screen is precomputed ONCE per scene state on a half-resolution
# grid (640x360); each frame evaluates Re(U * e^{-i w t}) and maps
# amplitude to glowing light. Every opening point is a source with
# the incident wave's phase at the screen — the narration's own
# model ("every point of the opening — a small source of its own").
# ==================================================================
from PIL import ImageFilter  # noqa: E402

SW, SH = 640, 360
_GX, _GY = np.meshgrid(np.arange(SW, dtype=np.float64),
                       np.arange(SH, dtype=np.float64))
# Vertical feather: the lit stage fades out above/below the screen.
_vw = np.clip(np.minimum((_GY - 12) / 30.0, (348 - _GY) / 30.0), 0.0, 1.0)
_VWIN = (_vw * _vw * (3 - 2 * _vw)).astype(np.complex128)
WAVE_C = 55.0          # wave speed, half-res px / s (all scenes)
FIELD_LAM = 13.0       # beat-1 wavelength, half-res px


def _huygens_U(xb, src_ys, lam):
    """Complex steady-state field for a plane wave of wavelength
    lam (half-res px) incident from the left on a screen at column
    xb, radiating from the source points src_ys (half-res rows).
    Normalised so the field peaks near unit amplitude."""
    k = 2 * np.pi / lam
    U = np.zeros((SH, SW), dtype=np.complex128)
    U[:, :xb] = np.exp(1j * k * _GX[:, :xb])
    acc = np.zeros((SH, SW - xb), dtype=np.complex128)
    xs = _GX[:, xb:] - xb
    for sy in src_ys:
        r = np.sqrt(xs ** 2 + (_GY[:, xb:] - sy) ** 2)
        acc += np.exp(1j * k * r) / np.sqrt(np.maximum(r, 0.6 * lam))
    U[:, xb:] = acc * np.exp(1j * k * xb)
    U *= _VWIN
    # Gain from the axis itself: the field a short throw past the
    # screen, on the sources' centroid row, is set to ~0.95, so the
    # diffracted side reads at every aperture size while the
    # natural 1/sqrt(r) decay still shows as a gentle falloff.
    cy = int(round(float(np.mean(src_ys))))
    ref = np.median(np.abs(U[max(0, cy - 3):cy + 4, xb + 40:xb + 100]))
    if ref > 0:
        U[:, xb:] *= 0.95 / ref
    return U


def _cmap(A):
    """Signed amplitude -> glowing blue-white light on darkness."""
    pos = (np.clip(A, 0, 1.3) / 1.3) ** 1.25
    neg = (np.clip(-A, 0, 1.3) / 1.3) ** 1.25
    r = 12 + pos * 165 + neg * 8
    g = 12 + pos * 195 + neg * 30
    b = 16 + pos * 240 + neg * 105
    img = np.clip(np.dstack([r, g, b]), 0, 255).astype(np.uint8)
    im = Image.fromarray(img, "RGB").filter(ImageFilter.GaussianBlur(1.0))
    return im.resize((W, H), Image.BICUBIC).convert("RGBA")


def _field_U1(half_h):
    """Beat-1 aperture states: gap half-height (half-res px)."""
    if not hasattr(_field_U1, "cache"):
        _field_U1.cache = {}
    if half_h not in _field_U1.cache:
        ys = np.arange(180 - half_h, 180 + half_h + 0.1, 4.0)
        _field_U1.cache[half_h] = _huygens_U(316, ys, FIELD_LAM)
    return _field_U1.cache[half_h]


# Beat-3 grating: six wavelengths (half-res px) with spectral
# colors; groove spacing d = 24 half-res px, 11 grooves. First
# order angles from the grating equation sin(theta) = lambda / d:
# 40.5 / 37.5 / 35.4 / 31.9 / 28.1 / 24.9 degrees — and the second
# order correctly cuts off for the long wavelengths (2*lambda > d).
GRAT_D = 24.0
GRAT_LAMS = [(15.6, (255, 64, 44)), (14.6, (255, 140, 32)),
             (13.9, (255, 216, 64)), (12.7, (96, 232, 116)),
             (11.3, (72, 132, 255)), (10.1, (154, 96, 255))]


def _field_U3(lam):
    if not hasattr(_field_U3, "cache"):
        _field_U3.cache = {}
    if lam not in _field_U3.cache:
        ys = [180 + (j - 5) * GRAT_D for j in range(11)]
        _field_U3.cache[lam] = _huygens_U(230, ys, lam)
    return _field_U3.cache[lam]


def _grating_img(t):
    """Six-wavelength grating field. Different wavelengths are
    incoherent, so their intensities add. The right side is the
    grating's Fraunhofer pattern — the far field a lens (or a
    long throw) actually shows: for each wavelength the intensity
    in direction theta is the grating factor
    [sin(N psi/2) / (N sin(psi/2))]^2, psi = k d sin(theta),
    times the single-groove envelope, so the orders sit exactly
    at sin(theta) = m * lambda / d with their true widths and
    cutoffs (red gets no second order: 2*lambda > d). A radial
    phase shimmer keeps the light visibly traveling outward
    along the fans. The left side is the incoming white wave."""
    acc = np.zeros((SH, SW, 3), dtype=np.float64)
    # incoming white wave (single effective wavelength, neutral)
    A = np.cos((2 * np.pi / FIELD_LAM) * _GX
               - (2 * np.pi * WAVE_C / FIELD_LAM) * t)
    left = np.zeros((SH, SW, 3), dtype=np.float64)
    pos = (np.clip(A, 0, 1.2) / 1.2) ** 1.25
    neg = (np.clip(-A, 0, 1.2) / 1.2) ** 1.25
    for ch, (pc, nc) in enumerate(((215, 26), (222, 60), (232, 120))):
        left[..., ch] = 10 + pos * pc + neg * nc
    left *= _VWIN.real[..., None]
    acc += left * (_GX < 230)[..., None]
    # far-field fans per wavelength
    for lam, col in GRAT_LAMS:
        F = _fan_field(lam)
        shim = 0.72 + 0.28 * np.cos(
            (2 * np.pi / lam) * _RAD - (2 * np.pi * WAVE_C / lam) * t)
        acc += (F * shim)[..., None] * np.array(col, dtype=np.float64)
    out = np.clip(acc, 0, 255)
    im = Image.fromarray(out.astype(np.uint8), "RGB")
    im = im.filter(ImageFilter.GaussianBlur(1.0))
    return im.resize((W, H), Image.BICUBIC).convert("RGBA")


_RAD = np.sqrt(np.clip(_GX - 230, 0, None) ** 2 + (_GY - 180) ** 2)
_SINTH = np.where(_RAD > 1e-6, (_GY - 180) / np.maximum(_RAD, 1e-6), 0.0)


def _fan_field(lam):
    """Stationary far-field intensity fan for one wavelength
    (right of the grating plane), peak-normalised."""
    if not hasattr(_fan_field, "cache"):
        _fan_field.cache = {}
    if lam in _fan_field.cache:
        return _fan_field.cache[lam]
    N = 11
    psi = 2 * np.pi * GRAT_D * _SINTH / lam
    num = np.sin(N * psi / 2)
    den = N * np.sin(psi / 2)
    fac = np.where(np.abs(den) < 1e-9, 1.0, (num / den) ** 2)
    env = np.sinc(8.0 * _SINTH / lam) ** 2     # groove-width envelope
    F = fac * env
    F *= (1.0 / (1.0 + _RAD / 520.0))          # gentle throw falloff
    F *= np.clip((_RAD - 10) / 46.0, 0, 1)     # fade in off the plane
    F *= _VWIN.real
    F[:, :231] = 0.0
    _fan_field.cache[lam] = F
    return F


# ==================================================================
# Beat-3 tail: the spectrograph / measurement sequence (Dec 26,
# 2026). A distant star's light, sorted by a grating, lands as
# sharp bright (and dark) lines on a ruled detector scale. Landing
# heights come from the grating equation with the same six
# wavelengths as the field scene and the spectrograph's coarser
# grating (SPEC_D, full-res px): sin(theta) = lambda / d, thrown
# 486 px from grating to detector.
# ==================================================================
SPEC_D = 84.0


def _spec_ys():
    out = []
    for lam, col in GRAT_LAMS:
        th = math.asin((2 * lam) / SPEC_D)
        out.append((300 + 486 * math.tan(th), col))
    return out


_STARS = None


def _stars():
    global _STARS
    if _STARS is None:
        rng = np.random.default_rng(11)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        for _ in range(150):
            x, y = rng.uniform(0, W), rng.uniform(0, H)
            b = rng.uniform(0.25, 1.0) ** 2.2
            r = 1 if b < 0.6 else 2
            od.ellipse([x - r, y - r, x + r, y + r],
                       fill=(205, 222, 255, int(170 * b)))
        yy, xx = np.mgrid[0:121, 0:121]
        spr = np.exp(-(((xx - 60) ** 2 + (yy - 60) ** 2) / (2 * 24.0 ** 2)))
        halo = np.zeros((121, 121, 4), dtype=np.uint8)
        halo[..., 0] = 190; halo[..., 1] = 212; halo[..., 2] = 255
        halo[..., 3] = (spr * 150).astype(np.uint8)
        ov.alpha_composite(Image.fromarray(halo, "RGBA"), (155, 90))
        od = ImageDraw.Draw(ov)
        od.ellipse([209, 144, 221, 156], fill=(240, 246, 255, 255))
        _STARS = ov
    return _STARS


def _measure_frame(t, A):
    """Beat 3 from A[5]: S5 the spectrograph's lines land on the
    scale; S6 refraction's smeared sort ghosts over them; S7 the
    lines return at full strength and get measured."""
    im = Image.new("RGBA", (W, H), BG + (255,))
    im.alpha_composite(_stars())
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32)
    lines = _spec_ys()           # red (longest wavelength) last-lowest
    phase = 0 if t < A[6] else (1 if t < A[7] else 2)
    dim = 0.45 if phase == 1 else 1.0
    beam_a = ease((t - A[5]) / 1.2) * (0.5 if phase == 1 else 1.0)
    if beam_a > 0:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        od.polygon([(520, 294), (1006, 288), (1006, 312), (520, 306)],
                   fill=(235, 240, 255, int(50 * beam_a)))
        for y, col in lines:
            od.polygon([(520, 300), (1006, y - 9), (1006, y + 9)],
                       fill=col + (int(46 * beam_a),))
        im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(7)))
        dr = ImageDraw.Draw(im)
    # the grating glyph and the detector with its ruled scale
    dr.rectangle([512, 208, 528, 392], fill=(24, 24, 32),
                 outline=(95, 95, 110), width=2)
    for j in range(7):
        y = 224 + j * 26
        dr.line([528, y, 538, y], fill=(150, 150, 165), width=2)
    dr.rectangle([1006, 60, 1036, 660], fill=(16, 16, 22),
                 outline=(90, 90, 105), width=2)
    tick_a = ease((t - A[5] - 1.2) / 1.0)
    if tick_a > 0:
        tc = mix(BG, MUT, tick_a)
        for yy in range(75, 660, 30):
            ln = 18 if (yy - 75) % 150 == 0 else 10
            dr.line([1006 - ln, yy, 1006, yy], fill=tc, width=2)
    band_a = ease((t - A[5] - 0.4) / 0.8) * dim
    if band_a > 0:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        od.rectangle([1010, 372, 1032, 540],
                     fill=(200, 214, 255, int(36 * band_a)))
        for gy in (447, 463):
            od.rectangle([1010, gy, 1032, gy + 5],
                         fill=(16, 16, 22, int(220 * band_a)))
        im.alpha_composite(ov)
        dr = ImageDraw.Draw(im)
    for i, (y, col) in enumerate(lines):
        a = ease((t - A[5] - 0.5 - i * 0.5) / 0.6) * dim
        if a <= 0:
            continue
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        od.rectangle([1009, y - 3, 1033, y + 3], fill=col + (int(235 * a),))
        od.rectangle([1013, y - 7, 1029, y + 7], fill=col + (int(70 * a),))
        im.alpha_composite(ov)
        dr = ImageDraw.Draw(im)
    if phase == 1:
        # refraction's sort: a smeared wash — pretty, and imprecise
        cols = np.array([c for _, c in reversed(lines)], dtype=np.float64)
        grad = np.zeros((90, 700, 4), dtype=np.uint8)
        for xi in range(700):
            u = xi / 699 * (len(cols) - 1)
            j = int(u); f = u - j
            c = cols[j] * (1 - f) + cols[min(j + 1, len(cols) - 1)] * f
            grad[:, xi, 0], grad[:, xi, 1], grad[:, xi, 2] = c
            grad[:, xi, 3] = 90
        sm = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sm.alpha_composite(Image.fromarray(grad, "RGBA"), (290, 105))
        im.alpha_composite(sm.filter(ImageFilter.GaussianBlur(16)))
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "Refraction sorted colors as a side effect — lens makers called it a defect",
                  ease((t - A[6]) / 0.6))
    elif phase == 2:
        a = ease((t - A[7]) / 0.7)
        if a > 0:
            hc = mix(BG, GOLD, a)
            y_top, y_bot = lines[-1][0], lines[0][0]
            for y in (y_top, y_bot):
                dr.line([966, y, 1000, y], fill=hc, width=2)
                dr.polygon([(1000, y), (988, y - 6), (988, y + 6)], fill=hc)
            dr.line([1062, y_top, 1062, y_bot], fill=hc, width=2)
            dr.line([1050, y_top, 1074, y_top], fill=hc, width=2)
            dr.line([1050, y_bot, 1074, y_bot], fill=hc, width=2)
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "Diffraction sorts them on purpose, precisely — measurement is built on it",
                  ease((t - A[7]) / 0.6))
    else:
        text_a(im, (110, 84), "The spectrograph — reading a distant star",
               f_big, FG, ease((t - A[5]) / 0.6))
        _paste_band(im, ease((t - A[5] - 0.5) / 0.6))
        _band_fit(im, 610, "Bright and dark lines — which elements are glowing",
                  ease((t - A[5] - 0.5) / 0.6))
    return im


# ==================================================================
# OPENING 3D ENGINE (Dec 27, 2026) — genuine 3D opening sequence
# for beat 1, adapted from the scattering episode's true-3D
# engine: perspective camera, analytic box intersections, a
# fixed-step single-scattering march for the volumetric ray
# vignette + fog, HDR tonemap finish. The wave itself is a
# physical light SHEET in the plane y=0, integrated analytically
# per pixel (a thin slab would fall between march steps): plane
# wave in, Huygens sum out — the same source model as the 2D
# field scene, so the crane-up to top-down at the end of the
# opening lands on the very stage the diagram scene draws.
#
# World: light travels along +z. A barrier wall (two boxes,
# z in [-0.35, 0.35]) spans x in [-7.5, 7.5] with a vertical slit
# |x| < SLIT_H. Ray vignette furniture, all in the sheet plane:
# a mirror at (-2.3, 0, -3.2) bouncing a beam to -x, a glass
# block x in [1.0, 3.6], z in [-3.9, -1.5] bending a beam
# (n = 1.5, angles from Snell's law), and one central ray that
# spears the slit dead straight — the ray prediction the wave
# is about to fail.
# ==================================================================
RW3, RH3 = 640, 360
LAM3 = 0.85              # wavelength, world units
C3 = 3.6                 # wave speed, world units / s
K3 = 2 * math.pi / LAM3
OM3 = K3 * C3
SLIT_H = 1.05            # slit half-width, world units
WAVE_T0 = 5.7            # wave train enters the stage
ZF0 = -9.5               # train front position at WAVE_T0
T_HIT = WAVE_T0 - ZF0 / C3    # front reaches the barrier (z=0)
GOLD3 = (1.0, 0.82, 0.42)
SHEET_POS = (0.62, 0.76, 1.0)
SHEET_NEG = (0.05, 0.14, 0.42)


class _Cam3:
    def __init__(self, pos, look, up_hint, fov=50.0):
        self.pos = np.asarray(pos, np.float32)
        fwd = np.asarray(look, np.float32) - self.pos
        fwd = fwd / np.linalg.norm(fwd)
        uh = np.asarray(up_hint, np.float32)
        right = np.cross(fwd, uh)
        right = right / np.linalg.norm(right)
        up = np.cross(right, fwd)
        self.fwd, self.right, self.up = fwd, right, up
        self.tanf = math.tan(math.radians(fov) / 2.0)

    def rays(self):
        xs = ((np.arange(RW3) + 0.5) / RW3 * 2 - 1) * self.tanf \
            * (RW3 / RH3)
        ys = ((np.arange(RH3) + 0.5) / RH3 * 2 - 1) * self.tanf
        d = (self.fwd[None, None, :]
             + xs[None, :, None] * self.right[None, None, :]
             - ys[:, None, None] * self.up[None, None, :])
        return (d / np.linalg.norm(d, axis=2, keepdims=True)) \
            .astype(np.float32)


def _cam3(t, a2):
    """Camera path: slow push on the ray vignette, swing toward
    the slit as the wave arrives, crane to top-down (screen-right
    = +z, the light's travel — the 2D scene's own orientation)
    landing exactly at a2."""
    keys = [
        (0.0, (-8.6, 3.9, -10.4), (0.3, -0.3, -2.6), (0.0, 1.0, 0.0)),
        (5.9, (-7.0, 3.2, -8.6), (0.1, -0.2, -1.6), (0.0, 1.0, 0.0)),
        (8.3, (-3.6, 3.9, -5.2), (0.0, 0.0, 0.3), (0.0, 1.0, 0.0)),
        (a2, (0.0, 11.5, 0.15), (0.0, 0.0, 0.15), (1.0, 0.0, 0.0)),
    ]
    if t <= keys[0][0]:
        k0, k1, u = keys[0], keys[1], 0.0
    elif t >= keys[-1][0]:
        k0, k1, u = keys[-2], keys[-1], 1.0
    else:
        for i in range(len(keys) - 1):
            if keys[i][0] <= t <= keys[i + 1][0]:
                k0, k1 = keys[i], keys[i + 1]
                u = (t - k0[0]) / max(0.01, k1[0] - k0[0])
                break
    u = ease(u)
    pos = tuple(float(a + (b - a) * u) for a, b in zip(k0[1], k1[1]))
    look = tuple(float(a + (b - a) * u) for a, b in zip(k0[2], k1[2]))
    up = tuple(float(a + (b - a) * u) for a, b in zip(k0[3], k1[3]))
    return _Cam3(pos, look, up)


def _box3(org, d, C, half, theta):
    """Ray vs a box centered at C with half-extents `half`,
    rotated `theta` about the y axis. Returns (depth, normal,
    face): face is the local entry-face code 0:+x 1:-x 2:+y
    3:-y 4:+z 5:-z. Depth is 1e9 where the ray misses."""
    ct, st = math.cos(theta), math.sin(theta)
    ox, oy, oz = org[0] - C[0], org[1] - C[1], org[2] - C[2]
    lo = np.array([ox * ct - oz * st, oy, ox * st + oz * ct],
                  np.float32)
    ld = np.stack([d[..., 0] * ct - d[..., 2] * st, d[..., 1],
                   d[..., 0] * st + d[..., 2] * ct], axis=2) \
        .astype(np.float32)
    hx, hy, hz = half
    with np.errstate(divide="ignore", invalid="ignore"):
        inv = 1.0 / np.where(np.abs(ld) < 1e-7, 1e-7, ld)
    t1 = (np.array([-hx, -hy, -hz], np.float32) - lo) * inv
    t2 = (np.array([hx, hy, hz], np.float32) - lo) * inv
    tmin = np.minimum(t1, t2)
    tmax = np.maximum(t1, t2)
    tnear = tmin.max(axis=2)
    tfar = tmax.min(axis=2)
    hit = (tfar >= np.maximum(tnear, 0.0)) & (tnear > 0.05)
    depth = np.where(hit, tnear, 1e9).astype(np.float32)
    axis = tmin.argmax(axis=2)
    sgn = np.where(np.take_along_axis(ld, axis[..., None], 2)[..., 0]
                   > 0, -1.0, 1.0)
    nl = np.zeros((RH3, RW3, 3), np.float32)
    for ax in range(3):
        m = (axis == ax) & hit
        nl[..., ax] = np.where(m, sgn, 0.0)
    # local -> world: rotate by +theta about y
    nw = np.stack([nl[..., 0] * ct + nl[..., 2] * st, nl[..., 1],
                   -nl[..., 0] * st + nl[..., 2] * ct], axis=2)
    face = (axis * 2 + np.where(sgn > 0, 0, 1)).astype(np.int32)
    face = np.where(hit, face, -1)
    return depth, nw.astype(np.float32), face


# The barrier: two boxes leaving the slit |x| < SLIT_H open.
_WALL_BOXES = [
    # (center, half, theta, jamb face code)
    (((-7.5 - SLIT_H) / 2, 0.0, 0.0),
     ((7.5 - SLIT_H) / 2, 3.6, 0.35), 0.0, 0),      # left, jamb +x
    (((7.5 + SLIT_H) / 2, 0.0, 0.0),
     ((7.5 - SLIT_H) / 2, 3.6, 0.35), 0.0, 1),      # right, jamb -x
]
_MIRROR_BOX = ((-2.3, 0.0, -3.2), (1.5, 1.2, 0.07), math.pi / 4)
_GLASS_BOX = ((2.3, 0.0, -2.7), (1.3, 1.2, 1.2), 0.0)
_MIRROR_HIT = np.array([-2.3, 0.0, -3.2], np.float32)
_GLASS_E = np.array([2.89, 0.0, -3.9], np.float32)
_GLASS_X = np.array([3.33, 0.0, -1.5], np.float32)


class _Path3:
    """A beam path of straight segments with per-segment light
    speeds; a bright pulse packet cycles the path (time of
    flight, so the pulse visibly slows inside the glass)."""

    def __init__(self, pts, speeds, gap=0.8, offset=0.0):
        self.segs = []
        self.times = []
        tot = 0.0
        for i in range(len(pts) - 1):
            A = np.array(pts[i], np.float64)
            B = np.array(pts[i + 1], np.float64)
            ln = float(np.linalg.norm(B - A))
            self.segs.append((tuple(A), tuple(B), ln))
            self.times.append(ln / speeds[i])
            tot += ln / speeds[i]
        self.period = tot + gap
        self.offset = offset

    def pulse(self, t):
        tau = (t + self.offset) % self.period
        for i, dt in enumerate(self.times):
            if tau < dt:
                return i, tau / dt
            tau -= dt
        return None, None


_PATH_MIRROR = _Path3([(-2.3, 0, -8.5), (-2.3, 0, -3.2),
                       (-7.8, 0, -3.2)], [5.0, 5.0], 0.8, 0.0)
_PATH_GLASS = _Path3([(1.6, 0, -8.5), (2.89, 0, -3.9),
                      (3.33, 0, -1.5), (3.75, 0, 0.4)],
                     [5.0, 5.0 / 1.5, 5.0], 0.8, 1.3)
_PATH_CENT = _Path3([(0, 0, -8.5), (0, 0, 6.5)], [5.0], 0.8, 0.6)


def _seg_prof(P, A, B):
    """Distance from points P (...,3) to segment AB, and the
    unclamped along-segment parameter u."""
    A = np.asarray(A, np.float32)
    B = np.asarray(B, np.float32)
    AB = B - A
    L2 = float(AB @ AB)
    w = P - A
    wa = np.einsum("...k,k->...", w, AB)
    u = wa / L2
    uc = np.clip(u, 0.0, 1.0)
    d2 = np.einsum("...k,...k->...", w, w) - L2 * (2 * uc * u - uc * uc)
    return np.sqrt(np.maximum(d2, 0.0)), u


def _march3(org, d, surf_depth, density_fn, source_fn, far=26.0,
            steps=36, power=1.35):
    """Single-scattering volume integration with FIXED sample
    distances (the scattering engine's formulation): the beam
    integral never depends on what a ray happens to hit."""
    end = np.minimum(surf_depth, np.float32(far))
    L = np.zeros((RH3, RW3, 3), np.float32)
    T = np.ones((RH3, RW3, 3), np.float32)
    edges = np.power(np.linspace(0, 1, steps + 1), power)
    for i in range(steps):
        s0, s1 = float(edges[i]), float(edges[i + 1])
        dist = np.float32(0.08 + (s0 + s1) / 2 * (far - 0.08))
        dt = np.float32((s1 - s0) * (far - 0.08))
        P = org[None, None, :] + d * dist
        sig = density_fn(P)
        src = source_fn(P, d, sig)
        sig3 = sig[..., None] if sig.ndim == 2 else sig
        w = np.clip((end - (dist - dt / 2)) / dt, 0.0, 1.0)
        act = (w > 0)[..., None]
        wf = w[..., None]
        L += np.where(act, T * src * (dt * wf), 0.0)
        T *= np.where(act, np.exp(-sig3 * (dt * wf)), 1.0)
    return L, T


_DITHER3 = None


def _finish3(hdr, exposure=1.12):
    """Tonemap in float, upscale in float, quantise once with a
    fixed dither (the scattering engine's finish)."""
    global _DITHER3
    img = 1.0 - np.exp(-np.maximum(hdr, 0) * exposure)
    chans = []
    for c in range(3):
        f = Image.fromarray(img[..., c].astype(np.float32)) \
            .resize((W, H), Image.BICUBIC)
        chans.append(np.asarray(f, np.float32))
    arr = np.stack(chans, axis=2)
    for _ in range(2):
        p = np.pad(arr, ((0, 0), (1, 1), (0, 0)), mode="edge")
        arr = (p[:, :-2] + 2 * p[:, 1:-1] + p[:, 2:]) * 0.25
        p = np.pad(arr, ((1, 1), (0, 0), (0, 0)), mode="edge")
        arr = (p[:-2] + 2 * p[1:-1] + p[2:]) * 0.25
    if _DITHER3 is None:
        rng = np.random.RandomState(777)
        _DITHER3 = (rng.rand(H, W, 1).astype(np.float32) - 0.5) \
            * (1.5 / 255.0)
    out = np.clip((arr + _DITHER3) * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGB").convert("RGBA")


_BG3 = None


def _bg3():
    global _BG3
    if _BG3 is None:
        g = np.linspace(0.0, 1.0, RH3, dtype=np.float32)[:, None, None]
        top = np.array([0.003, 0.004, 0.007], np.float32)
        bot = np.array([0.008, 0.010, 0.016], np.float32)
        _BG3 = (top[None, None, :] * (1 - g)
                + bot[None, None, :] * g) \
            .repeat(RW3, axis=1).astype(np.float32)
    return _BG3


# Transmitted sheet field: the Huygens sum over the slit, on a
# grid over x in [-7.5, 7.5], z in [0, 9.5] — precomputed once.
_F3 = None


def _field3():
    global _F3
    if _F3 is None:
        gx = np.linspace(-7.5, 7.5, 512)
        gz = np.linspace(0.0, 9.5, 324)
        U = np.zeros((324, 512), np.complex128)
        for sx in np.linspace(-SLIT_H + 0.12, SLIT_H - 0.12, 11):
            r = np.sqrt((gx[None, :] - sx) ** 2 + gz[:, None] ** 2)
            U += np.exp(1j * K3 * r) / np.sqrt(np.maximum(r,
                                                         0.5 * LAM3))
        ix = int(np.argmin(np.abs(gx)))
        band = (gz > 1.5) & (gz < 3.0)
        ref = np.median(np.abs(U[band, ix]))
        if ref > 0:
            U *= 0.95 / ref
        _F3 = (U.real.astype(np.float32), U.imag.astype(np.float32),
               gx, gz)
    return _F3


def _sample3(G, gx, gz, x, z):
    fx = np.clip((x - gx[0]) / (gx[1] - gx[0]), 0, len(gx) - 1.001)
    fz = np.clip((z - gz[0]) / (gz[1] - gz[0]), 0, len(gz) - 1.001)
    i0 = fx.astype(np.int32)
    j0 = fz.astype(np.int32)
    ax = fx - i0
    az = fz - j0
    g00 = G[j0, i0]
    g01 = G[j0, i0 + 1]
    g10 = G[j0 + 1, i0]
    g11 = G[j0 + 1, i0 + 1]
    return (g00 * (1 - ax) * (1 - az) + g01 * ax * (1 - az)
            + g10 * (1 - ax) * az + g11 * ax * az)


def _sheet_fade(t):
    return ease((t - WAVE_T0) / 0.9)


def _furn_fade(t):
    """Ray-vignette furniture (mirror, glass, their beams)."""
    return 1.0 - ease((t - 5.9) / 1.1)


def _cent_fade(t):
    """The central ray: dims as the wave story starts, dies as
    the fan is born."""
    return (1.0 - 0.72 * ease((t - 6.2) / 1.2)) \
        * (1.0 - ease((t - 8.1) / 0.7))


def _beams3(t):
    """This frame's beam segments: (A, B, color, base, pulse_u,
    pulse_gain, alpha)."""
    fade_in = ease(t / 0.7)
    out = []
    F = _furn_fade(t) * fade_in
    if F > 0.003:
        for path in (_PATH_MIRROR, _PATH_GLASS):
            pi, pu = path.pulse(t)
            for i, (A, B, ln) in enumerate(path.segs):
                out.append((A, B, GOLD3, 1.1 * F,
                            pu if pi == i else None, 2.8, F))
    cf = _cent_fade(t) * fade_in
    if cf > 0.003:
        pi, pu = _PATH_CENT.pulse(t)
        A, B, ln = _PATH_CENT.segs[0]
        out.append((A, B, GOLD3, 0.7 * cf,
                    pu if pi == 0 else None, 2.2, cf))
    return out


def _opening3d(t, fade):
    """The 3D opening: t in [0, A[2]). `fade` is the handoff
    crossfade factor — the opening's own text fades out with it
    while the caller blends the picture into the field scene."""
    A = anchors(1)
    cam = _cam3(t, A[2])
    org = cam.pos
    d = cam.rays()
    # ---- opaque surfaces: barrier boxes + mirror ----
    depth_o = np.full((RH3, RW3), 1e9, np.float32)
    norm_o = np.zeros((RH3, RW3, 3), np.float32)
    face_o = np.full((RH3, RW3), -1, np.int32)
    mat_o = np.full((RH3, RW3), -1, np.int32)   # 0 wall, 1 mirror
    jamb = np.zeros((RH3, RW3), np.float32)
    for ci, (C, half, th, jf) in enumerate(_WALL_BOXES):
        dep, nw, fc = _box3(org, d, C, half, th)
        m = dep < depth_o
        depth_o = np.where(m, dep, depth_o)
        norm_o = np.where(m[..., None], nw, norm_o)
        face_o = np.where(m, fc, face_o)
        mat_o = np.where(m, 0, mat_o)
        jamb = np.where(m & (fc == jf), 1.0, jamb)
    dep, nw, fc = _box3(org, d, _MIRROR_BOX[0], _MIRROR_BOX[1],
                        _MIRROR_BOX[2])
    m = dep < depth_o
    depth_o = np.where(m, dep, depth_o)
    norm_o = np.where(m[..., None], nw, norm_o)
    face_o = np.where(m, fc, face_o)
    mat_o = np.where(m, 1, mat_o)
    jamb = np.where(m, 0.0, jamb)
    hit = depth_o < 1e8
    P_surf = org[None, None, :] + d * np.where(hit, depth_o, 0.0)[..., None]
    # ---- volume: beams + fog ----
    beams = _beams3(t)
    cache = {}

    def _profs(P):
        key = id(P)
        if cache.get("key") != key:
            cache.clear()
            cache["key"] = key
            cache["P"] = P
            cache["list"] = []
            for (A3, B3, col, base, pu, pg, al) in beams:
                dist, u = _seg_prof(P, A3, B3)
                cache["list"].append((dist, u))
        return cache["list"]

    def density(P):
        sig = np.full(P.shape[:2], 0.010, np.float32)
        for (dist, u), (A3, B3, col, base, pu, pg, al) in \
                zip(_profs(P), beams):
            sig = sig + 0.45 * np.exp(-((dist / 0.12) ** 2)) * al
        return sig

    def source(P, dd, sig):
        src = np.zeros(P.shape[:2] + (3,), np.float32)
        src += np.array([0.0016, 0.0022, 0.0034], np.float32)
        for (dist, u), (A3, B3, col, base, pu, pg, al) in \
                zip(_profs(P), beams):
            prof = np.exp(-((dist / 0.12) ** 2))
            halo = np.exp(-((dist / 0.34) ** 2))
            bright = base
            if pu is not None:
                bright = bright + pg * np.exp(-(((u - pu) / 0.15) ** 2))
            val = (prof + 0.22 * halo) * bright * al
            src += val[..., None] \
                * np.array(col, np.float32)[None, None, :]
        return src

    L, T = _march3(org, d, depth_o, density, source)
    # ---- surface shading ----
    LK = np.array([-0.35, 0.8, -0.5], np.float32)
    LK = LK / np.linalg.norm(LK)
    ndl = np.clip(np.einsum("...k,k->...", norm_o, LK), 0.0, None)
    V = -d
    Hv = LK[None, None, :] + V
    Hv = Hv / np.maximum(np.linalg.norm(Hv, axis=2, keepdims=True),
                         1e-9)
    ndh = np.clip(np.einsum("...k,...k->...", norm_o, Hv), 0.0, None)
    ndv = np.clip(np.einsum("...k,...k->...", norm_o, V), 0.0, None)
    furnF = _furn_fade(t)
    shade = np.zeros((RH3, RW3, 3), np.float32)
    wall_col = np.array([0.052, 0.058, 0.072], np.float32)
    sh = wall_col[None, None, :] * (0.32 + 0.68 * ndl)[..., None] \
        + np.array([0.30, 0.36, 0.46], np.float32)[None, None, :] \
        * (ndh ** 24 * 0.4)[..., None] \
        + np.array([0.5, 0.62, 0.85], np.float32)[None, None, :] \
        * (((1 - ndv) ** 3) * 0.10)[..., None]
    # the wave pressing on the barrier's front face + slit jambs
    sf = _sheet_fade(t)
    if sf > 0.003:
        press = max(0.0, math.cos(K3 * (-0.35 - C3 * t))) ** 2
        front = (face_o == 5) & (mat_o == 0)
        wash = sf * press * 0.12 \
            * np.exp(-np.abs(P_surf[..., 0]) / 4.0)
        sh += np.array(SHEET_POS, np.float32)[None, None, :] \
            * np.where(front, wash, 0.0)[..., None]
        glow = sf * (0.25 + 0.75 * max(0.0, math.cos(OM3 * t)) ** 2)
        sh += np.array(SHEET_POS, np.float32)[None, None, :] \
            * (jamb * glow * 0.9)[..., None]
    shade = np.where((mat_o == 0)[..., None], sh, shade)
    if furnF > 0.003:
        mir_col = np.array([0.09, 0.10, 0.115], np.float32)
        pi, pu = _PATH_MIRROR.pulse(t)
        hit_glow = 0.0
        if pi is not None:
            cyc = (t + _PATH_MIRROR.offset) % _PATH_MIRROR.period
            tau_h = _PATH_MIRROR.times[0]
            hit_glow = math.exp(-(((cyc - tau_h) / 0.18) ** 2))
        dg = np.linalg.norm(P_surf - _MIRROR_HIT[None, None, :],
                            axis=2)
        msh = mir_col[None, None, :] * (0.3 + 0.7 * ndl)[..., None] \
            + np.array([0.9, 0.95, 1.0], np.float32)[None, None, :] \
            * (ndh ** 70 * 1.5)[..., None] \
            + np.array(GOLD3, np.float32)[None, None, :] \
            * (np.exp(-((dg / 0.9) ** 2)) * hit_glow * 2.0 * furnF)[..., None]
        shade = np.where((mat_o == 1)[..., None],
                         msh * furnF + shade * (1 - furnF), shade)
    hdr = L + T * np.where(hit[..., None], shade, _bg3())
    # ---- the light sheet (analytic per-pixel) ----
    if sf > 0.003:
        dy = d[..., 1]
        sy = -org[1] / np.where(np.abs(dy) < 1e-4,
                                np.sign(dy + 1e-9) * 1e-4, dy)
        ok = (sy > 0.05) & (sy < depth_o)
        P = org[None, None, :] + d * np.where(ok, sy, 0.0)[..., None]
        x, z = P[..., 0], P[..., 2]
        instage = (np.abs(x) <= 7.5) & (z >= -9.5) & (z <= 9.5)
        Aval = np.zeros((RH3, RW3), np.float32)
        zf = ZF0 + C3 * (t - WAVE_T0)
        inc = ok & (z < 0)
        if inc.any():
            env = _easea(np.clip((zf - z) / (1.2 * LAM3) + 0.5,
                               0.0, 1.0))
            Aval = np.where(inc, np.cos(K3 * (z - C3 * t)) * env,
                            Aval)
        trn = ok & (z >= 0)
        if trn.any():
            UR, UI, gx, gz = _field3()
            ur = _sample3(UR, gx, gz, x, z)
            ui = _sample3(UI, gx, gz, x, z)
            r = np.sqrt(x ** 2 + z ** 2)
            reach = C3 * (t - T_HIT)
            env = _easea(np.clip((reach - r) / (1.2 * LAM3) + 0.5,
                               0.0, 1.0))
            Aval = np.where(trn, (ur * math.cos(OM3 * t)
                                  + ui * math.sin(OM3 * t)) * env,
                            Aval)
        Aval = Aval * sf
        pos = np.clip(Aval, 0.0, None) ** 1.3
        neg = np.clip(-Aval, 0.0, None) ** 1.3
        col = pos[..., None] * np.array(SHEET_POS, np.float32) \
            * 2.6 + neg[..., None] * np.array(SHEET_NEG, np.float32) \
            * 0.8
        path_w = np.clip(0.30 / np.maximum(np.abs(dy), 1e-3),
                         0.5, 2.8)
        wgt = path_w / (1.0 + sy * 0.02)
        hdr = hdr + np.where((ok & instage)[..., None],
                             col * wgt[..., None] * T, 0.0)
    # ---- glass block (translucent overlay) ----
    if furnF > 0.003:
        dep, nw, fc = _box3(org, d, _GLASS_BOX[0], _GLASS_BOX[1],
                            _GLASS_BOX[2])
        gm = (dep < depth_o) | (~hit & (dep < 1e8))
        gm = gm & (dep < 1e8)
        if gm.any():
            Pg = org[None, None, :] + d * np.where(gm, dep, 0.0)[..., None]
            ndhg = np.clip(np.einsum("...k,...k->...", nw, Hv), 0.0, None)
            ndvg = np.clip(np.einsum("...k,...k->...", nw, V), 0.0, None)
            fres = (1 - ndvg) ** 2
            alpha_g = (0.10 + 0.30 * fres) * furnF
            add = (np.array([0.9, 0.95, 1.0], np.float32)[None, None, :]
                   * (ndhg ** 50 * 1.1)[..., None]
                   + np.array([0.35, 0.42, 0.5], np.float32)[None, None, :]
                   * 0.06)
            for GP in (_GLASS_E, _GLASS_X):
                dg = np.linalg.norm(Pg - GP[None, None, :], axis=2)
                add = add + np.array(GOLD3, np.float32)[None, None, :] \
                    * (np.exp(-((dg / 0.5) ** 2)) * 0.8 * furnF)[..., None]
            hdr = np.where(gm[..., None],
                           hdr * (1 - alpha_g[..., None])
                           + add * furnF, hdr)
    im = _finish3(hdr)
    # ---- text: identical wording, position and timing to the
    # flat opening this replaces ----
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32)
    f_lab = F(FB, 26)
    _paste_top_band(im, 0.8)
    text_a(im, (110, 84), "Light as rays — tidy lines that bounce and bend",
           f_big, FG, hdr_gate(t) * ease(t / 0.8) * (1 - fade))
    if t >= A[1]:
        ca = ease((t - A[1]) / 0.6) * (1 - fade)
        if ca > 0:
            _paste_band(im, ca * 0.9)
            text_a(im, (W / 2, 620),
                   "Rays are a bookkeeping device — and here the bookkeeping fails",
                   f_lab, (255, 120, 110), ca, anchor="mm")
    return im


def _field_scene(t):
    """Beat 1 from A[2]: the Dec 26, 2026 Huygens field scene,
    verbatim (extracted so the opening can crossfade into it)."""
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    om = 2 * np.pi * WAVE_C / FIELD_LAM
    if t < A[5]:
        U = _field_U1(23)
        gap_h = 46
    elif t < A[6]:
        u = ease((t - A[5]) / 1.4)
        U = _field_U1(23) * (1 - u) + _field_U1(95) * u
        gap_h = 46 + (190 - 46) * u
    else:
        u = ease((t - A[6]) / 1.6)
        U = _field_U1(95) * (1 - u) + _field_U1(5) * u
        gap_h = 190 + (10 - 190) * u
    fld = _cmap(np.real(U * np.exp(-1j * om * t)))
    im.paste(fld, (0, 0))
    _paste_top_band(im, 0.8)
    dr = ImageDraw.Draw(im)
    gap_c = 360
    dr.rectangle([620, 60, 646, gap_c - gap_h], fill=(70, 70, 84))
    dr.rectangle([620, gap_c + gap_h, 646, 660], fill=(70, 70, 84))
    if A[3] <= t < A[4]:
        a_src = ease((t - A[3]) / 0.7) * (1 - ease((t - (A[4] - 0.7)) / 0.7))
        if a_src > 0:
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            for sy in range(157, 204, 8):
                y = 2 * sy
                od.ellipse([633 - 9, y - 9, 633 + 9, y + 9],
                           fill=(150, 200, 255, int(60 * a_src)))
                od.ellipse([633 - 3, y - 3, 633 + 3, y + 3],
                           fill=(215, 238, 255, int(230 * a_src)))
            im.alpha_composite(ov)
            dr = ImageDraw.Draw(im)
        text_a(im, (300, 660), "Every point of the opening — a small source of its own",
               f_sm, MUT, ease((t - A[3]) / 0.6), anchor="mm")
    if t < A[5]:
        text_a(im, (110, 84), "A wave does something no ray can do: it spreads",
               f_big, FG, ease((t - A[2]) / 0.6))
    elif t < A[6]:
        text_a(im, (110, 84), "Doorways: millions of wavelengths wide", f_big, FG,
               ease((t - A[5]) / 0.6))
        text_a(im, (112, 130), "The fan, squeezed into a sliver", f_sm, MUT,
               ease((t - A[5] - 0.4) / 0.6))
    else:
        text_a(im, (110, 84), "A pinhole: the spread takes over", f_big, FG,
               ease((t - A[6]) / 0.6))
    w_diff = word_start(1, 4, 3)   # "diffraction"
    if w_diff <= t < A[6]:
        _chip(im, dr, (880, 196, 1200, 284), "Diffraction", "The fanning of a wave",
              ease((t - w_diff) / 0.6))
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "The tax the wave nature of light charges on every attempt to confine it",
                  ease((t - A[7]) / 0.6))
    return im


# ==================================================================
# BEAT 1 — Light Refuses to Travel in Perfectly Straight Lines
# ==================================================================
def beat1(t):
    A = anchors(1)
    blend_t0 = A[2] - 1.0
    if t < blend_t0:
        return _opening3d(t, 0.0)
    if t < A[2]:
        # 1 s crossfade: the 3D opening's top-down end framing
        # dissolves into the 2D Huygens field scene, which takes
        # over at A[2] with its own title fade.
        u = ease((t - blend_t0) / 1.0)
        a = _opening3d(t, u).convert("RGB")
        b = _field_scene(t).convert("RGB")
        return Image.blend(a, b, u).convert("RGBA")
    return _field_scene(t)


# ==================================================================
# BEAT 2 — The Pattern: Rings Around Every Point
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (110, 84), "Through a slit: bands, fading in steps", f_big, FG,
               hdr_gate(t) * ease(t / 0.8))
        # The true single-slit landing pattern, sinc^2, rendered as
        # light pooled on a screen (Dec 26, 2026): a glowing streak
        # whose brightness across x IS the computed profile, gamma
        # lifted so the side lobes read at their true heights.
        land = ease(t / 0.9)
        xs = np.linspace(-3.3, 3.3, 800)
        prof = np.sinc(xs) ** 2
        disp = prof ** 0.42
        strip = np.zeros((170, 800, 3), dtype=np.float64)
        glow = np.exp(-((np.arange(170) - 84) / 36.0) ** 2)
        base = np.array([200, 215, 255], dtype=np.float64)
        strip += (disp[None, :, None] * glow[:, None, None]
                  * base[None, None, :] * 0.92 * land)
        im.alpha_composite(
            Image.fromarray(np.clip(strip, 0, 255).astype(np.uint8),
                            "RGB").convert("RGBA"), (240, 258))
        pts = [(240 + i, 228 - 92 * disp[i]) for i in range(800)]
        dr.line(pts, fill=(140, 180, 235), width=3)
        dr.line([200, 480, 1080, 480], fill=MUT, width=2)
        if t >= A[1]:
            text_a(im, (W / 2, 560), "Reinforcing in some directions, cancelling in others",
                   f_lab, FG, ease((t - A[1]) / 0.6), anchor="mm")
        return im
    if t < A[6]:
        text_a(im, (110, 84), "Through a round hole: the Airy pattern", f_big, FG,
               ease((t - A[2]) / 0.6))
        disk = airy().resize((380, 380))
        im.alpha_composite(disk, (450, 150))
        w_airy = word_start(2, 3, 4)   # "Airy"
        if t >= w_airy:
            _chip(im, dr, (880, 120, 1210, 208), "Airy pattern",
                  "Worked out by Airy, 1835", ease((t - w_airy) / 0.6))
        # Annotation staging (Dec 27, 2026 fix): previously the
        # A[3] and A[5] band lines BOTH drew at y=610 from A[5]
        # onward — superimposed — and the A[4] side notes at
        # y=580 crowded the band. Now: the side notes sit higher
        # (y=548, clear of the disk and the band) and fade out
        # over [A[5]-0.6, A[5]]; the first-dark-ring line fades
        # out on the same window and the 84% line fades in only
        # after A[5]. One text per zone, at any frame.
        out_u = 1.0 - ease((t - (A[5] - 0.6)) / 0.6) \
            if t >= A[5] - 0.6 else 1.0
        if t >= A[3]:
            a1 = ease((t - A[3]) / 0.6) * out_u
            a2 = ease((t - A[5]) / 0.6) if t >= A[5] else 0.0
            if max(a1, a2) > 0:
                _paste_band(im, max(a1, a2))
            if a1 > 0:
                _band_fit(im, 610, "First dark ring at about 1.22 × wavelength ÷ aperture diameter",
                          a1)
            if a2 > 0:
                _band_fit(im, 610, "About 84% of the light lands inside the central disk",
                          a2)
        if t >= A[4]:
            sa = ease((t - A[4]) / 0.6) * out_u
            if sa > 0:
                text_a(im, (150, 548), "Bigger hole — tighter spot", f_sm, FG,
                       sa)
            sr = ease((t - A[4] - 0.4) / 0.6) * out_u
            if sr > 0:
                text_a(im, (1110, 548), "Red spreads more than blue", f_sm,
                       (255, 120, 110), sr, anchor="rm")
        return im
    pr = _plate("plate-star.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[6]) / 0.8))
    text_a(im, (110, 84), "A single star, through a perfect lens", f_big, FG,
           ease((t - A[6]) / 0.8))
    disk = airy().resize((300, 300))
    im.alpha_composite(disk, (490, 190))
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "Not a flaw in the lens — what a point of light looks like, once waves are honest",
                  ease((t - A[7]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — Gratings: Diffraction as a Sorting Machine
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        # Six-wavelength Huygens field through the grating (Dec 26,
        # 2026): white plane wave in; the orders emerge from the
        # sum at the grating-equation angles. No ruler lines.
        im.paste(_grating_img(t), (0, 0))
        _paste_top_band(im, 0.8)
        dr = ImageDraw.Draw(im)
        dr.rectangle([448, 110, 472, 610], fill=(24, 24, 32),
                     outline=(95, 95, 110), width=2)
        for j in range(11):
            y = 2 * (180 + (j - 5) * GRAT_D)
            dr.line([472, y, 484, y], fill=(150, 150, 165), width=2)
        text_a(im, (110, 84), "A diffraction grating — thousands of grooves",
               f_big, FG, hdr_gate(t) * ease(t / 0.8))
        if t >= A[1]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "Reinforcement only at specific angles — different for every wavelength",
                      ease((t - A[1]) / 0.6))
        w_grat = word_start(3, 1, 12)   # "diffraction" (grating phrase)
        if t >= w_grat:
            _chip(im, dr, (90, 452, 420, 540), "Diffraction grating",
                  "Sorted by pure geometry", ease((t - w_grat) / 0.6))
        return im
    if t < A[5]:
        pr = _plate("plate-cd.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[3]) / 0.8))
        text_a(im, (110, 84), "You own several", f_big, FG, ease((t - A[3]) / 0.8))
        if t >= A[4]:
            _paste_band(im, ease((t - A[4]) / 0.6))
            _band_fit(im, 610, "A compact disc's spiral track is fine enough to act as a grating — its tracks sort the light",
                      ease((t - A[4]) / 0.6))
        return im
    if t >= A[5]:
        return _measure_frame(t, A)
    return im


# ==================================================================
# BEAT 4 — The Diffraction Limit (REBUILT Dec 26, 2026 with the
# trim: two computed Airy disks drift together until their overlap
# merges them into one smudge; the F-Number pointer rides a chip)
# ==================================================================
def _disk(size, alpha=1.0):
    d = airy().resize((size, size))
    if alpha < 1.0:
        d.putalpha(d.split()[3].point(lambda v: int(v * alpha)))
    return d


def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26)
    # separation: two resolved points drift together across S1
    u = clamp((t - A[0] - 0.4) / max(0.1, (A[1] - A[0] - 0.8)))
    sep = 350 + (118 - 350) * ease(u)
    dim = 1.0 - 0.45 * ease((t - A[4]) / 1.0) if t >= A[4] else 1.0
    for cx in (640 - sep / 2, 640 + sep / 2):
        glow = _disk(400, 0.26 * dim)
        im.alpha_composite(glow, (int(cx - 200), 156))
        disk = _disk(300, 0.95 * dim)
        im.alpha_composite(disk, (int(cx - 150), 206))
    dr = ImageDraw.Draw(im)
    title_a = hdr_gate(t) * ease(t / 0.8)
    if t >= A[4]:
        title_a *= 1 - ease((t - A[4]) / 0.5)
    text_a(im, (110, 84), "Two points of light, painted as disks",
           f_big, FG, title_a)
    if u > 0.55:
        cap_a = ease((u - 0.55) / 0.3)
        if t > A[1] - 0.4:
            cap_a *= 1 - ease((t - (A[1] - 0.4)) / 0.5)
        if cap_a > 0:
            text_a(im, (W / 2, 628), "Overlap too much — one smudge",
                   f_lab, (255, 120, 110), cap_a, anchor="mm")
    if t >= A[1] and t < A[3]:
        _paste_band(im, ease((t - A[1]) / 0.6))
        _band_fit(im, 610, "The diffraction limit — set by the wave itself",
                  ease((t - A[1]) / 0.6))
    if t >= A[2]:
        chip_a = ease((t - A[2]) / 0.6)
        if t >= A[3] + 2.0:
            chip_a *= 1 - ease((t - A[3] - 2.0) / 1.0)
        if chip_a > 0:
            _chip(im, dr, (880, 96, 1210, 184), "F-Number",
                  "The Cameras section's episode", chip_a)
    if t >= A[3]:
        _paste_band(im, ease((t - A[3]) / 0.6))
        _band_fit(im, 610, "Nothing is out of focus — the light itself has spread",
                  ease((t - A[3]) / 0.6))
    if t >= A[4]:
        text_a(im, (W / 2, 96), "Sharpness has a ceiling — and the ceiling is a wave",
               f_big, GOLD, ease((t - A[4]) / 0.7), anchor="mm")
    return im


if __name__ == "__main__":
    _want = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4]
    if 1 in _want:
        render(1, beat1)
    if 2 in _want:
        render(2, beat2)
    if 3 in _want:
        render(3, beat3)
    if 4 in _want:
        render(4, beat4)
    print("CLIPS DONE")
