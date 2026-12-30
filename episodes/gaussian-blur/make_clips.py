"""Gaussian Blur clips: cinematic plates (lake/road, reused series plates) with real Gaussian processing (PIL/numpy) plus genuinely diagrammatic drawings: the bell over the pixel grid, box-vs-bell profiles and frequency responses, separable two-pass demo, and the blur jobs. The integer 3x3 grid is labelled an approximation (draft flag)."""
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
TAIL_PAD = {1: 0.48, 2: 0.57, 3: 0.48}
HDR_CLEAR = 3.0

def hdr_gate(t):
    """Header-pill gate (Dec 27 mechanism, applied Dec 30, 2026):
    beat-start headlines stay hidden until the build_umbrella header
    pill has faded (gone by 2.9 s), then ramp in over 0.6 s."""
    return ease((t - HDR_CLEAR) / 0.6)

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


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    max_w = (box[2] - box[0]) - 20
    if sub:
        ts = 30
        while ts > 12 and tw(F(FB, ts), title) > max_w:
            ts -= 1
        ss = 19
        while ss > 10 and tw(F(FR, ss), sub) > max_w:
            ss -= 1
        text_a(im, (cx, box[1] + 34), title, F(FB, ts), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, F(FR, ss), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        ts = 32
        while ts > 12 and tw(F(FB, ts), title) > max_w:
            ts -= 1
        text_a(im, (cx, cy), title, F(FB, ts), title_col, alpha, anchor="mm")


# ==================================================================
import sys as _sys
_sys.path.insert(0, HERE)
import panels as _panels
from PIL import ImageFilter as _IF

def W_(idx, s, word, occ=0):
    """Word index of `word` (occurrence occ) in DISPLAY sentence s of beat idx."""
    toks = _panels.DISPLAY[idx - 1].split(". ")[s].split() if False else _panels.split_sentences(_panels.DISPLAY[idx - 1])[s].split()
    hits = [i for i, t in enumerate(toks) if t.strip(",;:—-.!?\"").lower() == word.lower()]
    return word_start(idx, s, hits[occ])

def _blur_np(a, sigma, axis=None):
    """Gaussian blur of a float array (H,W,3) in 0..1. 2D case uses
    PIL's C GaussianBlur (fast); the 1D case uses a tap loop."""
    if sigma <= 0.05:
        return a
    if axis is None:
        img = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), "RGB")
        return np.asarray(img.filter(_IF.GaussianBlur(radius=float(sigma)))).astype(np.float32) / 255.0
    r = max(1, int(3 * sigma))
    x = np.arange(-r, r + 1)
    k = np.exp(-(x ** 2) / (2 * sigma * sigma)); k /= k.sum()
    pad = [(0, 0)] * a.ndim; pad[axis] = (r, r)
    pp = np.pad(a, pad, mode="edge")
    res = np.zeros_like(a)
    for j, wgt in enumerate(k):
        sl = [slice(None)] * a.ndim
        sl[axis] = slice(j, j + a.shape[axis])
        res += wgt * pp[tuple(sl)]
    return res

_PCACHE = {}

def _plate_arr(name, t, rate=0.45, sigma=0.0, axis=None):
    """Plate frame as float array, with a small uint8 cache: the
    ping-ponged source repeats for several output frames at a time,
    so the (expensive) blur is paid once per source frame, not once
    per output frame. Cache capped at 48 entries (~130 MB)."""
    pr = _plate(name, tail_from=0.0)
    src_t = _pingpong(t, rate)
    idx = max(0, min(pr.n - 1, int(round(src_t * pr.fps))))
    key = (name, idx, round(float(sigma), 1), axis)
    if key in _PCACHE:
        return _PCACHE[key].astype(np.float32) / 255.0
    img = pr.frame(src_t).convert("RGB")
    a = np.asarray(img).astype(np.float32) / 255.0
    if sigma > 0.05:
        a = _blur_np(a, sigma, axis=axis)
    if len(_PCACHE) > 48:
        _PCACHE.clear()
    _PCACHE[key] = (np.clip(a, 0, 1) * 255).astype(np.uint8)
    return a

