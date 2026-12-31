"""Animated clips for the Lens Aberration episode — What is Lens Aberration? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
the same day (Ep48). Four beats rendered at FULL segment length
(no looping in the build), 30 fps true unique frames, timed from
the ASR sentence anchors in timings.json.

3D UPGRADE (owner direction, Dec 27, 2026): every flat diagram
is replaced by a genuine numpy 3D renderer (see the 3D core
below): a real biconvex glass solid with Snell refraction at its
spherical surfaces and a wavelength-dependent index, imaging
real 3D test scenes onto sensor planes. The aberrations are
rendered from the geometry, never drawn: spherical aberration
as traced marginal rays crossing short of the paraxial focus
onto a sensor disc at the circle of least confusion; chromatic
aberration as the focus splitting by wavelength plus a traced
lateral twin; coma, astigmatism (sphere + cylinder element),
field curvature and distortion (chief-ray mappings through two
stop positions) as traced fans in the four panels; and an
achromatic doublet whose crown/flint surfaces bring red and
blue to one traced focus. Beat 1 opens on the lens imaging a
grid of lights that falls apart toward the edges of its sensor.
Beat 2 opens on the traced backlit-branches photograph, fringe
and all. No aberration COUNT is printed anywhere (the draft's
count is presentational, not canonical — the owner's flag).
All on-screen text, chips, bands, gating and timings are
unchanged from the 2D version — visuals only.

PHOTO REWORK (owner direction, Dec 31, 2026): "you show patterns
but it'd be real useful if you could show the aberrations on a
photograph or an image." The traced test scenes (grid of lights,
spoked-wheel chart, line grids) are replaced by ONE photograph —
clips/plate-photo.jpg, a dusk street plate — carried through
beats 1-3, with each aberration applied to it as an honest
image-space simulation (see photo_demos.py): spherical PSF on
the full frame in beat 1, longitudinal + lateral chromatic in
beat 2, coma / astigmatism / field curvature / distortion in
beat 3's panels. The 2D constructions stay where they explain
the mechanism (the ray fans, the doublet). Narration, timings,
chips and bands are untouched — no line named a pattern visual
(the backlit branch and the spoked wheel are both IN the
photograph). The traced-scene generators below are retired in
place; photo_demos.py is the live path.

PIL + numpy + stdlib only (the Mac build must run this).
"""

import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import photo_demos as pd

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
TAIL_PAD = {1: 0.52, 2: 0.29, 3: 0.24}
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
_CINE_PLATE = os.path.join(CLIPS, "plate-branches.mp4")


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
        # 2D CONSTRUCTION STANDARD (Dec 28, 2026): constructions sit
        # on the clean dark panel -- no plate composite. Since the
        # Dec 31, 2026 photo rework the beat-1 opening IS the
        # photograph itself, so the old _cine plate composite is
        # gone too: every beat renders exactly what its function
        # draws.
        fr = fn(k / FPS)
        fr.save(os.path.join(fd, f"{k:04d}.png"))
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


def tw(font, text):
    return _scratch.textlength(text, font=font)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)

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



# ==================================================================
# 2D CONSTRUCTION HELPERS (optics-2d standard, Dec 28, 2026)
# True-profile lenses from circular arcs on the clean dark panel.
# ==================================================================
GLASS = (120, 170, 255); GLASS_EDGE = (200, 220, 255)
PANEL_BG = (10, 10, 14)


def _dashed_line(dr, pts, fill, width=4, dash=16, gap=12):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        if L < 1:
            continue
        s = 0.0
        while s < L:
            e = min(L, s + dash)
            dr.line([(x0 + (x1 - x0) * s / L, y0 + (y1 - y0) * s / L),
                     (x0 + (x1 - x0) * e / L, y0 + (y1 - y0) * e / L)],
                    fill=fill, width=width)
            s += dash + gap


def _dashed_circle(dr, cx, cy, r, fill, width=4, dash=18, gap=13):
    steps = max(72, int(2 * math.pi * r / 6))
    pts = [(cx + r * math.cos(2 * math.pi * i / steps),
            cy + r * math.sin(2 * math.pi * i / steps)) for i in range(steps + 1)]
    _dashed_line(dr, pts, fill, width=width, dash=dash, gap=gap)


def _axis2d(dr, cy, x0=70, x1=1210, alpha=1.0):
    col = mix(PANEL_BG, MUT, alpha)
    dr.line([(x0, cy), (x1, cy)], fill=col, width=3)
    dr.polygon([(x1, cy), (x1 - 14, cy - 6), (x1 - 14, cy + 6)], fill=col)


def _lens_profile(cx, cy, height=320, thick=90):
    """Biconvex outline sampled from two circular arcs.
    Returns (pts, R, half_t): R = parent-sphere radius of each
    surface, centre of the front surface at cx + (R - half_t)."""
    h = height / 2.0; ht = thick / 2.0
    R = (h * h + ht * ht) / (2 * ht)
    pts = []
    for cx_s, sgn in ((cx - ht + R, -1),):
        pass
    # front (left) surface: circle centred at (cx - ht + R, cy)
    ccx = cx - ht + R
    amax = math.asin(h / R)
    for i in range(25):
        a = -amax + 2 * amax * i / 24
        pts.append((ccx - R * math.cos(a), cy + R * math.sin(a)))
    # back (right) surface: circle centred at (cx + ht - R, cy),
    # traversed bottom -> top so the outline never chords across
    ccx2 = cx + ht - R
    for i in range(25):
        a = -amax + 2 * amax * i / 24
        pts.append((ccx2 + R * math.cos(a), cy - R * math.sin(a)))
    return pts, R, ht


def _draw_lens(im, dr, cx, cy, height=320, thick=90, alpha=1.0):
    pts, R, ht = _lens_profile(cx, cy, height, thick)
    if alpha > 0.01:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        ld.polygon(pts, fill=GLASS + (int(95 * alpha),))
        lay2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld2 = ImageDraw.Draw(lay2)
        ld2.line(pts + [pts[0]], fill=GLASS_EDGE + (255,), width=6, joint="curve")
        im.alpha_composite(lay); im.alpha_composite(lay2)
        dr = ImageDraw.Draw(im)
        # textbook symbol: outward arrowheads at the rim ends
        for sgn in (-1, 1):
            y = cy + sgn * (height / 2.0)
            dr.polygon([(cx, y + sgn * 16), (cx - 9, y), (cx + 9, y)],
                       fill=mix(PANEL_BG, GLASS_EDGE, alpha))
    return dr, R, ht


def _ray2d(dr, pts, col, alpha=1.0):
    if alpha <= 0.01:
        return
    glow = mix(PANEL_BG, col, alpha * 0.35)
    dr.line(pts, fill=glow, width=12)
    dr.line(pts, fill=mix(PANEL_BG, col, alpha), width=6)
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    ang = math.atan2(y1 - y0, x1 - x0)
    for da in (2.7, -2.7):
        dr.line([(x1, y1), (x1 + 13 * math.cos(ang + da),
                            y1 + 13 * math.sin(ang + da))],
                fill=mix(PANEL_BG, col, alpha), width=5)


def _fmark2d(im, dr, x, cy, alpha=1.0, col=FG):
    c = mix(PANEL_BG, col, alpha)
    dr.line([(x, cy - 9), (x, cy + 9)], fill=c, width=4)
    text_a(im, (x, cy + 26), "F", F(FR, 24), col, alpha, anchor="mm")


def _fan2d(dr, cx, cy, heights, focus_x, x_in=90, x_out=1060,
           col=GOLD, alpha=1.0):
    """Parallel rays from x_in, straight to the lens plane, then
    bent to (focus_x, cy), continuing to x_out."""
    for h in heights:
        fx = focus_x(h) if callable(focus_x) else focus_x
        y1 = cy + h
        pts = [(x_in, y1), (cx, y1)]
        if abs(fx - cx) > 1:
            slope = (cy - y1) / (fx - cx)
            pts.append((x_out, cy + slope * (x_out - fx)))
        else:
            pts.append((x_out, y1))
        _ray2d(dr, pts, col, alpha)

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
               _fit_font(FB, 30, title, max_w), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")




