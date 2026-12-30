"""Animated clips for the TGA/JPEG/PNG episode (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
the same day (Ep46, Image Codecs section). Four beats rendered
at FULL segment length (no looping in the build), 30 fps true
unique frames, timed from the ASR sentence anchors in
timings.json. Cinematic plates carry the scene beats per the
owner's Dec 14, 2026 cinematic-first ruling; programmatic
overlays carry the information; the file layouts, the JPEG
pipeline and the PNG two-stage method are genuinely
diagrammatic and stay drawn:

  Beat 1 - the darkroom plate under the opening, then TGA's
  drawn file layout (header, then pixels in order) and the
  run-length packet diagram (raw vs run packets).
  Beat 2 - JPEG drawn end to end: channels and subsampling,
  the 8x8 block, the DCT coefficient grid, quantization (the
  lossy step), the zigzag, entropy coding.
  Beat 3 - PNG: the 1994 LZW royalty timeline, filtering
  (predict and store the difference), Deflate (LZ77 pointers
  plus Huffman codes), the full alpha channel.
  Beat 4 - the three promise cards side by side over the
  dimmed darkroom plate, highlighted in turn.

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
TAIL_PAD = {1: 0.12, 2: 0.40, 3: 0.43}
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


def _center_fit(im, cx, y, s, max_w, fill, alpha, size=26):
    """One centred line, font shrunk until it fits max_w (M6-style)."""
    text_a(im, (cx, y), s, _fit_font(FB, size, s, max_w), fill, alpha,
           anchor="mm")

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
# BEAT 1 — Targa, Simplicity Itself
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        pr = _plate("plate-darkroom.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Start with the simplest of the three: TGA",
               f_big, FG, hdr_gate(t))
        w_yr = word_start(1, 1, 5)   # "1984"
        if t >= w_yr:
            _chip(im, dr, (800, 470, 1180, 558), "1984",
                  "Among the first true-color boards",
                  ease((t - w_yr) / 0.6))
        return im
    if t < A[6]:
        # ---- the file layout: header, then pixels in order ----
        text_a(im, (110, 84), "A TGA file is barely a format at all",
               f_big, FG, ease((t - A[2]) / 0.6))
        y0, y1 = 300, 380
        panel_box(dr, [110, y0, 430, y1])
        text_a(im, (270, y0 + 30), "Header", f_lab, GOLD, 1.0, anchor="mm")
        text_a(im, (270, y0 + 60), "Width · Height · Bits per pixel",
               f_sm, MUT, 1.0, anchor="mm")
        panel_box(dr, [450, y0, 1170, y1])
        for i in range(12):
            v = 150 + int(60 * math.sin(i / 2.2))
            dr.rectangle([466 + i * 57, y0 + 14, 466 + i * 57 + 46, y1 - 14],
                         fill=(v, int(v * 0.7), int(v * 0.42)))
        text_a(im, (810, y1 + 32), "Then the pixels themselves, in order",
               f_lab, FG, ease((t - A[4]) / 0.6), anchor="mm")
        if t >= A[5]:
            text_a(im, (W / 2, 560), "That is nearly all of it", f_big, FG,
                   ease((t - A[5]) / 0.6), anchor="mm")
        return im
    if t < A[9]:
        # ---- run-length packets ----
        text_a(im, (110, 84), "One optional trick: run-length encoding",
               f_big, FG, ease((t - A[6]) / 0.6))
        w_rle = word_start(1, 6, 5)   # "run-length"
        if t >= w_rle:
            _chip(im, dr, (830, 140, 1180, 228), "Run-length encoding",
                  "Compression in packets", ease((t - w_rle) / 0.6))
        # raw packet
        y = 250
        text_a(im, (110, y), "Raw packet", f_lab, CYAN, 1.0, anchor="lm")
        dr.rounded_rectangle([110, y + 26, 190, y + 66], 6, fill=PANEL,
                             outline=EDGE, width=2)
        text_a(im, (150, y + 46), "Count", f_sm, FG, 1.0, anchor="mm")
        cols = [(214, 96, 41), (96, 160, 220), (110, 220, 130),
                (250, 230, 90), (180, 110, 240), (240, 140, 60)]
        for i, c in enumerate(cols):
            dr.rectangle([210 + i * 62, y + 26, 210 + i * 62 + 50, y + 66],
                         fill=c)
        text_a(im, (620, y + 46), "Pixels stored literally, one after another",
               f_sm, MUT, 1.0, anchor="lm")
        # run packet
        y = 420
        w_run = word_start(1, 7, 8)   # "repeats" in new sentence 7
        if t >= w_run:
            a = ease((t - w_run) / 0.6)
            text_a(im, (110, y), "Run packet", f_lab, GOLD, a, anchor="lm")
            dr.rounded_rectangle([110, y + 26, 190, y + 66], 6, fill=PANEL,
                                 outline=EDGE, width=2)
            text_a(im, (150, y + 46), "Count", f_sm, FG, a, anchor="mm")
            dr.rectangle([210, y + 26, 260, y + 66], fill=(214, 96, 41))
            dr.line([290, y + 46, 560, y + 46], fill=mix(BG, GOLD, a),
                    width=3)
            text_a(im, (580, y + 46), "One pixel value, repeated — up to 128 times",
                   f_sm, FG, a, anchor="lm")
        if t >= A[8]:
            _paste_band(im, ease((t - A[8]) / 0.6))
            _band_fit(im, 610, "Flat color compresses well — a photograph barely shrinks",
                      ease((t - A[8]) / 0.6))
        return im
    pr = _plate("plate-darkroom.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[9]) / 0.8))
    text_a(im, (110, 84), "And yet it never went away", f_big, FG,
           ease((t - A[9]) / 0.6))
    _paste_band(im, ease((t - A[9]) / 0.6))
    _band_fit(im, 610, "No tangled state, no tables to build — simple wins",
              ease((t - A[10]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — JPEG, the Lossy Standard
# ==================================================================
def _grid8(dr, x0, y0, cell, vals=None, highlight=None):
    for yy in range(8):
        for xx in range(8):
            v = 120 + ((xx * 17 + yy * 29) % 90)
            fill = (v, int(v * 0.72), int(v * 0.45))
            if vals is not None:
                fill = vals[yy][xx]
            dr.rectangle([x0 + xx * cell, y0 + yy * cell,
                          x0 + (xx + 1) * cell - 2, y0 + (yy + 1) * cell - 2],
                         fill=fill)

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "JPEG — a real compression standard, built for photographs",
           f_big, FG, hdr_gate(t))
    if t < A[3]:
        w_t81 = word_start(2, 1, 7)   # "T.81"
        if t >= w_t81:
            _chip(im, dr, (120, 200, 500, 288), "ITU-T T.81",
                  "The JPEG standard, 1992", ease((t - w_t81) / 0.6))
        w_iso = word_start(2, 1, 11)  # "10918-1"
        if t >= w_iso:
            _chip(im, dr, (120, 310, 500, 398), "ISO/IEC 10918-1",
                  "The same standard, ISO numbering",
                  ease((t - w_iso) / 0.6))
        if t >= A[2]:
            text_a(im, (760, 470), "Baseline JPEG works the shared recipe",
                   f_lab, GOLD, ease((t - A[2]) / 0.6), anchor="mm")
        return im
    if t < A[4]:
        # ---- channels: brightness + two color differences, subsampled ----
        gx, gy = 130, 200
        for yy in range(6):
            for xx in range(9):
                v = 130 + int(70 * math.sin((xx + yy) / 3.0))
                dr.rectangle([gx + xx * 34, gy + yy * 34,
                              gx + (xx + 1) * 34 - 2, gy + (yy + 1) * 34 - 2],
                             fill=(v, int(v * 0.7), int(v * 0.45)))
        text_a(im, (gx + 150, gy + 232), "The picture", f_sm, MUT, 1.0,
               anchor="mm")
        arrow(dr, (470, 300), (560, 300), fill=GOLD, width=4, head=12)
        # Y' full size, Cb/Cr half size
        _grid8(dr, 600, 210, 22)
        text_a(im, (600 + 88, 210 + 196), "Y′ — brightness, full resolution",
               f_sm, FG, 1.0, anchor="mm")
        for k, (lab, col) in enumerate([("Cb", (90, 140, 230)),
                                        ("Cr", (230, 110, 90))]):
            x = 860 + k * 150
            for yy in range(4):
                for xx in range(4):
                    v = 110 + ((xx * 23 + yy * 31) % 80)
                    dr.rectangle([x + xx * 22, 232 + yy * 22,
                                  x + (xx + 1) * 22 - 2,
                                  232 + (yy + 1) * 22 - 2],
                                 fill=mix(BG, col, 0.45 + v / 400))
            if k == 0:
                text_a(im, (x, 348), lab + " — color difference, subsampled",
                       f_sm, FG, 1.0, anchor="lm")
            else:
                text_a(im, (x + 44, 396), lab + " — color difference, subsampled",
                       f_sm, FG, 1.0, anchor="mm")
        _paste_band(im, ease((t - A[3]) / 0.6))
        _band_fit(im, 610, "Subsampling was covered in the Y′CbCr episodes — not taught again here",
                  ease((t - A[3]) / 0.6))
        return im
    if t < A[6]:
        # ---- the 8x8 block and its coefficients ----
        _grid8(dr, 150, 190, 44)
        text_a(im, (150 + 176, 190 + 384), "One block — eight by eight pixels",
               f_lab, FG, 1.0, anchor="mm")
        arrow(dr, (540, 360), (650, 360), fill=GOLD, width=5, head=14)
        text_a(im, (595, 322), "DCT", f_lab, GOLD, 1.0, anchor="mm")
        if t >= A[5]:
            for yy in range(8):
                for xx in range(8):
                    d = abs(xx) + abs(yy)
                    v = max(14, 235 - d * 30)
                    fill = (v, int(v * 0.8), int(v * 0.35)) if d == 0 \
                        else (int(v * 0.55), int(v * 0.62), int(v * 0.7))
                    dr.rectangle([700 + xx * 44, 190 + yy * 44,
                                  700 + (xx + 1) * 44 - 2,
                                  190 + (yy + 1) * 44 - 2], fill=fill)
            text_a(im, (640, 190 + 384),
                   "Sixty-four coefficients — one average, the rest ever finer",
                   _fit_font(FB, 26, "Sixty-four coefficients — one average, the rest ever finer", 620),
                   FG, ease((t - A[5]) / 0.6), anchor="lm")
            w_dct = word_start(2, 4, 18)  # "DCT" in sentence 4
            if t >= w_dct:
                _chip(im, dr, (760, 604, 1110, 692),
                      "Discrete cosine transform", "The DCT",
                      ease((t - w_dct) / 0.6))
        return im
    if t < A[7]:
        # ---- quantization: divide by the table, round; most become zero ----
        for yy in range(8):
            for xx in range(8):
                d = abs(xx) + abs(yy)
                zero = d >= 3
                fill = (52, 52, 60) if zero else (120, 130, 90)
                dr.rectangle([330 + xx * 56, 170 + yy * 56,
                              330 + (xx + 1) * 56 - 2,
                              170 + (yy + 1) * 56 - 2], fill=fill)
                if zero:
                    text_a(im, (330 + xx * 56 + 27, 170 + yy * 56 + 27),
                           "0", F(FB, 22), MUT, 1.0, anchor="mm")
        text_a(im, (330 + 224, 170 + 480),
               "Divided by the quantization table, and rounded",
               f_lab, FG, 1.0, anchor="mm")
        _chip(im, dr, (830, 220, 1180, 308), "Quantization",
              "The lossy step", ease((t - A[6]) / 0.6), title_col=RED)
        text_a(im, (1005, 345), "Large steps for fine detail —",
               f_sm, MUT, 1.0, anchor="mm")
        text_a(im, (1005, 380), "most coefficients become zero",
               f_sm, MUT, 1.0, anchor="mm")
        return im
    # ---- zigzag + entropy coding ----
    _grid8(dr, 150, 190, 44)
    pts = []
    for s_ in range(15):
        rng = [(x, s_ - x) for x in range(8) if 0 <= s_ - x < 8]
        if s_ % 2 == 0:
            rng.reverse()
        for (xx, yy) in rng:
            pts.append((150 + xx * 44 + 21, 190 + yy * 44 + 21))
    u = clamp((t - A[7]) / max(0.1, (A[8] - A[7])) * 1.05)
    npts = max(2, int(len(pts) * u))
    dr.line(pts[:npts], fill=GOLD, width=4)
    text_a(im, (110, 190 + 384), "Read in a zigzag — broad to fine, zeros gather",
           f_lab, FG, 1.0, anchor="lm")
    _chip(im, dr, (700, 220, 1080, 308), "Entropy coding",
          "Packs the survivors losslessly", ease((t - A[7] - 0.5) / 0.6),
          title_col=CYAN)
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 640, "Decode, and you get a close picture — never the exact one",
                  ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — PNG, the Lossless Answer
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[4]:
        text_a(im, (110, 84), "PNG was built to make the opposite promise",
               f_big, FG, hdr_gate(t))
        _chip(im, dr, (110, 190, 520, 300), "GIF — LZW",
              "End of 1994: Unisys asks royalties on its patent",
              ease((t - A[1]) / 0.6), title_col=RED)
        if t >= A[2]:
            arrow(dr, (540, 245), (680, 245), fill=GOLD, width=5, head=14)
            _chip(im, dr, (700, 190, 1170, 300), "PNG",
                  "A replacement nobody could charge for",
                  ease((t - A[2]) / 0.6), title_col=CYAN)
        if t >= A[3]:
            _chip(im, dr, (300, 380, 980, 468), "W3C Recommendation · 1996",
                  "", ease((t - A[3]) / 0.6))
            text_a(im, (W / 2, 560), "Portable Network Graphics", f_lab, MUT,
                   ease((t - A[3]) / 0.6), anchor="mm")
        return im
    if t < A[6]:
        text_a(im, (W / 2, 200), "It never loses a pixel", f_big, CYAN,
               ease((t - A[4]) / 0.6), anchor="mm")
        if t >= A[5]:
            text_a(im, (W / 2, 300), "Its method has two stages", f_lab, FG,
                   ease((t - A[5]) / 0.6), anchor="mm")
            _chip(im, dr, (180, 400, 560, 488), "Stage 1 · Filtering",
                  "Predict each byte, store the difference",
                  ease((t - A[5]) / 0.6))
            _chip(im, dr, (720, 400, 1100, 488), "Stage 2 · Deflate",
                  "LZ77 pointers, then Huffman codes",
                  ease((t - A[5] - 0.4) / 0.6))
        return im
    if t < A[7]:
        # ---- filtering: predict from left/above, store the difference ----
        text_a(im, (110, 84), "Each scanline is filtered", f_big, FG,
               ease((t - A[6]) / 0.6))
        vals = [182, 184, 183, 185, 187, 186, 188, 190]
        x0, y0 = 150, 240
        for i, v in enumerate(vals):
            x = x0 + i * 96
            dr.rectangle([x, y0, x + 84, y0 + 64],
                         fill=(v, int(v * 0.72), int(v * 0.45)))
            text_a(im, (x + 42, y0 + 32), str(v), f_lab, FG, 1.0,
                   anchor="mm")
            if i > 0:
                arrow(dr, (x - 8, y0 + 32), (x + 6, y0 + 32),
                      fill=CYAN, width=3, head=8)
        text_a(im, (x0, y0 + 92), "Predict from pixels already seen (five ways, chosen line by line)",
               f_sm, MUT, 1.0)
        diffs = ["182", "+2", "−1", "+2", "+2", "−1", "+2", "+2"]
        for i, d in enumerate(diffs):
            x = x0 + i * 96
            dr.rectangle([x, y0 + 150, x + 84, y0 + 214], fill=PANEL,
                         outline=EDGE, width=1)
            text_a(im, (x + 42, y0 + 182), d, f_lab,
                   GOLD if d != "182" else FG, 1.0, anchor="mm")
        text_a(im, (x0, y0 + 242), "Store only the difference — smooth areas become small numbers and zeros",
               f_sm, MUT, 1.0)
        return im
    if t < A[8]:
        # ---- Deflate: a repeated stretch becomes a pointer back ----
        text_a(im, (110, 84), "Deflate — LZ77, then Huffman", f_big, FG,
               ease((t - A[7]) / 0.6))
        stream = ["…", "the", "quick", "brown", "fox", "…", "the", "quick",
                  "brown", "hen"]
        x0, y0 = 120, 260
        for i, w in enumerate(stream):
            x = x0 + i * 104
            hot = i in (6, 7, 8)
            dr.rounded_rectangle([x, y0, x + 92, y0 + 52], 6,
                                 fill=mix(BG, PANEL, 1.0),
                                 outline=GOLD if hot else EDGE, width=2)
            text_a(im, (x + 46, y0 + 26), w, f_sm, FG, 1.0, anchor="mm")
        dr.line([x0 + 6 * 104 + 46, y0 + 80, x0 + 6 * 104 + 46, y0 + 110],
                fill=GOLD, width=3)
        dr.line([x0 + 6 * 104 + 46, y0 + 110, x0 + 104 + 46, y0 + 110],
                fill=GOLD, width=3)
        arrow(dr, (x0 + 104 + 46, y0 + 110), (x0 + 104 + 46, y0 + 56),
              fill=GOLD, width=3, head=9)
        text_a(im, (x0 + 3 * 104, y0 + 140),
               "A repeated stretch becomes a pointer back to its earlier occurrence",
               f_sm, FG, 1.0, anchor="mm")
        _chip(im, dr, (700, 470, 1120, 558), "Deflate — RFC 1951",
              "Frequent values get short Huffman codes",
              ease((t - A[7] - 0.5) / 0.6))
        return im
    # ---- the full alpha channel ----
    text_a(im, (110, 84), "PNG carries a full alpha channel", f_big, FG,
           ease((t - A[8]) / 0.6))
    x0, y0, cell = 170, 260, 84
    for yy in range(3):
        for xx in range(6):
            if (xx + yy) % 2:
                dr.rectangle([x0 + xx * cell, y0 + yy * cell,
                              x0 + (xx + 1) * cell, y0 + (yy + 1) * cell],
                             fill=(70, 70, 78))
    alphas = [255, 255, 128, 64, 0, 200]
    for i, av in enumerate(alphas):
        x = x0 + i * cell
        dr.rectangle([x, y0, x + cell, y0 + 3 * cell],
                     fill=(214, 96, 41), outline=EDGE, width=1)
        tmp = Image.new("RGBA", (cell, 3 * cell), (214, 96, 41, av))
        im.paste(tmp, (x, y0), tmp)
        text_a(im, (x + cell / 2, y0 + 3 * cell + 30), str(av), f_lab,
               FG, 1.0, anchor="mm")
    text_a(im, (x0 + 3 * cell, y0 - 44), "An opacity value for every pixel, beside the color",
           f_lab, FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 4 — Three Formats, Three Promises
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    pr = _plate("plate-darkroom.mp4", tail_from=0.0)
    base = pr.frame(_pingpong(t, 0.45)).convert("RGB")
    dark = ImageEnhance.Brightness(base).enhance(0.30)
    im.paste(dark.convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Three formats, three answers to the same question",
           f_big, FG, hdr_gate(t))
    cards = [(90, "TGA", CYAN, A[1],
              ["Throws away almost nothing",
               "A working step in a pipeline"]),
             (470, "JPEG", GOLD, A[2],
              ["Drops what the eye misses least",
               "Damage: edges, flat color, text"]),
             (850, "PNG", GREEN, A[4],
              ["Throws away nothing — pixel for pixel",
               "Its price is size, on photographs"])]
    for x, name, col, at, lines in cards:
        a = ease((t - at) / 0.6) if t >= at else 0.25
        panel_box(dr, [x, 190, x + 340, 470],
                  fill=mix(BG, PANEL, max(0.25, a)), edge=mix(BG, EDGE, a))
        text_a(im, (x + 170, 236), name, F(FB, 36), col, a, anchor="mm")
        for j, ln in enumerate(lines):
            text_a(im, (x + 170, 320 + j * 62), ln,
                   _fit_font(FR, 21, ln, 316), FG, a, anchor="mm")
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "Each answer is right for the job it was built to do",
                  ease((t - A[6]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
