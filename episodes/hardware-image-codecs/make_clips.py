"""Animated clips for the Hardware Image Codecs episode (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
the same day (Ep47, Image Codecs section). Four beats rendered
at FULL segment length (no looping in the build), 30 fps true
unique frames, timed from the ASR sentence anchors in
timings.json. Cinematic plates carry the scene beats per the
owner's Dec 14, 2026 cinematic-first ruling; programmatic
overlays carry the information; the block diagrams are
genuinely diagrammatic and stay drawn:

  Beat 1 - the GPU macro plate under the file-format contrast,
  then the drawn random-access texture (texels requested in no
  order), and the block decoded at the touch point.
  Beat 2 - drawn: the picture cut into 4x4 blocks, every block
  paid the same fixed bits (flat sky vs detailed face), the
  numbered-row arithmetic of random access.
  Beat 3 - drawn BC1 anatomy: two 5-6-5 endpoints, the line
  between them, a 2-bit code per texel; the alpha doubling in
  BC2/BC3; BC4/BC5 turning the trick sideways.
  Beat 4 - the GPU plate returns; the ASTC footprint ladder
  (same 128 bits, 4x4 to 12x12, 8.00 down to 0.89 bits per
  texel) and the rate dial.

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
TAIL_PAD = {1: 0.34, 2: 0.30, 3: 0.25}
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


# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate(). (M1, Dec 27 patterns)
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w. (M6)"""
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
    # shrink-to-fit: title/sub never wider than the box (M6)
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
# BEAT 1 — A Texture Cannot Wait
# ==================================================================
_REQ = [(3, 1), (11, 4), (6, 2), (14, 0), (2, 5), (9, 3), (5, 5), (12, 1),
        (7, 0), (15, 5), (4, 4), (10, 2), (1, 3), (13, 5), (8, 4), (0, 2)]

