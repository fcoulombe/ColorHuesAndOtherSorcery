"""Render the two beat clips for What is Field of View? (Ep48).

Split off from What is Focal Length? on Dec 26, 2026 (beats
3-4 of the parent, inherited whole). Beat 1 opens with the
NEW cinematic plate (clips/plate-vista.mp4: a dusk mountain
lake) under a programmatic crop-zoom — the frame narrows
from the full vista to 60% across t < A[2], acting out the
angle closing in; the inherited wedge diagram takes over
at A[2]. Anchors re-based (old beat 3 -> beat 1, old beat
4 -> beat 2). Output: clips/beatN.mp4 (+ portrait).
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
TAIL_PAD = {1: 0.37}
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
_CINE_PLATE = os.path.join(CLIPS, "plate-vista.mp4")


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
               _fit_font(FB, 30, title, max_w), title_col, alpha,
               anchor="mm")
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


def bracket_h(im, dr, x0, x1, y, label, col=FG, above=True):
    dr.line([x0, y, x1, y], fill=col, width=3)
    for x in (x0, x1):
        dr.line([x, y - 8, x, y + 8], fill=col, width=3)
    text_a(im, ((x0 + x1) / 2, y - 24 if above else y + 24), label,
           F(FB, 24), col, 1.0, anchor="mm")




# ==================================================================
# CLEAN 2D CONSTRUCTIONS (Dec 28, 2026 -- optics 2D construction
# standard). Every geometric construction sits on a clean dark
# panel (10, 10, 14) with a faint top gradient; the ONLY plate
# exception in this episode is the opening vista measurement
# (plate dimmed to 0.28 gain, bold in-plane lines). Lens profiles
# are true circular-arc biconvex profiles at hero size; angle arcs
# are true arcs with the degree label in the plane; format/sensor
# segments in comparisons share one scale and one plane.
# PARENT SPHERE: not applied in this episode -- no beat speaks of
# the lens's own curvature (the subject is FOV geometry: focal
# length x frame size), and the standard says to skip the sphere
# where it would clutter a construction whose subject is not
# curvature.
# ==================================================================
PANEL_BG = (10, 10, 14)
GLASS2 = (120, 170, 255)
GLASS_LINE = (200, 220, 255)
AXIS_COL = (172, 172, 168)


def _pm(c, a):
    """Colour c mixed toward the panel ground by (1-a): fade helper
    for panel constructions."""
    return mix(PANEL_BG, c, clamp(a))


def panel_im():
    im = Image.new("RGBA", (W, H), PANEL_BG + (255,))
    px = np.zeros((H, W, 4), dtype=np.uint8)
    for y in range(190):
        u = 1.0 - y / 190.0
        px[y, :, 0] = 10 + int(10 * u)
        px[y, :, 1] = 10 + int(10 * u)
        px[y, :, 2] = 14 + int(12 * u)
        px[y, :, 3] = 255
    top = Image.fromarray(px, "RGBA")
    base = Image.new("RGBA", (W, H), PANEL_BG + (255,))
    base.alpha_composite(top, (0, 0))
    return base


def _lens_arc_points(cx, cy, hh, hw, n=40):
    """True biconvex profile from two circular arcs: each face is
    an arc of the circle whose radius R = (hh^2 + hw^2) / (2 hw)."""
    R = (hh * hh + hw * hw) / (2.0 * hw)
    off = R - hw
    right, left = [], []
    for i in range(n + 1):
        y = -hh + 2.0 * hh * i / n
        dx = math.sqrt(max(0.0, R * R - y * y))
        right.append((cx - off + dx, cy + y))
        left.append((cx + off - dx, cy + y))
    return right, left, R


def draw_lens2(im, cx, cy, hh=160, hw=26, alpha=1.0):
    if alpha <= 0.003:
        return
    dr = ImageDraw.Draw(im)
    right, left, _R = _lens_arc_points(cx, cy, hh, hw)
    poly = right + left[::-1]
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.polygon(poly, fill=GLASS2 + (int(95 * clamp(alpha)),))
    im.alpha_composite(ov)
    dr = ImageDraw.Draw(im)
    dr.line(poly + [poly[0]], fill=_pm(GLASS_LINE, alpha), width=6)
    # textbook symbol: arrowheads at the rim ends, outward (convex)
    s = max(0.55, hh / 160.0)
    for tip_y, sgn in ((cy - hh, -1), (cy + hh, 1)):
        tri = [(cx - 10 * s, tip_y - sgn * 2), (cx + 10 * s, tip_y - sgn * 2),
               (cx, tip_y + sgn * 15 * s)]
        dr.polygon(tri, fill=_pm(GLASS_LINE, alpha))


def draw_axis2(dr, y, alpha=1.0, x0=55, x1=1225):
    if alpha <= 0.003:
        return
    c = _pm(AXIS_COL, alpha)
    dr.line([(x0, y), (x1, y)], fill=c, width=3)
    dr.polygon([(x1, y - 7), (x1, y + 7), (x1 + 14, y)], fill=c)


def draw_sensor2(dr, x, cy, half, col, alpha=1.0, dashed_bar=False):
    if alpha <= 0.003:
        return
    c = _pm(col, alpha)
    if dashed_bar:
        dashed(dr, (x, cy - half), (x, cy + half), c, width=5, dash=14, gap=9)
    else:
        dr.rectangle([x - 5, cy - half, x + 5, cy + half],
                     fill=_pm(PANEL, alpha), outline=c, width=4)


def cone_line(dr, p_top, p_bot, alpha=1.0, col=None):
    """Gold cone lines (width 6 over a soft glow pass) through the
    lens centre, from the sensor edges out to the scene edge."""
    col = col or GOLD
    if alpha <= 0.003:
        return
    glow = _pm(col, 0.23 * alpha)
    dr.line([p_top[0], p_top[1]], fill=glow, width=12)
    dr.line([p_bot[0], p_bot[1]], fill=glow, width=12)
    c = _pm(col, alpha)
    dr.line([p_top[0], p_top[1]], fill=c, width=6)
    dr.line([p_bot[0], p_bot[1]], fill=c, width=6)


def cone_geometry(lens_x, axis_y, sensor_x, sensor_half, scene_x=48):
    """Line endpoints (sensor edge -> scene edge) for the cone whose
    edges pass from the sensor edges through the lens centre, plus
    the half-angle in degrees. Geometrically exact: the angle is
    atan(sensor_half / (sensor_x - lens_x))."""
    d = float(sensor_x - lens_x)
    slope = sensor_half / d
    # the edges are straight lines through the lens centre: past
    # the centre each edge continues on the opposite side of the
    # axis (top edge -> below the axis on the scene side)
    y_top_ext = axis_y + slope * (lens_x - scene_x)
    y_bot_ext = axis_y - slope * (lens_x - scene_x)
    top = [(scene_x, y_top_ext), (sensor_x, axis_y - sensor_half)]
    bot = [(scene_x, y_bot_ext), (sensor_x, axis_y + sensor_half)]
    half_deg = math.degrees(math.atan(slope))
    return top, bot, half_deg


def draw_arc2(dr, cx, cy, r, half_deg, alpha=1.0, col=None):
    col = col or GOLD
    if alpha <= 0.003:
        return
    dr.arc([cx - r, cy - r, cx + r, cy + r], start=180 - half_deg,
           end=180 + half_deg, fill=_pm(col, alpha), width=5)


# ==================================================================
# 3D UPGRADE (owner direction, Dec 27, 2026): the flat wedge / frame
# diagrams are replaced by a genuine numpy 3D renderer in the
# scattering / reflection / convex-lens pattern — half-resolution
# HDR, tone-mapped and upscaled, text / chips drawn at full
# resolution afterwards. A real landscape/studio scene (hills,
# buildings, pines, a balloon, foreground posts at varied depths)
# stands in front of a real biconvex glass element; the capture
# frustum is a volumetric cone whose half-angle is computed from
# the focal length and the 36 mm frame (half-angle = atan(18 / f));
# the sensor plane behind the glass is shaded by casting a real
# secondary ray from the lens centre through each sensor point, so
# the sensor shows exactly the slice of the world the frustum
# admits (inverted, as a real image is). Telephoto compression is
# shown honestly: as the frustum narrows the OBSERVER camera
# dollies back, so foreground/background size relations change in
# the render itself. All on-screen text, chips, bands, gating and
# timings are unchanged from the 2D version — visuals only.
# ==================================================================
RW, RH = 640, 360
N_GLASS = 1.52
LENS_RS = 1.95                     # spherical surface radius
LENS_HT = 0.30                     # half the centre thickness
LENS_CO = LENS_RS - LENS_HT        # sphere-centre offset
PHONE_RS = 0.36
PHONE_HT = 0.075
PHONE_CO = PHONE_RS - PHONE_HT

from PIL import ImageFilter  # noqa: E402


class _Cam3:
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


def _cam3_lerp(a, b, u):
    u = ease(clamp(u))
    pos = tuple(float(x + (y - x) * u) for x, y in zip(a[0], b[0]))
    look = tuple(float(x + (y - x) * u) for x, y in zip(a[1], b[1]))
    return _Cam3(pos, look, a[2] + (b[2] - a[2]) * u)


_SUN3 = np.array([-0.45, 0.38, 0.62], np.float32)
_SUN3 = _SUN3 / np.linalg.norm(_SUN3)   # direction TOWARD the key light


def _env3(d):
    """Studio/landscape environment radiance for directions d."""
    y = d[..., 1]
    top = np.asarray((0.020, 0.032, 0.058), np.float32)
    hor = np.asarray((0.058, 0.065, 0.080), np.float32)
    bot = np.asarray((0.008, 0.008, 0.012), np.float32)
    up = np.clip(y, 0, 1)[..., None]
    dn = np.clip(-y, 0, 1)[..., None]
    col = hor[None, None, :] * (1 - up - dn) + top[None, None, :] * up \
        + bot[None, None, :] * dn if d.ndim == 3 else None
    if d.ndim != 3:  # flat (N,3) form for sensor secondary rays
        upf = np.clip(y, 0, 1)[:, None]
        dnf = np.clip(-y, 0, 1)[:, None]
        col = hor[None, :] * (1 - upf - dnf) + top[None, :] * upf \
            + bot[None, :] * dnf
        ds = np.clip(d @ _SUN3, 0, 1)
        col = col + (np.power(ds, 18)[:, None]
                     * np.asarray((0.34, 0.22, 0.08), np.float32)[None, :])
        col = col + (np.power(ds, 240)[:, None]
                     * np.asarray((1.6, 1.15, 0.62), np.float32)[None, :])
        return col.astype(np.float32)
    ds = np.clip(d @ _SUN3, 0, 1)
    col = col + (np.power(ds, 18)[..., None]
                 * np.asarray((0.34, 0.22, 0.08), np.float32)[None, None, :])
    col = col + (np.power(ds, 240)[..., None]
                 * np.asarray((1.6, 1.15, 0.62), np.float32)[None, None, :])
    sb = np.array([0.80, 0.06, -0.55], np.float32)
    sb = sb / np.linalg.norm(sb)
    col = col + (np.power(np.clip(d @ sb, 0, 1), 4.0)[..., None]
                 * np.asarray((0.05, 0.07, 0.11), np.float32)[None, None, :])
    return col.astype(np.float32)


# --- the landscape/studio world: (kind, params, albedo, emissive) ---
# Spheres: centre, radius. Boxes: min, max. Cylinders: cx, cz, r, y0, y1.
_SPH = [
    ((23.0, -4.2, -8.0), 5.5, (0.066, 0.099, 0.088), 0.0),   # hill L
    ((27.0, -4.8, 5.0), 6.5, (0.057, 0.088, 0.084), 0.0),    # hill R
    ((8.2, 0.55, -3.4), 0.85, (0.044, 0.165, 0.066), 0.0),   # pine canopy
    ((11.5, 0.75, 3.6), 1.00, (0.044, 0.154, 0.062), 0.0),   # pine canopy
    ((6.4, 0.35, 4.4), 0.70, (0.048, 0.150, 0.066), 0.0),    # pine canopy
    ((16.5, 3.1, -4.2), 1.25, (0.920, 0.286, 0.066), 0.55),     # balloon
    ((19.0, 1.1, 6.5), 0.85, (0.220, 0.264, 0.352), 0.0),       # rock
]
_BOX = [
    ((11.0, -1.7, -6.2), (13.2, 2.1, -4.4), (0.121, 0.128, 0.154)),  # tower block
    ((14.5, -1.7, 1.8), (16.8, 1.1, 3.6), (0.143, 0.132, 0.114)),    # low block
    ((9.0, -1.7, 5.6), (10.4, 0.6, 6.8), (0.110, 0.114, 0.136)),     # hut
    ((4.6, -1.7, -2.6), (4.85, 0.9, -2.35), (0.220, 0.187, 0.110)),    # fg post L
    ((5.4, -1.7, 2.9), (5.65, 1.15, 3.15), (0.220, 0.187, 0.110)),     # fg post R
    ((20.5, -1.7, -1.6), (22.5, 3.0, 0.2), (0.106, 0.114, 0.145)),   # far tower
    ((16.25, 1.30, -4.45), (16.75, 1.72, -3.95), (0.198, 0.132, 0.066)),  # balloon basket
]
_CYL = [
    (8.2, -3.4, 0.13, -1.7, 0.1, (0.110, 0.077, 0.044)),
    (11.5, 3.6, 0.15, -1.7, 0.3, (0.110, 0.077, 0.044)),
    (6.4, 4.4, 0.11, -1.7, -0.1, (0.110, 0.077, 0.044)),
    (18.0, -6.0, 0.55, -1.7, 2.6, (0.132, 0.143, 0.165)),   # mast
]
_LANDMARKS = [(8.2, 0.55, -3.4), (11.5, 0.75, 3.6), (16.5, 3.1, -4.2),
              (12.1, 0.2, -5.3), (15.6, -0.3, 2.7), (21.5, 0.6, -0.7),
              (4.7, -0.4, -2.5), (5.5, -0.3, 3.0)]
GROUND_Y = -1.7


def _shade_world(org, d):
    """Shade env + ground + landscape primitives for rays d (...,3)
    from org. Returns (hdr colour, tmin) with d's leading shape."""
    shp = d.shape[:-1]
    df = d.reshape(-1, 3).astype(np.float32)
    o = np.asarray(org, np.float32)
    n = df.shape[0]
    col = _env3(df)
    tmin = np.full(n, 1e9, np.float32)
    alb = np.zeros((n, 3), np.float32)
    nrm = np.zeros((n, 3), np.float32)
    emi = np.zeros(n, np.float32)
    hit = np.zeros(n, bool)
    # ground plane
    dy = np.where(np.abs(df[:, 1]) < 1e-6, 1e-6, df[:, 1])
    tg = (GROUND_Y - o[1]) / dy
    m = (df[:, 1] < -1e-5) & (tg > 0.05) & (tg < tmin)
    if m.any():
        P = o[None, :] + df * tg[:, None]
        chk = ((np.floor(P[:, 0] / 2.0) + np.floor(P[:, 2] / 2.0)) % 2)
        g = np.where(chk > 0, 1.0, 0.93).astype(np.float32)
        alb[m] = np.asarray((0.075, 0.085, 0.075), np.float32)[None, :] \
            * g[m][:, None]
        nrm[m] = np.asarray((0, 1, 0), np.float32)
        tmin[m] = tg[m]
        hit |= m
    for (cen, r, al, em) in _SPH:
        c = np.asarray(cen, np.float32)
        oc = o - c
        b = df @ oc
        cc = float(oc @ oc) - r * r
        disc = b * b - cc
        sq = np.sqrt(np.maximum(disc, 0))
        tt = -b - sq
        m = (disc > 0) & (tt > 0.05) & (tt < tmin)
        if m.any():
            P = o[None, :] + df * tt[:, None]
            nrm[m] = (P[m] - c[None, :]) / r
            alb[m] = np.asarray(al, np.float32)[None, :]
            emi[m] = em
            tmin[m] = tt[m]
            hit |= m
    for (mn, mx, al) in _BOX:
        mn = np.asarray(mn, np.float32)
        mx = np.asarray(mx, np.float32)
        inv = 1.0 / np.where(np.abs(df) < 1e-7, 1e-7, df)
        t0 = (mn[None, :] - o[None, :]) * inv
        t1 = (mx[None, :] - o[None, :]) * inv
        tsm = np.minimum(t0, t1)
        tbg = np.maximum(t0, t1)
        tnear = tsm.max(axis=1)
        tfar = tbg.min(axis=1)
        m = (tnear <= tfar) & (tnear > 0.05) & (tnear < tmin)
        if m.any():
            ax = tsm.argmax(axis=1)
            sgn = np.where(df[np.arange(n), ax] > 0, -1.0, 1.0)
            nn = np.zeros((n, 3), np.float32)
            nn[np.arange(n), ax] = sgn
            nrm[m] = nn[m]
            alb[m] = np.asarray(al, np.float32)[None, :]
            emi[m] = 0.0
            tmin[m] = tnear[m]
            hit |= m
    for (cx, cz, r, y0, y1, al) in _CYL:
        oxz = np.asarray((o[0] - cx, o[2] - cz), np.float32)
        dxz = df[:, [0, 2]]
        a = np.einsum('ij,ij->i', dxz, dxz)
        b = dxz @ oxz
        cc = float(oxz @ oxz) - r * r
        disc = b * b - a * cc
        sq = np.sqrt(np.maximum(disc, 0))
        tt = (-b - sq) / np.maximum(a, 1e-7)
        P = o[None, :] + df * tt[:, None]
        m = (disc > 0) & (tt > 0.05) & (tt < tmin) \
            & (P[:, 1] >= y0) & (P[:, 1] <= y1)
        if m.any():
            nn = np.stack([P[:, 0] - cx, np.zeros(n, np.float32),
                           P[:, 2] - cz], axis=1)
            nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-6)
            nrm[m] = nn[m]
            alb[m] = np.asarray(al, np.float32)[None, :]
            emi[m] = 0.0
            tmin[m] = tt[m]
            hit |= m
    if hit.any():
        diff = np.clip(nrm @ _SUN3, 0, 1)
        amb = 0.35 + 0.65 * np.clip(nrm[:, 1] * 0.5 + 0.5, 0, 1)
        lit = alb * (0.50 + 2.30 * diff)[:, None] * amb[:, None] \
            + alb * emi[:, None] * 2.2
        fog = (1.0 - np.exp(-np.clip(tmin, 0, 90) * 0.028))[:, None]
        envh = _env3(np.stack([df[:, 0], np.zeros(n, np.float32),
                               df[:, 2]], axis=1))
        lit = lit * (1 - fog) + envh * fog
        col = np.where(hit[:, None], lit, col)
    return col.reshape(shp + (3,)).astype(np.float32), \
        tmin.reshape(shp).astype(np.float32)


