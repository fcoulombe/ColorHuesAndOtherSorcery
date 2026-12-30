"""Animated clips for the episode — What is Alpha? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft
(Ep22 of the 108-episode order). Four beats rendered at
FULL segment length (no looping in the build), 30 fps true
unique frames, timed from the ASR sentence anchors in
timings.json. Cinematic plates carry the scene beats per
the owner's Dec 14, 2026 cinematic-first ruling;
programmatic overlays carry the information; the diagrams
are genuinely diagrammatic and stay drawn.

PIL + numpy + stdlib only (the Mac build must run this).
Plates are read through the PlateReader below and
ping-ponged so there is no loop join.
"""

import io, json, math, os, subprocess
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
TAIL_PAD = {1: 0.38, 2: 0.47, 3: 0.45}  # set from timings.json after ASR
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

def dur_probe(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", p],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])

_ANCH = {}
def anchors(idx):
    if idx not in _ANCH:
        tj = json.load(open(os.path.join(HERE, "timings.json")))
        _ANCH[idx] = [s["start"] for s in tj["beats"][idx - 1]["sentences"]]
    return _ANCH[idx]

def render(idx, fn):
    # Frames stream straight into ffmpeg as rawvideo (Dec 21, 2026
    # VM adaptation: the template's PNG-per-frame pass churned
    # gigabytes of page cache on this shared VM and starved; the
    # produced clip is the same libx264/yuv420p encode either way).
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    if os.path.exists(out):
        try:
            got = dur_probe(out)
            if abs(got - d) < 0.35:
                print("clip exists, skipping", out, f"({got:.2f}s)")
                return
        except Exception:
            pass
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
         "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-pix_fmt", "yuv420p", "-r", "30", out],
        stdin=subprocess.PIPE)
    for k in range(n):
        proc.stdin.write(fn(k / FPS).convert("RGB").tobytes())
        if k % 300 == 0:
            print(f"  beat{idx} frame {k}/{n}", flush=True)
    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise SystemExit(f"render beat{idx} failed rc={proc.returncode}")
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
            # VM memory adaptation (Dec 21, 2026): cache JPEG bytes,
            # not raw frames — a full 10 s plate as raw PIL frames is
            # ~660 MB and got the render OOM-killed on this VM.
            buf = io.BytesIO()
            img.save(buf, "JPEG", quality=88)
            self.cache[idx] = buf.getvalue()
        return img

    def frame(self, src_t):
        idx = max(0, min(self.n - 1, int(round(src_t * self.fps))))
        if idx in self.cache:
            return Image.open(io.BytesIO(self.cache[idx])).copy()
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
    if sub:
        text_a(im, (cx, box[1] + 34), title, F(FB, 30), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, F(FR, 19), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, F(FB, 32), title_col, alpha, anchor="mm")


import panels as _panels  # noqa: E402


def word_onset(idx, s, word, occ=0):
    """Fitted onset of a named DISPLAY word (sentence s, 0-based) of
    beat idx — chips land on their spoken word without hand-counted
    indices: the word is located in panels.DISPLAY and its measured
    onset read from timings.json via word_start()."""
    sent = _panels.split_sentences(_panels.DISPLAY[idx - 1])[s]
    strip = ".,;:!?()\u2014\u2013\""
    hits = [i for i, tk in enumerate(sent.split())
            if tk.strip(strip).lower() == word.strip(strip).lower()]
    if not hits:
        raise ValueError(f"word {word!r} not in beat {idx} sentence {s}")
    return word_start(idx, s, hits[occ])

# ==================================================================
# BEAT 1 — Blending: Two Pictures in One Pixel
# (Dec 23, 2026 restructure: the blending phenomenon. Two plate
# pictures — the glass panes (front) over the grading-suite
# desktop (back) — composited per frame with the real over blend
# out = a*F + (1-a)*B in numpy; the magnifier inset reads its
# swatch values from the actual frame arrays, block-averaged.
# Nothing is painted in: every mix shown is computed.)
# ==================================================================
def _blend_frames(back_img, front_img, a):
    if a <= 0.0:
        return back_img.convert("RGBA")
    if a >= 1.0:
        return front_img.convert("RGBA")
    b = np.asarray(back_img.convert("RGB")).astype(np.float32)
    f = np.asarray(front_img.convert("RGB")).astype(np.float32)
    out = f * a + b * (1.0 - a)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8),
                           "RGB").convert("RGBA")


