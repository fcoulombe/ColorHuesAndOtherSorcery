"""Animated clips for Episode 21 — What is HDR Color Data? (1280x720).

Created Dec 20, 2026, from the owner-approved script draft of the
same day. Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json. Cinematic plates (generated, 1280x720,
24 fps, 10 s) carry the scene beats per the owner's Dec 14, 2026
cinematic-first ruling; programmatic overlays carry the information;
beat 2's bit anatomy is genuinely diagrammatic and stays drawn:

  Beat 1 — the canyon plate (blazing sun, near-black shadow) under
  the ordinary-texture opening; then drawn phases: the clip wall at
  1.0, the shadow steps running out, the integer combs, and the
  closing line back over the plate.
  Beat 2 — the half-float bit layout builds group by group (sign /
  exponent / mantissa), the FP32 family row, the range ruler to
  65,504, the 1,024-step doubling zoom, and the growing-steps
  diagrams.
  Beat 3 — the grading-suite plate for the seed sentences (RGBA16F
  and scRGB chips on their spoken cues), then drawn phases for the
  new material: the below-zero number line (a color beyond the
  primaries), the linear-arithmetic lamp pile sailing past the 1.0
  wall, and the finishing-chain chips over the GPU plate.
  Beat 4 — the GPU macro plate under the cost overlays: byte bars
  (4 vs 8 bytes), the 4K frame counter, the hardware-history stamps;
  the close moves to the film-stage plate and ends on the HDR
  section close ("Light, stored as light"). The original OpenEXR
  name reveal was removed by the Dec 20, 2026 post-publish ending
  fix (owner's decision: the handoff read as promising OpenEXR
  next, which is false in the final order).

Polish pass (Dec 28, 2026, HDR cinematic redo): the drawn phases
no longer sit on the flat background — beat 1's drawn phases ride
the canyon plate dimmed (the plate is already the beat's
environment), beat 2's bit anatomy is composited over plate-gpu
(the suite_base idiom: plate slowed to span the beat, darkened to
~55%, feathered dark backing over the panel area), and beat 3's
drawn phases ride plate-gpu / plate-stage the same way. Beat 4
was already over plate-gpu + plate-stage and is unchanged.
Narration, timings, cards and text wording are untouched.

PIL + numpy + stdlib only (the Mac build must run this). Plates are
read through the PlateReader below and ping-ponged so there is no
loop join.
"""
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
TAIL_PAD = {1: 0.10, 2: 0.43, 3: 0.32}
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
    im.alpha_composite(tmp, (int(x) - 2, int(y) - 2))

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


# ------------------------------------------------------------------
# HDR cinematic polish (Dec 28, 2026): drawn phases sit over the
# episode's own photographic plates, never on the flat background.
# B2/B3 use the suite_base idiom (swapchain-colorspace beats 2-3:
# plate slowed to span the beat, darkened to ~55%, soft-edged dark
# backing over the panel area); B1 rides its own canyon plate
# dimmed on the same ping-pong as the beat's plate phases.
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the build's header pill has fully faded out (2.9 s),
    then an eased fade-in (text-fix pattern M1). Multiply into the
    alpha of every beat-start top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit (text-fix pattern M6): step the font down until
    the text fits max_w."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


def _panel_backing():
    """Feathered dark backing (the suite_base idiom): a soft-edged
    dark field over the central panel area, so drawn diagrams and
    text stay fully readable while the plate environment reads
    around the margins."""
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rectangle([24, 30, W - 24, H - 24], fill=118)
    return mask.filter(ImageFilter.GaussianBlur(28))


PANEL_BACKING = _panel_backing()
_BACKING_IMG = Image.new("RGBA", (W, H), (0, 0, 0, 255))
_BACKING_IMG.putalpha(PANEL_BACKING)


def _darkened_plate(plate_name, src_t, darken):
    src = _plate(plate_name, tail_from=0.0).frame(src_t)
    arr = np.asarray(src.convert("RGB")).astype(np.float32) * darken
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8),
                         "RGB").convert("RGBA")
    im.alpha_composite(_BACKING_IMG, (0, 0))
    return im


def canyon_dimmed(t):
    """Beat 1's drawn phases over the beat's own environment: the
    canyon plate on the same ping-pong as the plate phases,
    darkened, with the feathered backing over the panel area."""
    return _darkened_plate("plate-canyon.mp4", _pingpong(t, 0.5), 0.45)