# ==================================================================
# 3D UPGRADE (owner direction, Dec 27, 2026): every flat diagram in
# this episode is replaced by a genuine numpy 3D renderer in the
# scattering / convex-lens pattern — half-res HDR, tone-mapped,
# text/chips drawn at full resolution afterwards. The lens is a
# real biconvex solid (intersection of two spheres, RS = 2.0,
# half-thickness 0.30) and every ray is traced through both
# spherical surfaces with Snell's law. Dispersion is a
# wavelength-dependent index (Cauchy-style, exaggerated for
# legibility: n = 1.72 / 1.52 / 1.36 for blue / green / red in the
# chromatic beats, 1.60 / 1.52 / 1.45 in the opening), so the
# aberrations EMERGE from the geometry: spherical aberration is
# the traced marginal rays crossing short of the paraxial focus,
# the sensor discs are accumulated ray hits on a sensor plane,
# coma / astigmatism / field curvature / distortion are traced
# fans and chief-ray mappings (astigmatism through a real
# sphere + cylinder element), and the achromatic doublet is a
# true three-surface crown/flint trace whose red and blue foci
# coincide because the geometry makes them. No aberration is
# drawn as a fake overlay. All on-screen text, chips, bands,
# gating and timings are unchanged from the 2D version — visuals
# only. PIL + numpy + stdlib only (the Mac build runs this).
# ==================================================================
RW, RH = 640, 360
RS = 2.0                       # spherical surface radius (singlet)
HALF_T = 0.30                  # half the centre thickness
C_OFF = RS - HALF_T            # sphere-centre offset along the axis
APERT = math.sqrt(RS * RS - C_OFF * C_OFF)   # aperture half-height
N_G = 1.52
N_B, N_R = 1.72, 1.36          # exaggerated dispersion (chromatic beats)
N_B_OP, N_R_OP = 1.60, 1.45    # opening dispersion (milder)
LBLUE = (110, 150, 255)
LGREEN = (110, 220, 130)
LRED = (255, 92, 80)

from PIL import ImageFilter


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


def _side_cam(scale, lens_sx, cy=390.0):
    """Side view of the axis plane (z = 0): world origin projects
    to (lens_sx, cy) and one world unit spans `scale` pixels.
    Derived from the _Cam projection equations (fov 50)."""
    D = 772.0 / scale
    cx0 = (640.0 - lens_sx) / scale
    camy = (cy - 360.0) / scale
    return _Cam((cx0, camy, D), (cx0, camy, 0.0), 50.0)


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


# ------------------------------------------------------------------
# Scalar ray tracing (the bundle rays + the sensor accumulations)
# ------------------------------------------------------------------
def _sph_hit(org, dirv, cen, R):
    oc = org - cen
    b = float(dirv @ oc)
    cc = float(oc @ oc) - R * R
    disc = b * b - cc
    if disc <= 0:
        return None
    sq = math.sqrt(disc)
    return (-b - sq, -b + sq)


def _refract(I, N, eta):
    cosi = -float(I @ N)
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    if k < 0:
        return None
    return eta * I + (eta * cosi - math.sqrt(k)) * N


def _trace(org, dirv, n=N_G, R=RS, c_off=C_OFF, extend=11.0):
    """Trace one ray through the biconvex solid (intersection of
    two spheres of radius R centred at +/-c_off on the axis).
    Returns (points, out_dir)."""
    org = np.asarray(org, np.float64)
    dirv = np.asarray(dirv, np.float64)
    dirv = dirv / np.linalg.norm(dirv)
    cenA = np.array([c_off, 0, 0], np.float64)
    cenB = np.array([-c_off, 0, 0], np.float64)
    hA = _sph_hit(org, dirv, cenA, R)
    hB = _sph_hit(org, dirv, cenB, R)
    if hA is None or hB is None:
        return [org, org + dirv * extend], dirv
    t_in = max(hA[0], hB[0])
    t_out_max = min(hA[1], hB[1])
    if t_in <= 0 or t_in >= t_out_max:
        return [org, org + dirv * extend], dirv
    cen_in = cenA if hA[0] >= hB[0] else cenB
    p_in = org + dirv * t_in
    n_in = (p_in - cen_in) / R
    d_in = _refract(dirv, n_in, 1.0 / n)
    if d_in is None:
        return [org, org + dirv * extend], dirv
    best = None
    for cen in (cenA, cenB):
        h = _sph_hit(p_in, d_in, cen, R)
        if h is not None and h[1] > 1e-4 and (best is None or h[1] < best[0]):
            best = (h[1], cen)
    if best is None:
        return [org, p_in], d_in
    p_out = p_in + d_in * best[0]
    n_out = (p_out - best[1]) / R
    d_out = _refract(d_in, -n_out, n)
    if d_out is None:
        d_out = d_in - 2 * float(d_in @ n_out) * n_out
    return [org, p_in, p_out, p_out + d_out * extend], d_out


def _focus_x(n=N_G, h=0.05, R=RS, c_off=C_OFF):
    pts, d = _trace(np.array([-6.0, h, 0.0]), np.array([1.0, 0, 0]),
                    n, R, c_off)
    p = pts[-2]
    if abs(d[1]) < 1e-9:
        return 99.0
    s = -p[1] / d[1]
    return float(p[0] + d[0] * s)


FOCAL = _focus_x()


def _plane_hit(pts, d, x_plane):
    """Point where the traced ray (exit point pts[-2], dir d)
    crosses the sensor plane x = x_plane; None if it never does."""
    p = pts[-2]
    if abs(d[0]) < 1e-9:
        return None
    s = (x_plane - p[0]) / d[0]
    if s < 0:
        return None
    return p + d * s


# ------------------------------------------------------------------
# Generic sequential-surface tracer (doublet + astigmatic element)
# Surfaces: ("sph", cen, R, vertex_x, n_after) or
#           ("cyl", cen_xz, R, vertex_x, n_after) — cylinder axis
#           along Y, curved in the (x, z) plane.
# ------------------------------------------------------------------
def _trace_surfaces(org, dirv, surfaces, apert=1.35, extend=11.0):
    org = np.asarray(org, np.float64)
    dirv = np.asarray(dirv, np.float64)
    dirv = dirv / np.linalg.norm(dirv)
    pts = [org.copy()]
    n_cur = 1.0
    for surf in surfaces:
        kind = surf[0]
        best = None
        if kind == "tor":
            _, vx, Ry, Rz, n_after = surf
            def _F(p):
                if abs(p[1]) >= Ry or abs(p[2]) >= Rz:
                    return None
                sag = (Ry - math.sqrt(Ry * Ry - p[1] * p[1])) \
                    + (Rz - math.sqrt(Rz * Rz - p[2] * p[2]))
                return p[0] - vx + sag
            t0, f0 = 0.02, None
            p0 = org + dirv * t0
            f0 = _F(p0)
            tt = t0
            bracket = None
            for k in range(1, 240):
                tt = t0 + k * 0.02
                pk = org + dirv * tt
                fk = _F(pk)
                if fk is None:
                    f0 = None
                    continue
                if f0 is not None and (fk < 0) != (f0 < 0):
                    bracket = (tt - 0.02, tt)
                    break
                f0 = fk
            if bracket is None:
                return pts, dirv, False
            lo, hi = bracket
            for _ in range(40):
                mid = 0.5 * (lo + hi)
                fm = _F(org + dirv * mid)
                flo = _F(org + dirv * lo)
                if fm is None or flo is None:
                    break
                if (fm < 0) != (flo < 0):
                    hi = mid
                else:
                    lo = mid
            t = 0.5 * (lo + hi)
            p = org + dirv * t
            if math.hypot(p[1], p[2]) > 1.15:
                return pts, dirv, False
            gy = p[1] / math.sqrt(max(Ry * Ry - p[1] * p[1], 1e-6))
            gz = p[2] / math.sqrt(max(Rz * Rz - p[2] * p[2], 1e-6))
            N = np.array([1.0, gy, gz])
            N = N / np.linalg.norm(N)
            best = (t, p, N)
        elif kind == "sph":
            _, cen, R, vx, n_after = surf
            for t in _sph_hit(org, dirv, cen, R) or ():
                if t <= 1e-4:
                    continue
                p = org + dirv * t
                if abs(p[0] - vx) > 0.9 or math.hypot(p[1], p[2]) > apert:
                    continue
                if best is None or t < best[0]:
                    best = (t, p, (p - cen) / R)
        else:
            _, cxz, R, vx, n_after = surf
            o2 = np.array([org[0] - cxz[0], org[2] - cxz[1]])
            d2 = np.array([dirv[0], dirv[2]])
            b = float(d2 @ o2)
            cc = float(o2 @ o2) - R * R
            disc = b * b - cc
            if disc <= 0:
                return pts, dirv, False
            sq = math.sqrt(disc)
            for t in (-b - sq, -b + sq):
                if t <= 1e-4:
                    continue
                p = org + dirv * t
                if abs(p[0] - vx) > 0.9 or abs(p[1]) > apert:
                    continue
                N = np.array([p[0] - cxz[0], 0.0, p[2] - cxz[1]]) / R
                if best is None or t < best[0]:
                    best = (t, p, N)
        if best is None:
            return pts, dirv, False
        t, p, N = best
        if float(dirv @ N) > 0:
            N = -N
        dn = _refract(dirv, N, n_cur / n_after)
        if dn is None:
            return pts, dirv, False
        pts.append(p.copy())
        org, dirv, n_cur = p, dn, n_after
    pts.append(org + dirv * extend)
    return pts, dirv, True


# Achromatic doublet (beat 4): crown front R 2.2, cemented
# interface R -2.0, flint back R -2.2; crown low-dispersion,
# flint high-dispersion negative. Traced red and blue foci
# coincide (spread < 0.05 world units); green sits a hair off.
CROWN_N = {"R": 1.514, "G": 1.519, "B": 1.528}
FLINT_N = {"R": 1.700, "G": 1.728, "B": 1.770}
_DB_XF, _DB_XI, _DB_XB = -0.465, 0.185, 0.465


