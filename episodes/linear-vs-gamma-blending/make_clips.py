"""Animated clips for the episode — What is Linear vs Gamma Blending? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft
(Ep63 of the 108-episode order). Four beats rendered at
FULL segment length (no looping in the build), 30 fps true
unique frames, timed from the ASR sentence anchors in
timings.json. Cinematic plates carry the scene beats per
the owner's Dec 14, 2026 cinematic-first ruling;
programmatic overlays carry the information; the diagrams
are genuinely diagrammatic and stay drawn.

VISUAL REWORK — Dec 23, 2026 (owner-approved, narration /
timings / anchors untouched, visuals only): every effect
below is computed per-pixel with the episode's own math
(pure 2.2 power, the exponent the narration teaches) — no
hardcoded effect values anywhere.
- Beat 1: two soft spotlights slide together over a dark
  generated scene, composited with real `over` first in
  encoded space (penumbra dip, dull overlap), then again
  in linear light (the overlap genuinely brightens). The
  old demo's painted-in overlap value (enc = 0.30) is gone.
- Beat 2: physical textured patches instead of bars — a
  code-128 patch beside a code-186 patch, and the
  black/white 50% composite computed from the values
  themselves (linear path -> 186, encoded average -> 128).
- Beat 3: a soft-edged sprite over a photographic backdrop,
  coverage sweeping 0 -> 1 -> 0 -> 0.5, composited side by
  side in gamma space and in linear space; the error curve
  inset in the gamma panel is drawn from the computed
  per-pixel error of the two panels.
- Beat 4: one image travels the linear pipeline on a rail
  (decode gate, composite station with the Porter-Duff
  chips lighting on their spoken words, float station
  with a computed peak readout, encode-once gate) while
  its alpha matte rides a separate un-encoded rail below.

SECOND REWORK — Dec 23, 2026 (owner-approved): Beat 1's demo
is now the compositing act itself (two translucent panes over
a detailed backdrop, encoded pass then linear replay, split
hold); Beat 2 gains the checkerboard reference (narration
insertion, whole-beat re-record) with the melt computed on the
light; Beat 4's closing line was replaced (whole-beat
re-record) to name Color in Software and the working color
space. Beat 3 untouched.

PIL + numpy + stdlib only (the Mac build must run this).
Plates are read through the PlateReader below and
ping-ponged so there is no loop join.
"""

import io, json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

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
TAIL_PAD = {1: 0.45, 2: 0.32, 3: 0.25}  # set from timings.json after ASR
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


_WON_CACHE = {}


def word_onset_c(idx, s, word, occ=0):
    key = (idx, s, word, occ)
    if key not in _WON_CACHE:
        _WON_CACHE[key] = word_onset(idx, s, word, occ)
    return _WON_CACHE[key]


def _band_fit_at(im, cx, y, s, alpha, size=19, max_w=250):
    sz = size
    while sz > 12 and tw(F(FB, sz), s) > max_w:
        sz -= 1
    # wrap into up to three short lines
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        cand = (cur + " " + w_).strip()
        if tw(F(FB, sz), cand) <= max_w:
            cur = cand
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    for i, ln in enumerate(lines[:3]):
        text_a(im, (cx, y + i * 26), ln, F(FB, sz), MUT, alpha, anchor="mm")


# ==================================================================
# REWORK HELPERS (Dec 23, 2026) — the episode's own math, per-pixel.
# The narration teaches a pure 2.2 power ("the usual exponent of
# about two point two"; code 128 -> ~0.22 of the light; half the
# light -> code 186), so every decode / encode below uses 2.2.
# ==================================================================
GAMMA = 2.2


def to_lin(c):
    return np.power(np.clip(c, 0.0, 1.0), GAMMA)


def to_enc(l):
    return np.power(np.clip(l, 0.0, 1.0), 1.0 / GAMMA)


def over(fg, bg, a):
    """Real source-over: fg, bg float arrays (..., 3) in the SAME
    space; a is the foreground alpha field (..., 1) or (...,)."""
    if a.ndim == fg.ndim - 1:
        a = a[..., None]
    return a * fg + (1.0 - a) * bg


