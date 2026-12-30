"""Animated clips for the episode — What is Porter-Duff? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft
(Ep60 of the 108-episode order). Four beats rendered at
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
from PIL import Image, ImageDraw, ImageFont, ImageFilter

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
TAIL_PAD = {1: 0.36, 2: 0.49, 3: 0.36}  # set from timings.json after ASR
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
# BEAT 1 — Two Pixels, Laid on Top of Each Other
# ==================================================================
def _regions(im, dr, t, t0, labels=True):
    """The four coverage regions of two overlapping pixels."""
    f_lab = F(FB, 24); f_sm = F(FR, 20)
    fx, fy, bx, by, S = 300, 160, 490, 270, 300
    u = ease((t - t0) / 0.9)
    if u <= 0:
        return
    # back (cyan), front (gold), overlap (blend), neither (empty)
    dr.rounded_rectangle([bx, by, bx + S, by + S], 14,
                         fill=mix(BG, (46, 110, 150), u),
                         outline=mix(BG, EDGE, u), width=2)
    dr.rounded_rectangle([fx, fy, fx + S, fy + S], 14,
                         fill=mix(BG, (170, 120, 40), u),
                         outline=mix(BG, EDGE, u), width=2)
    dr.rounded_rectangle([bx, by, fx + S, fy + S], 14,
                         fill=mix(BG, (120, 130, 80), u))
    if labels:
        a = ease((t - t0 - 0.5) / 0.6)
        text_a(im, (fx + 75, fy + 55), "Front only", f_sm, FG, a, anchor="mm")
        text_a(im, (bx + S - 75, by + S - 42), "Back only", f_sm, FG, a,
               anchor="mm")
        text_a(im, ((bx + fx + S) / 2, (by + fy + S) / 2), "Both", f_lab, FG,
               a, anchor="mm")
        text_a(im, (bx + S + 105, fy + 42), "Neither", f_sm, MUT, a,
               anchor="mm")


def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    f_big = F(FB, 32); f_lab = F(FB, 26)
    if t < A[4]:
        pr = _plate("plate-panes.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        if t < A[1]:
            text_a(im, (110, 84), "In 1984, a short paper with a long shadow",
                   f_big, FG, ease(t / 0.8))
        elif t < A[3]:
            text_a(im, (110, 84), "Two pixels — each a color, each an alpha",
                   f_big, FG, ease((t - A[1]) / 0.8))
        else:
            text_a(im, (110, 84), "What are all the sensible ways to combine them?",
                   f_big, FG, ease((t - A[3]) / 0.8))
        if t >= A[0]:
            w84 = word_onset(1, 0, "eighty-four,")
            if t >= w84:
                _chip(im, dr, (800, 560, 1180, 648), "Porter & Duff · 1984",
                      "Compositing Digital Images", ease((t - w84) / 0.6))
        return im
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Four regions to decide", f_big, FG,
           ease((t - A[4]) / 0.8))
    _regions(im, dr, t, A[5])
    if A[6] <= t < A[8]:
        text_a(im, (W / 2, 640),
               "Every operator is a decision about these four regions",
               f_lab, GOLD, ease((t - A[6]) / 0.6), anchor="mm")
    if t >= A[8]:
        names = ["over", "in", "out", "atop", "xor", "plus"]
        for i, nm in enumerate(names):
            wch = word_onset(1, 8, nm + ("," if i < 5 else ""))
            if t >= wch:
                _chip(im, dr, (70 + i * 200, 596, 70 + i * 200 + 170, 662),
                      nm, "", ease((t - wch) / 0.5))
    return im


# ==================================================================
# THE PAIR — one back picture, one front picture (Dec 23, 2026
# rework, owner-approved): a PIL dusk-landscape card (the BACK) and
# a warm smoke wisp with real partial alpha (the FRONT), combined
# by a true Porter-Duff compositor. The flat gold/cyan squares
# these replace could only ever show alpha 0 or 1; the wisp's
# partial coverage makes the "both" region a genuine blend, and
# every operator in beats 2–4 is computed per-pixel from the same
# two pictures — nothing is hand-drawn to look right.
# ==================================================================
def _to_f(img):
    return np.asarray(img).astype(np.float32) / 255.0


def _to_img(a):
    return Image.fromarray(
        (np.clip(a, 0, 1) * 255).round().astype(np.uint8), "RGBA")


def _pd(front, back, op):
    """True Porter-Duff on float straight-RGBA arrays: premultiplied
    math, standard factors (over 1/1−αf, in αb/0, out 1−αb/0,
    atop αb/1−αf, xor 1−αb/1−αf, plus 1/1 clamped).
    Returns float straight RGBA."""
    af = front[..., 3:4]; ab = back[..., 3:4]
    cf = front[..., :3] * af; cb = back[..., :3] * ab
    if op == "over":
        fa, fb = 1.0, 1.0 - af
    elif op == "in":
        fa, fb = ab, 0.0
    elif op == "out":
        fa, fb = 1.0 - ab, 0.0
    elif op == "atop":
        fa, fb = ab, 1.0 - af
    elif op == "xor":
        fa, fb = 1.0 - ab, 1.0 - af
    elif op == "plus":
        fa, fb = 1.0, 1.0
    else:
        raise ValueError(op)
    ao = af * fa + ab * fb
    co = cf * fa + cb * fb
    if op == "plus":
        ao = np.clip(ao, 0.0, 1.0); co = np.clip(co, 0.0, 1.0)
    rgb = np.zeros_like(co)
    np.divide(co, ao, out=rgb, where=ao > 1e-6)
    return np.concatenate([rgb, ao], axis=-1)


def _place(shape, src, x, y):
    """Place a float RGBA array (or PIL image) into a zero canvas of
    shape (h, w, 4) at offset (x, y), clipped to the canvas."""
    a = np.zeros(shape, np.float32)
    arr = _to_f(src) if isinstance(src, Image.Image) else src
    h, w = arr.shape[:2]
    H, W = shape[:2]
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    if x1 > x0 and y1 > y0:
        a[y0:y1, x0:x1] = arr[y0 - y:y1 - y, x0 - x:x1 - x]
    return a


def _landscape_card(cw, ch, seed=11):
    """The BACK picture: a dusk landscape on a bounded card —
    gradient sky running deep blue to an amber horizon, a pale moon
    with a soft glow, three layered mountain ridges, faint stars.
    Alpha is the rounded-rectangle card silhouette (opaque inside),
    so the card reads as one picture with an edge."""
    rng = np.random.default_rng(seed)
    stops_y = [0.0, 0.34, 0.50, 0.57, 0.64, 1.0]
    stops_c = [(14, 24, 58), (42, 60, 112), (120, 98, 128),
               (238, 164, 94), (58, 50, 84), (16, 20, 42)]
    yy = np.linspace(0, 1, ch)
    grad = np.stack([np.interp(yy, stops_y, [c[i] for c in stops_c])
                     for i in range(3)], axis=-1)
    arr = np.repeat(grad[:, None, :], cw, axis=1)
    img = Image.fromarray(arr.astype(np.uint8), "RGB")
    dr = ImageDraw.Draw(img, "RGBA")
    for _ in range(int(cw * ch / 700)):  # faint stars in the upper sky
        sx, sy = rng.random() * cw, rng.random() * ch * 0.40
        dr.point((sx, sy),
                 fill=(255, 255, 255, int(30 + 110 * rng.random())))
    mx, my, mr = cw * 0.70, ch * 0.29, max(6.0, ch * 0.105)
    for r_, a_ in ((2.7, 24), (1.9, 42), (1.45, 66)):
        dr.ellipse([mx - mr * r_, my - mr * r_, mx + mr * r_,
                    my + mr * r_], fill=(240, 226, 190, a_))
    dr.ellipse([mx - mr, my - mr, mx + mr, my + mr],
               fill=(238, 234, 218))
    dr.ellipse([mx - mr * 0.55, my - mr * 0.35, mx + mr * 0.35,
                my + mr * 0.55], fill=(222, 216, 204))
    for base_f, amp_f, col in ((0.60, 0.11, (88, 106, 160)),
                               (0.71, 0.10, (54, 68, 118)),
                               (0.83, 0.08, (29, 37, 72))):
        ph1, ph2 = rng.random() * 6.283, rng.random() * 6.283
        pts = []
        for x in range(0, cw + 8, 8):
            u = x / cw
            y = ch * (base_f
                      - amp_f * (0.55 + 0.45 * math.sin(u * 5.1 + ph1))
                      * (0.6 + 0.4 * math.sin(u * 11.7 + ph2))
                      - 0.03 * math.sin(u * 23.0 + ph1))
            pts.append((x, y))
        pts += [(cw, ch), (0, ch)]
        dr.polygon(pts, fill=col)
    mask = Image.new("L", (cw, ch), 0)
    rad = max(6, ch // 13)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, cw - 1, ch - 1],
                                           rad, fill=255)
    out = img.convert("RGBA")
    out.putalpha(mask)
    ImageDraw.Draw(out).rounded_rectangle([0, 0, cw - 1, ch - 1], rad,
                                          outline=EDGE + (255,),
                                          width=2)
    return out


def _grain(rng, w, h):
    small = Image.fromarray(
        (rng.random((max(2, h // 5), max(2, w // 5))) * 255
         ).astype(np.uint8), "L")
    g = small.resize((w, h), Image.BILINEAR).filter(
        ImageFilter.GaussianBlur(2))
    return np.asarray(g).astype(np.float32) / 255.0


def _smoke(w, h, seed=7):
    """The FRONT picture: a warm smoke wisp with real partial alpha
    — soft gaussian blobs along a drifting spine plus a few detached
    puffs, fine grain so the thin parts stay wispy. Alpha is 0 at
    the edges and rises to ~0.85 in the dense core; the colour runs
    grey-amber at the thin edges to a bright warm core."""
    rng = np.random.default_rng(seed)
    alpha = np.zeros((h, w), np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

    def blob(cx, cy, sig, amp):
        r = int(sig * 2.8)
        x0, x1 = max(0, int(cx - r)), min(w, int(cx + r + 1))
        y0, y1 = max(0, int(cy - r)), min(h, int(cy + r + 1))
        if x1 <= x0 or y1 <= y0:
            return
        g = np.exp(-(((xx[y0:y1, x0:x1] - cx) ** 2) / 1.9
                     + ((yy[y0:y1, x0:x1] - cy) ** 2))
                   / (2 * sig * sig))
        alpha[y0:y1, x0:x1] += amp * g

    n = 64
    for i in range(n):
        u = i / (n - 1)
        cx = (0.03 + 0.94 * u) * w
        cy = h * (0.50 + 0.14 * math.sin(u * 4.3 + 0.7)
                  + 0.05 * math.sin(u * 9.1 + 2.0)) \
            + rng.normal(0, h * 0.018)
        env = math.sin(math.pi * min(1.0, max(0.0, u))) ** 0.65
        blob(cx, cy, h * (0.085 + 0.14 * env)
             * float(0.8 + 0.45 * rng.random()), 0.10 + 0.34 * env)
    for _ in range(7):  # detached puffs around the spine
        u = float(rng.random())
        blob((0.05 + 0.9 * u) * w,
             h * (0.5 + 0.30 * (rng.random() - 0.5)),
             h * float(0.05 + 0.06 * rng.random()), 0.10)
    if alpha.max() > 0:
        alpha *= 0.85 / alpha.max()
    alpha *= 0.78 + 0.45 * _grain(rng, w, h)
    alpha = np.clip(alpha, 0, 0.88)
    dens = np.clip(alpha / 0.85, 0, 1)
    edge = np.array([156, 142, 130], np.float32)
    core = np.array([244, 209, 161], np.float32)
    col = edge[None, None, :] \
        + (core - edge)[None, None, :] * dens[..., None]
    col *= (0.92 + 0.14 * (1 - yy / max(1, h - 1)))[..., None]
    return _to_img(np.concatenate([col / 255.0, alpha[..., None]],
                                  axis=-1))


def _glow(size, rgb, peak=0.55):
    """One dim light as a float straight-RGBA array: constant colour,
    gaussian radial alpha falloff peaking at `peak`, windowed to
    exactly zero at the canvas edge so the disc never clips."""
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    c = (size - 1) / 2.0
    dist = np.sqrt((xx - c) ** 2 + (yy - c) ** 2)
    a = peak * np.exp(-(dist ** 2) / (2 * (size * 0.26) ** 2))
    t = np.clip((size * 0.5 - dist) / (size * 0.14), 0, 1)
    a *= t * t * (3 - 2 * t)
    arr = np.zeros((size, size, 4), np.float32)
    arr[..., 0], arr[..., 1], arr[..., 2] = [v / 255.0 for v in rgb]
    arr[..., 3] = a
    return arr


# ==================================================================
# BEAT 2 — Over: The Painter, as Algebra
# ==================================================================
_B2 = {}


def _beat2_stage():
    if not _B2:
        shape = (260, 1000, 4)
        _B2.update(smoke=_smoke(360, 230, seed=5), shape=shape,
                   back_a=_place(shape, _landscape_card(320, 210),
                                 60, 15))
    return _B2


def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Over — the painter, as algebra", f_big, FG,
           ease(t / 0.8))
    # the two pictures: the landscape card sits as the back; the
    # smoke wisp slides and fades in over it (the composite is the
    # real per-pixel over, computed on a stage canvas at (140, 195))
    st = _beat2_stage()
    u = ease((t - A[1]) / 1.0) if t >= A[1] else 0.0
    fx = int(780 - 380 * u)  # the wisp's left edge, frame coords
    front_a = _place(st["shape"], st["smoke"], fx - 140, 5)
    front_a[..., 3] *= u  # fades in as it slides (invisible at u=0)
    im.alpha_composite(_to_img(_pd(front_a, st["back_a"], "over")),
                       (140, 195))
    dr = ImageDraw.Draw(im)
    text_a(im, (360, 448), "Back", f_sm, FG, 1.0, anchor="mm")
    if u > 0:
        text_a(im, (fx + 180, 448), "Front", f_sm, FG, u, anchor="mm")
    if t >= A[2]:
        _band_fit(im, 500, "α result  =  α front  +  α back × (1 − α front)",
                  ease((t - A[2]) / 0.6), size=30)
    if t >= A[4]:
        _band_fit(im, 548,
                  "Color follows the same shape — then divide by α result",
                  ease((t - A[4]) / 0.6), size=24)
    if t >= A[5]:
        _chip(im, dr, (760, 584, 1180, 672), "Over",
              "In effect, the normal painting operation",
              ease((t - A[5]) / 0.6))
    if t >= A[6]:
        # chaining: three layers fold into one result, then over the next
        for i in range(3):
            x = 240 + i * 90
            dr.rounded_rectangle([x, 120, x + 240, 190], 8,
                                 fill=[(200, 140, 50), (90, 180, 120),
                                       (46, 110, 150)][i], outline=EDGE,
                                 width=1)
        arrow(dr, (810, 155), (950, 155), fill=GOLD, width=4, head=13)
        dr.rounded_rectangle([970, 120, 1130, 190], 8, fill=(120, 130, 80),
                             outline=EDGE, width=1)
        text_a(im, (1050, 155), "Result", f_sm, FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 3 — In, Out, Atop, Xor: The Cookie Cutters
# (Dec 23, 2026 evening rework, owner-approved): the abstract
# smoke-over-landscape panels give way to one practical pair — a
# pale slate-grey gear icon (the BACK) and a translucent amber
# paint wash swept across it (the FRONT) — so each operator reads
# as a real compositing job: stencil print (in), holdout mask
# (out), coloring the icon (atop), the overlap that must cancel
# (xor). Same _pd compositor and true factors, same anchors,
# boxes and panel labels. The wash covers only part of the gear
# and spills past it on both sides, which is what makes in vs
# atop legible at a glance: in keeps only the washed fragment of
# the gear, atop keeps the whole gear.
# ==================================================================
_GW = {}


def _gear_glyph(cw, ch):
    """The BACK picture: a settings-style gear icon in pale slate
    grey, drawn at 4x and downscaled so the silhouette rim carries
    real partial alpha. Opaque inside (the centre hole is part of
    the silhouette), returned as a float straight-RGBA array."""
    SS = 4
    big = Image.new("L", (cw * SS, ch * SS), 0)
    dr = ImageDraw.Draw(big)
    cx, cy = cw * SS * 0.478, ch * SS * 0.5
    r_tip, r_root = ch * SS * 0.44, ch * SS * 0.355
    r_hole = ch * SS * 0.155
    dr.ellipse([cx - r_root, cy - r_root, cx + r_root, cy + r_root],
               fill=255)
    for i in range(8):
        a = 2 * math.pi * i / 8
        dx, dy = math.cos(a), math.sin(a)
        px, py = -dy, dx
        w1, w2 = r_tip * 0.30, r_tip * 0.185
        pts = [(cx + dx * r_root * 0.9 + px * w1,
                cy + dy * r_root * 0.9 + py * w1),
               (cx + dx * r_tip + px * w2, cy + dy * r_tip + py * w2),
               (cx + dx * r_tip - px * w2, cy + dy * r_tip - py * w2),
               (cx + dx * r_root * 0.9 - px * w1,
                cy + dy * r_root * 0.9 - py * w1)]
        dr.polygon(pts, fill=255)
    dr.ellipse([cx - r_hole, cy - r_hole, cx + r_hole, cy + r_hole],
               fill=0)
    mask = big.resize((cw, ch), Image.LANCZOS)
    arr = np.zeros((ch, cw, 4), np.float32)
    arr[..., 0], arr[..., 1], arr[..., 2] = \
        178 / 255.0, 186 / 255.0, 198 / 255.0
    arr[..., 3] = np.asarray(mask).astype(np.float32) / 255.0
    return arr


def _paint_wash(cw, ch, seed=31):
    """The FRONT picture: a translucent amber paint wash — a
    soft-edged diagonal band dragged across the canvas, alpha 0 at
    its edges rising to ~0.85 at the core, narrower than the gear
    (92 px against its 152) and spilling past it on both sides.
    Returned as a float straight-RGBA array."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32)
    cx0, cy0 = cw / 2.0, ch / 2.0
    th = math.radians(-16.0)
    d = -(xx - cx0) * math.sin(th) + (yy - cy0) * math.cos(th)
    s = (xx - cx0) * math.cos(th) + (yy - cy0) * math.sin(th)
    u = np.clip(1.0 - np.abs(d) / 46.0, 0.0, 1.0)
    prof = u * u * (3 - 2 * u)
    taper = np.clip((s + 218.0) / 55.0, 0.0, 1.0) \
        * np.clip((218.0 - s) / 55.0, 0.0, 1.0)
    taper = taper * taper * (3 - 2 * taper)
    alpha = 0.85 * prof * taper
    alpha *= 0.92 + 0.16 * _grain(rng, cw, ch)
    alpha = np.clip(alpha, 0.0, 0.88)
    arr = np.zeros((ch, cw, 4), np.float32)
    arr[..., 0], arr[..., 1], arr[..., 2] = \
        243 / 255.0, 170 / 255.0, 66 / 255.0
    arr[..., 3] = alpha
    return arr