def _doublet_surfaces(col):
    return [
        ("sph", np.array([_DB_XF + 2.2, 0, 0.]), 2.2, _DB_XF, CROWN_N[col]),
        ("sph", np.array([_DB_XI - 2.0, 0, 0.]), 2.0, _DB_XI, FLINT_N[col]),
        ("sph", np.array([_DB_XB - 2.2, 0, 0.]), 2.2, _DB_XB, 1.0),
    ]


def _trace_doublet(org, dirv, col, extend=11.0):
    pts, d, ok = _trace_surfaces(org, dirv, _doublet_surfaces(col),
                                 apert=1.35, extend=extend)
    return pts, d


# ------------------------------------------------------------------
# Vectorised camera-ray shading of a two-sphere solid
# ------------------------------------------------------------------
def _lens_shade(org, d, R1, cen1, R2, cen2, n):
    def sph(cen, R):
        oc = org - cen
        b = np.einsum('ijk,k->ij', d, oc.astype(np.float32))
        cc = float(oc @ oc) - R * R
        disc = b * b - cc
        sq = np.sqrt(np.maximum(disc, 0))
        return -b - sq, -b + sq, disc

    tnA, tfA, dA = sph(cen1, R1)
    tnB, tfB, dB = sph(cen2, R2)
    t_in = np.maximum(tnA, tnB)
    t_far = np.minimum(tfA, tfB)
    hit = (dA > 0) & (dB > 0) & (t_in > 0.05) & (t_in < t_far)
    P = org[None, None, :] + d * np.maximum(t_in, 0)[..., None]
    cen_in = np.where((tnA >= tnB)[..., None], cen1[None, None, :],
                      cen2[None, None, :])
    R_in = np.where((tnA >= tnB), np.float32(R1), np.float32(R2))
    N = (P - cen_in) / R_in[..., None]
    V = -d
    ndv = np.clip(np.einsum('ijk,ijk->ij', N, V), 0, 1)
    fres = 0.04 + 0.96 * np.power(1.0 - ndv, 5.0)
    eta = np.float32(1.0 / n)
    cosi = ndv
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    td = eta * d + (eta * cosi - np.sqrt(np.maximum(k, 0)))[..., None] * N

    def sph_from(P0, dv, cen, R):
        oc = P0 - cen[None, None, :]
        b = np.einsum('ijk,ijk->ij', dv, oc)
        cc = np.einsum('ijk,ijk->ij', oc, oc) - R * R
        disc = b * b - cc
        sq = np.sqrt(np.maximum(disc, 0))
        return -b + sq, disc

    tf1, dd1 = sph_from(P, td, cen1, R1)
    tf2, dd2 = sph_from(P, td, cen2, R2)
    use1 = (tf1 > 1e-3) & ((tf1 <= tf2) | (tf2 <= 1e-3))
    t_exit = np.where(use1, tf1, tf2)
    cen_out = np.where(use1[..., None], cen1[None, None, :],
                       cen2[None, None, :])
    R_out = np.where(use1, np.float32(R1), np.float32(R2))
    P2 = P + td * np.maximum(t_exit, 0)[..., None]
    N2 = (P2 - cen_out) / R_out[..., None]
    eta2 = np.float32(n)
    cosi2 = np.clip(np.einsum('ijk,ijk->ij', td, N2), 0, 1)
    k2 = 1.0 - eta2 * eta2 * (1.0 - cosi2 * cosi2)
    tir = k2 < 0
    td_out = eta2 * td - (eta2 * cosi2
                          - np.sqrt(np.maximum(k2, 0)))[..., None] * N2
    refl_in = td - 2.0 * np.einsum('ijk,ijk->ij', td, N2)[..., None] * N2
    td_out = np.where(tir[..., None], refl_in, td_out)
    td_out = td_out / np.maximum(
        np.linalg.norm(td_out, axis=2, keepdims=True), 1e-6)
    Rr = 2.0 * ndv[..., None] * N - V
    Rr = Rr / np.maximum(np.linalg.norm(Rr, axis=2, keepdims=True), 1e-6)
    env_r = _env(Rr)
    spec = np.power(np.clip(np.einsum('ijk,k->ij', Rr, _SUN), 0, 1), 90.0)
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
    return hit, col.astype(np.float32), alpha.astype(np.float32), td_out


_MOTE_RNG = np.random.RandomState(4301)
_MOTES = []
for _ in range(90):
    _MOTES.append((_MOTE_RNG.uniform(-6.5, 6.5), _MOTE_RNG.uniform(-2.4, 2.6),
                   _MOTE_RNG.uniform(-1.8, 1.8), _MOTE_RNG.uniform(0, 6.28),
                   _MOTE_RNG.uniform(0.3, 1.0)))

_BASE_CACHE = {}


def _scene_base(cam, solid, n, C0, focal_pt):
    """Env + floor + glass for a fixed camera/solid — cached, since
    most phases hold the camera still and only the traced bundle,
    glows and sensor stamps animate on top."""
    R1, off1, R2, off2 = solid
    key = (tuple(np.round(cam.pos, 2)), tuple(np.round(cam.fwd, 3)),
           cam.tanf, R1, off1, R2, off2, n,
           tuple(np.round(C0, 2)), tuple(np.round(focal_pt, 2)))
    if key in _BASE_CACHE:
        return _BASE_CACHE[key]
    org = cam.pos.astype(np.float64)
    d = cam.rays()
    hdr = _env(d)
    tfloor = (-2.60 - org[1]) / np.where(np.abs(d[..., 1]) < 1e-6, 1e-6,
                                         d[..., 1])
    Pf = org[None, None, :] + d * tfloor[..., None]
    Lv = focal_pt[None, None, :] - Pf
    dist = np.sqrt(np.sum(Lv * Lv, axis=2)) + 1e-4
    diff = np.clip(Lv[..., 1] / dist, 0, 1) / (1.0 + dist * dist * 0.22)
    pool = (diff * 1.1)[..., None] \
        * np.asarray((1.0, 0.80, 0.45), np.float32)[None, None, :]
    shad = np.exp(-(((Pf[..., 0] - C0[0]) ** 2) / 2.6
                    + ((Pf[..., 2] - C0[2]) ** 2) / 0.9))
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
    cen1 = (C0 + np.array([off1, 0, 0])).astype(np.float32)
    cen2 = (C0 + np.array([off2, 0, 0])).astype(np.float32)
    hit, gcol, galpha, td_out = _lens_shade(
        cam.pos, d, R1, cen1, R2, cen2, np.float32(n))
    through = _env(td_out) * np.asarray((0.82, 0.92, 1.05), np.float32)
    lens_col = through * (1 - galpha[..., None]) + gcol
    hdr = np.where(hit[..., None], lens_col, hdr)
    if len(_BASE_CACHE) > 24:
        _BASE_CACHE.clear()
    _BASE_CACHE[key] = hdr
    return hdr


_GLOW_CACHE = {}


