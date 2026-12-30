"""Animated clips for the Sharpening episode - What is Sharpening? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
Dec 20, 2026 (Ep106, Convolution section). Four beats rendered
at FULL segment length, 30 fps, timed from timings.json.
Cinematic-first: the photographic lake plate carries the scene
beats, and the sharpening itself is REAL - plate-blur /
plate-sharp / plate-over / plate-local are the plate run
through ffmpeg gblur / unsharp (the episode's own recipe)
ahead of the render. The step-edge profile, the kernel grid
and the three dials are genuinely diagrammatic and stay drawn.
Per the draft's flag, the spoken working ranges are NOT
printed on screen as if standardized."""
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
HDR_CLEAR = 3.0  # header pill fully gone by 2.9s (text-fix patterns, Dec 27, 2026)

def hdr_gate(t, fade=0.8):
    return ease((t - HDR_CLEAR) / fade)

def _fit_font(path, size, text, max_w):
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)

ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.34, 2: 0.40, 3: 0.38}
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
import panels as _panels_mod  # noqa: E402


def word_time(idx, s_idx, needle):
    """Fitted onset of the DISPLAY word containing `needle` in
    sentence s_idx (0-based) of beat idx (1-based), from
    timings.json word_starts."""
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    words = _panels_mod.split_sentences(_panels_mod.DISPLAY[idx - 1])[s_idx].split()
    for i, w in enumerate(words):
        if needle.lower() in w.lower():
            return _TJ["beats"][idx - 1]["sentences"][s_idx]["word_starts"][i]
    raise ValueError(f"{needle!r} not in beat {idx} sentence {s_idx}")


def _pingpong(t, rate):
    u = (t * rate) % 20.0
    return u if u <= 10.0 else 20.0 - u


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title, _fit_font(FB, 30, title, max_w), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w), title_col, alpha, anchor="mm")


# ==================================================================
# Shared drawn helpers for this episode
# ==================================================================
def _step_profiles():
    """One edge, four curves, all computed from the same numbers:
    original step, its blur, the detail layer (original - blurred),
    and the sharpened result (original + amount * detail). x runs
    300..980 px, the step sits at 640, values run 0..1."""
    xs = list(range(300, 981, 4))
    def sig(x, c, w):
        return 1.0 / (1.0 + math.exp(-(x - c) / w))
    orig = [0.25 + 0.5 * sig(x, 640, 7) for x in xs]
    blur = [0.25 + 0.5 * sig(x, 640, 42) for x in xs]
    det = [o - b for o, b in zip(orig, blur)]
    sharp = [min(1.0, max(0.0, o + 1.6 * d)) for o, d in zip(orig, det)]
    return xs, orig, blur, det, sharp


def _curve(dr, xs, vals, ybase, yscale, col, width=4, upto=1.0):
    n = max(2, int(len(xs) * clamp(upto)))
    pts = [(x, ybase - v * yscale) for x, v in zip(xs[:n], vals[:n])]
    if len(pts) > 1:
        dr.line(pts, fill=col, width=width)


