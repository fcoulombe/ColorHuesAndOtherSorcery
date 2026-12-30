"""Animated clips for Episode 16 — What is PQ? (1280x720).

Created Dec 4, 2026, from the owner-approved script draft of Dec 3,
2026. Four beats, rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json:

  Beat 1 — a horizontal code-value axis, 0 to 1, draws itself and
  locks into a ruler: fixed luminance labels pin onto it (0 nits at
  code 0, 10,000 nits at code 1, computed PQ values between). A gamma
  inset beside it slides its nit labels up and down as a display-peak
  dial turns — the same code reading different luminances — then
  greys out while the PQ ruler stays fixed.
  Beat 2 — a just-noticeable-difference threshold curve (Barten model)
  across a log luminance axis; PQ code steps are laid along it as
  blocks of equal PERCEIVED height whose luminance width grows;
  beside it a power curve's steps run alternately too fine (wasted)
  and too coarse (a band flashes in a gradient), and a bit counter
  ticks the power curve up toward 15 while PQ stops at 10.
  Beat 3 — the PQ EOTF curve draws itself on log-luminance axes over
  a ghosted gamma curve; markers light in turn (code 0.50 -> ~93
  nits, 0.75 -> ~1,000 nits, 1.00 -> 10,000 nits) and the final
  quarter of the code axis is highlighted as highlight headroom. The
  full formula and its constants (m1, m2, c1, c2, c3) sit as
  on-screen text at the side — shown, never spoken.
  Beat 4 — mastering badges (1,000 / 4,000 / 10,000 nits) pin onto the
  content and a display tone maps a 4,000-nit master down to its own
  peak over the same ruler; a format list shows one empty greyed
  slot where a PQ format would sit, stamped "Does not exist"; a
  pipeline draws linear render -> tone map -> a shader block stamped
  "PQ encode — written by hand", and the finished frame exits with
  the swapchain color-space tag clipped on.

Cinematic redo (Dec 28, 2026, HDR section redo): every beat is now
composited over a photographic plate, per the design spec
(files/doc-review/hdr-cinematic-redo-design-2026-12-28.md). Beat 1
rides plate-window (dark room, blinding window): the luminance
ruler is composited beside the window with PQ codes pinned at the
computed EOTF luminances, and the gamma inset is the SAME window
plate re-graded at 100/400-nit display peaks (labels sliding), then
greying out while the PQ ruler holds. Beat 2 rides plate-night
(rainy night street): the Barten plot and the PQ step blocks sit
over a gradient strip sampled from the plate's own wet-street
reflections, and the power-curve panel quantizes that same sampled
strip (band flashing in it). Beat 3 rides plate-neon (wet neon
street): its generation hit the 6-video cap on Dec 28, 2026 and
the confirmed fallback plate-night carried B3 for the first
cinematic build; the owner ordered a retry the same evening, the
neon plate landed, and B3 was re-plated with it. The PQ curve
panel sits in-scene over the street, and as each marker lights,
the plate itself responds (0.50: the shadow region lifts; 0.75:
the lamp glow blooms; 1.00: the brightest lamp flares). Beat 4 rides plate-suite: the
suite monitor shows plate-window, mastering badges pin over the
suite, and the display tone-map re-grades the monitor's window
image from the 4,000-nit master down to its peak over the ruler;
the format list and pipeline chain sit over the suite darkened
with the feathered backing (suite_base idiom). Every grade demo
is an honest re-grade of plate pixels. Diagrams survive only as
in-scene panels over the plates. Narration, audio, subtitles,
timings, cards and all on-screen wording are unchanged from the
previous build. Text discipline per doc-review/
text-fix-patterns-2026-12-27.md: M1 hdr_gate() on top-zone text,
M2 end-gated band lines (this episode draws no successive
same-baseline band lines — its bottom captions each own a
distinct baseline), M3 measured chip/headline clearance, M4
sub-line gaps, M5 single owner of the y 585–640 zone per scene,
M6 shrink-to-fit chips.

PIL + numpy + stdlib only (the Mac build must run this). Plates
are read through the PlateReader below and ping-ponged so there
is no loop join.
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
TAIL_PAD = {1: 0.12, 2: 0.27, 3: 0.47}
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
    """Sentence start times (fitted) for beat idx, from timings.json."""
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

# ------------------------------------------------------------------
# Text-fix patterns (doc-review/text-fix-patterns-2026-12-27.md)
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """M1: 0 until the build's header pill has fully faded out
    (2.9 s), then an eased fade-in. Multiply into the alpha of
    every beat-start top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """M6 shrink-to-fit: step the font down until the text fits
    max_w."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    # shrink-to-fit (M6): title/sub never wider than the box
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
# Generated cinematic plates (Dec 28, 2026 HDR redo): clips in
# clips/ carry the beats' scenes, read through a PlateReader
# (ffmpeg rawvideo pipe — PIL + numpy + stdlib only, so the Mac
# build runs this unchanged). Programmatic overlays carry the
# information on top. (Idiom from episodes/hdr-color-data.)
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


def _pingpong(t, rate):
    u = (t * rate) % 20.0
    return u if u <= 10.0 else 20.0 - u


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


def _top_band():
    """Soft black gradient band across the TOP of the frame (mirror
    of BAND): alpha 110 at the top edge, feathering out by y=200.
    Keeps top-zone titles legible over bright plate footage."""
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


def panel_base(plate_name, t, span):
    """The suite_base idiom: the plate played once, slowed to span
    the whole beat, darkened to 55%, feathered backing over it.
    The beat functions draw their diagrams and text on top of the
    returned image."""
    return _darkened_plate(plate_name, min(t * 10.0 / span, 9.99), 0.55)


def plate_pingpong(plate_name, t, darken=1.0, backing=False):
    """The plate ping-ponged over the beat (no loop join), darkened
    by `darken`, optionally with the feathered panel backing."""
    src = _plate(plate_name, tail_from=0.0).frame(_pingpong(t, 0.5))
    if darken < 0.999:
        arr = np.asarray(src.convert("RGB")).astype(np.float32) * darken
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8),
                             "RGB").convert("RGBA")
    else:
        im = src.convert("RGBA")
    if backing:
        im.alpha_composite(_BACKING_IMG, (0, 0))
    return im


def _zone_backing(im, box, alpha=120):
    """A feathered dark field over one zone of the plate (ruler /
    badge areas), so composited graphics stay legible while the
    plate still reads through it."""
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle(box, 18, fill=alpha)
    mask = mask.filter(ImageFilter.GaussianBlur(16))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    lay.putalpha(mask)
    im.alpha_composite(lay, (0, 0))

# ------------------------------------------------------------------
# The PQ EOTF (SMPTE ST 2084) and its inverse. Constants are
# ON-SCREEN material in this episode; the narration never speaks them.
M1 = 0.1593017578125; M2 = 78.84375
C1 = 0.8359375; C2 = 18.8515625; C3 = 18.6875

def pq_eotf(n):
    """Code value 0..1 -> luminance in nits (ST 2084 EOTF)."""
    n = clamp(n)
    nm = n ** (1.0 / M2)
    num = max(nm - C1, 0.0)
    den = C2 - C3 * nm
    return 10000.0 * (num / den) ** (1.0 / M1) if num > 0 else 0.0

def pq_encode(lum):
    """Luminance in nits -> code value 0..1 (ST 2084 inverse EOTF)."""
    y = clamp(lum / 10000.0)
    ym = y ** M1
    return ((C1 + C2 * ym) / (1.0 + C3 * ym)) ** M2

def fmt_nits(v):
    if v == 0: return "0"
    if v >= 1000: return f"{v:,.0f}"
    if v >= 100: return f"{v:.0f}"
    if v >= 10: return f"{v:.0f}"
    return f"{v:.1f}"


# ==================================================================
# BEAT 1 — An absolute curve (over plate-window)
# ==================================================================
def _gamma_window_thumb(t, peak, grey):
    """The gamma inset's picture: the SAME window plate, re-graded
    with a 2.2 power curve at the given display peak (plate pixels
    in, plate pixels out — the relative grade, next to the fixed
    PQ ruler). As `grey` rises the grade dies away to a flat grey,
    while the PQ ruler beside it holds."""
    src = _plate("plate-window.mp4", tail_from=0.0).frame(_pingpong(t, 0.5))
    arr = np.asarray(src.convert("RGB")).astype(np.float32) / 255.0
    g = np.clip((arr ** 2.2) * (peak / 100.0) * 0.92, 0.0, 1.0)
    if grey > 0:
        lum = (g @ np.array([0.2126, 0.7152, 0.0722],
                            dtype=np.float32))[..., None]
        g = g * (1.0 - grey) + (lum * 0.55) * grey
    img = Image.fromarray((np.clip(g, 0, 1) * 255).astype(np.uint8), "RGB")
    img = img.resize((480, 270)).crop((0, 15, 480, 255))
    return img.convert("RGBA")


def beat1(t):
    A = anchors(1)
    im = plate_pingpong("plate-window.mp4", t)
    _paste_top_band(im, ease(t / 0.8))
    # feathered field behind the ruler zone (lower left, under the
    # window) so the ruler and its pins read over the couch/floor
    _zone_backing(im, (72, 312, 668, 612), 118)
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 34); f_tick = F(FR, 20)

    rx0, rx1, ry = 110, 620, 452
    # axis draws itself over sentences 1-2
    draw_u = clamp(t / max(0.1, A[2]))
    xe = rx0 + (rx1 - rx0) * ease_out(draw_u)
    dr.line([rx0, ry, xe, ry], fill=FG, width=4)
    text_a(im, (rx0, ry - 64), "Code Value", f_sm, MUT, ease_out(draw_u))
    text_a(im, (rx0, ry + 44), "0", f_lab, FG, ease_out(draw_u))
    if draw_u > 0.9:
        text_a(im, (rx1 - 12, ry + 44), "1", f_lab, FG, ease((draw_u - 0.9) / 0.1))
    # on-screen names (sentence 3) — left-aligned, clear of the
    # gamma inset that later occupies the top right (M3)
    if t >= A[2]:
        a = ease((t - A[2]) / 0.7)
        text_a(im, (110, 100), "Perceptual Quantizer (PQ)", f_big, FG, a)
        text_a(im, (110, 144), "SMPTE ST 2084", f_lab, CYAN, a)
    # ticks + fixed luminance labels pin on (sentences 4-6): the
    # labels are the computed ST 2084 EOTF values — the ruler is
    # pinned at the plate window's own scale (code 1.0 = the
    # window's peak, 10,000 nits)
    ticks = [(0.0, "0 nits — black"), (0.25, None), (0.5, None),
             (0.75, None), (1.0, "10,000 nits")]
    if t >= A[3]:
        pin_u = clamp((t - A[3]) / max(0.1, (A[6] - A[3])))
        n_pin = int(pin_u * len(ticks) + 0.0001)
        for i, (c, lab) in enumerate(ticks):
            if i >= n_pin and not (i == 0 and pin_u > 0):
                continue
            x = rx0 + (rx1 - rx0) * c
            dr.line([x, ry - 14, x, ry + 14], fill=FG, width=3)
            v = pq_eotf(c)
            label = lab if lab else f"{fmt_nits(v)} nits"
            # the short ruler crowds five labels onto one baseline:
            # stagger alternate labels one line higher (M4), with a
            # leader tick up to the raised labels
            ly = ry - 150 if c in (0.25, 0.75) else ry - 108
            if ly < ry - 120:
                dr.line([x, ly + 30, x, ry - 14], fill=MUT, width=1)
            if c == 0.0:
                text_a(im, (x, ly), label, f_sm, FG, ease((t - A[3]) / 0.5))
            elif c == 1.0:
                wtxt = tw(f_sm, label)
                text_a(im, (x - wtxt, ly), label, f_sm, FG)
            else:
                text_a(im, (x, ly), label, f_sm, FG, anchor="mm")
            text_a(im, (x, ry + 74), f"{c:.2f}" if c not in (0.0, 1.0) else "",
                   f_tick, MUT, anchor="mm")
        # the ruler locks: a second line + end caps (end of sentence 6)
        if t >= A[5]:
            la = ease((t - A[5]) / 0.8)
            dr.line([rx0, ry + 26, rx0 + (rx1 - rx0) * la, ry + 26], fill=GOLD, width=3)
            if la > 0.95:
                # set one size down so the line's ink (x ~85–645)
                # stays clear of the scale lines at x >= 670 (M3)
                text_a(im, ((rx0 + rx1) / 2, ry + 116), "Absolute — the same light on every display",
                       f_sm, FG, ease((t - A[5] - 0.4) / 0.6), anchor="mm")
    # gamma inset (sentences 7-8): the same window, re-graded at two
    # display peaks; its nit label slides, then the inset greys out
    # while the PQ ruler stays fixed
    if t >= A[6]:
        ga = ease((t - A[6]) / 0.7)
        grey = ease((t - A[8]) / 1.0) if t >= A[8] else 0.0
        box = (660, 140, 1180, 480)
        panel_box(dr, box, fill=mix(PANEL, (16, 16, 16), grey),
                  edge=mix(EDGE, (60, 60, 60), grey))
        peak = 100.0 + 300.0 * (0.5 + 0.5 * math.sin((t - A[6]) * 1.5))
        if t >= A[8]:
            peak = 250.0
        gcol = mix(GOLD, (150, 150, 150), grey)
        tcol = mix(FG, (140, 140, 140), grey)
        mcol = mix(MUT, (110, 110, 110), grey)
        thumb = _gamma_window_thumb(t, peak, grey)
        if ga < 0.999:
            thumb.putalpha(thumb.split()[3].point(lambda v: int(v * ga)))
        im.alpha_composite(thumb, (680, 196))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([678, 194, 1162, 438], 6,
                             outline=mix(EDGE, (60, 60, 60), grey), width=2)
        text_a(im, (box[0] + 20, box[1] + 14), "Gamma — relative", f_sm, tcol, ga)
        # marker label at code 0.5 riding the grade; its nit label
        # slides with the peak
        lab = f"code 0.50 = {peak * (0.5 ** 2.2):.0f} nits"
        lw = tw(f_sm, lab)
        dr.rounded_rectangle([692, 388, 692 + lw + 24, 424], 6,
                             fill=mix(BG, (16, 16, 16), grey) + (int(200 * ga),))
        text_a(im, (704, 396), lab, f_sm, tcol, ga)
        # the peak dial, over the thumb's dark room corner
        cx, cy, cr = 1108, 352, 30
        dr.ellipse([cx - cr, cy - cr, cx + cr, cy + cr],
                   fill=(10, 10, 14, int(190 * ga)), outline=mcol, width=3)
        ang = -2.4 + (peak - 100.0) / 300.0 * 3.6
        dr.line([cx, cy, cx + cr * 0.78 * math.cos(ang),
                 cy + cr * 0.78 * math.sin(ang)], fill=tcol, width=3)
        text_a(im, (cx, cy + cr + 8), "Display Peak", f_tick, mcol, ga, anchor="mm")
        if t >= A[8]:
            text_a(im, (670, 520), "PQ is not a shape. It is a scale —",
                   f_lab, FG, ease((t - A[8]) / 0.7))
            text_a(im, (670, 560), "The numbers are the light itself.",
                   f_lab, FG, ease((t - A[9]) / 0.7) if t >= A[9] else 0.0)
    return im


# ==================================================================
# BEAT 2 — Why perceptual (over plate-night)
# ==================================================================
def _jnd(lum):
    """Stylised just-noticeable step (relative), Barten-shaped: large in
    the dark, minimum through the midrange, gentle rise at the top."""
    return 0.012 + 0.55 / (1.0 + (lum / 0.08) ** 0.65) + 0.004 * (lum / 10000.0)


def _night_strip(t, w, h):
    """A real gradient strip sampled from the night plate itself:
    the wet-street reflection band (lamp glow falling off across
    the frame), cropped and resized to (w, h). A 1.5x gain re-grade
    lifts the strip's own pixels into the legible range — the
    values are the plate's, only re-exposed."""
    src = _plate("plate-night.mp4", tail_from=0.0).frame(_pingpong(t, 0.5))
    crop = src.convert("RGB").crop((250, 420, 1150, 640)).resize((w, h))
    arr = np.asarray(crop).astype(np.float32) * 1.5
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def beat2(t):
    A = anchors(2)
    # Grade (owner art direction, Dec 28, 2026): HDR is deep
    # contrast and shine — the night plate is only multiplied to
    # 0.68 under the plot (never crushed: the threshold steps live
    # in these shadows, and the wet-street speculars must stay
    # brilliant), with the feathered backing for legibility.
    im = plate_pingpong("plate-night.mp4", t, darken=0.68, backing=True)
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)

    px, py, pw, ph = 110, 470, 700, 300  # plot: x log lum, y step size
    lx0, lx1 = -2.0, 4.0  # log10 nits 0.01 .. 10,000
    def X(lum): return px + pw * (math.log10(max(lum, 0.01)) - lx0) / (lx1 - lx0)
    def Y(rel): return py - ph * clamp((rel - 0.005) / 0.30)

    # ---- threshold curve (sentences 1-2) ----
    if t < A[4]:
        dr.line([px, py, px + pw, py], fill=EDGE, width=2)
        dr.line([px, py, px, py - ph], fill=EDGE, width=2)
        for lum, lab in [(0.01, "0.01"), (1, "1"), (100, "100"), (10000, "10,000")]:
            dr.line([X(lum), py, X(lum), py + 8], fill=EDGE, width=2)
            text_a(im, (X(lum), py + 14), lab, f_tick, MUT, anchor="mm")
        text_a(im, (px + pw / 2, py + 48), "Luminance (Nits, Log Scale)", f_sm, MUT, anchor="mm")
        # top-zone line: gated until the header pill is gone (M1)
        text_a(im, (px, py - ph - 40), "Smallest Visible Step", f_sm, MUT,
               hdr_gate(t, 0.6))
        du = clamp((t - A[0]) / max(0.1, A[2] - A[0]))
        n = max(2, int(97 * du))
        pts = []
        for i in range(n):
            lg = lx0 + (lx1 - lx0) * i / 96
            lum = 10 ** lg
            pts.append((X(lum), Y(_jnd(lum))))
        if len(pts) > 1: dr.line(pts, fill=CYAN, width=4)
        # grey pairs (sentence 3): dark pair differs by a whisper and it
        # shows; bright pair needs a far bigger gap
        if t >= A[2]:
            pa = ease((t - A[2]) / 0.7)
            # dark pair around 2 nits: tiny absolute gap, visible
            bx = X(2.0)
            for k, v in enumerate((52, 66)):
                dr.rounded_rectangle([bx - 64 + k * 68, 210, bx + k * 68, 262], 6,
                                     fill=mix(BG, (v, v, v), pa))
            text_a(im, (bx - 64, 176), "Dark greys — a whisper apart",
                   f_sm, FG, pa)
            # bright pair: gap grows during the sentence until it shows
            gx = X(3000.0)
            gu = clamp((t - A[2]) / max(0.1, (A[3] - A[2]) * 0.9))
            gap = 0.02 + 0.30 * gu
            for k, f_ in enumerate((0.86, min(1.0, 0.84 + gap * 0.5))):
                v = int(255 * min(f_, 1.0))
                dr.rounded_rectangle([gx - 96 + k * 68, 210, gx - 32 + k * 68, 262], 6,
                                     fill=mix(BG, (v, v, v), pa))
            if gu > 0.85:
                text_a(im, (gx - 96, 176), "Bright whites — a far bigger gap",
                       f_sm, FG, ease((gu - 0.85) / 0.15))
        if t >= A[3]:
            text_a(im, (px, 84), "Barten model — just-noticeable differences",
                   f_lab, FG, ease((t - A[3]) / 0.7))
        return im

    # ---- PQ steps along the threshold (sentences 5-7) ----
    # equal perceived height, growing luminance width, laid over a
    # real gradient strip sampled from the plate: as each step
    # lights, its segment of the strip snaps to that segment's own
    # mean plate color — PQ steps applied to plate pixels.
    text_a(im, (110, 108), "PQ code steps — equal perceived steps", f_big, FG,
           ease((t - A[4]) / 0.7))
    bx0, bx1, by, bh = 110, 900, 520, 210
    nsteps = 12
    step_prog = clamp((t - A[4]) / max(0.1, (A[6] - A[4]) * 0.95)) if t >= A[4] else 0.0
    lit = int(step_prog * nsteps + 0.0001)
    strip = _night_strip(t, bx1 - bx0, 80)
    sarr = np.asarray(strip).astype(np.float32)
    segw = (bx1 - bx0) / nsteps
    for i in range(nsteps):
        if i >= lit: continue
        s0, s1 = int(i * segw), int((i + 1) * segw)
        sarr[:, s0:s1] = sarr[:, s0:s1].mean(axis=(0, 1))
    sim = Image.fromarray(np.clip(sarr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    sim.putalpha(sim.split()[3].point(lambda v: int(v * ease((t - A[4]) / 0.7))))
    im.alpha_composite(sim, (bx0, 250))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([bx0 - 2, 248, bx1 + 2, 332], 6, outline=EDGE, width=2)
    dr.line([bx0, by, bx1, by], fill=EDGE, width=2)
    for i in range(nsteps):
        if i >= lit: continue
        c0, c1 = i / nsteps, (i + 1) / nsteps
        x0 = bx0 + (bx1 - bx0) * c0; x1 = bx0 + (bx1 - bx0) * c1
        lum1 = pq_eotf(c1)
        # block height encodes the PERCEIVED step: constant by design
        top = by - bh * 0.55
        shade = 40 + int(200 * c0)
        dr.rectangle([x0 + 1, top, x1 - 1, by - 1], fill=(shade, shade, shade + 8),
                     outline=EDGE)
        if i in (0, 5, 11):
            text_a(im, ((x0 + x1) / 2, by + 12), f"{fmt_nits(lum1)}",
                   f_tick, MUT, anchor="mm")
    text_a(im, (bx0, by + 44), "Code Steps (Equal) → Luminance (Growing)", f_sm, MUT,
           ease((t - A[5]) / 0.7) if t >= A[5] else 0.0)
    if t >= A[6]:
        text_a(im, (bx0, 620), "10 bits of PQ — steps at the threshold, almost none wasted",
               f_lab, GREEN, ease((t - A[6]) / 0.7))
    # ---- power-curve contrast (sentence 8): the SAME sampled strip,
    # quantized by a power curve — steps alternate wasted / banding,
    # and a band flashes in the strip ----
    if t >= A[7]:
        pa = ease((t - A[7]) / 0.7)
        box = (928, 148, 1252, 502)
        panel_box(dr, box)
        text_a(im, (box[0] + 18, box[1] + 14), "Power Curve", f_sm, FG, pa)
        gx0, gx1, gy, gh = box[0] + 18, box[2] - 18, box[1] + 62, 90
        strip2 = _night_strip(t, gx1 - gx0, gh)
        arr = np.asarray(strip2).astype(np.float32) / 255.0
        lum = (arr @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32))
        q = np.floor((np.clip(lum, 0, 1) ** 2.2) * 24) / 24
        scale = np.where(lum > 0.004, (q ** (1 / 2.2)) / np.maximum(lum, 0.004),
                         1.0)[..., None]
        arr = np.clip(arr * scale, 0, 1)
        xs = np.linspace(0, 1, gx1 - gx0)
        band = (np.abs(xs - 0.45) < 0.012) & (np.sin(t * 6) > 0)
        arr[:, band] = (1.0, 0.36, 0.31)
        gim = Image.fromarray((arr * 255).astype(np.uint8), "RGB").convert("RGBA")
        gim.putalpha(gim.split()[3].point(lambda v: int(v * pa)))
        im.alpha_composite(gim, (gx0, gy))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([gx0 - 2, gy - 2, gx1 + 2, gy + gh + 2], 6, outline=EDGE, width=2)
        text_a(im, (box[0] + 18, gy + gh + 14), "Too fine here — wasted", f_sm, MUT, pa)
        text_a(im, (box[0] + 18, gy + gh + 44), "Too coarse there — banding", f_sm, RED, pa)
        # bit counters (shrink-to-fit inside the panel, M6)
        cnt = min(15, 10 + int((t - A[7]) * 1.4))
        ctxt = f"Power Curve: {cnt} bits"
        text_a(im, (box[0] + 18, box[3] - 82), ctxt,
               _fit_font(FB, 26, ctxt, (box[2] - box[0]) - 36),
               RED if cnt >= 15 else FG, pa)
        text_a(im, (box[0] + 18, box[3] - 48), "PQ: 10 bits", f_lab, GREEN, pa)
        text_a(im, (110, 160), "10 bits of PQ ≈ 15 bits of power curve", f_lab, FG,
               ease((t - A[7] - 0.5) / 0.7) if t > A[7] + 0.5 else 0.0)
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.8))
        text_a(im, (W / 2, 668), "The curve is the eye, drawn as a function",
               f_lab, FG, ease((t - A[8]) / 0.8), anchor="mm")
    return im