def _render_scene(cam, t, ray_specs, solid=(RS, C_OFF, RS, -C_OFF),
                  n=N_G, C0=(0.0, 0.0, 0.0), tracer=None,
                  focal_pt=None, focal_glow=1.0, sensor_x=None,
                  exposure=1.12, cache_key=None):
    """One 3D frame: cached base (env/floor/glass) + per-frame
    traced bundle glow, bend stamps, dust, focal glow, sensor-plane
    hit accumulation and crisp full-res ray cores. ray_specs carry
    their own trace via tracer(org, dir, spec) -> (pts, dir); the
    default tracer is the singlet solid at the spec's index
    spec.get('n', n). A spec with 'stop' set is clipped when its
    entry height exceeds the stop (the stopping-down beat)."""
    C0 = np.asarray(C0, np.float64)
    if focal_pt is None:
        focal_pt = C0 + np.array([FOCAL, 0, 0])
    hdr = _scene_base(cam, solid, n, C0, focal_pt).copy()
    info = {"polys": [], "focal_xy": None, "sensor_hits": []}
    # Glow is accumulated into three layers (base / cos / sin of the
    # pulse phase) so a static camera+ bundle — most phases — is
    # built once and cached; per frame the layers recombine with
    # the travelling pulse. Identical math to stamping per frame.
    layers = _GLOW_CACHE.get(cache_key) if cache_key is not None else None
    build = layers is None
    if build:
        layers = (np.zeros((RH, RW, 3), np.float32),
                  np.zeros((RH, RW, 3), np.float32),
                  np.zeros((RH, RW, 3), np.float32))
    G, Gc, Gs = layers
    for spec in ray_specs:
        if tracer is not None:
            pts, d_out = tracer(spec["origin"], spec["dir"], spec)
        else:
            pts, d_out = _trace(spec["origin"], spec["dir"],
                                spec.get("n", n), extend=spec.get("extend", 11.0))
        colf = tuple(c / 255.0 for c in spec["color"])
        proj = [cam.project(p) for p in pts]
        info["polys"].append((proj, spec))
        if not build:
            if sensor_x is not None:
                hitp = _plane_hit(pts, d_out, sensor_x)
                if hitp is not None:
                    info["sensor_hits"].append((hitp, spec))
            continue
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
                ph = (arc + seglen * u) * 0.055
                wgt = spec["alpha"] * 0.16
                _stamp(G, x / 2, y / 2, spec.get("width", 4), colf, wgt)
                _stamp(Gc, x / 2, y / 2, spec.get("width", 4), colf,
                       wgt * math.cos(ph))
                _stamp(Gs, x / 2, y / 2, spec.get("width", 4), colf,
                       wgt * math.sin(ph))
            arc += seglen
        for p in pts[1:-1]:
            pp = cam.project(p)
            if pp:
                _stamp(G, pp[0] / 2, pp[1] / 2, 5, colf,
                       spec["alpha"] * 0.30)
        if sensor_x is not None:
            hitp = _plane_hit(pts, d_out, sensor_x)
            if hitp is not None:
                info["sensor_hits"].append((hitp, spec))
                pp = cam.project(hitp)
                if pp:
                    _stamp(G, pp[0] / 2, pp[1] / 2,
                           spec.get("sensor_r", 7), colf,
                           spec["alpha"] * spec.get("sensor_gain", 0.5))
    if build and cache_key is not None:
        if len(_GLOW_CACHE) > 48:
            _GLOW_CACHE.clear()
        _GLOW_CACHE[cache_key] = layers
    glow = G * 0.78 + 0.34 * (Gs * math.cos(t * 7.0)
                              - Gc * math.sin(t * 7.0))
    for (mx, my, mz, ph, zz) in _MOTES:
        pp = cam.project((mx + 0.25 * math.sin(0.11 * t + ph),
                          my + 0.20 * math.cos(0.09 * t + ph * 1.7), mz))
        if pp:
            _stamp(glow, pp[0] / 2, pp[1] / 2, 2, (0.55, 0.65, 0.85),
                   0.05 * zz)
    hdr = hdr + glow
    if focal_glow > 0.003:
        pp = cam.project(focal_pt)
        if pp:
            info["focal_xy"] = (pp[0], pp[1])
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


def _bundle(offsets, color=GOLD, alpha=1.0, width=4, n=None,
            origin_x=-7.0, sensor_gain=None, sensor_r=None):
    specs = []
    for (a, b) in offsets:
        s = {"origin": np.array([origin_x, a, b], np.float64),
             "dir": np.array([1.0, 0, 0]), "color": color,
             "alpha": alpha, "width": width, "extend": 11.0}
        if n is not None:
            s["n"] = n
        if sensor_gain is not None:
            s["sensor_gain"] = sensor_gain
        if sensor_r is not None:
            s["sensor_r"] = sensor_r
        specs.append(s)
    return specs


def fmark(im, dr, x, y, label, col, alpha=1.0, dy=-26):
    dr.ellipse([x - 6, y - 6, x + 6, y + 6], fill=mix(BG, col, alpha))
    text_a(im, (x, y + dy), label, F(FB, 24), col, alpha, anchor="mm")


def _sensor_finish(arr, exposure=1.0, bg=(0.0, 0.0, 0.0)):
    """Tone-map an accumulated float sensor array to an RGB image."""
    a = np.asarray(arr, np.float32) + np.asarray(bg, np.float32)[None, None, :]
    img = 1.0 - np.exp(-np.maximum(a, 0) * exposure)
    return Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8), "RGB")


def _splat2(arr, x, y, col, gain, r=3):
    """Gaussian splat into a 2D float sensor array (x, y in px)."""
    h, w = arr.shape[:2]
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    g = np.exp(-(xx * xx + yy * yy) / (2.0 * (r / 1.7) ** 2))
    x0, y0 = int(round(x)) - r, int(round(y)) - r
    x1, y1 = x0 + 2 * r + 1, y0 + 2 * r + 1
    sx0, sy0 = max(0, -x0), max(0, -y0)
    sx1, sy1 = 2 * r + 1 - max(0, x1 - w), 2 * r + 1 - max(0, y1 - h)
    if x1 <= 0 or y1 <= 0 or x0 >= w or y0 >= h or sx1 <= sx0 or sy1 <= sy0:
        return
    arr[y0 + sy0:y0 + sy1, x0 + sx0:x0 + sx1] += \
        g[sy0:sy1, sx0:sx1, None] * (np.asarray(col, np.float32) * gain)


def _fan_hits(src, n, sensor_x, apert_samples=14, R=RS, c_off=C_OFF,
              dense=False, inner=False, stopped=False):
    """Sensor-plane hits of a fan from scene point src through the
    singlet's aperture disc (deterministic ring samples)."""
    src = np.asarray(src, np.float64)
    hits = []
    samples = [(0.0, 0.0)]
    if dense:
        rings = ((0.3, 10), (0.55, 16), (0.8, 22), (0.98, 28))
    elif stopped:
        rings = ((0.16, 6), (0.30, 8))
    elif inner:
        rings = ((0.22, 6), (0.42, 8))
    else:
        rings = ((0.45, 6), (0.75, 10), (0.98, 14))
    for ring, cnt in rings:
        for k in range(cnt):
            a = 2 * math.pi * k / cnt + ring
            samples.append((ring * APERT * math.cos(a),
                            ring * APERT * math.sin(a)))
    if dense or inner or stopped:
        apert_samples = len(samples)
    for (ay, az) in samples[:apert_samples * 2]:
        tgt = np.array([0.0, ay, az])
        d = tgt - src
        pts, dout = _trace(src, d, n, R, c_off, extend=4.0)
        hp = _plane_hit(pts, dout, sensor_x)
        if hp is not None:
            hits.append(hp)
    return hits


# ------------------------------------------------------------------
# Sensor accumulations (precomputed once, cached): every image
# below is accumulated from traced ray hits on a sensor plane —
# the aberration in it is whatever the geometry produced.
# ------------------------------------------------------------------
_SENSOR_CACHE = {}


def _opening_sensor():
    """A 5x5 grid of glowing scene points imaged through the
    singlet onto the paraxial sensor plane, per wavelength: the
    centre point lands tight, the edge points smear and fringe —
    the opening's 'image falls apart toward the edges'."""
    if "opening" in _SENSOR_CACHE:
        return _SENSOR_CACHE["opening"]
    S = 440
    arr = np.zeros((S, S, 3), np.float32)
    sc, cx, cy = 78.0, S / 2, S / 2
    for gy in (-1.8, -0.9, 0.0, 0.9, 1.8):
        for gz in (-1.8, -0.9, 0.0, 0.9, 1.8):
            src = (-6.0, gy, gz)
            for ch, n in enumerate((N_R_OP, N_G, N_B_OP)):
                col = [0.0, 0.0, 0.0]
                col[ch] = 1.0
                if ch == 1:
                    col = [0.85, 1.0, 0.85]
                for hp in _fan_hits(src, n, 2.95, apert_samples=11):
                    _splat2(arr, cx - hp[2] * sc, cy - hp[1] * sc,
                            col, 0.12, r=4)
    img = _sensor_finish(arr, exposure=1.35,
                         bg=(0.010, 0.012, 0.018))
    _SENSOR_CACHE["opening"] = img
    return img


