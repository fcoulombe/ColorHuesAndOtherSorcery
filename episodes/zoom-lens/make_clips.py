"""Animated clips for the Zoom Lens episode — What is a Zoom Lens? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
the same day (Ep51, closing the Optics and Lenses section).
Four beats rendered at FULL segment length (no looping in the
build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json. Cinematic plates carry the scene beats
per the owner's Dec 14, 2026 cinematic-first ruling;
programmatic overlays carry the information; the moving groups
and the aperture geometry are genuinely diagrammatic and stay
drawn:

  Beat 1 — the extending-zoom plate under the opening, then
  the drawn barrel: element groups sliding on the axis while
  the focal-length readout travels 24 to 70 mm; the element
  census chip.
  Beat 2 — drawn: the zooming group and its cam-choreographed
  compensator holding the image plane still (parfocal), then
  the varifocal cheat — the image plane drifting while
  autofocus forgives. The prime-versus-zoom verdict stays
  the draft's design-bargain statement (owner's flag): it is
  carried by the narration and the qualitative ledger, never
  printed as a verdict on any specific modern lens.
  Beat 3 — the ratio rows (24-70 and 18-55 are both 3x;
  24-240 a 10x superzoom), then the aperture bargain drawn:
  the pupil against the stretching focal length, F3.5-5.6
  against constant F2.8 (glyph forms on screen; the spoken
  forms stay in the narration and captions, per the draft).
  Beat 4 — the honest ledger, prime panel against zoom
  panel; the section recap chips (shapes, measure, errors,
  skin, motions); the handoff to Exposure as a band — no
  episode number on screen, as everywhere in the series.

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
TAIL_PAD = {1: 0.37, 2: 0.05, 3: 0.24}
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
_CINE_PLATE = os.path.join(CLIPS, "plate-zoom.mp4")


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


def _plate_frame():
    """The next graded cinematic plate frame as a finished image —
    for a beat that IS the plate: a photographic hero shot used
    full-frame (the caller sets _FRAME_PANEL, so render() does not
    key a scene over it a second time)."""
    if (W, H) not in _PLATE_CACHE:
        _PLATE_CACHE[(W, H)] = _PlateBG(_CINE_PLATE, W, H)
    b = _PLATE_CACHE[(W, H)].next()
    return Image.fromarray(np.clip(b, 0, 255).astype(np.uint8))


_FRAME_PANEL = [False]


def render(idx, fn):
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    fd = os.path.join(FRAMES, f"beat{idx}"); os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd):
        os.remove(os.path.join(fd, old))
    for k in range(n):
        _FRAME_PANEL[0] = False
        _fr = fn(k / FPS)
        # Panel-mode frames (clean dark 2D constructions, per the
        # Dec 28, 2026 optics 2D standard) bypass the plate composite.
        (_fr if _FRAME_PANEL[0] else _cine(_fr)).save(
            os.path.join(fd, f"{k:04d}.png"))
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
# 2D CONSTRUCTIONS (Dec 28, 2026 optics 2D standard): every
# element-group diagram is redrawn as a clean 2D construction on
# the solid dark panel (10, 10, 14). Elements are TRUE profiles
# from circular arcs (biconvex / biconcave / meniscus /
# plano-convex), glass blue (120, 170, 255) at alpha ~95, outline
# (200, 220, 255) width 6, textbook rim arrowheads. The whole
# train is drawn at ONE consistent scale in every beat and zoom
# state: front and rear groups and the sensor bar never move;
# only the variator and compensator translate -- group motion is
# the visible point. Parent-sphere device (standard SS2, amended
# 19:49 EST): SKIPPED for this episode -- no beat introduces a
# single element's shape and curvature is never the subject; the
# subject is group motion, and full circles around six train
# elements would be exactly the clutter the standard warns
# against.
# ==================================================================
PANEL_BG = (10, 10, 14)
GLASS2 = (120, 170, 255)
GLASS2_LINE = (200, 220, 255)
AXIS_Y = 340
SENSOR_X2 = 1100


def _panel():
    _FRAME_PANEL[0] = True
    im = Image.new("RGBA", (W, H), PANEL_BG + (255,))
    # faint top gradient band (also serves the header pill)
    top = np.zeros((H, W, 4), dtype=np.uint8)
    prof = np.clip(1.0 - np.arange(H) / 200.0, 0, 1) * 26
    top[..., 3] = np.repeat(prof[:, None].astype(np.uint8), W, axis=1)
    im.alpha_composite(Image.fromarray(top, "RGBA"), (0, 0))
    return im


def _surf_x(kind, s, r0, h):
    """Half-profile x-offset of one surface at height y (circular
    arc through (s, 0) and (r0, +/-h)); kind: +1 bulging right,
    -1 dished right, 0 flat at s."""
    if kind == 0:
        return lambda y: s
    if s - r0 < 2.0:
        r0 = s - 2.0
    R = (h * h + (s - r0) ** 2) / (2.0 * (s - r0))
    if kind > 0:   # convex toward +x: centre of curvature left of apex
        return lambda y: s - R + math.sqrt(max(R * R - y * y, 0.0))
    # concave toward +x: centre of curvature right of the dish
    return lambda y: s + R - math.sqrt(max(R * R - y * y, 0.0))


def _el2(dr, cx, cy, h, kind, alpha=1.0, s=17.0, r0=4.0):
    """One true-profile element centred at cx. kind in
    {biconvex, biconcave, meniscus, plano-convex}."""
    n = 36
    ys = [-h + 2 * h * i / n for i in range(n + 1)]
    if kind == "biconvex":
        # both faces bulge out: same arc offset on both sides
        fx = _surf_x(+1, s, r0, h)
        bx = _surf_x(+1, s, r0, h)
        front = [(cx + fx(y), cy + y) for y in ys]
        back = [(cx - bx(y), cy + y) for y in ys]
    elif kind == "biconcave":
        # both faces dish in: offset is thin (r0) at the centre,
        # thick (s) at the rim, on both sides
        def dish(y, s=s, r0=r0, h=h):
            return _surf_x(-1, s, r0, h)(y) - (s - r0)
        front = [(cx + dish(y), cy + y) for y in ys]
        back = [(cx - dish(y), cy + y) for y in ys]
    elif kind == "meniscus":  # crescent: convex front, concave
        # back -- a dish opening left, so both faces curve the
        # same way and the shell is a true crescent
        fx = _surf_x(+1, s, s - 6, h)
        front = [(cx + fx(y), cy + y) for y in ys]
        back = [(cx - (s - fx(y) + 1), cy + y) for y in ys]
    else:  # plano-convex: flat back, convex front
        front = [(cx + _surf_x(+1, s, r0, h)(y), cy + y) for y in ys]
        back = [(cx - s, cy + y) for y in ys]
    poly = front + back[::-1]
    # glass blue at alpha ~95 over the panel, as an opaque blend
    # (the draw layer does not alpha-composite polygons)
    fill = mix(PANEL_BG, GLASS2, 0.55 * alpha)
    dr.polygon(poly, fill=fill + (255,))
    line = mix(PANEL_BG, GLASS2_LINE, alpha)
    dr.line(poly + [poly[0]], fill=line, width=6)
    # textbook rim arrowheads on the axis ends of the element
    out = 1 if kind in ("biconvex", "plano-convex", "meniscus") else -1
    for sgn in (-1, 1):
        y0 = cy + sgn * h
        for da in (0.55, -0.55):
            dr.line([(cx, y0), (cx + out * 15 * math.sin(da),
                                y0 + sgn * 15 * math.cos(da))],
                    fill=line, width=5)


def _axis2(dr, x0, x1, cy, alpha=1.0):
    col = mix(PANEL_BG, MUT, alpha)
    dr.line([(x0, cy), (x1, cy)], fill=col, width=3)
    arrow(dr, (x1 - 18, cy), (x1, cy), fill=col, width=3, head=11)


def _sensor2(dr, x, cy, alpha=1.0, label=None, lab_alpha=None, hh=130):
    col = mix(PANEL_BG, EDGE, alpha)
    dr.rectangle([x - 5, cy - hh, x + 5, cy + hh], fill=col)
    dr.line([(x, cy - hh), (x, cy + hh)],
            fill=mix(PANEL_BG, FG, alpha), width=4)
    if label:
        text_a(_CUR_IM[0], (x - 16, cy - 148), label, F(FR, 21),
               MUT, alpha if lab_alpha is None else lab_alpha,
               anchor="rm")


_CUR_IM = [None]


def _f_tick(dr, x, cy, alpha=1.0, col=None):
    c = mix(PANEL_BG, col or FG, alpha)
    dr.line([(x, cy - 9), (x, cy + 9)], fill=c, width=4)
    text_a(_CUR_IM[0], (x, cy + 150), "F", F(FR, 24), c, alpha,
           anchor="mm")


def _train2(im, u, comp_u=None, alpha=1.0, varifocal=False):
    """The zoom train at the one consistent scale. Returns the
    x-positions the labels need. u: zoom parameter (0 wide,
    1 tele). comp_u: zoom parameter the compensator is FROZEN at
    (varifocal cheat); None = compensator rides its cam."""
    dr = ImageDraw.Draw(im)
    cy = AXIS_Y
    _axis2(dr, 80, 1180, cy, alpha)
    # barrel outline (static)
    dr.rounded_rectangle([150, cy - 150, 1050, cy + 150], 22,
                         outline=mix(PANEL_BG, EDGE, alpha), width=3)
    vx = 470 + 210 * u
    cu = u if comp_u is None else comp_u
    # compensator rides the SOLVED cam curve (non-linear in u)
    cx_comp = 735 + 150 * (_interp(_COMP_S, cu) - _COMP_S[0]) \
        / (_COMP_S[-1] - _COMP_S[0])
    groups = [
        ("front", 250, [("biconvex", 228, 15.0), ("meniscus", 272, 13.0)]),
        ("variator", vx, [("biconcave", vx - 20, 16.0),
                          ("biconvex", vx + 30, 15.0)]),
        ("compensator", cx_comp, [("biconvex", cx_comp, 20.0)]),
        ("rear", 945, [("biconvex", 922, 15.0),
                       ("plano-convex", 966, 13.0)]),
    ]
    # rays first (under the glass): parallel bundle from the left,
    # bent at the principal plane H' to the focal point on the
    # sensor. H' travels as the groups move; F stays on the sensor.
    hx = 985 - 175 * u
    if varifocal:
        err = _img_err(u, _comp_x(u, frozen_u=comp_u))
        cross_x = SENSOR_X2 + err * 260.0
    else:
        cross_x = float(SENSOR_X2)
    glow = mix(PANEL_BG, GOLD, alpha * 0.35)
    gold = mix(PANEL_BG, GOLD, alpha)
    for dy in (-72, 0, 72):
        pts = [(80, cy + dy), (hx, cy + dy), (cross_x, cy)]
        if varifocal and cross_x < SENSOR_X2 - 4:
            # crossed early: the bundle diverges again and lands
            # spread (inverted) on the fixed sensor -- the blur
            y_s = -dy * (SENSOR_X2 - cross_x) / max(cross_x - hx, 40.0)
            pts.append((SENSOR_X2, cy + y_s))
        dr.line(pts, fill=glow, width=12)
        dr.line(pts, fill=gold, width=6)
    arrow(dr, ((cross_x if not varifocal else SENSOR_X2) - 70, cy),
          (cross_x if not varifocal else SENSOR_X2, cy),
          fill=gold, width=5, head=12)
    for _name, _gx, els in groups:
        for kind, ex, s in els:
            _el2(dr, ex, cy, 118, kind, alpha, s=s)
    # principal plane H' (dashed) + its tick; F tick on the sensor
    for yy in range(cy - 140, cy + 140, 24):
        dr.line([(hx, yy), (hx, yy + 12)],
                fill=mix(PANEL_BG, MUT, alpha), width=3)
    text_a(im, (hx - 12, cy + 150), "H′", F(FR, 21), MUT, alpha,
           anchor="rm")
    _f_tick(dr, SENSOR_X2, cy, alpha)
    _sensor2(dr, SENSOR_X2, cy, alpha)
    # focal-length dimension: H' -> F, below the barrel
    dy_ = cy + 168
    dr.line([(hx, dy_), (SENSOR_X2, dy_)],
            fill=mix(PANEL_BG, GOLD, alpha), width=3)
    arrow(dr, (hx + 16, dy_), (hx, dy_), fill=mix(PANEL_BG, GOLD, alpha),
          width=3, head=10)
    arrow(dr, (SENSOR_X2 - 16, dy_), (SENSOR_X2, dy_),
          fill=mix(PANEL_BG, GOLD, alpha), width=3, head=10)
    text_a(im, ((hx + SENSOR_X2) / 2, dy_ - 18), "f", F(FR, 21),
           GOLD, alpha, anchor="mm")
    return {"variator": vx, "compensator": cx_comp, "front": 250,
            "rear": 945, "sensor": SENSOR_X2, "hx": hx,
            "cross_x": cross_x}


def _cam_curve(dr, x0, y0, alpha):
    """The compensator's cam curve, drawn from the solved
    _COMP_S table: variator travel across, compensator travel up."""
    pts = [(x0 + i * (340 / 16.0), y0 - s * 44.0)
           for i, s in enumerate(_COMP_S)]
    col = mix(PANEL_BG, CYAN, alpha)
    dr.line([(x0, y0 - 42), (x0, y0 + 8)],
            fill=mix(PANEL_BG, MUT, alpha), width=2)
    for i in range(len(pts) - 1):
        dr.line([pts[i], pts[i + 1]], fill=col, width=4)
    dr.line([(x0, y0 + 8), (x0 + 340, y0 + 8)],
            fill=mix(PANEL_BG, MUT, alpha), width=2)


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


def _barrel(dr, x0, x1, cy, hh=120):
    dr.rounded_rectangle([x0, cy - hh, x1, cy + hh], 26, outline=MUT,
                         width=3)



# ==================================================================
# 3D UPGRADE (owner direction, Dec 27, 2026): the flat drawn lens
# diagrams are replaced by a genuine numpy 3D renderer in the
# scattering/convex-lens pattern — half-resolution HDR, tone-mapped
# and upscaled, text/chips drawn at full resolution afterwards.
#
# The zoom is a real rig: a cutaway barrel holding six glass
# elements in four groups (front pair, variator doublet with a true
# biconcave element, compensator, rear). The camera rays are
# refracted through BOTH spherical surfaces of every element with
# Snell's law (n = 1.52), so the glass is genuinely seen through.
# The groups PHYSICALLY TRANSLATE along the axis with the zoom
# parameter u: the variator travels -1.01 -> +0.42 and the
# compensator rides a cam curve solved at import from a paraxial
# thin-group model (f = +4.19 / -1.38 / +1.66 / +3.65) so the image
# plane stays nailed to the sensor through the whole range —
# parfocal behaviour computed, not claimed. Freeze the compensator
# (varifocal) and the same model gives a real focus error, which
# drives the sensor blur and the bundle's missed crossing. The
# golden bundle rays are traced through the thin groups ray-by-ray
# (bend at each group's principal plane, split across its glass),
# and the sensor carries a live pinhole render of a 3D diorama
# whose field of view follows the solved focal length f(u) — the
# wide-to-tele rush on the sensor is real geometry. No text is
# baked into the scenes.
# ==================================================================
RW, RH = 640, 360
N_GLASS = 1.52
SENSOR_X = 3.10

from PIL import ImageFilter


class _Cam:
    def __init__(self, pos, look, fov=46.0, rw=RW, rh=RH, ow=W, oh=H):
        self.pos = np.asarray(pos, np.float32)
        fwd = np.asarray(look, np.float32) - self.pos
        fwd = fwd / np.linalg.norm(fwd)
        right = np.cross(fwd, np.array([0, 1, 0], np.float32))
        right = right / np.linalg.norm(right)
        up = np.cross(right, fwd)
        self.fwd, self.right, self.up = fwd, right, up
        self.tanf = math.tan(math.radians(fov) / 2.0)
        self.fov = fov
        self.rw, self.rh, self.ow, self.oh = rw, rh, ow, oh

    def rays(self):
        rw, rh = self.rw, self.rh
        xs = ((np.arange(rw) + 0.5) / rw * 2 - 1) * self.tanf * (rw / rh)
        ys = ((np.arange(rh) + 0.5) / rh * 2 - 1) * self.tanf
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
        xn = float(v @ self.right) / (z * self.tanf * (self.rw / self.rh))
        yn = float(v @ self.up) / (z * self.tanf)
        return ((xn * 0.5 + 0.5) * self.ow, (0.5 - yn * 0.5) * self.oh, z)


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


_DITHER = {}


def _r3_finish(hdr, cam, exposure=1.12):
    img = 1.0 - np.exp(-np.maximum(hdr, 0) * exposure)
    # one light 3-tap smoothing at half res (edge-replicated via
    # slicing, no pad) before the upscale -- anti-banding, cheap
    for _ in range(2):
        img = (np.concatenate([img[:, :1], img[:, :-1]], axis=1)
               + 2 * img + np.concatenate([img[:, 1:], img[:, -1:]], axis=1)) * 0.25
        img = (np.concatenate([img[:1], img[:-1]], axis=0)
               + 2 * img + np.concatenate([img[1:], img[-1:]], axis=0)) * 0.25
    chans = []
    for c in range(3):
        f = Image.fromarray(img[..., c].astype(np.float32)) \
            .resize((cam.ow, cam.oh), Image.BICUBIC)
        chans.append(np.asarray(f, np.float32))
    arr = np.stack(chans, axis=2)
    key = (cam.ow, cam.oh)
    if key not in _DITHER:
        rng = np.random.RandomState(777)
        _DITHER[key] = (rng.rand(cam.oh, cam.ow, 1).astype(np.float32)
                        - 0.5) * (1.5 / 255.0)
    out = np.clip((arr + _DITHER[key]) * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGB").convert("RGBA")


# ------------------------------------------------------------------
# Thin-group zoom model (paraxial, solved at import). Groups:
# front f=+4.19 @ -2.05, variator f=-1.38 travelling, compensator
# f=+1.66 on its cam, rear f=+3.65 @ 1.93. The compensator cam
# curve s(u) is bisected so the image plane stays at SENSOR_X.
# ------------------------------------------------------------------
def _thin(u, comp_x):
    xz = -1.01 + 1.43 * u
    groups = [(-2.05, 4.19), (xz + 0.22, -1.38), (comp_x, 1.66),
              (1.93, 3.65)]
    M = np.eye(2)
    xprev = None
    for (x, f) in groups:
        if xprev is not None:
            M = np.array([[1.0, x - xprev], [0.0, 1.0]]) @ M
        M = np.array([[1.0, 0.0], [-1.0 / f, 1.0]]) @ M
        xprev = x
    f_eff = -1.0 / M[1, 0]
    img = groups[-1][0] - M[0, 0] / M[1, 0]
    return f_eff, img


def _solve_comp_s(u):
    lo, hi = -0.8, 1.1
    for _ in range(42):
        mid = 0.5 * (lo + hi)
        if _thin(u, 1.01 + mid)[1] < SENSOR_X:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


_ZGRID = [i / 16.0 for i in range(17)]
_COMP_S = [_solve_comp_s(u) for u in _ZGRID]
_FOCAL = [_thin(u, 1.01 + s)[0] for u, s in zip(_ZGRID, _COMP_S)]


def _interp(tab, u):
    u = clamp(u)
    x = u * 16.0
    i = min(15, int(x))
    return tab[i] + (tab[i + 1] - tab[i]) * (x - i)


def _comp_x(u, frozen_u=None):
    if frozen_u is not None:
        return 1.01 + _interp(_COMP_S, frozen_u)
    return 1.01 + _interp(_COMP_S, u)


def _focal(u):
    return _interp(_FOCAL, u)


def _img_err(u, comp_x):
    return _thin(u, comp_x)[1] - SENSOR_X


def _variator_x(u):
    return -1.01 + 1.43 * u


# ------------------------------------------------------------------
# Glass elements (visual solids). Tuple: (kind, cx, RS, ht)
# convex: intersection of two spheres radius RS, centres cx +/- (RS-ht)
# concave: biconcave — outside two spheres radius RS centred
# cx -/+ (RS+ht), clipped to its aperture and edge thickness.
# ------------------------------------------------------------------
CONCAVE_AP = 1.10


def _elements(u, comp_x, front_ext=0.0, scale=1.0):
    xz = _variator_x(u)
    els = [
        ("convex", -2.48 - front_ext, 5.0, 0.16),
        ("convex", -2.02 - front_ext, 4.3, 0.20),
        ("concave", xz, 1.44, 0.09),
        ("convex", xz + 0.45, 2.6, 0.20),
        ("convex", comp_x, 1.9, 0.30),
        ("convex", 1.93, 3.8, 0.22),
    ]
    if scale != 1.0:
        els = [(k, cx * scale, rs, ht) for (k, cx, rs, ht) in els]
    return els


def _el_ap(el):
    kind, cx, RS, ht = el
    if kind == "convex":
        return math.sqrt(max(RS * RS - (RS - ht) ** 2, 0.01))
    return CONCAVE_AP


def _concave_edge(el):
    kind, cx, RS, ht = el
    return ht + RS - math.sqrt(max(RS * RS - CONCAVE_AP ** 2, 0.01))


def _refract_v(I, N, eta):
    """Vectorised Snell: I, N (...,3) unit, N opposing I.
    Returns refracted dir (reflected where TIR)."""
    cosi = np.clip(np.einsum('ijk,ijk->ij', I, N), 0, 1)
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    ok = k >= 0
    out = eta * I + (eta * cosi - np.sqrt(np.maximum(k, 0)))[..., None] * N
    refl = I - 2.0 * np.einsum('ijk,ijk->ij', I, N)[..., None] * N
    out = np.where(ok[..., None], out, refl)
    return out / np.maximum(np.linalg.norm(out, axis=2, keepdims=True), 1e-6)


def _sph_roots(org, d, cenx, RS):
    oc = org - np.array([cenx, 0, 0], np.float32)
    b = np.einsum('ijk,k->ij', d, oc.astype(np.float32))
    cc = float(oc @ oc) - RS * RS
    disc = b * b - cc
    sq = np.sqrt(np.maximum(disc, 0))
    return -b - sq, -b + sq, disc


def _glass_element(org, d, el):
    """Per-element glass geometry: (hit, t_in, P, N, td_out, t_exit).
    Shading is done once later for the winning element."""
    kind, cx, RS, ht = el
    shape = d.shape[:2]
    miss = (np.zeros(shape, bool), np.full(shape, 1e9, np.float32),
            None, None, None, None)
    if kind == "convex":
        coff = RS - ht
        tnA, tfA, dA = _sph_roots(org, d, cx + coff, RS)
        tnB, tfB, dB = _sph_roots(org, d, cx - coff, RS)
        t_in = np.maximum(tnA, tnB)
        t_far = np.minimum(tfA, tfB)
        hit = (dA > 0) & (dB > 0) & (t_in > 0.05) & (t_in < t_far)
        if not hit.any():
            return miss
        P = org[None, None, :] + d * np.maximum(t_in, 0)[..., None]
        cenA = np.array([cx + coff, 0, 0], np.float32)
        cenB = np.array([cx - coff, 0, 0], np.float32)
        cen_in = np.where((tnA >= tnB)[..., None], cenA[None, None, :],
                          cenB[None, None, :])
        N = (P - cen_in) / RS
        td = _refract_v(d, N, np.float32(1.0 / N_GLASS))

        def sph_from(P0, dv, cenx):
            oc = P0 - np.array([cenx, 0, 0], np.float32)[None, None, :]
            b = np.einsum('ijk,ijk->ij', dv, oc)
            cc = np.einsum('ijk,ijk->ij', oc, oc) - RS * RS
            disc = b * b - cc
            sq = np.sqrt(np.maximum(disc, 0))
            return -b + sq, disc
        tf1, _ = sph_from(P, td, cx + coff)
        tf2, _ = sph_from(P, td, cx - coff)
        use1 = (tf1 > 1e-3) & ((tf1 <= tf2) | (tf2 <= 1e-3))
        t_exit = np.where(use1, tf1, tf2)
        cen_out = np.where(use1[..., None], cenA[None, None, :],
                           cenB[None, None, :])
        P2 = P + td * np.maximum(t_exit, 0)[..., None]
        N2 = (P2 - cen_out) / RS
        td_out = _refract_v(td, -N2, np.float32(N_GLASS))
        return hit, t_in.astype(np.float32), P, N, td_out, \
            t_exit.astype(np.float32)
    # ---- biconcave, candidate-boundary method ----
    se = _concave_edge(el)
    cL = cx - (RS + ht)
    cR = cx + (RS + ht)

    def inside(tt):
        P = org[None, None, :] + d * tt[..., None]
        rad2 = P[..., 1] ** 2 + P[..., 2] ** 2
        dL = np.sqrt(np.sum((P - np.array([cL, 0, 0], np.float32)) ** 2, axis=2))
        dR = np.sqrt(np.sum((P - np.array([cR, 0, 0], np.float32)) ** 2, axis=2))
        return (np.abs(P[..., 0] - cx) <= se) & (rad2 <= CONCAVE_AP ** 2) \
            & (dL >= RS) & (dR >= RS), P

    tnL, tfL, discL = _sph_roots(org, d, cL, RS)
    tnR, tfR, discR = _sph_roots(org, d, cR, RS)
    with np.errstate(divide="ignore", invalid="ignore"):
        tpl0 = np.where(np.abs(d[..., 0]) > 1e-6,
                        (cx - se - org[0]) / np.where(np.abs(d[..., 0]) > 1e-6, d[..., 0], 1), -1e9)
        tpl1 = np.where(np.abs(d[..., 0]) > 1e-6,
                        (cx + se - org[0]) / np.where(np.abs(d[..., 0]) > 1e-6, d[..., 0], 1), -1e9)
    ocyz = org[1:]
    a = d[..., 1] ** 2 + d[..., 2] ** 2
    b = 2 * (d[..., 1] * ocyz[0] + d[..., 2] * ocyz[1])
    cc = float(ocyz @ ocyz) - CONCAVE_AP ** 2
    discc = b * b - 4 * a * cc
    sqc = np.sqrt(np.maximum(discc, 0))
    tc0 = np.where(a > 1e-8, (-b - sqc) / np.maximum(2 * a, 1e-8), -1e9)
    tc1 = np.where(a > 1e-8, (-b + sqc) / np.maximum(2 * a, 1e-8), -1e9)
    # Entry = the smallest boundary crossing whose point lies in
    # the closed solid (checked AT the point, no epsilon tests --
    # epsilon inside/outside tests speckled at grazing angles).
    # Entry-type crossings only: exiting a dent sphere, entering
    # the aperture cylinder, or crossing an edge plane.
    cands = [(tfL, "L"), (tfR, "R"), (tpl0, "P"), (tpl1, "P"), (tc0, "C")]
    best_t = np.full(shape, 1e9, np.float32)
    best_N = np.zeros(shape + (3,), np.float32)
    cenL = np.array([cL, 0, 0], np.float32)
    cenR = np.array([cR, 0, 0], np.float32)
    for cand, kind in cands:
        P = org[None, None, :] + d * np.maximum(cand, 0)[..., None]
        rad = np.sqrt(P[..., 1] ** 2 + P[..., 2] ** 2)
        dL = np.sqrt(np.sum((P - cenL) ** 2, axis=2))
        dR = np.sqrt(np.sum((P - cenR) ** 2, axis=2))
        valid = (cand > 0.05) & (cand < best_t) \
            & (np.abs(P[..., 0] - cx) <= se + 2e-3) \
            & (rad <= CONCAVE_AP + 2e-3) & (dL >= RS - 2e-3) \
            & (dR >= RS - 2e-3)
        if not valid.any():
            continue
        if kind == "L":
            N = -(P - cenL) / RS
        elif kind == "R":
            N = -(P - cenR) / RS
        elif kind == "P":
            N = np.zeros(shape + (3,), np.float32)
            N[..., 0] = np.where(P[..., 0] < cx, -1.0, 1.0)
        else:
            N = np.zeros(shape + (3,), np.float32)
            N[..., 1] = P[..., 1]
            N[..., 2] = P[..., 2]
            N = N / np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-6)
        best_t = np.where(valid, cand, best_t)
        best_N = np.where(valid[..., None], N, best_N)
    hit = best_t < 1e8
    if not hit.any():
        return miss
    P = org[None, None, :] + d * np.maximum(best_t, 0)[..., None]
    td = _refract_v(d, best_N, np.float32(1.0 / N_GLASS))
    # exit: travel the centre thickness at the entry height to the
    # far dent surface (sphere centred cR), refract out there.
    rad_in = np.sqrt(P[..., 1] ** 2 + P[..., 2] ** 2)
    s_here = (RS + ht) - np.sqrt(np.maximum(RS * RS - rad_in ** 2, 0.0))
    with np.errstate(divide="ignore", invalid="ignore"):
        t_exit = np.where(td[..., 0] > 0.15,
                          (cx + s_here - P[..., 0]) / np.where(td[..., 0] > 0.15, td[..., 0], 1),
                          2 * ht / np.maximum(np.abs(td[..., 0]), 0.2))
    t_exit = np.clip(t_exit, 0.02, 3.0)
    # exit refraction evaluated on the element's exit plane: the
    # far dent's exact sphere exit makes the through-direction
    # flip per-pixel at grazing angles (env sun disc speckles);
    # the plane exit keeps the through-view smooth while the
    # entry refraction above carries the real divergence.
    Npl = np.zeros(td.shape, np.float32)
    Npl[..., 0] = -1.0
    td_out = _refract_v(td, Npl, np.float32(N_GLASS))
    return hit, best_t.astype(np.float32), P, best_N, td_out, \
        t_exit.astype(np.float32)


def _el_bbox(cam, el):
    kind, cx, RS, ht = el
    ex = ht if kind == "convex" else _concave_edge(el)
    ap = _el_ap(el)
    pr = []
    for dx in (-ex, ex):
        for dy in (-ap, ap):
            for dz in (-ap, ap):
                p = cam.project((cx + dx, dy, dz))
                if p:
                    pr.append(p)
    if not pr:
        return None
    xs = [p[0] / cam.ow * cam.rw for p in pr]
    ys = [p[1] / cam.oh * cam.rh for p in pr]
    x0 = max(0, int(min(xs)) - 3); x1 = min(cam.rw, int(max(xs)) + 4)
    y0 = max(0, int(min(ys)) - 3); y1 = min(cam.rh, int(max(ys)) + 4)
    if x1 <= x0 or y1 <= y0:
        return None
    return y0, y1, x0, x1


def _glass_pass(cam, d, els):
    """Composite all elements: shade only the nearest hit per pixel.
    Each element's geometry is evaluated only inside its projected
    bounding box (the elements are small on screen)."""
    org = cam.pos
    shape = d.shape[:2]
    win_t = np.full(shape, 1e9, np.float32)
    win_N = np.zeros(shape + (3,), np.float32)
    win_td = np.zeros(shape + (3,), np.float32)
    win_tx = np.zeros(shape, np.float32)
    for el in els:
        bb = _el_bbox(cam, el)
        if bb is None:
            continue
        y0, y1, x0, x1 = bb
        hit, t_in, P, N, td_out, t_exit = _glass_element(
            org, d[y0:y1, x0:x1], el)
        if P is None:
            continue
        wt = win_t[y0:y1, x0:x1]
        m = hit & (t_in < wt)
        if not m.any():
            continue
        win_t[y0:y1, x0:x1] = np.where(m, t_in, wt)
        wN = win_N[y0:y1, x0:x1]
        wN[:] = np.where(m[..., None], N, wN)
        wT = win_td[y0:y1, x0:x1]
        wT[:] = np.where(m[..., None], td_out, wT)
        wx = win_tx[y0:y1, x0:x1]
        wx[:] = np.where(m, t_exit, wx)
    hit = win_t < 1e8
    if not hit.any():
        return hit, None, None, None, win_t
    N = win_N
    V = -d
    ndv = np.clip(np.einsum('ijk,ijk->ij', N, V), 0, 1)
    fres = 0.04 + 0.96 * np.power(1.0 - ndv, 5.0)
    R = 2.0 * ndv[..., None] * N - V
    R = R / np.maximum(np.linalg.norm(R, axis=2, keepdims=True), 1e-6)
    env_r = _env(R)
    spec = np.power(np.clip(np.einsum('ijk,k->ij', R, _SUN), 0, 1), 90.0)
    wrap = np.clip((np.einsum('ijk,k->ij', N, _SUN) + 0.6) / 1.6, 0, 1)
    thick = np.clip(win_tx, 0, 3)
    body = np.asarray((0.075, 0.155, 0.250), np.float32)[None, None, :] \
        * (0.40 + 1.05 * wrap[..., None]) \
        * np.exp(-thick[..., None]
                 * np.asarray((0.10, 0.05, 0.02), np.float32)[None, None, :])
    rim = np.power(1.0 - ndv, 3.0)
    col = env_r * (fres[..., None] * 2.2) + body \
        + (rim * (0.25 + 0.75 * wrap))[..., None] \
        * np.asarray((0.10, 0.16, 0.24), np.float32)[None, None, :] \
        + (spec * 4.5)[..., None] \
        * np.asarray((1.0, 0.93, 0.78), np.float32)[None, None, :]
    alpha = np.clip(0.26 + 1.05 * fres, 0, 0.94)
    through = _env(win_td) * np.asarray((0.82, 0.92, 1.05), np.float32)
    col = through * (1 - alpha[..., None]) + col
    return hit, col.astype(np.float32), alpha, through, win_t


# ------------------------------------------------------------------
# Opaque geometry: box tracer (sensor body, aperture blades)
# ------------------------------------------------------------------
def _box_hit(org, d, lo, hi):
    lo = np.asarray(lo, np.float32)
    hi = np.asarray(hi, np.float32)
    with np.errstate(divide="ignore", invalid="ignore"):
        t0 = (lo - org) / np.where(np.abs(d) < 1e-7, 1e-7, d)
        t1 = (hi - org) / np.where(np.abs(d) < 1e-7, 1e-7, d)
    tmin = np.maximum.reduce([np.minimum(t0[..., 0], t1[..., 0]),
                              np.minimum(t0[..., 1], t1[..., 1]),
                              np.minimum(t0[..., 2], t1[..., 2])])
    tmax = np.minimum.reduce([np.maximum(t0[..., 0], t1[..., 0]),
                              np.maximum(t0[..., 1], t1[..., 1]),
                              np.maximum(t0[..., 2], t1[..., 2])])
    hit = (tmax >= np.maximum(tmin, 0.0)) & (tmin > 0.05)
    # axis that produced tmin
    mins = np.stack([np.minimum(t0[..., 0], t1[..., 0]),
                     np.minimum(t0[..., 1], t1[..., 1]),
                     np.minimum(t0[..., 2], t1[..., 2])], axis=2)
    ax = np.argmin(np.abs(mins - tmin[..., None]), axis=2)
    N = np.zeros(d.shape, np.float32)
    for a in range(3):
        sgn = np.where(d[..., a] > 0, -1.0, 1.0)
        N[..., a] = np.where(ax == a, sgn, 0.0)
    return hit, tmin, N


def _box_shade(N, base=(0.014, 0.015, 0.020)):
    wrap = np.clip((np.einsum('ijk,k->ij', N, _SUN) + 0.55) / 1.55, 0, 1)
    return np.asarray(base, np.float32)[None, None, :] \
        * (0.35 + 0.85 * wrap[..., None])


# ------------------------------------------------------------------
# The sensor's live view: a small 3D diorama rendered through a
# pinhole whose fov follows f(u). Cached by (u, blur).
# ------------------------------------------------------------------
_SCENE_CACHE = {}
_SUN_SCENE = np.array([-0.82, 0.30, -0.28], np.float32)
_SUN_SCENE = _SUN_SCENE / np.linalg.norm(_SUN_SCENE)


def _scene_img(u, blur):
    u = float(u); blur = float(blur)
    key = (round(u * 60), round(blur * 2))
    if key in _SCENE_CACHE:
        return _SCENE_CACHE[key]
    SW, SH = 288, 162
    O = np.array([-0.6, 0.15, 0.0], np.float32)
    fwd = np.array([-1, 0, 0], np.float32)
    right = np.array([0, 0, -1], np.float32)
    up = np.array([0, 1, 0], np.float32)
    tan_h = 0.7536 * _focal(0.0) / _focal(u)
    tan_v = tan_h * SH / SW
    xs = ((np.arange(SW) + 0.5) / SW * 2 - 1) * tan_h
    ys = ((np.arange(SH) + 0.5) / SH * 2 - 1) * tan_v
    d = (fwd[None, None, :] + xs[None, :, None] * right[None, None, :]
         - ys[:, None, None] * up[None, None, :])
    d = (d / np.linalg.norm(d, axis=2, keepdims=True)).astype(np.float32)
    # sky
    yy = d[..., 1]
    col = (np.asarray((0.05, 0.07, 0.11), np.float32)[None, None, :]
           * np.clip(yy, 0, 1)[..., None]
           + np.asarray((0.36, 0.24, 0.13), np.float32)[None, None, :]
           * np.clip(1 - np.abs(yy) * 3.2, 0, 1)[..., None]
           + np.asarray((0.02, 0.02, 0.03), np.float32)[None, None, :]
           * np.clip(-yy, 0, 1)[..., None])
    ds = np.clip(d @ _SUN_SCENE, 0, 1)
    col = col + np.power(ds, 700)[..., None] \
        * np.asarray((3.2, 2.5, 1.5), np.float32)[None, None, :] \
        + np.power(ds, 18)[..., None] \
        * np.asarray((0.35, 0.22, 0.09), np.float32)[None, None, :]
    tdepth = np.full((SH, SW), 1e9, np.float32)

    def shade(P, N, base, emis=None):
        wrap = np.clip((np.einsum('ijk,k->ij', N, _SUN_SCENE) + 0.5) / 1.5, 0, 1)
        c = np.asarray(base, np.float32)[None, None, :] \
            * (0.30 + 0.95 * wrap[..., None])
        dist = np.sqrt(np.sum((P - O[None, None, :]) ** 2, axis=2))
        fog = (1 - np.exp(-dist * 0.020))[..., None]
        c = c * (1 - fog) + np.asarray((0.10, 0.09, 0.08), np.float32)[None, None, :] * fog
        if emis is not None:
            c = c + np.asarray(emis, np.float32)[None, None, :]
        return c
    # ground
    with np.errstate(divide="ignore", invalid="ignore"):
        tg = np.where(np.abs(d[..., 1]) > 1e-6,
                      (-1.7 - O[1]) / np.where(np.abs(d[..., 1]) > 1e-6, d[..., 1], 1), -1)
    m = (d[..., 1] < -1e-5) & (tg > 0.05)
    P = O[None, None, :] + d * np.maximum(tg, 0)[..., None]
    Ng = np.zeros(d.shape, np.float32); Ng[..., 1] = 1.0
    gc = shade(P, Ng, (0.055, 0.048, 0.040))
    col = np.where(m[..., None], gc, col)
    tdepth = np.where(m, tg, tdepth)
    # spheres: (centre, r, base, emis)
    for cen, r, base, emis in [
            ((-12.0, -0.55, 3.6), 1.15, (0.05, 0.26, 0.31), None),
            ((-9.5, -1.05, -1.8), 0.65, (0.32, 0.19, 0.06), None),
            ((-32.0, -7.5, -11.0), 10.0, (0.030, 0.045, 0.085), None),
            ((-34.0, -8.0, 9.0), 11.0, (0.026, 0.040, 0.075), None),
            ((-17.0, 4.75, -4.6), 0.42, (0.10, 0.02, 0.01), (2.4, 0.30, 0.16))]:
        cen = np.asarray(cen, np.float32)
        oc = O - cen
        b = np.einsum('ijk,k->ij', d, oc.astype(np.float32))
        cc = float(oc @ oc) - r * r
        disc = b * b - cc
        sq = np.sqrt(np.maximum(disc, 0))
        t = -b - sq
        m = (disc > 0) & (t > 0.05) & (t < tdepth)
        if not m.any():
            continue
        P = O[None, None, :] + d * np.maximum(t, 0)[..., None]
        N = (P - cen[None, None, :]) / r
        c = shade(P, N, base, emis)
        col = np.where(m[..., None], c, col)
        tdepth = np.where(m, t, tdepth)
    # tower box
    hit, tb, Nb = _box_hit(O, d, (-18.3, -2.4, -5.9), (-15.7, 4.4, -3.3))
    m = hit & (tb < tdepth)
    if m.any():
        P = O[None, None, :] + d * np.maximum(tb, 0)[..., None]
        c = shade(P, Nb, (0.17, 0.14, 0.115))
        col = np.where(m[..., None], c, col)
        tdepth = np.where(m, tb, tdepth)
    img = 1.0 - np.exp(-np.maximum(col, 0) * 1.5)
    pim = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8), "RGB")
    if blur > 0.3:
        pim = pim.filter(ImageFilter.GaussianBlur(float(min(blur * 0.55, 6.0))))
    arr = np.asarray(pim).astype(np.float32) / 255.0
    if len(_SCENE_CACHE) > 500:
        _SCENE_CACHE.clear()
    _SCENE_CACHE[key] = arr
    return arr


# ------------------------------------------------------------------
# Scalar bundle tracing through the thin groups
# ------------------------------------------------------------------
def _trace_bundle(org, dirv, groups, x_end=4.9, blades=None):
    p = np.asarray(org, np.float64)
    d = np.asarray(dirv, np.float64)
    d = d / np.linalg.norm(d)
    pts = [p.copy()]
    for (gx, gf) in sorted(groups):
        if d[0] <= 1e-6:
            break
        t = (gx - p[0]) / d[0]
        if t < 0:
            continue
        p = p + d * t
        pts.append(p.copy())
        d = d.copy()
        d[1] -= d[0] * p[1] / gf
        d[2] -= d[0] * p[2] / gf
        d = d / np.linalg.norm(d)
    if blades is not None and d[0] > 1e-6:
        bx, gap = blades
        t = (bx - p[0]) / d[0]
        if t > 0:
            pb = p + d * t
            if abs(pb[1]) > gap / 2:
                pts.append(pb)
                return pts
    if d[0] > 1e-6:
        p = p + d * ((x_end - p[0]) / d[0])
    pts.append(p.copy())
    return pts


def _groups_thin(u, comp_x):
    xz = _variator_x(u)
    return [(-2.05, 4.19), (xz + 0.22, -1.38), (comp_x, 1.66),
            (1.93, 3.65)]


_MOTES_RNG = np.random.RandomState(4301)
_MOTES = []
for _ in range(90):
    _MOTES.append((_MOTES_RNG.uniform(-6.5, 6.5),
                   _MOTES_RNG.uniform(-2.4, 2.6),
                   _MOTES_RNG.uniform(-1.8, 1.8),
                   _MOTES_RNG.uniform(0, 6.28),
                   _MOTES_RNG.uniform(0.3, 1.0)))

BARREL_R = 1.52



_BASE_CACHE = {}


def _base_layer(cam, front_ext=0.0):
    key = (tuple(float(x) for x in cam.pos), cam.fov, cam.rw, cam.rh,
           round(float(front_ext), 3))
    if key in _BASE_CACHE:
        h0, t0 = _BASE_CACHE[key]
        return h0.copy(), t0.copy()
    org = cam.pos.astype(np.float64)
    d = cam.rays()
    hdr = _env(d)
    tdepth = np.full(d.shape[:2], 1e9, np.float32)
    # --- floor ---
    with np.errstate(divide="ignore", invalid="ignore"):
        tfloor = np.where(np.abs(d[..., 1]) > 1e-6,
                          (-2.60 - org[1]) / np.where(np.abs(d[..., 1]) > 1e-6, d[..., 1], 1), -1)
    Pf = org[None, None, :] + d * np.maximum(tfloor, 0)[..., None]
    LP = np.array([0.6, 0.8, 0.6], np.float32)
    Lv = LP[None, None, :] - Pf
    dist = np.sqrt(np.sum(Lv * Lv, axis=2)) + 1e-4
    diff = np.clip(Lv[..., 1] / dist, 0, 1) / (1.0 + dist * dist * 0.20)
    pool = (diff * 0.9)[..., None] \
        * np.asarray((1.0, 0.80, 0.45), np.float32)[None, None, :]
    shad = np.exp(-(((Pf[..., 0] - 0.2) ** 2) / 3.4
                    + ((Pf[..., 2]) ** 2) / 1.4))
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
    tdepth = np.where(m_floor, tfloor, tdepth)
    # --- barrel: cutaway cylinder shell + end rings ---
    BX0, BX1 = -2.95 - front_ext, 2.60
    ocyz = org[1:]
    a = d[..., 1] ** 2 + d[..., 2] ** 2
    b = 2 * (d[..., 1] * ocyz[0] + d[..., 2] * ocyz[1])
    cc = float(ocyz @ ocyz) - BARREL_R ** 2
    discc = b * b - 4 * a * cc
    sqc = np.sqrt(np.maximum(discc, 0))
    with np.errstate(divide="ignore", invalid="ignore"):
        tc0 = np.where(a > 1e-8, (-b - sqc) / np.maximum(2 * a, 1e-8), -1)
        tc1 = np.where(a > 1e-8, (-b + sqc) / np.maximum(2 * a, 1e-8), -1)
    P0 = org[None, None, :] + d * np.maximum(tc0, 0)[..., None]
    near_ok = (discc > 0) & (tc0 > 0.05) & (P0[..., 0] >= BX0) \
        & (P0[..., 0] <= BX1) & (P0[..., 2] <= 0.30)
    # where the near shell is cut away, the far side's inner wall
    # is what the camera actually sees
    tcyl = np.where(near_ok, tc0, tc1)
    P = org[None, None, :] + d * np.maximum(tcyl, 0)[..., None]
    m_cyl = (discc > 0) & (tcyl > 0.05) & (tcyl < tdepth) \
        & (P[..., 0] >= BX0) & (P[..., 0] <= BX1) \
        & (near_ok | (P[..., 2] >= -BARREL_R))
    if m_cyl.any():
        N = np.zeros(d.shape, np.float32)
        N[..., 1] = P[..., 1] / BARREL_R
        N[..., 2] = P[..., 2] / BARREL_R
        N = np.where(near_ok[..., None], N, -N)
        wrap = np.clip((np.einsum('ijk,k->ij', N, _SUN) + 0.55) / 1.55, 0, 1)
        R = 2.0 * np.einsum('ijk,ijk->ij', N, -d)[..., None] * N + d
        spec = np.power(np.clip(np.einsum('ijk,k->ij', R, _SUN), 0, 1), 55.0)
        groove = 0.92 + 0.08 * np.sin(P[..., 0] * 46.0)
        knurl = np.where((P[..., 0] > -2.55 - front_ext)
                         & (P[..., 0] < -1.95 - front_ext),
                         0.88 + 0.12 * np.sin(np.arctan2(P[..., 1], P[..., 2]) * 48.0),
                         1.0)
        bc = np.asarray((0.034, 0.037, 0.050), np.float32)[None, None, :] \
            * (0.30 + 1.15 * wrap[..., None]) * groove[..., None] \
            * knurl[..., None] \
            + (spec * 0.7)[..., None] \
            * np.asarray((1.0, 0.9, 0.7), np.float32)[None, None, :]
        bc = np.where(near_ok[..., None], bc, bc * 0.45)
        hdr = np.where(m_cyl[..., None], bc, hdr)
        tdepth = np.where(m_cyl, tcyl, tdepth)
    for rx, rlo in ((BX0, 1.02), (BX1, 0.90)):
        with np.errstate(divide="ignore", invalid="ignore"):
            tr = np.where(np.abs(d[..., 0]) > 1e-6,
                          (rx - org[0]) / np.where(np.abs(d[..., 0]) > 1e-6, d[..., 0], 1), -1)
        P = org[None, None, :] + d * np.maximum(tr, 0)[..., None]
        rad = np.sqrt(P[..., 1] ** 2 + P[..., 2] ** 2)
        m_r = (tr > 0.05) & (tr < tdepth) & (rad >= rlo) & (rad <= BARREL_R)
        if m_r.any():
            bc = np.asarray((0.012, 0.013, 0.018), np.float32)[None, None, :] \
                * (0.5 + 0.5 * np.clip(-d[..., 0], 0, 1))[..., None]
            hdr = np.where(m_r[..., None], bc, hdr)
            tdepth = np.where(m_r, tr, tdepth)
        if len(_BASE_CACHE) > 48:
            _BASE_CACHE.clear()
        _BASE_CACHE[key] = (hdr.copy(), tdepth.copy())
        return hdr, tdepth


def _render3d(cam, t, u, comp_x=None, rays_alpha=0.85, blades=None,
              front_ext=0.0, scale=1.0, sensor=True, sensor_dx=0.0,
              blur=0.0, exposure=1.12, els_override=None, show_rays=True,
              foc_gain=1.0, groups_override=None):
    """One 3D frame of the zoom rig. Returns (RGBA image, info);
    info['proj'] carries projected anchor points for labels."""
    if comp_x is None:
        comp_x = _comp_x(u)
    org = cam.pos.astype(np.float64)
    d = cam.rays()
    hdr, tdepth = _base_layer(cam, front_ext)
    # --- sensor body (box) + tilted focusing screen with the
    # live image. The screen is angled 22 degrees toward the
    # viewer (a waist-level finder's ground glass) so the formed
    # image reads from the side camera; it sits just in front of
    # the body box's front face. ---
    SX = SENSOR_X + sensor_dx
    if sensor:
        hit, tb, Nb = _box_hit(org, d, (SX, -2.35, -1.68),
                               (SX + 0.38, 1.18, 1.68))
        m = hit & (tb < tdepth)
        if m.any():
            hdr = np.where(m[..., None], _box_shade(Nb), hdr)
            tdepth = np.where(m, tb, tdepth)
        # tilted quad
        tilt = math.radians(22.0)
        QC = np.array([SX - 0.04, 0.0, 0.0], np.float32)
        hu = np.array([math.sin(tilt), 0, math.cos(tilt)], np.float32)
        hv = np.array([0, 1, 0], np.float32)
        qn = np.array([-math.cos(tilt), 0, math.sin(tilt)], np.float32)
        HWQ, HHQ = 1.45, 0.95
        denom = np.einsum('ijk,k->ij', d, qn)
        with np.errstate(divide="ignore", invalid="ignore"):
            tq = np.where(np.abs(denom) > 1e-6,
                          ((QC - org) @ qn) / np.where(np.abs(denom) > 1e-6, denom, 1), -1)
        P = org[None, None, :] + d * np.maximum(tq, 0)[..., None]
        rel = P - QC[None, None, :]
        la = np.einsum('ijk,k->ij', rel, hu) / HWQ
        lb = np.einsum('ijk,k->ij', rel, hv) / HHQ
        mq = (tq > 0.05) & (tq < tdepth) & (np.abs(la) <= 1.0) \
            & (np.abs(lb) <= 1.0)
        if mq.any():
            simg = _scene_img(u, blur)
            SHI, SWI = simg.shape[:2]
            iu = np.clip(((0.5 + la * 0.5) * (SWI - 1)).astype(int), 0, SWI - 1)
            iv = np.clip(((0.5 + lb * 0.5) * (SHI - 1)).astype(int), 0, SHI - 1)
            samp = simg[iv, iu] * np.float32(1.55) \
                * np.float32(1.0 / (1.0 + blur * 0.10))
            # bright rim frame around the screen
            edge = (np.abs(la) > 0.94) | (np.abs(lb) > 0.94)
            samp = np.where(edge[..., None],
                            np.asarray((0.05, 0.055, 0.07), np.float32)[None, None, :],
                            samp)
            hdr = np.where(mq[..., None], samp, hdr)
            tdepth = np.where(mq, tq, tdepth)
    # --- aperture blades (beat 3) ---
    if blades is not None:
        gap = blades
        for lo, hi in [((-0.28, gap / 2, -1.5), (-0.12, BARREL_R, 1.5)),
                       ((-0.28, -BARREL_R, -1.5), (-0.12, -gap / 2, 1.5))]:
            hit, tb, Nb = _box_hit(org, d, lo, hi)
            m = hit & (tb < tdepth)
            if m.any():
                hdr = np.where(m[..., None], _box_shade(Nb, (0.006, 0.006, 0.008)), hdr)
                tdepth = np.where(m, tb, tdepth)
    # --- glass ---
    els = els_override if els_override is not None \
        else _elements(u, comp_x, front_ext, scale)
    hit, gcol, galpha, through, t_in = _glass_pass(cam, d, els)
    if gcol is not None:
        m = hit & (t_in < tdepth)
        hdr = np.where(m[..., None], gcol, hdr)
        tdepth = np.where(m, t_in, tdepth)
    # --- bundle rays (scalar, through the thin groups) ---
    info = {"proj": {}, "polys": []}
    glow = np.zeros((cam.rh, cam.rw, 3), np.float32)
    groups = groups_override if groups_override is not None \
        else _groups_thin(u, comp_x)
    if show_rays and rays_alpha > 0.01:
        specs = []
        for h in (-0.85, -0.28, 0.30, 0.88):
            specs.append(((-7.5, h, 0.0), (1.0, 0.0, 0.0), GOLD, 0.85, 4))
        tower = np.array([-17.0, 4.4, -4.6])
        xz = _variator_x(u)
        for (hy, hz) in ((-0.40, -0.20), (0.0, 0.0), (0.40, 0.20)):
            tgt = np.array([xz + 0.22, hy, hz])
            specs.append((tuple(tower), tuple(tgt - tower),
                          (120, 210, 255), 0.5, 3))
        bl = (-0.20, blades) if blades is not None else None
        for (o, dv, colr, al, wd) in specs:
            pts = _trace_bundle(o, dv, groups, blades=bl)
            colf = tuple(c / 255.0 for c in colr)
            proj = [cam.project(p) for p in pts]
            info["polys"].append((proj, colr, al))
            arc = 0.0
            for i in range(len(pts) - 1):
                pa, pb = proj[i], proj[i + 1]
                if pa is None or pb is None:
                    continue
                seglen = math.hypot(pb[0] - pa[0], pb[1] - pa[1])
                steps = max(2, int(seglen / 3.0))
                for s in range(steps + 1):
                    uu = s / steps
                    x = pa[0] + (pb[0] - pa[0]) * uu
                    y = pa[1] + (pb[1] - pa[1]) * uu
                    pulse = 0.78 + 0.34 * math.sin(
                        (arc + seglen * uu) * 0.055 - t * 7.0)
                    _stamp(glow, x / cam.ow * cam.rw, y / cam.oh * cam.rh,
                           wd, colf, al * rays_alpha * 0.16 * pulse)
                arc += seglen
            for p in pts[1:-1]:
                pp = cam.project(p)
                if pp:
                    _stamp(glow, pp[0] / cam.ow * cam.rw,
                           pp[1] / cam.oh * cam.rh, 5, colf,
                           al * rays_alpha * 0.30)
    for (mx, my, mz, ph, zz) in _MOTES:
        pp = cam.project((mx + 0.25 * math.sin(0.11 * t + ph),
                          my + 0.20 * math.cos(0.09 * t + ph * 1.7), mz))
        if pp:
            _stamp(glow, pp[0] / cam.ow * cam.rw, pp[1] / cam.oh * cam.rh,
                   2, (0.55, 0.65, 0.85), 0.05 * zz)
    hdr = hdr + glow
    if sensor and foc_gain > 0.003:
        pp = cam.project((SX - 0.04, 0.0, 0.0))
        if pp:
            info["proj"]["focal"] = pp
            pulse = 0.9 + 0.18 * math.sin(t * 5.1)
            rr = 1.0 if cam.rw == RW else cam.rw / RW
            _stamp(hdr, pp[0] / cam.ow * cam.rw, pp[1] / cam.oh * cam.rh,
                   max(4, int(26 * rr)), (1.0, 0.82, 0.45),
                   0.40 * foc_gain * pulse)
            _stamp(hdr, pp[0] / cam.ow * cam.rw, pp[1] / cam.oh * cam.rh,
                   max(2, int(10 * rr)), (1.0, 0.95, 0.75),
                   0.8 * foc_gain * pulse)
    xz = _variator_x(u)
    for name, P in (("variator", (xz + 0.22, 1.52, 0.0)),
                    ("comp", (comp_x, 1.52, 0.0)),
                    ("comp_bot", (comp_x, -1.58, 0.0)),
                    ("sensor", (SX - 0.04, -1.30, 0.2)),
                    ("sensor_top", (SX, 1.10, 0.0))):
        pp = cam.project(P)
        if pp:
            info["proj"][name] = pp
    im = _r3_finish(hdr, cam, exposure=exposure)
    if info["polys"]:
        ov = Image.new("RGBA", (cam.ow, cam.oh), (0, 0, 0, 0))
        odr = ImageDraw.Draw(ov)
        for proj, colr, al in info["polys"]:
            pts2 = [(p[0], p[1]) for p in proj if p is not None]
            if len(pts2) >= 2:
                odr.line(pts2, fill=colr + (int(110 * al * rays_alpha),),
                         width=2)
        im.alpha_composite(ov)
    return im, info


SIDE_CAM = _Cam((0.45, 0.85, 7.0), (0.35, -0.75, 0.0), 44.0)
OPEN_CAM_A = (( -7.2, 2.4, 4.6), (-1.2, 0.0, 0.0), 44.0)
OPEN_CAM_B = ((-3.4, 1.8, 7.6), (-0.2, -0.05, 0.0), 46.0)
OPEN_CAM_C = ((0.45, 0.85, 7.0), (0.35, -0.75, 0.0), 44.0)
PHASE1_CAM = _Cam((0.4, 1.9, 8.8), (0.4, -1.15, 0.0), 46.0)
B3_CAM_L = _Cam((3.10, 1.15, 9.2), (3.10, -0.30, 0.0), 46.0)
B3_CAM_R = _Cam((-2.15, 1.15, 9.2), (-2.15, -0.30, 0.0), 46.0)
STRIP_CAM = _Cam((0.3, 0.9, 4.6), (0.3, -0.05, 0.0), 40.0,
                 rw=400, rh=170, ow=400, oh=170)


def _opening_cam(t, A2):
    if t < 0.45 * A2:
        return _cam_lerp(OPEN_CAM_A, OPEN_CAM_B, t / (0.45 * A2))
    return _cam_lerp(OPEN_CAM_B, OPEN_CAM_C, (t - 0.45 * A2) / (0.55 * A2))



# ==================================================================
# BEAT 1 — Focal Length, Unfixed
# (text, chips, bands and timings unchanged from the 2D version.
# The opening is the photographic plate full-frame since the
# Dec 31, 2026 hybrid fix; the drawn barrel from A[2] on is the
# clean 2D construction, with the resulting-image inset.)
# ==================================================================
_ZVIEW = {"src": None, "cache": {}}


def _zoom_view(im, fl, alpha):
    """The RESULTING IMAGE beside beat 1's sliding-groups
    construction (Dec 31, 2026 — owner direction: "when you animate
    the zoom lens, it should show a resulting image so that we see
    the effect of the zoom"). One photograph (a lighthouse coast,
    detail at every scale); the inset shows the crop the CURRENT
    focal length implies — full frame at 24 mm, narrowing on the
    lighthouse as fl rises to 70 mm, honest crop geometry
    (visible width = 24/fl of the frame), driven by the same u as
    the construction and the readout chip. Fades in with the
    construction, out as the closing band arrives."""
    if alpha <= 0.003:
        return
    if _ZVIEW["src"] is None:
        _ZVIEW["src"] = Image.open(
            os.path.join(CLIPS, "plate-lighthouse.png")).convert("RGB")
    src = _ZVIEW["src"]
    W2, H2 = 352, 176
    key = int(fl * 2)
    if key not in _ZVIEW["cache"]:
        frac = 24.0 / max(24.0, fl)
        cw, ch = src.width * frac, src.width * frac * H2 / W2
        cx = min(max(0.488 * src.width, cw / 2), src.width - cw / 2)
        cy = min(max(0.40 * src.height, ch / 2), src.height - ch / 2)
        tile = src.crop((int(cx - cw / 2), int(cy - ch / 2),
                         int(cx + cw / 2), int(cy + ch / 2)))
        _ZVIEW["cache"][key] = tile.resize((W2, H2), Image.LANCZOS)
    tile = _ZVIEW["cache"][key]
    if alpha < 0.999:
        tile = Image.blend(Image.new("RGB", (W2, H2), PANEL_BG), tile,
                           alpha)
    # below the focal-dimension line (y 508) and its F/H' labels:
    # the inset occludes nothing of the construction
    x0, y0 = 876, 524
    im.paste(tile, (x0, y0))
    dr = ImageDraw.Draw(im)
    dr.rectangle([x0, y0, x0 + W2 - 1, y0 + H2 - 1],
                 outline=mix(PANEL_BG, EDGE, alpha), width=2)
    # label chip, photo-space, top-left of the inset
    lab = "Resulting image"
    f = F(FR, 19)
    tw_ = dr.textlength(lab, font=f)
    chip = Image.new("RGBA", (int(tw_) + 24, 34), (10, 10, 14, 0))
    cd = ImageDraw.Draw(chip)
    cd.rounded_rectangle([0, 0, chip.width - 1, chip.height - 1], 8,
                         fill=(10, 10, 14, int(185 * alpha)))
    im.paste(chip, (x0 + 10, y0 + 10), chip)
    text_a(im, (x0 + 22, y0 + 27), lab, f, FG, alpha, anchor="lm")


def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        # OPENING (Dec 31, 2026 — owner hybrid ruling: "Fix the 3
        # true hybrids, leave the 2 mild ones"): the extending-zoom
        # plate itself, full-frame — the Dec 21 design this episode
        # was built on. The plate is a genuine photographic hero
        # shot of a zoom barrel, and its own push-in travels with
        # the narration; the 3D cutaway barrel that used to be
        # luminance-keyed over it (rendered elements and rays
        # inside a photograph — the banned hybrid) is gone. The
        # diagram work — groups sliding on the axis, the focal
        # readout, the resulting image — lives in the clean 2D
        # construction that follows at A[2], untouched. Panel-
        # flagged: the photograph is used exactly as graded, never
        # keyed over itself. Narration names no visual — untouched.
        _FRAME_PANEL[0] = True
        im = _plate_frame().convert("RGBA")
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "The refusal of a fixed identity", f_big, FG,
               hdr_gate(t))
        if t >= A[1]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "One barrel — a shelf of different lenses",
                      ease((t - A[1]) / 0.6))
        return im
    # phase B: 2D CONSTRUCTION on the clean dark panel -- the
    # element train at the one consistent scale; u returns to wide
    # by A[3], then follows the original glide formula across
    # A[3]..A[4]. Wide and tele share identical framing.
    if t < A[3]:
        u = 1.0 - ease((t - A[2]) / (A[3] - A[2]))
    else:
        span = max(0.1, A[4] - A[3]) if len(A) > 4 else 10.0
        u = 0.5 - 0.5 * math.cos(2 * math.pi * clamp((t - A[3]) / (span * 2)))
    im = _panel()
    _CUR_IM[0] = im
    dr = ImageDraw.Draw(im)
    pos = _train2(im, u, alpha=ease((t - A[2]) / 0.6))
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Groups of elements, sliding on the axis", f_big,
           FG, ease((t - A[2]) / 0.6))
    vx = pos["variator"]
    # group labels in the plane, inside the barrel's top margin
    # (clear of the y150 sub-line above and the glass below)
    text_a(im, (vx, AXIS_Y - 166), "Zooming group", f_sm, CYAN, 1.0,
           anchor="mm")
    text_a(im, (pos["front"], AXIS_Y - 166), "Front group", f_sm, MUT, 1.0,
           anchor="mm")
    text_a(im, (pos["rear"], AXIS_Y - 166), "Rear group", f_sm, MUT, 1.0,
           anchor="mm")
    fl = 24 + (70 - 24) * u
    _chip(im, dr, (600, 492, 840, 580), f"{fl:.0f} mm", "Focal length — continuous",
          1.0, title_col=GOLD)
    if t >= A[4]:
        text_a(im, (W / 2, 150), "Nothing swapped, nothing re-ground — the same glass, new positions",
               f_lab, FG, ease((t - A[4]) / 0.6), anchor="mm")
    if t >= A[5]:
        _chip(im, dr, (120, 492, 560, 580), "Ten, fifteen, twenty elements",
              "A prime might carry five", ease((t - A[5]) / 0.6))
    _zv_a = ease((t - A[2]) / 0.6)
    if t >= A[6]:
        _zv_a *= 1.0 - ease((t - A[6]) / 0.6)
    _zoom_view(im, fl, _zv_a)
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "When the groups move, the focus wants to move with them",
                  ease((t - A[6]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — Keeping Focus While the Length Changes
# (text, chips, bands and timings unchanged; scenes now 3D)
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    varifocal = t >= A[7]
    phase = (t % 6.0) / 6.0
    u = 0.5 - 0.5 * math.cos(2 * math.pi * phase)
    # 2D CONSTRUCTION on the clean dark panel, same scale as
    # beat 1. Parfocal: the compensator rides its solved cam and
    # the bundle lands on the fixed sensor at every length.
    # Varifocal: the compensator is frozen, the crossing point
    # drifts off the (still fixed) sensor bar and the bundle
    # lands spread on it -- the focus error is the geometry.
    im = _panel()
    _CUR_IM[0] = im
    dr = ImageDraw.Draw(im)
    if varifocal:
        pos = _train2(im, u, comp_u=0.1, varifocal=True)
    else:
        pos = _train2(im, u)
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Changing length is easy — holding focus is the zoom",
           f_big, FG, hdr_gate(t))
    text_a(im, (pos["variator"], AXIS_Y - 166), "Zooming group", f_sm, MUT,
           hdr_gate(t), anchor="mm")
    if t >= A[2] and not varifocal:
        cp = pos["compensator"]
        text_a(im, (cp, AXIS_Y - 166), "Compensator", f_sm, CYAN, 1.0,
               anchor="mm")
        dashed(dr, (cp, AXIS_Y + 124), (cp, AXIS_Y + 150), CYAN,
               width=3)
        _cam_curve(dr, 150, 530, ease((t - A[2]) / 0.6))
        text_a(im, (880, 560), "Choreographed by cams in the barrel",
               f_sm, CYAN, ease((t - A[2]) / 0.6), anchor="mm")
    text_a(im, (pos["sensor"] - 8, AXIS_Y - 162), "Image plane", f_sm,
           MUT, 1.0, anchor="rm")
    if A[3] <= t < A[4] and not varifocal:
        _chip(im, dr, (120, 540, 560, 628), "Parfocal",
              "The image plane never moves", ease((t - A[3]) / 0.6))
    if t >= A[4] and not varifocal:
        _paste_band(im, ease((t - A[4]) / 0.6))
        _band_fit(im, 610, "Optical compensation — good enough for a snapshot",
                  ease((t - A[4]) / 0.6))
    if t >= A[5] and not varifocal:
        text_a(im, (W / 2, 150), "A zooming shot must not drift out of focus",
               f_lab, GOLD, ease((t - A[5]) / 0.6), anchor="mm")
    if varifocal:
        if t < A[8]:
            _chip(im, dr, (120, 540, 620, 628), "Varifocal",
                  "The focus shifts — autofocus forgives it",
                  ease((t - A[7]) / 0.6))
        text_a(im, (W / 2, 150), "Many lenses sold to still photographers quietly cheat",
               f_lab, FG, ease((t - A[6]) / 0.6) if t >= A[6] else 0.0,
               anchor="mm")
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "Parfocal is a property of the glass — varifocal, of the electronics' forgiveness",
                  ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — The Ratio and the Aperture Bargain
# (text, rows, chips, bands and timings unchanged; scenes now 3D)
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Sold by a ratio", f_big, FG, hdr_gate(t))
    if t < A[5]:
        # the ratio rows on the clean dark panel (2D standard):
        # data rows are a construction, so no rig sits under them.
        im = _panel()
        _CUR_IM[0] = im
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "Sold by a ratio", f_big, FG, hdr_gate(t))
        rows = [
            (A[1], "24–70 mm", "3× zoom", 300),
            (A[2], "18–55 mm", "3× zoom", 300),
            (A[4], "24–240 mm", "10× — a superzoom", 560),
        ]
        y = 200
        for t0, rng, lab, wdt in rows:
            if t >= t0:
                a = ease((t - t0) / 0.7)
                dr.rounded_rectangle([150, y, 150 + wdt, y + 52], 10,
                                     fill=mix(BG, GOLD, 0.85 * a))
                text_a(im, (170, y + 26), rng, F(FB, 26), BG, a, anchor="lm")
                text_a(im, (180 + wdt, y + 26), lab, f_lab, FG, a, anchor="lm")
            y += 92
        text_a(im, (150, 150), "Longest ÷ shortest", f_lab, MUT, 1.0)
        if t >= A[3]:
            text_a(im, (W / 2, 560), "The ratio gives the size of the range — not where it sits",
                   f_lab, FG, ease((t - A[3]) / 0.6), anchor="mm")
        return im
    # the aperture bargain: 2D CONSTRUCTION -- two panels in
    # IDENTICAL framing at the same scale, the wide end's open
    # pupil against the long end's stopped-down one. Iris gap
    # 140 px (F3.5) vs 88 px (F5.6): the 1.6x ratio is the
    # geometry. Each panel: mini train (front, variator at its
    # end's position, compensator, rear), iris at the labelled
    # pupil x, sensor bar at the panel's right edge.
    im = _panel()
    _CUR_IM[0] = im
    dr = ImageDraw.Draw(im)

    def _aperture_panel(x0, u, gap, pupil_x):
        cy = 380
        panel_box(dr, [x0, 210, x0 + 580, 515])
        _axis2(dr, x0 + 30, x0 + 550, cy)
        vx = x0 + 150 + 45 * u
        cxp = x0 + 370 - 20 * u
        els = [("biconvex", x0 + 70, 12.0), ("biconcave", vx - 14, 12.0),
               ("biconvex", cxp, 15.0),
               ("biconvex", x0 + 460, 12.0)]
        for kind, ex, s in els:
            _el2(dr, ex, cy, 82, kind, 1.0, s=s)
        # iris blades at the pupil: dark leaves from top/bottom
        dr.rectangle([pupil_x - 13, 210, pupil_x + 13, cy - gap / 2],
                     fill=(4, 4, 6), outline=EDGE, width=2)
        dr.rectangle([pupil_x - 13, cy + gap / 2, pupil_x + 13, 515],
                     fill=(4, 4, 6), outline=EDGE, width=2)
        # bundle through the pupil, landing on the sensor bar
        gold = GOLD
        for dy in (-gap / 2 + 8, 0, gap / 2 - 8):
            dr.line([(x0 + 30, cy + dy * 1.6), (pupil_x, cy + dy),
                     (x0 + 520, cy)], fill=gold, width=5)
        _sensor2(dr, x0 + 520, cy)

    _aperture_panel(60, 0.12, 140, 300)
    _aperture_panel(640, 0.95, 88, 855)
    text_a(im, (110, 84), "Sold by a ratio", f_big, FG, hdr_gate(t))
    text_a(im, (110, 150), "F number = focal length ÷ pupil width",
           f_lab, FG, ease((t - A[6]) / 0.6) if t >= A[6] else ease((t - A[5]) / 0.6),
           anchor="lm")
    for fx, lab in [(300, "Wide end — F3.5"), (820, "Long end — F5.6")]:
        text_a(im, (fx, 540), lab, f_lab, FG, 1.0, anchor="mm")
        text_a(im, (fx, 270), "Pupil", f_sm, MUT, 1.0, anchor="mm")
    if A[7] <= t < A[9]:
        text_a(im, (W / 2, 610), "Respectably bright wide — a stop and a half dimmer at the long end",
               f_sm, FG, ease((t - A[7]) / 0.6), anchor="mm")
    if t >= A[8]:
        _chip(im, dr, (800, 110, 1190, 198), "Constant F2.8",
              "Held end to end — paid for in glass", ease((t - A[8]) / 0.6))
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 610, "The barrel's second number is the zoom's confession",
                  ease((t - A[9]) / 0.6))
    return im


# ==================================================================
# BEAT 4 — Prime Versus Zoom: The Honest Ledger
# (text, panels, chips, bands and timings unchanged; the glyph
# rows inside the panels are now live 3D strips of the two rigs)
# ==================================================================
def beat4(t):
    A = anchors(4)
    # 2D CONSTRUCTION on the clean dark panel. FINAL-BEAT EXIT
    # (standard SS4, the Ep44 pattern): from the last sentence's
    # anchor A[7] the whole construction -- panels, trains, ledger
    # lines, recap chips and the headline -- fades fully out
    # within 1.5 s; the closing "Next --" band line then stands
    # alone on the panel for the rest of the beat.
    im = _panel()
    _CUR_IM[0] = im
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    exit_a = 1.0 - ease((t - A[7]) / 1.5) if t >= A[7] else 1.0
    text_a(im, (110, 84), "The honest ledger", f_big, FG,
           hdr_gate(t) * exit_a)

    def _mini_train(x0, u, fixed):
        cy = 300
        _axis2(dr, x0 + 25, x0 + 385, cy, exit_a)
        if fixed:
            els = [("biconvex", x0 + 80, 13.0), ("meniscus", x0 + 122, 11.0),
                   ("biconvex", x0 + 300, 13.0)]
        else:
            vx = x0 + 130 + 50 * u
            cxp = x0 + 260 - 20 * u
            els = [("biconvex", x0 + 55, 12.0), ("meniscus", x0 + 90, 10.0),
                   ("biconcave", vx - 14, 12.0), ("biconvex", vx + 20, 11.0),
                   ("biconvex", cxp, 15.0), ("biconvex", x0 + 300, 12.0),
                   ("plano-convex", x0 + 330, 11.0)]
        for kind, ex, s in els:
            _el2(dr, ex, cy, 58, kind, exit_a, s=s)
        for dy in (-34, 0, 34):
            dr.line([(x0 + 25, cy + dy), (x0 + 345, cy + dy),
                     (x0 + 385, cy)], fill=mix(PANEL_BG, GOLD, exit_a),
                    width=4)
        _sensor2(dr, x0 + 385, cy, exit_a, hh=92)

    # prime panel
    panel_box(dr, [90, 150, 610, 470],
              fill=mix(PANEL_BG, PANEL, exit_a),
              edge=mix(PANEL_BG, EDGE, exit_a))
    text_a(im, (350, 184), "Prime — one focal length", F(FB, 26),
           mix(PANEL_BG, GOLD, exit_a), exit_a, anchor="mm")
    _mini_train(150, 0.0, fixed=True)
    dr = ImageDraw.Draw(im)
    prime_lines = ["Its whole budget at a single length",
                   "Typically sharper, faster, smaller",
                   "Cheaper for its speed"]
    for i, ln in enumerate(prime_lines):
        if t >= A[1]:
            text_a(im, (350, 400 + i * 26), ln, f_sm, FG,
                   ease((t - A[1]) / 0.6) * exit_a, anchor="mm")
    # zoom panel
    panel_box(dr, [670, 150, 1190, 470],
              fill=mix(PANEL_BG, PANEL, exit_a),
              edge=mix(PANEL_BG, EDGE, exit_a))
    text_a(im, (930, 184), "Zoom — a range of lengths", F(FB, 26),
           mix(PANEL_BG, GOLD, exit_a), exit_a, anchor="mm")
    uz = 0.5 - 0.5 * math.cos(2 * math.pi * ((t % 7.0) / 7.0))
    _mini_train(730, uz, fixed=False)
    dr = ImageDraw.Draw(im)
    zoom_lines = ["Its budget spread across the range",
                  "More elements — more negotiation",
                  "Buys the frame itself: the right angle, by a ring"]
    for i, ln in enumerate(zoom_lines):
        if t >= A[2]:
            text_a(im, (930, 400 + i * 26), ln, f_sm, FG,
                   ease((t - A[2]) / 0.6) * exit_a, anchor="mm")
    if t >= A[3]:
        text_a(im, (W / 2, 520), "The right angle of view — found by turning a ring, not moving your feet",
               f_lab, FG, ease((t - A[3]) / 0.6) * exit_a, anchor="mm")
    if t >= A[4]:
        text_a(im, (W / 2, 566), "Neither lens wins — different answers to what a lens is for",
               f_lab, GOLD, ease((t - A[4]) / 0.6) * exit_a, anchor="mm")
    if A[6] <= t < A[7]:
        words = ["Shapes", "Measure", "Errors", "Skin", "Motions"]
        for i, w_ in enumerate(words):
            _chip(im, dr, (120 + i * 208, 596, 296 + i * 208, 660), w_, "",
                  ease((t - A[6] - i * 0.15) / 0.5), title_col=FG)
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "Next — what you do with the light itself: Exposure",
                  ease((t - A[7]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