def _block_avg(img, cx, cy, r=10):
    arr = np.asarray(img.convert("RGB")).astype(np.float32)
    x0, x1 = max(0, cx - r), min(arr.shape[1], cx + r)
    y0, y1 = max(0, cy - r), min(arr.shape[0], cy + r)
    return arr[y0:y1, x0:x1].mean(axis=(0, 1))


def beat1(t):
    A = anchors(1)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    back = _plate("plate-suite.mp4", tail_from=0.0).frame(_pingpong(t, 0.45))
    front = _plate("plate-panes.mp4", tail_from=0.0).frame(_pingpong(t, 0.45))
    # --- the blend proportion, driven by the narration ---
    if t < A[1]:
        a = 0.0
    elif t < A[2]:
        a = 0.55 * ease((t - A[1]) / max(0.1, A[2] - A[1]))
    elif t < A[6]:
        a = 0.55
    elif t < A[7]:
        a = ease((t - A[6]) / max(0.1, A[7] - A[6]))
    elif t < A[8]:
        a = 1.0 - ease((t - A[7]) / max(0.1, (A[8] - A[7]) * 0.45))
    elif t < A[9]:
        a = ease((t - A[8]) / max(0.1, (A[9] - A[8]) * 0.45))
    elif t < A[10]:
        u = (t - A[9]) / max(0.1, A[10] - A[9])
        a = 0.5 if u < 0.5 else 0.5 - 0.25 * ease((u - 0.5) * 2.0)
    else:
        a = 0.5
    im = _blend_frames(back, front, a)
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease(t / 0.8))
    if t < A[5]:
        hdr = "Two pictures in one pixel"
    elif t < A[10]:
        hdr = "Alpha — the number that sets the proportions"
    else:
        hdr = "What a pixel is — and how much of it shows up"
    text_a(im, (110, 84), hdr, f_big, FG, ease(t / 0.8))

    if A[2] <= t < A[6]:
        # a programmatic window floats over the desktop (S2), drawn
        # as a real RGBA layer and composited with the over operator
        fade = ease((t - A[2]) / 0.6)
        if t >= A[5]:
            fade *= 1.0 - ease((t - A[5]) / 0.6)
        if fade > 0:
            win = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            wd = ImageDraw.Draw(win)
            wd.rounded_rectangle([430, 140, 880, 470], 16,
                                 fill=(198, 214, 235, 165))
            wd.rounded_rectangle([430, 140, 880, 190], 16,
                                 fill=(226, 236, 248, 210))
            wd.rectangle([430, 174, 880, 190], fill=(226, 236, 248, 210))
            for i, c in enumerate([(255, 95, 86), (255, 189, 46),
                                   (39, 201, 63)]):
                wd.ellipse([452 + i * 30, 156, 470 + i * 30, 174],
                           fill=c + (255,))
            for i in range(4):
                wd.rounded_rectangle([462, 226 + i * 52, 720 - i * 60,
                                      248 + i * 52], 8,
                                     fill=(70, 90, 120, 120))
            if fade < 0.999:
                win.putalpha(win.split()[3].point(
                    lambda v: int(v * fade)))
            im.alpha_composite(win)
            dr = ImageDraw.Draw(im)

    if A[3] + 0.2 <= t < A[6]:
        # the magnifier: one pixel, its two parents and the mix —
        # every value read from the frame arrays themselves
        fade = ease((t - A[3] - 0.2) / 0.6)
        if t >= A[5]:
            fade *= 1.0 - ease((t - A[5]) / 0.6)
        if fade > 0:
            sx, sy = 990, 300
            dr.rectangle([sx - 11, sy - 11, sx + 11, sy + 11],
                         outline=GOLD, width=3)
            bv = _block_avg(back, sx, sy)
            fv = _block_avg(front, sx, sy)
            mv = fv * a + bv * (1.0 - a)
            box = [726, 396, 1226, 692]
            panel_box(dr, box, fill=mix(BG, PANEL, fade),
                      edge=mix(BG, EDGE, fade))
            text_a(im, (box[0] + 24, 428), f"One pixel — α = {a:.2f}",
                   f_lab, GOLD, fade)
            for i, (lab, val) in enumerate((("Front", fv), ("Mix", mv),
                                            ("Back", bv))):
                x = 756 + i * 150
                col = tuple(int(round(c)) for c in val)
                dr.rounded_rectangle([x, 462, x + 84, 546], 8, fill=col,
                                     outline=mix(BG, EDGE, fade), width=2)
                text_a(im, (x + 42, 572),
                       f"{col[0]} · {col[1]} · {col[2]}", f_sm, MUT,
                       fade, anchor="mm")
                text_a(im, (x + 42, 606), lab, f_sm, FG, fade, anchor="mm")
            text_a(im, (976, 652), "Mix = α × Front + (1 − α) × Back",
                   f_sm, FG, fade, anchor="mm")

    if A[6] <= t < A[10]:
        # the alpha scale: the marker IS the blend proportion
        x0, x1, y = 170, 1110, 556
        dr.rectangle([x0, y, x1, y + 32], outline=EDGE, width=2)
        mx = x0 + a * (x1 - x0)
        dr.rectangle([x0 + 2, y + 2, max(x0 + 2, mx - 2), y + 30],
                     fill=(235, 235, 235))
        dr.polygon([(mx, y + 44), (mx - 9, y + 58), (mx + 9, y + 58)],
                   fill=GOLD)
        text_a(im, (x0, y - 16), "α", F(FB, 30), GOLD, 1.0)
        text_a(im, (mx, y - 16), f"{a:.2f}", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (x0, y + 78), "0", f_sm, MUT, 1.0)
        text_a(im, (x1, y + 78), "1", f_sm, MUT, 1.0, anchor="rm")
        lab, lt = None, 0.0
        if A[7] <= t < A[8]:
            lab, lt = "0 — fully transparent", A[7] + (A[8] - A[7]) * 0.45
        elif A[8] <= t < A[9]:
            lab, lt = "1 — fully opaque", A[8] + (A[9] - A[8]) * 0.45
        elif A[9] <= t < A[10]:
            u = (t - A[9]) / max(0.1, A[10] - A[9])
            lab = "Half there" if u < 0.5 else "A quarter there"
            lt = A[9] if u < 0.5 else A[9] + (A[10] - A[9]) * 0.5
        if lab:
            text_a(im, (W / 2, y + 78), lab, f_lab, GOLD,
                   ease((t - lt) / 0.4), anchor="mm")

    if t >= A[10]:
        # the closing pair: RGB squares, then the A set apart
        chans = [("R", (200, 70, 60)), ("G", (80, 190, 90)),
                 ("B", (70, 110, 220))]
        for i, (lab, col) in enumerate(chans):
            u = ease((t - A[10] - i * 0.25) / 0.6)
            if u <= 0:
                continue
            x = 290 + i * 180
            dr.rounded_rectangle([x, 250, x + 130, 380], 14,
                                 fill=mix(BG, col, u),
                                 outline=mix(BG, EDGE, u), width=2)
            text_a(im, (x + 65, 315), lab, F(FB, 54), FG, u, anchor="mm")
        if t >= A[11]:
            u = ease((t - A[11]) / 0.6)
            x = 880
            dr.rounded_rectangle([x, 250, x + 130, 380], 14,
                                 fill=mix(BG, (235, 235, 235), u),
                                 outline=mix(BG, EDGE, u), width=2)
            text_a(im, (x + 65, 315), "A", F(FB, 54), (15, 15, 18), u,
                   anchor="mm")
            _paste_band(im, u)
            _band_fit(im, 610, "Alpha says whether, and how much, it shows up at all",
                      u)
    return im


