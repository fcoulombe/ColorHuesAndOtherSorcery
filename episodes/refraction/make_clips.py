"""Animated clips for the Refraction episode — What is Refraction? (1280x720).

Created Dec 20, 2026, from the owner-approved script draft of the
same day. Re-cut Dec 26, 2026 (Light and Perception split): two beats rendered at
FULL segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.
Cinematic plates carry the scene beats per the owner's Dec 14,
2026 cinematic-first ruling; programmatic overlays carry the
information; the wavefront slew, the index ladder, the dispersion
curve and the critical-angle block are genuinely diagrammatic
and stay drawn:

  Beat 1 — the prism plate under the opening (refractive-index
  chip on its spoken word, air / diamond chips), then the animated
  wavefront slew (Dec 26, 2026 rework): a train of smooth plane
  fronts rides the ray down at full speed, kinks at the boundary
  and continues slower with squeezed spacing in the glass.
  Beat 2 — the index ladder as a journey (Dec 27, 2026 rework):
  five 3D slabs in narration order and one light pulse that
  crosses each slab during the sentence that names it, slowing
  to V0/n inside it (front spacing squeezes to lambda0/n), then
  the pool plate with the bent-ray / dashed-sightline overlay
  and the apparent-depth band (2 m reads as about 1.5 m).
  Beat 3 — the drawn index-vs-wavelength curve, the prism plate
  for the fan (dispersion chip on its spoken word), the drawn
  three-focus lens defect and the crown + flint doublet.
  Beat 4 — the drawn glass block: rays steepening to the 90
  degree exit, the critical-angle chips (about 42 / about 49 /
  a mere 24 — the draft's rounded figures kept), the trapped
  ray, the fiber plate, and the drawn diamond trap.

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
TAIL_PAD = {1: 0.34}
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
# Animated wavefront slew (Dec 26, 2026 rework of the old static
# panel): a train of clean, smooth plane-wave fronts travels down
# the incident ray at v1; each front kinks at the boundary — the
# part that crossed first continues on the refracted heading — and
# a glowing pulse riding each front along the central ray visibly
# drops from v1 to v1/n at the crossing, its spacing bunching up
# in the glass. Angles are Snell's law at the episode's own glass
# index (crown glass, 1.52): 45.0 degrees in air -> 27.7 degrees
# in glass. Geometry is drawn at 2x and downscaled, so every line
# is anti-aliased and smooth — no hand-drawn wiggles.
_NG = 1.52
_TH1 = math.radians(45.0)
_TH2 = math.asin(math.sin(_TH1) / _NG)
_D1 = (math.sin(_TH1), math.cos(_TH1))       # incident heading
_D2 = (math.sin(_TH2), math.cos(_TH2))       # refracted heading
_P1 = (_D1[1], -_D1[0])                      # front direction, air
_P2 = (_D2[1], -_D2[0])                      # front direction, glass
_BY = 360.0                                  # boundary y
_NX = 640.0                                  # crossing point x
_BPT = (_NX, _BY)
_RAYLEN = 340.0                              # source -> boundary, px
_SRC = (_NX - _RAYLEN * _D1[0], _BY - _RAYLEN * _D1[1])
_V1 = 55.0                                   # front speed in air, px/s
_LAM = 66.0                                  # wavelength in air, px
_PERIOD = _LAM / _V1
_T0 = 38.30                                  # first front leaves source
_HALF = 110.0                                # front half-length, px
_RATIO = math.sin(_TH2) / math.sin(_TH1)     # = 1/n, glass speed factor
_ZMAX = (720.0 - _BY) / _D2[1]               # refracted ray to frame bottom
# Boundary crossing points of the beam's two edge rays.
_XA0 = (_NX - _HALF * (_D1[0] + _P1[0]), _BY)
_XB0 = (_NX + _HALF * (_D1[0] + _P1[0]), _BY)

_SLEW_BASE = None


def _slew_base():
    """Dark air over a subtly lit glass block: flat BG above the
    boundary, a soft glow just under the surface fading to a deep
    blue-grey at the bottom of the frame."""
    global _SLEW_BASE
    if _SLEW_BASE is not None:
        return _SLEW_BASE
    a = np.zeros((H * 2, W * 2, 3), dtype=np.float32)
    a[:] = np.array(BG, dtype=np.float32)
    by2 = int(_BY * 2)
    glow = np.array((40, 56, 76), dtype=np.float32)
    deep = np.array((17, 24, 36), dtype=np.float32)
    ys = np.clip(np.arange(H * 2 - by2, dtype=np.float32)
                 / (2.0 * 300.0), 0.0, 1.0)[:, None, None]
    a[by2:] = glow[None, None, :] * (1.0 - ys) + deep[None, None, :] * ys
    _SLEW_BASE = Image.fromarray(a.astype(np.uint8), "RGB").convert("RGBA")
    return _SLEW_BASE


def _glow_sprite(col):
    s = 96
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    r = np.sqrt((xx - s / 2) ** 2 + (yy - s / 2) ** 2) / (s / 2)
    alpha = (np.clip(1.0 - r, 0.0, 1.0) ** 2 * 120).astype(np.uint8)
    img = np.zeros((s, s, 4), dtype=np.uint8)
    img[..., 0], img[..., 1], img[..., 2] = col
    img[..., 3] = alpha
    return Image.fromarray(img, "RGBA")


_GLOW_GOLD = _glow_sprite(GOLD)
_GLOW_CYAN = _glow_sprite(CYAN)


_SLEW_STATIC = None


def _slew_static():
    """The unmoving part of the scene at 2x: base, boundary line,
    hatching below it, dashed normal above it. Rendered once and
    copied per frame."""
    global _SLEW_STATIC
    if _SLEW_STATIC is not None:
        return _SLEW_STATIC
    im = _slew_base().copy()
    dr = ImageDraw.Draw(im, "RGBA")

    def line(p, q, fill, width):
        dr.line([(2.0 * p[0], 2.0 * p[1]), (2.0 * q[0], 2.0 * q[1])],
                fill=fill, width=int(width * 2))

    line((140, _BY), (1140, _BY), FG + (255,), 3)
    for x in range(170, 1140, 46):
        line((x, _BY), (x - 22, _BY + 26), MUT + (255,), 2)
    yy = 90.0
    while yy < _BY:
        line((_NX, yy), (_NX, min(yy + 13.0, _BY)), MUT + (255,), 3)
        yy += 26.0
    _SLEW_STATIC = im
    return im


def _slew_scene(t):
    """The animated boundary scene for beat 1, t in clip seconds.
    Returns a 1280x720 RGBA frame with no text (labels are drawn by
    the caller at 1x, as elsewhere in this file)."""
    A = anchors(1)
    im = _slew_static().copy()
    dr = ImageDraw.Draw(im, "RGBA")

    def line(p, q, fill, width):
        dr.line([(2.0 * p[0], 2.0 * p[1]), (2.0 * q[0], 2.0 * q[1])],
                fill=fill, width=int(width * 2))

    # central ray: the incident leg fades in as sentence 7 sends it
    # and grows with the leading front's foot; the refracted leg
    # grows with the same foot once it is in the glass
    a_inc = ease((t - A[6]) / 1.2)
    u0 = _V1 * (t - _T0) - _RAYLEN
    if a_inc > 0:
        tip = _BPT if u0 >= 0 else (_BPT[0] + u0 * _D1[0],
                                    _BPT[1] + u0 * _D1[1])
        line(_SRC, tip, GOLD + (int(45 * a_inc),), 9)
        line(_SRC, tip, GOLD + (int(255 * a_inc),), 4)
    if u0 > 0:
        z = min(u0 * _RATIO, _ZMAX)
        line(_BPT, (_BPT[0] + z * _D2[0], _BPT[1] + z * _D2[1]),
             CYAN + (45,), 9)
        line(_BPT, (_BPT[0] + z * _D2[0], _BPT[1] + z * _D2[1]),
             CYAN + (255,), 4)
    # the wavefront train
    k = 0
    while True:
        dep = _T0 + k * _PERIOD
        if dep > t:
            break
        k += 1
        u = _V1 * (t - dep) - _RAYLEN
        if u > 760.0:
            continue
        F = (_BPT[0] + u * _D1[0], _BPT[1] + u * _D1[1])
        w_lo = max(u, -_HALF)
        if w_lo < _HALF - 1.0:
            line((F[0] + w_lo * _P1[0], F[1] + w_lo * _P1[1]),
                 (F[0] + _HALF * _P1[0], F[1] + _HALF * _P1[1]),
                 GOLD + (255,), 3)
        if u > -_HALF:
            X = (F[0] + u * _P1[0], F[1] + u * _P1[1])
            zA = ((_XA0[0] - X[0]) * _P2[0]
                  + (_XA0[1] - X[1]) * _P2[1])
            zB = ((_XB0[0] - X[0]) * _P2[0]
                  + (_XB0[1] - X[1]) * _P2[1])
            z_hi = min(0.0, zB)
            if zA < z_hi - 1.0:
                line((X[0] + zA * _P2[0], X[1] + zA * _P2[1]),
                     (X[0] + z_hi * _P2[0], X[1] + z_hi * _P2[1]),
                     CYAN + (255,), 3)
        # glowing pulse riding this front along the central ray:
        # full speed in air, v/n in glass — the slowdown is the motion
        if u <= 0.0:
            if u < -_RAYLEN:
                continue
            pos, spr, col = F, _GLOW_GOLD, GOLD
        else:
            z = u * _RATIO
            if z > _ZMAX + 60.0:
                continue
            pos = (_BPT[0] + z * _D2[0], _BPT[1] + z * _D2[1])
            spr, col = _GLOW_CYAN, CYAN
        im.alpha_composite(spr, (int(2 * pos[0] - 48),
                                 int(2 * pos[1] - 48)))
        dr.ellipse([2 * pos[0] - 10, 2 * pos[1] - 10,
                    2 * pos[0] + 10, 2 * pos[1] + 10], fill=col + (255,))
    return im.resize((W, H), Image.BILINEAR)


# ==================================================================
# BEAT 1 — The Bend, and the Speed That Causes It
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[6]:
        pr = _plate("plate-prism.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        if t < A[1]:
            text_a(im, (110, 84), "Reflection kept a few percent of the light",
                   f_big, FG, ease(t / 0.8))
        elif t < A[3]:
            text_a(im, (110, 84), "The rest crosses — and crossing costs it speed",
                   f_big, FG, ease((t - A[1]) / 0.6))
        w_idx = word_start(1, 3, 6)   # "refractive"
        if t >= w_idx:
            _chip(im, dr, (790, 120, 1180, 208), "Refractive index",
                  "Vacuum speed ÷ speed in the material",
                  ease((t - w_idx) / 0.6))
        if t >= A[4]:
            _chip(im, dr, (90, 470, 400, 546), "Air", "Index almost exactly 1.00",
                  ease((t - A[4]) / 0.6))
        if t >= A[5]:
            _chip(im, dr, (880, 470, 1190, 546), "Diamond", "Index 2.42 — under half speed",
                  ease((t - A[5]) / 0.6))
        return im
    # ---- drawn: the wavefront slews at the boundary (animated) ----
    im = _slew_scene(t)
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 60), "Air — faster", f_sm, MUT, ease((t - A[6]) / 0.6))
    text_a(im, (110, 640), "Glass — slower", f_sm, MUT, ease((t - A[6]) / 0.6))
    text_a(im, (110, 84), "The front slews around", f_big, FG,
           ease((t - A[6]) / 0.6))
    if t >= A[7]:
        # the cart line holds sentences 8-10, then crossfades out as
        # the frequency line takes the band over at A[10] (the old
        # panel drew both at y=610 for the rest of the beat — the
        # two lines garbled each other from 71 s on)
        a_cart = ease((t - A[7]) / 0.6)
        if t > A[10] - 0.5:
            a_cart *= 1.0 - ease((t - (A[10] - 0.5)) / 0.5)
        if a_cart > 0:
            _paste_band(im, ease((t - A[7]) / 0.6))
            _band_fit(im, 610, "The part that crosses first slows first — a cart veers when one wheel drops into mud",
                      a_cart)
    if t >= A[8]:
        text_a(im, (790, 560), "Bent toward the normal", f_lab, CYAN,
               ease((t - A[8]) / 0.6))
    w_snell = word_start(1, 9, 4)   # "Snell's"
    if t >= w_snell:
        _chip(im, dr, (90, 96, 480, 184), "Snell's law",
              "Index × sine of the angle — equal on both sides",
              ease((t - w_snell) / 0.6))
    if t >= A[10]:
        _paste_band(im, ease((t - A[10]) / 0.6))
        _band_fit(im, 610, "The frequency survives the crossing — only the wavelength squeezes",
                  ease((t - A[10]) / 0.6))
    return im



# ==================================================================
# BEAT 2 — A Ladder of Indices, and a Pool That Lies
# ==================================================================
# The index ladder as a journey (Dec 27, 2026 rework, owner: "a 3d
# animation showing the light going through each medium and changing
# speed while listing the index"). Five 3D slabs stand in narration
# order — air, water, crown glass, flint glass, diamond — and one
# light pulse crosses each slab DURING the sentence that names it:
# slab i's path length is V0 * (its sentence window) / n_i, so the
# pulse is inside each medium for exactly its sentence, moving at
# V0 / n_i. Wavefronts leave the entry face at a fixed period, so
# their spacing inside a slab is lambda0 / n_i on its own — the
# squeeze IS the slowdown. Interface bends are Snell's law from the
# air incidence (34 degrees to the normal): sin(theta_i) =
# sin(34 deg) / n_i, so the ray flattens toward the normal at every
# step, hardest where the index gap is biggest (into diamond).
# Past the diamond the pulse exits into air and, the faces being
# parallel, leaves on the original 34-degree heading. Each slab is
# listed (name, index, speed in c) under itself as the pulse enters
# it. Drawn at 2x and downscaled, like the beat-1 slew.
_RUNGS = [("Air", "1.00", 1.00), ("Water", "1.33", 1.33),
          ("Crown glass", "About 1.52", 1.52), ("Flint glass", "Nearer 1.62", 1.62),
          ("Diamond", "2.42", 2.42)]
_LAD_N = [r[2] for r in _RUNGS]
_LAD_TH1 = math.radians(34.0)
_LAD_DIR = []
for _n in _LAD_N:
    _s = math.sin(_LAD_TH1) / _n
    _LAD_DIR.append((math.sqrt(1.0 - _s * _s), _s))   # (cos, sin), y down
_LAD_X0, _LAD_Y0 = 190.0, 140.0        # entry point on the air face
_LAD_YT, _LAD_YB = 115.0, 530.0        # slab top / bottom
_LAD_DEPTH = (-30.0, -22.0)            # 3D extrusion vector (1x px)
_LAD_LAM0 = 46.0                       # wavefront spacing in air, px
# front top -> bottom gradient, top face, side face, front alpha
_LAD_MAT = [
    ((26, 32, 42), (18, 22, 30), (38, 46, 58), (20, 25, 34), 54),
    ((26, 66, 94), (13, 38, 64), (76, 148, 188), (15, 46, 72), 208),
    ((60, 70, 80), (38, 46, 56), (102, 116, 128), (30, 54, 44), 216),
    ((76, 68, 55), (48, 42, 33), (118, 106, 84), (54, 46, 32), 226),
    ((54, 64, 86), (34, 42, 60), (126, 146, 180), (40, 50, 72), 228),
]
_LAD_SPARKLES = [(935.0, 215.0, 0.0), (1015.0, 320.0, 1.7),
                 (965.0, 445.0, 3.4), (1045.0, 175.0, 5.1)]

_LAD = None


def _ladder_geom():
    """Sentence windows, pulse speed V0, per-slab path lengths,
    path points and interface planes — all derived from the beat-2
    anchors so the pulse is inside each medium for exactly the
    sentence that names it. V0 is set by the total horizontal
    advance (880 px from the entry face to the diamond's exit)."""
    global _LAD
    if _LAD is not None:
        return _LAD
    A = anchors(2)
    win = [A[2 + i] - A[1 + i] for i in range(5)]
    denom = sum(w / n * d[0] for w, n, d in zip(win, _LAD_N, _LAD_DIR))
    v0 = 880.0 / denom
    lens = [v0 * w / n for w, n in zip(win, _LAD_N)]
    pts = [(_LAD_X0, _LAD_Y0)]
    for L, d in zip(lens, _LAD_DIR):
        pts.append((pts[-1][0] + L * d[0], pts[-1][1] + L * d[1]))
    _LAD = dict(win=win, v0=v0, lens=lens, pts=pts,
                planes=[p[0] for p in pts], total=sum(lens))
    return _LAD


def _lad_point(s):
    """Point at arc length s along the ladder path, and the index
    of the segment it sits in (5 = exited, back in air)."""
    g = _ladder_geom()
    if s <= 0.0:
        return g["pts"][0][0], g["pts"][0][1], 0
    acc = 0.0
    for i, L in enumerate(g["lens"]):
        if s <= acc + L:
            u = s - acc
            return (g["pts"][i][0] + u * _LAD_DIR[i][0],
                    g["pts"][i][1] + u * _LAD_DIR[i][1], i)
        acc += L
    u = s - acc
    return (g["pts"][5][0] + u * _LAD_DIR[0][0],
            g["pts"][5][1] + u * _LAD_DIR[0][1], 5)


def _front_arc(age):
    """Arc length of a wavefront `age` seconds after emission: it
    crosses each slab in that slab's sentence window (path length /
    local speed), then exits at V0."""
    g = _ladder_geom()
    rem, s = age, 0.0
    for i in range(5):
        if rem < g["win"][i]:
            return s + g["v0"] / _LAD_N[i] * rem
        rem -= g["win"][i]
        s += g["lens"][i]
    return s + g["v0"] * rem


def _pulse_arc(t):
    """Arc length of the light pulse at beat-2 time t (None before
    the Air sentence launches it at A[1])."""
    A = anchors(2)
    g = _ladder_geom()
    if t < A[1]:
        return None
    if t >= A[6]:
        return g["total"] + g["v0"] * (t - A[6])
    s = 0.0
    for i in range(5):
        if t < A[2 + i]:
            return s + g["v0"] / _LAD_N[i] * (t - A[1 + i])
        s += g["lens"][i]
    return s


def _front_line(s, half=26.0):
    """The wavefront through the path point at arc s: a line
    perpendicular to the local heading, kinked at any interface
    plane it straddles — each part keeps its own medium's
    perpendicular and the parts join on the plane."""
    g = _ladder_geom()
    cx, cy, seg = _lad_point(s)
    walks = []
    for sign in (-1.0, 1.0):
        walk = [(cx, cy)]
        px, py, cur = cx, cy, seg
        remaining = half
        while remaining > 0.01:
            d = _LAD_DIR[cur] if cur < 5 else _LAD_DIR[0]
            perp = (-d[1] * sign, d[0] * sign)
            dist, nxt = float("inf"), None
            if perp[0] > 1e-9 and cur < 5:
                dist = (g["planes"][cur + 1] - px) / perp[0]
                nxt = cur + 1
            elif perp[0] < -1e-9 and cur > 0:
                dist = (g["planes"][cur] - px) / perp[0]
                nxt = cur - 1
            step = min(remaining, dist)
            px += perp[0] * step
            py += perp[1] * step
            walk.append((px, py))
            remaining -= step
            if nxt is None or step < dist - 1e-9:
                break
            cur = nxt
        walks.append(walk)
    return list(reversed(walks[0])) + walks[1][1:]


def _diamond_facets(dr, x0, x1, yt, yb, SS, rng):
    """Triangulated facet wash over the diamond slab's front face:
    a jittered grid, each triangle shaded by its own factor, edges
    kissed with light — the slab reads as a cut stone."""
    cols, rows = 4, 6
    gx = np.linspace(x0, x1, cols + 1)
    gy = np.linspace(yt, yb, rows + 1)
    pts = {}
    for r in range(rows + 1):
        for c in range(cols + 1):
            jx = 0.0 if c in (0, cols) else rng.uniform(-7, 7)
            jy = 0.0 if r in (0, rows) else rng.uniform(-9, 9)
            pts[(r, c)] = (gx[c] + jx, gy[r] + jy)

    def P(p):
        return (p[0] * SS, p[1] * SS)

    for r in range(rows):
        for c in range(cols):
            p00, p10 = pts[(r, c)], pts[(r, c + 1)]
            p01, p11 = pts[(r + 1, c)], pts[(r + 1, c + 1)]
            for tri in ((p00, p10, p11), (p00, p11, p01)):
                base = 0.80 + 0.38 * rng.random()
                shade = tuple(int(v * base) for v in (120, 140, 175))
                dr.polygon([P(tri[0]), P(tri[1]), P(tri[2])],
                           fill=shade + (64,))
                dr.line([P(tri[0]), P(tri[1]), P(tri[2]), P(tri[0])],
                        fill=(235, 242, 255, 50), width=2)


_LAD_LAYERS = None


def _ladder_layers():
    """One full-frame RGBA layer per slab (2x): front-face gradient,
    top and side faces, material dressing, edge highlights."""
    global _LAD_LAYERS
    if _LAD_LAYERS is not None:
        return _LAD_LAYERS
    SS = 2
    g = _ladder_geom()
    rng = np.random.default_rng(7)
    layers = []
    for i in range(5):
        x0, x1 = g["planes"][i], g["planes"][i + 1]
        yt, yb = _LAD_YT, _LAD_YB
        dx, dy = _LAD_DEPTH
        ft, fb, top, side, fa = _LAD_MAT[i]
        lay = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))

        def P(p):
            return (p[0] * SS, p[1] * SS)

        hpx = int(round((yb - yt) * SS))
        wpx = int(round((x1 - x0) * SS))
        grad = np.zeros((hpx, wpx, 4), dtype=np.uint8)
        u = np.linspace(0.0, 1.0, hpx, dtype=np.float32)[:, None, None]
        topa = np.array(ft + (fa,), dtype=np.float32)
        bota = np.array(fb + (fa,), dtype=np.float32)
        grad[:] = (topa[None, None, :] * (1 - u)
                   + bota[None, None, :] * u).astype(np.uint8)
        lay.alpha_composite(Image.fromarray(grad, "RGBA"),
                            (int(round(x0 * SS)), int(round(yt * SS))))
        dr = ImageDraw.Draw(lay, "RGBA")
        dr.polygon([P((x0, yt)), P((x1, yt)), P((x1 + dx, yt + dy)),
                    P((x0 + dx, yt + dy))], fill=top + (min(255, fa + 14),))
        dr.polygon([P((x1, yt)), P((x1 + dx, yt + dy)),
                    P((x1 + dx, yb + dy)), P((x1, yb))],
                   fill=side + (min(255, fa + 14),))
        if i == 4:
            _diamond_facets(dr, x0, x1, yt, yb, SS, rng)
        if i == 1:
            dr.line([P((x0, yt + 7)), P((x1, yt + 7))],
                    fill=(170, 225, 255, 150), width=3)
        if i == 0:
            for _ in range(16):
                mx = rng.uniform(x0 + 8, x1 - 8)
                my = rng.uniform(yt + 14, yb - 14)
                r = rng.uniform(1.0, 2.2)
                dr.ellipse([(mx - r) * SS, (my - r) * SS,
                            (mx + r) * SS, (my + r) * SS],
                           fill=(220, 230, 240, 70))
        dr.line([P((x0, yt)), P((x1, yt))], fill=(255, 255, 255, 165),
                width=3)
        dr.line([P((x0, yt)), P((x0, yb))], fill=(255, 255, 255, 110),
                width=3)
        dr.line([P((x1, yt)), P((x1, yb))], fill=(255, 255, 255, 60),
                width=2)
        layers.append(lay)
    _LAD_LAYERS = layers
    return layers