# ==================================================================
# BEAT 1 - The Unsharp Idea
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if A[1] <= t < A[4]:
        # ---- the darkroom sandwich (drawn; it is a stack diagram) ----
        text_a(im, (110, 84), "The Darkroom Recipe", f_big, FG, ease((t - A[1]) / 0.6))
        a = ease((t - A[1]) / 0.8)
        # negative plate (dark, inverted)
        panel_box(dr, [190, 210, 590, 470], fill=mix(BG, (38, 38, 48), a))
        dr.rectangle([230, 250, 550, 430], fill=mix(BG, (24, 24, 30), a))
        dr.polygon([(250, 430), (360, 320), (450, 390), (530, 300), (550, 430)],
                   fill=mix(BG, (150, 150, 165), a))
        text_a(im, (390, 500), "Negative", f_lab, FG, a, anchor="mm")
        if t >= A[2]:
            a2 = ease((t - A[2]) / 0.8)
            panel_box(dr, [690, 210, 1090, 470], fill=mix(BG, (52, 52, 62), a2))
            dr.rectangle([730, 250, 1050, 430], fill=mix(BG, (96, 96, 108), a2))
            dr.polygon([(750, 430), (860, 330), (950, 395), (1030, 315), (1050, 430)],
                       fill=mix(BG, (70, 70, 82), a2))
            text_a(im, (890, 500), "Blurred Positive - The Unsharp Mask", f_lab,
                   GOLD, a2, anchor="mm")
            text_a(im, (640, 345), "+", F(FB, 44), FG, a2, anchor="mm")
        if t >= A[3]:
            _paste_band(im, ease((t - A[3]) / 0.6))
            _band_fit(im, 610, "The blurred copy cancels the broad, slow information - the fine detail stands",
                      ease((t - A[3]) / 0.6))
        if t >= A[3]:
            text_a(im, (W / 2, 172), "No Detail Is Created", f_big, GOLD,
                   ease((t - A[3]) / 0.6), anchor="mm")
        return im
    if t >= A[4]:
        name = "plate-sharp.mp4" if t < A[5] else "plate-blur.mp4"
        pr = _plate(name, tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, 1.0)
        if t < A[5]:
            text_a(im, (110, 84), "Exaggerate the Differences at the Edges", f_big,
                   FG, ease((t - A[4]) / 0.6))
        else:
            text_a(im, (110, 84), "Blur a Copy - Compare It with the Original",
                   f_big, FG, ease((t - A[5]) / 0.6))
            if t >= A[6]:
                _paste_band(im, ease((t - A[6]) / 0.6))
                _band_fit(im, 610, "The comparison is arithmetic - it fits in one line",
                          ease((t - A[6]) / 0.6))
        return im
    pr = _plate("plate-lake.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease(t / 0.8))
    text_a(im, (110, 84), "A Backwards Name - And a Fossil", f_big, FG, hdr_gate(t))
    w_un = word_time(1, 1, "unsharp")
    if t >= w_un:
        _chip(im, dr, (800, 128, 1180, 216), "Unsharp Masking",
              "The technique - a blurred mask", ease((t - w_un) / 0.6))
    return im


# ==================================================================
# BEAT 2 - The Recipe
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    xs, orig, blur, det, sharp = _step_profiles()
    ybase, yscale = 560, 380
    text_a(im, (110, 84), "One Edge, Through the Recipe", f_big, FG, hdr_gate(t) if t < A[8] else 0.0)
    dr.line([280, ybase, 1010, ybase], fill=MUT, width=2)
    dr.line([640, 150, 640, ybase], fill=(60, 60, 72), width=2)
    text_a(im, (640, ybase + 26), "The edge", f_sm, MUT, 1.0 if t < A[4] else 0.0, anchor="mm")
    if t >= A[6]:
        # kernel grid panel on the right
        a = ease((t - A[6]) / 0.7)
        gx, gy, cell = 1030, 210, 62
        grid = [[0, -1, 0], [-1, 5, -1], [0, -1, 0]]
        for r in range(3):
            for c in range(3):
                x0, y0 = gx + c * cell, gy + r * cell
                dr.rectangle([x0, y0, x0 + cell, y0 + cell],
                             fill=mix(BG, PANEL, a), outline=mix(BG, EDGE, a), width=2)
                v = grid[r][c]
                text_a(im, (x0 + cell / 2, y0 + cell / 2), str(v), F(FB, 30),
                       GOLD if v == 5 else FG, a, anchor="mm")
        text_a(im, (gx + 93, gy + 3 * cell + 26), "The Canned Sharpen Kernel",
               f_sm, MUT, a, anchor="mm")
        text_a(im, (1090, gy - 28), "The Identity, Boosted, Minus a Gaussian",
               _fit_font(FB, 21, "The Identity, Boosted, Minus a Gaussian", 360), GOLD,
               a, anchor="mm")
    _curve(dr, xs, orig, ybase, yscale, FG, 4, clamp((t - A[0]) / 1.2 + 0.15))
    text_a(im, (330, 190), "Original", f_lab, FG, ease((t - A[0]) / 0.6))
    if t >= A[1]:
        _curve(dr, xs, blur, ybase, yscale, CYAN, 4, clamp((t - A[1]) / 1.2 + 0.15))
        text_a(im, (330, 236), "Blurred", f_lab, CYAN, ease((t - A[1]) / 0.6))
    if t >= A[2]:
        # detail layer: the gap between the two curves, drawn as its own trace
        detv = [0.5 + d * 2.2 for d in det]
        _curve(dr, xs, detv, ybase, yscale, GOLD, 3, clamp((t - A[2]) / 1.2 + 0.15))
        text_a(im, (790, 120), "Detail Layer", f_lab, GOLD, ease((t - A[2]) / 0.6) if t < A[8] else 0.0)
        text_a(im, (330, 640), "Flat ground: zero - the blur changed nothing",
               f_sm, MUT, ease((t - A[2]) / 0.6))
    if t >= A[3]:
        _curve(dr, xs, sharp, ybase, yscale, RED, 5, clamp((t - A[3]) / 1.4 + 0.1))
        text_a(im, (1000, 176), "Sharpened - Overshoot on Purpose",
               _fit_font(FB, 26, "Sharpened - Overshoot on Purpose", 470), RED,
               ease((t - A[3]) / 0.6) if t < A[8] else 0.0, anchor="rm")
    if t >= A[4]:
        _paste_band(im, ease((t - A[4]) / 0.6))
        _band_fit(im, 610, "Sharpened = Original + (Original - Blurred) x Amount",
                  ease((t - A[4]) / 0.6), size=28)
    if t >= A[8]:
        text_a(im, (110, 84), "The Blur Inside Is Last Episode's Gaussian", f_big, FG,
               ease((t - A[8]) / 0.6))
        text_a(im, (110, 140), "Its Width Matters As Much", f_lab, FG,
               ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 3 - Three Dials
# ==================================================================
def _dial(im, dr, x, title, sub, a, kind, t):
    if a <= 0:
        return
    panel_box(dr, [x, 170, x + 350, 560], fill=mix(BG, PANEL, a),
              edge=mix(BG, EDGE, a))
    text_a(im, (x + 175, 208), title, F(FB, 30), GOLD, a, anchor="mm")
    text_a(im, (x + 175, 244), sub, F(FR, 19), MUT, a, anchor="mm")
    # slider
    sx0, sx1, sy = x + 45, x + 305, 300
    dr.line([sx0, sy, sx1, sy], fill=mix(BG, MUT, a), width=5)
    u = 0.5 + 0.32 * math.sin(t * 0.55 + x)
    kx = sx0 + (sx1 - sx0) * u
    dr.ellipse([kx - 13, sy - 13, kx + 13, sy + 13], fill=mix(BG, GOLD, a))
    text_a(im, (sx0, sy + 30), "Low", F(FR, 17), MUT, a, anchor="mm")
    text_a(im, (sx1, sy + 30), "High", F(FR, 17), MUT, a, anchor="mm")
    # mini visual per dial
    bx0, bx1, by = x + 55, x + 295, 470
    dr.line([bx0, by, bx1, by], fill=mix(BG, MUT, a), width=2)
    cxm = (bx0 + bx1) / 2
    if kind == "amount":  # overshoot height grows with the knob
        hgt = 40 + 90 * u
        dr.line([(bx0, by - 55), (cxm - 8, by - 55), (cxm - 8, by - 55 - hgt),
                 (cxm + 8, by - 55 - hgt), (cxm + 8, by - 55), (bx1, by - 55)],
                fill=mix(BG, RED, a), width=4)
        dr.line([(bx0, by - 55), (cxm, by - 55), (bx1, by - 55)],
                fill=mix(BG, FG, a), width=2)
    elif kind == "radius":  # rim width grows with the knob
        wdt = 6 + 52 * u
        dr.line([(bx0, by - 60), (cxm - wdt, by - 60), (cxm, by - 130),
                 (cxm + wdt, by - 60), (bx1, by - 60)],
                fill=mix(BG, CYAN, a), width=4)
    else:  # threshold: a gate - small wiggles stay under it, untouched
        gy = by - 62
        dr.line([bx0, gy, bx1, gy], fill=mix(BG, GOLD, a), width=3)
        text_a(im, (bx1 + 2, gy - 18), "Gate", F(FR, 17), GOLD, a, anchor="lm")
        pts = []
        for i in range(49):
            xx = bx0 + (bx1 - bx0) * i / 48
            v = 14 * math.sin(i * 1.15) + (52 if 20 <= i <= 27 else 0)
            pts.append((xx, by - 16 - max(0.0, v)))
        dr.line(pts, fill=mix(BG, GREEN, a), width=3)


def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32)
    text_a(im, (110, 84), "The Same Three Dials, on Every Tool", f_big, FG,
           hdr_gate(t))
    _dial(im, dr, 55, "Amount", "How much overshoot", ease((t - A[1]) / 0.7),
          "amount", t)
    _dial(im, dr, 465, "Radius", "How wide the rims", ease((t - A[3]) / 0.7),
          "radius", t)
    _dial(im, dr, 875, "Threshold", "Where not to sharpen", ease((t - A[6]) / 0.7),
          "threshold", t)
    if A[5] <= t < A[6]:
        _band_fit(im, 640, "Push the radius up and the rims fatten into halos",
                  ease((t - A[5]) / 0.6))
    if t >= A[8]:
        _band_fit(im, 640, "The recipe cannot tell detail from noise - the gate can",
                  ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 4 - The Cost, and the Same Tool at Another Scale
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if A[2] <= t < A[4]:
        # ---- smart sharpening: an edge mask gates the effect ----
        text_a(im, (110, 84), "Two Refinements", f_big, FG, ease((t - A[2]) / 0.6))
        panel_box(dr, [90, 170, 610, 560])
        text_a(im, (350, 208), "Brightness Only", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (350, 248), "Sharpen the brightness channel,", f_sm, MUT, 1.0, anchor="mm")
        text_a(im, (350, 280), "leave the color alone", f_sm, MUT, 1.0, anchor="mm")
        text_a(im, (350, 340), "No colored fringes on edges", f_lab, GREEN, 1.0, anchor="mm")
        a = ease((t - A[2] - 0.8) / 0.7)
        panel_box(dr, [670, 170, 1190, 560], fill=mix(BG, PANEL, a),
                  edge=mix(BG, EDGE, a))
        text_a(im, (930, 208), "Smart Sharpening", f_lab, GOLD, a, anchor="mm")
        text_a(im, (930, 248), "A mask built from edge detection", f_sm, MUT, a, anchor="mm")
        # drawn edge mask: white contours on black
        dr.rectangle([730, 300, 1130, 500], fill=mix(BG, (6, 6, 8), a))
        for (x0, y0, x1, y1) in [(770, 440, 860, 330), (860, 330, 960, 420),
                                (960, 420, 1060, 320), (1060, 320, 1100, 440)]:
            dr.line([x0, y0, x1, y1], fill=mix(BG, FG, a), width=3)
        dr.ellipse([800, 350, 880, 430], outline=mix(BG, FG, a), width=3)
        text_a(im, (930, 528), "Sharpen only where edges are", f_sm, FG, a, anchor="mm")
        return im
    if A[4] <= t < A[6]:
        # ---- the deconvolution contrast (drawn panels; text is the point) ----
        text_a(im, (110, 84), "One Contrast Worth Drawing", f_big, FG,
               ease((t - A[4]) / 0.6))
        panel_box(dr, [90, 190, 610, 520])
        text_a(im, (350, 232), "Unsharp Masking", f_lab, GOLD, 1.0, anchor="mm")
        text_a(im, (350, 290), "Sharpens Blind", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (350, 336), "Assumes nothing about", f_sm, MUT, 1.0, anchor="mm")
        text_a(im, (350, 366), "how the picture was blurred", f_sm, MUT, 1.0, anchor="mm")
        a = ease((t - A[5]) / 0.7)
        panel_box(dr, [670, 190, 1190, 520], fill=mix(BG, PANEL, a),
                  edge=mix(BG, EDGE, a))
        text_a(im, (930, 232), "Deconvolution", f_lab, CYAN, a, anchor="mm")
        text_a(im, (930, 290), "Inverts a Known Blur", f_lab, FG, a, anchor="mm")
        text_a(im, (930, 336), "A modeled lens, a measured", f_sm, MUT, a, anchor="mm")
        text_a(im, (930, 366), "point spread function", f_sm, MUT, a, anchor="mm")
        text_a(im, (930, 430), "It repaired the Hubble telescope's early images",
               f_sm, GOLD, a, anchor="mm")
        return im
    if t >= A[6]:
        pr = _plate("plate-local.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, 1.0)
        text_a(im, (110, 84), "The Same Tool, at Another Scale", f_big, FG,
               ease((t - A[6]) / 0.6))
        w_turn = word_time(4, 6, "turn")
        if w_turn <= t < A[7]:
            _paste_band(im, ease((t - w_turn) / 0.6))
            _band_fit(im, 610, "Wide radius, low amount - sharpness becomes local contrast",
                      ease((t - w_turn) / 0.6))
        if t >= A[7]:
            _paste_band(im, ease((t - A[7]) / 0.6))
            _band_fit(im, 610, "Next - the kernels stop polishing edges and start reporting them",
                      ease((t - A[7]) / 0.6))
        return im
    # ---- over-sharpened plate: halos and noise, the cost ----
    pr = _plate("plate-over.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease(t / 0.8))
    text_a(im, (110, 84), "The Overshoot Is the Effect - And the Artifact", F(FB, 30),
           FG, hdr_gate(t))
    if t >= A[1]:
        _paste_band(im, ease((t - A[1]) / 0.6))
        _band_fit(im, 610, "Strong: a light rim, a dark rim - halos - and the noise, amplified",
                  ease((t - A[1]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
