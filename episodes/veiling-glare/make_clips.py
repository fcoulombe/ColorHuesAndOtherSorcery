"""Animated clips for the Veiling Glare episode — What is Veiling Glare?
(1280x720). New episode, Dec 28, 2026, split off from What is
Contrast? (its original Beat 3, inherited whole as Beat 2 here).
Beat 1 opened as a genuine-3D lens barrel; REDONE the same day
under the owner's cinematic redirect (Dec 28, 2026, 10:47 EST):
Beat 1 is now a photographic lens-barrel plate with the stray-
light story composited in — the double-bounce path and the
accumulating wash graded into the photograph, the sensor inset
measuring the 1000:1 -> under 100:1 collapse from its own
linear buffer. Beat 2's glare passage re-composites the same
treatment into the same plate; its arithmetic panel stays
drawn (genuinely diagrammatic).
Text follows doc-review/text-fix-patterns-2026-12-27.md.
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
TAIL_PAD = {1: 0.30}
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
# 10:47 EST: "Can't you just use the cinematic?"). The lens is a
# photographic lens-barrel plate (plate-lens.mp4 — the Interference
# episode's barrel plate: front element, internal reflections,
# barrel receding to the right, dark register, no people, no
# readable text). The stray-light story is COMPOSITED into the
# photograph: honest rays and the double-bounce stray path are drawn
# as photographic glow over the glass, the accumulating wash is a
# graded floor-lift and bloom inside the barrel, and the sensor
# inset shows the episode's street plate (plate-sunshade.mp4) with
# the veil added in linear light — its ratio MEASURED from the
# inset's own buffer each frame (1000:1 -> under 100:1).
# ==================================================================
from PIL import ImageFilter  # noqa: E402


def _srgb2lin(a):
    return np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)


def _lin2srgb(l):
    l = np.clip(l, 0.0, 1.0)
    return np.where(l <= 0.0031308, l * 12.92,
                    1.055 * np.power(l, 1 / 2.4) - 0.055)


def _fmt_ratio(r):
    if r >= 1000:
        return f"{int(round(r, -2)):,} : 1"
    if r >= 100:
        return f"{int(round(r, -1))} : 1"
    return f"{max(2, int(round(r)))} : 1"


def _path_point(path, u):
    """Point at fraction u along a polyline, plus the drawn prefix."""
    segs = []
    total = 0.0
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        d = math.hypot(x1 - x0, y1 - y0)
        segs.append(d)
        total += d
    want = u * total
    drawn = []
    for i, d in enumerate(segs):
        x0, y0 = path[i]
        x1, y1 = path[i + 1]
        if want >= d:
            drawn.append((x1, y1))
            want -= d
        else:
            v = want / d if d else 0.0
            drawn.append((x0 + (x1 - x0) * v, y0 + (y1 - y0) * v))
            return drawn[-1], [path[0]] + drawn
    return path[-1], list(path)


def _path_fractions(path):
    """Cumulative path-length fraction at each vertex."""
    total = 0.0
    cum = [0.0]
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        total += math.hypot(x1 - x0, y1 - y0)
        cum.append(total)
    return [c / total for c in cum]


# Screen-space stray path, anchored to the plate's glass at the
# plate moment used below (src ~1.2-1.75 s, where the barrel sits
# centred at (512, 368) with the glass rim at r ~288): light enters
# the front element high, reflects off a rear element's surface
# back across the barrel, reflects again off the front element's
# rear surface, and lands low and wide toward the sensor.
STRAY_PATH = [(330, 215), (690, 450), (420, 505), (1172, 428)]
GLASS_C = (512, 368)
GLASS_R = 288


def _glow_line(base_im, pts, color, width, alpha):
    """A glowing line composited INTO the photograph: a blurred halo
    pass plus a bright core, added through their alpha so the light
    sits in the scene instead of on it."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).line(pts, fill=color + (alpha,),
                               width=width * 4, joint="curve")
    halo = layer.filter(ImageFilter.GaussianBlur(13))
    core = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(core).line(pts, fill=color + (min(255, alpha + 70),),
                              width=width, joint="curve")
    a = np.asarray(base_im.convert("RGB")).astype(np.float32)
    for lay in (halo, core):
        wgt = (np.asarray(lay.split()[3]).astype(np.float32)
               / 255.0)[..., None]
        a += np.asarray(lay.convert("RGB")).astype(np.float32) * wgt
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8),
                           "RGB").convert("RGBA")