_LAD_STATIC = None


def _ladder_static():
    """The unmoving base at 2x: background plus a soft floor sheen
    and reflection tint under each slab."""
    global _LAD_STATIC
    if _LAD_STATIC is not None:
        return _LAD_STATIC
    g = _ladder_geom()
    im = Image.new("RGBA", (W * 2, H * 2), BG + (255,))
    dr = ImageDraw.Draw(im, "RGBA")
    # one soft contact shadow the slabs stand on, and the floor line
    dr.rounded_rectangle([2 * 168, 2 * (_LAD_YB + 1), 2 * 1092,
                          2 * (_LAD_YB + 10)], 8, fill=(0, 0, 0, 80))
    dr.line([(2 * 120, 2 * (_LAD_YB + 2)), (2 * 1160, 2 * (_LAD_YB + 2))],
            fill=(255, 255, 255, 26), width=2)
    _LAD_STATIC = im
    return im


_GLOW_AQUA = _glow_sprite((120, 200, 255))
_STAR = None


def _star_sprite():
    global _STAR
    if _STAR is not None:
        return _STAR
    s = 56
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    c = s / 2
    dr.polygon([(c, 2), (c + 4, c - 4), (s - 2, c), (c + 4, c + 4),
                (c, s - 2), (c - 4, c + 4), (2, c), (c - 4, c - 4)],
               fill=(255, 255, 255, 255))
    _STAR = img
    return img


