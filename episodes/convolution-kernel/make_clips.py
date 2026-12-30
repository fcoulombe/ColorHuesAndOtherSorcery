"""Animated clips for the Convolution Kernel episode — What is a
Convolution Kernel? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of the
same day (Ep104 of the 108-episode order, opening the Convolution
section). Four beats rendered at FULL segment length (no looping
in the build), 30 fps true unique frames, timed from the ASR
sentence anchors in timings.json. Cinematic plates carry the
scene beats per the owner's Dec 14, 2026 cinematic-first ruling;
programmatic overlays carry the information; the kernel slide,
the step-by-step multiply-and-add, the table of small grids and
the border / brightness handling are genuinely diagrammatic and
stay drawn:

  Beat 1 — the dusk-lake plate under the opening, then the drawn
  two-machines contrast (sampling filter vs. kernel), the kernel
  parked over a pixel grid, the weighted sum, the slide, and the
  Convolution Matrix / Mask chip on its spoken words.
  Beat 2 — one stop of the slide, step by step: the origin, the
  nine products worked with concrete numbers, the flip honesty
  note (true convolution vs. correlation), and the per-channel
  passes (red, green, blue) at the close.
  Beat 3 — a table of small grids: identity, box blur, sharpen
  and the edge kernel as four cards, each with its grid and a
  real computed before / after mini patch (the kernels are
  actually applied, in code, to a step patch).
  Beat 4 — keeping the brightness, minding the border:
  normalization (ones become ninths, flat stays flat), zero-sum
  kernels (flat cancels to black), the border problem and its
  four answers (Extend, Wrap, Mirror, Crop), and the cost split
  (M x N vs. M + N) with the Separable chip on its spoken word.

Plates are procedural cinematic plates generated in this file
(dark photographic register, no people, no readable text): a
dusk lake scene and a close-up stone texture, rendered once into
clips/ and read through the PlateReader below (ping-ponged so
there is no loop join). PIL + numpy + stdlib only (the Mac build
must run this).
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

# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone: gate
# beat-start headlines with hdr_gate() (Dec 27, 2026 M1 pattern).
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    return ease((t - HDR_CLEAR) / fade)
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.30, 2: 0.19, 3: 0.34}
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


# ------------------------------------------------------------------
# Procedural cinematic plates (dark photographic register, no
# people, no readable text), generated once into clips/.
def _vignette(w, h, strength=0.55):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = w / 2, h / 2
    d = np.sqrt(((xx - cx) / cx) ** 2 + ((yy - cy) / cy) ** 2)
    return (1.0 - strength * np.clip(d - 0.55, 0, 1) ** 2)[..., None]

def _noise_canvas(rng, w, h, octaves=(8, 24, 64, 160)):
    acc = np.zeros((h, w), dtype=np.float32)
    amp = 1.0
    for o in octaves:
        small = rng.random((max(2, h // o * 2), max(2, w // o * 2))).astype(np.float32)
        im = Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        acc += amp * (np.asarray(im, dtype=np.float32) / 255.0)
        amp *= 0.55
    acc /= acc.max()
    return acc

def _encode_plate(frames_fn, out, fps=24):
    fd = os.path.join(FRAMES, "_plate_tmp"); os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd):
        os.remove(os.path.join(fd, old))
    n = frames_fn(fd)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(fps),
                    "-i", os.path.join(fd, "%04d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", str(fps), out], check=True)
    print("plate", out, f"({n} frames)")

def make_plate_photo():
    out = os.path.join(CLIPS, "plate-photo.mp4")
    if os.path.exists(out):
        return
    rng = np.random.default_rng(104)
    cw, ch = 1420, 720
    tex = _noise_canvas(rng, cw, ch)
    yy = np.linspace(0, 1, ch)[:, None]
    sky = np.zeros((ch, cw, 3), dtype=np.float32)
    top = np.array([16, 22, 44]); mid = np.array([64, 62, 84]); hor = np.array([196, 128, 66])
    for c in range(3):
        sky[..., c] = np.where(yy < 0.52,
                               top[c] + (mid[c] - top[c]) * (yy / 0.52),
                               mid[c] + (hor[c] - mid[c]) * ((yy - 0.52) / 0.10)) * np.ones((1, cw))
    ridge1 = 0.50 + 0.05 * np.sin(np.linspace(0, 9, cw) + 1.7) + 0.03 * (tex[int(ch * 0.5), :] - 0.5)
    ridge2 = 0.56 + 0.04 * np.sin(np.linspace(0, 13, cw) + 0.4) + 0.035 * (tex[int(ch * 0.56), :] - 0.5)
    img = sky.copy()
    for x in range(cw):
        img[int(ridge1[x] * ch):int(ridge2[x] * ch), x] = (26, 28, 40)
        img[int(ridge2[x] * ch):, x] = (14, 16, 26)
    hz = int(0.615 * ch)
    water = img[:hz][::-1]
    img[hz:] = water[:ch - hz] * 0.55 + np.array([6, 8, 14])
    img = img * (0.82 + 0.36 * tex[..., None]) * _vignette(cw, ch)
    base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    def frames(fd):
        n = 240
        for k in range(n):
            off = int(70 * k / n)
            fr = base.crop((off, 0, off + W, H)).copy()
            a = np.asarray(fr).astype(np.float32)
            a += rng.normal(0, 2.2, a.shape)
            Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB").save(
                os.path.join(fd, f"{k:04d}.png"))
        return n
    _encode_plate(frames, out)

def make_plate_texture():
    out = os.path.join(CLIPS, "plate-texture.mp4")
    if os.path.exists(out):
        return
    rng = np.random.default_rng(105)
    cw, ch = 1420, 860
    tex = _noise_canvas(rng, cw, ch)
    tex2 = _noise_canvas(rng, cw, ch, octaves=(5, 13, 40))
    warm = np.array([118, 104, 88]); dark = np.array([26, 24, 22])
    v = (tex * 0.65 + tex2 * 0.35)[..., None]
    img = dark[None, None, :] + (warm - dark)[None, None, :] * v
    img = img * (0.75 + 0.4 * tex2[..., None]) * _vignette(cw, ch, 0.5)
    base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    def frames(fd):
        n = 240
        for k in range(n):
            ox = int(70 * k / n); oy = int(70 * k / n)
            fr = base.crop((ox, oy, ox + W, oy + H)).copy()
            a = np.asarray(fr).astype(np.float32)
            a += rng.normal(0, 2.0, a.shape)
            Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB").save(
                os.path.join(fd, f"{k:04d}.png"))
        return n
    _encode_plate(frames, out)


# ------------------------------------------------------------------
# Generated cinematic plates are read through a PlateReader
# (ffmpeg rawvideo pipe — PIL + numpy + stdlib only, so the Mac
# build runs this unchanged). Programmatic overlays carry the
# information on top.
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


def _top_band():
    """Soft black gradient band across the TOP of the frame (mirror
    of BAND): alpha 110 at the top edge, feathering out by y=200."""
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
    designation chips on the spoken word, per the series chip rule."""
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
    if sub:
        text_a(im, (cx, box[1] + 34), title, F(FB, 30), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, F(FR, 19), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, F(FB, 32), title_col, alpha, anchor="mm")


