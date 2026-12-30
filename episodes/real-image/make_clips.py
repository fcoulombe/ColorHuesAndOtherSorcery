"""Render the two beat clips for What is a Real Image? (Ep45).

Split off from What is a Convex Lens? on Dec 26, 2026 (beats
3-4 of the parent, inherited whole).

3D UPGRADE (owner direction, Dec 27, 2026): the flat ray
diagrams are replaced by a genuine numpy 3D renderer in the
Dec 26-27 Light-rework register. A biconvex glass lens is
ray-traced for real — Snell refraction at both spherical
surfaces — standing in a dark studio space with the object (a
luminous arrow on a stand), its mount, and a physical screen.
The image on the screen is not drawn: rays are traced from
sample points all over the object, through the lens, and
accumulated where they land on the screen plane, so the
inverted picture genuinely forms, blooms out of focus when
the screen slides away from the image plane, and snaps sharp
at it. Beat 2 places the object inside the focal length: the
traced rays leave the glass still spreading, their backward
extensions meet at a computed virtual image, and a screen
slid into the spreading cone catches only a diffuse wash.
Narration, audio, subtitle text/timings and every on-screen
text element (wording, timing windows, positions, gating)
are untouched — this is a visuals-only pass.
Output: clips/beatN.mp4 (portrait is derived from the
landscape segments by build_umbrella.py's blurred pad).
"""

import json, math, os, subprocess, sys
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
TAIL_PAD = {1: 0.20}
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
_CINE_PLATE = os.path.join(CLIPS, "plate-forming.mp4")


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
_PANEL_FRAME = [False]  # set per-frame by beat fns: True = clean 2D panel, no plate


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
        frame = fn(k / FPS)
        if _PANEL_FRAME[0]:
            frame.convert("RGB").save(os.path.join(fd, f"{k:04d}.png"))
        else:
            _cine(frame).save(os.path.join(fd, f"{k:04d}.png"))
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



# ------------------------------------------------------------------
# Lens geometry helpers (shared by the Optics deep-dives)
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


def dashed(dr, p0, p1, fill, width=3, dash=14, gap=10):
    x0, y0 = p0
    x1, y1 = p1
    d = math.hypot(x1 - x0, y1 - y0)
    if d == 0:
        return
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    t = 0.0
    while t < d:
        t2 = min(d, t + dash)
        dr.line([x0 + ux * t, y0 + uy * t, x0 + ux * t2, y0 + uy * t2],
                fill=fill, width=width)
        t += dash + gap


def ray(dr, pts, fill, width=4):
    dr.line(pts, fill=fill, width=width)


def axis_line(dr, x0, x1, y):
    dashed(dr, (x0, y), (x1, y), MUT, width=2, dash=10, gap=9)


def fmark(im, dr, x, y, label, col, alpha=1.0, dy=-26):
    dr.ellipse([x - 6, y - 6, x + 6, y + 6], fill=mix(BG, col, alpha))
    text_a(im, (x, y + dy), label, F(FB, 24), col, alpha, anchor="mm")


def obj_arrow(dr, x, ybase, hgt, col, width=5):
    dr.line([x, ybase, x, ybase - hgt], fill=col, width=width)
    dr.polygon([(x, ybase - hgt - 14), (x - 8, ybase - hgt + 4),
                (x + 8, ybase - hgt + 4)], fill=col)
    dr.line([x - 12, ybase, x + 12, ybase], fill=col, width=width)



# ==================================================================
# 3D ENGINE (Dec 27, 2026 upgrade) — numpy ray tracer at half
# resolution in HDR, tone-mapped and upscaled by _r3_finish (the
# pattern established by episodes/scattering/make_clips.py).
#
# Rig space: the optical axis is +X, Y is up, Z completes the
# frame. The whole rig is yawed RIG_ANG about Y relative to the
# camera so the lens disc and the screen face are both visible;
# cameras are specified in world space and rotated into the rig.
# The lens is the intersection of two spheres (radius RS_LENS,
# centre thickness 2*TH_LENS, aperture radius AP_LENS); every
# ray through it is refracted with Snell's law at both surfaces
# (N_GLASS). Nothing about the image on the screen is faked:
# it is the accumulation of traced ray landings.
# ==================================================================
RW, RH = 640, 360
RS_LENS = 1.55
TH_LENS = 0.41
N_GLASS = 1.52
AP_LENS = 1.05
FLOOR_Y = -1.55
SCR_HW = 1.02   # screen half width  (rig Z)
SCR_HH = 1.28   # screen half height (rig Y)
_C_R = np.array([-(RS_LENS - TH_LENS), 0.0, 0.0], np.float32)
_C_L = np.array([+(RS_LENS - TH_LENS), 0.0, 0.0], np.float32)
RIG_ANG = math.radians(34.0)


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
        xs = ((np.arange(RW) + 0.5) / RW * 2 - 1) * self.tanf * (RW / RH)
        ys = ((np.arange(RH) + 0.5) / RH * 2 - 1) * self.tanf
        d = (self.fwd[None, None, :]
             + xs[None, :, None] * self.right[None, None, :]
             - ys[:, None, None] * self.up[None, None, :])
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        return d.astype(np.float32)

    def project(self, P):
        """Rig-space point -> full-res (x, y, depth); None if behind."""
        v = np.asarray(P, np.float32) - self.pos
        z = float(v @ self.fwd)
        if z <= 0.05:
            return None
        xn = float(v @ self.right) / (z * self.tanf * (RW / RH))
        yn = float(v @ self.up) / (z * self.tanf)
        return ((xn * 0.5 + 0.5) * W, (0.5 - yn * 0.5) * H, z)


def _rig_cam(camdef):
    """World-space (pos, look, fov) -> rig-space _Cam (yaw -RIG_ANG)."""
    pos, look, fov = camdef
    th = -RIG_ANG
    ca, sa = math.cos(th), math.sin(th)

    def rot(p):
        x, y, z = p
        return (x * ca + z * sa, y, -x * sa + z * ca)
    return _Cam(rot(pos), rot(look), fov)


def _cam_lerp_def(a, b, u):
    u = ease(clamp(u))
    pos = tuple(float(x + (y - x) * u) for x, y in zip(a[0], b[0]))
    look = tuple(float(x + (y - x) * u) for x, y in zip(a[1], b[1]))
    return (pos, look, a[2] + (b[2] - a[2]) * u)