def panel_base(plate_name, t, span):
    """The suite_base idiom: the plate played once, slowed to span
    the whole beat, darkened to 55%, feathered backing over it.
    The beat functions draw their (unchanged) diagrams and text on
    top of the returned image."""
    return _darkened_plate(plate_name, min(t * 10.0 / span, 9.99), 0.55)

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
    # shrink-to-fit (M6): title/sub never wider than the box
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
# BEAT 1 — The Wall at One
# ==================================================================
def _ramp_strip(im, dr, x0, y, w, steps, h=46, vmax=1.0):
    arr = np.zeros((h, w, 3), np.float32)
    xs = np.linspace(0, 1, w)
    q = np.floor(xs * steps) / max(steps - 1, 1)
    v = 0.05 + 0.95 * q
    arr[..., 0] = v; arr[..., 1] = v * 0.92; arr[..., 2] = v * 0.80
    rim = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8),
                          "RGB").convert("RGBA")
    im.alpha_composite(rim, (x0, y))
    dr.rounded_rectangle([x0 - 2, y - 2, x0 + w + 2, y + h + 2], 6,
                         outline=EDGE, width=2)


def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32)

    if t < A[5] or t >= A[9]:
        # ---- Canyon plate: the light itself ----
        pr = _plate("plate-canyon.mp4", tail_from=0.0)
        base = pr.frame(_pingpong(t, 0.5))
        im.paste(base.convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8) if t < A[5] else 1.0)
        if t >= A[9]:
            _paste_band(im, ease((t - A[9]) / 0.7))
            text_a(im, (W / 2, 592),
                   "What light needs: a step that grows with the value it measures",
                   f_lab, FG, ease((t - A[9]) / 0.7), anchor="mm")
            text_a(im, (W / 2, 644), "Precision that floats", f_big, GOLD,
                   ease((t - A[9]) / 0.9), anchor="mm")
            return im
        text_a(im, (110, 84), "The ordinary texture every picture has lived in",
               f_big, FG, ease(t / 0.8))
        if t >= A[1]:
            ra = ease((t - A[1]) / 0.6)
            _paste_band(im, ra)
            _ramp_strip(im, dr, 110, 498, 1060, 32)
            text_a(im, (110, 556), "0", f_sm, FG, ra)
            text_a(im, (1170, 556), "1", f_sm, FG, ra, anchor="mm")
            text_a(im, (W / 2, 610),
                   "Eight bits per channel — 256 steps, spread evenly between zero and one",
                   f_lab, FG, ra, anchor="mm")
        if t >= A[2]:
            text_a(im, (110, 130), "For a finished picture, that is plenty",
                   f_sm, FG, ease((t - A[2]) / 0.6))
        if t >= A[3]:
            text_a(im, (110, 164), "For light itself, it fails at both ends",
                   f_lab, GOLD, ease((t - A[3]) / 0.6))
        if t >= A[4]:
            text_a(im, (110, 228), "Light does not stop at 1.0", f_big, FG,
                   ease((t - A[4]) / 0.6))
        return im

    if t < A[7]:
        # ---- The top end: the clip wall (over the canyon, dimmed) ----
        im = canyon_dimmed(t)
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, 1.0)
        text_a(im, (110, 84), "One is only the brightness you chose to call reference",
               f_big, FG, ease((t - A[5]) / 0.6))
        bx0, bx1, by = 110, 1170, 330
        arr = np.zeros((54, bx1 - bx0, 3), np.float32)
        xs = np.linspace(-2, 3, bx1 - bx0)
        v = np.clip((10 ** xs) / 24.0, 0.03, 1.0)
        arr[..., 0] = v[None, :]; arr[..., 1] = (v * 0.9)[None, :]
        arr[..., 2] = (v * 0.75)[None, :]
        rim = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8),
                              "RGB").convert("RGBA")
        im.alpha_composite(rim, (bx0, by))
        dr.rounded_rectangle([bx0 - 2, by - 2, bx1 + 2, by + 56], 6,
                             outline=EDGE, width=2)
        wallx = bx0 + int(0.4 * (bx1 - bx0))
        dr.line([wallx, by - 70, wallx, by + 90], fill=FG, width=3)
        text_a(im, (wallx, by + 108), "1.0 — reference", f_sm, FG, anchor="mm")
        chips = [(6.0, "Wall light — 6.0", 200), (24.0, "Sky — 24.0", 128),
                 (1000.0, "Sun disc — 1,000", 200)]
        for val, lab, lift in chips:
            fx = (math.log10(val) + 2) / 5.0
            cx = bx0 + fx * (bx1 - bx0)
            panel_box(dr, (cx - 92, by - lift, cx + 92, by - lift + 54))
            text_a(im, (cx, by - lift + 27), lab, F(FR, 19), FG, anchor="mm")
            arrow(dr, (cx, by - lift + 58), (cx, by - 8), MUT, 3, 9)
        if t >= A[6]:
            ca = ease((t - A[6]) / 0.7)
            flat = Image.new("RGBA", (bx1 - wallx, 54), (255, 255, 255,
                                                         int(235 * ca)))
            im.alpha_composite(flat, (wallx, by))
            dr = ImageDraw.Draw(im)
            text_a(im, ((wallx + bx1) / 2, by + 108),
                   "Clipped — one flat value", f_lab, RED, ca, anchor="mm")
            text_a(im, (110, 560),
                   "An integer texture clips all of it to the same flat value",
                   f_lab, FG, ca)
        return im

    if t < A[8]:
        # ---- The bottom end: the steps run out (over the canyon) ----
        im = canyon_dimmed(t)
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, 1.0)
        text_a(im, (110, 84), "At the bottom, the even spacing runs out",
               f_big, FG, ease((t - A[7]) / 0.6))
        _ramp_strip(im, dr, 110, 250, 1060, 8, h=120)
        for k in range(9):
            x = 110 + k * (1060 / 8)
            dr.line([x, 340, x, 370], fill=EDGE, width=3)
        text_a(im, (110, 392), "0", f_sm, FG)
        text_a(im, (1170, 392), "0.06", f_sm, FG, anchor="mm")
        text_a(im, (110, 470),
               "In the shadows, each step is a large fraction of the light actually there",
               f_lab, FG, ease((t - A[7]) / 0.8))
        text_a(im, (110, 524), "Smooth gradients break into bands", f_lab,
               GOLD, ease((t - A[7] - 1.2) / 0.8))
        return im

    # ---- More integer bits only move the wall (over the canyon) ----
    im = canyon_dimmed(t)
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, 1.0)
    text_a(im, (110, 84), "More integer bits only move the wall", f_big, FG,
           ease((t - A[8]) / 0.6))
    text_a(im, (110, 196), "8-bit integer — 256 steps", f_lab, FG)
    for k in range(257):
        x = 110 + k * (1060 / 256)
        dr.line([x, 240, x, 282], fill=MUT, width=2)
    text_a(im, (110, 330), "16-bit integer — 65,536 steps", f_lab, FG,
           ease((t - A[8] - 0.8) / 0.6))
    for k in range(0, 1061, 3):
        dr.line([110 + k, 374, 110 + k, 416], fill=MUT, width=1)
    text_a(im, (110, 480),
           "The steps stay even — wasted on the huge values, starved at the tiny ones",
           f_lab, FG, ease((t - A[8] - 1.4) / 0.7))
    text_a(im, (110, 534), "The wall does not move. It only gets finer bricks.",
           f_sm, MUT, ease((t - A[8] - 2.2) / 0.7))
    return im