# ------------------------------------------------------------------
# Grid helpers
def draw_kernel(dr, im, x, y, cell, vals, alpha=1.0, hi=None,
                hi_col=GOLD, font_size=None):
    """Draw a 3x3 kernel grid at (x, y); vals are display strings."""
    fs = font_size or max(20, cell - 26)
    for r in range(3):
        for c in range(3):
            x0, y0 = x + c * cell, y + r * cell
            hot = hi is not None and (r, c) == hi
            fillc = (58, 48, 20) if hot else PANEL
            dr.rectangle([x0, y0, x0 + cell, y0 + cell],
                         fill=mix(BG, fillc, alpha),
                         outline=mix(BG, hi_col if hot else EDGE, alpha),
                         width=3 if hot else 2)
            text_a(im, (x0 + cell / 2, y0 + cell / 2), str(vals[r][c]),
                   F(FB, fs), FG, alpha, anchor="mm")


def draw_patch(dr, x, y, cell, pix, outline=EDGE):
    """Draw a grayscale pixel patch; pix is a 2D list of 0..255."""
    n_r, n_c = len(pix), len(pix[0])
    for r in range(n_r):
        for c in range(n_c):
            v = int(clamp(pix[r][c] / 255.0) * 255)
            warm = (v, int(v * 0.96), int(v * 0.88))
            dr.rectangle([x + c * cell, y + r * cell,
                          x + (c + 1) * cell, y + (r + 1) * cell],
                         fill=warm)
    dr.rectangle([x, y, x + n_c * cell, y + n_r * cell], outline=outline, width=2)