def _to_img(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")

def _bell_pts(cx, base, amp, sigma_px, n=160, span=520):
    xs = np.linspace(cx - span / 2, cx + span / 2, n)
    ys = base - amp * np.exp(-((xs - cx) ** 2) / (2 * sigma_px ** 2))
    return list(zip(xs, ys))

# ==================================================================
# BEAT 1 — The Bell Over the Pixel
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        u = clamp(t / max(0.1, A[2])) if t < A[1] else 1.0
        if t >= A[1]:
            a = _plate_arr("plate-lake.mp4", t, sigma=1.0 + 3.0 * clamp((t - A[1]) / 2.0))
        else:
            a = _plate_arr("plate-lake.mp4", t)
        im.paste(_to_img(a), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        if t < A[1]:
            text_a(im, (110, 84), "The Box Blur — Every Neighbor Gets the Same Vote", f_big, FG, ease(t / 0.8) * hdr_gate(t))
        else:
            text_a(im, (110, 84), "The Gaussian Weights the Vote by Distance", f_big, FG, ease((t - A[1]) / 0.6))
        w_g = W_(1, 1, "Gaussian")
        if t >= w_g:
            _chip(im, dr, (850, 128, 1200, 216), "Gaussian Function", "The bell curve", ease((t - w_g) / 0.6))
        w_gauss = W_(1, 1, "Gauss")
        if t >= w_gauss:
            _chip(im, dr, (70, 128, 420, 216), "Carl Friedrich Gauss", "The curve bears his name", ease((t - w_gauss) / 0.6))
        return im
    dr = ImageDraw.Draw(im)
    # pixel grid 3x3 with weight shading
    gx, gy, cell = 470, 190, 110
    weights = [[1, 2, 1], [2, 4, 2], [1, 2, 1]]
    show_nums = t >= A[7]
    for r in range(3):
        for c in range(3):
            wgt = weights[r][c]
            col = mix(BG, GOLD, 0.12 + 0.16 * wgt)
            dr.rounded_rectangle([gx + c * cell, gy + r * cell, gx + (c + 1) * cell - 6, gy + (r + 1) * cell - 6], 10, fill=col, outline=EDGE, width=2)
            if show_nums:
                text_a(im, (gx + c * cell + cell / 2 - 3, gy + r * cell + cell / 2), str(wgt), F(FB, 44), FG, ease((t - A[7]) / 0.5), anchor="mm")
    if show_nums:
        text_a(im, (gx + 3 * cell + 60, gy + cell + 40), "÷ 16", F(FB, 40), GOLD, ease((t - A[7]) / 0.5), anchor="lm")
    # the bell over the grid
    if A[4] <= t < A[5]:
        sig = 95 - 45 * ease((t - A[4]) / max(0.1, A[5] - A[4]))
    elif A[5] <= t < A[6]:
        sig = 50 + 95 * ease((t - A[5]) / max(0.1, A[6] - A[5]))
    elif t >= A[6]:
        sig = 145 - 50 * ease((t - A[6]) / 1.2)
    else:
        sig = 95
    pts = _bell_pts(640, 640, 300, sig)
    dr.line(pts, fill=CYAN, width=5)
    dr.line([110, 640, 1170, 640], fill=MUT, width=2)
    text_a(im, (110, 84), "A Low Hill Parked Over the Pixel", f_big, FG, ease((t - A[2]) / 0.6))
    w_sig = W_(1, 4, "sigma")
    if t >= w_sig:
        _chip(im, dr, (950, 96, 1210, 184), "Sigma", "One number sets the width", ease((t - w_sig) / 0.6))
    if t >= A[6]:
        for sgn in (-1, 1):
            x = 640 + sgn * 3 * sig
            if 120 < x < 1160:
                dr.line([x, 470, x, 640], fill=RED, width=3)
        text_a(im, (640, 686), "Cut Off Beyond About Three Sigma — Weights Scaled to Sum to One", f_sm, FG, ease((t - A[6]) / 0.6), anchor="mm")
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "That Little Grid Is the Bell, Sampled — an Approximation of the Exact Gaussian", ease((t - A[8]) / 0.6))
    return im

# ==================================================================
# BEAT 2 — Why the Bell Beats the Box
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if A[4] <= t < A[7]:
        # frequency domain: box = sinc with ripples, gaussian = gaussian
        text_a(im, (110, 84), "A Blur Is a Low-Pass Filter", f_big, FG, ease((t - A[4]) / 0.6))
        x0, x1, y0, y1 = 170, 1110, 560, 200
        dr.line([x0, y0, x1, y0], fill=MUT, width=2); dr.line([x0, y0, x0, y1], fill=MUT, width=2)
        xs = np.linspace(0, 4 * np.pi, 300)
        sinc = np.sin(xs) / np.where(xs == 0, 1, xs); sinc[0] = 1.0
        pts = [(x0 + (x1 - x0) * i / 299, y0 - (y0 - y1) * 0.92 * v) for i, v in enumerate(sinc)]
        dr.line(pts, fill=RED, width=4)
        g = np.exp(-(np.linspace(0, 3.2, 300) ** 2) / 2)
        pts2 = [(x0 + (x1 - x0) * i / 299, y0 - (y0 - y1) * 0.92 * v) for i, v in enumerate(g)]
        dr.line(pts2, fill=CYAN, width=4)
        text_a(im, (x1 - 10, y1 + 16), "Box — Ripples", f_lab, RED, 1.0, anchor="rm")
        text_a(im, (x0 + 300, y1 + 52), "Gaussian — Another Gaussian, No Ripples", f_lab, CYAN, ease((t - A[5]) / 0.6) if t >= A[5] else 0.0, anchor="lm")
        w_lp = W_(2, 4, "low-pass")
        if t >= w_lp:
            _chip(im, dr, (880, 96, 1210, 184), "Low-Pass Filter", "Slow changes pass, fast ones go", ease((t - w_lp) / 0.6))
        if t >= A[6]:
            _band_fit(im, 640, "Sharp-Edged Filters Ring — the Gaussian Never Rings", ease((t - A[6]) / 0.6))
        return im
    if t >= A[7]:
        # edge mixing: two halves, boundary blurs
        u = ease((t - A[7]) / 2.0) if t < A[8] else 1.0
        key = ("edgemix", round(2 + 26 * u, 1))
        if key in _PCACHE:
            a = _PCACHE[key].astype(np.float32) / 255.0
        else:
            a = np.zeros((H, W, 3), dtype=np.float32)
            a[:, :640] = (0.55, 0.16, 0.10); a[:, 640:] = (0.10, 0.25, 0.55)
            a = _blur_np(a, 2 + 26 * u)
            _PCACHE[key] = (np.clip(a, 0, 1) * 255).astype(np.uint8)
        im.paste(_to_img(a), (0, 0)); dr = ImageDraw.Draw(im)
        _paste_top_band(im, 1.0)
        text_a(im, (110, 84), "Parked Across an Edge, the Hill Still Mixes Both Sides", f_big, FG, ease((t - A[7]) / 0.6))
        if t >= A[8]:
            _paste_band(im, ease((t - A[8]) / 0.6))
            _band_fit(im, 610, "The Filter That Refuses to Mix Them Closes This Section", ease((t - A[8]) / 0.6))
        return im
    # opening: box profile vs bell profile
    text_a(im, (110, 84), "Equal Weights Leave Fingerprints", f_big, FG, ease(t / 0.8) * hdr_gate(t))
    for cx, title, col in [(330, "Box", RED), (950, "Gaussian", CYAN)]:
        panel_box(dr, [cx - 250, 170, cx + 250, 580])
        text_a(im, (cx, 200), title, f_lab, col, 1.0, anchor="mm")
        if col == RED:
            dr.rectangle([cx - 170, 300, cx + 170, 470], outline=RED, width=5)
            dr.line([cx - 170, 300, cx + 170, 300], fill=RED, width=5)
        else:
            dr.line(_bell_pts(cx, 470, 170, 95), fill=CYAN, width=5)
        dr.line([cx - 190, 470, cx + 190, 470], fill=MUT, width=2)
    if t >= A[2]:
        text_a(im, (330, 520), "Full Say — Then Zero, at the Edge", f_sm, FG, ease((t - A[2]) / 0.6), anchor="mm")
    if t >= A[3]:
        text_a(im, (950, 520), "Influence Fades Continuously", f_sm, FG, ease((t - A[3]) / 0.6), anchor="mm")
        _band_fit(im, 640, "Detail Dissolved, Not Diced — Like a Translucent Screen", ease((t - A[3]) / 0.6))
    return im

# ==================================================================
# BEAT 3 — Two Passes, Not One
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if A[3] <= t < A[6]:
        # separable demo on the lake plate
        stage = 0 if t < A[4] else (1 if t < (A[4] + (A[5] - A[4]) * 0.45) else 2)
        if stage == 1:
            a = _plate_arr("plate-lake.mp4", t, sigma=3.0, axis=1)
        elif stage == 2:
            a = _plate_arr("plate-lake.mp4", t, sigma=3.0)
        else:
            a = _plate_arr("plate-lake.mp4", t)
        im.paste(_to_img(a), (0, 0)); dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[3]) / 0.6))
        labs = ["The Two-Dimensional Gaussian", "Pass One — Blur Every Row", "Pass Two — Blur Every Column: Identical"]
        text_a(im, (110, 84), labs[stage], f_big, FG, 1.0)
        if t >= A[4]:
            _paste_band(im, ease((t - A[4]) / 0.6))
            _band_fit(im, 610, "49 + 49 Multiplications — Instead of About Twenty-Four Hundred", ease((t - A[4]) / 0.6))
        w_sep = W_(3, 5, "separable")
        if t >= w_sep:
            _chip(im, dr, (900, 128, 1210, 216), "Separable", "The kernel splits by axis", ease((t - w_sep) / 0.6))
        return im
    if t >= A[6]:
        text_a(im, (110, 84), "Two Bookkeeping Gifts", f_big, FG, ease((t - A[6]) / 0.6))
        if t < A[8]:
            # pythagorean triangle 6-8-10
            x, y, s = 340, 520, 52
            dr.polygon([(x, y), (x + 8 * s, y), (x + 8 * s, y - 6 * s)], outline=FG, width=4)
            text_a(im, (x + 4 * s, y + 34), "8", f_lab, FG, 1.0, anchor="mm")
            text_a(im, (x + 8 * s + 30, y - 3 * s), "6", f_lab, FG, 1.0, anchor="mm")
            text_a(im, (x + 3 * s, y - 3 * s - 26), "10", f_lab, GOLD, 1.0, anchor="mm")
            _band_fit(im, 640, "A Blur of Six, Then Eight, Equals a Single Blur of Ten", ease((t - A[7]) / 0.6) if t >= A[7] else 0.0)
        else:
            # sigma slider
            panel_box(dr, [240, 260, 1040, 430])
            dr.line([320, 345, 960, 345], fill=MUT, width=6)
            kx = 320 + 640 * (0.5 + 0.3 * math.sin(t * 0.5))
            dr.ellipse([kx - 22, 323, kx + 22, 367], fill=GOLD, outline=FG, width=3)
            text_a(im, (640, 300), "Sigma", f_lab, GOLD, 1.0, anchor="mm")
            _band_fit(im, 560, "One Dial — Sigma — Is the Entire User Interface", ease((t - A[8]) / 0.6))
        return im
    # opening: the cost grid
    text_a(im, (110, 84), "A Wide Gaussian Sounds Expensive", f_big, FG, ease(t / 0.8) * hdr_gate(t))
    gx, gy, cell = 375, 170, 11
    for r in range(49):
        for c in range(49):
            if (r * 49 + c) % 3 == 0:
                dr.point((gx + c * cell, gy + r * cell), fill=MUT)
    dr.rectangle([gx - 8, gy - 8, gx + 49 * cell + 8, gy + 49 * cell + 8], outline=EDGE, width=2)
    if t >= A[1]:
        _band_fit(im, 664, "Sigma of Eight: 49 Cells Across — 49 × 49 ≈ 2,400 Multiplications per Pixel", ease((t - A[1]) / 0.6))
    if t >= A[2]:
        text_a(im, (W / 2, 120), "The Rescue Is the Bell's Neatest Trick", f_lab, GOLD, ease((t - A[2]) / 0.6), anchor="mm")
    return im