def _branches_sensor():
    """The backlit-branches photograph, accumulated: recursive
    branch geometry in the scene plane, traced per wavelength to
    the sensor; where the colour copies disagree at a branch edge
    the purple/green fringe appears on its own."""
    if "branches" in _SENSOR_CACHE:
        return _SENSOR_CACHE["branches"]
    W2, H2 = 640, 360
    rng = np.random.RandomState(2021)
    segs = []

    def grow(p, ang, length, width, depth):
        q = (p[0] + length * math.cos(ang), p[1] + length * math.sin(ang))
        segs.append((p, q, width))
        if depth <= 0 or length < 0.35:
            return
        for da in (-0.78, -0.34, -0.10, 0.16, 0.42, 0.80):
            if rng.rand() < 0.62:
                grow(q, ang + da + rng.uniform(-0.12, 0.12),
                     length * rng.uniform(0.62, 0.78), width * 0.62,
                     depth - 1)

    grow((-0.4, -4.2), math.pi / 2 - 0.15, 3.2, 0.07, 5)
    grow((2.6, -4.2), math.pi / 2 + 0.3, 2.5, 0.06, 4)
    occ = [np.zeros((H2, W2), np.float32) for _ in range(3)]
    _kern = {}
    def _occ_stamp(ch, px, py, r, gain):
        if r not in _kern:
            yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
            _kern[r] = np.exp(-(xx * xx + yy * yy)
                              / (2.0 * (r / 1.7) ** 2)).astype(np.float32)
        g = _kern[r]
        x0, y0 = int(round(px)) - r, int(round(py)) - r
        x1, y1 = x0 + 2 * r + 1, y0 + 2 * r + 1
        sx0, sy0 = max(0, -x0), max(0, -y0)
        sx1, sy1 = 2 * r + 1 - max(0, x1 - W2), 2 * r + 1 - max(0, y1 - H2)
        if x1 <= 0 or y1 <= 0 or x0 >= W2 or y0 >= H2 or sx1 <= sx0 or sy1 <= sy0:
            return
        occ[ch][y0 + sy0:y0 + sy1, x0 + sx0:x0 + sx1] += \
            g[sy0:sy1, sx0:sx1] * gain
    sc, cx, cy = 95.0, W2 / 2, H2 * 0.52
    for (p, q, wd) in segs:
        npts = max(2, int(math.hypot(q[0] - p[0], q[1] - p[1]) / 0.13))
        r = max(1, int(wd * sc * 0.55))
        for i in range(npts + 1):
            u = i / npts
            src = (-8.5, p[1] + (q[1] - p[1]) * u, p[0] + (q[0] - p[0]) * u)
            for ch, n in enumerate((N_R_OP, N_G, N_B_OP)):
                for hp in _fan_hits(src, n, 2.82, stopped=True):
                    _occ_stamp(ch, cx - hp[2] * sc, cy - hp[1] * sc, r, 0.16)
    # blur each occlusion channel a touch (the splat radius lives in
    # the fan spread already; this just softens the sampling)
    sky = np.zeros((H2, W2, 3), np.float32)
    yy = np.linspace(0, 1, H2, dtype=np.float32)[:, None]
    xx = np.linspace(0, 1, W2, dtype=np.float32)[None, :]
    sky[..., 0] = 0.50 - 0.14 * yy + 0.10 * (1 - xx)
    sky[..., 1] = 0.54 - 0.13 * yy + 0.05 * (1 - xx)
    sky[..., 2] = 0.64 - 0.10 * yy
    out = np.zeros((H2, W2, 3), np.float32)
    for ch in range(3):
        o = Image.fromarray((np.clip(occ[ch], 0, 1) * 255).astype(np.uint8)) \
            .filter(ImageFilter.GaussianBlur(1.2))
        o = np.asarray(o, np.float32) / 255.0
        out[..., ch] = sky[..., ch] * (1.0 - np.clip(o * 1.15, 0, 1))
    img = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), "RGB")
    _SENSOR_CACHE["branches"] = img
    return img


def _lateral_sensor():
    """Beat 2's lateral twin: a grid + one bold diagonal edge,
    traced per wavelength (exaggerated dispersion indices) to a
    fixed sensor plane. Magnification differs by colour because
    the traced focal lengths do, so the copies agree at the centre
    and slide apart toward the corners."""
    if "lateral" in _SENSOR_CACHE:
        return _SENSOR_CACHE["lateral"]
    W2, H2 = 840, 410
    arr = np.zeros((H2, W2, 3), np.float32)
    sc, cx, cy = 138.0, W2 / 2, H2 / 2
    lines = []
    for gv in (-2.4, -1.6, -0.8, 0.0, 0.8, 1.6, 2.4):
        lines.append([(-6.0, gv, z) for z in np.linspace(-2.4, 2.4, 41)])
        lines.append([(-6.0, y, gv) for y in np.linspace(-2.4, 2.4, 41)])
    edge = [(-6.0, -2.6 + 5.2 * u, -2.6 + 5.2 * u) for u in np.linspace(0, 1, 48)]
    cols = ((1.0, 0.22, 0.18), (0.30, 1.0, 0.34), (0.24, 0.34, 1.0))
    for pts, gain, r in [(ln, 0.10, 3) for ln in lines] + [(edge, 0.20, 3)]:
        for src in pts:
            for ch, n in enumerate((N_R, N_G, N_B)):
                for hp in _fan_hits(src, n, 2.95, apert_samples=7):
                    _splat2(arr, cx - hp[2] * sc, cy - hp[1] * sc,
                            cols[ch], gain, r=r)
    img = _sensor_finish(arr, exposure=1.25, bg=(0.006, 0.007, 0.010)) \
        .filter(ImageFilter.GaussianBlur(1.1))
    _SENSOR_CACHE["lateral"] = img
    return img


def _img_plane(src):
    """RMS-best sensor depth for a scene point, from its paraxial
    (inner) fan — the plane the finite scene actually images to."""
    scored = []
    for xs in np.linspace(2.4, 3.8, 15):
        hits = _fan_hits(src, N_G, float(xs), inner=True)
        if len(hits) >= 8:
            scored.append((float(np.std([h[1] for h in hits])
                                 + np.std([h[2] for h in hits])), float(xs)))
    scored.sort()
    return scored[0][1] if scored else 2.95


def _coma_sensor():
    """An off-axis point's fan through the singlet, accumulated:
    the rings land at different magnifications and stack askew —
    the comet is the trace's own output."""
    if "coma" in _SENSOR_CACHE:
        return _SENSOR_CACHE["coma"]
    W2, H2 = 480, 150
    arr = np.zeros((H2, W2, 3), np.float32)
    src = (-6.0, 1.55, 0.85)
    hits = _fan_hits(src, N_G, _img_plane(src), dense=True)
    if hits:
        my = float(np.median([h[1] for h in hits]))
        mz = float(np.median([h[2] for h in hits]))
        ext = sorted(math.hypot(h[1] - my, h[2] - mz) for h in hits)
        sc = min(900.0, max(80.0, 130.0 / max(ext[int(0.9 * len(ext))], 0.05)))
        for hp in hits:
            _splat2(arr, W2 / 2 - (hp[2] - mz) * sc, H2 / 2 - (hp[1] - my) * sc,
                    (1.0, 0.90, 0.68), 0.42, r=4)
    img = _sensor_finish(arr, exposure=1.15).filter(ImageFilter.GaussianBlur(1.3))
    _SENSOR_CACHE["coma"] = img
    return img


_ASTIG_SURFS = [
    ("sph", np.array([1.75, 0, 0.]), 2.0, -0.25, N_G),
    ("tor", 0.25, 2.0, 3.4, 1.0),
]


def _astig_hits(src, sensor_x, samples=7):
    src = np.asarray(src, np.float64)
    hits = []
    ap = [(0.0, 0.0)]
    for ring, cnt in ((0.28, 8), (0.56, 12), (0.76, 16)):
        for k in range(cnt):
            a = 2 * math.pi * k / cnt + ring
            ap.append((ring * math.cos(a), ring * math.sin(a)))
    for (ay, az) in ap:
        tgt = np.array([0.0, ay, az])
        d = tgt - src
        pts, dout, ok = _trace_surfaces(src, d, _ASTIG_SURFS,
                                        apert=1.1, extend=4.0)
        if not ok:
            continue
        hp = _plane_hit(pts, dout, sensor_x)
        if hp is not None:
            hits.append(hp)
    return hits


def _astig_planes():
    if "astig_planes" in _SENSOR_CACHE:
        return _SENSOR_CACHE["astig_planes"]
    src = (-6.0, 0.0, 0.0)
    best = [None, None]
    for i, axis in enumerate((1, 2)):
        fan = [np.array([0.0, a, 0.0]) if axis == 1
               else np.array([0.0, 0.0, a])
               for a in (-0.8, -0.4, 0.4, 0.8)]
        scored = []
        for xs in np.linspace(2.0, 5.0, 61):
            spr = []
            for tgt in fan:
                pts, dout, ok = _trace_surfaces(
                    np.asarray(src, float), tgt - np.asarray(src, float),
                    _ASTIG_SURFS, apert=1.1, extend=4.0)
                if not ok:
                    continue
                hp = _plane_hit(pts, dout, float(xs))
                if hp is not None:
                    spr.append(hp[axis])
            if len(spr) >= 4:
                scored.append((float(np.std(spr)), float(xs)))
        scored.sort()
        best[i] = scored[0][1] if scored else 2.4
    _SENSOR_CACHE["astig_planes"] = (best[0], best[1])
    return best[0], best[1]


def _astig_sensor(sensor_x):
    key = f"astig{sensor_x:.2f}"
    if key in _SENSOR_CACHE:
        return _SENSOR_CACHE[key]
    W2, H2 = 250, 170
    arr = np.zeros((H2, W2, 3), np.float32)
    sc, cx, cy = 110.0, W2 / 2, H2 / 2
    pts = []
    for k in range(8):
        a = k * math.pi / 4
        for u in np.linspace(0.12, 1.0, 7):
            pts.append((-6.0, 1.05 * u * math.sin(a), 1.05 * u * math.cos(a)))
    for u in np.linspace(0, 2 * math.pi, 40):
        pts.append((-6.0, 1.05 * math.sin(u), 1.05 * math.cos(u)))
    for src in pts:
        for hp in _astig_hits(src, sensor_x, samples=5):
            _splat2(arr, cx - hp[2] * sc, cy - hp[1] * sc,
                    (0.95, 0.95, 0.92), 0.16, r=3)
    img = _sensor_finish(arr, exposure=1.1).filter(ImageFilter.GaussianBlur(0.7))
    _SENSOR_CACHE[key] = img
    return img