def _scaled_alpha(spr, a):
    if a >= 0.999:
        return spr
    spr = spr.copy()
    spr.putalpha(spr.split()[3].point(lambda v: int(v * a)))
    return spr


def _ladder_scene(t):
    """The traversal scene for beat 2 up to the pool sentence.
    Returns a 1280x720 RGBA frame; the title and the closing band
    are drawn by the caller at 1x, as elsewhere in this file."""
    SS = 2
    A = anchors(2)
    g = _ladder_geom()
    im = _ladder_static().copy()
    for i, lay in enumerate(_ladder_layers()):
        a = ease((t - (0.4 + 0.45 * i)) / 1.1)
        if a <= 0:
            continue
        if a >= 0.999:
            im.alpha_composite(lay, (0, 0))
        else:
            im.alpha_composite(_scaled_alpha(lay, a), (0, 0))
    dr = ImageDraw.Draw(im, "RGBA")

    def P(p):
        return (p[0] * SS, p[1] * SS)

    # water caustics breathing inside the water slab
    wx0, wx1 = g["planes"][1], g["planes"][2]
    for fx, fy, ph in ((0.30, 0.80, 0.0), (0.62, 0.88, 2.1),
                       (0.84, 0.72, 4.2)):
        a = (20 + 16 * math.sin(t * 0.9 + ph)) / 120.0
        if a > 0:
            spr = _scaled_alpha(_GLOW_AQUA.resize((280, 280)), a)
            cxp = wx0 + fx * (wx1 - wx0)
            cyp = _LAD_YT + fy * (_LAD_YB - _LAD_YT)
            im.alpha_composite(spr, (int(SS * cxp - 140),
                                     int(SS * cyp - 140)))
    # entry-face source glow, breathing from the scene's opening
    if t >= 0.4:
        ga = 0.55 + 0.25 * math.sin(t * 2.3)
        spr = _scaled_alpha(_GLOW_GOLD.resize((170, 170)), ga)
        im.alpha_composite(spr, (int(SS * _LAD_X0 - 85),
                                 int(SS * _LAD_Y0 - 85)))
        dr.ellipse([SS * _LAD_X0 - 7, SS * _LAD_Y0 - 7,
                    SS * _LAD_X0 + 7, SS * _LAD_Y0 + 7],
                   fill=(255, 240, 200, 230))
    # the beam, the wavefronts and the pulse
    sp = _pulse_arc(t)
    if sp is not None:
        smax = min(sp, g["total"] + 60.0)
        path_pts = []
        s = 0.0
        while s < smax:
            path_pts.append(_lad_point(s)[:2])
            s += 7.0
        path_pts.append(_lad_point(smax)[:2])
        pts2 = [P(p) for p in path_pts]
        dr.line(pts2, fill=GOLD + (44,), width=18, joint="curve")
        dr.line(pts2, fill=(255, 236, 180) + (235,), width=7,
                joint="curve")
        period = _LAD_LAM0 / g["v0"]
        j = 0
        while True:
            tau = A[1] + j * period
            if tau > t:
                break
            j += 1
            sf = _front_arc(t - tau)
            if sf > g["total"] + 46.0:
                continue
            _, _, seg = _lad_point(sf)
            col = GOLD if seg in (0, 5) else CYAN
            fa2 = clamp((t - tau) / 0.25)
            if sf > g["total"]:
                fa2 *= clamp(1.0 - (sf - g["total"]) / 46.0)
            if fa2 <= 0:
                continue
            dr.line([P(p) for p in _front_line(sf)],
                    fill=col + (int(190 * fa2),), width=3, joint="curve")
        px, py, pseg = _lad_point(sp)
        pa = 1.0
        if t > A[6]:
            pa = clamp(1.0 - (t - A[6]) / 0.9)
        if pa > 0:
            spr = _scaled_alpha(_GLOW_GOLD.resize((150, 150)), pa)
            im.alpha_composite(spr, (int(SS * px - 75), int(SS * py - 75)))
            dr.ellipse([SS * px - 11, SS * py - 11,
                        SS * px + 11, SS * py + 11],
                       fill=(255, 240, 200, int(255 * pa)))
            # the pulse carries its current speed as a readout on a
            # soft dark pill above it — the slowdown, attached to
            # the light itself (the under-slab labels stay name +
            # index only: a speed tag there crowds the neighbours)
            n_now = _LAD_N[pseg] if pseg < 5 else 1.00
            tag = f"{1.0 / n_now:.2f} c"
            rxa = clamp((t - A[1] - 0.2) / 0.5) * pa
            if rxa > 0:
                rx = min(max(px, 78.0), W - 78.0)
                ry = max(py - 56.0, 120.0)
                wtag = tw(F(FR, 40), tag)
                dr.rounded_rectangle(
                    [SS * rx - wtag / 2 - 22, SS * ry - 30,
                     SS * rx + wtag / 2 + 22, SS * ry + 30], 26,
                    fill=(8, 8, 12, int(115 * rxa)))
                text_a(im, (SS * rx, SS * ry), tag, F(FR, 40),
                       (226, 226, 220), rxa, anchor="mm")
    # diamond sparkles once the diamond has been named
    if t > A[5]:
        for sx, sy, ph in _LAD_SPARKLES:
            a = max(0.0, math.sin(t * 1.9 + ph)) ** 10
            if a > 0.02:
                spr = _scaled_alpha(_star_sprite().resize((64, 64)),
                                    a * 0.9)
                im.alpha_composite(spr, (int(SS * sx - 32),
                                         int(SS * sy - 32)))
    # the listing: name and index under each slab, appearing as
    # the pulse enters it and staying for the recap
    for i, (name, val, n) in enumerate(_RUNGS):
        if t < A[1 + i]:
            continue
        a = ease((t - A[1 + i]) / 0.6)
        cx = (g["planes"][i] + g["planes"][i + 1]) / 2
        text_a(im, (SS * cx, SS * 548), name, F(FB, 50), FG, a,
               anchor="mm")
        text_a(im, (SS * cx, SS * 578), val, F(FB, 50), GOLD, a,
               anchor="mm")
    return im.resize((W, H), Image.BILINEAR)


