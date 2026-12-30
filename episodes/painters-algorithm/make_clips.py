"""Animated clips for the episode — What is Painter's Algorithm? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft
(Ep59 of the 108-episode order). Four beats rendered at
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
TAIL_PAD = {1: 0.53, 2: 0.45, 3: 0.53}  # set from timings.json after ASR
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
# BEAT 1 — Paint the Far Things First
# ==================================================================
def _layer_scene(im, dr, t, A, labels=True):
    """A landscape painted back to front in three passes."""
    f_lab = F(FB, 26); f_sm = F(FR, 21)
    # pass 1: sky + distant mountains (from A[1])
    u1 = ease((t - A[1]) / 1.2) if t >= A[1] else 0.0
    if u1 > 0:
        dr.rectangle([140, 150, 1140, 470], fill=mix(BG, (38, 52, 84), u1))
        mts = [(140, 470), (330, 270), (470, 380), (620, 240), (790, 390),
               (930, 290), (1140, 470)]
        dr.polygon(mts, fill=mix(BG, (86, 102, 138), u1))
        if labels:
            text_a(im, (170, 176), "1 · Sky and distant mountains", f_sm,
                   GOLD, u1)
    # pass 2: meadows (from A[2])
    u2 = ease((t - A[2]) / 1.2) if t >= A[2] else 0.0
    if u2 > 0:
        dr.polygon([(140, 470), (1140, 430), (1140, 560), (140, 560)],
                   fill=mix(BG, (52, 92, 58), u2))
        if labels:
            text_a(im, (170, 520), "2 · Meadows", f_sm, GOLD, u2)
    # pass 3: trees (from A[3])
    u3 = ease((t - A[3]) / 1.2) if t >= A[3] else 0.0
    if u3 > 0:
        for tx, th in [(300, 150), (520, 110), (880, 170), (1010, 120)]:
            dr.rectangle([tx - 7, 560 - th * 0.45, tx + 7, 560],
                         fill=mix(BG, (66, 48, 32), u3))
            dr.ellipse([tx - th * 0.42, 560 - th, tx + th * 0.42,
                        560 - th * 0.32], fill=mix(BG, (34, 84, 44), u3))
        if labels:
            text_a(im, (170, 596), "3 · Trees", f_sm, GOLD, u3)
    dr.rectangle([140, 150, 1140, 560], outline=EDGE, width=2)


def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    f_big = F(FB, 32); f_lab = F(FB, 26)
    if t < A[1]:
        pr = _plate("plate-vista.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Ask a painter how to put a landscape on canvas",
               f_big, FG, ease(t / 0.8))
        return im
    dr = ImageDraw.Draw(im)
    if t < A[5]:
        _layer_scene(im, dr, t, A)
        if t >= A[4]:
            text_a(im, (W / 2, 640),
                   "A nearer thing simply covers what is already there",
                   f_lab, FG, ease((t - A[4]) / 0.6), anchor="mm")
        return im
    if t < A[7]:
        # Trim (Dec 24, 2026): the old sentence 8 ("Whatever a nearer
        # polygon covers…") is cut, so the "Visibility is not
        # calculated" band that rode on it is gone; the scene now
        # ends at the new sentence 8 (the painter's-name landing).
        _layer_scene(im, dr, t, A, labels=False)
        w72 = word_onset(1, 5, "seventy-two")
        if t >= w72:
            _chip(im, dr, (760, 84, 1170, 172), "Newell, Newell & Sancha · 1972",
                  "The hidden-surface problem, solved by sorting",
                  ease((t - w72) / 0.6))
        if t >= A[6]:
            text_a(im, (W / 2, 640), "Sort by depth — draw back to front",
                   f_lab, GOLD, ease((t - A[6]) / 0.6), anchor="mm")
        return im
    pr = _plate("plate-canvas.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t - A[7], 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[7]) / 0.8))
    text_a(im, (110, 84), "The painter's algorithm", f_big, FG,
           ease((t - A[7]) / 0.8))
    wds = word_onset(1, 8, "depth")
    if t >= wds:
        _chip(im, dr, (880, 560, 1180, 648), "Depth sorting", "",
              ease((t - wds) / 0.6))
    return im


# ==================================================================
# BEAT 2 — An Order, Not a Measurement
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "An order, not a measurement", f_big, FG,
           ease(t / 0.8))
    # Trim (Dec 24, 2026): old sentences 2, 6 and 7 are cut; the
    # anchors below are remapped to the new sentence numbering
    # (new 2 = old 3, new 4 = old 5, new 5 = old 8, new 6 = old 9,
    # new 7 = old 10). The Tree card now fades in just after the
    # title — its old anchor sentence ("never asks how far away")
    # is one of the cuts.
    if t < A[3]:
        # two overlapping cards; the only question: which hides which?
        dr.rounded_rectangle([300, 220, 760, 480], 12, fill=(86, 102, 138),
                             outline=EDGE, width=2)
        text_a(im, (530, 250), "Meadow", f_lab, FG, 1.0, anchor="mm")
        a = ease((t - 0.9) / 0.8) if t >= 0.9 else 0.0
        if a > 0:
            dr.rounded_rectangle([560, 300, 980, 540], 12,
                                 fill=mix(BG, (34, 84, 44), a),
                                 outline=mix(BG, EDGE, a), width=2)
            text_a(im, (770, 330), "Tree", f_lab, FG, a, anchor="mm")
        if t >= A[1]:
            text_a(im, (W / 2, 620), "Does this object hide part of that one?",
                   f_lab, GOLD, ease((t - A[1]) / 0.6), anchor="mm")
        if t >= A[2]:
            text_a(im, (W / 2, 660), "If it does, it must be painted later",
                   f_sm, MUT, ease((t - A[2]) / 0.6), anchor="mm")
        return im
    if t < A[4]:
        # a valid depth order — only occlusion relations matter
        rows = [("Mountains", "painted first"), ("Meadows", ""),
                ("Trees", "painted last")]
        for i, (name, note) in enumerate(rows):
            y = 210 + i * 110
            u = ease((t - A[3] - i * 0.5) / 0.6)
            if u <= 0:
                continue
            panel_box(dr, [340, y, 940, y + 84], fill=mix(BG, PANEL, u),
                      edge=mix(BG, EDGE, u))
            text_a(im, (380, y + 42), f"{i + 1} · {name}", f_lab, FG, u,
                   anchor="lm")
            if note:
                text_a(im, (910, y + 42), note, f_sm, MUT, u, anchor="rm")
        return im
    if t < A[5]:
        # cheap in memory: a list and a canvas — no per-pixel depth.
        # The validity band opens this scene: it paraphrases the
        # depth-order definition the previous sentence just gave
        # (its own narration sentence was cut in the trim).
        text_a(im, (W / 2, 620),
               "Any order that respects occlusion is a valid one",
               f_lab, GOLD, ease((t - A[4]) / 0.6), anchor="mm")
        panel_box(dr, [150, 200, 620, 520])
        text_a(im, (385, 240), "A sorted list", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (385, 300), "and a canvas", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (385, 380), "No per-pixel bookkeeping", f_sm, MUT, 1.0,
               anchor="mm")
        panel_box(dr, [660, 200, 1130, 520])
        for gy in range(6):
            for gx in range(8):
                dr.rectangle([690 + gx * 52, 240 + gy * 42,
                              690 + gx * 52 + 40, 240 + gy * 42 + 30],
                             outline=EDGE, width=1)
        dr.line([690, 230, 1100, 490], fill=RED, width=5)
        dr.line([690, 490, 1100, 230], fill=RED, width=5)
        text_a(im, (895, 552), "No depth stored for every point", f_sm, MUT,
               1.0, anchor="mm")
        return im
    # the price: paint that will be buried anyway
    dr.rounded_rectangle([240, 190, 1040, 520], 12, fill=(86, 102, 138),
                         outline=EDGE, width=2)
    cov = ease((t - A[6]) / 2.2) if t >= A[6] else 0.0
    if cov > 0:
        dr.rounded_rectangle([240, 190, 240 + 800 * cov, 520], 12,
                             fill=(34, 84, 44))
        pct = int(round(78 * cov))
        text_a(im, (W / 2, 580), f"{pct}% of the paint ends up buried",
               f_lab, GOLD, 1.0, anchor="mm")
    text_a(im, (W / 2, 640), "Wasted paint — spent on pixels nobody will see",
           f_lab, FG, ease((t - A[5]) / 0.6), anchor="mm")
    return im


def _quad_pts(cx, cy, ang_deg, length, width):
    """Corners of a rotated rectangle (a 'plank') centred at (cx, cy)."""
    a = math.radians(ang_deg)
    ux, uy = math.cos(a), math.sin(a)
    vx, vy = -uy, ux
    hl, hw = length / 2, width / 2
    return [(cx + ux * hl + vx * hw, cy + uy * hl + vy * hw),
            (cx + ux * hl - vx * hw, cy + uy * hl - vy * hw),
            (cx - ux * hl - vx * hw, cy - uy * hl - vy * hw),
            (cx - ux * hl + vx * hw, cy - uy * hl + vy * hw)]


def _clip_convex(subject, clip):
    """Sutherland–Hodgman clip of a polygon against a convex polygon."""
    def inside(p, a, b):
        return (b[0] - a[0]) * (p[1] - a[1]) \
            - (b[1] - a[1]) * (p[0] - a[0]) >= 0
    area = 0.0
    for i in range(len(clip)):
        x1, y1 = clip[i]
        x2, y2 = clip[(i + 1) % len(clip)]
        area += x1 * y2 - x2 * y1
    if area < 0:
        clip = clip[::-1]
    out = list(subject)
    for i in range(len(clip)):
        a, b = clip[i], clip[(i + 1) % len(clip)]
        if not out:
            break
        inp, out = out, []
        for j in range(len(inp)):
            cur, prv = inp[j], inp[j - 1]
            ci, pi = inside(cur, a, b), inside(prv, a, b)
            if ci != pi:
                dx, dy = cur[0] - prv[0], cur[1] - prv[1]
                ex, ey = b[0] - a[0], b[1] - a[1]
                den = dx * ey - dy * ex
                s = ((a[0] - prv[0]) * ey - (a[1] - prv[1]) * ex) / den \
                    if den else 0.0
                out.append((prv[0] + dx * s, prv[1] + dy * s))
            if ci:
                out.append(cur)
    return out


def _plank(dr, pts, col, u):
    if u <= 0:
        return
    dr.polygon(pts, fill=mix(BG, col, u))
    dr.line(pts + [pts[0]], fill=mix(BG, EDGE, u), width=2, joint="curve")


# ==================================================================
# BEAT 3 — The Cycles That Break It
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "The cycles that break it", f_big, FG, ease(t / 0.8))
    if t < A[4]:
        # Three long planks in a ring (Dec 23, 2026 fix — the old
        # scene drew three disjoint bars that never overlapped, so
        # the "cycle" was invisible). The planks lie along the sides
        # of a triangle, extended past the corners, so each pair
        # crosses exactly once. The layering follows the narration
        # exactly ("the first covers the second, the second covers
        # the third, and the third, reaching around, covers the
        # first"): the planks are DRAWN in reverse order (3, 2, 1)
        # so plank 1 lies over plank 2 at the bottom-right corner
        # and plank 2 over plank 3 at the bottom-left; the closing
        # crossing at the top is drawn as a patch (plank 3's
        # intersection with plank 1, redrawn in plank 3's colour
        # after plank 1 is down). Appearance stagger is unchanged.
        cols = [(200, 120, 90), (90, 160, 200), (120, 190, 120)]
        planks = [_quad_pts(767, 345, 43.3, 500, 96),
                  _quad_pts(640, 465, 0.0, 500, 96),
                  _quad_pts(512, 345, -43.3, 500, 96)]
        centres = [(767, 345), (640, 465), (512, 345)]
        order = [(0, A[2]), (1, A[2] + 0.4), (2, A[2] + 0.8)]
        us = {}
        for bi, t0 in order:
            if t < t0:
                continue
            us[bi] = ease((t - t0) / 0.7)
        for bi in (2, 1, 0):
            if bi in us:
                _plank(dr, planks[bi], cols[bi], us[bi])
        if us.get(2, 0.0) > 0:
            patch = _clip_convex(planks[2], planks[0])
            if len(patch) >= 3:
                u3 = us[2]
                dr.polygon(patch, fill=mix(BG, cols[2], u3))
                dr.line(patch + [patch[0]], fill=mix(BG, EDGE, u3),
                        width=2, joint="curve")
        for bi, t0 in order:
            if bi in us:
                text_a(im, centres[bi], f"Polygon {bi + 1}", f_lab, FG,
                       us[bi], anchor="mm")
        text_a(im, (W / 2, 580),
               "Each one covers the next — the ring has no back and no front",
               f_lab, GOLD, ease((t - A[3]) / 0.6), anchor="mm")
        return im
    if t < A[6]:
        # two cards piercing each other
        dr.polygon([(280, 240), (760, 180), (820, 420), (340, 480)],
                   fill=(200, 120, 90), outline=EDGE)
        dr.polygon([(460, 440), (940, 480), (1000, 240), (520, 200)],
                   fill=(90, 160, 200), outline=EDGE)
        dr.polygon([(520, 200), (760, 180), (820, 420), (700, 380),
                    (560, 330)], fill=(150, 130, 140), outline=EDGE)
        if t >= A[5]:
            text_a(im, (W / 2, 600),
                   "The problem is not the order — it is the pieces",
                   f_lab, GOLD, ease((t - A[5]) / 0.6), anchor="mm")
        return im
    # the rescue: cut along the intersection (the beat's close —
    # Trim, Dec 24, 2026: the reverse painter's passage and its
    # scene are cut; the beat now ends on the rescue).
    dr.polygon([(280, 240), (760, 180), (820, 420), (340, 480)],
               fill=(200, 120, 90), outline=EDGE)
    dr.polygon([(460, 440), (940, 480), (1000, 240), (520, 200)],
               fill=(90, 160, 200), outline=EDGE)
    u = ease((t - A[6]) / 1.0)
    if u > 0:
        dr.line([520, 200, 820, 420], fill=FG, width=int(2 + 3 * u))
        text_a(im, (W / 2, 580), "Cut along the intersections — every piece gets its place",
               f_lab, FG, u, anchor="mm")
    if t >= A[7]:
        wnv = word_onset(3, 7, "Newell's")
        if t >= wnv:
            _chip(im, dr, (800, 84, 1180, 172), "Newell's algorithm",
                  "The extended version — test and cut as it goes",
                  ease((t - wnv) / 0.6))
    return im


# ==================================================================
# BEAT 4 — Alpha Still Needs the Painter
# ==================================================================
# Beat 4 rework (Dec 23, 2026 — owner-approved proposal
# files/doc-review/ep23-alpha-requires-painter-proposal-2026-12-23.md):
# the Z-buffer framing is gone; the beat argues that alpha REQUIRES
# the painter's order, shown on a procedural car-interior plate
# with a tinted glass pane (alpha 0.35) composited with real
# per-pixel over math; every readout is sampled from the computed
# arrays. Anchor map (the approved text splits into 12 sentences):
# scene 1 (the principle; ingredient strip lands at A[3]) A[0]-A[3];
# scene 2 (the two orders) A[4]-A[7] — glass alone over darkness
# with the back slot EMPTY (A[4]-A[5]); the right order built on
# A[6] (interior wipes in first, then the glass blends over it);
# the failure on A[7] (the glass-first frame returns, and at the
# second "paint" the interior wipes over it and the tint dies);
# scene 3 A[8]-A[11] — the two outcomes as thumbnails (A[8]), then
# the vista close with the reworded summary band (A[9]) and the
# closing chip (A[11]).

_GLASS_TINT = (250, 176, 92)
_GLASS_ALPHA = 0.35
_PANE_BOX = (395, 130, 885, 505)
_MARKER = (640, 300)  # (x, y) of the decomposed pane pixel

_glass_cache = {}


def _car_interior():
    """Procedural car-interior plate (1280x720): the view from the
    back seat — daylight through the windshield, A-pillars,
    dashboard band, steering wheel, two front seat backs. PIL
    shapes/gradients with soft blurs, cinematic register, no
    people, no readable text."""
    if "img" in _glass_cache:
        return _glass_cache["img"]
    from PIL import ImageFilter
    grad = np.zeros((H, W, 3), dtype=np.float32)
    stops = [(0.0, (104, 126, 152)), (0.38, (172, 172, 158)),
             (0.52, (198, 182, 148)), (0.75, (120, 112, 100)),
             (1.0, (52, 50, 50))]
    ys = np.linspace(0, 1, H)
    for i in range(len(stops) - 1):
        y0, c0 = stops[i]
        y1, c1 = stops[i + 1]
        m = (ys >= y0) & (ys <= y1)
        u = ((ys[m] - y0) / max(y1 - y0, 1e-6))[:, None]
        grad[m] = np.array(c0, dtype=np.float32) * (1 - u)[..., None] \
            + np.array(c1, dtype=np.float32) * u[..., None]
    img = Image.fromarray(grad.astype(np.uint8), "RGB").convert("RGBA")
    sil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sil)
    ds.polygon([(0, 330), (220, 268), (430, 318), (640, 282),
                (880, 322), (1080, 272), (1280, 326), (1280, 380),
                (0, 380)], fill=(74, 80, 92, 150))
    ds.rectangle([0, 350, W, 430], fill=(66, 68, 74, 120))
    img.alpha_composite(sil.filter(ImageFilter.GaussianBlur(6)))
    dr = ImageDraw.Draw(img)
    dr.rectangle([0, 0, W, 46], fill=(18, 18, 22, 255))
    dr.rounded_rectangle([588, 40, 692, 92], 8, fill=(22, 22, 26, 255))
    dr.rounded_rectangle([596, 47, 684, 85], 5, fill=(96, 110, 124, 255))
    dr.polygon([(0, 0), (268, 0), (196, 430), (40, 430)],
               fill=(24, 24, 28, 255))
    dr.polygon([(W, 0), (1012, 0), (1084, 430), (1240, 430)],
               fill=(24, 24, 28, 255))
    dr.rounded_rectangle([-20, 408, W + 20, 560], 26,
                         fill=(36, 36, 42, 255))
    dr.rectangle([0, 408, W, 424], fill=(62, 62, 70, 255))
    dr.rounded_rectangle([452, 452, 548, 478], 6, fill=(18, 18, 22, 255))
    dr.rounded_rectangle([732, 452, 828, 478], 6, fill=(18, 18, 22, 255))
    dr.rounded_rectangle([582, 442, 698, 566], 10, fill=(26, 26, 31, 255))
    dr.ellipse([238, 392, 422, 576], outline=(16, 16, 20, 255), width=17)
    dr.ellipse([306, 456, 354, 504], fill=(16, 16, 20, 255))
    dr.line([330, 480, 330, 560], fill=(16, 16, 20, 255), width=12)
    seats = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dse = ImageDraw.Draw(seats)
    for x0, x1 in [(88, 438), (842, 1192)]:
        cx = (x0 + x1) / 2
        dse.rounded_rectangle([cx - 62, 462, cx + 62, 580], 24,
                              fill=(58, 51, 48, 255))
        dse.rounded_rectangle([x0, 556, x1, 748], 34,
                              fill=(50, 44, 42, 255))
        dse.line([cx, 580, cx, 720], fill=(38, 33, 31, 255), width=3)
    img.alpha_composite(seats.filter(ImageFilter.GaussianBlur(1.4)))
    dr = ImageDraw.Draw(img)
    dr.polygon([(566, 596), (714, 596), (748, 720), (532, 720)],
               fill=(30, 29, 33, 255))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r2 = ((xx - W / 2) / (W * 0.72)) ** 2 \
        + ((yy - H / 2) / (H * 0.72)) ** 2
    vig = np.clip(1.0 - 0.38 * np.clip(r2 - 0.55, 0, None), 0.62, 1.0)
    arr = np.asarray(img.convert("RGB")).astype(np.float32)
    arr *= vig[..., None]
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
    _glass_cache["img"] = img
    return img


def _glass_arrays():
    if "arr" in _glass_cache:
        return _glass_cache["arr"]
    from PIL import ImageFilter
    inter = np.asarray(_car_interior()).astype(np.float32) / 255.0
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle(_PANE_BOX, 26, fill=255)
    mask = np.asarray(m.filter(ImageFilter.GaussianBlur(1.2)),
                      dtype=np.float32) / 255.0
    tint = np.array(_GLASS_TINT, dtype=np.float32) / 255.0
    bg = np.array(BG, dtype=np.float32) / 255.0
    a = _GLASS_ALPHA * mask[..., None]
    out = {"inter": inter, "mask": mask, "bg": bg, "tint": tint,
           "correct": inter * (1 - a) + tint * a,
           "glass_dark": bg * (1 - a) + tint * a}
    _glass_cache["arr"] = out
    return out


def _arr_img(arr):
    return Image.fromarray(
        (np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")


def _wipe(back, front, u):
    """front paints over back behind a soft left-to-right wipe."""
    if u <= 0:
        return back
    if u >= 1:
        return front
    xs = np.linspace(0, 1, W, dtype=np.float32)[None, :, None]
    wgt = np.clip((u * 1.2 - 0.1 - xs) / 0.08, 0.0, 1.0)
    return back * (1 - wgt) + front * wgt


def _swatch(dr, im, x, rgb, alpha, dashed=False):
    b = (x, 606, x + 62, 668)
    if dashed:
        dr.rectangle(b, fill=mix(BG, (16, 16, 20), alpha))
        for p, q in [((b[0], b[1]), (b[2], b[1])),
                     ((b[2], b[1]), (b[2], b[3])),
                     ((b[2], b[3]), (b[0], b[3])),
                     ((b[0], b[3]), (b[0], b[1]))]:
            ln = math.hypot(q[0] - p[0], q[1] - p[1])
            n = max(2, int(ln // 9))
            for i in range(0, n, 2):
                u0, u1 = i / n, min(1.0, (i + 1) / n)
                dr.line([p[0] + (q[0] - p[0]) * u0,
                         p[1] + (q[1] - p[1]) * u0,
                         p[0] + (q[0] - p[0]) * u1,
                         p[1] + (q[1] - p[1]) * u1],
                        fill=mix(BG, MUT, alpha), width=2)
        text_a(im, ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), "empty",
               F(FR, 15), MUT, alpha, anchor="mm")
    else:
        dr.rectangle(b, fill=mix(BG, rgb, alpha),
                     outline=mix(BG, EDGE, alpha), width=2)


def _ingredient_strip(im, dr, back_rgb, result_rgb, alpha):
    """The marked pane pixel, decomposed: tint + back -> pixel.
    back_rgb None means there is no back color yet (empty slot)."""
    if alpha <= 0:
        return
    panel_box(dr, (160, 584, 1120, 700), fill=mix(BG, PANEL, alpha),
              edge=mix(BG, EDGE, alpha))
    _swatch(dr, im, 210, _GLASS_TINT, alpha)
    _swatch(dr, im, 420, back_rgb, alpha, dashed=back_rgb is None)
    _swatch(dr, im, 690, result_rgb, alpha)
    text_a(im, (330, 637), "+", F(FB, 30), FG, alpha, anchor="mm")
    arrow(dr, (545, 637), (655, 637), fill=mix(BG, MUT, alpha), width=3)
    for cx, lab in [(241, "Glass tint"), (451, "Behind it"),
                    (721, "The pixel")]:
        text_a(im, (cx, 686), lab, F(FR, 17), MUT, alpha, anchor="mm")
    text_a(im, (810, 622), "pixel = tint \u00d7 \u03b1", F(FR, 20), FG,
           alpha, anchor="lm")
    text_a(im, (810, 654), "+ back \u00d7 (1 \u2212 \u03b1)", F(FR, 20),
           FG, alpha, anchor="lm")
    text_a(im, (810, 686), "\u03b1 = 0.35", F(FR, 17), MUT, alpha,
           anchor="lm")


def _marker(im, dr, alpha):
    if alpha <= 0:
        return
    x, y = _MARKER
    dr.ellipse([x - 15, y - 15, x + 15, y + 15],
               outline=mix(BG, FG, alpha), width=3)
    dr.ellipse([x - 2, y - 2, x + 2, y + 2], fill=mix(BG, FG, alpha))


def _pane_edge(im, dr, arr, alpha):
    """A faint rim where the glass pane ends (sampled mask contour
    is overkill; the rim is drawn from the pane box itself)."""
    if alpha <= 0:
        return
    dr.rounded_rectangle(_PANE_BOX, 26,
                         outline=mix(BG, (255, 210, 140), alpha), width=2)


def beat4(t):
    A = anchors(4)
    G = _glass_arrays()
    inter, correct = G["inter"], G["correct"]
    glass_dark, bg = G["glass_dark"], G["bg"]
    mx, my = _MARKER
    back_rgb = tuple(int(round(c * 255)) for c in inter[my, mx])

    def sample(arr):
        return tuple(int(round(c * 255)) for c in arr[my, mx])

    f_big = F(FB, 32)
    if t < A[4]:
        # Scene 1 — the principle: the finished blend, decomposed
        # into its ingredients at A[3].
        u0 = ease(t / 0.6)
        im = _arr_img(bg * (1 - u0) + correct * u0)
        dr = ImageDraw.Draw(im)
        _pane_edge(im, dr, correct, u0)
        text_a(im, (110, 84), "Alpha still needs the painter", f_big,
               FG, ease(t / 0.8))
        if t >= A[3]:
            ua = ease((t - A[3]) / 0.6)
            _marker(im, dr, ua)
            _ingredient_strip(im, dr, back_rgb, sample(correct), ua)
        return im
    if t < A[8]:
        # Scene 2 — the two orders, on an empty canvas.
        if t < A[6]:
            # the glass first: it can only blend with darkness
            u = ease((t - A[4]) / 0.7) if t >= A[4] else 0.0
            arr = bg * (1 - u) + glass_dark * u
            im = _arr_img(arr)
            dr = ImageDraw.Draw(im)
            _pane_edge(im, dr, arr, u)
            text_a(im, (110, 84), "The glass needs what is behind it",
                   f_big, FG, ease((t - A[4]) / 0.8))
            ua = ease((t - A[4]) / 0.6)
            _marker(im, dr, ua)
            _ingredient_strip(im, dr, None, sample(arr), ua)
            return im
        if t < A[7]:
            # the right order: interior first, then the glass over
            u1 = ease((t - A[6]) / 2.2)
            arr = _wipe(np.broadcast_to(bg, (H, W, 3)).copy(), inter, u1)
            u2 = ease((t - A[6] - 2.4) / 2.2) if t >= A[6] + 2.4 else 0.0
            if u2 > 0:
                arr = arr * (1 - _GLASS_ALPHA * u2 * G["mask"][..., None]) \
                    + G["tint"] * (_GLASS_ALPHA * u2 * G["mask"][..., None])
            im = _arr_img(arr)
            dr = ImageDraw.Draw(im)
            _pane_edge(im, dr, arr, u2)
            text_a(im, (110, 84), "The glass needs what is behind it",
                   f_big, FG, 1.0)
            _marker(im, dr, 1.0)
            back_now = back_rgb if u1 >= 0.5 else None
            _ingredient_strip(im, dr, back_now, sample(arr), 1.0)
            return im
        # the failure: glass first again — then the interior,
        # painted after, buries it outright
        w2 = word_onset(4, 7, "paint", occ=1)
        if t < w2:
            u = ease((t - A[7]) / 0.45)
            arr = correct * (1 - u) + glass_dark * u
            im = _arr_img(arr)
            dr = ImageDraw.Draw(im)
            _pane_edge(im, dr, arr, 1.0)
            text_a(im, (110, 84), "The glass needs what is behind it",
                   f_big, FG, 1.0)
            _marker(im, dr, 1.0)
            _ingredient_strip(im, dr, None, sample(arr), 1.0)
            return im
        u = ease((t - w2) / 2.6)
        arr = _wipe(glass_dark, inter, u)
        im = _arr_img(arr)
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "The glass needs what is behind it",
               f_big, FG, 1.0)
        _marker(im, dr, 1.0)
        back_now = back_rgb if u >= 0.5 else None
        _ingredient_strip(im, dr, back_now, sample(arr), 1.0)
        return im
    if t < A[9]:
        # Scene 3a — swap the layers: the demo's own two outcomes.
        im = Image.new("RGBA", (W, H), BG + (255,))
        dr = ImageDraw.Draw(im)
        text_a(im, (W / 2, 150), "Over is not commutative", F(FB, 26),
               GOLD, ease((t - A[8]) / 0.6), anchor="mm")
        thumb_w, thumb_h, ty = 520, 293, 230
        for i, (arr, lab) in enumerate(
                [(inter, "Interior over it \u2014 the glass is buried"),
                 (correct, "Glass over it \u2014 the tint survives")]):
            x = 95 + i * 570
            u = ease((t - A[8] - i * 0.5) / 0.6) if t >= A[8] + i * 0.5 \
                else 0.0
            if u <= 0:
                continue
            th = _arr_img(arr).resize((thumb_w, thumb_h))
            if u < 0.999:
                th.putalpha(th.split()[3].point(lambda v: int(v * u)))
                im.alpha_composite(th, (x, ty))
            else:
                im.paste(th.convert("RGB"), (x, ty))
            dr.rectangle([x, ty, x + thumb_w, ty + thumb_h],
                         outline=mix(BG, EDGE, u), width=2)
            text_a(im, (x + thumb_w / 2, ty + thumb_h + 30), lab,
                   F(FR, 21), FG, u, anchor="mm")
        return im
    # Scene 3b — the vista close (construction kept from the
    # previous cut): summary band reworded, chip on the closer.
    pr = _plate("plate-vista.mp4", tail_from=0.0)
    im = Image.new("RGBA", (W, H), BG + (255,))
    im.paste(pr.frame(_pingpong(t - A[9], 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[9]) / 0.8))
    text_a(im, (110, 84), "For everything transparent, the painter still decides",
           f_big, FG, ease((t - A[9]) / 0.8))
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 610, "Where alpha is involved, the order is forced \u2014 back to front, then blend.",
                  ease((t - A[9]) / 0.6))
    if t >= A[11]:
        _chip(im, dr, (760, 120, 1180, 208), "1972, still on the job",
              "Wherever pictures are stacked instead of carved",
              ease((t - A[11]) / 0.6))
    return im




if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