# ==================================================================
# BEAT 3 — The shape of the function (over plate-neon;
# see the module docstring and manifest.md)
# ==================================================================
def _night_graded(t):
    """The night plate, re-graded in step with the curve markers:
    at code 0.50 (sentence 6) the plate's shadow region lifts; at
    0.75 (sentence 7) its lamp glow blooms; at 1.00 (sentence 8)
    the brightest lamp flares. Plate pixels in, plate pixels out."""
    A = anchors(3)
    src = _plate("plate-neon.mp4", tail_from=0.0).frame(_pingpong(t, 0.5))
    arr = np.asarray(src.convert("RGB")).astype(np.float32) / 255.0
    if t >= A[5]:
        a = ease((t - A[5]) / 1.2)
        lifted = arr ** 0.72
        arr = arr + (lifted - arr) * 0.45 * a
    if t >= A[6]:
        a = ease((t - A[6]) / 1.2)
        bright = np.clip(arr - 0.55, 0.0, None) / 0.45
        bimg = Image.fromarray((bright * 255).astype(np.uint8), "RGB") \
            .filter(ImageFilter.GaussianBlur(18))
        arr = np.clip(arr + np.asarray(bimg).astype(np.float32)
                      / 255.0 * 0.55 * a, 0.0, 1.0)
    im = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8),
                         "RGB").convert("RGBA")
    im.alpha_composite(_BACKING_IMG, (0, 0))
    if t >= A[7]:
        # the brightest flare: a radial glow on the plate's central
        # street lamp (the plate's own brightest source)
        a = ease((t - A[7]) / 0.8) * (0.82 + 0.18 * math.sin(t * 4))
        gs = 190
        gy, gx = np.mgrid[0:gs, 0:gs]
        d2 = ((gx - gs / 2) ** 2 + (gy - gs / 2) ** 2) / (gs / 2) ** 2
        alpha = np.clip(1.0 - d2, 0.0, 1.0) ** 2 * 190 * a
        glow = np.zeros((gs, gs, 4), dtype=np.uint8)
        glow[..., 0] = 255; glow[..., 1] = 244; glow[..., 2] = 214
        glow[..., 3] = alpha.astype(np.uint8)
        im.alpha_composite(Image.fromarray(glow, "RGBA"), (597 - gs // 2, 277 - gs // 2))
    return im


def beat3(t):
    A = anchors(3)
    im = _night_graded(t)
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)
    f_mono = F(FR, 17); f_monob = F(FB, 20)

    px, py, pw, ph = 110, 560, 700, 400  # x code 0..1, y log lum
    ly0, ly1 = -1.0, 4.0  # 0.1 .. 10,000 nits
    def X(c): return px + pw * c
    def Y(lum):
        lum = max(lum, 0.1)
        return py - ph * (math.log10(lum) - ly0) / (ly1 - ly0)
    # gridlines
    for lum, lab in [(0.1, "0.1"), (1, "1"), (10, "10"), (100, "100"),
                     (1000, "1,000"), (10000, "10,000")]:
        dr.line([px, Y(lum), px + pw, Y(lum)], fill=(36, 36, 44), width=1)
        text_a(im, (px - 14 - tw(f_tick, lab), Y(lum) - 9), lab, f_tick, MUT)
    dr.line([px, py, px + pw, py], fill=EDGE, width=2)
    dr.line([px, py, px, py - ph], fill=EDGE, width=2)
    text_a(im, (px + pw / 2, py + 36), "Code Value", f_sm, MUT, anchor="mm")
    # top-zone line: gated until the header pill is gone (M1)
    text_a(im, (px, py - ph - 38), "Luminance (Nits, Log Scale)", f_sm, MUT,
           hdr_gate(t, 0.6))
    # ghost gamma (power law to the same peak)
    gpts = [(X(i / 48), Y(10000.0 * (i / 48) ** 2.2)) for i in range(49)]
    dr.line(gpts, fill=(96, 96, 104), width=2)
    text_a(im, (X(0.52), Y(10000.0 * 0.52 ** 2.2) - 28), "Power Law", f_sm,
           (150, 150, 156))
    # formula panel (sentences 3-4): shown, never spoken — an
    # in-scene panel over the plate, not a page
    if t >= A[2]:
        fa = ease((t - A[2]) / 0.8)
        box = (850, 150, 1250, 470)
        panel_box(dr, box)
        lines = [("PQ EOTF — ST 2084", f_monob, FG),
                 ("L = 10000 * ((max(N^(1/m2) - c1, 0))", f_mono, FG),
                 ("        / (c2 - c3 * N^(1/m2)))^(1/m1)", f_mono, FG),
                 ("m1 = 0.1593017578125", f_mono, MUT),
                 ("m2 = 78.84375", f_mono, MUT),
                 ("c1 = 0.8359375", f_mono, MUT),
                 ("c2 = 18.8515625", f_mono, MUT),
                 ("c3 = 18.6875", f_mono, MUT)]
        yy = box[1] + 18
        for txt, fnt, col in lines:
            text_a(im, (box[0] + 18, yy), txt, fnt, col, fa)
            yy += 32 if fnt is f_monob else 26
        if t >= A[3]:
            text_a(im, (box[0] + 18, box[3] - 76), "Forwards: code -> nits", f_sm, CYAN,
                   ease((t - A[3]) / 0.6))
            text_a(im, (box[0] + 18, box[3] - 44), "Backwards: nits -> code (encode)",
                   f_sm, GOLD, ease((t - A[3]) / 0.6))
    # highlight headroom shading (sentence 8 region, drawn under curve)
    if t >= A[7]:
        ha = ease((t - A[7]) / 0.8)
        x0 = X(0.75)
        shade = Image.new("RGBA", (int(X(1.0) - x0), int(py - (py - ph))), (255, 214, 90, 0))
        shade.putalpha(shade.split()[3].point(lambda v: int(26 * ha)))
        im.alpha_composite(shade, (int(x0), py - ph))
        dr = ImageDraw.Draw(im)
        text_a(im, ((x0 + X(1.0)) / 2, py - 24), "Highlight Headroom", f_sm,
               GOLD, ha, anchor="mm")
    # PQ curve draws itself (sentences 3-5)
    if t >= A[2]:
        du = clamp((t - A[2]) / max(0.1, (A[5] - A[2]) * 0.95))
        n = max(2, int(97 * ease_out(du)))
        pts = [(X(i / 96), Y(pq_eotf(i / 96))) for i in range(n)]
        if len(pts) > 1: dr.line(pts, fill=CYAN, width=4)
        if t >= A[4]:
            text_a(im, (px + 8, Y(30)), "Steep where the eye is sensitive", f_sm, FG,
                   ease((t - A[4]) / 0.7))
    # markers (sentences 6, 7, 8)
    marks = [(5, 0.50, "code 0.50", f"≈ {fmt_nits(pq_eotf(0.50))} nits"),
             (6, 0.75, "code 0.75", "≈ 1,000 nits"),
             (7, 1.00, "code 1.00", "10,000 nits")]
    for si, c, clab, llab in marks:
        if t >= A[si]:
            ma = ease((t - A[si]) / 0.5)
            x, y = X(c), Y(pq_eotf(c))
            pulse = 6 + 2 * math.sin(t * 4)
            dr.ellipse([x - pulse, y - pulse, x + pulse, y + pulse], outline=FG, width=3)
            dr.ellipse([x - 4, y - 4, x + 4, y + 4], fill=FG)
            dr.line([x, y, x, py], fill=mix(BG, MUT, ma), width=1)
            dr.line([px, y, x, y], fill=mix(BG, MUT, ma), width=1)
            if c >= 1.0:
                text_a(im, (x - 14 - tw(f_sm, clab), y - 34), clab, f_sm, FG, ma)
                text_a(im, (x - 14 - tw(f_lab, llab), y - 6), llab, f_lab, GOLD, ma)
            else:
                lx = min(x + 14, px + pw - 150)
                text_a(im, (lx, y - 34), clab, f_sm, FG, ma)
                text_a(im, (lx, y - 6), llab, f_lab, GOLD, ma)
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.8))
        text_a(im, (W / 2, 668), "Every code value is an address on that scale",
               f_lab, FG, ease((t - A[8]) / 0.8), anchor="mm")
    return im