def _field_data():
    """Per field height: the flat-sensor fan hits and the traced
    best-focus depth (RMS scan) — the focal surface the geometry
    actually makes, against the flat sensor."""
    if "field" in _SENSOR_CACHE:
        return _SENSOR_CACHE["field"]
    def _best(fy):
        src = (-6.0, fy, 0.0)
        scored = []
        for xs in np.linspace(2.4, 3.8, 29):
            hits = _fan_hits(src, N_G, float(xs), inner=True)
            if len(hits) >= 8:
                ys = sorted(h[1] for h in hits)
                trim = ys[len(ys) // 7: len(ys) - len(ys) // 7] or ys
                scored.append((float(np.std(trim)), float(xs)))
        scored.sort()
        return scored[0][1] if scored else FOCAL

    s0 = _best(0.0)
    out = []
    run_min = s0
    for fy in (0.0, 0.55, 1.1, 1.65, 2.2):
        src = (-6.0, fy, 0.0)
        flat = _fan_hits(src, N_G, s0, apert_samples=16)
        bx = min(_best(fy), run_min)
        run_min = bx
        out.append((fy, flat, bx))
    _SENSOR_CACHE["field"] = (out, s0)
    return out, s0


def _distortion_maps():
    """Chief-ray grid mappings for two aperture-stop positions.
    The chief ray runs from each scene grid point through the stop
    centre, then through the lens to the sensor; moving the stop
    flips the mapping between barrel and pincushion — both maps
    are traced, and the code names them by their measured corner
    magnification."""
    if "dist" in _SENSOR_CACHE:
        return _SENSOR_CACHE["dist"]
    sensor_x = 2.6

    def mapping(stop_x):
        lines = []
        for gv in (-2.0, -1.0, 0.0, 1.0, 2.0):
            ln = []
            for z in np.linspace(-2.0, 2.0, 17):
                src = np.array([-6.0, gv, z])
                d = np.array([stop_x, 0.0, 0.0]) - src
                pts, dout = _trace(src, d, N_G, extend=5.0)
                hp = _plane_hit(pts, dout, sensor_x)
                ln.append(None if hp is None else (hp[1], hp[2]))
            lines.append(ln)
            ln = []
            for y in np.linspace(-2.0, 2.0, 17):
                src = np.array([-6.0, y, gv])
                d = np.array([stop_x, 0.0, 0.0]) - src
                pts, dout = _trace(src, d, N_G, extend=5.0)
                hp = _plane_hit(pts, dout, sensor_x)
                ln.append(None if hp is None else (hp[1], hp[2]))
            lines.append(ln)
        return lines

    def corner_mag(lines):
        vals = []
        for ln in lines:
            for p in ln:
                if p is not None:
                    vals.append(math.hypot(p[0], p[1]))
        return max(vals) if vals else 0.0

    m_front = mapping(-2.4)
    m_back = mapping(1.15)
    if corner_mag(m_front) < corner_mag(m_back):
        barrel, pin = m_front, m_back
    else:
        barrel, pin = m_back, m_front
    _SENSOR_CACHE["dist"] = (barrel, pin)
    return barrel, pin


# ==================================================================
# BEAT 1 — The Rim Bends Too Hard
# (text, chips, bands and timings unchanged from the 2D version;
# only the scene graphics underneath are now genuine 3D)
# ==================================================================
_B1_SIDE = _side_cam(227.0, 400.0)
_B1_OPEN_A = ((3.4, 1.7, 7.8), (0.7, -0.1, 0), 50.0)
_B1_OPEN_B = ((1.057, 0.132, 3.40), (1.057, 0.132, 0.0), 50.0)
_SENSOR_X1 = 1.80     # circle-of-least-confusion plane (traced)


def _beat1_photo(t, A):
    """Beat 1's back half on the photograph (photo rework,
    Dec 31, 2026): the spherical PSF blooms as S6 names the disc,
    the chip names the aberration at S7, the disc settles to its
    smallest at the circle of least confusion (S8), then shrinks
    away as the aperture stops down (S9) — the streetlights end
    the beat nearly sharp, which is the sentence's own claim."""
    f_big = F(FB, 32); f_sm = F(FR, 21)
    if t < A[6]:
        s = 0.45 + 0.55 * ease((t - A[5]) / (A[6] - A[5]))
    elif t < A[7]:
        s = 1.0
    elif t < A[8]:
        s = 1.0 - 0.55 * ease((t - A[7]) / 2.5)
    else:
        s = 0.45 - 0.42 * ease((t - A[8]) / 3.0)
    im = pd.spherical(s).convert("RGBA")
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[5]) / 0.6))
    text_a(im, (110, 84), "The polite fiction of a perfect focus", f_big, FG,
           ease((t - A[5]) / 0.6))
    _paste_band(im, ease((t - A[5]) / 0.6))
    _band_fit(im, 610, "A soft disc with a bright heart",
              ease((t - A[5]) / 0.6))
    if t >= A[6]:
        _chip(im, dr, (830, 110, 1180, 198), "Spherical aberration",
              "The rim bends too hard", ease((t - A[6]) / 0.6))
        dr = ImageDraw.Draw(im)
    if t >= A[7]:
        text_a(im, (640, 152), "Smallest \u2014 but not a point", f_sm, CYAN,
               ease((t - A[7]) / 0.6), anchor="mm")
    if t >= A[8]:
        text_a(im, (640, 556), "Stopping down refuses the rim rays",
               f_sm, FG, ease((t - A[8]) / 0.6), anchor="mm")
    return im


def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    cx, cy = 400, 390
    if t < A[2]:
        # OPENING (photo rework, Dec 31, 2026): the photograph
        # itself, sharp — the polite fiction — with the first
        # hint of the spherical miss creeping in as S2 lands on
        # "It cannot".
        s = 0.0
        if t >= A[1]:
            s = 0.45 * ease((t - A[1]) / (A[2] - A[1]))
        im = pd.spherical(s).convert("RGBA")
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "The polite fiction of a perfect focus", f_big, FG,
               hdr_gate(t))
        return im
    if t >= A[5]:
        return _beat1_photo(t, A)
    # MAIN (2D standard): spherical-aberration fan on the clean
    # panel -- biconvex lens in true profile, parent sphere of the
    # front surface dashed in at the introduction, marginal rays
    # crossing nearer than paraxial rays, sensor at the circle of
    # least confusion carrying a bold blur patch.
    im = Image.new("RGBA", (W, H), PANEL_BG + (255,))
    dr = ImageDraw.Draw(im)
    LCX = 400
    _axis2d(dr, cy)
    # parent sphere: front surface extended to its full circle,
    # centre of curvature C marked on the axis (introduction only:
    # A[2]..A[5], then it would clutter the disc story)
    sph_a = ease((t - A[2]) / 0.6) * (1 - ease((t - A[5]) / 0.6))
    _pts, R_S, HT_S = _lens_profile(LCX, cy)
    if sph_a > 0.01:
        ccx = LCX - HT_S + R_S
        _dashed_circle(dr, ccx, cy, R_S,
                       mix(PANEL_BG, (140, 180, 235), sph_a * 0.55), width=4)
        dr.line([(ccx - 8, cy), (ccx + 8, cy)],
                fill=mix(PANEL_BG, CYAN, sph_a), width=3)
        dr.line([(ccx, cy - 8), (ccx, cy + 8)],
                fill=mix(PANEL_BG, CYAN, sph_a), width=3)
        dr.ellipse([ccx - 3, cy - 3, ccx + 3, cy + 3],
                   fill=mix(PANEL_BG, CYAN, sph_a))
        dr = ImageDraw.Draw(im)
    dr, _R, _ht = _draw_lens(im, dr, LCX, cy)
    text_a(im, (LCX, cy + 185), "Spherical lens", f_sm, MUT,
           ease((t - A[3]) / 0.6), anchor="mm")
    stopped = t >= A[8]
    stop_h = 150.0
    if stopped:
        stop_h = 150.0 + (52.0 - 150.0) * ease((t - A[8]) / 0.8)
    XF_M, XF_P, XS = 800.0, 925.0, 862.0   # marginal / paraxial foci, sensor

    def _fx(h):
        u = min(1.0, abs(h) / 150.0)
        return XF_M + (XF_P - XF_M) * (1 - u * u)
    for h in (150, 110, -110, -150, 55, -55, 22, -22, 0):
        a = 1.0
        if stopped and abs(h) > stop_h:
            a = 0.07
        _fan2d(dr, LCX, cy, [h], _fx, col=GOLD, alpha=a)
    _fmark2d(im, dr, XF_M, cy, col=GOLD)
    _fmark2d(im, dr, XF_P, cy, col=GOLD)
    dr = ImageDraw.Draw(im)
    # sensor bar at the circle of least confusion + bold blur patch
    dr.rectangle([XS - 5, cy - 130, XS + 5, cy + 130], fill=EDGE)
    hits = []
    for h in (150, 110, -110, -150, 55, -55, 22, -22, 0):
        if stopped and abs(h) > stop_h:
            continue
        fx = _fx(h)
        hits.append(cy + h * (1 - (XS - LCX) / (fx - LCX)))
    if hits:
        y0, y1 = min(hits), max(hits)
        dr.ellipse([XS - 9, y0 - 8, XS + 9, y1 + 8], fill=GOLD)
        ym = (y0 + y1) / 2
        dr.ellipse([XS - 6, ym - 12, XS + 6, ym + 12], fill=(255, 240, 190))
    text_a(im, (XS + 14, cy + 105), "Screen", f_sm, MUT, 1.0, anchor="lm")
    if stopped:
        ba = ease((t - A[8]) / 0.8)
        for sgn in (-1, 1):
            y_in = cy + sgn * stop_h
            y_out = cy + sgn * 168
            dr.polygon([(LCX - 52, y_out), (LCX + 52, y_out),
                        (LCX + 24, y_in), (LCX - 24, y_in)],
                       fill=mix(PANEL_BG, (48, 48, 60), ba))
    text_a(im, (110, 84), "The polite fiction of a perfect focus", f_big, FG,
           hdr_gate(t))
    if t >= A[4]:
        text_a(im, (640, cy - 214), "Rim rays cross nearer", f_sm, GOLD,
               ease((t - A[4]) / 0.6), anchor="mm")
        text_a(im, (1010, cy - 118), "Center rays cross farther", f_sm,
               GOLD, ease((t - A[4] - 0.3) / 0.6), anchor="mm")
    if t >= A[5]:
        sx = 795
        text_a(im, (sx, cy + 152), "A soft disc with a bright heart", f_sm,
               FG, ease((t - A[5]) / 0.6), anchor="mm")
    if t >= A[6]:
        _chip(im, dr, (830, 110, 1180, 198), "Spherical aberration",
              "The rim bends too hard", ease((t - A[6]) / 0.6))
    if t >= A[7]:
        text_a(im, (795, cy - 160), "Smallest \u2014 but not a point", f_sm, CYAN,
               ease((t - A[7]) / 0.6), anchor="mm")
    if stopped:
        text_a(im, (cx, cy - 258), "Stopping down refuses the rim rays",
               f_sm, FG, ease((t - A[8]) / 0.6), anchor="mm")
    return im