def _dark_scene(seed, w=W, h=H, lift=1.0, rects=True):
    """A dark photographic-register scene, generated with PIL-era
    tools only (numpy): layered gradient wall, faint glow, dark
    architectural rectangles, a floor band, vignette, fine grain.
    No people, no readable text. Returns float32 codes in [0, 1],
    shape (h, w, 3). Deterministic per seed."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    top = np.array([0.075, 0.085, 0.115], dtype=np.float32)
    bot = np.array([0.030, 0.032, 0.045], dtype=np.float32)
    g = (yy / max(h - 1, 1))[..., None]
    a = top[None, None, :] * (1 - g) + bot[None, None, :] * g
    d2 = ((xx - w * 0.30) ** 2 + (yy - h * 0.30) ** 2) / (2 * (w * 0.30) ** 2)
    a = a + np.exp(-d2)[..., None] * np.array(
        [0.045, 0.038, 0.026], dtype=np.float32)[None, None, :]
    if rects:
        for (x0, y0, x1, y1, amt) in [(0.58, 0.10, 0.80, 0.52, 0.030),
                                      (0.84, 0.16, 0.97, 0.60, 0.022),
                                      (0.06, 0.55, 0.30, 0.86, 0.020),
                                      (0.36, 0.62, 0.55, 0.90, 0.016)]:
            m = (xx >= w * x0) & (xx <= w * x1) & (yy >= h * y0) \
                & (yy <= h * y1)
            a[m] += amt
    a[yy > h * 0.80] *= 0.82
    d2v = ((xx - w / 2) ** 2 / (w * 0.72) ** 2
           + (yy - h / 2) ** 2 / (h * 0.72) ** 2)
    a *= np.clip(1.15 - 0.35 * d2v, 0.55, 1.0)[..., None]
    a = np.clip(a + rng.normal(0, 0.006, (h, w, 1)).astype(np.float32),
                0, 1)
    return (a * lift).astype(np.float32)


def _paste_faded(im, img_rgb, xy, a):
    """Paste an opaque RGB image at global alpha a."""
    if a <= 0:
        return
    tmp = img_rgb.convert("RGBA")
    if a < 0.999:
        tmp.putalpha(tmp.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(tmp, (int(xy[0]), int(xy[1])))


def _textured_patch(value, w, h, seed):
    """A material swatch whose mean code is exactly `value` (within
    rounding): fine grain and a slight vertical falloff, normalized
    so the mean lands on the value. Returns an RGB PIL image."""
    rng = np.random.default_rng(seed)
    tex = rng.normal(1.0, 0.055, (h, w)).astype(np.float32)
    grad = np.linspace(0.965, 1.035, h, dtype=np.float32)[:, None]
    arr = np.clip(np.round(tex * grad * value), 0, 255)
    delta = int(value - round(float(arr.mean()))) if value > 0 else 0
    if delta:
        arr = np.clip(arr + delta, 0, 255)
    u8 = arr.astype(np.uint8)
    return Image.fromarray(np.stack([u8, u8, u8], axis=-1), "RGB")


_GRIDS = {}


def _full_grids():
    if "g" not in _GRIDS:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        _GRIDS["g"] = (xx, yy)
    return _GRIDS["g"]


def _spot(cx, cy, sigma, peak):
    """Gaussian spotlight alpha field at full resolution, in
    float — an earlier half-resolution version quantized the
    field to 8 bits on its way through PIL and the encode
    stretched the steps into visible contour rings."""
    xx, yy = _full_grids()
    return (peak * np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2)
                            / (2 * sigma ** 2)))).astype(np.float32)


# ==================================================================
# BEAT 1 — A Bug This Series Has Met Before
# (Second rework Dec 23, 2026: the Episode Eight callback over
# the gradient plate is unchanged; the demo is now the act the
# episode is about — two soft-edged translucent panes composited
# with real per-pixel `over` over a detailed generated backdrop,
# run twice with identical layer motion: first in ENCODED space,
# where a dark seam forms on the blend at the panes' rims, then
# in LINEAR light (decode -> over -> encode once), where the
# seam is absent. A magnifier inset samples the seam from the
# arrays; the close is a split hold, encoded left / linear
# right. Narration, timings and anchors untouched.)
# ==================================================================
_B1 = {}
B1_P1 = (170, 185, 570, 350)   # x, y, w, h — the warm amber pane
B1_P2 = (615, 235, 490, 310)   # x, y, w, h — the cool pane


def _pane_field(w, h, core=0.75, rim=46):
    """A soft-edged pane's alpha field: flat core, smoothstep
    rim on every side (the min-distance falloff rounds the
    corners), built the way Beat 3's sprite is built."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.minimum(np.minimum(xx, w - 1 - xx),
                   np.minimum(yy, h - 1 - yy))
    u = np.clip(d / rim, 0, 1)
    return (core * u * u * (3 - 2 * u)).astype(np.float32)


def _place(field, x, y):
    """Place a pane-sized float field onto a full-frame canvas
    at integer offset (x, y), clipped at the frame edges."""
    out = np.zeros((H, W), dtype=np.float32)
    fh, fw = field.shape
    x, y = int(round(x)), int(round(y))
    dx0, dy0 = max(0, x), max(0, y)
    dx1, dy1 = min(W, x + fw), min(H, y + fh)
    if dx1 <= dx0 or dy1 <= dy0:
        return out
    out[dy0:dy1, dx0:dx1] = field[dy0 - y:dy1 - y, dx0 - x:dx1 - x]
    return out


def _b1_composite(space, p1xy, s1, p2xy, s2, shadow_u=0.0):
    """The demo's composite, in the named space: backdrop, then
    pane 1 over it, then pane 2 over both — real source-over,
    per pixel. The linear path decodes everything, composites
    on the light and encodes exactly once at the end."""
    S = _B1
    if space == "enc":
        out = S["bd_e"].copy()
        c1, c2 = S["amber_e"], S["cool_e"]
    else:
        out = S["bd_l"].copy()
        c1, c2 = S["amber_l"], S["cool_l"]
    if shadow_u > 0:
        sh = _place(S["sh1"], p1xy[0] + 12, p1xy[1] + 16) * shadow_u
        out = out * (1 - 0.38 * sh[..., None])
    if s1 > 0:
        out = over(c1, out, (_place(S["a1"], *p1xy) * s1)[..., None])
    if s2 > 0:
        out = over(c2, out, (_place(S["a2"], *p2xy) * s2)[..., None])
    if space == "lin":
        out = to_enc(out)
    return out