def _gw_pair():
    if not _GW:
        back = _gear_glyph(450, 172)
        front = _paint_wash(450, 172)
        _GW.update(back=back, front=front,
                   over=_pd(front, back, "over"),
                   res={op: _pd(front, back, op)
                        for op in ("in", "out", "atop", "xor")})
    return _GW


def _op_panel(im, dr, box, kind, label, t, t0):
    """One operator panel with the three-step choreography on its
    narration anchor t0: (1) ingredients — the gear fades in, the
    wash wipes across and settles into the plain overlap; (2) the
    operation lands as the operator is named — the picture
    resolves to the true _pd result; (3) hold on the result."""
    PRE = 3.4
    if t < t0 - PRE:
        return
    P = _gw_pair()
    x0, y0, x1, y1 = box
    ba = ease((t - (t0 - PRE)) / 0.5)
    panel_box(dr, box, fill=mix(BG, PANEL, ba), edge=mix(BG, EDGE, ba))
    gf = ease((t - (t0 - PRE)) / 0.7)
    wu = ease_out((t - (t0 - PRE + 0.8)) / 1.5)
    back_t = P["back"].copy()
    back_t[..., 3] *= gf
    front_t = P["front"].copy()
    if wu < 1.0:
        edge_x = -30.0 + 510.0 * wu
        xs = np.arange(450, dtype=np.float32)[None, :, None]
        rev = np.clip((edge_x - xs) / 36.0, 0.0, 1.0)
        rev = rev * rev * (3 - 2 * rev)
        front_t[..., 3:4] *= rev
    ing = _pd(front_t, back_t, "over")
    res = ease((t - t0) / 0.65)
    if res <= 0.0:
        pic = ing
    elif res >= 1.0:
        pic = P["res"][kind]
    else:
        pic = ing * (1.0 - res) + P["res"][kind] * res
    im.alpha_composite(_to_img(pic), (x0 + 35, y0 + 22))
    text_a(im, ((x0 + x1) / 2, y1 - 34), label, F(FB, 24), FG, ba,
           anchor="mm")


