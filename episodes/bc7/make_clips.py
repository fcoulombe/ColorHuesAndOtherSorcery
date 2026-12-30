"""Animated clips for the BC7 episode (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
the same day (Ep48, Image Codecs section; substance follows
Microsoft Learn's BC7 documentation and Wikipedia's "S3
Texture Compression", per the draft's facts). Four beats
rendered at FULL segment length (no looping in the build),
30 fps true unique frames, timed from the ASR sentence
anchors in timings.json. Cinematic plates carry the scene
beats per the owner's Dec 14, 2026 cinematic-first ruling;
programmatic overlays carry the information; the mode
budgets, partitions and alpha treatments are genuinely
diagrammatic and stay drawn:

  Beat 1 - the macro texture plate under the opening; the
  rate bars (BC1 4, BC7 8, uncompressed 32 bits per texel);
  the bit-accuracy chip on its spoken words.
  Beat 2 - drawn: one 128-bit bar split three ways (the mode
  is a budget), the endpoint precision ladder with the shared
  P-bit, and the index-step gradient strips (4 / 8 / 16).
  Beat 3 - drawn: the roof-and-wall block, muddy under one
  gradient, crisp split into subsets; the partition tables
  (16 patterns in one mode, 64 in most others); the
  three-way trade cards.
  Beat 4 - drawn: alpha's three treatments, with the
  rotation swap; the BPTC family card (BC7 for the finished
  picture, BC6H for light itself); the macro plate returns
  for the video handoff.

PIL + numpy + stdlib only (the Mac build must run this). Plates
are read through the PlateReader below and ping-ponged so there
is no loop join.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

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
TAIL_PAD = {1: 0.32, 2: 0.19, 3: 0.47}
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


# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate(). (M1, Dec 27, 2026
# text-fix patterns; applied at the Dec 29, 2026 trim rebuild.)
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
# BEAT 1 — The Expensive End
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        pr = _plate("plate-macro.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "BC7 — the fixed block stops apologizing",
               f_big, FG, hdr_gate(t))
        if t >= A[1]:
            w_bptc = word_start(1, 1, 14)  # "BPTC" (new sentence 2 layout)
            if t >= w_bptc:
                _chip(im, dr, (830, 120, 1180, 208), "BPTC",
                      "BC7's name in OpenGL and Vulkan",
                      ease((t - w_bptc) / 0.6))
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "DirectX 11, 2009 — a full 128 bits on a 4 × 4 tile: 8 bits per texel",
                      ease((t - A[1]) / 0.6))
        return im
    if t < A[5]:
        # ---- rate bars ----
        text_a(im, (110, 84), "Double the rate of BC1 — a quarter of the uncompressed texture",
               f_big, FG, ease((t - A[2]) / 0.6))
        bars = [("BC1", 4, MUT), ("BC7", 8, GOLD), ("Uncompressed", 32, CYAN)]
        for i, (lab, bpt, col) in enumerate(bars):
            y = 220 + i * 120
            text_a(im, (130, y + 22), lab, f_lab, FG, 1.0, anchor="lm")
            # bar scale 22 -> 18 px/bit (Dec 29, 2026 fix): at 22 the
            # Uncompressed row's "32 bits per texel" label ran off the
            # right frame edge; at 18 it ends at x=1006 and the label
            # fits inside the frame.
            dr.rectangle([430, y, 430 + bpt * 18, y + 40], fill=col)
            text_a(im, (430 + bpt * 18 + 20, y + 22), f"{bpt} bits per texel",
                   f_lab, FG, 1.0, anchor="lm")
        if t >= A[4]:
            text_a(im, (W / 2, 620), "The older formats chased the smallest texture — BC7 chases the cleanest rebuild",
                   f_lab, GOLD, ease((t - A[4]) / 0.6), anchor="mm")
        return im
    if t < A[6]:
        # new layout: sentence 6 (index 5) alone carries the strict
        # specification; the old "clever or lazy" sentence was cut.
        text_a(im, (110, 84), "The specification is strict",
               f_big, FG, ease((t - A[5]) / 0.6))
        w_bit = word_start(1, 5, 19)  # "bit" (new sentence 6 layout)
        if t >= w_bit:
            _chip(im, dr, (390, 260, 890, 380), "Bit accurate",
                  "Exactly the colors the document describes — on every chip",
                  ease((t - w_bit) / 0.6), title_col=CYAN)
        return im
    # ---- the toolbox (new sentence 7, index 6, carries the whole
    # closing thought; sub-elements land on their spoken words) ----
    text_a(im, (110, 84), "What those bits buy is choice", f_big, FG,
           ease((t - A[6]) / 0.6))
    panel_box(dr, [290, 220, 990, 440])
    text_a(im, (640, 280), "One block of BC7", f_lab, MUT, 1.0, anchor="mm")
    w_toolbox = word_start(1, 6, 15)  # "toolbox,"
    text_a(im, (640, 340), "Not one scheme — a small toolbox", f_big, FG,
           ease((t - w_toolbox) / 0.6), anchor="mm")
    w_first = word_start(1, 6, 18)  # "first"
    if t >= w_first:
        _paste_band(im, ease((t - w_first) / 0.6))
        _band_fit(im, 610, "The first tool is the mode", ease((t - w_first) / 0.6))
    return im


# ==================================================================
# BEAT 2 — Eight Modes, Eight Budgets
# ==================================================================
def _bitbar(dr, im, x, y, wdt, parts, labels=None):
    cx = x
    for frac, col in parts:
        dr.rectangle([cx, y, cx + wdt * frac, y + 40], fill=col,
                     outline=(24, 24, 30), width=1)
        cx += wdt * frac

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (110, 84), "Each block opens by declaring its mode",
               f_big, FG, hdr_gate(t))
        # the mode bits: zeros then a one
        bits = "0 0 0 1"
        text_a(im, (W / 2, 240), bits, F(FB, 54), GOLD, ease(t / 0.8),
               anchor="mm")
        text_a(im, (W / 2, 300), "Eight modes, written in the block's first bits",
               f_lab, MUT, 1.0, anchor="mm")
        if t >= A[1]:
            rows = [(0.55, 0.30), (0.38, 0.47), (0.66, 0.19)]
            for i, (ef, ix) in enumerate(rows):
                y = 380 + i * 76
                _bitbar(dr, im, 240, y, 800,
                        [(ef, GOLD), (ix, CYAN), (1 - ef - ix, (70, 70, 80))])
                text_a(im, (1070, y + 22), f"Mode {i * 3}", f_sm, MUT, 1.0,
                       anchor="lm")
            text_a(im, (240, 356), "Endpoints", f_sm, GOLD, 1.0)
            text_a(im, (560, 356), "Indices", f_sm, CYAN, 1.0)
            text_a(im, (880, 356), "Everything else", f_sm, MUT, 1.0)
            text_a(im, (W / 2, 640), "The mode is a budget — different blocks choose differently",
                   f_lab, FG, ease((t - A[1]) / 0.6), anchor="mm")
        return im
    if t < A[3]:
        # ---- endpoint precision ladder ----
        text_a(im, (110, 84), "Endpoints at a precision the older formats never had",
               f_big, FG, ease((t - A[2]) / 0.6))
        for i, n in enumerate((4, 5, 6, 7)):
            x = 150 + i * 200
            for k in range(n):
                dr.rectangle([x + k * 22, 300, x + k * 22 + 16, 340],
                             fill=GOLD)
            text_a(im, (x + n * 11, 372), f"{n} bits per channel", f_sm,
                   FG, 1.0, anchor="mm")
        _chip(im, dr, (800, 420, 1180, 508), "The shared extra bit",
              "One P-bit lifts every component at once",
              ease((t - A[2] - 0.8) / 0.6))
        return im
    if t < A[5]:
        # ---- index steps: 4 / 8 / 16 along the line ----
        text_a(im, (110, 84), "Each texel's index picks a step along the line",
               f_big, FG, ease((t - A[3]) / 0.6))
        ca, cb = (232, 64, 48), (64, 128, 240)
        for r, (ibits, steps) in enumerate([(2, 4), (3, 8), (4, 16)]):
            y = 210 + r * 140
            text_a(im, (130, y + 30), f"{ibits}-bit index", f_lab, FG, 1.0,
                   anchor="lm")
            for i in range(steps):
                u = i / (steps - 1)
                x = 420 + u * 640
                col = tuple(int(round(a + (b - a) * u))
                            for a, b in zip(ca, cb))
                dr.rectangle([x - 16, y, x + 16, y + 56], fill=col)
            text_a(im, (1100, y + 30), f"{steps} steps", f_sm, MUT, 1.0,
                   anchor="lm")
        if t >= A[4]:
            text_a(im, (W / 2, 660), "Wider indices draw a smoother gradient — narrower ones fund the endpoints",
                   f_lab, FG, ease((t - A[4]) / 0.6), anchor="mm")
        return im
    # ---- no single right split (new layout: sentence 6, index 5,
    # merges the old sky and face sentences; the two panels land on
    # their clauses, the face panel on its spoken word "face") ----
    text_a(im, (W / 2, 190), "There is no single right split", f_big, GOLD,
           ease((t - A[5]) / 0.6), anchor="mm")
    if t >= A[5]:
        panel_box(dr, [130, 280, 610, 470])
        text_a(im, (370, 330), "A soft sky", f_lab, CYAN, 1.0, anchor="mm")
        text_a(im, (370, 390), "Wants many steps between two colors",
               f_sm, FG, 1.0, anchor="mm")
    w_face = word_start(2, 5, 10)  # "face" (new sentence 6 layout)
    if t >= w_face:
        panel_box(dr, [670, 280, 1150, 470])
        text_a(im, (910, 330), "A face", f_lab, GOLD, 1.0,
               anchor="mm")
        text_a(im, (910, 390), "Wants the colors themselves precise",
               f_sm, FG, 1.0, anchor="mm")
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "One line describes only one gradient — and real blocks contain edges",
                  ease((t - A[7]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — Split the Block
# ==================================================================
_PARTS = [
    [(0, 0), (1, 0), (0, 1), (1, 1)],
    [(0, 0), (0, 1), (1, 0), (1, 1)],
    [(0, 0), (1, 0), (1, 1), (0, 1)],
    [(0, 0), (0, 1), (1, 1), (1, 0)],
]

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (110, 84), "So BC7 lets a block split", f_big, FG,
               hdr_gate(t))
        # one block: dark roof over bright wall
        gx, gy, cell = 180, 190, 62
        for yy in range(4):
            for xx in range(4):
                roof = yy < 2
                base = (74, 58, 52) if roof else (226, 214, 190)
                dr.rectangle([gx + xx * cell, gy + yy * cell,
                              gx + (xx + 1) * cell - 2,
                              gy + (yy + 1) * cell - 2], fill=base)
        text_a(im, (gx + 2 * cell, gy + 4 * cell + 28),
               "One block: a dark roof, a bright wall", f_sm, MUT, 1.0,
               anchor="mm")
        if t >= A[1]:
            # the split: each subset its own gradient endpoints
            arrow(dr, (gx + 4 * cell + 40, gy + 2 * cell),
                  (gx + 4 * cell + 130, gy + 2 * cell), fill=GOLD,
                  width=5, head=14)
            gx2 = gx + 4 * cell + 190
            for yy in range(4):
                for xx in range(4):
                    roof = yy < 2
                    u = xx / 3
                    if roof:
                        col = (60 + int(30 * u), 46 + int(22 * u),
                               42 + int(18 * u))
                    else:
                        col = (205 + int(35 * u), 190 + int(30 * u),
                               160 + int(30 * u))
                    dr.rectangle([gx2 + xx * cell, gy + yy * cell,
                                  gx2 + (xx + 1) * cell - 2,
                                  gy + (yy + 1) * cell - 2], fill=col)
            dr.line([gx2, gy + 2 * cell, gx2 + 4 * cell, gy + 2 * cell],
                    fill=GOLD, width=3)
            # M4 stagger (Dec 29, 2026 frame audit): the two block
            # captions share a baseline with only ~10 px of air and
            # read as one run-on line; drop this one 30 px so the
            # pair is vertically staggered.
            text_a(im, (gx2 + 2 * cell, gy + 4 * cell + 58),
                   "Split: each side rebuilt from its own endpoints",
                   f_sm, FG, 1.0, anchor="mm")
        if t >= A[2]:
            text_a(im, (W / 2, 600), "No more averaging an edge into one muddy gradient",
                   f_lab, GOLD, ease((t - A[2]) / 0.6), anchor="mm")
        return im
    if t < A[5]:
        # ---- fixed partition tables (new layout: sentences 4-5,
        # indices 3-4; the old "shapes the hardware knows" clause
        # was cut from the narration and from the caption below) ----
        text_a(im, (110, 84), "The split is not drawn freely", f_big, FG,
               ease((t - A[3]) / 0.6))
        for i, shape in enumerate(_PARTS):
            x = 140 + i * 200
            for yy in range(2):
                for xx in range(2):
                    on = (xx, yy) in shape[:2] if i % 2 == 0 else (xx, yy) in shape[2:]
                    dr.rectangle([x + xx * 62, 230 + yy * 62,
                                  x + (xx + 1) * 62 - 3, 230 + (yy + 1) * 62 - 3],
                                 fill=GOLD if on else (90, 90, 100))
            text_a(im, (x + 62, 392), "…", f_lab, MUT, 1.0, anchor="mm")
        _chip(im, dr, (130, 450, 560, 538), "16 patterns",
              "In one mode", ease((t - A[4]) / 0.6))
        _chip(im, dr, (600, 450, 1030, 538), "64 patterns",
              "In most others", ease((t - A[4] - 0.3) / 0.6))
        text_a(im, (W / 2, 610), "The block stores only which pattern, not the pattern itself",
               f_sm, MUT, 1.0, anchor="mm")
        return im
    # ---- partitions cost + the three-way trade (new layout:
    # sentence 6, index 5, opens the scene; sentence 7, index 6,
    # argues the trade in ONE sentence, so the three cards land on
    # their spoken clauses inside it) ----
    if t < A[6]:
        text_a(im, (110, 84), "Partitions cost bits — fewer left for indices",
               f_big, FG, ease((t - A[5]) / 0.6))
    else:
        text_a(im, (110, 84), "The modes argue it three ways",
               f_big, FG, ease((t - A[6]) / 0.6))
    cards = [(word_start(3, 6, 6), "Three subsets", "Modest endpoints", CYAN),
             (word_start(3, 6, 11), "Two subsets", "Richer endpoints", GOLD),
             (word_start(3, 6, 15), "One subset", "Everything on one pair — widest indices",
              GREEN)]
    for i, (at, name, sub, col) in enumerate(cards):
        if t < at:
            continue
        x = 90 + i * 390
        a = ease((t - at) / 0.6)
        panel_box(dr, [x, 220, x + 360, 420], fill=mix(BG, PANEL, a),
                  edge=mix(BG, EDGE, a))
        text_a(im, (x + 180, 290), name, f_lab, col, a, anchor="mm")
        # shrink-to-fit (Dec 29, 2026 fix): the "One subset" sub-line
        # was wider than its 360 px card and spilled past both edges.
        text_a(im, (x + 180, 350), sub, _fit_font(FR, 21, sub, 336), FG, a,
               anchor="mm")
    w_band3 = word_start(3, 6, 20)  # "indices" — the trade sentence's last word
    if t >= w_band3:
        _paste_band(im, ease((t - w_band3) / 0.6))
        _band_fit(im, 610, "How many gradients · How precise · How smooth",
                  ease((t - w_band3) / 0.6))
    if t >= A[7]:
        text_a(im, (110, 640), "What remains is alpha", f_lab, GOLD,
               ease((t - A[7]) / 0.6))
    return im


# ==================================================================
# BEAT 4 — Alpha, and the Family
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[4]:
        text_a(im, (110, 84), "Alpha gets three treatments", f_big, FG,
               hdr_gate(t))
        rows = [(A[1], "Nothing spent", "Alpha decodes as fully opaque — every bit goes to color"),
                (A[2], "Combined", "Alpha interpolated with color, from the same endpoints"),
                (A[3], "Separate", ("Its own scalar channel, with its own endpoints and indices",
                                    "Two rotation bits swap which channel plays that role"))]
        for i, (at, name, sub) in enumerate(rows):
            if t < at:
                continue
            y = 190 + i * 140
            a = ease((t - at) / 0.6)
            panel_box(dr, [110, y, 1170, y + 110], fill=mix(BG, PANEL, a),
                      edge=mix(BG, EDGE, a))
            text_a(im, (150, y + 55), name, f_lab,
                   [CYAN, GOLD, GREEN][i], a, anchor="lm")
            if isinstance(sub, tuple):
                # rewrapped inside the card (Dec 29, 2026 fix): the
                # one-line "Separate" sub ran off the card's right
                # edge mid-sentence; two lines at FR 21 both fit the
                # 430..1146 zone.
                text_a(im, (430, y + 36), sub[0], f_sm, FG, a, anchor="lm")
                text_a(im, (430, y + 74), sub[1], f_sm, FG, a, anchor="lm")
            else:
                text_a(im, (430, y + 55), sub,
                       _fit_font(FR, 21, sub, 716), FG, a, anchor="lm")
        return im
    if t < A[8]:
        # ---- the toolbox recap + the family ----
        text_a(im, (110, 84), "The desktop quality standard for color textures",
               f_big, FG, ease((t - A[4]) / 0.6))
        chips = ["8 modes", "Partitions", "Precise endpoints", "Honest alpha"]
        for i, name in enumerate(chips):
            _chip(im, dr, (110 + i * 280, 170, 360 + i * 280, 238), name,
                  None, ease((t - A[4] - i * 0.15) / 0.6))
        if t >= A[6]:
            panel_box(dr, [130, 330, 620, 540])
            text_a(im, (375, 380), "BC7", F(FB, 34), GOLD, 1.0, anchor="mm")
            text_a(im, (375, 440), "Fixed-point endpoints", f_lab, FG, 1.0,
                   anchor="mm")
            text_a(im, (375, 482), "The finished picture", f_sm, MUT, 1.0,
                   anchor="mm")
            panel_box(dr, [660, 330, 1150, 540])
            text_a(im, (905, 380), "BC6H", F(FB, 34), CYAN, 1.0, anchor="mm")
            text_a(im, (905, 440), "Half-float endpoints", f_lab, FG, 1.0,
                   anchor="mm")
            text_a(im, (905, 482), "Light itself", f_sm, MUT, 1.0,
                   anchor="mm")
            text_a(im, (640, 596), "The BPTC family", f_lab, FG,
                   ease((t - A[6]) / 0.6), anchor="mm")
        if t >= A[7]:
            text_a(im, (W / 2, 660), "BC7 is the counterpart — color as the eye will see it",
                   f_sm, MUT, 1.0, anchor="mm")
        return im
    pr = _plate("plate-macro.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[8]) / 0.8))
    text_a(im, (110, 84), "Everything so far has squeezed a still picture",
           f_big, FG, ease((t - A[8]) / 0.6))
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 610, "Video has one more dimension to squeeze",
                  ease((t - A[9]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