def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        pr = _plate("plate-gpu.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Every picture format so far was a file format",
               f_big, FG, hdr_gate(t))
        if t >= A[1]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "The CPU decodes the whole picture first — start to finish, into plain texels",
                      ease((t - A[1]) / 0.6))
        if t >= A[2]:
            text_a(im, (110, 150), "A file is read once, in order", f_lab,
                   GOLD, ease((t - A[2]) / 0.6))
        return im
    if t < A[6]:
        # ---- random access: texels requested in no order ----
        text_a(im, (110, 84), "A texture is not read that way", f_big, FG,
               ease((t - A[3]) / 0.6))
        gx, gy, cell = 240, 170, 50
        for yy in range(6):
            for xx in range(16):
                v = 120 + int(60 * math.sin((xx * 0.9 + yy * 1.7) / 3.0))
                dr.rectangle([gx + xx * cell, gy + yy * cell,
                              gx + (xx + 1) * cell - 2,
                              gy + (yy + 1) * cell - 2],
                             fill=(v, int(v * 0.7), int(v * 0.45)))
        if t >= A[4]:
            span = max(0.1, A[6] - A[4])
            for k, (cx, cy) in enumerate(_REQ):
                at = A[4] + span * k / len(_REQ)
                if t < at:
                    break
                pulse = 0.55 + 0.45 * math.sin((t - at) * 5.0)
                x, y = gx + cx * cell, gy + cy * cell
                dr.rectangle([x, y, x + cell - 2, y + cell - 2],
                             outline=mix(BG, GOLD, pulse), width=3)
            text_a(im, (W / 2, 540), "A shader asks for a texel now — any texel — and filtering needs the neighbors too",
                   f_lab, FG, ease((t - A[4]) / 0.6), anchor="mm")
        if t >= A[5]:
            text_a(im, (W / 2, 610), "Nobody knows which texel comes next", f_lab,
                   RED, ease((t - A[5]) / 0.6), anchor="mm")
        return im
    # ---- stays compressed; decoded at the touch ----
    text_a(im, (110, 84), "The GPU refuses the file formats' deal", f_big,
           FG, ease((t - A[6]) / 0.6))
    gx, gy, cell = 240, 190, 50
    for yy in range(6):
        for xx in range(16):
            v = 120 + int(60 * math.sin((xx * 0.9 + yy * 1.7) / 3.0))
            dr.rectangle([gx + xx * cell, gy + yy * cell,
                          gx + (xx + 1) * cell - 2, gy + (yy + 1) * cell - 2],
                         fill=mix(BG, (v, int(v * 0.7), int(v * 0.45)), 0.55))
    bx, by = gx + 9 * cell, gy + 2 * cell
    dr.rectangle([bx, by, bx + cell - 2, by + cell - 2], outline=GOLD,
                 width=4)
    if t >= A[7]:
        text_a(im, (W / 2, 152), "The texture never gets decoded into memory at all",
               f_lab, GOLD, ease((t - A[7]) / 0.6), anchor="mm")
    if t >= A[8]:
        _chip(im, dr, (760, 520, 1180, 608), "Decoded at sampling",
              "Just the piece it touches — before filtering",
              ease((t - A[8]) / 0.6))
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 648, "Compression becomes the form the texture lives in — savings paid in memory and bandwidth",
                  ease((t - A[9]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — Small Blocks, One Fixed Rate
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Any texel, right now — that demand dictates the design",
           f_big, FG, hdr_gate(t))
    # picture cut into 4x4 blocks
    gx, gy, cell = 130, 180, 27
    for by in range(4):
        for bx in range(8):
            for yy in range(4):
                for xx in range(4):
                    px, py = bx * 4 + xx, by * 4 + yy
                    v = 110 + int(80 * math.sin((px * 0.8 + py * 1.9) / 4.0))
                    dr.rectangle([gx + px * cell, gy + py * cell,
                                  gx + (px + 1) * cell - 1,
                                  gy + (py + 1) * cell - 1],
                                 fill=(v, int(v * 0.7), int(v * 0.45)))
            dr.rectangle([gx + bx * 4 * cell, gy + by * 4 * cell,
                          gx + (bx + 1) * 4 * cell, gy + (by + 1) * 4 * cell],
                         outline=EDGE, width=2)
    if t < A[6]:
        text_a(im, (W / 2, gy + 16 * cell + 30),
               "Small blocks — four texels by four, each compressed on its own",
               f_lab, FG, ease((t - A[1]) / 0.6), anchor="mm")
    if t >= A[2]:
        # two blocks, identical bit bars
        for k, (lab, x) in enumerate([("Flat sky", 800), ("A face", 990)]):
            dr.rectangle([x, 210, x + 150, 330],
                         fill=(150, 170, 200) if k == 0 else (205, 150, 120))
            text_a(im, (x + 75, 352), lab, f_sm, MUT, 1.0, anchor="mm")
            dr.rectangle([x, 400, x + 150, 428], fill=GOLD)
            text_a(im, (x + 75, 452), "64 bits", f_lab, FG, 1.0,
                   anchor="mm")
        text_a(im, (895, 500), "Every block: exactly the same number of bits",
               f_sm, FG, ease((t - A[2]) / 0.6), anchor="mm")
    w_ra = word_start(2, 3, 6)   # "random" (new beat-2 sentence 3, word 6 — unchanged)
    if w_ra <= t < A[6]:
        _chip(im, dr, (790, 540, 1180, 628), "Random access",
              "Find any block with simple arithmetic",
              ease((t - w_ra) / 0.6))
    if A[6] <= t < A[7]:
        text_a(im, (130, 640), "The price: a hard block cannot borrow bits from an easy one",
               f_lab, RED, ease((t - A[6]) / 0.6))
    # remapped for the trim: old A[8]/A[9] (designer / stores sentences)
    # are new A[7]/A[8] — the old "Every block pays the same" sentence is cut.
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 668, "It stores almost nothing — and rebuilds the rest by mixing",
                  ease((t - A[8]) / 0.6) if t >= A[8] else 0.0)
    return im


# ==================================================================
# BEAT 3 — Two Endpoints and a Code
# ==================================================================
_EP_A = (232, 64, 48)
_EP_B = (64, 128, 240)