def _lens_shade3(org, d, C0, RS, CO):
    """Vectorised Snell refraction through a biconvex solid (axis
    +X, sphere centres C0 +/- CO on X). Returns (hit, col, alpha,
    t_in) in d's (H,W) grid."""
    cenA = np.asarray(C0, np.float32) + np.asarray((CO, 0, 0), np.float32)
    cenB = np.asarray(C0, np.float32) - np.asarray((CO, 0, 0), np.float32)

    def sph(cen):
        oc = org - cen
        b = np.einsum('ijk,k->ij', d, oc.astype(np.float32))
        cc = float(oc @ oc) - RS * RS
        disc = b * b - cc
        sq = np.sqrt(np.maximum(disc, 0))
        return -b - sq, -b + sq, disc

    tnA, tfA, dA = sph(cenA)
    tnB, tfB, dB = sph(cenB)
    t_in = np.maximum(tnA, tnB)
    t_far = np.minimum(tfA, tfB)
    hit = (dA > 0) & (dB > 0) & (t_in > 0.05) & (t_in < t_far)
    P = org[None, None, :] + d * np.maximum(t_in, 0)[..., None]
    cen_in = np.where((tnA >= tnB)[..., None], cenA[None, None, :],
                      cenB[None, None, :])
    N = (P - cen_in) / RS
    V = -d
    ndv = np.clip(np.einsum('ijk,ijk->ij', N, V), 0, 1)
    fres = 0.04 + 0.96 * np.power(1.0 - ndv, 5.0)
    eta = np.float32(1.0 / N_GLASS)
    k = 1.0 - eta * eta * (1.0 - ndv * ndv)
    td = eta * d + (eta * ndv - np.sqrt(np.maximum(k, 0)))[..., None] * N

    def sph_from(P0, dv, cen):
        oc = P0 - cen[None, None, :]
        b = np.einsum('ijk,ijk->ij', dv, oc)
        cc = np.einsum('ijk,ijk->ij', oc, oc) - RS * RS
        disc = b * b - cc
        sq = np.sqrt(np.maximum(disc, 0))
        return -b + sq

    tf1 = sph_from(P, td, cenA)
    tf2 = sph_from(P, td, cenB)
    use1 = (tf1 > 1e-3) & ((tf1 <= tf2) | (tf2 <= 1e-3))
    t_exit = np.where(use1, tf1, tf2)
    cen_out = np.where(use1[..., None], cenA[None, None, :],
                       cenB[None, None, :])
    P2 = P + td * np.maximum(t_exit, 0)[..., None]
    N2 = (P2 - cen_out) / RS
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
    env_r = _env3(R)
    spec = np.power(np.clip(np.einsum('ijk,k->ij', R, _SUN3), 0, 1), 90.0)
    wrap = np.clip((np.einsum('ijk,k->ij', N, _SUN3) + 0.6) / 1.6, 0, 1)
    thick = np.clip(t_exit, 0, 3)
    body = np.asarray((0.075, 0.150, 0.235), np.float32)[None, None, :] \
        * (0.55 + 1.35 * wrap[..., None]) \
        * np.exp(-thick[..., None]
                 * np.asarray((0.10, 0.05, 0.02), np.float32)[None, None, :])
    rim = np.power(1.0 - ndv, 3.0)
    col = env_r * (fres[..., None] * 2.2) + body \
        + (rim * (0.25 + 0.75 * wrap))[..., None] \
        * np.asarray((0.10, 0.16, 0.24), np.float32)[None, None, :] \
        + (spec * 3.5)[..., None] \
        * np.asarray((1.0, 0.93, 0.78), np.float32)[None, None, :]
    alpha = np.clip(0.26 + 1.05 * fres, 0, 0.94)
    through = _env3(td_out) * np.asarray((0.82, 0.92, 1.05), np.float32)
    col = through * (1 - alpha[..., None]) + col
    return hit, col.astype(np.float32), t_in.astype(np.float32)