def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26)
    text_a(im, (110, 84), "One pixel's coverage, used as a stencil", f_big, FG,
           ease(t / 0.8))
    panels_spec = [
        ("in", "In — clipped to the back", A[1]),
        ("out", "Out — held out by the back", A[2]),
        ("atop", "Atop — inside the back's shape", A[4]),
        ("xor", "Xor — each where the other is not", A[6]),
    ]
    boxes = [(90, 170, 610, 420), (670, 170, 1190, 420),
             (90, 450, 610, 680), (670, 450, 1190, 680)]
    for (kind, lab, t0), box in zip(panels_spec, boxes):
        _op_panel(im, dr, box, kind, lab, t, t0)
    # (Dec 24, 2026 trim: the reverse-twin sentence and its rover /
    # rin / rout / ratop chips are cut with the narration.)
    return im


# ==================================================================
# BEAT 4 FINALE — the arithmetic underneath, performed (Dec 23,
# 2026 evening rework, owner-approved): the text-over-black close
# (three lines fading in on BG, then the chip) is replaced by the
# sentences acted out. S8 plays as three vignettes — photo-editor
# layers stacking with a real over, an OS window sliding over a
# desktop with an honestly composited soft shadow, a game
# particle bursting with real plus. S9 is the storage cascade: a
# row of pixels, each colour chip scaling by its alpha until the
# row sits stored premultiplied. S10 folds the stored row into a
# strip that slides down and clicks into place as the Next chip
# fades in around it. The plus scene and the algebra plate
# (S1–S7) are unchanged; only the t >= A[7] scene is new.
# (Dec 24, 2026 trim: sentence indices shifted — the vignette
# sentence is now A[6], storage A[7], the close A[8]; the scene
# structure above is unchanged.)
# ==================================================================
_F4 = {}
_SWATCH = [((255, 92, 80), 1.00), ((255, 214, 90), 0.80),
           ((90, 200, 255), 0.62), ((110, 220, 130), 0.45),
           ((235, 130, 205), 0.30), ((255, 166, 66), 0.16)]