# ==================================================================
# BEAT 2 — More Than a Transparency Dial
# (Dec 23, 2026 restructure: glass / smoke / shadow as three
# computed alpha fields over one backdrop, then the storage
# material — the channel stack and the 256-step scale — that
# used to open the old beat 1.)
# ==================================================================
def beat2(t):
    A = anchors(2)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 20)
    if t < A[3]:
        back = _plate("plate-suite.mp4", tail_from=0.0).frame(
            _pingpong(t, 0.45)).convert("RGB")
        barr = np.asarray(back).astype(np.float32) * 0.78
        im = Image.fromarray(np.clip(barr, 0, 255).astype(np.uint8),
                             "RGB").convert("RGBA")
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "More than a transparency dial", f_big, FG,
               ease(t / 0.8))
        wg = word_onset(2, 1, "Glass,")
        ws = word_onset(2, 1, "smoke")
        wh = word_onset(2, 1, "shadow")
        if t < wg:
            # the literal dial the beat argues against: a slider
            # whose knob sweeps while the sentence runs
            u = clamp(t / max(0.1, wg))
            dr.line([340, 648, 940, 648], fill=MUT, width=5)
            kx = 340 + u * 600
            dr.ellipse([kx - 15, 633, kx + 15, 663], fill=GOLD,
                       outline=FG, width=2)
            text_a(im, (640, 600), "A transparency dial?", f_lab, MUT,
                   ease(t / 0.8), anchor="mm")
        panes = [(70, 170, 440, 560), (455, 170, 825, 560),
                 (840, 170, 1210, 560)]
        labels = ["Glass", "Smoke", "Shadow"]
        onsets = [wg, ws, wh]
        front_panes = _plate("plate-panes.mp4", tail_from=0.0).frame(
            _pingpong(t, 0.45)).convert("RGB")
        smoke = _plate("plate-smoke.mp4", tail_from=0.0).frame(
            _pingpong(t, 0.45)).convert("RGB")
        farr = np.asarray(front_panes).astype(np.float32)
        sarr = np.asarray(smoke).astype(np.float32)
        lum = sarr @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
        yy, xx = np.mgrid[0:H, 0:W]
        dx = (xx - 1025) / 300.0
        dy = (yy - 330) / 300.0
        shadow_a = 0.62 * np.clip(1.0 - (dx * dx + dy * dy), 0, 1) ** 1.5
        for i, (x0, y0, x1, y1) in enumerate(panes):
            u = ease((t - onsets[i]) / 0.7)
            if u <= 0:
                continue
            reg = barr[y0:y1, x0:x1]
            if i == 0:      # glass: a uniform proportion of the panes
                out = farr[y0:y1, x0:x1] * 0.38 + reg * 0.62
            elif i == 1:    # smoke: its own brightness is the field
                af = np.clip(lum[y0:y1, x0:x1] / 255.0 * 1.15, 0, 0.9)
                fc = np.array([196, 208, 220], dtype=np.float32)
                out = fc * af[..., None] + reg * (1.0 - af[..., None])
            else:           # shadow: black, partially present
                af = shadow_a[y0:y1, x0:x1]
                out = reg * (1.0 - af[..., None])
            blended = out * u + reg * (1.0 - u)
            im.paste(Image.fromarray(
                np.clip(blended, 0, 255).astype(np.uint8), "RGB"),
                (x0, y0))
            dr = ImageDraw.Draw(im)
            dr.rounded_rectangle([x0, y0, x1, y1], 12,
                                 outline=mix(BG, EDGE, u), width=2)
            text_a(im, ((x0 + x1) / 2, y1 + 32), labels[i], f_lab, FG, u,
                   anchor="mm")
        if t >= A[2]:
            _paste_band(im, ease((t - A[2]) / 0.6))
            _band_fit(im, 610, "One number drives all of it",
                      ease((t - A[2]) / 0.6))
        return im
    # --- scene 2: the stored channel ---
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t < A[4]:
        text_a(im, (110, 84), "What a pixel carries", f_big, FG,
               ease((t - A[3]) / 0.8))
    else:
        text_a(im, (110, 84), "A fourth number, stored beside the color",
               f_big, FG, ease((t - A[4]) / 0.8))
    chans = [("R", (200, 70, 60), "red,"), ("G", (80, 190, 90), "green,"),
             ("B", (70, 110, 220), "blue.")]
    for i, (lab, col, wtxt) in enumerate(chans):
        wch = word_onset(2, 3, wtxt)
        u = ease((t - wch) / 0.6)
        if u <= 0:
            continue
        x = 170 + i * 250
        dr.rounded_rectangle([x, 200, x + 200, 380], 14,
                             fill=mix(BG, col, u),
                             outline=mix(BG, EDGE, u), width=2)
        text_a(im, (x + 100, 290), lab, F(FB, 54), FG, u, anchor="mm")
    if t >= A[4]:
        u = ease((t - A[4]) / 0.6)
        x = 170 + 3 * 250
        dr.rounded_rectangle([x, 200, x + 200, 380], 14,
                             fill=mix(BG, (235, 235, 235), u),
                             outline=mix(BG, EDGE, u), width=2)
        text_a(im, (x + 100, 290), "A", F(FB, 54), (15, 15, 18), u,
               anchor="mm")
    if t >= A[5]:
        # the scale in an eight-bit file: 256 discrete steps
        text_a(im, (W / 2, 448), "Two hundred and fifty-six steps", f_lab,
               FG, ease((t - A[5]) / 0.6), anchor="mm")
        for i in range(256):
            v = int(20 + 225 * i / 255)
            x = 172 + i * (936 / 256)
            dr.rectangle([x, 472, x + (936 / 256) - 0.6, 500],
                         fill=(v, v, v))
        dr.rectangle([170, 470, 1110, 502], outline=EDGE, width=2)
        wr = word_onset(2, 5, "RGBA,")
        if t >= wr:
            _chip(im, dr, (430, 570, 850, 658), "RGBA",
                  "The four channels travel together",
                  ease((t - wr) / 0.6))
    return im