_DITHER3 = None


def _r3_finish3(hdr, exposure=1.12):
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
        _DITHER3 = (rng.rand(H, W, 1).astype(np.float32) - 0.5) * (1.5 / 255.0)
    out = np.clip((arr + _DITHER3) * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGB").convert("RGBA")


_SPR3 = {}


def _sprite3(r):
    if r not in _SPR3:
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
        d2 = (xx * xx + yy * yy) / float(r * r)
        _SPR3[r] = (np.exp(-2.4 * d2)
                    * np.clip(1 - d2, 0, None) ** 2).astype(np.float32)
    return _SPR3[r]


def _stamp3(glow, x, y, r, col, gain):
    if gain <= 0.001:
        return
    spr = _sprite3(r)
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


def _cone_glow(org, d, apex, axis, theta_deg, length, density):
    """Volumetric frustum glow: path length of each camera ray
    inside the cone (apex, axis, half-angle), axially clipped."""
    ax = np.asarray(axis, np.float64)
    ax = ax / np.linalg.norm(ax)
    u = (org - np.asarray(apex, np.float64)).astype(np.float32)
    dd = d.astype(np.float32)
    b = dd @ ax.astype(np.float32)
    adot = float(u @ ax.astype(np.float32))
    cos2 = math.cos(math.radians(theta_deg)) ** 2
    A = b * b - cos2
    B = 2.0 * (b * adot - cos2 * (dd @ u))
    C = adot * adot - cos2 * float(u @ u)
    disc = B * B - 4 * A * C
    sq = np.sqrt(np.maximum(disc, 0))
    with np.errstate(invalid="ignore", divide="ignore"):
        t0 = (-B - sq) / np.where(np.abs(A) < 1e-7, 1e-7, 2 * A)
        t1 = (-B + sq) / np.where(np.abs(A) < 1e-7, 1e-7, 2 * A)
    lo = np.minimum(t0, t1)
    hi = np.maximum(t0, t1)
    # axial clip s in [0.15, length]: s(t) = adot + b t (linear)
    bsafe = np.where(np.abs(b) < 1e-6, 1e-6, b)
    ts0 = (0.15 - adot) / bsafe
    ts1 = (length - adot) / bsafe
    slo = np.minimum(ts0, ts1)
    shi = np.maximum(ts0, ts1)
    lo = np.maximum(np.maximum(lo, slo), 0.0)
    hi = np.minimum(hi, shi)
    plen = np.clip(hi - lo, 0, None)
    smid = adot + b * (0.5 * (lo + hi))
    fall = np.exp(-np.clip(smid, 0, None) * 0.055)
    return (plen * fall * density).astype(np.float32)


def _render3(cam, t, apex, axis, theta, theta2=None, theta2_alpha=1.0,
             lens=None, sensors=(), phone_body=False,
             frustum_len=13.5, exposure=1.28):
    """One 3D frame. lens = (C0, RS, CO) or None. sensors = list of
    dicts {x, cy, cz, hs, ws, bright, org}: a sensor quad at plane x,
    shaded by secondary rays from org (the lens centre) through the
    sensor point — the real formed image, inverted."""
    org = cam.pos.astype(np.float64)
    d = cam.rays()
    hdr, _tw = _shade_world(cam.pos, d)
    tbest = _tw.copy()
    # --- sensor quads (behind the lens, seen from the front side) ---
    for s in sensors:
        if s.get("bright", 1.0) <= 0.003:
            continue
        sx = np.float32(s["x"])
        denom = d[..., 0]
        tt = (sx - org[0]) / np.where(np.abs(denom) < 1e-6, 1e-6, denom)
        P = org[None, None, :] + d * tt[..., None]
        m = (tt > 0.05) & (tt < tbest) \
            & (np.abs(P[..., 1] - s["cy"]) <= s["hs"]) \
            & (np.abs(P[..., 2] - s["cz"]) <= s["ws"])
        if m.any():
            pts = P[m]
            lo_org = np.asarray(s["org"], np.float32)
            dsec = lo_org[None, :] - pts
            dsec = dsec / np.maximum(
                np.linalg.norm(dsec, axis=1, keepdims=True), 1e-6)
            scol, _ = _shade_world(lo_org, dsec.astype(np.float32))
            vig = 1.0 - 0.35 * ((pts[:, 1] - s["cy"]) / s["hs"]) ** 2
            scol = scol * (2.6 * s.get("bright", 1.0) * vig)[:, None] \
                + np.asarray((0.006, 0.008, 0.012), np.float32)[None, :]
            hdr[m] = scol
            tbest[m] = tt[m]
    # --- phone body (a dark slab the tiny lens sits on) ---
    if phone_body:
        mn = np.asarray((-0.10, -0.92, -0.48), np.float32)
        mx = np.asarray((0.10, 0.92, 0.48), np.float32)
        inv = 1.0 / np.where(np.abs(d) < 1e-7, 1e-7, d)
        t0 = (mn[None, None, :] - org[None, None, :]) * inv
        t1 = (mx[None, None, :] - org[None, None, :]) * inv
        tsm = np.minimum(t0, t1)
        tbg = np.maximum(t0, t1)
        tnear = tsm.max(axis=2)
        tfar = tbg.min(axis=2)
        m = (tnear <= tfar) & (tnear > 0.05) & (tnear < tbest)
        if m.any():
            ax = tsm.argmax(axis=2)
            flat_d = d.reshape(-1, 3)
            sgn = np.where(flat_d[np.arange(RW * RH), ax.reshape(-1)] > 0,
                           -1.0, 1.0).reshape(RH, RW)
            nn = np.zeros((RH, RW, 3), np.float32)
            for a_ in range(3):
                nn[..., a_] = np.where(ax == a_, sgn, 0.0)
            diff = np.clip(np.einsum('ijk,k->ij', nn, _SUN3), 0, 1)
            pcol = np.asarray((0.020, 0.022, 0.028), np.float32)[None, None, :] \
                * (0.4 + 1.3 * diff[..., None]) \
                + np.asarray((0.010, 0.014, 0.022), np.float32)[None, None, :]
            hdr = np.where(m[..., None], pcol, hdr)
            tbest = np.where(m, tnear, tbest)
    # --- the glass element ---
    if lens is not None:
        C0, RS, CO = lens
        hit, gcol, t_in = _lens_shade3(cam.pos, d, C0, RS, CO)
        m = hit & (t_in < tbest)
        hdr = np.where(m[..., None], gcol, hdr)
        tbest = np.where(m, t_in, tbest)
    # --- volumetric frustum(s) ---
    glow = np.zeros((RH, RW, 3), np.float32)
    g1 = _cone_glow(org, d, apex, axis, theta, frustum_len, 0.028)
    glow += g1[..., None] * np.asarray((1.0, 0.80, 0.38), np.float32)[None, None, :]
    if theta2 is not None and theta2_alpha > 0.003:
        g2 = _cone_glow(org, d, apex, axis, theta2, frustum_len, 0.050)
        glow += g2[..., None] * np.asarray((0.35, 0.78, 1.0), np.float32)[None, None, :] \
            * np.float32(theta2_alpha)
    # landmarks light up as the frustum admits them
    axv = np.asarray(axis, np.float64)
    axv = axv / np.linalg.norm(axv)
    ap = np.asarray(apex, np.float64)
    for lm in _LANDMARKS:
        v = np.asarray(lm, np.float64) - ap
        ang = math.degrees(math.acos(max(-1.0, min(1.0,
                             float(v @ axv) / max(np.linalg.norm(v), 1e-6)))))
        if ang < theta:
            pp = cam.project(lm)
            if pp:
                _stamp3(glow, pp[0] / 2, pp[1] / 2, 7, (1.0, 0.82, 0.45),
                        0.20 * (1.0 - ang / max(theta, 1.0)))
    hdr = hdr + glow
    im = _r3_finish3(hdr, exposure=exposure)
    # crisp frustum edge lines at full resolution
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    odr = ImageDraw.Draw(ov)
    axf = axv.astype(np.float32)
    tmp = np.array([0, 1, 0], np.float32)
    p1 = np.cross(axf, tmp)
    if np.linalg.norm(p1) < 0.1:
        p1 = np.cross(axf, np.array([0, 0, 1], np.float32))
    p1 = p1 / np.linalg.norm(p1)
    p2 = np.cross(axf, p1)
    for (perp, th, col, al) in ((p1, theta, GOLD, 150), (p2, theta, GOLD, 150),
                                (p1, theta2, CYAN, 0), (p2, theta2, CYAN, 0)):
        if th is None:
            continue
        a = al if col is GOLD else int(150 * theta2_alpha)
        if a <= 0:
            continue
        for sgn in (-1, 1):
            dirv = axf * math.cos(math.radians(th)) \
                + perp * (sgn * math.sin(math.radians(th)))
            pa = cam.project(ap)
            pb = cam.project(ap + dirv * frustum_len)
            if pa and pb:
                odr.line([(pa[0], pa[1]), (pb[0], pb[1])],
                         fill=col + (a,), width=2)
    # sensor outlines (projected rectangles)
    for s in sensors:
        if s.get("bright", 1.0) <= 0.003 or not s.get("outline"):
            continue
        corners = []
        for (dy, dz) in ((-1, -1), (-1, 1), (1, 1), (1, -1)):
            corners.append(cam.project((s["x"], s["cy"] + dy * s["hs"],
                                        s["cz"] + dz * s["ws"])))
        if all(corners):
            pts = [(c[0], c[1]) for c in corners]
            odr.line(pts + [pts[0]], fill=s["outline"] + (190,), width=2)
    im.alpha_composite(ov)
    return im


def _theta_track(t, anchors_list, values):
    """Smooth half-angle: values[i] holds from anchors_list[i] on,
    easing over 0.9 s from the previous value."""
    cur = values[0]
    for i in range(1, len(values)):
        if t >= anchors_list[i]:
            u = ease((t - anchors_list[i]) / 0.9)
            cur = values[i - 1] + (values[i] - values[i - 1]) * u
    return cur


_FULL_SENSOR = {"x": -1.15, "cy": 0.0, "cz": 0.0, "hs": 0.62, "ws": 1.10,
                "bright": 1.0, "org": (0.0, 0.0, 0.0), "outline": MUT}
_CROP_SENSOR = {"x": -1.13, "cy": 0.0, "cz": 0.0, "hs": 0.41, "ws": 0.73,
                "bright": 1.0, "org": (0.0, 0.0, 0.0), "outline": CYAN}
_MAIN_LENS = ((0.0, 0.0, 0.0), LENS_RS, LENS_CO)
_APEX = (0.35, 0.0, 0.0)
_AXIS = (1.0, 0.0, 0.0)


def _opening(t, A):
    """PLATE EXCEPTION (standard section 1): the mountain-lake
    vista IS the scene whose angle is being measured, so the FOV
    measurement stays over the plate, dimmed to 0.28 gain (<= 0.30).
    Bold, in-plane, coarse only: a frame line with corner ticks, a
    narrowing inset frame (the crop-zoom acting out the angle
    closing in), and a gold FOV cone from a viewpoint apex to the
    frame's right edge with a true angle arc at the apex. No
    hairlines. Headline, top band and the A[1] band line are the
    original overlays, unchanged."""
    plate = _plate("plate-vista.mp4").frame(t % 10.0).convert("RGB")
    a = np.asarray(plate).astype(np.float32) * 0.28
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    dr = ImageDraw.Draw(im)
    fa = ease(t / 0.8)
    if fa > 0.0:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        x0, y0, x1, y1 = 30, 30, W - 30, H - 30
        od.rectangle([x0, y0, x1, y1], outline=FG + (int(170 * fa),), width=3)
        L = 34
        for (px_, py_, dx, dy) in ((x0, y0, 1, 1), (x1, y0, -1, 1),
                                   (x0, y1, 1, -1), (x1, y1, -1, -1)):
            od.line([px_, py_, px_ + dx * L, py_], fill=FG + (int(240 * fa),), width=5)
            od.line([px_, py_, px_, py_ + dy * L], fill=FG + (int(240 * fa),), width=5)
        # narrowing inset frame: full vista -> 60% across t < A[2]
        u = clamp(t / max(A[2], 1.0))
        s = 1.0 - 0.40 * ease(u)
        cxm, cym = W / 2, H / 2
        iw, ih = (x1 - x0) * s / 2, (y1 - y0) * s / 2
        od.rectangle([cxm - iw, cym - ih, cxm + iw, cym + ih],
                     outline=GOLD + (int(230 * fa),), width=5)
        # FOV cone + true arc at the apex, measuring the vista
        apex = (170, 360)
        half = math.degrees(math.atan2(270, 1080))
        for sgn in (-1, 1):
            yy = 360 + sgn * 270
            od.line([apex, (1250, yy)], fill=GOLD + (int(235 * fa),), width=6)
        od.arc([apex[0] - 110, apex[1] - 110, apex[0] + 110, apex[1] + 110],
               start=-half, end=half,
               fill=GOLD + (int(235 * fa),), width=5)
        od.ellipse([apex[0] - 7, apex[1] - 7, apex[0] + 7, apex[1] + 7],
                   fill=GOLD + (int(240 * fa),))
        im.alpha_composite(ov)
    _paste_top_band(im, fa)
    text_a(im, (110, 84), "Focal length + frame = field of view",
           F(FB, 32), FG, hdr_gate(t))
    if t >= A[1]:
        ab = ease((t - A[1]) / 0.6)
        _paste_band(im, ab)
        _band_fit(im, 610, "One lens \u2014 the frame behind it decides the view", ab)
    return im



# ==================================================================
# BEAT 1 — Focal Length Plus Format Makes the Angle
# ==================================================================
_WEDGES = [
    # (sentence idx, mm label, degrees label, half-angle deg drawn)
    (3, "50 mm", "About 40° across", 20.0),
    (4, "24 mm", "More than 70° across", 36.9),
    (5, "85 mm", "About 24° across", 12.0),
    (6, "200 mm", "About 10° across", 5.2),
]


def beat1(t):
    A = anchors(1)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        return _opening(t, A)
    # CLEAN PANEL construction: one top-down FOV diagram. Lens at
    # x=220 (true biconvex profile, hero height 320), axis y=350,
    # full-frame sensor segment (36 mm wide -> 140 px tall, half 70)
    # on the axis to the right of the lens. The sensor DISTANCE is
    # exact for each focal length: d = 70 / tan(half-angle), with
    # half-angle = atan(18 / f) -- so the gold cone through the lens
    # centre carries the true angle, and the arc + in-plane degree
    # label state it. Steps follow the narration anchors.
    im = panel_im()
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Focal length + frame = field of view", f_big, FG,
           hdr_gate(t))
    LX, AY, SH = 340, 350, 70
    # (sentence idx, distance px, mm label, in-plane degree label)
    steps = [(3, 70 / math.tan(math.radians(20.0)), "50 mm", "\u2248 40\u00b0 across"),
             (4, 70 / math.tan(math.radians(36.87)), "24 mm", "More than 70\u00b0 across"),
             (5, 70 / math.tan(math.radians(11.98)), "85 mm", "\u2248 24\u00b0 across"),
             (6, 70 / math.tan(math.radians(5.16)), "200 mm", "\u2248 10\u00b0 across")]
    anch = [A[2]] + [A[s[0]] for s in steps]
    dists = [steps[0][1]] + [s[1] for s in steps]
    dist = _theta_track(t, anch, dists)
    sx = LX + dist
    a_in = ease((t - A[2]) / 0.8)
    cur = None
    for s in steps:
        if t >= A[s[0]]:
            cur = s
    top, bot, half_deg = cone_geometry(LX, AY, sx, SH)
    draw_axis2(dr, AY, a_in)
    cone_line(dr, top, bot, a_in)
    draw_arc2(dr, LX, AY, 92, half_deg, a_in)
    draw_lens2(im, LX, AY, 160, 26, a_in)
    dr = ImageDraw.Draw(im)
    draw_sensor2(dr, sx, AY, SH, FG, a_in)
    text_a(im, (LX, AY - 186), "Lens", f_sm, _pm(MUT, a_in), a_in, anchor="mm")
    # sensor label below the segment, offset away from the lens
    # tip (right-anchored for the far 200 mm sensor, left-anchored
    # otherwise) so it never sits on the glass or a cone line
    if sx > 900:
        text_a(im, (sx - 18, AY + SH + 30), "Full frame \u2014 36 mm wide",
               f_sm, _pm(MUT, a_in), a_in, anchor="rm")
    else:
        text_a(im, (sx + 18, AY + SH + 30), "Full frame \u2014 36 mm wide",
               f_sm, _pm(MUT, a_in), a_in, anchor="lm")
    if cur is None:
        text_a(im, (880, 360), "The angle that fits inside the frame",
               f_lab, FG, ease((t - A[1]) / 0.6) if t >= A[1] else 0.0,
               anchor="mm")
    else:
        _si, _d, mm_lab, deg_lab = cur
        # focal-length bracket under the axis + mm label (the old
        # wedge chip's wording, moved in-plane with the diagram)
        bc = _pm(GOLD, a_in)
        dr.line([LX, 505, sx, 505], fill=bc, width=3)
        for bx in (LX, sx):
            dr.line([bx, 497, bx, 513], fill=bc, width=3)
        text_a(im, ((LX + sx) / 2, 532), mm_lab, F(FB, 24), GOLD, a_in,
               anchor="mm")
        # degree label in the plane, just outside the arc's lower leg
        lx_ = LX + 200 * math.cos(math.radians(half_deg))
        ly_ = AY - 200 * math.sin(math.radians(half_deg)) - 34
        text_a(im, (lx_, ly_), deg_lab, F(FB, 24), GOLD, a_in, anchor="mm")
    # M5: the y=640 caption owns its baseline only until the A[9]
    # chip row arrives -- the chips (y 560-648) then own the bottom
    # zone alone, so the two layers never share a window. (A[9] since
    # the Dec 31, 2026 retitle inserted the datasheet bridging
    # sentence at index 8; the territories sentence is index 9.)
    if A[7] <= t < A[8]:
        text_a(im, (W / 2, 640), "Same camera, same sensor \u2014 the lens alone decides",
               f_lab, FG, ease((t - A[7]) / 0.6), anchor="mm")
    if t >= A[9]:
        _chip(im, dr, (90, 560, 430, 648), "Wide-angle",
              "35 mm and shorter", ease((t - A[9]) / 0.6), title_col=FG)
        _chip(im, dr, (470, 560, 810, 648), "Normal",
              "Around 50 mm", ease((t - A[9] - 0.25) / 0.6), title_col=FG)
        _chip(im, dr, (850, 560, 1190, 648), "Telephoto",
              "85 mm and beyond", ease((t - A[9] - 0.5) / 0.6), title_col=FG)
    return im