def _blend(a, b, u):
    return tuple(int(round(x + (y - x) * u)) for x, y in zip(a, b))

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[6]:
        text_a(im, (110, 84), "BC1 — sixty-four bits for the four-by-four block",
               f_big, FG, ease((t - A[1]) / 0.6) if t >= A[1] else hdr_gate(t))
        if t < A[1]:
            _chip(im, dr, (110, 180, 560, 268), "DXT — BC1 to BC3",
                  "Born as S3 Texture Compression", ease(t / 0.8))
            return im
        # endpoint swatches with 5-6-5 bit chips
        for k, (col, lab) in enumerate([(_EP_A, "Endpoint 0"),
                                        (_EP_B, "Endpoint 1")]):
            x = 130 + k * 560
            dr.rectangle([x, 190, x + 120, 270], fill=col)
            text_a(im, (x + 140, 218), lab, f_lab, FG, 1.0, anchor="lm")
            text_a(im, (x + 140, 252), "16 bits", f_sm, MUT, 1.0,
                   anchor="lm")
            if t >= A[2]:
                segs = [("R", 5, RED), ("G", 6, GREEN), ("B", 5, BLUE)]
                sx = x
                for name, n, c in segs:
                    wseg = n * 16
                    dr.rectangle([sx, 292, sx + wseg, 318],
                                 fill=mix(BG, c, 0.8), outline=EDGE, width=1)
                    text_a(im, (sx + wseg / 2, 336), f"{name} {n}", f_sm,
                           FG, 1.0, anchor="mm")
                    sx += wseg + 4
        # the line and its four points
        if t >= A[3]:
            y = 420
            dr.line([190, y, 1090, y], fill=MUT, width=3)
            for i, u in enumerate((0.0, 1 / 3, 2 / 3, 1.0)):
                x = 190 + u * 900
                dr.ellipse([x - 17, y - 17, x + 17, y + 17],
                           fill=_blend(_EP_A, _EP_B, u), outline=FG, width=2)
                text_a(im, (x, y + 44), f"{i:02b}", f_lab, GOLD, 1.0,
                       anchor="mm")
            text_a(im, (W / 2, y - 52), "Each texel's 2-bit code picks a point on the line",
                   f_lab, FG, ease((t - A[4]) / 0.6), anchor="mm")
        # the rebuilt 4x4 grid
        if t >= A[4]:
            codes = [[0, 1, 2, 3], [1, 2, 3, 2], [2, 3, 2, 1], [3, 2, 1, 0]]
            gx, gy, cell = 990, 500, 34
            for yy in range(4):
                for xx in range(4):
                    c = _blend(_EP_A, _EP_B, codes[yy][xx] / 3)
                    dr.rectangle([gx + xx * cell, gy + yy * cell,
                                  gx + (xx + 1) * cell - 2,
                                  gy + (yy + 1) * cell - 2], fill=c)
            text_a(im, (gx + 2 * cell, gy + 4 * cell + 22),
                   "Sixteen texels, rebuilt", f_sm, MUT, 1.0, anchor="mm")
        if t >= A[5]:
            text_a(im, (110, 560), "4 bits per texel — eight times smaller than the 32-bit texture",
                   f_big, GOLD, ease((t - A[5]) / 0.6))
        return im
    if t < A[7]:
        # ---- alpha doubles the block ----
        text_a(im, (110, 84), "Need alpha — BC2 and BC3 double the block",
               f_big, FG, ease((t - A[6]) / 0.6))
        for k, (lab, bits) in enumerate([("BC1", 64), ("BC2 / BC3", 128)]):
            x = 200 + k * 420
            dr.rectangle([x, 300, x + bits * 2.2, 348], fill=GOLD)
            text_a(im, (x + bits * 1.1, 380), f"{lab} — {bits} bits",
                   f_lab, FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 480), "The extra bits are spent on transparency",
               f_lab, MUT, 1.0, anchor="mm")
        return im
    # ---- BC4 / BC5: the trick turns sideways ----
    text_a(im, (110, 84), "One channel, or two — each with its own endpoints",
           f_big, FG, ease((t - A[7]) / 0.6))
    rows = [("BC4", 1, "One channel"), ("BC5", 2, "Two channels")]
    for r, (name, chans, sub) in enumerate(rows):
        y = 230 + r * 170
        text_a(im, (130, y + 30), name, f_big, GOLD, 1.0, anchor="lm")
        for c in range(chans):
            x = 330 + c * 380
            dr.rectangle([x, y, x + 60, y + 60], fill=(200, 200, 205))
            dr.rectangle([x + 240, y, x + 300, y + 60], fill=(90, 90, 100))
            dr.line([x + 66, y + 30, x + 234, y + 30], fill=MUT, width=3)
            for u in (0.33, 0.66):
                xx = x + 66 + u * 168
                dr.ellipse([xx - 8, y + 22, xx + 8, y + 38],
                           fill=(150, 150, 158))
        text_a(im, (330, y + 92), sub + " — its own pair of endpoints and codes",
               f_sm, MUT, 1.0)
    _chip(im, dr, (800, 560, 1180, 648), "BC5 — normal maps",
          "The shape that made normal maps cheap", ease((t - A[7] - 0.5) / 0.6))
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 668, "One line, two endpoints, a code per texel — everything after is refinement",
                  ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 4 — The Rate Becomes a Dial
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[1]:
        pr = _plate("plate-gpu.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "What if the block stops being four by four?",
               f_big, FG, hdr_gate(t))
        _chip(im, dr, (820, 470, 1180, 558), "ASTC",
              "Developed by Arm and AMD — adopted by Khronos",
              ease((t - 0.6) / 0.6))
        return im
    # ---- the footprint ladder: same 128 bits, more texels ----
    text_a(im, (110, 84), "The block still costs exactly 128 bits", f_big,
           FG, ease((t - A[1]) / 0.6))
    dr.rectangle([130, 150, 130 + 128 * 3.4, 178], fill=GOLD)
    text_a(im, (130 + 128 * 3.4 + 24, 164), "128 bits — that never changes",
           f_lab, FG, 1.0, anchor="lm")
    ladder = [("4 × 4", 4, "8.00"), ("6 × 6", 6, "3.56"), ("8 × 8", 8, "2.00"),
              ("12 × 12", 12, "0.89")]
    if t >= A[3]:
        for i, (lab, n, bpt) in enumerate(ladder):
            x = 120 + i * 290
            cell = 150 / n
            for yy in range(n):
                for xx in range(n):
                    v = 120 + int(70 * math.sin((xx + yy * n) / 6.0))
                    dr.rectangle([x + xx * cell, 250 + yy * cell,
                                  x + (xx + 1) * cell - 1,
                                  250 + (yy + 1) * cell - 1],
                                 fill=(v, int(v * 0.7), int(v * 0.45)))
            dr.rectangle([x, 250, x + 150, 400], outline=EDGE, width=2)
            text_a(im, (x + 75, 428), lab, f_lab, FG, 1.0, anchor="mm")
            text_a(im, (x + 75, 462), f"{bpt} bits per texel", f_sm,
                   GOLD if i in (0, 3) else MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 530), "Same bits, more texels, lower rate",
               f_lab, FG, ease((t - A[3] - 2.0) / 0.6), anchor="mm")
    if A[4] <= t < A[7]:
        _chip(im, dr, (110, 570, 560, 658), "The rate becomes a dial",
              "Turned per texture — fine steps, one decoder",
              ease((t - A[4]) / 0.6))
    w_gl = word_start(4, 5, 13)   # "OpenGL" (new beat-4 sentence 5, word 13)
    if w_gl <= t < A[7]:
        _chip(im, dr, (600, 570, 900, 658), "OpenGL ES 3.2", "Core",
              ease((t - w_gl) / 0.6))
    w_vk = word_start(4, 5, 21)  # "Vulkan" (new beat-4 sentence 5, word 21)
    if w_vk <= t < A[7]:
        _chip(im, dr, (920, 570, 1180, 658), "Vulkan",
              "A standard optional feature", ease((t - w_vk) / 0.6))
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "The desktop BC family made the opposite bet — and that is where BC7 comes in",
                  ease((t - A[7]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