# ==================================================================
# BEAT 4 — Where the Blur Earns Its Keep
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        a = _plate_arr("plate-lake.mp4", t)
        rng = np.random.default_rng(int(t * 30) + 7)
        noise = (rng.random((360, 640, 1)).astype(np.float32) - 0.5) * 0.34
        noise = np.repeat(np.repeat(noise, 2, axis=0), 2, axis=1)
        u = clamp((t - (A[1] if len(A) > 1 else 1.0)) / 3.0) if t >= A[1] else 0.0
        a = _blur_np(a + noise * (1 - u), 0.5 + 2.5 * u)
        im.paste(_to_img(a), (0, 0)); dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "The Standard Noise Reducer" if t >= A[1] else "The Default Blur of Image Software", f_big, FG, ease(t / 0.8) * hdr_gate(t))
        return im
    if t < A[3]:
        bl = _plate_arr("plate-lake.mp4", t, sigma=2.0)
        im.paste(_to_img(bl), (0, 0)); dr = ImageDraw.Draw(im)
        _paste_top_band(im, 1.0)
        text_a(im, (110, 84), "Blurred First — Measured Second", f_big, FG, ease((t - A[2]) / 0.6))
        u = ease((t - A[2] - 1.0) / 2.0)
        if u > 0:
            edges = np.asarray(Image.fromarray((bl * 255).astype(np.uint8)).filter(_IF.FIND_EDGES)).astype(np.float32) / 255.0
            comp = np.clip(bl + edges * u * 1.4, 0, 1)
            im.paste(_to_img(comp), (0, 0)); dr = ImageDraw.Draw(im)
        w_log = W_(4, 2, "Laplacian")
        if t >= w_log:
            _chip(im, dr, (790, 560, 1210, 648), "Laplacian of Gaussian", "Blur and Laplacian, one name", ease((t - w_log) / 0.6))
        return im
    if t < A[4]:
        a = _plate_arr("plate-road.mp4", t)
        im.paste(_to_img(a), (0, 0)); dr = ImageDraw.Draw(im)
        _paste_top_band(im, 1.0)
        text_a(im, (110, 84), "Blur Before Downsampling — Detail Removed Cleanly", f_big, FG, ease((t - A[3]) / 0.6))
        return im
    # the sharpening tease: original, blurred twin, difference
    a = _plate_arr("plate-lake.mp4", t)
    bl = _plate_arr("plate-lake.mp4", t, sigma=2.5)
    detail = np.clip((a - bl) * 3.0 + 0.5, 0, 1)
    panels3 = [a, bl, detail]
    labs = ["Original", "Gaussian-Blurred Twin", "The Difference"]
    for i, p in enumerate(panels3):
        x = 30 + i * 420
        sub = Image.fromarray((np.clip(p, 0, 1) * 255).astype(np.uint8), "RGB").resize((390, 300))
        im.paste(sub.convert("RGBA"), (x, 190))
        dr = ImageDraw.Draw(im)
        dr.rectangle([x, 190, x + 390, 490], outline=EDGE, width=2)
        text_a(im, (x + 195, 524), labs[i], f_lab, FG if i < 2 else GOLD, 1.0, anchor="mm")
    text_a(im, (110, 84), "Sharpening Is Built Out of a Blur", f_big, FG, ease((t - A[4]) / 0.6))
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "That Difference Is the Next Episode", ease((t - A[6]) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