# ==================================================================
# BEAT 3 — A Name from an Interpolation
# (Dec 23, 2026 restructure: the film-matte passage moved here
# from the old beat 2 and opens the beat — an element beside its
# matte; the Wallace chip is gone with its sentence.)
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (110, 84), "Before computers: the matte", f_big, FG,
               ease(t / 0.8))
        el = _plate("plate-panes.mp4", tail_from=0.0).frame(
            _pingpong(t, 0.45)).convert("RGB")
        crop = el.crop((200, 60, 700, 450)).resize((500, 390))
        im.paste(crop, (90, 170))
        arr = np.asarray(crop).astype(np.float32)
        lum = arr @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
        matte = np.clip((lum - 18) * 2.2, 0, 255).astype(np.uint8)
        im.paste(Image.fromarray(matte, "L").convert("RGB"), (690, 170))
        dr = ImageDraw.Draw(im)
        for yy in range(186, 545, 36):
            dr.rounded_rectangle([102, yy, 118, yy + 20], 4,
                                 fill=(230, 230, 225))
            dr.rounded_rectangle([562, yy, 578, yy + 20], 4,
                                 fill=(230, 230, 225))
        dr.rectangle([90, 170, 590, 560], outline=EDGE, width=2)
        dr.rectangle([690, 170, 1190, 560], outline=EDGE, width=2)
        text_a(im, (340, 600), "The element", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (940, 600), "Its matte", f_lab, FG, 1.0, anchor="mm")
        if t >= A[1]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 640, "Alpha is that matte — kept for every pixel",
                      ease((t - A[1]) / 0.6))
        return im
    text_a(im, (110, 84), "A name from an interpolation", f_big, FG,
           ease((t - A[2]) / 0.8))
    if t >= A[2]:
        _chip(im, dr, (90, 150, 560, 250), "Alvy Ray Smith", "Ed Catmull",
              ease((t - A[2]) / 0.6))
        _chip(im, dr, (600, 150, 1190, 250), "New York Institute of Technology",
              "Computer Graphics Lab — late 1970s", ease((t - A[2]) / 0.6))
    wc = word_onset(3, 3, "classic")
    if t >= wc:
        _band_fit(im, 360, "α × A  +  (1 − α) × B", ease((t - wc) / 0.6),
                  size=40)
        text_a(im, (W / 2, 420), "The classic interpolation — alpha controls the amount of the mix",
               f_lab, MUT, ease((t - wc) / 0.6), anchor="mm")
    if t >= A[5]:
        _chip(im, dr, (600, 480, 1190, 580), "Porter & Duff · 1984",
              "The idea's full algebra", ease((t - A[5]) / 0.6))
    return im