def _glow_dot(base_im, xy, color, r, alpha):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse(
        [xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r],
        fill=color + (alpha,))
    halo = layer.filter(ImageFilter.GaussianBlur(10))
    a = np.asarray(base_im.convert("RGB")).astype(np.float32)
    wgt = (np.asarray(halo.split()[3]).astype(np.float32) / 255.0)[..., None]
    a += np.asarray(halo.convert("RGB")).astype(np.float32) * wgt
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8),
                           "RGB").convert("RGBA")


_INSET_LIN = None


def _inset_buffer():
    """The street the sensor receives (one captured frame of the
    Contrast episode's sun plate), normalised in linear light to
    the beat's 1000:1 budget: its own 99.9th percentile maps to
    1000 and its 0.1th to 1."""
    global _INSET_LIN
    if _INSET_LIN is None:
        src = _plate("plate-sunshade.mp4", tail_from=0.0).frame(2.0)
        src = src.convert("RGB").resize((300, 130))
        lin = _srgb2lin(np.asarray(src).astype(np.float32) / 255.0)
        lum = lin @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
        lo = float(np.percentile(lum, 0.1))
        hi = float(np.percentile(lum, 99.9))
        buf = (lin - lo) * ((1000.0 - 1.0) / max(1e-6, hi - lo)) + 1.0
        _INSET_LIN = np.clip(buf, 0.05, 1000.0)
    return _INSET_LIN


def _sensor_inset(progress):
    """The veil added in linear light: 1% of the scene's brightest
    part (10 units on the 1000-unit budget) at full progress —
    the beat's own arithmetic, measured back off the buffer."""
    buf = _inset_buffer() + 10.0 * progress
    lum = buf @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    measured = float(np.percentile(lum, 99.9)
                     / np.percentile(lum, 0.1))
    disp = _lin2srgb(buf / 1000.0 * 0.92)
    img = Image.fromarray((np.clip(disp, 0, 1) * 255).astype(np.uint8),
                          "RGB")
    return img, measured