# ==================================================================
# BEAT 2 — Same Lens, Different Character
# ==================================================================
def _frame_scene(im, dr, t, A):
    """Kept for signature compatibility — beat2 now renders the
    whole frame in 3D (see beat2); this helper is unused."""
    return im


def _fov_base(im, t, A, alpha=1.0):
    """Shared 2D geometry for beat 2's frame comparisons: the same
    50 mm construction as beat 1 (lens x=220, axis y=350, full-frame
    sensor segment half 70 at the exact 50 mm distance). All format
    segments share this plane and scale. Returns (LX, AY, SX, SH)."""
    LX, AY, SH = 220, 350, 70
    SX = LX + 70 / math.tan(math.radians(20.0))
    dr = ImageDraw.Draw(im)
    top, bot, half_deg = cone_geometry(LX, AY, SX, SH)
    draw_axis2(dr, AY, alpha)
    cone_line(dr, top, bot, alpha)
    draw_arc2(dr, LX, AY, 92, half_deg, alpha)
    draw_lens2(im, LX, AY, 160, 26, alpha)
    dr = ImageDraw.Draw(im)
    draw_sensor2(dr, SX, AY, SH, FG, alpha)
    return LX, AY, SX, SH


def _frame_scene2(t, A, mode, alpha=1.0):
    """mode "crop": full frame, then the smaller sensor (same
    plane, same scale, segment 70/1.5) catching only the middle,
    its own narrower cyan cone. mode "larger": the larger frame
    (segment half 92, same plane/scale) with the full-frame segment
    kept as a dashed reference; its cone widens."""
    im = panel_im()
    f_sm = F(FR, 21)
    LX, AY, SX, SH = _fov_base(im, t, A, alpha)
    dr = ImageDraw.Draw(im)
    a_small = ease((t - A[1]) / 0.8) if t >= A[1] else 0.0
    text_a(im, (LX, 558), "The same 50 mm lens", f_sm, _pm(GOLD, alpha),
           alpha, anchor="mm")
    text_a(im, (SX, AY + 125), "Full frame", f_sm, _pm(MUT, alpha), alpha,
           anchor="mm")
    if mode == "crop":
        if a_small > 0.003:
            aa = a_small * alpha
            ch = SH / 1.5
            ctop, cbot, _ch = cone_geometry(LX, AY, SX, ch)
            cone_line(dr, ctop, cbot, aa, col=CYAN)
            draw_sensor2(dr, SX, AY, ch, CYAN, aa)
            text_a(im, (SX + 42, AY - 125), "Smaller sensor \u2014 catches only the middle",
                   f_sm, _pm(CYAN, aa), aa, anchor="lm")
        if t >= A[2]:
            _chip(im, dr, (830, 250, 1170, 338), "Crop factor 1.5\u00d7",
                  "The 50 behaves like a 75", ease((t - A[2]) / 0.6) * alpha)
    else:  # larger
        lh = 92
        ltop, lbot, _lh = cone_geometry(LX, AY, SX, lh)
        cone_line(dr, ltop, lbot, alpha)
        draw_sensor2(dr, SX, AY, lh, FG, alpha)
        draw_sensor2(dr, SX, AY, SH, MUT, alpha * 0.85, dashed_bar=True)
        text_a(im, (SX + 42, AY - 125), "Larger than full frame",
               f_sm, _pm(FG, alpha), alpha, anchor="lm")
    return im