# ==================================================================
# BEAT 4 — A delivery encoding, applied by hand (over plate-suite;
# the suite monitor shows plate-window)
# ==================================================================
# The composited display panel over the suite plate's monitor.
# The suite plate's camera pans (its monitor drifts ~x 300–820
# across the plate's 10 s), so the window plate is shown on a
# fixed bezel panel sized to cover the monitor at every point of
# the pan: panel (280,120)-(830,414), picture (290,130)-(820,404).
MON = (290, 130, 820, 404)
MON_PANEL = (280, 120, 830, 414)


def _monitor_window(t, shrink):
    """plate-window fitted into the suite's display panel. As
    `shrink` rises, the window image is tone-mapped down from the
    4,000-nit master toward the display's own peak — a re-grade
    of the plate's own pixels (highlights roll off, the whole
    image settles to the lower peak)."""
    src = _plate("plate-window.mp4", tail_from=0.0).frame(_pingpong(t, 0.5))
    mw, mh = MON[2] - MON[0], MON[3] - MON[1]
    arr = np.asarray(src.convert("RGB")).astype(np.float32) / 255.0
    if shrink > 0:
        arr = np.clip(arr ** (1.0 + 0.9 * shrink) * (1.0 - 0.30 * shrink),
                      0.0, 1.0)
    img = Image.fromarray((arr * 255).astype(np.uint8), "RGB")
    img = img.resize((mw, int(mw * 720 / 1280))).crop((0, 6, mw, 6 + mh)) \
        if int(mw * 720 / 1280) >= mh else \
        img.resize((int(mh * 1280 / 720), mh)).crop(((int(mh * 1280 / 720) - mw) // 2, 0,
                                                     (int(mh * 1280 / 720) - mw) // 2 + mw, mh))
    return img.convert("RGBA")


def beat4(t):
    A = anchors(4)
    D = seg_dur(4)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)

    # ---- mastering badges + display tone map (sentences 1-4) ----
    if t < A[4]:
        im = plate_pingpong("plate-suite.mp4", t)
        # the tone-map animation state (master -> display peak)
        shrink = 0.0
        if t >= A[2]:
            shrink = clamp((t - A[2] - 0.6) / max(0.1, (A[3] - A[2]) * 0.8)) \
                if t > A[2] + 0.6 else 0.0
        _paste_top_band(im, ease(t / 0.8))
        # feathered field behind the ruler zone (over the desk and
        # console, below the monitor)
        _zone_backing(im, (100, 352, 1180, 596), 110)
        dr = ImageDraw.Draw(im)
        # the display panel over the suite monitor, showing
        # plate-window (its tone-map grade rides `shrink`)
        dr.rounded_rectangle(MON_PANEL, 10, fill=(8, 8, 10),
                             outline=EDGE, width=2)
        im.alpha_composite(_monitor_window(t, ease(shrink)), (MON[0], MON[1]))
        dr = ImageDraw.Draw(im)
        # mastering badges pinned over the suite's dark right wall
        badges = [("1,000 nits", 150), ("4,000 nits", 230), ("10,000 nits", 310)]
        for i, (lab, by) in enumerate(badges):
            st = A[1] + i * max(0.1, (A[2] - A[1])) / 3.0
            if t >= st:
                ba = ease((t - st) / 0.5)
                dr.rounded_rectangle([830, by, 1180, by + 56], 10,
                                     fill=mix(BG, PANEL, ba), outline=mix(BG, GOLD, ba), width=2)
                txt = f"Master: {lab}"
                text_a(im, (1005, by + 28), txt,
                       _fit_font(FB, 26, txt, 350 - 24), FG, ba, anchor="mm")
        # beat-start headline: gated until the header pill is gone (M1)
        text_a(im, (110, 84), "The peak of a master is a real number", f_big, FG,
               hdr_gate(t))
        # tone map: 4,000-nit master bar -> display peak over one ruler
        if t >= A[2]:
            ta = ease((t - A[2]) / 0.8)
            rx0, rx1, ry = 130, 1150, 500
            dr.line([rx0, ry, rx1, ry], fill=FG, width=3)
            for c in (0.0, 0.25, 0.5, 0.75, 1.0):
                x = rx0 + (rx1 - rx0) * c
                dr.line([x, ry - 10, x, ry + 10], fill=FG, width=2)
                text_a(im, (x, ry + 18), f"{fmt_nits(pq_eotf(c))}", f_tick, MUT, ta, anchor="mm")
            text_a(im, (rx0, ry + 48), "The same ruler, read by both sides", f_sm, MUT, ta)
            # master bar (to the 4,000-nit code) and display bar (800 nits)
            mc = pq_encode(4000.0); dc = pq_encode(800.0)
            mx = rx0 + (rx1 - rx0) * mc
            dr.rectangle([rx0, ry - 64, mx, ry - 40], fill=mix(BG, GOLD, ta))
            text_a(im, (rx0, ry - 96), "Master — 4,000 nits", f_sm, FG, ta)
            dx = rx0 + (rx1 - rx0) * dc
            cur = mx + (dx - mx) * ease(shrink)
            dr.rectangle([rx0, ry - 30, cur, ry - 8], fill=mix(BG, CYAN, ta))
            if shrink > 0.05:
                text_a(im, (rx0, ry - 132), "Display tone maps it down to its own peak — 800 nits",
                       f_sm, FG, ta * ease(shrink))
        if t >= A[3]:
            text_a(im, (W / 2, 648), "And one last, practical fact…", f_lab, MUT,
                   ease((t - A[3]) / 0.7), anchor="mm")
        return im

    # ---- format list + pipeline, over the suite darkened with the
    # feathered backing (suite_base idiom) ----
    im = panel_base("plate-suite.mp4", t, D)
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "No hardware encodes PQ for you", f_big, FG,
           ease((t - A[4]) / 0.7))
    rows = [("RGBA16F — texture format", True), ("RGB10A2 — texture format", True),
            ("BC6H — texture format", True), ("PQ — texture format", False),
            ("PQ — sampler", False)]
    ly = 150
    for i, (lab, ok) in enumerate(rows):
        y = ly + i * 62
        if ok:
            panel_box(dr, (110, y, 620, y + 48))
            text_a(im, (130, y + 12), lab, f_sm, FG)
            text_a(im, (560, y + 12), "exists", f_sm, GREEN)
        else:
            dr.rounded_rectangle([110, y, 620, y + 48], 14, outline=(70, 70, 78), width=2)
            text_a(im, (130, y + 12), lab, f_sm, (120, 120, 126))
            if t >= A[5]:
                sa = ease((t - A[5]) / 0.5)
                text_a(im, (640, y + 12), "Does not exist", f_lab, RED, sa)
    # ---- pipeline (sentences 7-9) ----
    if t >= A[6]:
        pa = ease((t - A[6]) / 0.8)
        blocks = [("Linear Render", 110, CYAN), ("Tone Map", 400, CYAN),
                  ("PQ encode", 690, GOLD), ("Finished Frame", 1010, GREEN)]
        py = 520
        for i, (lab, bx, col) in enumerate(blocks):
            panel_box(dr, (bx, py, bx + 240, py + 84))
            text_a(im, (bx + 120, py + 16), lab, f_sm, FG, pa, anchor="mm")
            if lab == "PQ encode":
                text_a(im, (bx + 120, py + 46), "By hand — in the shader", f_tick,
                       GOLD, pa, anchor="mm")
            if i < 3:
                arrow(dr, (bx + 244, py + 42), (blocks[i + 1][1] - 6, py + 42), MUT, 3)
        # a pulse travels the pipeline
        span = (t - A[6]) % 3.0 / 3.0
        px_ = 110 + span * (1250 - 110)
        dr.ellipse([px_ - 6, py + 36, px_ + 6, py + 48], fill=FG)
        if t >= A[7]:
            # swapchain tag clipped onto the finished frame
            ta = ease((t - A[7]) / 0.6)
            dr.rounded_rectangle([856, py - 58, 1258, py - 14], 8,
                                 fill=mix(BG, (30, 30, 40), ta), outline=mix(BG, CYAN, ta), width=2)
            text_a(im, (1057, py - 36), "VK_COLOR_SPACE_HDR10_ST2084_EXT",
                   F(FR, 16), FG, ta, anchor="mm")
            text_a(im, (880, py - 88), "The swapchain only labels the result", f_sm,
                   MUT, ta)
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.8))
        text_a(im, (W / 2, 668), "A delivery encoding — spent at the boundary, and nowhere else",
               f_lab, FG, ease((t - A[8]) / 0.8), anchor="mm")
    return im

if __name__ == "__main__":
    assert abs(pq_eotf(0.5) - 92.6) < 2.0, pq_eotf(0.5)
    assert abs(pq_eotf(0.75) - 985) < 25.0, pq_eotf(0.75)
    assert abs(pq_eotf(1.0) - 10000) < 1.0, pq_eotf(1.0)
    assert abs(pq_encode(4000.0) - 0.92) < 0.02, pq_encode(4000.0)
    print("PQ anchors OK:", round(pq_eotf(0.5), 1), round(pq_eotf(0.75), 1),
          round(pq_eotf(1.0), 1))
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