def lens_plate(t, progress):
    """Returns (RGBA frame, measured_ratio_at_sensor). `progress`
    is the stray ray's journey 0..1; the wash it delivers builds
    inside the barrel as it travels."""
    # The plate is a slow push-in; stay in its first, stable moment
    # (src 1.2-1.75 s, gently oscillating) so the composited path
    # and wash stay registered on the glass throughout.
    src_t = 1.2 + 0.55 * (0.5 - 0.5 * math.cos(t * 0.25))
    base = _plate("plate-lens.mp4", tail_from=0.0).frame(
        src_t).convert("RGB")
    a = np.asarray(base).astype(np.float32) / 255.0
    if progress > 0.0:
        # The accumulating wash, graded into the photograph: a
        # floor-lift inside the glass (feathered radial mask over
        # the front element), a whisper of it across the whole
        # frame, plus the barrel's own bloom screened back in.
        yy, xx = np.mgrid[0:H, 0:W]
        r2 = ((xx - GLASS_C[0]) / GLASS_R) ** 2 \
            + ((yy - GLASS_C[1]) / GLASS_R) ** 2
        mask = np.clip(1.15 - r2, 0.0, 1.0) ** 1.5
        lift = 0.20 * progress
        lifted = lift + (1.0 - lift) * np.power(
            np.clip(a, 0.0, 1.0), 1.0 / (1.0 + 0.6 * progress))
        wgt = (0.25 + 0.75 * mask)[..., None]
        a = a * (1.0 - wgt) + lifted * wgt
        blur = np.asarray(base.filter(
            ImageFilter.GaussianBlur(16))).astype(np.float32) / 255.0
        a = np.clip(a + blur * (0.16 * progress) * mask[..., None], 0, 1)
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8),
                         "RGB").convert("RGBA")
    # Honest rays: three heights, straight through the glass,
    # converging gently toward the sensor at the right edge.
    for dy in (-52, 0, 52):
        im = _glow_line(im, [(30, GLASS_C[1] + dy),
                             (GLASS_C[0], GLASS_C[1] + dy // 3),
                             (1252, GLASS_C[1] + dy // 2)],
                        (255, 205, 110), 3, 95)
    # The stray ray, drawn as far as it has travelled, with a flare
    # blooming at each bounce point it has reached.
    if progress > 0.0:
        head, prefix = _path_point(STRAY_PATH, progress)
        if len(prefix) >= 2:
            im = _glow_line(im, prefix, (255, 104, 74), 4, 150)
        fracs = _path_fractions(STRAY_PATH)
        for i, vtx in enumerate(STRAY_PATH[1:-1], 1):
            if progress >= fracs[i]:
                im = _glow_dot(im, vtx, (255, 150, 110), 16, 170)
        im = _glow_dot(im, head, (255, 140, 100), 10, 190)
    # Sensor inset: the picture the sensor actually gets.
    inset_im, measured = _sensor_inset(progress)
    im.paste(inset_im, (920, 452))
    dr = ImageDraw.Draw(im)
    dr.rectangle([920, 452, 1220, 582], outline=EDGE + (255,), width=2)
    text_a(im, (1070, 606), "What the sensor gets", F(FR, 21), MUT, 1.0,
           anchor="mm")
    text_a(im, (1070, 640), f"Measured: {_fmt_ratio(measured)}",
           F(FB, 27), GOLD if measured >= 100 else RED, 1.0, anchor="mm")
    return im, measured
# ==================================================================
# BEAT 1 — The Lens Stands in Between (new opening)
# ==================================================================
def beat1(t):
    A = anchors(1)
    dur = seg_dur(1)
    progress = ease((t - A[1]) / max(1.0, dur - A[1])) if t >= A[1] else 0.0
    im, measured = lens_plate(t, progress)
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease(t / 0.8))
    text_a(im, (110, 84), "The lens stands in between", F(FB, 32), FG, hdr_gate(t))
    panel_box(dr, (56, 586, 760, 664))
    text_a(im, (408, 612), "The scene's budget: 1000 : 1 — before the lens takes its cut",
           _fit_font(FB, 24, "The scene's budget: 1000 : 1 — before the lens takes its cut", 680),
           GOLD, ease(min(1.0, t / 0.8)), anchor="mm")
    text_a(im, (408, 642), "Stray light, bounced twice, lands as a wash",
           F(FR, 19), MUT, ease(min(1.0, t / 0.8)), anchor="mm")
    return im


# ==================================================================
# BEAT 2 — The Lens Spends Contrast Before the Sensor Sees It
# (the parent's original Beat 3, inherited whole; its visuals are
# re-rendered from the barrel simulation above)
# ==================================================================
def beat2(t):
    A = anchors(2)
    if t < A[5]:
        progress = ease(t / max(1.0, A[5]))
        im, measured = lens_plate(t, progress)
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "The lens takes a cut — of ratio", F(FB, 32), FG,
               hdr_gate(t))
        w = word_start(2, 3, 3)
        if t >= w:
            _chip(im, dr, (56, 150, 536, 238), "Veiling glare",
                  "Stray light spread across the frame — addition is its weapon",
                  ease((t - w) / 0.6) * hdr_gate(t, 0.6))
        return im
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    panel_box(dr, (90, 120, 1190, 580))
    text_a(im, (W / 2, 172), "A scene at 1000 : 1 — plus a veil of stray light",
           F(FB, 36), FG, ease((t - A[5]) / 0.6), anchor="mm")
    text_a(im, (W / 2, 224), "Worth one percent of its brightest part — ten units, added everywhere",
           F(FR, 28), MUT, ease((t - A[5] - 0.2) / 0.6), anchor="mm")
    dr.rectangle([220, 300, 1060, 348], fill=(245, 246, 248, 255))
    dr.rectangle([220, 420, 228, 468], fill=(110, 118, 135, 255))
    text_a(im, (W / 2, 372), "The highlights barely notice: 1000 becomes 1010",
           F(FR, 28), FG, ease((t - A[5] - 0.3) / 0.6), anchor="mm")
    text_a(im, (W / 2, 492), "The shadows drown: 1 becomes 11",
           F(FR, 28), FG, ease((t - A[5] - 0.4) / 0.6), anchor="mm")
    if t >= A[8]:
        text_a(im, (W / 2, 544), "1010 : 11 — under a hundred to one",
               F(FB, 38), GOLD, ease((t - A[8]) / 0.6), anchor="mm")
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 610, "Coatings cut each surface from about 4% toward 1% — starving the wash at its source",
                  ease((t - A[9]) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    print("CLIPS DONE")