def _f4_assets():
    if not _F4:
        _F4.update(
            card_a=_landscape_card(340, 220, seed=3),
            card_b=_landscape_card(340, 220, seed=29),
            plate=_landscape_card(860, 385, seed=41),
            glow_main=_glow(300, (255, 166, 66), peak=0.85),
            glow_core=_glow(140, (255, 240, 210), peak=0.9),
            sparks=[_glow(s, (255, 190, 90), peak=0.7)
                    for s in (64, 88, 56, 76, 96)])
    return _F4


def _fade(img, a):
    if img is None or a <= 0.0:
        return None
    if a >= 0.999:
        return img
    img = img.copy()
    img.putalpha(img.split()[3].point(lambda v: int(v * a)))
    return img


def _vig_editor(lt):
    """Vignette 1 — a photo editor stacking its layers: two
    landscape cards on a stage, the second sliding in over the
    first, combined with the real over throughout."""
    A4 = _f4_assets()
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    panel_box(dr, (190, 160, 1090, 545))
    shape = (340, 740, 4)
    back = _place(shape, A4["card_a"], 25, 55)
    bx = int(760 - 460 * ease_out(lt / 2.4))
    front = _place(shape, A4["card_b"], bx, 85)
    im.alpha_composite(_to_img(_pd(front, back, "over")), (270, 195))
    return im


