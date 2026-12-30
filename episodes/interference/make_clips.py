"""Animated clips for the Interference episode — What is Interference? (1280x720).

Created Dec 20, 2026, from the owner-approved script draft of the
same day. Two beats rendered at
FULL segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.
Cinematic plates carry the scene beats per the owner's Dec 14,
2026 cinematic-first ruling; programmatic overlays carry the
information; the wave-addition animation, the film cross-section
and the Morpho shelf stack are genuinely diagrammatic and stay
drawn:

  Beat 1 — the opening (t < A[5]) is a genuine 3D volumetric
  wave field (Dec 27, 2026 rework, owner direction): two wave
  trains and their sum as glowing tubes in a dark volume, the
  sum doubling at crest-on-crest and cancelling to darkness as
  the second train slips half a cycle; then drawn: the path
  difference chip on its spoken word; whole vs half wavelength
  trains; the one-device close (a soap film) and the
  next-episode preview chips (a lens coating, a butterfly).
  Beat 2 — the soap-bubble plate under a drawn film cross-section
  inset (front flip / back no flip), the black-spot overlay,
  and the sliding color bands as the film drains.
  (Former beats 3–4 — coatings and the Morpho — split off
  Dec 26, 2026 into What is Thin-Film Interference?, Ep38.)

PIL + numpy + stdlib only (the Mac build must run this). Plates
are read through the PlateReader below and ping-ponged so there
is no loop join.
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
def _font(name):
    """Bundled copy first (identical bytes on the VM and the
    Mac, so text renders the same on both), then the system
    DejaVu location."""
    for cand in (os.path.join(HERE, "fonts", name),
                 f"/usr/share/fonts/truetype/dejavu/{name}"):
        if os.path.exists(cand):
            return cand
    return f"/usr/share/fonts/truetype/dejavu/{name}"


FB = _font("DejaVuSans-Bold.ttf")
FR = _font("DejaVuSans.ttf")
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.12}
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
               _fit_font(FB, 30, title, max_w), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")


# ==================================================================
# BEAT 1 — When Waves Add, and When They Erase
# ==================================================================
# ------------------------------------------------------------------
# Opening (t < A[5]): genuine 3D volumetric wave field (Dec 27, 2026).
# Three wave "lanes" in a dark volume — wave one (cyan), wave two
# (gold) and their sum (white) — rendered as glowing volumetric
# tubes around the true displaced waveforms E(x,t) by a fixed-step
# ray marcher at RW x RH, tonemapped and upscaled in float (the
# scattering episode's _r3 pattern). The sum lane's displacement
# AND emission are computed from E1 + E2 pointwise, so the
# constructive doubling (2x amplitude) and the destructive
# cancellation (exactly zero at phi = pi) are measured properties
# of the render, not drawn claims. Camera drifts through keyframed
# positions; lane labels track their lanes by projection.
RW, RH = 640, 360


class _O3Cam:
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
        xs = ((np.arange(RW) + 0.5) / RW * 2 - 1) * self.tanf * (RW / RH)
        ys = ((np.arange(RH) + 0.5) / RH * 2 - 1) * self.tanf
        d = (self.fwd[None, None, :]
             + xs[None, :, None] * self.right[None, None, :]
             - ys[:, None, None] * self.up[None, None, :])
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        return d.astype(np.float32)

    def project(self, P):
        """World point -> full-res (x, y, depth); None if behind."""
        v = np.asarray(P, np.float32) - self.pos
        z = float(v @ self.fwd)
        if z <= 0.05:
            return None
        xn = float(v @ self.right) / (z * self.tanf * (RW / RH))
        yn = float(v @ self.up) / (z * self.tanf)
        return ((xn * 0.5 + 0.5) * W, (0.5 - yn * 0.5) * H, z)


def _o3_cam_lerp(a, b, u):
    u = ease(clamp(u))
    pos = tuple(float(x + (y - x) * u) for x, y in zip(a[0], b[0]))
    look = tuple(float(x + (y - x) * u) for x, y in zip(a[1], b[1]))
    return _O3Cam(pos, look, a[2] + (b[2] - a[2]) * u)


_O3_DITHER = None


def _o3_finish(hdr, exposure=1.12):
    """Tonemap in float, upscale in float, quantise once with a
    fixed dither pattern (mirrors scattering's _r3_finish)."""
    global _O3_DITHER
    img = 1.0 - np.exp(-np.maximum(hdr, 0) * exposure)
    chans = []
    for c in range(3):
        f = Image.fromarray(img[..., c].astype(np.float32)) \
            .resize((W, H), Image.BICUBIC)
        chans.append(np.asarray(f, np.float32))
    arr = np.stack(chans, axis=2)
    for _ in range(1):
        p = np.pad(arr, ((0, 0), (1, 1), (0, 0)), mode="edge")
        arr = (p[:, :-2] + 2 * p[:, 1:-1] + p[:, 2:]) * 0.25
        p = np.pad(arr, ((1, 1), (0, 0), (0, 0)), mode="edge")
        arr = (p[:-2] + 2 * p[1:-1] + p[2:]) * 0.25
    if _O3_DITHER is None:
        rng = np.random.RandomState(777)
        _O3_DITHER = (rng.rand(H, W, 1).astype(np.float32) - 0.5) \
            * (1.5 / 255.0)
    out = np.clip((arr + _O3_DITHER) * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGB").convert("RGBA")


# Wave-field constants. Lanes: cyan (wave one), gold (wave two),
# sum (white). Amplitude and wavelength are world units; the sum's
# peak displacement is exactly 2 x _B1O_AMP by construction.
_B1O_LANES = (1.30, 0.10, -1.50)
_B1O_AMP = 0.40
_B1O_K = 2 * math.pi / 2.6
_B1O_OM = 2 * math.pi / 1.7
_B1O_SIG = 0.16
_B1O_COLS = ((0.30, 0.75, 1.05), (1.05, 0.80, 0.30), (1.05, 1.00, 0.94))


def _b1o_state(t, A):
    """(gold phase offset phi, lane gains, dim) at clip time t."""
    phi = 0.0
    if t >= A[4]:
        phi = math.pi * ease((t - A[4]) / max(0.1, (A[5] - A[4]) * 0.9))
    dim = 1.0
    if t > A[5] - 1.0:
        dim = 1.0 - 0.88 * ease((t - (A[5] - 1.0)) / 1.0)
    gains = (ease(t / 0.5),
             ease((t - A[1]) / 1.2),
             ease((t - A[2]) / 1.5))
    return phi, tuple(g * dim for g in gains)


def _b1o_waves(x, t, phi):
    """The three lane waveforms at world x (numpy array or scalar):
    (E_cyan, E_gold, E_sum) with E_sum = E_cyan + E_gold exactly."""
    th = _B1O_K * x - _B1O_OM * t
    e1 = _B1O_AMP * np.sin(th)
    e2 = _B1O_AMP * np.sin(th + phi)
    return e1, e2, e1 + e2


def _b1o_density_source(P, t, phi, gains):
    """Volume density (RH,RW) and emission source (RH,RW,3) of the
    three wave tubes at sample points P (RH,RW,3)."""
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    e1, e2, es = _b1o_waves(x, t, phi)
    ef = np.clip((5.5 - np.abs(x)) / 0.9, 0.0, 1.0)
    ef = ef * ef * (3 - 2 * ef)
    sig = np.zeros((RH, RW), np.float32)
    src = np.zeros((RH, RW, 3), np.float32)
    waves = (e1, e2, es)
    levels = (0.45 + 0.55 * (e1 / _B1O_AMP) ** 2,
              0.45 + 0.55 * (e2 / _B1O_AMP) ** 2,
              1.30 * (es / (2 * _B1O_AMP)) ** 2
              + 0.35 * np.abs(es / (2 * _B1O_AMP)))
    for i in range(3):
        if gains[i] <= 0.001:
            continue
        dy = y - (_B1O_LANES[i] + waves[i])
        tube = np.exp(-(dy * dy + z * z) / (2 * _B1O_SIG ** 2)) * ef
        sig += tube * (0.5 * gains[i])
        src += (tube * levels[i] * gains[i])[..., None] \
            * np.asarray(_B1O_COLS[i], np.float32)[None, None, :]
    return sig, src


def _b1o_march(cam, t, phi, gains):
    """Ray march of the wave volume with the samples concentrated in
    the slab |z| <= 1.1 that contains the three tubes (relaunched
    Dec 27, 2026: the first attempt spread 18 samples over 26 units
    of mostly empty space and the tubes rendered as disconnected
    blobs). Sample positions depend only on the ray and the slab,
    never on scene content (no banding)."""
    org = cam.pos
    d = cam.rays()
    L = np.zeros((RH, RW, 3), np.float32)
    L[:] = (0.040, 0.040, 0.055)   # tonemaps to the episode BG
    dz = d[..., 2]
    oz = float(org[2])
    with np.errstate(divide="ignore", invalid="ignore"):
        s1 = (-1.1 - oz) / dz
        s2 = (1.1 - oz) / dz
    lo = np.maximum(np.minimum(s1, s2), 0.05).astype(np.float32)
    hi = np.maximum(s1, s2).astype(np.float32)
    hi = np.maximum(hi, lo + 0.01)
    steps = 42
    dt = ((hi - lo) / steps).astype(np.float32)
    T = np.ones((RH, RW), np.float32)
    for i in range(steps):
        dist = lo + (i + 0.5) * dt
        P = org[None, None, :] + d * dist[..., None]
        sig, src = _b1o_density_source(P, t, phi, gains)
        L += (T * dt)[..., None] * src
        T *= np.exp(-sig * dt * 0.30)
    return L


def _b1o_cam(t, A):
    keys = ((0.0, ((-4.6, 1.6, 6.2), (0.3, 0.9, 0), 50.0)),
            (A[2], ((-3.0, 2.0, 8.8), (0.0, 0.0, 0), 50.0)),
            (A[4], ((1.6, 1.1, 7.4), (0.2, -0.35, 0), 50.0)),
            (A[5], ((3.2, 1.8, 9.4), (0.0, -0.1, 0), 50.0)))
    for i in range(len(keys) - 1):
        t0, c0 = keys[i]
        t1, c1 = keys[i + 1]
        if t <= t1 or i == len(keys) - 2:
            return _o3_cam_lerp(c0, c1, (t - t0) / max(0.01, t1 - t0))
    return _O3Cam(*keys[-1][1][:2], keys[-1][1][2])


def _b1_open3d(t, A):
    """Beat 1 opening, t < A[5]: the 3D wave field, with the
    scripted header, lane labels and bottom captions of the
    original drawn scene kept verbatim (same text, gates, fonts)."""
    phi, gains = _b1o_state(t, A)
    cam = _b1o_cam(t, A)
    im = _o3_finish(_b1o_march(cam, t, phi, gains))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    _paste_top_band(im, ease(t / 0.8))
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "When waves meet, they add", f_big, FG,
           hdr_gate(t))
    # lane labels, glued to their lanes by projection
    xl = -3.4
    e1, e2, es = _b1o_waves(xl, t, phi)
    for i, (lab, col, ev) in enumerate(
            (("Wave one", CYAN, e1), ("Wave two", GOLD, e2),
             ("The sum", FG, es))):
        if gains[i] <= 0.01:
            continue
        pr = cam.project((xl, _B1O_LANES[i] + float(ev), 0.0))
        if pr is None:
            continue
        text_a(im, (pr[0] - 18, pr[1]), lab, f_sm, col,
               min(1.0, gains[i] * 1.5), anchor="rm")
    if A[3] <= t < A[4]:
        _paste_band(im, 0.9 * ease((t - A[3]) / 0.6))
        text_a(im, (W / 2, 640), "Crest on crest — the light is brighter",
               f_lab, FG, ease((t - A[3]) / 0.6), anchor="mm")
    if t >= A[4]:
        _paste_band(im, 0.9 * ease((t - A[4]) / 0.6))
        text_a(im, (W / 2, 640), "Crest on trough — erased, by addition",
               f_lab, (255, 120, 110), ease((t - A[4]) / 0.6), anchor="mm")
    return im


def _wave(dr, x0, x1, yc, amp, phase, col, width=4, cycles=3.0):
    pts = []
    for i in range(121):
        u = i / 120
        pts.append((x0 + (x1 - x0) * u,
                    yc - amp * math.sin(2 * math.pi * cycles * u + phase)))
    dr.line(pts, fill=col, width=width)

def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[5]:
        return _b1_open3d(t, A)
    if t < A[8]:
        text_a(im, (110, 84), "One bookkeeping quantity decides", f_big, FG,
               ease((t - A[5]) / 0.6))
        w_path = word_start(1, 5, 12)   # "path"
        if t >= w_path:
            _chip(im, dr, (830, 96, 1200, 184), "Path difference",
                  "Counted in wavelengths", ease((t - w_path) / 0.6))
        # two wave trains: whole wavelengths vs half-wavelength offset
        _wave(dr, 180, 700, 300, 34, 0.0, CYAN, cycles=4.0)
        _wave(dr, 180, 700, 300, 34, 0.0, GOLD, cycles=4.0)
        text_a(im, (760, 300), "A whole number of wavelengths — in step, reinforcing",
               f_lab, FG, ease((t - A[6]) / 0.6) if t >= A[6] else 0.0)
        _wave(dr, 180, 700, 470, 34, 0.0, CYAN, cycles=4.0)
        _wave(dr, 180, 700, 470, 34, math.pi, GOLD, cycles=4.0)
        if t >= A[7]:
            text_a(im, (760, 470), "Half a wavelength more — opposed, cancelling",
                   f_lab, (255, 120, 110), ease((t - A[7]) / 0.6))
        return im
    if t < A[10]:
        text_a(im, (110, 84), "The counting unit is the wavelength", f_big, FG,
               ease((t - A[8]) / 0.6))
        cols = [(255, 92, 80), (255, 170, 60), (250, 230, 90), (110, 220, 130),
                (110, 150, 255)]
        for i, c in enumerate(cols):
            _wave(dr, 200, 1080, 240 + i * 78, 26, 0.0, c, cycles=2.5 + i * 0.7)
        if t >= A[9]:
            text_a(im, (W / 2, 660), "Color manufactured out of plain white light — using nothing but geometry",
                   f_lab, GOLD, ease((t - A[9]) / 0.6), anchor="mm")
        return im
    if t < A[11]:
        text_a(im, (110, 84), "One such device", f_big, FG, ease((t - A[10]) / 0.6))
        _chip(im, dr, (475, 300, 805, 388), "A soap film", "",
              ease((t - A[10]) / 0.6))
        return im
    text_a(im, (110, 84), "One such device", f_big, FG, 1.0)
    _chip(im, dr, (475, 300, 805, 388), "A soap film", "", 1.0)
    text_a(im, (W / 2, 478), "Next episode", f_lab, GOLD,
           ease((t - A[11]) / 0.6), anchor="mm")
    for i, lab in enumerate(("A lens coating", "A butterfly")):
        x = 290 + i * 380
        _chip(im, dr, (x, 520, x + 330, 608), lab, "",
              ease((t - A[11] - i * 0.4) / 0.6))
    return im


# ==================================================================
# BEAT 2 — Thin Films: Color from a Layer of Almost Nothing
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    pr = _plate("plate-bubble.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    _paste_top_band(im, ease(t / 0.8))
    text_a(im, (110, 84), "A film a few hundred nanometres thick", f_big, FG,
           hdr_gate(t))
    if A[1] <= t < A[5]:
        # film cross-section inset, right side
        panel_box(dr, [830, 150, 1210, 470])
        dr.line([880, 230, 1160, 230], fill=FG, width=3)
        dr.line([880, 330, 1160, 330], fill=FG, width=3)
        dr.line([950, 120 + 60, 990, 230], fill=GOLD, width=4)
        dr.line([990, 230, 1060, 120 + 60], fill=GOLD, width=4)
        dr.line([990, 230, 1030, 330], fill=CYAN, width=3)
        dr.line([1030, 330, 1110, 120 + 60], fill=CYAN, width=3)
        text_a(im, (1020, 442), "Front and back reflections", f_sm, MUT, 1.0,
               anchor="mm")
        if t >= A[3]:
            text_a(im, (1020, 262), "Flips", f_lab, (255, 120, 110),
                   ease((t - A[3]) / 0.6), anchor="mm")
        if t >= A[4]:
            text_a(im, (1020, 362), "No flip", f_lab, FG,
                   ease((t - A[4]) / 0.6), anchor="mm")
    # band lines are end-gated: a line owns the y=610 baseline only
    # until the next line's anchor (graphics above stay ungated)
    if t >= A[5]:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        od.ellipse([520, 90, 760, 250], fill=(0, 0, 0, 165))
        im.alpha_composite(ov)
        dr = ImageDraw.Draw(im)
        if t < A[6]:
            _paste_band(im, ease((t - A[5]) / 0.6))
            _band_fit(im, 610, "At the thinnest point every color cancels at once — the black spot before the burst",
                      ease((t - A[5]) / 0.6))
    if t >= A[6]:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        drift = (t - A[6]) * 14
        for i, c in enumerate([(110, 220, 130), (255, 110, 200), (255, 214, 90)]):
            y = 300 + i * 90 + drift % 60
            od.ellipse([430, y, 850, y + 52], fill=c + (52,))
        im.alpha_composite(ov)
        dr = ImageDraw.Draw(im)
        if t < A[7]:
            _paste_band(im, ease((t - A[6]) / 0.6))
            _band_fit(im, 610, "Green reinforces here, magenta there — the colors slide as the film drains",
                      ease((t - A[6]) / 0.6))
    if A[7] <= t < A[8]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "An oil slick on wet pavement runs the same display",
                  ease((t - A[7]) / 0.6))
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "No pigment anywhere — color written by a thickness",
                  ease((t - A[8]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    print("CLIPS DONE")