def _b1_scene():
    if "bd_e" not in _B1:
        bd = _dark_scene(7, lift=2.3)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

        def soft_rect(x0, y0, x1, y1, amt, feather=70):
            mx = np.clip((xx - x0) / feather, 0, 1) \
                * np.clip((x1 - xx) / feather, 0, 1)
            my = np.clip((yy - y0) / feather, 0, 1) \
                * np.clip((y1 - yy) / feather, 0, 1)
            return (mx * my)[..., None] * np.array(amt, dtype=np.float32)

        # Bright architectural detail for the rims to cross: a
        # cool lit window right, a warm glow lower left, over the
        # dark generated scene.
        bd = bd + soft_rect(880, 120, 1210, 470, (0.52, 0.56, 0.62))
        bd = bd + soft_rect(60, 430, 430, 670, (0.30, 0.25, 0.18))
        bd = np.clip(bd, 0, 1).astype(np.float32)
        a1 = _pane_field(B1_P1[2], B1_P1[3])
        a2 = _pane_field(B1_P2[2], B1_P2[3])
        sh1 = np.asarray(
            Image.fromarray((a1 * 255).astype(np.uint8))
            .filter(ImageFilter.GaussianBlur(16)),
            dtype=np.float32) / 255.0
        amber_e = np.array([1.00, 0.72, 0.38], dtype=np.float32)
        cool_e = np.array([0.66, 0.80, 1.00], dtype=np.float32)
        _B1.update({"bd_e": bd, "bd_l": to_lin(bd), "a1": a1, "a2": a2,
                    "sh1": sh1, "amber_e": amber_e, "cool_e": cool_e,
                    "amber_l": to_lin(amber_e), "cool_l": to_lin(cool_e)})
        # The two finished composites (panes at rest) and the
        # seam survey: the rim pixel where the encoded pass
        # loses the most light against the linear pass, sampled
        # from the arrays — never typed in.
        enc = _b1_composite("enc", B1_P1[:2], 1.0, B1_P2[:2], 1.0)
        lin = _b1_composite("lin", B1_P1[:2], 1.0, B1_P2[:2], 1.0)
        _B1["enc_fin"] = enc
        _B1["lin_fin"] = lin
        lum = np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
        diff = np.abs((enc - lin) @ lum)
        comb = np.clip(_place(a1, *B1_P1[:2]) + _place(a2, *B1_P2[:2]),
                       0, 1)
        yy2, xx2 = np.mgrid[0:H, 0:W]
        mask = (comb > 0.08) & (comb < 0.72) & (xx2 >= 90) \
            & (xx2 <= 620) & (yy2 >= 150) & (yy2 <= 560)
        py, px = np.unravel_index(int(np.argmax(np.where(mask, diff, 0))),
                                  diff.shape)
        _B1["seam_xy"] = (int(px), int(py))
        r = 7
        e_mean = float(np.mean(enc[py - r:py + r + 1,
                                   px - r:px + r + 1] @ lum))
        l_mean = float(np.mean(lin[py - r:py + r + 1,
                                   px - r:px + r + 1] @ lum))
        _B1["seam_codes"] = (int(round(e_mean * 255)),
                             int(round(l_mean * 255)))
    return _B1


def _b1_demo(t, A):
    """The compositing demo (encoded pass A[2]..A[5], linear
    replay from A[5]). Dec 24, 2026 trim: the split hold is
    DROPPED — it was timed to the cut closing sentence (old
    S10); the beat now ends on the linear replay's finished
    frame and its band."""
    S = _b1_scene()
    f_big = F(FB, 32)
    rng = np.random.default_rng(int(t * 30))
    if t < A[5]:
        space = "enc"
        u1 = ease_out((t - A[2]) / (A[3] - A[2]))
        p1 = (B1_P1[0] - 90 * (1 - u1), B1_P1[1] - 30 * (1 - u1))
        u2 = ease((t - A[3]) / 9.0)
        p2 = (B1_P2[0] + 300 * (1 - u2), B1_P2[1])
        out = _b1_composite(space, p1, u1, p2, clamp(u2 * 1.5),
                            shadow_u=(1.0 - u1) * 0.9)
    else:
        space = "lin"
        t8 = t - A[5]
        if t8 < 0.5:
            out = S["enc_fin"] * (1 - t8 / 0.5) + S["bd_e"] * (t8 / 0.5)
        else:
            u1 = ease_out((t8 - 0.5) / 2.7)
            p1 = (B1_P1[0] - 90 * (1 - u1), B1_P1[1] - 30 * (1 - u1))
            u2 = ease((t8 - 3.6) / 5.2)
            p2 = (B1_P2[0] + 300 * (1 - u2), B1_P2[1])
            out = _b1_composite(space, p1, u1, p2, clamp(u2 * 1.5),
                                shadow_u=(1.0 - u1) * 0.9)
    # A whisper of deterministic dither keeps the smooth fields
    # from banding at the 8-bit output.
    out = out + rng.normal(0, 0.4 / 255, out.shape).astype(np.float32)
    im = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8),
                         "RGB").convert("RGBA")
    dr = ImageDraw.Draw(im)
    hdr_a = ease((t - A[2]) / 0.8) if space == "enc" else 1.0
    text_a(im, (110, 84), "The same bug, in compositing's home", f_big,
           FG, hdr_a)
    if space == "enc":
        if t < A[3]:
            text_a(im, (110, 664), "The backdrop — the bottom layer",
                   F(FR, 21), FG, 1.0 - ease((t - A[2]) / (A[3] - A[2])),
                   anchor="lm")
        _chip(im, dr, (790, 96, 1180, 184), "Encoded values",
              "The averaging runs on the codes", ease((t - A[3]) / 0.6))
        u1 = ease_out((t - A[2]) / (A[3] - A[2]))
        if t < A[4]:
            text_a(im, (B1_P1[0] - 90 * (1 - u1) + 16,
                        B1_P1[1] - 30 * (1 - u1) - 24),
                   "Layer 1 — translucent amber", F(FR, 20), FG,
                   u1 * (1 - ease((t - A[3] - 0.4) / 0.6)), anchor="lm")
        if A[3] <= t < A[4]:
            u2 = ease((t - A[3]) / 9.0)
            text_a(im, (B1_P2[0] + 300 * (1 - u2) + 16, B1_P2[1] - 24),
                   "Layer 2 — translucent blue", F(FR, 20), FG,
                   ease((t - A[3]) / 0.8) * (1 - ease((t - A[3] - 7.6) / 0.8)),
                   anchor="lm")
        if A[3] + 5.7 <= t < A[4]:
            # The magnifier: a zoomed crop of the encoded frame
            # at the surveyed seam pixel, with the sampled codes.
            px, py = S["seam_xy"]
            ec, lc = S["seam_codes"]
            dr.ellipse([px - 15, py - 15, px + 15, py + 15],
                       outline=GOLD, width=3)
            src = Image.fromarray(
                (np.clip(S["enc_fin"], 0, 1) * 255).astype(np.uint8), "RGB")
            cx0 = min(max(px - 75, 0), W - 150)
            cy0 = min(max(py - 42, 0), H - 84)
            zoom = src.crop((cx0, cy0, cx0 + 150, cy0 + 84)) \
                .resize((360, 202), Image.BICUBIC)
            _paste_faded(im, zoom, (36, 462), 1.0)
            dr = ImageDraw.Draw(im)
            dr.rectangle([36, 462, 396, 664], outline=EDGE, width=2)
            panel_box(dr, (420, 500, 836, 644))
            text_a(im, (628, 540), "The seam, measured", F(FB, 24),
                   GOLD, 1.0, anchor="mm")
            text_a(im, (628, 578), f"On the codes: code {ec}",
                   F(FR, 20), FG, 1.0, anchor="mm")
            text_a(im, (628, 608), f"On the light: code {lc}",
                   F(FR, 20), FG, 1.0, anchor="mm")
        if A[4] <= t:
            _band_fit(im, 648, "Coverage-weighted averages — run on the codes",
                      ease((t - A[4]) / 0.6), size=24)
    else:
        _chip(im, dr, (790, 96, 1180, 184), "Linear light",
              "The same blend, run on the light", ease((t - A[5] - 0.4) / 0.6))
        text_a(im, (W / 2, 640), "Every translucent edge inherits the error",
               F(FB, 26), GOLD, ease((t - A[5] - 1.2) / 0.6), anchor="mm")
    return im


