"""Animated clips for the Gamut Coverage episode — What is Gamut Coverage? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
Dec 20, 2026 (Ep93 of the 108-episode order, closing the
Measurement section). Four beats rendered at FULL segment length
(no looping in the build), 30 fps true unique frames, timed from
the ASR sentence anchors in timings.json. The cinematic display
plate carries the opening and the closing claim card; the rest is
genuinely diagrammatic and stays drawn. The chromaticity work uses
the series' own data: the CIE 1931 locus and primaries, and
Pointer's gamut boundary (Pointer 1980, via the colour library's
CCS_POINTER_GAMUT_BOUNDARY, as embedded in the DCI-P3 episode).
Coverage figures are TFTCentral's CIE 1931 xy calculations — sRGB
69.4%, DCI-P3 86.9%, Rec. 2020 99.9% of Pointer's gamut — with the
u'v' reading (85.5%) shown only as the diagram-dependence example,
exactly as the draft frames it.

PIL + numpy + stdlib only. Plates are read through the PlateReader
below and ping-ponged so there is no loop join.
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
TAIL_PAD = {1: 0.61, 2: 0.61, 3: 0.61}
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


def _fit_size(text, path, size, max_w):
    """Largest size <= `size` (floor 15) at which `text` fits max_w."""
    sz = size
    while sz > 15 and tw(F(path, sz), text) > max_w:
        sz -= 1
    return sz


def _fit_a(im, xy, s, path, size, col, alpha, max_w):
    """Left-anchored line, font shrunk until it fits max_w."""
    text_a(im, xy, s, F(path, _fit_size(s, path, size, max_w)), col, alpha)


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
               F(FB, _fit_size(title, FB, 30, max_w)), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               F(FR, _fit_size(sub, FR, 19, max_w)), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title,
               F(FB, _fit_size(title, FB, 32, max_w)), title_col, alpha,
               anchor="mm")



# ==================================================================
# Shared drawing helpers for this episode — the chromaticity
# diagram. Locus, primaries and Pointer's gamut boundary are the
# series' own data (Pointer 1980 via the colour library's
# CCS_POINTER_GAMUT_BOUNDARY, as embedded in the DCI-P3 episode);
# coverage percentages are TFTCentral's CIE 1931 xy calculations,
# the series' established figures.
# ==================================================================
def _fade(t, t0, d=0.6):
    return ease((t - t0) / d)


LOCUS = [(0.174, 0.005), (0.173, 0.005), (0.171, 0.005), (0.164, 0.011),
         (0.157, 0.018), (0.144, 0.030), (0.124, 0.058), (0.091, 0.133),
         (0.045, 0.295), (0.008, 0.538), (0.014, 0.750), (0.074, 0.834),
         (0.155, 0.806), (0.230, 0.754), (0.302, 0.692), (0.373, 0.625),
         (0.444, 0.555), (0.513, 0.487), (0.575, 0.424), (0.627, 0.373),
         (0.665, 0.335), (0.691, 0.308), (0.707, 0.293), (0.726, 0.274),
         (0.735, 0.265)]
SRGB = [(0.640, 0.330), (0.300, 0.600), (0.150, 0.060)]
P3 = [(0.680, 0.320), (0.265, 0.690), (0.150, 0.060)]
R2020 = [(0.708, 0.292), (0.170, 0.797), (0.131, 0.046)]
PTR = [(0.659, 0.316), (0.634, 0.351), (0.594, 0.391), (0.557, 0.427),
       (0.523, 0.462), (0.482, 0.491), (0.444, 0.515), (0.409, 0.546),
       (0.371, 0.558), (0.332, 0.573), (0.288, 0.584), (0.242, 0.576),
       (0.202, 0.530), (0.177, 0.454), (0.151, 0.389), (0.151, 0.330),
       (0.162, 0.295), (0.157, 0.266), (0.159, 0.245), (0.142, 0.214),
       (0.141, 0.195), (0.129, 0.168), (0.138, 0.141), (0.145, 0.129),
       (0.145, 0.106), (0.161, 0.094), (0.188, 0.084), (0.252, 0.104),
       (0.324, 0.127), (0.393, 0.165), (0.451, 0.199), (0.508, 0.226)]
OX, OY, SC = 330, 660, 700


def _contains(poly, xs, ys):
    """Vectorised point-in-polygon (ray casting), numpy only."""
    inside = np.zeros(xs.shape, dtype=bool)
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        with np.errstate(divide="ignore", invalid="ignore"):
            xint = (xj - xi) * (ys - yi) / (yj - yi) + xi
        cond = ((yi > ys) != (yj > ys)) & (xs < xint)
        inside ^= cond
        j = i
    return inside



def _P(x, y):
    return (OX + x * SC, OY - y * SC)


def _xy2rgb(x, y):
    if y < 1e-6:
        return (0, 0, 0)
    X = x / y
    Y = 1.0
    Z = (1 - x - y) / y
    r = 3.2406 * X - 1.5372 * Y - 0.4986 * Z
    g = -0.9689 * X + 1.8758 * Y + 0.0415 * Z
    b = 0.0557 * X - 0.2040 * Y + 1.0570 * Z
    m = max(r, g, b, 1e-6)
    r, g, b = r / m, g / m, b / m
    return tuple(int(255 * max(0.0, c) ** (1 / 2.2)) for c in (r, g, b))


_BASE = None


def _base_chroma():
    global _BASE
    if _BASE is not None:
        return _BASE
    arr = np.zeros((H, W, 3), dtype=np.uint8)
    arr[:] = BG
    xs = np.arange(W, dtype=float)
    gx = (xs - OX) / SC
    for j in range(H):
        yy = (OY - j) / SC
        ys = np.full(W, yy)
        inside = _contains(LOCUS, gx, ys)
        for i in np.where(inside)[0]:
            arr[j, i] = _xy2rgb(gx[i], yy)
    _BASE = Image.fromarray(arr).convert("RGBA")
    return _BASE


def _tri(dr, pts, col, a, width=3, fill_a=0.0):
    pp = [_P(x, y) for x, y in pts]
    if fill_a > 0:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).polygon(pp, fill=col + (int(70 * fill_a * a),))
        return ov
    dr.line(pp + [pp[0]], fill=mix(BG, col, a), width=width, joint="curve")
    return None


def _ptr_poly(dr, a, col=FG, width=5):
    pp = [_P(x, y) for x, y in PTR]
    dr.line(pp + [pp[0]], fill=mix(BG, col, a), width=width, joint="curve")


# ==================================================================
# BEAT 1 — The Percentage on the Box
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    if t < A[3]:
        pr = _plate("plate-display.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        _paste_band(im, ease(t / 0.8))
        if t < A[1]:
            _chip(im, dr, (430, 90, 850, 186), "100% DCI-P3", "— the claim on the box",
                  ease(t / 0.8))
        else:
            text_a(im, (W / 2, 636), "100% of what — measured how — against which shape?",
                   f_lab, GOLD, _fade(t, A[1]), anchor="mm")
        return im
    im.paste(_base_chroma(), (0, 0))
    dr = ImageDraw.Draw(im)
    a = _fade(t, A[3])
    _ptr_poly(dr, a * 0.55, col=MUT, width=5)
    if t >= A[4]:
        ov = _tri(dr, SRGB, CYAN, _fade(t, A[4]), fill_a=1.0)
        if ov is not None:
            im.alpha_composite(ov)
            dr = ImageDraw.Draw(im)
        _tri(dr, SRGB, CYAN, _fade(t, A[4]))
        s = "A gamut: the triangle of its primaries"
        text_a(im, (1255, 120), s, F(FB, _fit_size(s, FB, 25, 555)), FG,
               _fade(t, A[4]), anchor="rm")
    if t >= A[5]:
        s = "Coverage: how much of a reference shape falls inside"
        text_a(im, (1255, 170), s, F(FR, _fit_size(s, FR, 20, 555)), MUT,
               _fade(t, A[5]), anchor="rm")
    if t >= A[8]:
        qs = ["The diagram it is drawn on", "Area — or volume",
              "Coverage — not overlap"]
        y = 396
        for i, q in enumerate(qs):
            _chip(im, dr, (790, y, 1210, y + 62), q, "",
                  _fade(t, A[8], 0.3 + i * 0.3))
            y += 74
    if t >= A[10]:
        _paste_band(im, _fade(t, A[10]))
        text_a(im, (W / 2, 636), "A summary with the conditions stripped off",
               f_lab, GOLD, _fade(t, A[10]), anchor="mm")
    return im


# ==================================================================
# BEAT 2 — Pointer's Gamut: The Colors That Actually Exist
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    im.paste(_base_chroma(), (0, 0))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    _fit_a(im, (820, 84), "Pointer's gamut (1980)", FB, 32, FG,
           _fade(t, A[0]), 440)
    _fit_a(im, (820, 126), "Thousands of real surfaces, measured", FR, 20,
           MUT, _fade(t, A[0]), 440)
    if t >= A[1]:
        # the measured samples appear inside the boundary
        rng = np.random.default_rng(11)
        cand = rng.random((2600, 2))
        cand[:, 0] = 0.10 + cand[:, 0] * 0.60
        cand[:, 1] = 0.05 + cand[:, 1] * 0.55
        inside = _contains(PTR, cand[:, 0], cand[:, 1])
        pts = cand[inside]
        n_show = int(len(pts) * clamp((t - A[1]) / 3.0))
        for (x, y) in pts[:n_show]:
            px, py = _P(x, y)
            c = _xy2rgb(x, y)
            dr.ellipse([px - 2, py - 2, px + 2, py + 2], fill=c)
    if t >= A[2]:
        _ptr_poly(dr, _fade(t, A[2]), col=FG, width=5)
    if t >= A[3]:
        _fit_a(im, (820, 190), "Not a triangle — an irregular blob", FB, 25,
               GOLD, _fade(t, A[3]), 440)
        _fit_a(im, (820, 228), "Wide in cyans and greens,", FR, 20, MUT,
               _fade(t, A[3]), 440)
        _fit_a(im, (820, 256), "pinched in reds", FR, 20, MUT,
               _fade(t, A[3]), 440)
    rows = [(A[4], SRGB, CYAN, "sRGB", "69.4%"),
            (A[5], P3, GOLD, "DCI-P3", "86.9%"),
            (A[6], R2020, GREEN, "Rec. 2020", "99.9%")]
    y = 330
    for t0, tri, col, lab, pct in rows:
        if t >= t0:
            a = _fade(t, t0)
            ov = _tri(dr, tri, col, a, fill_a=0.8)
            if ov is not None:
                im.alpha_composite(ov)
                dr = ImageDraw.Draw(im)
            _tri(dr, tri, col, a)
            _fit_a(im, (820, y), f"{lab} — covers {pct} of Pointer's gamut",
                   FB, 25, col, a, 440)
            y += 46
    if t >= A[4]:
        _fit_a(im, (820, 300),
               "Calculated in the CIE 1931 xy diagram (TFTCentral)",
               FR, 20, MUT, _fade(t, A[4]), 440)
    if t >= A[8]:
        _paste_band(im, _fade(t, A[8]))
        _band_fit(im, 636,
                  "Nearly a third of the world's colors sit outside sRGB",
                  _fade(t, A[8]), size=25)
    if t >= A[10]:
        text_a(im, (W / 2, 678), "Now for the three ways it can mislead",
               f_sm, GOLD, _fade(t, A[10]), anchor="mm")
    return im


# ==================================================================
# BEAT 3 — Area, Volume, and the Diagram You Choose
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 20)
    if t < A[4]:
        text_a(im, (110, 84), "First: the flat diagram lies by omission",
               f_big, FG, _fade(t, A[0]))
        if t >= A[1]:
            text_a(im, (110, 128), "The xy chart shows chromaticity only — brightness stripped out",
                   f_sm, MUT, _fade(t, A[1]))
        if t >= A[2]:
            a = _fade(t, A[2])
            # a gamut solid: triangles stacked over lightness, drawn
            # in oblique projection on the right of the frame
            cx, base_y = 800, 560
            for i, (yy, sc) in enumerate(((0, 0.25), (90, 0.62), (180, 0.88),
                                          (270, 0.62), (360, 0.25))):
                pts = [(cx + (px - 0.35) * 560 * sc, base_y - yy - (py - 0.4) * 300 * sc)
                       for px, py in SRGB]
                col = mix(BG, CYAN, a * (0.35 + 0.13 * i))
                dr.line(pts + [pts[0]], fill=col, width=3, joint="curve")
            for px, py in SRGB:
                x0 = cx + (px - 0.35) * 560 * 0.88
                y0 = base_y - 180 - (py - 0.4) * 300 * 0.88
                x1 = cx + (px - 0.35) * 560 * 0.25
                dr.line([x0, y0, x1, base_y - 360 - (py - 0.4) * 300 * 0.25],
                        fill=mix(BG, CYAN, a * 0.4), width=2)
            text_a(im, (cx, 640), "A gamut is a three-dimensional solid",
                   f_lab, FG, a, anchor="mm")
            _tri(dr, SRGB, CYAN, a)
            text_a(im, (300, 640), "The flat triangle", f_lab, MUT, a,
                   anchor="mm")
        if t >= A[3]:
            text_a(im, (W / 2, 130), "", f_sm, MUT, 0)
            text_a(im, (110, 640), "", f_sm, MUT, 0)
        return im
    if t < A[7]:
        text_a(im, (110, 84), "Second: the diagram itself is not neutral",
               f_big, FG, _fade(t, A[4]))
        if t >= A[5]:
            a = _fade(t, A[5])
            text_a(im, (200, 200), "CIE 1931 xy", f_lab, FG, a)
            text_a(im, (200, 240), "Stretches the greens, crushes the blues",
                   f_sm, MUT, a)
            text_a(im, (760, 200), "CIE 1976 u'v'", f_lab, FG, a)
            text_a(im, (760, 240), "Drawn to be more even", f_sm, MUT, a)
            _chip(im, dr, (170, 330, 590, 440), "DCI-P3 over Pointer — 86.9%",
                  "in xy", a)
            _chip(im, dr, (690, 330, 1110, 440), "DCI-P3 over Pointer — 85.5%",
                  "in u'v'", a)
        if t >= A[6]:
            text_a(im, (W / 2, 540), "Same display, same reference — two honest numbers",
                   f_lab, GOLD, _fade(t, A[6]), anchor="mm")
            text_a(im, (W / 2, 582), "Differing by the map projection", f_sm, MUT,
                   _fade(t, A[6]), anchor="mm")
        return im
    text_a(im, (110, 84), "Third: coverage is not overlap", f_big, FG,
           _fade(t, A[7]))
    a = _fade(t, A[7])
    _ptr_poly(dr, a, col=MUT, width=5)
    ov = _tri(dr, P3, GOLD, a, fill_a=0.9)
    if ov is not None:
        im.alpha_composite(ov)
        dr = ImageDraw.Draw(im)
    _tri(dr, P3, GOLD, a)
    text_a(im, (1255, 130), "The reference shape", f_sm, MUT, a,
           anchor="rm")
    text_a(im, (1255, 162), "The device triangle — bulging outside it",
           f_sm, GOLD, a, anchor="rm")
    if t >= A[9]:
        text_a(im, (W / 2, 660), "Coverage counts what is inside — it is silent about what is outside",
               f_lab, FG, _fade(t, A[9]), anchor="mm")
    return im


# ==================================================================
# BEAT 4 — Reading the Claim Like a Measurement
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 20)
    if t < A[2]:
        pr = _plate("plate-display.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        a = _fade(t, A[0])
        box = (290, 180, 990, 480)
        panel_box(dr, box, fill=mix(BG, PANEL, a), edge=mix(BG, GOLD, a))
        text_a(im, (640, 240), "“100% DCI-P3”", F(FB, 40), GOLD, a, anchor="mm")
        rows = [(A[1], "Reference — the P3 triangle's area"),
                (A[1], "Diagram — CIE 1931 xy"),
                (A[1], "Method — the manufacturer's own test")]
        y = 306
        for t0, r in rows:
            text_a(im, (640, y), r, f_lab, FG, _fade(t, t0, 0.9), anchor="mm")
            y += 48
        text_a(im, (640, 452), "Against Pointer's real surfaces, that perfect score is 86.9%",
               f_sm, MUT, a, anchor="mm")
        return im
    if t < A[5]:
        text_a(im, (110, 84), "Every measurement in this section is conditional",
               f_big, FG, _fade(t, A[2]))
        if t >= A[3]:
            chips = ["A Delta E — under one light", "A PSNR — on one picture",
                     "A match — for one observer"]
            x = 60
            for i, c in enumerate(chips):
                _chip(im, dr, (x, 260, x + 370, 356), c, "",
                      _fade(t, A[3], 0.4 + i * 0.25))
                x += 395
        if t >= A[4]:
            text_a(im, (W / 2, 470),
                   "The honest number travels with its reference, its diagram and its method",
                   f_lab, FG, _fade(t, A[4]), anchor="mm")
        return im
    text_a(im, (W / 2, 270), "Not with better numbers — with the habit of asking",
           f_big, FG, _fade(t, A[5]), anchor="mm")
    text_a(im, (W / 2, 322), "what was measured, in what space, under whose light, for whose eyes",
           f_lab, MUT, _fade(t, A[5]), anchor="mm")
    if t >= A[6]:
        text_a(im, (W / 2, 450), "Color is complicated.", F(FB, 40), GOLD,
               _fade(t, A[6]), anchor="mm")
    if t >= A[7]:
        text_a(im, (W / 2, 512), "Measured carefully — and read suspiciously — it is at least honestly complicated",
               f_lab, FG, _fade(t, A[7]), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