# ------------------------------------------------------------------
# Snell refraction + the two-sphere lens, vectorised over any
# (..., 3) bundle of unit directions from origins O (broadcastable
# to D's shape). Works in lens-local coordinates (lens centre at
# the origin); callers shift by lens_x.
# ------------------------------------------------------------------
def _refract_arr(D, N, eta):
    cos = -np.sum(D * N, axis=-1, keepdims=True)
    k = 1.0 - eta * eta * (1.0 - cos * cos)
    ok = k >= 0
    d2 = eta * D + (eta * cos - np.sqrt(np.maximum(k, 0.0))) * N
    d2 = d2 / np.maximum(np.linalg.norm(d2, axis=-1, keepdims=True), 1e-9)
    return d2, ok[..., 0]


def _sph_interval(O, D, C):
    oc = O - C
    b = np.sum(D * oc, axis=-1)
    c = np.sum(oc * oc, axis=-1) - RS_LENS * RS_LENS
    disc = b * b - c
    sq = np.sqrt(np.maximum(disc, 0.0))
    return -b - sq, -b + sq, disc > 0


def _trace_lens(O, D, lens_x=0.0):
    """Trace rays O + s*D through the lens at rig x = lens_x.
    Returns (P1, P2, D2, N1, s_in, valid): entry point, exit
    point, exit direction, entry outward normal, entry distance,
    and a validity mask matching D's leading shape."""
    Ol = np.asarray(O, np.float32) - np.array([lens_x, 0, 0], np.float32)
    iR0, iR1, okR = _sph_interval(Ol, D, _C_R)
    iL0, iL1, okL = _sph_interval(Ol, D, _C_L)
    s_in = np.maximum(iR0, iL0)
    s_out = np.minimum(iR1, iL1)
    valid = okR & okL & (s_in > 1e-4) & (s_out > s_in)
    P1 = Ol + D * s_in[..., None]
    C_in = np.where((iR0 > iL0)[..., None], _C_R, _C_L)
    N1 = (P1 - C_in) / RS_LENS
    D1, ok1 = _refract_arr(D, N1, 1.0 / N_GLASS)
    jR0, jR1, _ = _sph_interval(P1, D1, _C_R)
    jL0, jL1, _ = _sph_interval(P1, D1, _C_L)
    t_out = np.minimum(jR1, jL1)
    valid = valid & ok1 & (t_out > 1e-4)
    P2 = P1 + D1 * t_out[..., None]
    C_out = np.where((jR1 < jL1)[..., None], _C_R, _C_L)
    N2 = (P2 - C_out) / RS_LENS
    D2, ok2 = _refract_arr(D1, -N2, N_GLASS)
    valid = valid & ok2
    off = np.array([lens_x, 0, 0], np.float32)
    return P1 + off, P2 + off, D2, N1, s_in, valid