def _window(im, x, y, w, h, body, bar):
    """One OS window with an honestly composited soft shadow:
    shadow layer (blurred black rounded rect) over whatever is
    beneath, then the window body over that — plain over, twice."""
    sh = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([26, 26, 26 + w, 26 + h], 12,
                                         fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    im.alpha_composite(sh, (x + 14 - 26, y + 18 - 26))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([x, y, x + w, y + h], 12, fill=body + (255,),
                         outline=EDGE + (255,), width=2)
    dr.rounded_rectangle([x, y, x + w, y + 40], 12, fill=bar + (255,))
    dr.rectangle([x, y + 22, x + w, y + 40], fill=bar + (255,))
    dr.line([x, y + 40, x + w, y + 40], fill=EDGE + (255,), width=2)
    for i, dc in enumerate([(205, 95, 85), (222, 182, 92),
                            (112, 202, 122)]):
        cx = x + 20 + i * 22
        dr.ellipse([cx - 6, y + 14, cx + 6, y + 26], fill=dc + (255,))


def _vig_window(lt):
    """Vignette 2 — an operating system drawing one window over
    another: a dim window already sits on the desktop; a brighter
    one slides in from the upper right and settles over it."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([190, 160, 1090, 545], 14,
                         fill=(34, 42, 58, 255), outline=EDGE + (255,),
                         width=2)
    for gx in range(228, 1078, 46):
        for gy in range(198, 538, 46):
            dr.ellipse([gx, gy, gx + 4, gy + 4], fill=(255, 255, 255, 26))
    _window(im, 285, 225, 400, 235, (52, 62, 80), (64, 76, 96))
    u = ease_out(lt / 2.6)
    x = int(745 + (445 - 745) * u)
    y = int(105 + (262 - 105) * u)
    _window(im, x, y, 430, 255, (92, 106, 128), (108, 124, 148))
    return im


def _vig_particle(lt):
    """Vignette 3 — a game engine blending a particle into the
    scene: a warm glow bursts over a darkened landscape plate,
    combined with the real plus, so the overlap brightens past
    either source."""
    A4 = _f4_assets()
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    stage = _to_f(A4["plate"]).copy()
    stage[..., :3] *= 0.5
    cx, cy = 430, 192
    g = ease_out(lt / 1.8)

    def add(arr, px, py, scale):
        nonlocal stage
        if scale <= 0.0:
            return
        a = arr.copy()
        a[..., 3] *= scale
        stage = _pd(_place(stage.shape, a, px, py), stage, "plus")

    size = int(90 + 210 * g)
    main = _to_img(A4["glow_main"]).resize((size, size), Image.BILINEAR)
    add(_to_f(main), cx - size // 2, cy - size // 2, 0.25 + 0.75 * g)
    cs = int(50 + 90 * g)
    core = _to_img(A4["glow_core"]).resize((cs, cs), Image.BILINEAR)
    add(_to_f(core), cx - cs // 2, cy - cs // 2, g)
    offs = [(-160, -65), (135, -95), (175, 55), (-125, 85), (35, -150)]
    for i, (ox, oy) in enumerate(offs):
        arr = A4["sparks"][i]
        s = arr.shape[0]
        add(arr, cx + ox - s // 2, cy + oy - s // 2,
            ease_out((lt - 0.5 - i * 0.35) / 0.9))
    im.alpha_composite(_to_img(stage), (210, 168))
    return im


def _cascade(im, t, A):
    """S9 + S10: the storage cascade and the fold. Six pixels in a
    row — a colour chip beside its alpha chip — and one by one,
    left to right, each colour chip scales by its alpha until the
    whole row sits stored the way the algebra assumes. Then the
    alpha chips fade, the stored colours fold into a single strip,
    the strip slides down and clicks into place, and the Next
    chip fades in around it."""
    ga = ease((t - A[7]) / 0.4)
    ft = t - A[8]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(lay)
    f_xa = F(FB, 24); f_lab = F(FR, 17)
    fu = ease(ft / 1.7) if ft > 0 else 0.0
    dy = 44.0 * ease_out((ft - 1.7) / 0.8) if ft > 1.7 else 0.0
    aa = 1.0 - ease(ft / 0.5) if ft > 0 else 1.0
    strip = (713, 438 + dy, 1167, 472 + dy)
    if fu > 0.0:
        edge = GOLD if 2.5 < ft < 3.3 else EDGE
        panel_box(dr, [int(v) for v in strip],
                  fill=mix(BG, PANEL, fu), edge=mix(BG, edge, fu), r=8)
    for i, (col, a) in enumerate(_SWATCH):
        px = 82 + i * 190
        start = A[7] + 1.0 + i * 1.45
        p = clamp((t - start) / 1.0)
        u = ease(p)
        disp = tuple(int(round(c * (1.0 - u * (1.0 - a)))) for c in col)
        cell = (717 + i * 74.3, 442 + dy, 717 + (i + 1) * 74.3 - 4,
                468 + dy)
        bx = px + (cell[0] - px) * fu
        by = 258 + (cell[1] - 258) * fu
        bw = 78 + (cell[2] - cell[0] - 78) * fu
        bh = 78 + (cell[3] - cell[1] - 78) * fu
        rad = max(4, int(10 - 4 * fu))
        oc = GOLD if 0.0 < p < 1.0 else EDGE
        dr.rounded_rectangle([bx, by, bx + bw, by + bh], rad,
                             fill=disp + (255,), outline=oc + (255,),
                             width=2)
        if aa > 0.0:
            glev = int(round(a * 255))
            tile = Image.new("RGBA", (78, 78), (glev, glev, glev, 255))
            ImageDraw.Draw(tile).rounded_rectangle(
                [0, 0, 77, 77], 10, outline=EDGE + (255,), width=2)
            tile = _fade(tile, aa)
            if tile is not None:
                lay.alpha_composite(tile, (px + 88, 258))
            text_a(lay, (px + 88 + 39, 352), "α", f_lab, MUT, ga * aa,
                   anchor="mm")
            text_a(lay, (px + 39, 352), "color", f_lab, MUT, ga * aa,
                   anchor="mm")
        if 0.0 < p < 1.0:
            text_a(lay, (px + 83, 226), "× α", f_xa, GOLD,
                   math.sin(math.pi * p) * ga, anchor="mm")
    lay = _fade(lay, ga)
    if lay is not None:
        im.alpha_composite(lay, (0, 0))
    if ft > 2.3:
        dr2 = ImageDraw.Draw(im)
        _chip(im, dr2, (700, 520, 1180, 620),
              "Next — premultiplied alpha",
              "The storage the algebra quietly assumed",
              ease((ft - 2.3) / 0.6))


def _finale(im, t, A):
    """Beat 4, t >= A[6]: the vignette sentence's three vignettes
    crossfading on the spoken clause onsets, then the cascade. The
    header rides over the vignettes and fades as the storage
    sentence begins."""
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26)
    try:
        t_os = word_onset(4, 6, "when", occ=1)
        t_game = word_onset(4, 6, "when", occ=2)
    except Exception:
        t_os, t_game = A[6] + 4.7, A[6] + 9.4
    ha = ease((t - A[6]) / 0.8) * (1.0 - ease((t - A[7]) / 0.6))
    if ha > 0:
        text_a(im, (110, 84), "The arithmetic underneath it all",
               f_big, FG, ha)
    if t < A[7] + 0.35:
        e1 = 1.0 - ease((t - t_os + 0.3) / 0.6)
        e2 = ease((t - t_os + 0.3) / 0.6) \
            * (1.0 - ease((t - t_game + 0.3) / 0.6))
        e3 = ease((t - t_game + 0.3) / 0.6) \
            * (1.0 - ease((t - A[7] + 0.1) / 0.5))
        caps = ["A photo editor stacking its layers",
                "An operating system drawing one window over another",
                "A game engine blending a particle into the scene"]
        for env, vig, lt, cap in (
                (e1, _vig_editor, t - A[6], caps[0]),
                (e2, _vig_window, t - (t_os - 0.3), caps[1]),
                (e3, _vig_particle, t - (t_game - 0.3), caps[2])):
            if env > 0.003:
                lay = _fade(vig(max(0.0, lt)), env)
                if lay is not None:
                    im.alpha_composite(lay, (0, 0))
                text_a(im, (W / 2, 588), cap, f_lab, FG, env,
                       anchor="mm")
    if t >= A[7]:
        _cascade(im, t, A)

# ==================================================================
# BEAT 4 — Plus, and the Shape of the Whole Family
# ==================================================================
_B4 = {}


def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[4]:
        text_a(im, (110, 84), "One member breaks the pattern", f_big, FG,
               ease(t / 0.8))
        # two dim lights occupy one pixel: a warm glow and a cool
        # glow, each on its own panel; below, the same two glows
        # overlapped and combined with the real plus — the lens
        # where they cross is brighter than either source.
        if not _B4:
            gw = _glow(176, (255, 166, 66), peak=0.62)
            gc = _glow(176, (96, 156, 255), peak=0.62)
            shape = (140, 460, 4)
            # the same two lights, centres 84 px apart so they truly
            # overlap: the lens where they cross sums both lights
            plus = _pd(_place(shape, _glow(150, (255, 166, 66),
                                           peak=0.8), 113, -5),
                       _place(shape, _glow(150, (96, 156, 255),
                                           peak=0.8), 197, -5),
                       "plus")
            _B4.update(gw=_to_img(gw), gc=_to_img(gc),
                       plus=_to_img(plus))
        for i, (lab, gl) in enumerate([("Front light", _B4["gw"]),
                                       ("Back light", _B4["gc"])]):
            x = 220 + i * 460
            panel_box(dr, [x, 240, x + 380, 420])
            im.alpha_composite(gl, (x + 190 - 88, 330 - 88))
            dr = ImageDraw.Draw(im)
            text_a(im, (x + 190, 330), lab, f_lab, FG, 1.0, anchor="mm")
        if t >= A[1]:
            u = ease((t - A[1]) / 0.9)
            panel_box(dr, [410, 470, 870, 610],
                      fill=mix(BG, PANEL, u), edge=mix(BG, EDGE, u))
            pic = _B4["plus"]
            if u < 0.999:
                pic = pic.copy()
                pic.putalpha(pic.split()[3].point(
                    lambda v: int(v * u)))
            im.alpha_composite(pic, (410, 470))
            if u > 0:  # soft dark pill behind the caption: the line
                # crosses the bright lens, so it needs a backing to
                # stay legible end to end
                pill = Image.new("RGBA", (520, 48), (0, 0, 0, 0))
                ImageDraw.Draw(pill).rounded_rectangle(
                    [0, 0, 519, 47], 24,
                    fill=(0, 0, 0, int(120 * u)))
                im.alpha_composite(pill, (640 - 260, 540 - 24))
            text_a(im, (640, 540), "Added — brighter than either", f_lab,
                   FG, u, anchor="mm")
            text_a(im, (640, 452), "+", F(FB, 44), GOLD, u, anchor="mm")
        return im
    if t < A[6]:
        pr = _plate("plate-panes.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t - A[4], 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[4]) / 0.8))
        text_a(im, (110, 84), "Not a list of effects — an algebra", f_big, FG,
               ease((t - A[4]) / 0.8))
        if t >= A[5]:
            _paste_band(im, ease((t - A[5]) / 0.6))
            _band_fit(im, 610,
                      "A small set of operators — chained and combined to build any stacking",
                      ease((t - A[5]) / 0.6))
        return im
    _finale(im, t, A)
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