def beat1(t):
    A = anchors(1)
    if t < A[1]:
        im = Image.new("RGBA", (W, H), BG + (255,))
        pr = _plate("plate-gradient.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Blend in the encoded values — and overlaps come out too dark",
               F(FB, 32), FG, ease(t / 0.8))
        we8 = word_onset(1, 0, "Eight")
        if t >= we8:
            _chip(im, dr, (790, 96, 1180, 184), "Episode Eight's warning",
                  "The fringe where translucent layers meet",
                  ease((t - we8) / 0.6))
        return im
    if t < A[2]:
        # The plate crossfades to the demo's backdrop, alone —
        # the bottom layer of a composite that hasn't happened yet.
        S = _b1_scene()
        pr = _plate("plate-gradient.mp4", tail_from=0.0)
        top = pr.frame(_pingpong(t, 0.45)).convert("RGBA")
        bot = Image.fromarray((np.clip(S["bd_e"], 0, 1) * 255)
                              .astype(np.uint8), "RGB").convert("RGBA")
        im = Image.blend(top, bot, ease((t - A[1]) / (A[2] - A[1])))
        text_a(im, (110, 664), "The backdrop — the bottom layer",
               F(FR, 21), FG, ease((t - A[1] - 1.0) / 1.2), anchor="lm")
        return im
    return _b1_demo(t, A)


# ==================================================================
# BEAT 2 — Half the Code, a Fifth of the Light
# (Rework Dec 23, 2026: physical patches, computed values. The
# two composite results are computed from black and white
# themselves — linear average of light, then encoded -> 186;
# average of the codes -> 128 — never typed in as fills.)
# (Second rework Dec 23, 2026: sentences 1–4 staging kept; the
# checkerboard reference is inserted at sentence 5 — a fine
# black-and-white board, half its squares on and half off, is
# half the light BY CONSTRUCTION; the viewer is told to squint,
# and the on-screen melt is a Gaussian blur computed on the
# DECODED board, encoded once, landing on code 186 measured.
# The composite passage then runs with the reference on screen.)
# ==================================================================
_B2 = {}


def _gauss_blur(a, sigma):
    """Separable Gaussian blur on a float array, edge-padded so
    a flat field stays exactly flat — the melt preserves the
    board's mean by construction."""
    r = max(1, int(sigma * 3))
    x = np.arange(-r, r + 1, dtype=np.float32)
    k = np.exp(-(x ** 2) / (2 * sigma ** 2))
    k = (k / k.sum()).astype(np.float32)

    def conv1(arr, axis):
        pad = [(0, 0)] * arr.ndim
        pad[axis] = (r, r)
        p = np.pad(arr, pad, mode="edge")
        out = np.zeros_like(arr)
        for i, wgt in enumerate(k):
            sl = [slice(None)] * arr.ndim
            sl[axis] = slice(i, i + arr.shape[axis])
            out += wgt * p[tuple(sl)]
        return out

    return conv1(conv1(a, 1), 0)