# ------------------------------------------------------------------
# HDR finish (from the scattering pattern): tonemap in float,
# upscale in float, quantise once with a fixed dither.
# ------------------------------------------------------------------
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
    for _ in range(2):
        p = np.pad(arr, ((0, 0), (1, 1), (0, 0)), mode="edge")
        arr = (p[:, :-2] + 2 * p[:, 1:-1] + p[:, 2:]) * 0.25
        p = np.pad(arr, ((1, 1), (0, 0), (0, 0)), mode="edge")
        arr = (p[:-2] + 2 * p[1:-1] + p[2:]) * 0.25
    if _DITHER is None:
        rng = np.random.RandomState(777)
        _DITHER = (rng.rand(H, W, 1).astype(np.float32) - 0.5) * (1.5 / 255.0)
    out = np.clip((arr + _DITHER) * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGB").convert("RGBA")


_SPRITES = {}


def _sprite(r):
    if r not in _SPRITES:
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
        d2 = (xx * xx + yy * yy) / float(r * r)
        _SPRITES[r] = (np.exp(-2.2 * d2)
                       * np.clip(1 - d2, 0, None) ** 2).astype(np.float32)
    return _SPRITES[r]


def _stamp(glow, x, y, r, col, gain):
    """Additive gaussian stamp into a half-res HDR buffer; x, y are
    HALF-res pixel coordinates."""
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


# ------------------------------------------------------------------
# The object: a luminous arrow in the rig YZ plane at x = obj_x.
# Sample points fill its silhouette; their colours run deep
# amber at the base to bright at the tip.
# ------------------------------------------------------------------
def _arrow_points(obj_h, step=0.058):
    pts = []
    head_base = obj_h * 0.58
    head_hw = 0.30 * (obj_h / 1.35)
    shaft_hw = 0.095
    y = step * 0.5
    while y < obj_h:
        if y < head_base:
            hw = shaft_hw
        else:
            hw = max(0.02, head_hw * (obj_h - y) / (obj_h - head_base))
        z = -hw + step * 0.5
        while z < hw:
            pts.append((y, z))
            z += step
        y += step
    return pts


def _arrow_col(y, obj_h):
    u = clamp(y / obj_h)
    return (1.0, 0.42 + 0.40 * u, 0.13 + 0.26 * u)


def _arrow_outline(obj_x, obj_h, scale=1.0, x_off=0.0):
    """3D outline points (rig) of the arrow silhouette, for the
    line layer. scale/x_off serve the beat-2 virtual image."""
    hb = obj_h * 0.58
    hhw = 0.30 * (obj_h / 1.35)
    shw = 0.095
    raw = [(0.0, -shw), (hb, -shw), (hb, -hhw), (obj_h, 0.0),
           (hb, hhw), (hb, shw), (0.0, shw)]
    return [(obj_x + x_off, y * scale, z * scale) for (y, z) in raw]


# Imaging-ray targets on the lens mid-plane (ty, tz), paraxial
# bundle (radius <= 0.30) so the traced image stays tight.
_IMG_TARGETS = [(0.0, 0.0)] + \
    [(0.16 * math.cos(k * math.pi / 4), 0.16 * math.sin(k * math.pi / 4))
     for k in range(8)] + \
    [(0.30 * math.cos(k * math.pi / 4 + 0.39),
      0.30 * math.sin(k * math.pi / 4 + 0.39)) for k in range(8)]

TEX_W, TEX_H = 160, 200
_KERN = []
for _dy in range(-3, 4):
    for _dx in range(-3, 4):
        _KERN.append((_dx, _dy, math.exp(-(_dx * _dx + _dy * _dy) / 3.4)))


def _trace_from(src, targets, lens_x):
    """Trace rays from one rig point src toward lens-plane target
    offsets (ty, tz). Returns list of (P1, P2, D2) for valid rays."""
    src = np.asarray(src, np.float32)
    out = []
    for (ty, tz) in targets:
        tgt = np.array([lens_x, ty, tz], np.float32)
        d = tgt - src
        d = d / np.linalg.norm(d)
        P1, P2, D2, _N, _s, valid = _trace_lens(src, d, lens_x)
        if bool(valid):
            out.append((P1, P2, D2))
    return out


def _form_image(obj_x, obj_h, lens_x, screen_x):
    """Trace the imaging bundle from every arrow sample point and
    accumulate the landings on the plane x = screen_x.
    Returns (texture (TEX_H, TEX_W, 3) float, hero polylines) where
    each hero polyline is [src, entry, exit, landing] for the
    drawn cone rays from the top / middle / base of the object."""
    tex = np.zeros((TEX_H, TEX_W, 3), np.float32)
    pts = _arrow_points(obj_h)
    O = np.array([[obj_x, y, z] for (y, z) in pts], np.float32)
    cols = np.array([_arrow_col(y, obj_h) for (y, z) in pts], np.float32)
    land_u, land_v, land_c = [], [], []
    for (ty, tz) in _IMG_TARGETS:
        tgt = np.array([lens_x, ty, tz], np.float32)
        D = tgt[None, :] - O
        D = D / np.linalg.norm(D, axis=1, keepdims=True)
        _P1, P2, D2, _N, _s, valid = _trace_lens(O, D, lens_x)
        with np.errstate(divide="ignore", invalid="ignore"):
            s = (screen_x - P2[:, 0]) / D2[:, 0]
        ok = valid & (s > 0) & (np.abs(D2[:, 0]) > 1e-4)
        if not ok.any():
            continue
        L = P2[ok] + D2[ok] * s[ok, None]
        u = (L[:, 2] + SCR_HW) / (2 * SCR_HW) * (TEX_W - 1)
        v = (SCR_HH - L[:, 1]) / (2 * SCR_HH) * (TEX_H - 1)
        land_u.append(u)
        land_v.append(v)
        land_c.append(cols[ok])
    if land_u:
        U = np.concatenate(land_u)
        V = np.concatenate(land_v)
        C = np.concatenate(land_c)
        ui = np.round(U).astype(np.int32)
        vi = np.round(V).astype(np.int32)
        flat = tex.reshape(TEX_H * TEX_W, 3)
        for (dx, dy, wgt) in _KERN:
            uu = ui + dx
            vv = vi + dy
            m = (uu >= 0) & (uu < TEX_W) & (vv >= 0) & (vv < TEX_H)
            if m.any():
                np.add.at(flat, vv[m] * TEX_W + uu[m],
                          C[m] * np.float32(0.115 * wgt))
    # soft photographic blur, separable [1 2 1]/4 x2
    for _ in range(2):
        p = np.pad(tex, ((0, 0), (1, 1), (0, 0)), mode="edge")
        tex = (p[:, :-2] + 2 * p[:, 1:-1] + p[:, 2:]) * 0.25
        p = np.pad(tex, ((1, 1), (0, 0), (0, 0)), mode="edge")
        tex = (p[:-2] + 2 * p[1:-1] + p[2:]) * 0.25
    heroes = []
    hero_sets = [[(0.0, 0.0), (0.5, 0.0), (-0.5, 0.0),
                  (0.0, 0.5), (0.0, -0.5)],
                 [(0.0, 0.0), (0.35, 0.0), (-0.35, 0.0)],
                 [(0.0, 0.0), (0.3, 0.0), (-0.3, 0.0)]]
    for hero_targets, hy in zip(hero_sets,
                                (obj_h, obj_h * 0.55, 0.10)):
        src = (obj_x, hy, 0.0)
        for (P1, P2, D2) in _trace_from(src, hero_targets, lens_x):
            if abs(float(D2[0])) < 1e-4:
                continue
            s = (screen_x - float(P2[0])) / float(D2[0])
            if s <= 0:
                continue
            heroes.append([src, tuple(P1), tuple(P2),
                           tuple(P2 + D2 * np.float32(s))])
    return tex, heroes


_FOCUS_TAB = None


def _focus_scan(obj_x, obj_h):
    """Screen x minimising the mean per-point spot RMS of the
    traced imaging bundle — the lens's real image plane for this
    object distance, found from the rays themselves."""
    pts = _arrow_points(obj_h)[::2]
    O = np.array([[obj_x, y, z] for (y, z) in pts], np.float32)
    bundles = []
    for (ty, tz) in _IMG_TARGETS[::2]:
        tgt = np.array([0.0, ty, tz], np.float32)
        D = tgt[None, :] - O
        D = D / np.linalg.norm(D, axis=1, keepdims=True)
        _P1, P2, D2, _N, _s, valid = _trace_lens(O, D, 0.0)
        bundles.append((P2, D2, valid))
    best, best_score = 2.6, None
    cand = 1.3
    while cand <= 6.05:
        tot, cnt = 0.0, 0
        for i in range(len(pts)):
            lands = []
            for (P2, D2, valid) in bundles:
                if not valid[i] or abs(float(D2[i, 0])) < 1e-4:
                    continue
                s = (cand - float(P2[i, 0])) / float(D2[i, 0])
                if s > 0:
                    lands.append(P2[i] + D2[i] * np.float32(s))
            if len(lands) >= 3:
                L = np.array(lands)
                cen = L.mean(axis=0)
                tot += float(((L[:, 1:] - cen[1:]) ** 2).sum(axis=1).mean())
                cnt += 1
        if cnt:
            score = tot / cnt
            if best_score is None or score < best_score:
                best, best_score = cand, score
        cand += 0.1
    return best


def _focus_x(do, obj_h=1.35):
    """Image-plane x for object distance do (lens at 0), from a
    precomputed traced-focus table, linearly interpolated."""
    global _FOCUS_TAB
    if _FOCUS_TAB is None:
        _FOCUS_TAB = []
        d = 2.30
        while d <= 4.601:
            _FOCUS_TAB.append((d, _focus_scan(-d, obj_h)))
            d += 0.115
    xs = [p[0] for p in _FOCUS_TAB]
    ys = [p[1] for p in _FOCUS_TAB]
    return float(np.interp(do, xs, ys))


def _sample_tex(tex, u, v):
    """Bilinear sample of the screen texture at normalised
    (u, v) arrays; v measured from the TOP (texture row 0)."""
    x = np.clip(u, 0, 1) * (TEX_W - 1)
    y = np.clip(v, 0, 1) * (TEX_H - 1)
    x0 = np.floor(x).astype(np.int32)
    y0 = np.floor(y).astype(np.int32)
    x1 = np.minimum(x0 + 1, TEX_W - 1)
    y1 = np.minimum(y0 + 1, TEX_H - 1)
    fx = (x - x0)[..., None]
    fy = (y - y0)[..., None]
    return (tex[y0, x0] * (1 - fx) * (1 - fy) + tex[y0, x1] * fx * (1 - fy)
            + tex[y1, x0] * (1 - fx) * fy + tex[y1, x1] * fx * fy)


def _backdrop_col(D):
    """Dark studio backdrop colour for ray directions D."""
    g = np.clip(D[..., 1] * 0.5 + 0.5, 0, 1)[..., None]
    top = np.array([0.034, 0.045, 0.072], np.float32)
    bot = np.array([0.004, 0.005, 0.009], np.float32)
    return bot[None, None, :] + (top - bot)[None, None, :] * g


def _floor_col(P, pools):
    """Studio floor shading at points P (..., 3); pools are
    (x, z, rgb, gain, radius) light pools cast by the rig."""
    dist = np.sqrt(P[..., 0] ** 2 + P[..., 2] ** 2)
    chk = 0.85 + 0.15 * np.sign(np.sin(P[..., 0] * 2.3)
                                * np.sin(P[..., 2] * 2.3))
    base = np.array([0.026, 0.030, 0.043], np.float32)
    col = base[None, None, :] * chk[..., None] \
        * np.exp(-dist * 0.055)[..., None]
    for (px, pz, rgb, gain, rad) in pools:
        d2 = (P[..., 0] - px) ** 2 + (P[..., 2] - pz) ** 2
        col = col + (np.asarray(rgb, np.float32)
                     * np.float32(gain))[None, None, :] \
            * np.exp(-d2 / (rad * rad))[..., None]
    return col


def _exit_bg(P, D, screen):
    """What a ray leaving the lens sees: backdrop, floor, or the
    screen (with its formed image) — so the glass genuinely
    refracts the scene behind it. screen = (x, tex, gain) | None."""
    col = _backdrop_col(D)
    best = np.full(D.shape[:2], 1e9, np.float32)
    dy = np.where(np.abs(D[..., 1]) < 1e-6, 1e-6, D[..., 1])
    t_f = (FLOOR_Y - P[..., 1]) / dy
    m = (D[..., 1] < -1e-5) & (t_f > 0.01) & (t_f < best)
    if m.any():
        Pf = P + D * t_f[..., None]
        fc = _floor_col(Pf, ())
        col = np.where(m[..., None], fc, col)
        best = np.where(m, t_f, best)
    if screen is not None:
        sx, tex, gain = screen
        dx = np.where(np.abs(D[..., 0]) < 1e-6, 1e-6, D[..., 0])
        t_s = (sx - P[..., 0]) / dx
        m = (t_s > 0.01) & (t_s < best)
        if m.any():
            Ps = P + D * t_s[..., None]
            u = (Ps[..., 2] + SCR_HW) / (2 * SCR_HW)
            v = (SCR_HH - Ps[..., 1]) / (2 * SCR_HH)
            inside = (u >= 0) & (u <= 1) & (v >= 0) & (v <= 1)
            sc = np.array([0.012, 0.013, 0.017], np.float32)[None, None, :] \
                + _sample_tex(tex, u, v) * np.float32(gain)
            col = np.where((m & inside)[..., None], sc, col)
    return col


# ------------------------------------------------------------------
# Scene renderer: surface pass (backdrop / floor / screen / eye /
# lens, depth-tested in HDR) + a projected line layer (stands,
# mounts, the luminous object, traced ray polylines, the virtual
# image) + glow stamps, finished through _r3_finish.
# ------------------------------------------------------------------
def _render_scene(cam, obj_x, obj_h, lens_x, screen=None, eye=None,
                  heroes=(), extra_rays=(), dashed_rays=(),
                  virtual=None, ray_gain=1.0, img_gain=1.0):
    d = cam.rays()
    org = cam.pos
    col = _backdrop_col(d)
    depth = np.full((RH, RW), 1e9, np.float32)
    # ---- floor ----
    dy = np.where(np.abs(d[..., 1]) < 1e-6, 1e-6, d[..., 1])
    t_f = (FLOOR_Y - org[1]) / dy
    m = (d[..., 1] < -1e-5) & (t_f > 0.05)
    if m.any():
        P = org[None, None, :] + d * t_f[..., None]
        pools = [(obj_x, 0.0, (1.0, 0.58, 0.20), 0.095, 1.15),
                 (lens_x, 0.0, (0.35, 0.55, 0.80), 0.034, 0.95)]
        if screen is not None:
            pools.append((screen["x"], 0.0, (1.0, 0.72, 0.38),
                          0.075 * img_gain, 1.35))
        fc = _floor_col(P, pools)
        col = np.where(m[..., None], fc, col)
        depth = np.where(m, t_f, depth)
    # ---- screen (a physical plane; its picture is the traced
    # accumulation texture, sampled where the rays land) ----
    if screen is not None:
        sx = screen["x"]
        dx = np.where(np.abs(d[..., 0]) < 1e-6, 1e-6, d[..., 0])
        t_s = (sx - org[0]) / dx
        m = (t_s > 0.05) & (t_s < depth)
        if m.any():
            P = org[None, None, :] + d * t_s[..., None]
            u = (P[..., 2] + SCR_HW) / (2 * SCR_HW)
            v = (SCR_HH - P[..., 1]) / (2 * SCR_HH)
            inside = (u >= 0) & (u <= 1) & (v >= 0) & (v <= 1)
            edge = (u < 0.035) | (u > 0.965) | (v < 0.028) | (v > 0.972)
            surf = np.zeros((RH, RW, 3), np.float32)
            surf[:] = np.array([0.021, 0.023, 0.029], np.float32)
            surf = surf + _sample_tex(screen["tex"], u, v) \
                * np.float32(screen["gain"] * img_gain)
            metal = np.array([0.082, 0.090, 0.108], np.float32)
            surf = np.where(edge[..., None], metal[None, None, :], surf)
            hit = m & inside
            col = np.where(hit[..., None], surf, col)
            depth = np.where(hit, t_s, depth)
    # ---- the eye (beat 2): a shaded sphere, iris toward the lens ----
    if eye is not None:
        C = np.array(eye["c"], np.float32)
        r = float(eye["r"])
        oc = org - C
        b = np.sum(d * oc[None, None, :], axis=-1)
        c0 = float(oc @ oc) - r * r
        disc = b * b - c0
        sq = np.sqrt(np.maximum(disc, 0.0))
        t_e = -b - sq
        m = (disc > 0) & (t_e > 0.05) & (t_e < depth)
        if m.any():
            P = org[None, None, :] + d * t_e[..., None]
            N = (P - C[None, None, :]) / r
            L = np.array([-0.45, 0.75, 0.49], np.float32)
            L = L / np.linalg.norm(L)
            diff = np.clip(np.sum(N * L[None, None, :], axis=-1), 0, 1)
            base = (0.16 + 0.42 * diff)[..., None] \
                * np.array([0.92, 0.93, 0.96], np.float32)[None, None, :]
            ID = np.array([-0.82, 0.06, 0.57], np.float32)
            ID = ID / np.linalg.norm(ID)
            ca = np.sum(N * ID[None, None, :], axis=-1)
            iris = np.array([0.30, 0.17, 0.07], np.float32)
            pupil = np.array([0.012, 0.012, 0.014], np.float32)
            base = np.where((ca > 0.865)[..., None],
                            iris[None, None, :] * (0.5 + 0.6 * diff)[..., None],
                            base)
            base = np.where((ca > 0.962)[..., None],
                            pupil[None, None, :], base)
            Hv = (L - d)
            Hv = Hv / np.maximum(np.linalg.norm(Hv, axis=-1,
                                                keepdims=True), 1e-9)
            spec = np.power(np.clip(np.sum(N * Hv, axis=-1), 0, 1), 90)
            base = base + spec[..., None] * 1.4
            col = np.where(m[..., None], base, col)
            depth = np.where(m, t_e, depth)
    # ---- the lens: ray-traced glass, Snell at both surfaces ----
    P1, P2, D2, N1, s_in, valid = _trace_lens(org, d, lens_x)
    hit = valid & (s_in < depth) & (s_in > 0.05)
    if hit.any():
        scr_t = None
        if screen is not None:
            scr_t = (screen["x"], screen["tex"],
                     screen["gain"] * img_gain * 0.9)
        bg = _exit_bg(P2, D2, scr_t)
        cosang = np.abs(np.sum(d * N1, axis=-1))
        fres = 0.035 + 0.965 * np.power(1.0 - cosang, 5.0)
        L = np.array([-0.45, 0.75, 0.49], np.float32)
        L = L / np.linalg.norm(L)
        Hv = (L[None, None, :] - d)
        Hv = Hv / np.maximum(np.linalg.norm(Hv, axis=-1, keepdims=True), 1e-9)
        spec = np.power(np.clip(np.sum(N1 * Hv, axis=-1), 0, 1), 70)
        glass = bg * np.array([1.08, 1.16, 1.28], np.float32)[None, None, :] \
            + fres[..., None] * np.array([0.46, 0.60, 0.82],
                                         np.float32)[None, None, :] \
            + spec[..., None] * np.array([1.15, 1.10, 0.95],
                                         np.float32)[None, None, :] * 0.9 \
            + np.array([0.020, 0.036, 0.058], np.float32)[None, None, :]
        col = np.where(hit[..., None], glass, col)
        depth = np.where(hit, s_in, depth)
    hdr = col
    # ---- line layer (projected, additive) ----
    lay = Image.new("RGB", (RW, RH), (0, 0, 0))
    dr = ImageDraw.Draw(lay)

    def pr(P):
        q = cam.project(P)
        if q is None:
            return None
        return (q[0] / 2.0, q[1] / 2.0)

    def line3(pts, fill, width=2):
        pp = [pr(p) for p in pts]
        if any(p is None for p in pp):
            return
        dr.line(pp, fill=fill, width=width)

    def poly3(pts, fill=None, outline=None, width=2):
        pp = [pr(p) for p in pts]
        if any(p is None for p in pp):
            return
        dr.polygon(pp, fill=fill, outline=outline, width=width)

    dark = (46, 48, 56)
    # optical axis, faint and dashed
    ax0 = min(obj_x, lens_x) - 1.1
    ax1 = (screen["x"] + 1.0) if screen is not None else lens_x + 4.4
    nseg = 42
    for i in range(0, nseg, 2):
        xa = ax0 + (ax1 - ax0) * i / nseg
        xb = ax0 + (ax1 - ax0) * (i + 1) / nseg
        line3([(xa, 0.0, 0.0), (xb, 0.0, 0.0)], (52, 52, 58), 1)
    # stands and mounts
    line3([(obj_x, 0.0, 0.0), (obj_x, FLOOR_Y, 0.0)], dark, 3)
    line3([(lens_x, -AP_LENS - 0.10, 0.0), (lens_x, FLOOR_Y, 0.0)], dark, 3)
    if screen is not None:
        line3([(screen["x"], -SCR_HH, 0.0), (screen["x"], FLOOR_Y, 0.0)],
              dark, 3)
    for (bx, brad) in ((obj_x, 0.36), (lens_x, 0.42)):
        base_pts = [(bx + brad * math.cos(a * math.pi / 10), FLOOR_Y + 0.01,
                     brad * math.sin(a * math.pi / 10)) for a in range(21)]
        line3(base_pts, (58, 60, 68), 2)
    # brass lens ring
    ring = [(lens_x, (AP_LENS + 0.09) * math.cos(a * math.pi / 18),
             (AP_LENS + 0.09) * math.sin(a * math.pi / 18))
            for a in range(37)]
    line3(ring, (148, 104, 44), 3)
    ring2 = [(lens_x, (AP_LENS + 0.045) * math.cos(a * math.pi / 18),
              (AP_LENS + 0.045) * math.sin(a * math.pi / 18))
             for a in range(37)]
    line3(ring2, (92, 66, 30), 2)
    # traced cone rays
    gold = tuple(int(c * ray_gain) for c in (232, 178, 78))
    for pl in heroes:
        line3(list(pl), gold, 2)
    for (pts, rgb, wd, gn) in extra_rays:
        line3(list(pts), tuple(int(c * gn) for c in rgb), wd)
    for (p0, p1, rgb, gn) in dashed_rays:
        q0, q1 = pr(p0), pr(p1)
        if q0 is None or q1 is None:
            continue
        colr = tuple(int(c * gn) for c in rgb)
        steps = 30
        for i in range(0, steps, 2):
            xa = q0[0] + (q1[0] - q0[0]) * i / steps
            ya = q0[1] + (q1[1] - q0[1]) * i / steps
            xb = q0[0] + (q1[0] - q0[0]) * (i + 1) / steps
            yb = q0[1] + (q1[1] - q0[1]) * (i + 1) / steps
            dr.line([(xa, ya), (xb, yb)], fill=colr, width=2)
    # the virtual image: a ghost arrow, additive and translucent
    if virtual is not None and virtual["alpha"] > 0.01:
        a = virtual["alpha"]
        vpts = _arrow_outline(virtual["x"], obj_h, scale=virtual["scale"])
        poly3(vpts, fill=tuple(int(c * a) for c in (10, 48, 64)),
              outline=tuple(int(c * a) for c in (90, 200, 255)), width=2)
    # the object: a luminous arrow
    opts = _arrow_outline(obj_x, obj_h)
    poly3(opts, fill=(228, 128, 40), outline=(255, 186, 92), width=2)
    cen_y, cen_z = obj_h * 0.52, 0.0
    core = [(obj_x, cen_y + (y - cen_y) * 0.52, cen_z + (z - cen_z) * 0.52)
            for (_x, y, z) in opts]
    poly3(core, fill=(255, 204, 112))
    lay = lay.filter(ImageFilter.GaussianBlur(0.7))
    hdr = hdr + np.asarray(lay, np.float32) / 255.0 * 1.12
    # ---- glow stamps ----
    q = cam.project((obj_x, obj_h, 0.0))
    if q:
        _stamp(hdr, q[0] / 2, q[1] / 2, 7, (1.0, 0.72, 0.30), 0.55)
    q = cam.project((obj_x, 0.06, 0.0))
    if q:
        _stamp(hdr, q[0] / 2, q[1] / 2, 5, (1.0, 0.55, 0.18), 0.30)
    q = cam.project((lens_x - 0.18, 0.52, 0.30))
    if q:
        _stamp(hdr, q[0] / 2, q[1] / 2, 6, (0.75, 0.88, 1.0), 0.45)
    if screen is not None and img_gain > 0.01:
        q = cam.project((screen["x"], -0.15, 0.0))
        if q:
            _stamp(hdr, q[0] / 2, q[1] / 2, 17, (1.0, 0.74, 0.38),
                   0.16 * img_gain)
    if ray_gain > 0.01:
        for pl in heroes:
            q = cam.project(pl[-1])
            if q:
                _stamp(hdr, q[0] / 2, q[1] / 2, 4, (1.0, 0.82, 0.38),
                       0.30 * ray_gain)
    return _r3_finish(hdr, exposure=1.12)



# ==================================================================
# 2D CONSTRUCTION (Dec 28, 2026 — Optics 2D standard): clean dark
# panel, true-profile biconvex lens from circular arcs (half-height
# 160, radius of curvature 300, sagitta ~46), parent spheres,
# gold real rays / cyan dashed virtual rays.
# ==================================================================
def _panel_bg():
    im = Image.new("RGBA", (W, H), (10, 10, 14, 255))
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for y in range(150):
        gd.line([(0, y), (W, y)], fill=(36, 36, 48, int(46 * (1 - y / 150.0))))
    im.alpha_composite(grad)
    return im


PANEL_BG = _panel_bg()
LENS_HH = 160.0
LENS_R = 300.0
LENS_SAG = LENS_R - math.sqrt(LENS_R * LENS_R - LENS_HH * LENS_HH)


def _a(col, alpha):
    return (col[0], col[1], col[2], int(255 * clamp(alpha)))


def draw_axis(dr, alpha=1.0):
    dr.line([(110, 400), (1186, 400)], fill=_a(MUT, alpha), width=3)
    dr.polygon([(1186, 392), (1206, 400), (1186, 408)], fill=_a(MUT, alpha))


def draw_parent_spheres(lay, dr, cx, cy, alpha, label_dy=(-34, -34)):
    """Each surface's arc extended (dashed, width 4) into its full
    parent circle; centre of curvature marked (cross + dot + C)."""
    col = (120, 170, 255)
    for ccx, ldy in zip((cx - (LENS_R - LENS_SAG), cx + (LENS_R - LENS_SAG)), label_dy):
        bbox = [ccx - LENS_R, cy - LENS_R, ccx + LENS_R, cy + LENS_R]
        a0 = 0.0
        while a0 < 360.0:
            dr.arc(bbox, a0, a0 + 4.0, fill=_a(col, alpha * 0.75), width=4)
            a0 += 7.0
        dr.line([(ccx - 9, cy), (ccx + 9, cy)], fill=_a(col, alpha), width=3)
        dr.line([(ccx, cy - 9), (ccx, cy + 9)], fill=_a(col, alpha), width=3)
        dr.ellipse([ccx - 3, cy - 3, ccx + 3, cy + 3], fill=_a(col, alpha))
        text_a(lay, (ccx, cy + ldy), "C", F(FR, 24), col, alpha, anchor="mm")


def draw_biconvex(dr, cx, cy, alpha=1.0):
    pts_r, pts_l = [], []
    for i in range(41):
        y = -LENS_HH + 2 * LENS_HH * i / 40.0
        xr = cx - (LENS_R - LENS_SAG) + math.sqrt(max(0.0, LENS_R * LENS_R - y * y))
        xl = cx + (LENS_R - LENS_SAG) - math.sqrt(max(0.0, LENS_R * LENS_R - y * y))
        pts_r.append((xr, cy + y))
        pts_l.append((xl, cy + y))
    poly = pts_r + pts_l[::-1]
    dr.polygon(poly, fill=(120, 170, 255, int(95 * clamp(alpha))))
    dr.line(poly + [poly[0]], fill=_a((200, 220, 255), alpha), width=6)
    # textbook lens symbol: arrowheads at the rim ends, outward
    dr.polygon([(cx, cy - LENS_HH - 16), (cx - 10, cy - LENS_HH + 1),
                (cx + 10, cy - LENS_HH + 1)], fill=_a((200, 220, 255), alpha))
    dr.polygon([(cx, cy + LENS_HH + 16), (cx - 10, cy + LENS_HH - 1),
                (cx + 10, cy + LENS_HH - 1)], fill=_a((200, 220, 255), alpha))


def ray2d(dr, pts, alpha=1.0, head=True):
    if alpha <= 0.01:
        return
    dr.line(pts, fill=_a(GOLD, alpha * 0.22), width=12)
    dr.line(pts, fill=_a(GOLD, alpha), width=6)
    if head and len(pts) >= 2:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        ang = math.atan2(y1 - y0, x1 - x0)
        for da in (2.65, -2.65):
            dr.line([(x1, y1), (x1 + 17 * math.cos(ang + da),
                                y1 + 17 * math.sin(ang + da))],
                    fill=_a(GOLD, alpha), width=5)


def arrow_up(dr, x, cy, h, col, alpha, width=8):
    dr.line([(x, cy), (x, cy - h)], fill=_a(col, alpha), width=width)
    dr.polygon([(x, cy - h - 15), (x - 9, cy - h + 3), (x + 9, cy - h + 3)],
               fill=_a(col, alpha))
    dr.line([(x - 13, cy), (x + 13, cy)], fill=_a(col, alpha), width=width)


def arrow_down(dr, x, cy, h, col, alpha, width=8):
    dr.line([(x, cy), (x, cy + h)], fill=_a(col, alpha), width=width)
    dr.polygon([(x, cy + h + 15), (x - 9, cy + h - 3), (x + 9, cy + h - 3)],
               fill=_a(col, alpha))
    dr.line([(x - 13, cy), (x + 13, cy)], fill=_a(col, alpha), width=width)


def fmark2(lay, dr, x, cy, alpha):
    dr.line([(x, cy - 9), (x, cy + 9)], fill=_a(FG, alpha), width=4)
    text_a(lay, (x, cy + 32), "F", F(FR, 24), FG, alpha, anchor="mm")


CAM_OPEN = ((-3.6, 2.5, 11.8), (-0.2, -0.30, 0.0), 50.0)
CAM_MAIN = ((0.4, 1.45, 7.4), (0.1, -0.12, 0.0), 50.0)
CAM_FAR = ((-0.5, 1.8, 9.8), (0.5, -0.22, 0.0), 50.0)
OBJ_H1 = 1.35


def _opening(t, A):
    """Cinematic opening for t < A[2] (3D upgrade, Dec 27, 2026):
    the full rig in one slow push-in — the luminous arrow at the
    left, the brass-ringed glass at centre, traced cones gathering
    through it, and the inverted image painting itself onto the
    screen at the right as the rays land. The beat title rides
    over it; at A[1] the bottom band lands. At A[2] the settled
    main view takes over."""
    _PANEL_FRAME[0] = False
    u = ease(min(max(t / max(A[2], 1.0), 0.0), 1.0))
    cam = _rig_cam(_cam_lerp_def(CAM_OPEN, CAM_MAIN, u))
    do = 3.1
    sx = _focus_x(do)
    tex, heroes = _form_image(-do, OBJ_H1, 0.0, sx)
    ray_gain = ease((t - 0.4) / 2.5)
    img_gain = ease((t - 1.0) / 3.5)
    im = _render_scene(cam, -do, OBJ_H1, 0.0,
                       screen={"x": sx, "tex": tex, "gain": 2.0},
                       heroes=heroes, ray_gain=ray_gain,
                       img_gain=img_gain)
    text_a(im, (110, 84), "Real images — the light actually arrives",
           F(FB, 32), FG, hdr_gate(t))
    if t >= A[1]:
        a = ease((t - A[1]) / 0.6)
        _paste_band(im, a)
        _band_fit(im, 610, "Every point of the object, gathered to a point of its own", a)
    return im


# ==================================================================
# BEAT 1 — Real Images: Light That Actually Arrives
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        return _opening(t, A)
    # --- 2D construction on the clean panel (Dec 28, 2026) ---
    _PANEL_FRAME[0] = True
    CY = 400.0; OH = 96.0; FL = 180.0
    lx = 640.0; do = 380.0; off = 0.0; searching = False
    if t >= A[5]:
        do = 380.0 - 80.0 * ease((t - A[5]) / 7.0)
    ox = lx - do
    if t >= A[6]:
        ox = 340.0
        lx = 640.0 + 14.0 * math.sin(2 * math.pi * (t - A[6]) / 5.5) \
            * (1 - ease((t - A[6]) / 13.0))
        do = lx - ox
        off = 90.0 * math.sin(2 * math.pi * (t - A[6]) / 8.0) \
            * (1 - ease((t - A[6]) / 14.5))
        searching = True
    if t >= A[7]:
        s1 = ease((t - A[7]) / 6.0)
        do = 300.0 - 20.0 * s1; lx = 640.0; ox = lx - do
        off = 0.0; searching = False
        s2 = ease((t - A[7] - 9.5) / 6.5)
        if s2 > 0:
            do = 280.0 + 180.0 * s2; ox = lx - do
    di = 1.0 / (1.0 / FL - 1.0 / do)
    ix = lx + di; sxp = ix + off
    ih = OH * di / do
    tip = (ox, CY - OH); itip = (ix, CY + ih)
    sharp = 1.0 - min(1.0, abs(off) / 90.0) if searching else 1.0
    im = PANEL_BG.copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(lay)
    draw_axis(dr, 1.0)
    sa = ease((t - A[2]) / 0.8) * (1 - ease((t - (A[3] - 1.6)) / 1.2))
    if sa > 0.01:
        draw_parent_spheres(lay, dr, lx, CY, sa, label_dy=(34, -34))
    draw_biconvex(dr, lx, CY, 1.0)

    def post(lens_pt, horizontal=False):
        if sxp < ix:
            u = (sxp - lens_pt[0]) / (itip[0] - lens_pt[0])
            y = lens_pt[1] + (itip[1] - lens_pt[1]) * u
            ray2d(dr, [tip, lens_pt, (sxp, lens_pt[1] if horizontal else y)], 1.0)
        else:
            ray2d(dr, [tip, lens_pt, (ix, lens_pt[1]) if horizontal else itip], 1.0)
            if sxp > ix + 4:
                u = (sxp - lens_pt[0]) / (itip[0] - lens_pt[0])
                y = lens_pt[1] + (itip[1] - lens_pt[1]) * u
                ex, ey = sxp, (lens_pt[1] if horizontal else y)
                if ey > 578.0 and ey > itip[1]:
                    ex = itip[0] + (sxp - itip[0]) * (578.0 - itip[1]) / (ey - itip[1])
                    ey = 578.0
                ray2d(dr, [itip, (ex, ey)], 0.35, head=False)

    post((lx, tip[1]))                    # parallel ray -> through F'
    post((lx, CY))                        # centre ray, straight
    slope = (CY - tip[1]) / ((lx - FL) - ox)
    ylens = tip[1] + slope * (lx - ox)
    post((lx, ylens), horizontal=True)    # focal ray -> parallel out
    dr.rectangle([sxp - 5, 240, sxp + 5, 575], fill=(20, 20, 27, 255),
                 outline=_a(EDGE, 1.0), width=2)
    y_s = tip[1] + (itip[1] - tip[1]) * (sxp - ox) / (ix - ox)
    if sharp > 0.75:
        arrow_down(dr, sxp, CY, ih, GOLD, 1.0)
    else:
        glay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        arrow_down(ImageDraw.Draw(glay), sxp, CY,
                   min(168.0, max(20.0, y_s - CY)),
                   GOLD, 0.42 + 0.30 * sharp)
        lay.alpha_composite(glay.filter(ImageFilter.GaussianBlur(5)))
    arrow_up(dr, ox, CY, OH, FG, 1.0)
    im.alpha_composite(lay)
    text_a(im, (110, 84), "Real images — the light actually arrives", f_big,
           FG, hdr_gate(t))
    text_a(im, (ox, CY + 34), "Object", f_sm, MUT, 1.0, anchor="mm")
    text_a(im, (sxp + 18, 300), "Screen", f_sm, MUT, 1.0, anchor="lm")
    if sa > 0.01:
        text_a(im, (800, 208), "Biconvex lens", F(FB, 26),
               (200, 220, 255), sa, anchor="mm")
    if t >= A[2]:
        text_a(im, (830, 252), "Upside down — and real", f_lab,
               CYAN, ease((t - A[2]) / 0.6), anchor="mm")
    if t >= A[4]:
        _paste_band(im, ease((t - A[4]) / 0.6))
        _band_fit(im, 610, "That is the whole of photography — a dark box, a sensor where the image lands",
                  ease((t - A[4]) / 0.6))
    if t >= A[6]:
        text_a(im, (W / 2, 144), "Focusing means sliding the lens — chasing where the light agrees to land",
               f_lab, FG, ease((t - A[6]) / 0.6), anchor="mm")
    if t >= A[7]:
        text_a(im, (W / 2, 176), "Thrown far, the image is enormous — caught close, a miniature",
               f_sm, MUT, ease((t - A[7]) / 0.6), anchor="mm")
    return im


# ==================================================================
# BEAT 2 — The Magnifier: An Image That Isn't There
# ==================================================================
CAM_MAIN2 = ((0.1, 1.35, 7.6), (0.0, -0.10, 0.0), 50.0)
CAM_CLOSE2 = ((-0.7, 1.05, 5.9), (-0.25, -0.05, 0.0), 50.0)


def beat2(t):
    A = anchors(2)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    _PANEL_FRAME[0] = True
    # S7 exit: everything tied to the construction fades out from
    # A[6], complete within 1.5 s; the Next line then stands alone.
    cf = 1.0 - ease((t - A[6]) / 1.5) if t >= A[6] else 1.0
    CY = 400.0; LX = 660.0; OX = 500.0; OH = 52.0; FOC = 256.0
    tip = (OX, CY - OH)
    VX = 233.0; VTIP = CY - 139.0
    im = PANEL_BG.copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(lay)
    draw_axis(dr, cf)
    # parent spheres: S1 setup only, gone before the rays enter
    sa = ease(t / 0.8) * (1 - ease((t - 3.4) / 0.8))
    if sa > 0.01 and cf > 0.01:
        draw_parent_spheres(lay, dr, LX, CY, sa * cf)
    draw_biconvex(dr, LX, CY, cf)
    # S4 screen slide (in at A[3], out by A[4])
    slide = 0.0; scr_x = None
    if t >= A[3]:
        slide = ease((t - A[3]) / 1.2) * (1 - ease((t - (A[4] - 1.2)) / 1.2))
        if slide > 0.02:
            scr_x = 1150.0 - 250.0 * slide
    # S2: two principal rays, solid gold, still spreading
    if t >= A[1]:
        ra = ease((t - A[1]) / 0.6) * cf
        end_x = 1020.0
        if scr_x is not None:
            end_x = min(end_x, scr_x)
        y_par = tip[1] + (CY - tip[1]) / FOC * (end_x - LX)
        y_cen = tip[1] + (CY - tip[1]) / (LX - OX) * (end_x - OX)
        ray2d(dr, [tip, (LX, tip[1]), (end_x, y_par)], ra)
        ray2d(dr, [tip, (end_x, y_cen)], ra)
    # S3: cyan dashed back-projections + dashed virtual arrow
    if t >= A[2]:
        va = ease((t - A[2]) / 0.8) * cf
        if va > 0.01:
            dashed(dr, (LX, tip[1]), (VX, VTIP), _a(CYAN, va), width=5, dash=16, gap=12)
            dashed(dr, (LX, CY), (VX, VTIP), _a(CYAN, va), width=5, dash=16, gap=12)
            dashed(dr, (VX, CY), (VX, VTIP), _a(CYAN, va), width=6, dash=16, gap=12)
            dr.line([(VX, VTIP), (VX - 10, VTIP + 16)], fill=_a(CYAN, va), width=5)
            dr.line([(VX, VTIP), (VX + 10, VTIP + 16)], fill=_a(CYAN, va), width=5)
    # S3: the eye fades in mid-sentence (~A[2]+7 s)
    ea = ease((t - (A[2] + 7.0)) / 0.8) * cf if t >= A[2] + 7.0 else 0.0
    if ea > 0.01:
        dr.ellipse([990, 410, 1110, 520], outline=_a(FG, ea), width=5)
        dr.ellipse([999, 439, 1051, 491], outline=_a(CYAN, ea), width=4)
        dr.ellipse([1019, 459, 1031, 471], fill=_a(FG, ea))
    # S4: screen bar + diffuse wash where the cone hits it
    if scr_x is not None and cf > 0.01:
        dr.rectangle([scr_x - 5, 300, scr_x + 5, 540],
                     fill=(20, 20, 27, int(255 * cf)), outline=_a(EDGE, cf), width=2)
        wash = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(wash).ellipse([scr_x - 8, 392, scr_x + 8, 483],
                                     fill=(255, 232, 170, int(170 * slide * cf)))
        lay.alpha_composite(wash.filter(ImageFilter.GaussianBlur(6)))
    arrow_up(dr, OX, CY, OH, FG, cf)
    fa = ease((t - 4.2) / 0.6) * cf
    if fa > 0.01:
        fmark2(lay, dr, LX - FOC, CY, fa)
        fmark2(lay, dr, LX + FOC, CY, fa)
    im.alpha_composite(lay)
    # ---- text layer (existing wording/anchors, construction aside) ----
    text_a(im, (110, 84), "Closer than the focal point — the answer changes",
           f_big, FG, hdr_gate(t) * cf)
    text_a(im, (LX, 208), "Biconvex lens", F(FB, 26), (200, 220, 255),
           cf, anchor="mm")
    text_a(im, (OX, 478), "Object — inside the focal length", f_sm, MUT,
           cf, anchor="mm")
    if t >= A[2]:
        text_a(im, (300, 530), "Virtual image — upright, larger", f_sm,
               CYAN, ease((t - A[2]) / 0.8) * cf, anchor="mm")
    if ea > 0.01:
        text_a(im, (1050, 385), "The eye", f_sm, MUT, ea, anchor="mm")
    if scr_x is not None:
        text_a(im, (scr_x, 562), "Screen", f_sm, MUT, slide * cf, anchor="mm")
    if t >= A[3]:
        text_a(im, (W / 2, 144), "No screen can catch it — the light never goes there",
               f_lab, GOLD, ease((t - A[3]) / 0.6) * cf, anchor="mm")
    if t >= A[5]:
        ba = ease((t - A[5]) / 0.6) * cf
        if ba > 0.01:
            _paste_band(im, ba)
            _band_fit(im, 610, "Real, where the light actually lands — virtual, where it only seems to come from", ba)
    if t >= A[6]:
        text_a(im, (W / 2, 360), "Next — the lens turned inside out", f_lab,
               MUT, ease((t - A[6] - 0.9) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "land"):
        render(1, beat1); render(2, beat2)
    # Landscape only: the portrait cut is derived from the landscape
    # segments in build_umbrella.py (blurred pad), as in the
    # angle-of-view file. (The old render_port entry point never
    # existed in this file; the "port" branch crashed every full
    # build — removed Dec 28, 2026 during the cinematic redo.)
    print("CLIPS DONE")
