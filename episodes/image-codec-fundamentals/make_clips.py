"""Animated clips for the Image Codec Fundamentals episode (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of the
same day (Ep45, opening the Image Codecs section). Four beats
rendered at FULL segment length (no looping in the build), 30 fps
true unique frames, timed from the ASR sentence anchors in
timings.json. Cinematic plates carry the scene beats per the
owner's Dec 14, 2026 cinematic-first ruling; programmatic
overlays carry the information; the codec flow, the lossy /
lossless lanes, the redundancy pictures and the four-step recipe
are genuinely diagrammatic and stay drawn:

  Beat 1 - the gallery-print plate under the opening (a picture
  is numbers), then the drawn encoder / decoder flow, the Codec
  chip, and the two promise cards that set up beat 2.
  Beat 2 - drawn: the lossless lane (numbers back bit for bit)
  against the lossy lane (close numbers, generation loss on
  re-encode), closing on the quality dial.
  Beat 3 - the sky plate (smooth picture vs random noise), the
  spatial-redundancy gradient strip, the statistical frequency
  bars, and the perception bars (brightness over fine color).
  Beat 4 - the shared recipe as four drawn step panels over the
  dimmed stage plate: split, transform, quantize (the lossy
  step), entropy-code (lossless), then the roadmap chips.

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
TAIL_PAD = {1: 0.36, 2: 0.40, 3: 0.30}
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


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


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
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(FB, 30, title, max_w), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title,
               _fit_font(FB, 32, title, max_w), title_col, alpha, anchor="mm")




# ==================================================================
# BEAT 1 — What a Codec Is
# ==================================================================
_PIXVALS = [(214, 96, 41), (208, 101, 47), (219, 92, 38), (201, 105, 52),
            (226, 88, 35), (198, 110, 57), (231, 84, 33), (205, 99, 44),
            (216, 94, 40), (210, 98, 43), (222, 90, 37), (203, 103, 49)]

def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        pr = _plate("plate-printwall.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "An image, stored plainly, is just numbers",
               f_big, FG, hdr_gate(t))
        # pixel grid with R/G/B values, lower-left
        gx, gy, cw, chh = 110, 452, 118, 52
        for i, (r, g, b) in enumerate(_PIXVALS):
            x, y = gx + (i % 4) * cw, gy + (i // 4) * chh
            a = ease((t - 0.4 - i * 0.12) / 0.5)
            if a <= 0:
                continue
            dr.rectangle([x, y, x + cw - 8, y + chh - 8],
                         fill=mix(BG, (r, g, b), a * 0.85),
                         outline=mix(BG, EDGE, a), width=1)
            text_a(im, (x + (cw - 8) / 2, y + (chh - 8) / 2),
                   f"{r} {g} {b}", F(FR, 16), FG, a, anchor="mm")
        if t >= A[1]:
            text_a(im, (110, 640), "A value for every pixel — red, green and blue, row after row",
                   f_lab, FG, ease((t - A[1]) / 0.6))
        return im
    if t < A[3]:
        # ---- the encoder / decoder flow (drawn) ----
        text_a(im, (110, 84), "A codec is a pair of programs", f_big, FG,
               ease((t - A[2]) / 0.6))
        boxes = [(90, 300, 350, 420, "Plain numbers", "Every pixel, in full"),
                 (490, 300, 750, 420, "Encoder", "Rewrites them smaller"),
                 (890, 300, 1150, 420, "Small form", "The same rules, kept")]
        for x0, y0, x1, y1, name, sub in boxes:
            panel_box(dr, [x0, y0, x1, y1])
            text_a(im, ((x0 + x1) / 2, y0 + 42), name, f_lab, FG, 1.0, anchor="mm")
            text_a(im, ((x0 + x1) / 2, y0 + 78), sub, f_sm, MUT, 1.0, anchor="mm")
        arrow(dr, (358, 348), (482, 348), fill=GOLD, width=5, head=14)
        arrow(dr, (758, 348), (882, 348), fill=GOLD, width=5, head=14)
        if t >= A[3]:
            a = ease((t - A[3]) / 0.6)
            arrow(dr, (1020, 452), (620, 452), fill=mix(BG, CYAN, a), width=5, head=14)
            text_a(im, (820, 492), "Decoder — the same rules, backwards",
                   f_lab, CYAN, a, anchor="mm")
            text_a(im, (820, 528), "Rebuilds a picture from the small form",
                   f_sm, MUT, a, anchor="mm")
        return im
    if t < A[7]:
        _chip(im, dr, (390, 240, 890, 360), "Codec",
              "Coder + decoder, in one word", ease((t - A[3]) / 0.6),
              title_col=FG)
        if t >= A[4]:
            _paste_band(im, ease((t - A[4]) / 0.6))
            _band_fit(im, 610, "The rules matter more than either program",
                      ease((t - A[4]) / 0.6))
        if t >= A[6]:
            text_a(im, (W / 2, 160), "Follow the same rules, and the small form becomes a format",
                   f_lab, GOLD, ease((t - A[6]) / 0.6), anchor="mm")
        return im
    # ---- the two promises ----
    text_a(im, (110, 84), "The bargain comes in two very different kinds",
           f_big, FG, ease((t - A[7]) / 0.6))
    _chip(im, dr, (110, 250, 610, 400), "Lossless",
          "Every number back, exactly as it went in",
          ease((t - A[7]) / 0.6), title_col=CYAN)
    if t >= A[8]:
        _chip(im, dr, (670, 250, 1170, 400), "Lossy",
              "A picture back that looks the same",
              ease((t - A[8]) / 0.6), title_col=GOLD)
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 610, "Those are not the same promise at all",
                  ease((t - A[9]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — Lossy and Lossless
# ==================================================================
def _numrow(dr, im, x, y, vals, col, a=1.0):
    for i, v in enumerate(vals):
        text_a(im, (x + i * 62, y), str(v), F(FB, 24), col, a, anchor="mm")

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[9]:
        # ---- lossless lane ----
        text_a(im, (110, 84), "A lossless codec loses nothing", f_big, FG,
               hdr_gate(t))
        panel_box(dr, [90, 150, 1190, 320])
        text_a(im, (130, 182), "Lossless", f_lab, CYAN, 1.0)
        _numrow(dr, im, 190, 262, [214, 96, 41, 208], FG)
        arrow(dr, (470, 262), (640, 262), fill=CYAN, width=4, head=12)
        text_a(im, (555, 226), "Codec", f_sm, MUT, 1.0, anchor="mm")
        _numrow(dr, im, 720, 262, [214, 96, 41, 208], FG)
        if t >= A[1]:
            _chip(im, dr, (880, 168, 1150, 240), "Bit for bit", None,
                  ease((t - A[1]) / 0.6), title_col=CYAN)
        # ---- lossy lane ----
        if t >= A[3]:
            a = ease((t - A[3]) / 0.6)
            panel_box(dr, [90, 360, 1190, 560],
                      fill=mix(BG, PANEL, a), edge=mix(BG, EDGE, a))
            text_a(im, (130, 392), "Lossy", f_lab, GOLD, a)
            _numrow(dr, im, 190, 472, [214, 96, 41, 208], FG, a)
            arrow(dr, (470, 472), (640, 472), fill=mix(BG, GOLD, a),
                  width=4, head=12)
            text_a(im, (555, 436), "Codec", f_sm, MUT, a, anchor="mm")
            _numrow(dr, im, 720, 472, [212, 98, 40, 205], FG, a)
            text_a(im, (745, 512), "close — not equal", f_sm,
                   mix(BG, RED, a), a)
        if t >= A[5]:
            # generation loss: three grids, blockier each time
            for gi, cell in enumerate((14, 22, 34)):
                x0 = 130 + gi * 190
                y0 = 596
                for yy in range(3):
                    for xx in range(5):
                        base = (214 - gi * 26 - (xx * 7 + yy * 11) % 23,
                                96 + gi * 14, 41 + gi * 9)
                        dr.rectangle([x0 + xx * cell, y0 + yy * cell,
                                      x0 + (xx + 1) * cell - 2,
                                      y0 + (yy + 1) * cell - 2],
                                     fill=mix(BG, base, 0.9))
                text_a(im, (x0 + 34, y0 + 118), f"Encode {gi + 1}", f_sm,
                       MUT, 1.0, anchor="mm")
            # M5/M2: the generation-loss caption owns the empty zone
            # right of the grids alone (was centred at (760, 640) ON
            # the third encode grid it annotates).
            text_a(im, (955, 622), "Encode the decoded picture again",
                   f_lab, FG, ease((t - A[5]) / 0.6), anchor="mm")
            text_a(im, (955, 662), "— lose a little more",
                   f_lab, FG, ease((t - A[5]) / 0.6), anchor="mm")
        return im
    if t < A[10]:
        text_a(im, (W / 2, 240), "A lossless coder can only remove waste",
               f_big, CYAN, ease((t - A[7]) / 0.6),
               anchor="mm")
        if t >= A[9]:
            text_a(im, (W / 2, 330), "A lossy coder can also remove information",
                   f_big, GOLD, ease((t - A[8]) / 0.6), anchor="mm")
            text_a(im, (W / 2, 420),
                   "And information is most of what a photograph is made of",
                   f_lab, FG, ease((t - A[8] - 0.4) / 0.6), anchor="mm")
        return im
    # ---- the quality dial ----
    text_a(im, (110, 84), "Every codec sits somewhere on that line", f_big,
           FG, ease((t - A[10]) / 0.6))
    y = 360
    dr.line([180, y, 1100, y], fill=MUT, width=4)
    for frac, lab in [(0.0, "Quality down"), (1.0, "Quality up")]:
        x = 180 + frac * 920
        dr.line([x, y - 14, x, y + 14], fill=FG, width=3)
        text_a(im, (x, y + 44), lab, f_sm, MUT, 1.0, anchor="mm")
    text_a(im, (180, y - 44), "Pay less — damage steps into view", f_sm, RED,
           1.0, anchor="lm")
    text_a(im, (1100, y - 44), "Keep more — pay more bytes", f_sm, CYAN,
           1.0, anchor="rm")
    w_down = word_start(2, 10, 9)    # second "turn" in the merged sentence
    w_band = word_start(2, 10, 21)   # "every codec sits somewhere..."
    if t < w_down:
        kx = 180 + 920 * (0.72 + 0.1 * math.sin(t * 0.7))
        phase = "Turn the quality up — keep more, pay more bytes"
    else:
        kx = 180 + 920 * (0.30 + 0.08 * math.sin(t * 0.7))
        phase = "Turn it down — pay less"
    dr.ellipse([kx - 16, y - 16, kx + 16, y + 16], fill=GOLD, outline=FG,
               width=2)
    if t >= w_band:
        _paste_band(im, ease((t - w_band) / 0.6))
        _band_fit(im, 610, "At some point, the damage steps into view",
                  ease((t - w_band) / 0.6))
    return im


# ==================================================================
# BEAT 3 — Why Compression Works at All
# ==================================================================
_RNG = np.random.default_rng(70)

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        pr = _plate("plate-sky.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Compression works because a picture is not random",
               f_big, FG, hdr_gate(t))
        # random patch (left) vs smooth patch (right)
        cell = 26
        noise = _RNG.integers(0, 255, (6, 8, 3)).astype(np.uint8)
        nimg = Image.fromarray(noise, "RGB").resize((8 * cell, 6 * cell),
                                                   Image.NEAREST)
        im.paste(nimg.convert("RGBA"), (120, 430))
        dr.rectangle([120, 430, 120 + 8 * cell, 430 + 6 * cell],
                     outline=EDGE, width=2)
        text_a(im, (120 + 4 * cell, 610), "Random — every pixel a fresh roll",
               f_sm, FG, 1.0, anchor="mm")
        gx0 = 760
        for yy in range(6):
            for xx in range(8):
                v = 150 + int(38 * math.sin((xx + yy) / 4.0))
                dr.rectangle([gx0 + xx * cell, 430 + yy * cell,
                              gx0 + (xx + 1) * cell, 430 + (yy + 1) * cell],
                             fill=(v, int(v * 0.72), int(v * 0.45)))
        text_a(im, (gx0 + 4 * cell, 610), "A real picture — sameness everywhere",
               f_sm, FG, 1.0, anchor="mm")
        return im
    if t < A[4]:
        text_a(im, (110, 84), "Neighboring pixels are usually close in value",
               f_big, FG, ease((t - A[2]) / 0.6))
        vals = [182, 184, 183, 185, 187, 186, 188, 240, 244, 241]
        x0, y0 = 130, 300
        for i, v in enumerate(vals):
            x = x0 + i * 102
            col = (v, int(v * 0.72), int(v * 0.45)) if v < 200 else RED
            dr.rectangle([x, y0 - (v - 150) * 1.6, x + 84, y0 + 60],
                         fill=col)
            text_a(im, (x + 42, y0 + 92), str(v), f_lab, FG, 1.0,
                   anchor="mm")
        text_a(im, (x0 + 9 * 102 + 42, y0 + 92), "", f_lab, FG, 1.0)
        text_a(im, (W / 2, 520), "Skies, walls and skin change slowly — sharp edges are the exception",
               f_lab, MUT, ease((t - A[2] - 0.5) / 0.6), anchor="mm")
        w_sp = word_start(3, 3, 2)   # "spatial"
        if t >= w_sp:
            _chip(im, dr, (830, 120, 1180, 208), "Spatial redundancy",
                  "The sameness inside one picture",
                  ease((t - w_sp) / 0.6))
        return im
    if t < A[6]:
        text_a(im, (110, 84), "Some values turn up far more often than others",
               f_big, FG, ease((t - A[4]) / 0.6))
        freq = [(182, 46), (184, 38), (96, 22), (41, 15), (240, 8), (17, 4)]
        x0, base = 170, 540
        for i, (v, n) in enumerate(freq):
            x = x0 + i * 160
            hgt = n * 6.2
            dr.rectangle([x, base - hgt, x + 96, base], fill=CYAN)
            text_a(im, (x + 48, base + 30), str(v), f_lab, FG, 1.0,
                   anchor="mm")
            tag = "short code" if n >= 22 else "full price"
            text_a(im, (x + 48, base - hgt - 26), tag, f_sm,
                   GOLD if n >= 22 else MUT, 1.0, anchor="mm")
        w_st = word_start(3, 4, 2)   # "statistical"
        if t >= w_st:
            _chip(im, dr, (800, 132, 1180, 220), "Statistical redundancy",
                  "Common values earn shorter codes",
                  ease((t - w_st) / 0.6))
        if t >= A[5]:
            _paste_band(im, ease((t - A[5]) / 0.6))
            _band_fit(im, 640, "Lossless compression lives entirely on those two kinds of waste",
                      ease((t - A[5]) / 0.6))
        return im
    # ---- perception: the third lever ----
    text_a(im, (110, 84), "Lossy adds a third lever: perception", f_big, FG,
           ease((t - A[6]) / 0.6))
    rows = [("Brightness", 0.95, CYAN), ("Fine color detail", 0.34, MUT),
            ("Broad shapes", 0.88, CYAN), ("Fine texture", 0.40, MUT)]
    for i, (lab, frac, col) in enumerate(rows):
        y = 210 + i * 96
        text_a(im, (130, y + 18), lab, f_lab, FG, 1.0, anchor="lm")
        dr.rectangle([430, y, 430 + 620 * frac, y + 34], fill=col)
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "Spend bits where the eye is strict — save where it is forgiving",
                  ease((t - A[8]) / 0.6))
    if t >= A[9]:
        # M4 minimum-gap stagger: gold line was centred at y=130, its
        # glyph band striking through the headline above (top 84,
        # size 32); y=168 clears the headline band and the bars at 210.
        text_a(im, (W / 2, 168), "Compression is not magic", f_big, GOLD,
               ease((t - A[9]) / 0.6), anchor="mm")
    w_fin = word_start(3, 9, 4)   # "a careful account..." in the tightened closer
    if t >= w_fin:
        text_a(im, (W / 2, 668), "What a picture repeats — and what a viewer will miss",
               f_lab, FG, ease((t - w_fin) / 0.6), anchor="mm")
    return im


# ==================================================================
# BEAT 4 — The Shared Recipe
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    pr = _plate("plate-stage.mp4", tail_from=0.0)
    base = pr.frame(_pingpong(t, 0.45)).convert("RGB")
    dark = ImageEnhance.Brightness(base).enhance(0.34)
    im.paste(dark.convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Most lossy codecs follow one shared recipe",
           f_big, FG, hdr_gate(t))
    panels = [(70, 200, 350, 470), (360, 200, 640, 470),
              (650, 200, 930, 470), (940, 200, 1220, 470)]
    steps = [(1, "Split into blocks", A[1]), (2, "Transform", A[2]),
             (3, "Quantize", A[4]), (4, "Entropy-code", A[6])]
    for (num, name, at), (x0, y0, x1, y1) in zip(steps, panels):
        if t < at:
            continue
        a = ease((t - at) / 0.6)
        panel_box(dr, [x0, y0, x1, y1], fill=mix(BG, PANEL, a),
                  edge=mix(BG, EDGE, a))
        text_a(im, ((x0 + x1) / 2, y0 + 34), f"{num} · {name}",
               _fit_font(FB, 26, f"{num} · {name}", (x1 - x0) - 24),
               GOLD, a, anchor="mm")
    # panel 1: block grid over a photo patch
    if t >= A[1]:
        gx, gy, cell = 110, 268, 25
        for yy in range(6):
            for xx in range(8):
                v = 140 + int(50 * math.sin((xx * 1.3 + yy) / 3.0))
                dr.rectangle([gx + xx * cell, gy + yy * cell,
                              gx + (xx + 1) * cell, gy + (yy + 1) * cell],
                             fill=(v, int(v * 0.7), int(v * 0.42)),
                             outline=(30, 30, 36), width=1)
        text_a(im, (210, 442), "One block at a time", f_sm, MUT, 1.0,
               anchor="mm")
    # panel 2: coefficient bars — a few large, the rest near zero
    if t >= A[2]:
        coeffs = [0.95, 0.55, 0.30, 0.16, 0.09, 0.05, 0.03, 0.02]
        for i, c in enumerate(coeffs):
            x = 396 + i * 28
            dr.rectangle([x, 420 - 130 * c, x + 18, 420], fill=CYAN)
        text_a(im, (500, 442), "Energy in a handful", f_sm, MUT, 1.0,
               anchor="mm")
    # panel 3: quantization snaps values to steps; most become zero
    if t >= A[4]:
        for i, c in enumerate([0.9, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]):
            x = 686 + i * 28
            if c > 0:
                dr.rectangle([x, 420 - 130 * c, x + 18, 420], fill=GOLD)
            else:
                text_a(im, (x + 9, 428), "0", F(FR, 15), MUT, 1.0,
                       anchor="mm")
        text_a(im, (790, 442), "Divide and round", f_sm, MUT, 1.0,
               anchor="mm")
    if t >= A[5]:
        _chip(im, dr, (650, 486, 930, 556), "Quantize — the lossy step",
              None, ease((t - A[5]) / 0.6), title_col=RED)
    # panel 4: entropy coding — short codes for common values
    if t >= A[6]:
        rows = [("0", "1"), ("0", "1"), ("12", "011"), ("0", "1"),
                ("-3", "00101"), ("0", "1")]
        for i, (v, code) in enumerate(rows):
            y = 262 + i * 30
            text_a(im, (990, y), v, F(FB, 19), FG, 1.0, anchor="lm")
            text_a(im, (1060, y), code, F(FR, 19),
                   GOLD if len(code) <= 3 else MUT, 1.0, anchor="lm")
        text_a(im, (1080, 452), "Common: short · Rare: long",
               _fit_font(FR, 21, "Common: short · Rare: long", 260), MUT,
               1.0, anchor="mm")
    if t >= A[7]:
        _chip(im, dr, (930, 486, 1210, 556), "Entropy coding — lossless",
              None, ease((t - A[7]) / 0.6), title_col=CYAN)
    if t >= A[8]:
        chips = [("Still pictures", 110), ("GPU textures", 470),
                 ("Video", 830)]
        for name, x in chips:
            _chip(im, dr, (x, 580, x + 330, 652), name, None,
                  ease((t - A[8]) / 0.6), title_col=FG)
        text_a(im, (W / 2, 152), "Hold on to that recipe", f_lab, GOLD,
               ease((t - A[7]) / 0.6), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