def _b2_assets():
    if "patch128" not in _B2:
        _B2["patch128"] = _textured_patch(128, 340, 160, 101)
        lin_code = int(255 * (((0.0 ** GAMMA) + (1.0 ** GAMMA)) / 2)
                       ** (1 / GAMMA) + 0.5)
        enc_code = int((0 + 255) / 2 + 0.5)
        _B2["lin_code"] = lin_code          # 186, computed
        _B2["enc_code"] = enc_code          # 128, computed
        _B2["patch186"] = _textured_patch(lin_code, 340, 160, 102)
        _B2["patch_lin"] = _textured_patch(lin_code, 300, 92, 103)
        _B2["patch_enc"] = _textured_patch(enc_code, 300, 92, 104)
        _B2["sw_black"] = _textured_patch(0, 80, 52, 105)
        _B2["sw_white"] = _textured_patch(255, 80, 52, 106)
        _B2["scene"] = Image.fromarray(
            (np.clip(_dark_scene(11, lift=0.5, rects=False), 0, 1)
             * 255).astype(np.uint8), "RGB")
        _B2["light128"] = (128 / 255) ** GAMMA   # ~0.22, computed
        # The checkerboard reference: 2x2 px cells over 680x320
        # (340x160 cells — exactly even counts, so the on/off
        # split is exactly half). Its light is 0.5 by
        # construction; no exponent is involved in the claim.
        yy, xx = np.mgrid[0:320, 0:680]
        board = (((xx // 2 + yy // 2) % 2) * 255).astype(np.uint8)
        _B2["board"] = Image.fromarray(
            np.stack([board] * 3, axis=-1), "RGB")
        # The melt: blur the DECODED (linear) board — never the
        # codes — and encode exactly once.
        melt_f = to_enc(_gauss_blur(
            to_lin(board.astype(np.float32) / 255.0), 3.0)) * 255
        _B2["melt_code"] = int(round(float(melt_f.mean())))
        melt_u8 = np.round(np.clip(melt_f, 0, 255)).astype(np.uint8)
        _B2["melt"] = Image.fromarray(
            np.stack([melt_u8] * 3, axis=-1), "RGB")
    return _B2


def beat2(t):
    A = anchors(2)
    S = _b2_assets()
    im = Image.new("RGBA", (W, H), BG + (255,))
    im.paste(S["scene"].convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Half the code — a fifth of the light", f_big, FG,
           ease(t / 0.8))
    if t < A[4]:
        # Sentences 1–4 — the Dec 23 staging, kept verbatim
        # (Dec 24, 2026 trim: old S1 cut, so the middle-code
        # sentence is now S1 and patch128 enters from t=0).
        a = ease(t / 0.7)
        if a > 0:
            _paste_faded(im, S["patch128"], (150, 195), a)
            dr.rectangle([150, 195, 490, 355], outline=mix(BG, EDGE, a),
                         width=2)
            text_a(im, (320, 389), "Code 128", f_lab, FG, a, anchor="mm")
            text_a(im, (320, 419), "The middle of the dial", f_sm, MUT, a,
                   anchor="mm")
        a = ease((t - A[2]) / 0.7)
        if a > 0:
            text_a(im, (320, 449),
                   f"As light: \u2248 {S['light128']:.2f} — a fifth, not a half",
                   f_sm, FG, a, anchor="mm")
        a = ease((t - A[3]) / 0.7)
        if a > 0:
            _paste_faded(im, S["patch186"], (790, 195), a)
            dr.rectangle([790, 195, 1130, 355], outline=mix(BG, EDGE, a),
                         width=2)
            text_a(im, (960, 389), f"Code {S['lin_code']}", f_lab, FG, a,
                   anchor="mm")
            text_a(im, (960, 419), "A true half of the light, encoded",
                   f_sm, MUT, a, anchor="mm")
        return im
    # The patches migrate to flank the board (same textures,
    # resized — the means ride along), labels crossfade.
    u_tr = ease((t - A[4]) / 1.6)
    for patch, p_from, p_to, cx in (
            (S["patch128"], (150, 195), (36, 218), 166),
            (S["patch186"], (790, 195), (984, 218), 1114)):
        w = int(round(340 + (260 - 340) * u_tr))
        h = int(round(160 + (122 - 160) * u_tr))
        x = int(round(p_from[0] + (p_to[0] - p_from[0]) * u_tr))
        y = int(round(p_from[1] + (p_to[1] - p_from[1]) * u_tr))
        img = patch if (w, h) == patch.size else patch.resize((w, h))
        _paste_faded(im, img, (x, y), 1.0)
        dr.rectangle([x, y, x + w, y + h], outline=EDGE, width=2)
    a_fl = ease((t - A[4] - 0.9) / 0.7)
    if a_fl > 0:
        text_a(im, (166, 372), "Code 128", F(FB, 22), FG, a_fl, anchor="mm")
        text_a(im, (166, 398), "The middle of the dial", F(FR, 16), MUT,
               a_fl, anchor="mm")
        text_a(im, (1114, 372), f"Code {S['lin_code']}", F(FB, 22), FG,
               a_fl, anchor="mm")
        text_a(im, (1114, 398), "A true half of the light, encoded",
               F(FR, 16), MUT, a_fl, anchor="mm")
    # The checkerboard, sharp — then the melt, computed on the
    # light, crossfaded in place over it.
    a_bd = ease((t - A[4] - 0.5) / 1.4)
    if a_bd > 0:
        melt_u = ease((t - A[6] - 1.2) / (A[7] + 0.6 - A[6] - 1.2))
        if melt_u <= 0:
            bimg = S["board"]
        elif melt_u >= 1:
            bimg = S["melt"]
        else:
            bimg = Image.blend(S["board"], S["melt"], melt_u)
        _paste_faded(im, bimg, (300, 168), a_bd)
        dr.rectangle([300, 168, 980, 488], outline=mix(BG, EDGE, a_bd),
                     width=2)
        a_bl = a_bd * (1 - ease((t - A[9]) / 0.8))
        if a_bl > 0:
            text_a(im, (640, 518),
                   "Half on, half off — half the light, by construction",
                   F(FB, 22), FG, a_bl, anchor="mm")
    a_sq = ease((t - A[5]) / 0.5) * (1 - ease((t - A[6] - 0.8) / 1.2))
    if a_sq > 0:
        text_a(im, (640, 560),
               "Squint at the board — let your eye do the averaging",
               F(FB, 24), GOLD, a_sq, anchor="mm")
    a_mr = ease((t - A[7] - 0.4) / 0.7) * (1 - ease((t - A[9]) / 0.4))
    if a_mr > 0:
        text_a(im, (640, 560),
               f"The board, blurred: code {S['melt_code']} — measured",
               F(FB, 22), FG, a_mr, anchor="mm")
    # The composite passage, with the reference still on screen.
    if t >= A[9]:
        a = ease((t - A[9] - 0.3) / 0.6)
        text_a(im, (640, 556), "Black and white, at fifty percent coverage",
               f_lab, FG, a, anchor="mm")
        _paste_faded(im, S["sw_black"], (550, 584), a)
        _paste_faded(im, S["sw_white"], (672, 584), a)
        dr.rectangle([550, 584, 630, 636], outline=mix(BG, EDGE, a), width=2)
        dr.rectangle([672, 584, 752, 636], outline=mix(BG, EDGE, a), width=2)
        text_a(im, (590, 652), "Black", F(FR, 15), MUT, a, anchor="mm")
        text_a(im, (712, 652), "White", F(FR, 15), MUT, a, anchor="mm")
    if t >= A[10]:
        a = ease((t - A[10]) / 0.6)
        _paste_faded(im, S["patch_lin"], (110, 566), a)
        dr.rectangle([110, 566, 410, 658], outline=mix(BG, EDGE, a), width=2)
        text_a(im, (260, 682),
               f"Composited in linear light — code {S['lin_code']}",
               F(FR, 19), FG, a, anchor="mm")
    if t >= A[11]:
        a = ease((t - A[11]) / 0.6)
        _paste_faded(im, S["patch_enc"], (870, 566), a)
        dr.rectangle([870, 566, 1170, 658], outline=mix(BG, RED, a), width=3)
        text_a(im, (1020, 682),
               f"Averaging the codes — code {S['enc_code']}, too dark",
               F(FR, 19), FG, a, anchor="mm")
    return im


# ==================================================================
# BEAT 3 — Why Alpha Aims the Error
# (Rework Dec 23, 2026: the same sprite over the same backdrop,
# composited for real in gamma space (left) and in linear space
# (right) while its coverage sweeps 0 -> 1 -> 0 -> 0.5 with the
# narration. The inset curve is the computed mean per-pixel
# error between the two panels, in light, per coverage.)
# ==================================================================
_B3 = {}
B3_GX, B3_LX, B3_PY, B3_PW, B3_PH = 60, 660, 150, 560, 350


def _b3_assets():
    if "bd" not in _B3:
        bd = _dark_scene(23, B3_PW, B3_PH, lift=1.4)
        yy, xx = np.mgrid[0:B3_PH, 0:B3_PW].astype(np.float32)
        # The sprite: a cluster of soft-edged discs (flat core,
        # smoothstep rim) — most of its area sits at full alpha,
        # so at full coverage the computed error genuinely falls
        # back toward zero, as the narration says.
        sp = np.zeros((B3_PH, B3_PW), dtype=np.float32)
        for (fx, fy, r) in [(0.42, 0.47, 95.0),
                            (0.55, 0.54, 110.0),
                            (0.48, 0.37, 70.0)]:
            d = np.sqrt((xx - fx * B3_PW) ** 2 + (yy - fy * B3_PH) ** 2)
            s = np.clip((r - d) / (0.45 * r), 0, 1)
            sp += s * s * (3 - 2 * s)
        sp = np.clip(sp, 0, 1.0)
        sc_e = np.array([0.98, 0.55, 0.16], dtype=np.float32)
        _B3["bd"] = bd
        _B3["bd_l"] = to_lin(bd)
        _B3["sp"] = sp
        _B3["sc_e"] = sc_e
        _B3["sc_l"] = to_lin(sc_e)
        # The error curve, computed from the panels themselves:
        # for each coverage, the sprite-alpha-weighted mean
        # absolute difference (in light) between what the gamma
        # path shows and the true linear composite. Where the
        # sprite's own coverage is full, the two paths agree —
        # the weighted error falls back toward zero at c = 1,
        # exactly as the narration says.
        grid = np.linspace(0, 1, 41)
        errs = []
        wsum = float(np.sum(sp))
        for c in grid:
            a = (sp * c)[..., None]
            g_out = a * sc_e + (1 - a) * bd
            l_out = a * _B3["sc_l"] + (1 - a) * _B3["bd_l"]
            d = np.mean(np.abs(to_lin(g_out) - l_out), axis=2)
            errs.append(float(np.sum(sp * d) / wsum))
        _B3["err_grid"] = grid
        _B3["err_vals"] = np.array(errs, dtype=np.float32)
        _B3["err_max"] = max(float(np.max(errs)), 1e-6)
    return _B3


def _b3_coverage(t, A):
    if t < A[2]:
        return 0.0
    if t < A[3]:
        return ease((t - A[2]) / (A[3] - A[2]))
    if t < A[4]:
        return 1.0 - ease((t - A[3]) / (A[4] - A[3]))
    if t < A[5]:
        return 0.5 * ease((t - A[4]) / (A[5] - A[4]))
    return 0.5


def _b3_panel(S, c, space):
    a = (S["sp"] * c)[..., None]
    if space == "gamma":
        out = a * S["sc_e"] + (1 - a) * S["bd"]
    else:
        out = to_enc(a * S["sc_l"] + (1 - a) * S["bd_l"])
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), "RGB")


def beat3(t):
    A = anchors(3)
    S = _b3_assets()
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Alpha aims the error", f_big, FG, ease(t / 0.8))
    c = _b3_coverage(t, A)
    im.paste(_b3_panel(S, c, "gamma").convert("RGBA"), (B3_GX, B3_PY))
    im.paste(_b3_panel(S, c, "linear").convert("RGBA"), (B3_LX, B3_PY))
    dr = ImageDraw.Draw(im)
    for x0, label in [(B3_GX, "Gamma space"), (B3_LX, "Linear space")]:
        dr.rectangle([x0, B3_PY, x0 + B3_PW, B3_PY + B3_PH],
                     outline=EDGE, width=2)
        lw = tw(F(FB, 19), label) + 24
        dr.rectangle([x0 + 12, B3_PY + 12, x0 + 12 + lw, B3_PY + 46],
                     fill=(10, 10, 14))
        text_a(im, (x0 + 24, B3_PY + 29), label, F(FB, 19), FG, 1.0,
               anchor="lm")
    # Error inset inside the gamma panel: the full computed curve
    # faint, the traced part full strength, a marker at the
    # coverage the sweep has reached.
    sx0, sy0, sx1, sy1 = B3_GX + 14, B3_PY + B3_PH - 88, B3_GX + B3_PW - 14, \
        B3_PY + B3_PH - 14
    ov = Image.new("RGBA", (sx1 - sx0, sy1 - sy0), (8, 8, 12, 165))
    im.alpha_composite(ov, (sx0, sy0))
    dr = ImageDraw.Draw(im)
    gx0, gx1 = sx0 + 52, sx1 - 12
    gy0, gy1 = sy1 - 12, sy0 + 12
    dr.line([gx0, gy1, gx0, gy0], fill=MUT, width=1)
    dr.line([gx0, gy0, gx1, gy0], fill=MUT, width=1)
    text_a(im, (sx0 + 8, (sy0 + sy1) / 2), "Error", F(FR, 15), MUT, 1.0,
           anchor="lm")
    grid, vals, emax = S["err_grid"], S["err_vals"], S["err_max"]
    faint = [(gx0 + (gx1 - gx0) * float(gv),
              gy0 - (gy0 - gy1) * float(v) / emax)
             for gv, v in zip(grid, vals)]
    if t >= A[2]:
        dr.line(faint, fill=mix(BG, RED, 0.35), width=2)
        upto = [p for p, gv in zip(faint, grid) if gv <= c + 1e-9]
        ec = float(np.interp(c, grid, vals))
        cur = (gx0 + (gx1 - gx0) * c, gy0 - (gy0 - gy1) * ec / emax)
        if len(upto) > 1:
            dr.line(upto + [cur], fill=RED, width=3)
        dr.ellipse([cur[0] - 5, cur[1] - 5, cur[0] + 5, cur[1] + 5],
                   fill=RED)
    if t >= A[3]:
        text_a(im, (110, 652), "At full coverage, the error vanishes",
               f_sm, FG, ease((t - A[3]) / 0.6))
    if t >= A[4]:
        text_a(im, (W / 2, 560), "In between, it peaks — a dark seam on every translucent boundary",
               f_lab, GOLD, ease((t - A[4]) / 0.6), anchor="mm")
    if t >= A[6]:
        _chip(im, dr, (640, 592, 1180, 680), "The correct order",
              "Premultiply in linear space — then encode",
              ease((t - A[6]) / 0.6))
    if t >= A[8]:
        _band_fit(im, 130, "Much shipped software still blends in gamma space — its soft shadows carry the seam",
                  ease((t - A[8]) / 0.6), size=22)
    return im


# ==================================================================
# BEAT 4 — The Linear Pipeline
# (Rework Dec 23, 2026: one image rides a rail through the four
# stations — decode gate, composite station (Porter-Duff chips
# light on their spoken words; a sprite is composited over the
# image in linear light, then a plus glow is added), float
# station (computed peak readout), encode-once gate — while
# its alpha matte rides a separate rail below, never encoded.
# The closing scene over the suite plate is unchanged.)
# ==================================================================
_B4 = {}
B4_STOPS = [(215, "Decode", "Everything to linear light"),
            (480, "Composite", "In values proportional to light"),
            (745, "Float Buffers", "Nothing clips, nothing rounds"),
            (1010, "Encode Once", "At the end, for the display")]
B4_IW, B4_IH = 300, 190


def _b4_assets():
    if "base_e" not in _B4:
        src = _plate("plate-gradient.mp4").frame(2.0).convert("RGB")
        src = src.crop((300, 120, 940, 525)).resize((B4_IW, B4_IH),
                                                    Image.LANCZOS)
        base_e = np.asarray(src, dtype=np.float32) / 255.0
        base_l = to_lin(base_e)
        yy, xx = np.mgrid[0:B4_IH, 0:B4_IW].astype(np.float32)
        sa = 0.80 * np.exp(-(((xx - 0.68 * B4_IW) ** 2
                              + (yy - 0.38 * B4_IH) ** 2)
                             / (2 * 46.0 ** 2)))
        sc_e = np.array([1.00, 0.62, 0.20], dtype=np.float32)
        comp_l = over(to_lin(sc_e), base_l, sa[..., None])
        glow = (np.exp(-(((xx - 0.55 * B4_IW) ** 2
                          + (yy - 0.45 * B4_IH) ** 2)
                         / (2 * 70.0 ** 2)))[..., None]
                * np.array([0.55, 0.36, 0.16], dtype=np.float32))
        _B4["base_e"] = base_e
        _B4["base_l"] = base_l
        _B4["comp_l"] = comp_l
        _B4["plus_l"] = comp_l + glow
        # The alpha matte of the travelling card, drawn at the
        # rail strip's own size (300x100): soft-edged rounded
        # rectangle union the sprite's disc.
        m = Image.new("L", (B4_IW, 100), 0)
        md = ImageDraw.Draw(m)
        md.rounded_rectangle([4, 4, B4_IW - 4, 96], 18, fill=235)
        m = np.asarray(m.filter(ImageFilter.GaussianBlur(4)),
                       dtype=np.float32) / 255.0
        myy, mxx = np.mgrid[0:100, 0:B4_IW].astype(np.float32)
        disc = np.exp(-(((mxx - 0.68 * B4_IW) ** 2
                         + (myy - 0.38 * 100) ** 2) / (2 * 30.0 ** 2)))
        matte = np.clip(np.maximum(m * 0.82, disc * 0.95), 0, 1)
        _B4["matte"] = Image.fromarray(
            (matte * 255).astype(np.uint8), "L").convert("RGB")
    return _B4


def _b4_x(t, A):
    XD, XC, XF, XE = (s[0] for s in B4_STOPS)
    if t < A[1]:
        return -170 + (XD + 170) * ease_out(t / A[1])
    if t < A[2]:
        return XD + (XC - XD) * ease((t - A[1]) / (A[2] - A[1]))
    if t < A[2] + 3.0:
        return XC + (XF - XC) * ease((t - A[2]) / 3.0)
    if t < A[3]:
        return float(XF)
    if t < A[3] + 3.0:
        return XF + (XE - XF) * ease((t - A[3]) / 3.0)
    return float(XE)


def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[7]:
        S = _b4_assets()
        text_a(im, (110, 84), "The linear pipeline", f_big, FG, ease(t / 0.8))
        x = _b4_x(t, A)
        XD, XC, XF, XE = (s[0] for s in B4_STOPS)
        # Dec 24, 2026 trim: the plus glow now lands on "light",
        # the last word of the compressed composite sentence
        # (new S2); the operator recital it used to ride on was cut.
        t_plus = word_onset_c(4, 1, "light")
        if t >= t_plus:
            work_l = S["plus_l"]
        elif t >= A[1]:
            work_l = S["comp_l"]
        else:
            work_l = S["base_l"]
        dec_u = clamp((x - (XD - 45)) / 90)
        enc_u = clamp((x - (XE - 45)) / 90)
        if enc_u > 0:
            disp = work_l * (1 - enc_u) + to_enc(work_l) * enc_u
        elif dec_u > 0:
            disp = S["base_e"] * (1 - dec_u) + work_l * dec_u
        else:
            disp = S["base_e"]
        img = Image.fromarray((np.clip(disp, 0, 1) * 255).astype(np.uint8),
                              "RGB")
        # Rails.
        dr.line([70, 412, 1210, 412], fill=MUT, width=2)
        rail_a = 0.7 if t < A[4] else 1.0
        dr.line([70, 658, 1210, 658], fill=mix(MUT, CYAN, rail_a - 0.3)
                if t >= A[4] else MUT, width=3 if t >= A[4] else 2)
        # The image and its matte ride together.
        ix, iy = int(x - B4_IW / 2), 215
        _paste_faded(im, img, (ix, iy), 1.0)
        dr = ImageDraw.Draw(im)
        dr.rectangle([ix, iy, ix + B4_IW, iy + B4_IH], outline=EDGE, width=2)
        _paste_faded(im, S["matte"], (ix, 552), rail_a)
        dr = ImageDraw.Draw(im)
        # Station gates, titles, subs. The highlighted station
        # follows the IMAGE's position, not the sentence clock —
        # during the encode sentence the image is still travelling
        # from Float to the gate.
        mids = [(XD + XC) / 2, (XC + XF) / 2, (XF + XE) / 2]
        active = 0 if x < mids[0] else 1 if x < mids[1] \
            else 2 if x < mids[2] else 3
        for i, (cx, name, sub) in enumerate(B4_STOPS):
            a_in = ease((t - A[i]) / 0.7) if i < 3 else ease((t - A[3]) / 0.7)
            col = FG if i == active else MUT
            gcol = GOLD if i == active else EDGE
            dr.line([cx - 165, 195, cx - 165, 415], fill=gcol, width=3)
            dr.line([cx + 165, 195, cx + 165, 415], fill=gcol, width=3)
            dr.line([cx - 165, 195, cx + 165, 195], fill=gcol, width=3)
            text_a(im, (cx, 182), name, f_lab, col, max(a_in, 0.35),
                   anchor="mm")
            if a_in > 0:
                _band_fit_at(im, cx, 448, sub, a_in, size=17, max_w=240)
        # Dec 24, 2026 trim: the Porter-Duff chip row is REMOVED —
        # the operator recital was cut from the narration, the
        # words are no longer spoken, and the series chip rule
        # times chips to spoken words.
        # Float readout — the working buffer's true peak.
        if A[2] + 3.0 <= t < A[3] + 3.0:
            peak = float(work_l.max())
            text_a(im, (int(x + B4_IW / 2 + 18), 300),
                   f"Peak {peak:.2f} in float",
                   f_sm, FG, ease((t - (A[2] + 3.0)) / 0.6), anchor="lm")
        # Alpha's own story, on its rail.
        if t >= A[4]:
            text_a(im, (640, 522), "Alpha — carried linearly in both worlds",
                   f_lab, CYAN, ease((t - A[4]) / 0.6), anchor="mm")
        if t >= A[5]:
            text_a(im, (640, 692), "A fraction of coverage, not a brightness — encoding it would corrupt the weights",
                   f_sm, MUT, ease((t - A[5]) / 0.6), anchor="mm")
        return im
    pr = _plate("plate-suite.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t - A[7], 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[7]) / 0.8))
    text_a(im, (110, 84), "Where color, coverage and light all meet", F(FB, 32),
           FG, ease((t - A[8]) / 0.8))
    if t >= A[10]:
        _paste_band(im, ease((t - A[10]) / 0.6))
        _band_fit(im, 610, "Next — Color in Software, the color-managed tools of the trade",
                  ease((t - A[10]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