def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[7]:
        im = _ladder_scene(t)
        dr = ImageDraw.Draw(im)
        # title rides high: the slabs' extruded top faces reach
        # y=93 and the old y=84 line sat on them
        text_a(im, (110, 56), "The index ladder", f_big, FG, ease(t / 0.8))
        if t >= A[6]:
            _paste_band(im, ease((t - A[6]) / 0.6))
            _band_fit(im, 610, "The bend is set by the gap between rungs — the bigger the step, the harder the turn",
                      ease((t - A[6]) / 0.6))
        return im
    pr = _plate("plate-pool.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[7]) / 0.8))
    text_a(im, (110, 84), "A pool floor is always deeper than it looks", f_big, FG,
           ease((t - A[7]) / 0.8))
    if t >= A[9]:
        # ray from the floor bends at the surface; the eye reads the dashed line
        dr.line([880, 560, 800, 330], fill=GOLD, width=4)
        dr.line([800, 330, 690, 205], fill=GOLD, width=4)
        for u in (0.15, 0.35, 0.55, 0.75, 0.95):
            x, y = 800 - 110 * u * 1.9, 330 - 125 * u * 1.9
            dr.line([x, y, x - 26, y - 24], fill=(255, 120, 110), width=3)
        text_a(im, (896, 566), "Real floor", f_sm, GOLD, ease((t - A[9]) / 0.6))
        text_a(im, (520, 168), "Where the eye reads it", f_sm, (255, 120, 110),
               ease((t - A[9] - 0.4) / 0.6))
    if t >= A[10]:
        # the depth line holds until the closing line takes the band
        # over at A[12] — crossfade it out first (the old panel drew
        # both at y=610 from A[12] to the end of the beat and the
        # two lines garbled each other)
        a_depth = ease((t - A[10]) / 0.6)
        if t > A[12] - 0.5:
            a_depth *= 1.0 - ease((t - (A[12] - 0.5)) / 0.5)
        if a_depth > 0:
            _paste_band(im, ease((t - A[10]) / 0.6))
            _band_fit(im, 610, "Apparent depth = real depth ÷ index — a 2 m pool presents as about 1.5 m",
                      a_depth)
    if t >= A[12]:
        _paste_band(im, ease((t - A[12]) / 0.6))
        _band_fit(im, 610, "A systematic lie that every eye, and every lens, is built inside of",
                  ease((t - A[12]) / 0.6))
    return im



if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    print("CLIPS DONE")