# ==================================================================
# BEAT 4 — One Number, Two Ways to Store It
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "One number, two ways to store it", f_big, FG,
           ease(t / 0.8))
    panel_box(dr, [110, 180, 600, 430])
    text_a(im, (355, 220), "Straight alpha", f_lab, FG, 1.0, anchor="mm")
    dr.rounded_rectangle([210, 260, 500, 340], 10, fill=(40, 170, 70))
    text_a(im, (355, 300), "Green, at full strength", f_sm, FG, 1.0,
           anchor="mm")
    text_a(im, (355, 385), "Alpha kept separate", f_sm, MUT, 1.0, anchor="mm")
    wpng = word_onset(4, 3, "PNG")
    if t >= wpng:
        _chip(im, dr, (200, 460, 510, 540), "PNG", "Stores straight alpha",
              ease((t - wpng) / 0.6))
    u = ease((t - A[4]) / 0.8) if t >= A[4] else 0.0
    if u > 0:
        panel_box(dr, [680, 180, 1170, 430], fill=mix(BG, PANEL, u),
                  edge=mix(BG, EDGE, u))
        text_a(im, (925, 220), "Premultiplied alpha", f_lab, FG, u,
               anchor="mm")
        dr.rounded_rectangle([780, 260, 1070, 340], 10,
                             fill=mix(BG, (24, 96, 42), u))
        text_a(im, (925, 300), "Green, at half strength", f_sm, FG, u,
               anchor="mm")
        text_a(im, (925, 385), "Already scaled by its alpha", f_sm, MUT, u,
               anchor="mm")
    if t >= A[7]:
        _band_fit(im, 620, "In what order do you stack the layers? — the next episode borrows the painters' answer",
                  ease((t - A[8]) / 0.6), size=23)
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