# ==================================================================
# BEAT 2 — Color Splits the Focus
# ==================================================================
_B2_SIDE = _side_cam(194.0, 380.0)


def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        # OPENING (photo rework, Dec 31, 2026): the photograph
        # again — clean through S1, then the longitudinal
        # chromatic miss fades in on S2 (red and blue copies
        # defocused around the green focus), with a native-scale
        # inset of the backlit branches at the top of the frame
        # where the fringe is easiest to see.
        s = 0.0 if t < A[1] else ease((t - A[1]) / 1.2)
        im = pd.loca(s).convert("RGBA")
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "The lens bends its colors unequally", f_big,
               FG, hdr_gate(t))
        if t >= A[1]:
            a = ease((t - A[1]) / 0.6)
            ins = pd.loca(1.0).crop((385, 10, 795, 200)) \
                .resize((400, 185), Image.BICUBIC).convert("RGBA")
            if a < 0.999:
                ins.putalpha(ins.split()[3].point(lambda v: int(v * a)))
            im.alpha_composite(ins, (848, 96))
            dr = ImageDraw.Draw(im)
            dr.rounded_rectangle([848, 96, 1248, 281], 8,
                                 outline=mix(BG, EDGE, a), width=2)
            _paste_band(im, a)
            _band_fit(im, 610, "Dispersion — the prism's fan, inside every lens",
                      a)
        return im
    if t < A[5]:
        # 2D standard: per-color fans through the same biconvex
        # profile (same scale as beat 1), splitting to separate
        # foci -- blue nearest, red farthest.
        cx, cy = 380, 390
        im = Image.new("RGBA", (W, H), PANEL_BG + (255,))
        dr = ImageDraw.Draw(im)
        _axis2d(dr, cy)
        dr, _R, _ht = _draw_lens(im, dr, cx, cy)
        text_a(im, (cx, cy + 185), "Spherical lens", f_sm, MUT,
               ease((t - A[2]) / 0.6), anchor="mm")
        foci_x = {LBLUE: 660, LGREEN: 790, LRED: 930}
        for col in (LBLUE, LRED, LGREEN):
            hs = (-110, 110, -45, 45) if col != LGREEN else (-45, 45, 0)
            _fan2d(dr, cx, cy, list(hs), foci_x[col], x_out=1080,
                   col=col, alpha=0.95)
            _fmark2d(im, dr, foci_x[col], cy, col=col)
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "One lens, a stack of focal lengths", f_big, FG,
               ease((t - A[2]) / 0.6))
        foci = [(LBLUE, 660, "Blue \u2014 nearest"), (LGREEN, 790, "Green"),
                (LRED, 930, "Red \u2014 farthest")]
        for col, fx, lab in foci:
            fmark(im, dr, fx, cy, "", col, 1.0)
            text_a(im, (fx, cy + 60), lab, f_sm, col, 1.0, anchor="mm")
        if t >= A[3]:
            text_a(im, (790, cy - 215), "Focus for the green \u2014 the red and blue smear around it",
                   f_sm, FG, ease((t - A[3]) / 0.6), anchor="mm")
        if t >= A[4]:
            _chip(im, dr, (760, 200, 1180, 288),
                  "Longitudinal chromatic aberration",
                  "Color error along the axis", ease((t - A[4]) / 0.6))
        return im
    # lateral (photo rework, Dec 31, 2026): the photograph in
    # the frame, its colour copies sliding apart as S6-S7 speak;
    # two insets at native scale \u2014 the centre, where the copies
    # agree, and a corner, where they have slid into fringes.
    s = ease((t - A[5]) / 1.4)
    frame = pd.latca(s).crop((0, 55, 1280, 680)) \
        .resize((840, 410), Image.BICUBIC)
    im.paste(frame.convert("RGBA"), (220, 170))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([220, 170, 1060, 580], 8, outline=MUT, width=3)
    text_a(im, (110, 84), "The sideways twin \u2014 size differs by color", f_big,
           FG, ease((t - A[5]) / 0.6))
    ci = pd.latca(s).crop((565, 430, 715, 530)) \
        .resize((225, 150), Image.BICUBIC).convert("RGBA")
    im.alpha_composite(ci, (240, 415))
    ki = pd.latca(s).crop((1010, 330, 1160, 430)) \
        .resize((225, 150), Image.BICUBIC).convert("RGBA")
    im.alpha_composite(ki, (835, 415))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([240, 415, 465, 565], 6, outline=EDGE, width=2)
    dr.rounded_rectangle([835, 415, 1060, 565], 6, outline=EDGE, width=2)
    if t >= A[6]:
        a6 = ease((t - A[6]) / 0.6)
        text_a(im, (352, 398), "Center: the copies agree", f_sm, MUT, a6,
               anchor="mm")
        text_a(im, (947, 398), "Fringes at the corners", f_sm, FG, a6,
               anchor="mm")
        _chip(im, dr, (120, 200, 540, 288), "Lateral chromatic aberration",
              "Color error across the frame", a6)
        dr = ImageDraw.Draw(im)
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "Stopping down can bury the longitudinal kind in the depth of focus",
                  ease((t - A[8]) / 0.6))
    if t >= A[9]:
        text_a(im, (W / 2, 150), "The lateral kind it cannot touch at all",
               f_lab, GOLD, ease((t - A[9]) / 0.6), anchor="mm")
    return im


# ==================================================================
# BEAT 3 — Off to the Side, Things Smear
# ==================================================================
def _panel(im, dr, box, title, alpha):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    text_a(im, ((box[0] + box[2]) / 2, box[1] + 30), title, F(FB, 25),
           GOLD, alpha, anchor="mm")