# ==================================================================
# BEAT 2 — Anatomy of a Half Float
# ==================================================================
HALF_BITS = [("0", CYAN)] + [(c, GOLD) for c in "01111"] + \
            [(c, BLUE) for c in "1000000000"]


def _bit_row(im, dr, x0, y, lit, cell=58, hgt=84, gap=6, bits=None,
             cols=None):
    bits = bits or HALF_BITS
    for i, (ch, col) in enumerate(bits):
        x = x0 + i * (cell + gap)
        on = lit(i) if callable(lit) else lit
        fill = mix(BG, col, 0.38) if on else PANEL
        edge = col if on else EDGE
        dr.rounded_rectangle([x, y, x + cell, y + hgt], 8, fill=fill,
                             outline=edge, width=2)
        text_a(im, (x + cell / 2, y + hgt / 2), ch,
               F(FB, 30 if cell >= 50 else 17),
               FG if on else MUT, 1.0, anchor="mm")


def beat2(t):
    A = anchors(2)
    # The bit anatomy is genuinely diagrammatic and stays drawn —
    # composited over plate-gpu darkened with the feathered backing
    # (suite_base idiom), never on the flat background.
    im = panel_base("plate-gpu.mp4", t, seg_dur(2))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32)
    x0 = (W - (16 * 58 + 15 * 6)) // 2

    if t < A[2]:
        text_a(im, (110, 84), "Take sixteen bits — and spend them differently",
               f_big, FG, hdr_gate(t))
        s_on = t >= A[1] + 0.2
        e_on = t >= A[1] + 3.2
        m_on = t >= A[1] + 6.6

        def lit(i):
            if i == 0:
                return s_on
            if i <= 5:
                return e_on
            return m_on
        _bit_row(im, dr, x0, 210, lit)
        y2 = 210 + 84 + 26
        if s_on:
            lab = "Sign — 1 bit"
            text_a(im, (x0 + 58 - tw(f_lab, lab) / 2, y2), lab, f_lab, CYAN,
                   ease((t - A[1] - 0.2) / 0.5), anchor="mm")
        if e_on:
            ea = ease((t - A[1] - 3.2) / 0.5)
            text_a(im, (x0 + 221, y2), "Exponent — 5 bits", f_lab,
                   GOLD, ea, anchor="mm")
            text_a(im, (x0 + 221, y2 + 40),
                   "A power of two — scales everything else", f_sm, MUT, ea,
                   anchor="mm")
        if m_on:
            ma = ease((t - A[1] - 6.6) / 0.5)
            text_a(im, (x0 + 701, y2), "Mantissa — 10 bits", f_lab,
                   BLUE, ma, anchor="mm")
            text_a(im, (x0 + 701, y2 + 40), "The value's digits",
                   f_sm, MUT, ma, anchor="mm")
            text_a(im, (W / 2, 560), "0 · 01111 · 1000000000  =  1.5",
                   f_lab, GOLD, ma, anchor="mm")
        return im

    if t < A[3]:
        text_a(im, (110, 84), "The sixteen-bit member of the floating-point family",
               f_big, FG, ease((t - A[2]) / 0.6))
        text_a(im, (110, 150), "Half float — 16 bits", f_lab, FG)
        _bit_row(im, dr, x0, 196, True)
        text_a(im, (110, 356), "Full float — 32 bits", f_lab, MUT)
        bits32 = [("0", CYAN)] + [(c, GOLD) for c in "01111111"] + \
                 [(c, BLUE) for c in "10000000000000000000000"]
        _bit_row(im, dr, 162, 402, True, cell=26, hgt=52, gap=4,
                 bits=bits32)
        text_a(im, (W / 2, 520),
               "1 sign · 8 exponent · 23 mantissa — the family your shaders already use at thirty-two bits",
               f_sm, MUT, ease((t - A[2] - 0.8) / 0.6), anchor="mm")
        return im

    if t < A[4]:
        text_a(im, (110, 84), "The exponent buys the range", f_big, FG,
               ease((t - A[3]) / 0.6))
        ax0, ax1, ay = 110, 1170, 360
        dr.line([ax0, ay, ax1, ay], fill=EDGE, width=3)
        for k in range(31):
            fx = k / 30.0
            x = ax0 + fx * (ax1 - ax0)
            big = k in (14, 30)
            dr.line([x, ay - (16 if big else 9), x, ay], fill=MUT, width=2)
        text_a(im, (ax0, ay + 26), "Near zero", f_sm, FG)
        text_a(im, (ax0 + (14 / 30) * (ax1 - ax0), ay + 26), "1", f_sm, FG,
               anchor="mm")
        text_a(im, (ax1, ay + 26), "65,504", f_lab, GOLD, anchor="mm")
        sweep = ease((t - A[3]) / max(0.1, (A[4] - A[3]) * 0.85))
        sx = ax0 + sweep * (ax1 - ax0)
        dr.ellipse([sx - 8, ay - 34, sx + 8, ay - 18], fill=GOLD)
        text_a(im, (W / 2, 470), "About thirty stops of light, end to end",
               f_lab, GOLD, ease((t - A[3] - 0.8) / 0.6), anchor="mm")
        return im

    if t < A[5]:
        text_a(im, (110, 84), "The mantissa sets the price", f_big, FG,
               ease((t - A[4]) / 0.6))
        bx0, bx1, by = 110, 1170, 280
        dr.rectangle([bx0, by, bx1, by + 54], fill=(26, 26, 34),
                     outline=EDGE, width=2)
        for k in range(0, 1025, 2):
            x = bx0 + k * (bx1 - bx0) / 1024
            dr.line([x, by + 8, x, by + 46], fill=CYAN, width=1)
        text_a(im, (bx0, by + 74), "1.0", f_sm, FG)
        text_a(im, (bx1, by + 74), "2.0", f_sm, FG, anchor="mm")
        text_a(im, (W / 2, 430), "1,024 steps inside each doubling",
               f_lab, FG, ease((t - A[4] - 0.5) / 0.6), anchor="mm")
        text_a(im, (W / 2, 478), "Roughly three decimal digits", f_sm, MUT,
               ease((t - A[4] - 1.1) / 0.6), anchor="mm")
        return im

    if t < A[7]:
        text_a(im, (110, 84), "The steps are not even — and that is the right trade for light",
               f_big, FG, ease((t - A[5]) / 0.6))
        ax0, ay = 110, 560
        dr.line([ax0, ay, 1170, ay], fill=EDGE, width=3)
        for v, lab in ((1, "1"), (2, "2"), (4, "4"), (8, "8")):
            x = ax0 + v * (1060 / 8)
            dr.line([x, ay, x, ay + 12], fill=MUT, width=2)
            text_a(im, (x, ay + 34), lab, f_sm, FG, anchor="mm")
        for row, (lo, hi) in enumerate(((1, 2), (2, 4), (4, 8))):
            y = 210 + row * 110
            xa = ax0 + lo * (1060 / 8); xb = ax0 + hi * (1060 / 8)
            dr.rectangle([xa, y, xb, y + 44], fill=(26, 26, 34),
                         outline=EDGE, width=2)
            for k in range(13):
                x = xa + k * (xb - xa) / 12
                dr.line([x, y + 6, x, y + 38], fill=CYAN, width=2)
            text_a(im, (xb + 18, y + 8), f"{lo} → {hi}", f_sm, MUT)
        if t >= A[6]:
            text_a(im, (110, 606),
                   "Double the value and the step doubles with it",
                   f_sm, GOLD, ease((t - A[6]) / 0.6))
            text_a(im, (110, 644),
                   "Across its working range — never more than about 0.1% of the value",
                   f_sm, GOLD, ease((t - A[6] - 0.4) / 0.6))
        return im

    if t < A[9]:
        pa = ease((t - A[7]) / 0.6)
        panel_box(dr, (110, 190, 590, 470), fill=mix(BG, PANEL, pa),
                  edge=mix(BG, EDGE, pa))
        text_a(im, (350, 226), "Shadows", f_lab, FG, pa, anchor="mm")
        for k in range(41):
            x = 140 + k * 10
            dr.line([x, 280, x, 340], fill=mix(BG, CYAN, pa), width=2)
        text_a(im, (350, 396), "Fine steps —", f_lab, FG, pa, anchor="mm")
        text_a(im, (350, 432), "your eye counts every one", f_sm, MUT, pa,
               anchor="mm")
        if t >= A[8]:
            ha = ease((t - A[8]) / 0.6)
            panel_box(dr, (690, 190, 1170, 470), fill=mix(BG, PANEL, ha),
                      edge=mix(BG, EDGE, ha))
            text_a(im, (930, 226), "Highlights", f_lab, FG, ha, anchor="mm")
            for k in range(6):
                x = 730 + k * 80
                dr.line([x, 280, x, 340], fill=mix(BG, GOLD, ha), width=3)
            text_a(im, (930, 396), "Coarse steps —", f_lab, FG, ha,
                   anchor="mm")
            text_a(im, (930, 432), "a tenth of a percent is invisible",
                   f_sm, MUT, ha, anchor="mm")
        return im

    text_a(im, (W / 2, 250), "Light is measured in ratios — stops, doublings",
           f_big, GOLD, ease((t - A[9]) / 0.7), anchor="mm")
    text_a(im, (W / 2, 308), "And this number's precision works the same way",
           f_lab, FG, ease((t - A[9] - 0.7) / 0.6), anchor="mm")
    ax0, ax1, ay = 240, 1040, 430
    dr.line([ax0, ay, ax1, ay], fill=EDGE, width=3)
    for k in range(31):
        x = ax0 + (k / 30) * (ax1 - ax0)
        dr.line([x, ay - 10, x, ay], fill=MUT, width=2)
    return im


