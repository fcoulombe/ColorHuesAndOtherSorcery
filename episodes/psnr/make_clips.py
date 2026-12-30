"""Animated clips for the PSNR episode — What is PSNR? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
Dec 20, 2026 (Ep90 of the 108-episode order). Four beats rendered at
FULL segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.
The cinematic grading-suite plate carries the opening; the rest is
genuinely diagrammatic and stays drawn. The boat photograph at the
centre of beats 3-4 is drawn once in code and then damaged five
ways with real image operations (brightness, contrast, blur,
block compression, impulse noise) — the SSIM paper's 2004
demonstration, restaged. SSIM bar heights in beat 4 are schematic
only: the paper's per-image values are withheld, per the draft.

PIL + numpy + stdlib only (the Mac build must run this). Plates are
read through the PlateReader below and ping-ponged so there is no
loop join.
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
    maxw = (box[2] - box[0]) - 24  # text must stay inside the chip
    if sub:
        tsz = 30
        while tsz > 16 and tw(F(FB, tsz), title) > maxw:
            tsz -= 1
        text_a(im, (cx, box[1] + 34), title, F(FB, tsz), title_col, alpha,
               anchor="mm")
        ssz = 19
        while ssz > 11 and tw(F(FR, ssz), sub) > maxw:
            ssz -= 1
        text_a(im, (cx, box[1] + 68), sub, F(FR, ssz), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        tsz = 32
        while tsz > 16 and tw(F(FB, tsz), title) > maxw:
            tsz -= 1
        text_a(im, (cx, cy), title, F(FB, tsz), title_col, alpha, anchor="mm")



# ==================================================================
# Shared drawing helpers for this episode — the boat photograph
# (drawn once, then damaged five ways, exactly the SSIM paper's
# demonstration; all distortions are real image operations applied
# to the drawing, not illustrations of them)
# ==================================================================
def _fade(t, t0, d=0.6):
    return ease((t - t0) / d)


def _boat(w=460, h=300):
    import math as _m
    im = Image.new("RGB", (w, h), (24, 32, 52))
    px = im.load()
    for j in range(h):
        u = j / h
        if u < 0.62:
            c = mix((38, 52, 84), (214, 138, 74), clamp((u - 0.30) / 0.32))
        else:
            c = mix((30, 44, 66), (16, 22, 36), (u - 0.62) / 0.38)
        for i in range(w):
            px[i, j] = c
    dr = ImageDraw.Draw(im)
    for k in range(26):  # water streaks
        y = int(h * 0.66 + (k * 37) % int(h * 0.30))
        x = (k * 89) % (w - 90)
        ln = 26 + (k * 13) % 60
        dr.line([x, y, x + ln, y], fill=(120, 140, 170), width=2)
    cx, cy = w // 2, int(h * 0.60)
    dr.polygon([(cx - 64, cy), (cx + 64, cy), (cx + 40, cy + 26),
                (cx - 40, cy + 26)], fill=(12, 12, 16))          # hull
    dr.line([cx, cy, cx, cy - 108], fill=(10, 10, 12), width=4)  # mast
    dr.polygon([(cx + 5, cy - 104), (cx + 5, cy - 6), (cx + 62, cy - 6)],
               fill=(226, 222, 210))                             # sail
    dr.polygon([(cx - 5, cy - 96), (cx - 5, cy - 6), (cx - 44, cy - 6)],
               fill=(188, 182, 168))                             # jib
    dr.line([cx - 30, cy + 44, cx + 34, cy + 44], fill=(90, 104, 128),
            width=3)                                             # reflection
    return im


_BOATS = {}


def _boat_variant(kind, w=460, h=300):
    if (kind, w, h) in _BOATS:
        return _BOATS[(kind, w, h)]
    from PIL import ImageEnhance, ImageFilter
    im = _boat(w, h)
    if kind == "bright":
        im = ImageEnhance.Brightness(im).enhance(1.28)
    elif kind == "contrast":
        im = ImageEnhance.Contrast(im).enhance(1.38)
    elif kind == "blur":
        im = im.filter(ImageFilter.GaussianBlur(3.2))
    elif kind == "jpeg":
        small = im.resize((max(2, w // 9), max(2, h // 9)), Image.BILINEAR)
        im = small.resize((w, h), Image.NEAREST)
        im = im.quantize(colors=48).convert("RGB")
    elif kind == "noise":
        a = np.asarray(im).astype(np.int16)
        rng = np.random.default_rng(7)
        mask = rng.random(a.shape[:2]) < 0.06
        a[mask] = rng.integers(0, 255, size=(int(mask.sum()), 3))
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB")
    elif kind == "softjpeg":
        small = im.resize((max(2, w // 5), max(2, h // 5)), Image.BILINEAR)
        im = small.resize((w, h), Image.NEAREST)
    _BOATS[(kind, w, h)] = im
    return im


def _panel_img(im, box, img, a, edge=EDGE):
    if a <= 0:
        return
    dr = ImageDraw.Draw(im)
    panel_box(dr, (box[0] - 6, box[1] - 6, box[2] + 6, box[3] + 6),
              fill=mix(BG, PANEL, a), edge=mix(BG, edge, a))
    im.paste(img, (box[0], box[1]))


# ==================================================================
# BEAT 1 — The Number Behind Every Codec Claim
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    if t < A[3]:
        pr = _plate("plate-screen.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        _paste_band(im, ease(t / 0.8))
        if t < A[1]:
            text_a(im, (W / 2, 636), "The same picture, for fewer bits",
                   f_lab, FG, ease(t / 0.8), anchor="mm")
        elif t < A[2]:
            text_a(im, (W / 2, 636), "Fewer bits is easy to count",
                   f_lab, FG, _fade(t, A[1]), anchor="mm")
        else:
            text_a(im, (W / 2, 636), "The same picture is not",
                   f_lab, GOLD, _fade(t, A[2]), anchor="mm")
        return im
    if t < A[6]:
        a = _fade(t, A[3])
        orig = _boat_variant("orig", 400, 260)
        copy = _boat_variant("softjpeg", 400, 260)
        _panel_img(im, (150, 170, 550, 430), orig, a)
        _panel_img(im, (730, 170, 1130, 430), copy, a)
        text_a(im, (350, 470), "The original", f_lab, FG, a, anchor="mm")
        text_a(im, (930, 470), "The processed copy", f_lab, FG, a, anchor="mm")
        if t >= A[4]:
            text_a(im, (W / 2, 120), "Pixel by pixel — how far apart are they?",
                   f_big, FG, _fade(t, A[4]), anchor="mm")
        if t >= A[5]:
            aa = _fade(t, A[5])
            rng = np.random.default_rng(3)
            for gx in range(12):
                for gy in range(3):
                    v = rng.random()
                    col = mix((30, 30, 40), RED, v)
                    x = 340 + gx * 50
                    y = 540 + gy * 44
                    dr.rectangle([x, y, x + 38, y + 32],
                                 fill=mix(BG, col, aa))
            text_a(im, (W / 2, 512), "", f_sm, MUT, 0)
            text_a(im, (W / 2, 700 - 14), "", f_sm, MUT, 0)
            lab_w = max(tw(f_sm, ln) for ln in
                        ("Square each difference,", "average them all"))
            lab_x = max(8, 340 - int(lab_w) - 14)  # clear of the grid (x>=340)
            text_a(im, (lab_x, 556), "Square each difference,\naverage them all",
                   f_sm, FG, aa)
            text_a(im, (1010, 556), "Mean squared\nerror", f_sm, GOLD, aa)
        return im
    text_a(im, (W / 2, 130), "PSNR — the error, dressed for presentation",
           f_big, FG, _fade(t, A[6]), anchor="mm")
    if t >= A[7]:
        _chip(im, dr, (190, 220, 590, 316), "Peak signal — 255",
              "The largest value an 8-bit picture can hold", _fade(t, A[7]))
        _chip(im, dr, (690, 220, 1090, 316), "The error",
              "Mean squared error", _fade(t, A[7], 1.0))
    if t >= A[8]:
        text_a(im, (W / 2, 420), "No error at all → PSNR = ∞", F(FB, 34),
               GOLD, _fade(t, A[8]), anchor="mm")
    if t >= A[9]:
        text_a(im, (W / 2, 486), "Real lossy compression lands, typically, between 30 and 50 dB",
               f_lab, FG, _fade(t, A[9]), anchor="mm")
        text_a(im, (W / 2, 528), "Higher is closer.", f_lab, MUT,
               _fade(t, A[9]), anchor="mm")
    if t >= A[11]:
        _paste_band(im, _fade(t, A[11]))
        text_a(im, (W / 2, 636), "That is the entire metric — no model of the eye, no notion of content",
               f_lab, FG, _fade(t, A[11]), anchor="mm")
    return im


# ==================================================================
# BEAT 2 — Why a Dumb Number Won
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 20)
    if t < A[6]:
        text_a(im, (110, 84), "Why so blunt an instrument runs an industry",
               f_big, FG, _fade(t, A[0]))
        cards = [(A[1], "Cheap", "Costs almost nothing to compute —\non any hardware, in any decade"),
                 (A[2], "Unambiguous", "Two laboratories, the same two pictures,\nthe same number to the last decimal"),
                 (A[3], "Smooth", "Make the picture a little worse —\nthe number slides a little")]
        x = 70
        for t0, ti, su in cards:
            a = _fade(t, t0)
            if a > 0:
                box = (x, 200, x + 360, 420)
                panel_box(dr, box, fill=mix(BG, PANEL, a),
                          edge=mix(BG, EDGE, a))
                text_a(im, (x + 180, 258), ti, F(FB, 32), GOLD, a, anchor="mm")
                for li, ln in enumerate(su.split("\n")):
                    sz = 20  # shrink body lines to fit inside the card (360 wide)
                    while sz > 12 and tw(F(FR, sz), ln) > 332:
                        sz -= 1
                    text_a(im, (x + 180, 322 + li * 30), ln, F(FR, sz), MUT, a,
                           anchor="mm")
            x += 390
        if t >= A[3]:
            # the encoder's dial
            a = _fade(t, A[3])
            dr.line([340, 540, 940, 540], fill=mix(BG, MUT, a), width=4)
            u = 0.5 + 0.38 * np.sin((t - A[3]) * 0.7)
            kx = 340 + 600 * clamp(u)
            dr.ellipse([kx - 16, 524, kx + 16, 556], fill=mix(BG, GOLD, a))
            text_a(im, (W / 2, 596), "A perfect dial for an encoder to optimise against",
                   f_lab, FG, a, anchor="mm")
        if t >= A[4]:
            text_a(im, (W / 2, 660),
                   "Inside one encoder, on one content, error really is the question",
                   f_sm, MUT, _fade(t, A[4]), anchor="mm")
        if t >= A[5]:
            text_a(im, (110, 640), "", f_sm, MUT, 0)
        return im
    text_a(im, (W / 2, 150), "The trouble is the step taken after computing it",
           f_big, FG, _fade(t, A[6]), anchor="mm")
    gap = ease(clamp((t - A[7]) / max(0.1, A[9] - A[7]))) if t >= A[7] else 0.0
    off = 30 + 190 * gap
    for cx, ti, su, col in (
            (W / 2 - off - 210, "Fidelity score", "How far apart the numbers are", CYAN),
            (W / 2 + off + 210, "Quality score", "How good it looks", GOLD)):
        box = (cx - 210, 260, cx + 210, 420)
        panel_box(dr, box, fill=PANEL, edge=col)
        text_a(im, (cx, 318), ti, F(FB, 30), col, 1.0, anchor="mm")
        text_a(im, (cx, 366), su, f_sm, MUT, 1.0, anchor="mm")
    if t >= A[7]:
        dr.line([W / 2 - off + 6, 470, W / 2 + off - 6, 470], fill=RED, width=3)
        text_a(im, (W / 2, 512), "Different questions", f_lab, RED,
               _fade(t, A[7]), anchor="mm")
    if t >= A[9]:
        text_a(im, (W / 2, 620), "The gap between them is where PSNR falls apart",
               f_lab, FG, _fade(t, A[9]), anchor="mm")
    return im


# ==================================================================
# BEAT 3 — Five Pictures, One Score
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 19)
    text_a(im, (110, 84), "2004 — one photograph, damaged five ways",
           f_big, FG, _fade(t, A[0]))
    text_a(im, (110, 128), "Wang · Bovik · Sheikh · Simoncelli — every version tuned to the same mean squared error",
           f_sm, MUT, _fade(t, A[0]))
    kinds = ["bright", "contrast", "blur", "jpeg", "noise"]
    labels = ["Brightened", "Contrast stretched", "Blurred", "JPEG", "Noise"]
    xs = [36, 284, 532, 780, 1028]
    for i, (k, lab) in enumerate(zip(kinds, labels)):
        if t >= A[2 + i]:
            a = _fade(t, A[2 + i])
            img = _boat_variant(k, 216, 141)
            edge = EDGE
            if t >= A[9] and k == "bright":
                edge = GREEN
            if t >= A[10] and k in ("blur", "jpeg"):
                edge = RED
            _panel_img(im, (xs[i], 210, xs[i] + 216, 351), img, a, edge=edge)
            text_a(im, (xs[i] + 108, 386), lab, f_sm, FG, a, anchor="mm")
    if t >= A[7]:
        a = _fade(t, A[7])
        dr.rectangle([30, 440, 1250, 512], fill=mix(BG, PANEL, a),
                     outline=mix(BG, GOLD, a), width=2)
        text_a(im, (W / 2, 476), "To PSNR, the five are identical — same error, same score",
               f_lab, GOLD, a, anchor="mm")
    if t >= A[8]:
        text_a(im, (W / 2, 560), "To anyone looking at them, they are not remotely alike",
               f_lab, FG, _fade(t, A[8]), anchor="mm")
    if t >= A[11]:
        text_a(im, (W / 2, 616), "The error has no address — it cannot tell where the damage sits",
               f_sm, MUT, _fade(t, A[11]), anchor="mm")
    if t >= A[12]:
        text_a(im, (W / 2, 662), "Human vision is not a pixel comparator — it is a structure extractor",
               f_sm, GOLD, _fade(t, A[12]), anchor="mm")
    return im


# ==================================================================
# BEAT 4 — SSIM, and What PSNR Is Still For
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 20)
    if t < A[3]:
        text_a(im, (110, 84), "SSIM — the structural similarity index",
               f_big, FG, _fade(t, A[0]))
        img = _boat_variant("orig", 560, 366)
        _panel_img(im, (90, 170, 650, 536), img, _fade(t, A[0]))
        if t >= A[1]:
            # sliding comparison window
            span = max(0.1, A[2] - A[1])
            u = clamp((t - A[1]) / span)
            wx = 110 + (650 - 110 - 130) * (u * 1.6 if u < 0.62 else 1.0)
            wy = 190 + 120 * clamp((u - 0.3) / 0.7)
            dr.rectangle([wx, wy, wx + 130, wy + 110], outline=GOLD, width=4)
            chips = ["Brightness", "Contrast", "Structure"]
            y = 190
            for i, c in enumerate(chips):
                _chip(im, dr, (730, y, 1190, y + 92), c, "", _fade(t, A[1], 0.4 + i * 0.25))
                y += 116
        if t >= A[2]:
            text_a(im, (W / 2, 620),
                   "Three judgements, multiplied — the average over the picture is the score · 1 = identical",
                   f_sm, FG, _fade(t, A[2]), anchor="mm")
        return im
    if t < A[5]:
        text_a(im, (110, 84), "On the five boats, SSIM separates what PSNR merged",
               f_big, FG, _fade(t, A[3]))
        kinds = ["bright", "contrast", "blur", "jpeg", "noise"]
        labels = ["Brightened", "Contrast", "Blurred", "JPEG", "Noise"]
        bars = [0.95, 0.85, 0.45, 0.42, 0.55]  # schematic — values withheld
        xs = [36, 284, 532, 780, 1028]
        for i, (k, lab, b) in enumerate(zip(kinds, labels, bars)):
            a = _fade(t, A[3], 0.3 + i * 0.15)
            img = _boat_variant(k, 216, 141)
            _panel_img(im, (xs[i], 190, xs[i] + 216, 331), img, a)
            text_a(im, (xs[i] + 108, 362), lab, f_sm, FG, a, anchor="mm")
            bh = 150 * b * a
            dr.rectangle([xs[i] + 78, 560 - bh, xs[i] + 138, 560],
                         fill=mix(BG, CYAN, a))
        dr.line([30, 560, 1250, 560], fill=MUT, width=2)
        text_a(im, (36, 592), "SSIM — schematic: the brightened picture near the top, the damaged ones fallen away",
               f_sm, MUT, _fade(t, A[3]), anchor="lm")
        return im
    text_a(im, (110, 84), "What PSNR is still for", f_big, FG, _fade(t, A[5]))
    cards = [(A[6], 90, "A fine instrument", GREEN,
              "A fast, repeatable fidelity check —\ninside one system, on one content set"),
             (A[8], 680, "Certified damage", RED,
              "Read as “how good does it look”,\nit certifies damage it cannot see")]
    for t0, x, ti, col, su in cards:
        a = _fade(t, t0)
        if a > 0:
            box = (x, 210, x + 510, 420)
            panel_box(dr, box, fill=mix(BG, PANEL, a), edge=mix(BG, col, a))
            text_a(im, (x + 255, 272), ti, F(FB, 30), col, a, anchor="mm")
            for li, ln in enumerate(su.split("\n")):
                text_a(im, (x + 255, 336 + li * 32), ln, f_sm, MUT, a,
                       anchor="mm")
    if t >= A[9]:
        _paste_band(im, _fade(t, A[9]))
        text_a(im, (W / 2, 636), "The next question is the color one — how different do two colors look?",
               f_lab, GOLD, _fade(t, A[9]), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