# A small step-edge "photograph" patch, and the four kernels of
# beat 3 applied to it for real (extend borders, clip to 0..255).
STEP = [[58, 62, 60, 178, 184, 180],
        [60, 58, 63, 182, 179, 185],
        [61, 63, 59, 180, 183, 181],
        [59, 61, 62, 181, 178, 184],
        [62, 60, 58, 183, 185, 179],
        [60, 62, 61, 179, 181, 182]]
K_ID = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
K_BOX = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
K_SHARP = [[0, -1, 0], [-1, 5, -1], [0, -1, 0]]
K_EDGE = [[0, -1, 0], [-1, 4, -1], [0, -1, 0]]

def apply_kernel(pix, k, norm=False):
    n_r, n_c = len(pix), len(pix[0])
    s = sum(sum(row) for row in k)
    out = []
    for r in range(n_r):
        row = []
        for c in range(n_c):
            acc = 0.0
            for kr in range(3):
                for kc in range(3):
                    rr = min(n_r - 1, max(0, r + kr - 1))
                    cc = min(n_c - 1, max(0, c + kc - 1))
                    acc += k[kr][kc] * pix[rr][cc]
            if norm and s:
                acc /= s
            row.append(min(255, max(0, acc)))
        out.append(row)
    return out


# ==================================================================
# BEAT 1 — Two Machines Called Filter
# ==================================================================
K_DEMO = [["1", "2", "1"], ["2", "4", "2"], ["1", "2", "1"]]