def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32)

    if t < A[3]:
        # ---- GPU phase: the grading-suite plate (seed sentences) ----
        pr = _plate("plate-suite.mp4", tail_from=0.0)
        base = pr.frame(_pingpong(t, 0.5))
        im.paste(base.convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "On the GPU: a first-class texture format",
               f_big, FG, ease(t / 0.8))
        w_fmt = word_start(3, 0, 10)   # "RGBA16F,"
        if t >= w_fmt:
            _chip(im, dr, (856, 128, 1170, 216), "RGBA16F",
                  "Four half channels", ease((t - w_fmt) / 0.6))
        w_samp = word_start(3, 0, 15)  # "sampled,"
        if t >= w_samp:
            _paste_band(im, ease((t - w_samp) / 0.6))
            text_a(im, (W / 2, 600), "Sampled · Filtered · Blended — natively, by the hardware",
                   f_lab, FG, ease((t - w_samp) / 0.6), anchor="mm")
        if t >= A[1]:
            la = ease((t - A[1]) / 0.6)
            for (lx, ly, lt) in ((648, 186, "1,000"), (618, 300, "24.0"),
                                 (384, 330, "6.0")):
                dr.text((lx, ly), lt, font=f_lab, fill=mix(BG, GOLD, la),
                        stroke_width=2, stroke_fill=(20, 20, 20))
            _paste_band(im, la)
            text_a(im, (W / 2, 648),
                   "Brightness piles up far past one — waiting for tone mapping",
                   f_lab, FG, la, anchor="mm")
        if t >= A[2]:
            w_sc = word_start(3, 2, 4)  # "scRGB"
            if t >= w_sc:
                _chip(im, dr, (110, 128, 424, 216), "scRGB",
                      "The swapchain form",
                      ease((t - w_sc) / 0.6))
            text_a(im, (110, 452), "Floating point · Linear · Below zero and above one",
                   f_sm, FG, ease((t - A[2]) / 0.6))
        return im

    if t < A[4]:
        # ---- Below zero: the range stretches in both directions
        # (drawn, over plate-gpu via the suite_base idiom) ----
        im = panel_base("plate-gpu.mp4", t, seg_dur(3))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, 1.0)
        text_a(im, (110, 84), "Below zero is not an error", f_big, FG,
               ease((t - A[3]) / 0.6))
        ax0, ax1, ay = 110, 1170, 380
        dr.line([ax0, ay, ax1, ay], fill=EDGE, width=3)
        # value v in [-1, 2] -> x
        def vx(v):
            return ax0 + (v + 1.0) / 3.0 * (ax1 - ax0)
        for v, lab in ((-1, "−1"), (0, "0"), (1, "1"), (2, "2")):
            x = vx(v)
            dr.line([x, ay - 12, x, ay + 12], fill=MUT, width=2)
            text_a(im, (x, ay + 36), lab, f_sm, FG, anchor="mm")
        # the ordinary [0,1] bracket
        ba = ease((t - A[3] - 0.4) / 0.6)
        dr.line([vx(0), ay - 46, vx(1), ay - 46], fill=mix(BG, CYAN, ba),
                width=3)
        dr.line([vx(0), ay - 56, vx(0), ay - 36], fill=mix(BG, CYAN, ba),
                width=3)
        dr.line([vx(1), ay - 56, vx(1), ay - 36], fill=mix(BG, CYAN, ba),
                width=3)
        text_a(im, ((vx(0) + vx(1)) / 2, ay - 78), "The sRGB primaries",
               f_sm, mix(BG, CYAN, ba), ba, anchor="mm")
        # a negative point: a color beyond the primaries
        pa = ease((t - A[3] - 1.6) / 0.6)
        px = vx(-0.45)
        glow = 0.75 + 0.25 * math.sin(t * 3.0)
        dr.ellipse([px - 13, ay - 13, px + 13, ay + 13],
                   fill=mix(BG, (255, 60, 140), pa * glow))
        dr.ellipse([px - 6, ay - 6, px + 6, ay + 6],
                   fill=mix(BG, FG, pa))
        text_a(im, (px, ay + 84), "A negative value", f_lab,
               mix(BG, (255, 60, 140), pa), pa, anchor="mm")
        text_a(im, (W / 2, 560),
               "A color more saturated than the format's own primaries",
               f_lab, FG, ease((t - A[3] - 2.4) / 0.6), anchor="mm")
        text_a(im, (W / 2, 610), "The range stretches in both directions",
               f_sm, MUT, ease((t - A[3] - 3.2) / 0.6), anchor="mm")
        return im

    if t < A[6]:
        # ---- Linear arithmetic: light adds to light
        # (drawn, over plate-stage via the suite_base idiom) ----
        im = panel_base("plate-stage.mp4", t, seg_dur(3))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, 1.0)
        text_a(im, (110, 84), "The values are linear — the arithmetic simply works",
               f_big, FG, ease((t - A[4]) / 0.6))
        # one pixel cell filling with lamps
        cx0, cy0, cs = 150, 210, 300
        dr.rounded_rectangle([cx0, cy0, cx0 + cs, cy0 + cs], 12,
                             outline=EDGE, width=3)
        n_on = 100 if t >= A[5] else 12
        tt = t - (A[5] if t >= A[5] else A[4])
        shown = min(n_on, 1 + int(tt * 30))
        for i in range(shown):
            gx, gy = i % 10, i // 10
            x = cx0 + 18 + gx * 27
            y = cy0 + 18 + gy * 27
            dr.ellipse([x, y, x + 16, y + 16], fill=GOLD)
        text_a(im, (cx0 + cs / 2, cy0 + cs + 44), "One pixel",
               f_lab, FG, anchor="mm")
        # the sum bar, sailing past the 1.0 wall
        bx0, bx1, by = 560, 1170, 300
        dr.rectangle([bx0, by, bx1, by + 54], fill=(26, 26, 34),
                     outline=EDGE, width=2)
        total = 4.0 if t >= A[5] else 0.8
        fillw = min(1.0, (0.25 + tt * 0.5)) * (bx1 - bx0) * min(total, 4.0) / 4.0
        dr.rectangle([bx0, by, bx0 + fillw, by + 54], fill=(120, 90, 20))
        wallx = bx0 + (bx1 - bx0) / 4.0
        dr.line([wallx, by - 26, wallx, by + 80], fill=FG, width=3)
        text_a(im, (wallx, by + 102), "1.0", f_sm, FG, anchor="mm")
        text_a(im, (bx0, by - 44), "Light adds to light", f_lab, FG)
        if t >= A[5]:
            text_a(im, (560, 470), "A hundred lamps pile into one pixel",
                   f_lab, FG, ease((t - A[5]) / 0.6))
            text_a(im, (560, 516), "Nothing clips until you decide it does",
                   f_lab, GOLD, ease((t - A[5] - 0.7) / 0.6))
        return im

    if t < A[7]:
        # ---- The finishing chain, over the GPU plate ----
        pr = _plate("plate-gpu.mp4", tail_from=0.0)
        base = pr.frame(_pingpong(t, 0.5))
        im.paste(base.convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        shade = Image.new("RGBA", (W, H), (0, 0, 0, 60))
        im.alpha_composite(shade, (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[6]) / 0.6))
        text_a(im, (110, 84), "The HDR finishing chain runs on numbers like these",
               f_big, FG, ease((t - A[6]) / 0.6))
        steps = ["Exposure", "Bloom", "Tone Mapping"]
        for i, s in enumerate(steps):
            if t < A[6] + 0.5 + i * 0.9:
                continue
            ca = ease((t - A[6] - 0.5 - i * 0.9) / 0.5)
            x = 150 + i * 350
            _chip(im, dr, (x, 300, x + 300, 388), s, None, ca, title_col=FG)
            if i < 2:
                arrow(dr, (x + 308, 344), (x + 342, 344),
                      fill=mix(BG, MUT, ca), width=3, head=10)
        _paste_band(im, ease((t - A[6] - 1.2) / 0.6))
        text_a(im, (W / 2, 610), "Before a display ever sees a value",
               f_lab, FG, ease((t - A[6] - 1.2) / 0.6), anchor="mm")
        return im

    # ---- Close: the display pipeline's own number ----
    pr = _plate("plate-gpu.mp4", tail_from=0.0)
    base = pr.frame(_pingpong(t, 0.5))
    im.paste(base.convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 60))
    im.alpha_composite(shade, (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, 1.0)
    if t < A[8]:
        text_a(im, (110, 84), "Why the swapchain could offer this format",
               f_big, FG, ease((t - A[7]) / 0.6))
        _paste_band(im, ease((t - A[7]) / 0.6))
        text_a(im, (W / 2, 592),
               "What the renderer produced is already what the display pipeline expects",
               f_lab, FG, ease((t - A[7]) / 0.6), anchor="mm")
    elif t < A[9]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        text_a(im, (W / 2, 592),
               "Not an encoding the hardware has to unpack first",
               f_lab, FG, ease((t - A[8]) / 0.6), anchor="mm")
    else:
        _paste_band(im, ease((t - A[9]) / 0.6))
        text_a(im, (W / 2, 610), "The hardware's own way of holding light",
               f_big, GOLD, ease((t - A[9]) / 0.7), anchor="mm")
    return im


# ==================================================================
# BEAT 4 — Eight Bytes a Pixel
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)

    if t >= A[7]:
        # ---- The close: from the working format to the file ----
        pr = _plate("plate-stage.mp4", tail_from=0.0)
        base = pr.frame(_pingpong(t, 0.45))
        im.paste(base.convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        shade = Image.new("RGBA", (W, H), (0, 0, 0, 55))
        im.alpha_composite(shade, (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[7]) / 0.6))
        text_a(im, (110, 84), "On disk, light still needs somewhere to live",
               f_big, FG, ease((t - A[7]) / 0.6))
        if t < A[8]:
            _paste_band(im, ease((t - A[7]) / 0.6))
            text_a(im, (W / 2, 610),
                   "Light, stored as light — saved, shipped and archived",
                   f_lab, FG, ease((t - A[7]) / 0.6), anchor="mm")
        elif t < A[9]:
            _paste_band(im, ease((t - A[8]) / 0.6))
            text_a(im, (W / 2, 592),
                   "A working format is not a file — a file is opened years later,",
                   f_lab, FG, ease((t - A[8]) / 0.6), anchor="mm")
            text_a(im, (W / 2, 636),
                   "by tools that have never met your renderer",
                   f_lab, FG, ease((t - A[8] - 0.5) / 0.6), anchor="mm")
        elif t < A[10]:
            _paste_band(im, ease((t - A[9]) / 0.6))
            text_a(im, (W / 2, 610),
                   "Designed around half float from the first byte — built inside a film studio",
                   f_lab, FG, ease((t - A[9]) / 0.6), anchor="mm")
        else:
            # HDR section close (Dec 20, 2026 ending fix): the motif
            # line as the big centre card, the closing sentence as
            # the band — no format name is promised here anymore.
            na = ease((t - A[10]) / 0.7)
            text_a(im, (W / 2, 300), "Light, stored as light",
                   F(FB, 56), GOLD, na, anchor="mm")
            _paste_band(im, na)
            text_a(im, (W / 2, 610),
                   "The HDR story ends with the number itself",
                   f_lab, FG, na, anchor="mm")
        return im

    pr = _plate("plate-gpu.mp4", tail_from=0.0)
    base = pr.frame(_pingpong(t, 0.5))
    im.paste(base.convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 70))
    im.alpha_composite(shade, (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease(t / 0.8))
    if t < A[3]:
        text_a(im, (110, 84), "None of it is free", f_big, FG, ease(t / 0.8))
    else:
        text_a(im, (110, 84), "The hardware has not always been willing to pay",
               f_big, FG, ease((t - A[3]) / 0.6))

    if t >= A[1]:
        pa = ease((t - A[1]) / 0.6)
        panel_box(dr, (110, 170, 1170, 452), fill=mix(BG, (18, 18, 25), pa),
                  edge=mix(BG, EDGE, pa))
        text_a(im, (140, 196), "RGBA8 — the ordinary texture", f_sm, MUT, pa)
        for i in range(4):
            x = 140 + i * 100
            dr.rounded_rectangle([x, 232, x + 88, 286], 8,
                                 fill=mix(BG, (96, 104, 120), pa))
            text_a(im, (x + 44, 259), "1 B", f_tick, FG, pa, anchor="mm")
        text_a(im, (700, 259), "= 4 bytes a pixel", f_lab, FG, pa,
               anchor="mm")
        text_a(im, (140, 316), "RGBA16F — half float", f_sm, MUT, pa)
        for i in range(8):
            x = 140 + i * 100
            dr.rounded_rectangle([x, 352, x + 88, 406], 8,
                                 fill=mix(BG, (30, 110, 130), pa))
            text_a(im, (x + 44, 379), "2 B" if i % 2 == 0 else "2 B",
                   f_tick, FG, pa, anchor="mm")
        text_a(im, (1036, 379), "= 8 bytes", f_lab, GOLD, pa, anchor="mm")
        if t < A[2]:
            _paste_band(im, pa)
            text_a(im, (W / 2, 610), "One 4K frame ≈ 66 MB — before mipmaps",
                   f_lab, FG, pa, anchor="mm")
    if t >= A[2] and t < A[5]:
        sa = ease((t - A[2]) / 0.6)
        _paste_band(im, sa)
        text_a(im, (W / 2, 556),
               "Sampled, constantly — the bandwidth bill comes due every frame",
               f_lab, GOLD, sa, anchor="mm")
    if t >= A[4]:
        stamps = ["No half-float textures", "Stored, but not filtered",
                  "Charged too much"]
        for i, s in enumerate(stamps):
            if t < A[4] + i * 1.1:
                continue
            sa = ease((t - A[4] - i * 1.1) / 0.5)
            x = 110 + i * 364
            panel_box(dr, (x, 470, x + 344, 530),
                      fill=mix(BG, (40, 16, 14), sa),
                      edge=mix(BG, RED, sa))
            text_a(im, (x + 172, 500), s, f_sm, RED, sa, anchor="mm")
    if t >= A[5] and t < A[6]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        text_a(im, (W / 2, 610), "That gap is where the rest of this family lives",
               f_lab, FG, ease((t - A[5]) / 0.6), anchor="mm")
    if t >= A[6] and t < A[7]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        text_a(im, (W / 2, 592),
               "Where half float is on offer, it is simply the answer",
               f_lab, FG, ease((t - A[6]) / 0.6), anchor="mm")
        text_a(im, (W / 2, 636), "Light, stored as light — nothing to decode",
               f_sm, MUT, ease((t - A[6] - 0.5) / 0.6), anchor="mm")
    return im



if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