def _phone_scene2(t, A, alpha=1.0):
    """The phone on the clean panel: a bold phone-body outline, a
    genuinely small biconvex lens (half-height 50) and a small
    sensor segment a few millimetres behind it -- the wide cone
    (the 24 mm-equivalent angle) pouring out of the tiny glass."""
    im = panel_im()
    dr = ImageDraw.Draw(im)
    AY = 400
    LX, SX, SHp = 520, 560, 30
    dr.rounded_rectangle([455, 215, 600, 585], 18, outline=_pm(EDGE, alpha),
                         width=3)
    top, bot, _hd = cone_geometry(LX, AY, SX, SHp, scene_x=180)
    draw_axis2(dr, AY, alpha * 0.55, x0=60, x1=760)
    cone_line(dr, top, bot, alpha)
    draw_lens2(im, LX, AY, 50, 10, alpha)
    dr = ImageDraw.Draw(im)
    draw_sensor2(dr, SX, AY, SHp, GOLD, alpha)
    return im


def beat2(t):
    A = anchors(2)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[4]:
        # construction fades out over the last 0.6 s before the
        # phone construction enters (standard section 4)
        a_out = 1.0 - ease((t - (A[4] - 0.6)) / 0.6) if t > A[4] - 0.6 else 1.0
        a_in = ease(t / 0.8) * a_out
        im = _frame_scene2(t, A, "crop", a_in)
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "Change the frame, not the lens", f_big, FG,
               hdr_gate(t))
        if t >= A[3]:
            ab = ease((t - A[3]) / 0.6) * a_out
            _paste_band(im, ab)
            _band_fit(im, 610, "An equivalent focal length \u2014 so the angle survives the translation",
                      ab)
        return im
    if t < A[5]:
        # the phone: a few millimetres of glass, a 24 mm equivalent
        a_ph = ease((t - A[4]) / 0.6) * \
            (1.0 - ease((t - (A[5] - 0.6)) / 0.6) if t > A[5] - 0.6 else 1.0)
        im = _phone_scene2(t, A, a_ph)
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "Change the frame, not the lens", f_big, FG,
               hdr_gate(t))
        text_a(im, (640, 620), "Phone lens \u2014 a handful of millimetres of glass",
               f_lab, FG, ease((t - A[4]) / 0.6) * a_ph, anchor="mm")
        _chip(im, dr, (830, 250, 1170, 338), "Advertised as 24 mm",
              "The equivalent \u2014 not the glass",
              ease((t - A[4] - 0.4) / 0.6) * a_ph)
        return im
    # larger frame, then the close. FINAL-BEAT EXIT (standard
    # section 4): from the last sentence's anchor (A[9]) the whole
    # construction -- diagram, labels, sub-line, chips -- fades
    # fully out within 1.5 s; the "Next --" line then stands alone
    # on the clean panel for the rest of the beat.
    exit_a = 1.0 - ease((t - A[9]) / 1.5) if t >= A[9] else 1.0
    a_in = ease((t - A[5]) / 0.8) * exit_a
    im = _frame_scene2(t, A, "larger", a_in)
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Change the frame, not the lens", f_big, FG,
           hdr_gate(t) * exit_a)
    if t >= A[6]:
        # M4 hard gap: sub-line centre >= headline_top(84)+size(32)
        # + sub_size/2(13) + 10 = 139; 150 also keeps >=20 px clear
        # of the A[9] line at y=196 below it.
        text_a(im, (W / 2, 150), "The glass never changes \u2014 the company it keeps does",
               f_lab, GOLD, ease((t - A[6]) / 0.6) * exit_a, anchor="mm")
    if A[7] <= t < A[9]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "Focal length is a length, not a view \u2014 the view is what the length does to a frame",
                  ease((t - A[7]) / 0.6))
    if t >= A[9]:
        text_a(im, (W / 2, 196), "Next \u2014 when the lens bends some rays, and some colors, more faithfully than others",
               f_sm, MUT, ease((t - A[9]) / 0.6), anchor="mm")
    return im


if __name__ == "__main__":
    # Landscape only: the portrait cut is derived from the
    # landscape segments in build_umbrella.py (blurred pad), as in
    # the convex-lens 3D upgrade. (The old render_port entry point
    # never existed in this file.)
    render(1, beat1); render(2, beat2)
    print("CLIPS DONE")