def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        pr = _plate("plate-photo.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        if t < A[1]:
            text_a(im, (110, 84), "One Word — Two Machines", f_big, FG,
                   hdr_gate(t))
        else:
            text_a(im, (110, 84), "Sampling Filters Rebuild What Is Between Samples",
                   f_lab, FG, ease((t - A[1]) / 0.6))
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "A convolution kernel does no rebuilding — the picture is already all there",
                      ease((t - A[1]) / 0.6))
        return im
    if t < A[5]:
        # ---- the two machines, drawn side by side ----
        hot_l = t < A[3]
        panel_box(dr, [70, 150, 600, 600],
                  edge=GOLD if hot_l else EDGE, width=3 if hot_l else 2)
        panel_box(dr, [680, 150, 1210, 600],
                  edge=EDGE if hot_l else GOLD, width=2 if hot_l else 3)
        text_a(im, (335, 186), "Sampling Filter", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (335, 218), "Rebuilds between samples", f_sm, MUT, 1.0, anchor="mm")
        # a curve, its samples, and the dashed rebuild between them
        pts = [(120 + i * 36, 430 - 90 * math.sin(i * 0.85)) for i in range(12)]
        for i in range(len(pts) - 1):
            p0, p1 = pts[i], pts[i + 1]
            for u in (0.0, 0.33, 0.66):
                q0 = (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u)
                q1 = (p0[0] + (p1[0] - p0[0]) * (u + 0.16), p0[1] + (p1[1] - p0[1]) * (u + 0.16))
                dr.line([q0, q1], fill=CYAN, width=3)
        for (px, py) in pts[::2]:
            dr.ellipse([px - 7, py - 7, px + 7, py + 7], fill=GOLD)
        text_a(im, (335, 540), "Stretched, shrunk, or turned", f_sm, MUT, 1.0, anchor="mm")
        text_a(im, (945, 186), "Convolution Kernel", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (945, 218), "Combines what is already there", f_sm, MUT, 1.0, anchor="mm")
        draw_patch(dr, 760, 268, 40, STEP)
        draw_kernel(dr, im, 800, 308, 40,
                    K_DEMO if t >= A[4] else [["", "", ""], ["", "", ""], ["", "", ""]],
                    hi=(1, 1))
        text_a(im, (945, 540), "What should this pixel become?", f_sm, MUT,
               ease((t - A[4]) / 0.6) if t >= A[4] else 0.0, anchor="mm")
        return im
    if t < A[8]:
        # ---- park, multiply, add, slide ----
        gx, gy, cell = 150, 180, 62
        draw_patch(dr, gx, gy, cell, STEP)
        slide = ease((t - A[7]) / 0.9) * cell if t >= A[7] else 0.0
        kx, ky = gx + cell + int(slide), gy + cell
        dr.rectangle([kx, ky, kx + 3 * cell, ky + 3 * cell], outline=GOLD, width=4)
        draw_kernel(dr, im, kx, ky, cell, K_DEMO)
        text_a(im, (gx, gy - 34), "The picture — already all there", f_sm, MUT, 1.0)
        panel_box(dr, [640, 180, 1180, 552])
        text_a(im, (910, 224), "Multiply each neighbor", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (910, 258), "by the weight on top of it", f_lab, FG, 1.0, anchor="mm")
        if t >= A[6]:
            a = ease((t - A[6]) / 0.6)
            text_a(im, (910, 330), "Add everything up", f_lab, FG, a, anchor="mm")
            text_a(im, (910, 402), "One Sum — The New Pixel", f_big, GOLD, a, anchor="mm")
            dr.rectangle([872, 448, 948, 524], fill=(214, 178, 92), outline=GOLD, width=3)
        if t >= A[7]:
            text_a(im, (W / 2, 640), "Then the grid slides one pixel over — and does it again",
                   f_lab, FG, ease((t - A[7]) / 0.6), anchor="mm")
        return im
    # ---- the slide, everywhere ----
    pr = _plate("plate-texture.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[8]) / 0.8))
    text_a(im, (110, 84), "Same Grid, Same Weights, Everywhere", f_big, FG,
           ease((t - A[8]) / 0.6))
    gx, gy, cell = 466, 240, 58
    draw_patch(dr, gx, gy, cell, STEP)
    pos = (t - A[8]) * 0.8
    ci = int(pos) % 3
    xoff = (ci + ease(pos - int(pos))) * cell
    kx = gx + int(min(xoff, 3 * cell))
    dr.rectangle([kx, gy + cell, kx + 3 * cell, gy + 4 * cell], outline=GOLD, width=4)
    draw_kernel(dr, im, kx, gy + cell, cell, K_DEMO)
    w_conv = word_start(1, 10, 6)   # "convolution"
    if t >= w_conv:
        _chip(im, dr, (856, 470, 1206, 558), "Convolution Matrix",
              "Also called a mask", ease((t - w_conv) / 0.6))
    if t >= A[11]:
        _paste_band(im, ease((t - A[11]) / 0.6))
        _band_fit(im, 610, "Choosing the weights chooses what the machine does",
                  ease((t - A[11]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — The Slide, Step by Step
# ==================================================================
P3 = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]
P4 = [[10, 20, 30, 35], [40, 50, 60, 65], [70, 80, 90, 95]]
K_STEP = [["0", "1", "0"], ["1", "2", "1"], ["0", "1", "0"]]

def _patch_vals(dr, im, x, y, cell, pix, font_size=22):
    for r, row in enumerate(pix):
        for c, v in enumerate(row):
            g = int(v * 2.2)
            dr.rectangle([x + c * cell, y + r * cell, x + (c + 1) * cell,
                          y + (r + 1) * cell], fill=(g, int(g * 0.96), int(g * 0.88)),
                         outline=EDGE, width=1)
            text_a(im, (x + c * cell + cell / 2, y + r * cell + cell / 2),
                   str(v), F(FB, font_size), (16, 16, 20), 1.0, anchor="mm")

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (110, 84), "One Stop of the Slide", f_big, FG, hdr_gate(t))
        if t < A[1]:
            _patch_vals(dr, im, 140, 210, 84, P3)
            arrow(dr, (420, 330), (760, 330), fill=GOLD, width=4, head=14)
            text_a(im, (590, 290), "Parks on the pixel", f_sm, GOLD, 1.0, anchor="mm")
            draw_kernel(dr, im, 790, 210, 84, K_STEP)
            text_a(im, (140, 500), "Input pixels", f_sm, MUT, 1.0)
            text_a(im, (790, 500), "The kernel", f_sm, MUT, 1.0)
            return im
        # parked: kernel over the patch, origin on the center
        _patch_vals(dr, im, 140, 210, 84, P3)
        draw_kernel(dr, im, 140, 210, 84, K_STEP, hi=(1, 1))
        dr.ellipse([140 + 84 + 14, 210 + 84 + 14, 140 + 168 - 14, 210 + 168 - 14],
                   outline=CYAN, width=4)
        panel_box(dr, [560, 210, 1180, 462])
        w_org = word_start(2, 1, 7)   # "origin"
        text_a(im, (870, 262), "Origin", f_big, CYAN, ease((t - w_org) / 0.5) if t >= w_org else 0.0,
               anchor="mm")
        text_a(im, (870, 316), "The kernel's center parks on the pixel", f_sm, FG, 1.0, anchor="mm")
        text_a(im, (870, 352), "being replaced — corner weights land", f_sm, FG, 1.0, anchor="mm")
        text_a(im, (870, 388), "on the diagonal neighbors", f_sm, FG, 1.0, anchor="mm")
        return im
    if t < A[5]:
        # ---- the nine products, worked ----
        text_a(im, (110, 84), "Multiply Each Pair — Add the Nine Products", f_big, FG,
               ease((t - A[3]) / 0.6))
        slide = ease((t - A[4]) / 0.9) * 56 if t >= A[4] else 0.0
        _patch_vals(dr, im, 90, 200, 56, P4, font_size=17)
        draw_kernel(dr, im, 90 + int(slide), 200, 56, K_STEP, font_size=20)
        rows = [("20 × 1", "20"), ("40 × 1", "40"), ("50 × 2", "100"),
                ("60 × 1", "60"), ("80 × 1", "80"), ("Corners × 0", "0")]
        u = clamp((t - A[3]) / max(0.1, (A[4] - A[3])))
        nshow = int(u * len(rows) + 0.35)
        for i, (lhs, rhs) in enumerate(rows):
            if i >= nshow:
                break
            y = 200 + i * 52
            text_a(im, (520, y + 22), lhs, f_lab, FG, 1.0, anchor="lm")
            text_a(im, (760, y + 22), "=", f_lab, MUT, 1.0, anchor="mm")
            text_a(im, (830, y + 22), rhs, f_lab, GOLD, 1.0, anchor="lm")
        if t >= A[4]:
            a = ease((t - A[4]) / 0.6)
            dr.line([500, 520, 980, 520], fill=mix(BG, GOLD, a), width=3)
            text_a(im, (520, 566), "Sum = 300 — The New Pixel", f_big, GOLD, a)
            text_a(im, (90, 420), "Then everything repeats at the next pixel", f_sm, MUT, a)
        return im
    if t < A[7]:
        # ---- the flip honesty note ----
        text_a(im, (110, 84), "Strict Mathematics Flips the Grid First", f_big, FG,
               ease((t - A[5]) / 0.6))
        draw_kernel(dr, im, 150, 220, 76, [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"]])
        text_a(im, (150, 470), "The grid, as written", f_sm, MUT, 1.0)
        arrow(dr, (420, 330), (620, 330), fill=GOLD, width=4, head=14)
        text_a(im, (520, 282), "Flip", f_lab, GOLD, 1.0, anchor="mm")
        draw_kernel(dr, im, 660, 220, 76, [["9", "8", "7"], ["6", "5", "4"], ["3", "2", "1"]],
                    hi=(1, 1))
        text_a(im, (660, 470), "Flipped — left for right, top for bottom", f_sm, MUT, 1.0)
        if t >= A[6]:
            a = ease((t - A[6]) / 0.6)
            text_a(im, (110, 560), "Most image software skips the flip", f_lab, FG, a)
            w_cor = word_start(2, 6, 13)   # "correlation"
            if t >= w_cor:
                _chip(im, dr, (830, 520, 1180, 608), "Correlation",
                      "What the tools actually compute", ease((t - w_cor) / 0.6))
        return im
    if t < A[8]:
        text_a(im, (W / 2, 320), "For Symmetric Grids the Two Agree Exactly",
               f_big, GOLD, ease((t - A[7]) / 0.7), anchor="mm")
        text_a(im, (W / 2, 380), "Where they differ, the difference is a sign, not a substance",
               f_lab, FG, ease((t - A[7] - 0.4) / 0.7), anchor="mm")
        return im
    # ---- one pass per color channel ----
    text_a(im, (110, 84), "Once per Color Channel", f_big, FG, ease((t - A[8]) / 0.6))
    chans = [("Red — One Pass", (255, 92, 80), lambda v: (v, 30, 26)),
             ("Green — One Pass", (110, 220, 130), lambda v: (30, v, 34)),
             ("Blue — One Pass", (110, 150, 255), lambda v: (30, 38, v))]
    for i, (lab, col, tint) in enumerate(chans):
        x = 90 + i * 310
        for r in range(6):
            for c in range(6):
                v = STEP[r][c]
                dr.rectangle([x + c * 34, 190 + r * 34, x + (c + 1) * 34, 224 + r * 34],
                             fill=tint(v))
        dr.rectangle([x, 190, x + 204, 394], outline=EDGE, width=2)
        dr.rectangle([x + 34, 224, x + 136, 326], outline=col, width=3)
        text_a(im, (x + 102, 428), lab, f_sm, col, 1.0, anchor="mm")
        arrow(dr, (x + 102, 452), (640, 540), fill=MUT, width=2, head=8)
    dr.rectangle([596, 540, 684, 628], fill=(214, 178, 92), outline=GOLD, width=3)
    text_a(im, (640, 664), "Three sums recombine into the output pixel", f_lab, FG,
           ease((t - A[8] - 0.5) / 0.6), anchor="mm")
    return im


def _panel_caption(im, cx, y, s, alpha, size=19, max_w=520):
    """One panel's caption, centred at (cx, y) and shrunk until its
    ink fits max_w — it can never cross its panel's borders."""
    sz = size
    while sz > 12 and tw(F(FB, sz), s) > max_w:
        sz -= 1
    text_a(im, (cx, y), s, F(FB, sz), MUT, alpha, anchor="mm")


def _caption_fit(im, cx, y, s, alpha, size=21, max_w=264):
    """One small caption centred at (cx, y), shrunk (FR) until its
    ink fits max_w — used for the beat-4 border-answer panels, whose
    captions at full size ran wider than their 280 px panels and
    abutted each other across the panel borders (frame re-audit
    finding, Dec 30, 2026)."""
    sz = size
    while sz > 12 and tw(F(FR, sz), s) > max_w:
        sz -= 1
    text_a(im, (cx, y), s, F(FR, sz), MUT, alpha, anchor="mm")


# ==================================================================
# BEAT 3 — A Table of Small Grids
# ==================================================================
OUT_ID = apply_kernel(STEP, K_ID)
OUT_BOX = apply_kernel(STEP, K_BOX, norm=True)
OUT_SHARP = apply_kernel(STEP, K_SHARP)
OUT_EDGE = apply_kernel(STEP, K_EDGE)
CARDS = [
    ("Identity", K_ID, OUT_ID, 1, "Output is the input, unchanged"),
    ("Box Blur", K_BOX, OUT_BOX, 2, "The plain average of the neighborhood"),
    ("Sharpen", K_SHARP, OUT_SHARP, 3, "Edges get exaggerated"),
    ("Edge Kernel", K_EDGE, OUT_EDGE, 5, "Flat cancels to black — change lights up"),
]

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Four Grids, Four Behaviors", f_big, FG, hdr_gate(t))
    pos = [(55, 140), (655, 140), (55, 385), (655, 385)]
    for (name, k, out, ai, blurb), (x, y) in zip(CARDS, pos):
        if t < A[ai]:
            continue
        a = ease((t - A[ai]) / 0.6)
        panel_box(dr, [x, y, x + 570, y + 232], fill=mix(BG, PANEL, a),
                  edge=mix(BG, GOLD if ai in (1,) else EDGE, a))
        text_a(im, (x + 24, y + 20), name, f_lab, FG, a)
        draw_kernel(dr, im, x + 24, y + 62, 36,
                    [[str(v) for v in row] for row in k], alpha=a, font_size=19)
        if name == "Box Blur":
            # div-9 note sits beside the grid (vertically centred on
            # it), NOT on the caption line below (Dec 29 audit fix)
            text_a(im, (x + 161, y + 116), "÷ 9", f_lab, GOLD, a, anchor="mm")
        draw_patch(dr, x + 190, y + 66, 13, STEP)
        arrow(dr, (x + 282, y + 104), (x + 316, y + 104), fill=mix(BG, MUT, a), width=2, head=7)
        draw_patch(dr, x + 330, y + 66, 13, out)
        text_a(im, (x + 229, y + 160), "In", f_sm, MUT, a, anchor="mm")
        text_a(im, (x + 369, y + 160), "Out", f_sm, MUT, a, anchor="mm")
        # per-panel caption: centred on THIS panel's centre, shrunk
        # to fit inside the panel's own width (the old code centred
        # every caption on the frame centre via _band_fit, so the
        # left and right panels' captions ran into each other across
        # the border — Dec 29, 2026 audit fix)
        _panel_caption(im, x + 285, y + 210, blurb, a)
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 664, "Also in the table: Gaussian Blur and the Unsharp Mask get episodes of their own",
                  ease((t - A[7]) / 0.6), size=22)
    return im


# ==================================================================
# BEAT 4 — Keeping the Brightness, Minding the Border
# ==================================================================
NINTHS = [["1/9", "1/9", "1/9"], ["1/9", "1/9", "1/9"], ["1/9", "1/9", "1/9"]]
ONES = [["1", "1", "1"], ["1", "1", "1"], ["1", "1", "1"]]
FLAT = [[120] * 6 for _ in range(6)]
BLACK = [[0] * 6 for _ in range(6)]

def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (110, 84), "The Sum of the Weights", f_big, FG, hdr_gate(t))
        draw_kernel(dr, im, 472, 200, 112, ONES)
        if t >= A[1]:
            text_a(im, (W / 2, 600), "Sum = 9", f_big, GOLD, ease((t - A[1]) / 0.6),
                   anchor="mm")
        return im
    if t < A[3]:
        text_a(im, (110, 84), "Divide Every Weight by the Sum", f_big, FG,
               ease((t - A[2]) / 0.6))
        draw_kernel(dr, im, 150, 200, 84, ONES)
        arrow(dr, (430, 326), (620, 326), fill=GOLD, width=4, head=14)
        draw_kernel(dr, im, 660, 200, 84, NINTHS, font_size=24)
        w_norm = word_start(4, 2, 10)   # "normalization"
        if t >= w_norm:
            _chip(im, dr, (790, 480, 1140, 568), "Normalization",
                  "Average brightness preserved", ease((t - w_norm) / 0.6))
        w_flat = word_start(4, 2, 15)   # "preserves"
        if t >= w_flat:
            a = ease((t - w_flat) / 0.6)
            dr.rectangle([150, 500, 252, 602], fill=(120, 115, 105))
            arrow(dr, (262, 551), (330, 551), fill=mix(BG, MUT, a), width=2, head=8)
            dr.rectangle([340, 500, 442, 602], fill=(120, 115, 105))
            text_a(im, (296, 640), "Flat areas come out exactly as bright as they went in",
                   f_sm, FG, a, anchor="mm")
        return im
    if t < A[5]:
        # ---- the border problem ----
        # HARD gate (Dec 29, 2026, adapting the Dec 27 hdr_gate
        # pattern): the kernel grid's red top row used to strike
        # through this headline. The headline now owns the scene's
        # first HDR_CLEAR seconds ALONE (drawn at full alpha, no
        # fade), and the plate + grid are held back until it clears
        # (t >= A[3] + HDR_CLEAR) — the two never share a frame.
        if t < A[3] + HDR_CLEAR:
            text_a(im, (110, 84), "The Border — Cells over Pixels That Do Not Exist",
                   f_big, FG, 1.0)
            return im
        pr = _plate("plate-photo.mp4", tail_from=0.0)
        thumb = pr.frame(_pingpong(t, 0.45)).resize((640, 400)).convert("RGBA")
        im.alpha_composite(thumb, (320, 170))
        dr = ImageDraw.Draw(im)
        dr.rectangle([320, 170, 960, 570], outline=FG, width=3)
        cell = 64
        kx, ky = 320 - cell, 170 - cell
        for r in range(3):
            for c in range(3):
                x0, y0 = kx + c * cell, ky + r * cell
                outside = x0 < 320 or y0 < 170
                if outside:
                    dr.rectangle([x0, y0, x0 + cell, y0 + cell],
                                 fill=(120, 30, 26, 130), outline=RED, width=3)
                    dr.line([x0, y0, x0 + cell, y0 + cell], fill=RED, width=2)
                else:
                    dr.rectangle([x0, y0, x0 + cell, y0 + cell], outline=GOLD, width=3)
        text_a(im, (1000, 130), "Missing pixels", f_lab, RED, 1.0)
        return im
    if t < A[6]:
        # ---- four answers ----
        text_a(im, (110, 84), "Four Answers at the Border", f_big, FG,
               ease((t - A[5]) / 0.6))
        names = ["Extend", "Wrap", "Mirror", "Crop"]
        for i, nm in enumerate(names):
            x = 40 + i * 310
            panel_box(dr, [x, 190, x + 280, 520])
            text_a(im, (x + 140, 226), nm, f_lab, FG, 1.0, anchor="mm")
            cx, cy, cell = x + 84, 280, 28
            draw_patch(dr, cx, cy, cell, [[58, 62, 178, 184]] * 4)
            if nm == "Extend":
                dr.rectangle([cx - cell, cy, cx, cy + 4 * cell], fill=(58, 56, 50))
                dr.rectangle([cx, cy - cell, cx + 4 * cell, cy], fill=(58, 56, 50))
                _caption_fit(im, x + 140, 452, "Border pixels stretch outward", 1.0)
            elif nm == "Wrap":
                arrow(dr, (cx + 4 * cell + 8, cy + 30), (cx - 26, cy + 30), fill=CYAN, width=3, head=9)
                _caption_fit(im, x + 140, 452, "Around to the opposite side", 1.0)
            elif nm == "Mirror":
                draw_patch(dr, cx + 4 * cell + 6, cy, cell, [[184, 178, 62, 58]] * 4)
                _caption_fit(im, x + 140, 452, "The image mirrors at its edge", 1.0)
            else:
                dr.rectangle([cx + cell, cy + cell, cx + 3 * cell, cy + 3 * cell],
                             outline=GOLD, width=3)
                _caption_fit(im, x + 140, 452, "Output cropped to full cover", 1.0)
        return im
    if t < A[8]:
        # ---- cost: M x N vs. M + N ----
        text_a(im, (110, 84), "The Cost of a Grid", f_big, FG, ease((t - A[6]) / 0.6))
        text_a(im, (110, 190), "Full Grid", f_lab, FG, 1.0)
        dr.rectangle([110, 230, 110 + 900, 282], fill=(150, 60, 50))
        text_a(im, (1120, 256), "M × N", f_lab, GOLD, 1.0, anchor="mm")
        text_a(im, (110, 316), "Multiplications per pixel — big grids get expensive fast",
               f_sm, MUT, 1.0)
        if t >= A[7]:
            a = ease((t - A[7]) / 0.6)
            text_a(im, (110, 400), "Two Passes", f_lab, FG, a)
            dr.rectangle([110, 440, 110 + 300, 492], fill=mix(BG, (70, 130, 90), a))
            text_a(im, (460, 466), "M + N", f_lab, GOLD, a, anchor="mm")
            for i in range(5):
                dr.rectangle([700 + i * 44, 428, 700 + (i + 1) * 44, 464],
                             outline=mix(BG, CYAN, a), width=2)
                dr.rectangle([700, 480 + i * 36, 736, 480 + (i + 1) * 36],
                             outline=mix(BG, CYAN, a), width=2)
            text_a(im, (700, 400), "One horizontal pass, one vertical", f_sm, MUT, a)
            w_sep = word_start(4, 8, 8)   # "separable"
            if t >= w_sep:
                _chip(im, dr, (830, 560, 1180, 648), "Separable",
                      "The grid splits in two", ease((t - w_sep) / 0.6))
        return im
    pr = _plate("plate-photo.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_band(im, ease((t - A[9]) / 0.6))
    _band_fit(im, 610, "The most useful kernel of all is separable — and it is next",
              ease((t - A[9]) / 0.6))
    return im


if __name__ == "__main__":
    make_plate_photo()
    make_plate_texture()
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