def _paste_alpha(im, img, xy, a):
    if a <= 0:
        return
    tmp = img.convert("RGBA")
    if a < 0.999:
        tmp.putalpha(tmp.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(tmp, xy)


def _paste_add(im, img, xy, a):
    """Additive paste: the sensor image's own luminance is its
    alpha, so its black ground disappears into the panel and only
    the accumulated light shows."""
    if a <= 0:
        return
    tmp = img.convert("RGBA")
    lum = img.convert("L")
    if a < 0.999:
        lum = lum.point(lambda v: int(v * a))
    tmp.putalpha(lum)
    im.alpha_composite(tmp, xy)


def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 70), "Off the axis, more misses arrive", f_big, FG,
           hdr_gate(t))
    boxes = [(90, 150, 610, 400), (670, 150, 1190, 400),
             (90, 430, 610, 680), (670, 430, 1190, 680)]
    # --- Coma (S2) \u2014 the photograph's off-axis lamps fan into
    # comets (photo rework, Dec 31, 2026) ---
    if t >= A[1]:
        a = ease((t - A[1]) / 0.7)
        _panel(im, dr, boxes[0], "Coma", a)
        s = ease((t - A[1]) / 1.6)
        _paste_alpha(im, pd.coma(s).crop((620, 300, 1100, 450)),
                     (110, 200), a)
        dr = ImageDraw.Draw(im)
        text_a(im, (350, 372), "A comet, not a disc", f_sm, FG, a,
               anchor="mm")
    # --- Astigmatism (S3) \u2014 the bicycle's spoked wheel, its two
    # line foci trading places ---
    if t >= A[2]:
        a = ease((t - A[2]) / 0.7)
        _panel(im, dr, boxes[1], "Astigmatism", a)
        u = 0.5 + 0.5 * math.sin((t - A[2]) * 0.55)
        _paste_alpha(im, pd.astigmatism(u), (685, 192), a)
        dr = ImageDraw.Draw(im)
        text_a(im, (930, 380),
               "One way sharp \u2014 or the other \u2014 never both",
               F(FR, 19), FG, a, anchor="mm")
    # --- Field curvature (S4) \u2014 a band of the photograph, its
    # ring of focus sweeping from the centre out to the corners ---
    if t >= A[3]:
        a = ease((t - A[3]) / 0.7)
        _panel(im, dr, boxes[2], "Field curvature", a)
        u = 0.5 + 0.5 * math.sin((t - A[3]) * 0.45 - math.pi / 2)
        band = pd.field_curvature(-1.0 + 2.0 * u) \
            .crop((160, 320, 1120, 660)).resize((480, 170),
                                                Image.BICUBIC)
        _paste_alpha(im, band, (110, 475), a)
        dr = ImageDraw.Draw(im)
        text_a(im, (350, 662), "Focus the center and the corners swim",
               f_sm, FG, a, anchor="mm")
    # --- Distortion (S5) \u2014 the whole photograph as a miniature,
    # its straight lines bowing barrel to pincushion, still sharp ---
    if t >= A[4]:
        a = ease((t - A[4]) / 0.7)
        _panel(im, dr, boxes[3], "Distortion", a)
        u = 0.5 + 0.5 * math.sin((t - A[4]) * 0.5)
        mini = pd.distortion(-1.0 + 2.0 * u) \
            .resize((480, 270), Image.BICUBIC).crop((0, 45, 480, 225))
        _paste_alpha(im, mini, (690, 465), a)
        dr = ImageDraw.Draw(im)
        text_a(im, (930, 662), "Sharp \u2014 but lying about where things are",
               f_sm, FG, a, anchor="mm")
    if t >= A[5]:
        a5 = ease((t - A[5]) / 0.6)
        if t >= A[6]:
            a5 *= 1.0 - ease((t - A[6]) / 0.6)
        text_a(im, (930, 500), "Barrel bows out \u2014 pincushion bows in",
               f_sm, MUT, a5, anchor="mm")
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "These are diseases of the edges", ease((t - A[8]) / 0.6))
    if t >= A[9]:
        text_a(im, (W / 2, 130), "On the axis, only spherical and chromatic error can reach you",
               f_lab, GOLD, ease((t - A[9]) / 0.6), anchor="mm")
    return im


# ==================================================================
# BEAT 4 — The Fix Is a Negotiation
# ==================================================================
_B4_SIDE = _side_cam(176.0, 400.0)
_DB_SOLID = (2.2, 1.735, 2.2, -1.735)


def _doublet_tracer(org, dirv, spec):
    return _trace_doublet(org, dirv, spec["col"],
                          extend=spec.get("extend", 11.0))


def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "The fix is a negotiation", f_big, FG, hdr_gate(t))
    if t < A[4]:
        # 2D standard: negotiation list on the clean panel (the old
        # dimmed 3D lens backdrop was not part of the explanation)
        text_a(im, (110, 84), "The fix is a negotiation", f_big, FG, hdr_gate(t))
        items = [
            (A[2], "Stop down", "Relief from the geometric misses — at the price of light"),
            (A[3], "Split the bending", "Several weaker elements — each surface errs less"),
            (A[4], "Combine to cancel", "Errors set against each other — the answer Episode 45 was promised"),
        ]
        y = 190
        for t0, head, sub in items:
            if t >= t0:
                a = ease((t - t0) / 0.7)
                panel_box(dr, [240, y, 1040, y + 110],
                          fill=mix(BG, PANEL, a), edge=mix(BG, EDGE, a))
                text_a(im, (280, y + 34), head, F(FB, 28), GOLD, a)
                text_a(im, (280, y + 74), sub, f_sm, FG, a)
            y += 140
        if t >= A[1]:
            text_a(im, (W / 2, 640), "The negotiations are the real craft of lens design",
                   f_lab, FG, ease((t - A[1]) / 0.6), anchor="mm")
        return im
    # the achromatic doublet (2D standard): crown + flint in true
    # profile at the section's lens scale, red/blue fans in their
    # colors brought to one shared focus, green a hair off.
    cx, cy = 400, 390
    sim = Image.new("RGBA", (W, H), PANEL_BG + (255,))
    sdr = ImageDraw.Draw(sim)
    _axis2d(sdr, cy)
    # crown (left, biconvex) + flint (right, diverging) profiles
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    h2 = 160.0

    def _arc(ccx, R, side, n=21, flip=False):
        am = math.asin(h2 / R)
        rng = range(n - 1, -1, -1) if flip else range(n)
        return [(ccx + side * R * math.cos(-am + 2 * am * i / (n - 1)),
                 cy + R * math.sin(-am + 2 * am * i / (n - 1)))
                for i in rng]
    # crown: front arc centre (662,cy) R307 -> vertex x=355;
    # cemented interface centre (88,cy) R340 -> axis x=428
    pts_c = _arc(662, 307, -1) + _arc(88, 340, +1, flip=True)
    # flint: same interface, then concave back centre (812,cy)
    # R380 -> axis x=432 (thin centre, thick rim: diverging)
    pts_f = _arc(88, 340, +1) + _arc(812, 380, -1, flip=True)
    ld.polygon(pts_c, fill=GLASS + (100,))
    ld.polygon(pts_f, fill=(150, 140, 255) + (80,))
    sim.alpha_composite(lay)
    lay2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld2 = ImageDraw.Draw(lay2)
    ld2.line(pts_c + [pts_c[0]], fill=GLASS_EDGE + (255,), width=6, joint="curve")
    ld2.line(pts_f + [pts_f[0]], fill=GLASS_EDGE + (255,), width=6, joint="curve")
    sim.alpha_composite(lay2)
    sdr = ImageDraw.Draw(sim)
    FX4 = 830.0
    for col, hs in ((LRED, [-97, 97, -48, 48]),
                    (LBLUE, [-103, 103, -52, 52])):
        _fan2d(sdr, 400, cy, hs, FX4, x_out=1030,
               col=col, alpha=0.95)
    _fan2d(sdr, 400, cy, [-50, 50], FX4 + 18, x_out=1030, col=LGREEN,
           alpha=0.85)
    _fmark2d(sim, sdr, FX4, cy, col=FG)
    sdr = ImageDraw.Draw(sim)
    text_a(sim, (110, 84), "The fix is a negotiation", f_big, FG, hdr_gate(t))
    text_a(sim, (cx - 26, cy + 178), "Crown \u2014 positive, gentle dispersion",
           f_sm, GOLD, ease((t - A[5]) / 0.6), anchor="mm")
    text_a(sim, (cx + 130, cy - 200), "Flint \u2014 negative, fierce dispersion",
           f_sm, CYAN, ease((t - A[5] - 0.3) / 0.6), anchor="mm")
    fx = 830
    fmark(sim, sdr, fx, cy, "Red and blue \u2014 one shared focus", FG,
          ease((t - A[5]) / 0.6), dy=-40)
    if t >= A[6]:
        _chip(sim, sdr, (800, 110, 1180, 198), "Achromatic doublet",
              "Two colors brought to one focus", ease((t - A[6]) / 0.6))
    if t >= A[7]:
        text_a(sim, (fx + 16, cy + 52), "Green sits a hair off \u2014 the secondary spectrum",
               f_sm, LGREEN, ease((t - A[7]) / 0.6), anchor="mm")
    if t >= A[8]:
        _chip(sim, sdr, (800, 230, 1180, 318), "Apochromat",
              "Three colors, one focus \u2014 at apochromat prices",
              ease((t - A[8]) / 0.6))
    # FINAL-BEAT EXIT (standard section 4): from the last sentence's
    # anchor the construction and its labels/chips fade fully out
    # within 1.5 s; the closing band line then stands alone.
    if t >= A[9]:
        eu = ease((t - A[9]) / 1.5)
        sim = Image.blend(sim, Image.new("RGBA", (W, H), PANEL_BG + (255,)),
                          eu)
    im.alpha_composite(sim, (0, 0))
    dr = ImageDraw.Draw(im)
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 610, "Every lens is a treaty among these errors, signed in glass",
                  ease((t - A[9]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
