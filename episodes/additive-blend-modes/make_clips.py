"""Animated clips for the episode — What is Additive Blending? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft
(Ep62 of the 108-episode order). Four beats rendered at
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
TAIL_PAD = {1: 0.40, 2: 0.35, 3: 0.33}  # set from timings.json after ASR (Dec 23, 2026 refocus takes)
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
# REAL LIGHT FIELDS (Dec 23, 2026 refocus) — float32 fields summed
# per pixel over a dark wall. No mix(), no triangle cones: the
# picture IS the addition the narration describes.
# ==================================================================
_LF = {}
LAMP_A = (330, 205)
LAMP_B = (880, 205)
MARKER = (605, 478)
TINT_A = (1.00, 0.70, 0.36)
TINT_B = (0.60, 0.76, 1.00)


def _wall_ambient():
    if "amb" not in _LF:
        rng = np.random.default_rng(26)
        yy = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
        top = np.array([0.052, 0.048, 0.044], np.float32)
        bot = np.array([0.020, 0.019, 0.018], np.float32)
        amb = top[None, None, :] * (1.0 - yy[..., None]) \
            + bot[None, None, :] * yy[..., None]
        amb[560:, :, :] *= np.array([0.80, 0.86, 0.96], np.float32)
        noise = rng.random((H // 4, W // 4)).astype(np.float32)
        noise = np.asarray(Image.fromarray(
            (noise * 255).astype(np.uint8)).resize(
            (W, H), Image.BILINEAR), np.float32) / 255.0
        _LF["amb"] = (amb * (0.92 + 0.16 * noise[..., None])).astype(
            np.float32)
    return _LF["amb"]


def _lamp_field(lamp, marker, target):
    """Scalar float32 field of one lamp: downward cone, cosine
    falloff, inverse-square-ish distance falloff — normalized so
    the field reads exactly `target` at `marker`."""
    key = ("f", lamp, marker, target)
    if key not in _LF:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dx, dy = xx - lamp[0], yy - lamp[1]
        d = np.sqrt(dx * dx + dy * dy) + 1e-6
        cosang = np.clip(dy / d, 0.0, 1.0)
        raw = (cosang ** 1.8) / (1.0 + (d / 460.0) ** 2)
        raw = raw / raw[marker[1], marker[0]] * np.float32(target)
        _LF[key] = raw.astype(np.float32)
    return _LF[key]


def _light_img(terms, amb=None):
    """terms: (field, tint, gain) triples. Returns clip01(ambient +
    sum of gain * field * tint) as an RGBA image."""
    acc = (_wall_ambient() if amb is None else amb).copy()
    for field, tint, gain in terms:
        if gain > 0.0:
            acc += (field * np.float32(gain))[..., None] \
                * np.array(tint, np.float32)[None, None, :]
    return Image.fromarray(
        (np.clip(acc, 0.0, 1.0) * 255).astype(np.uint8),
        "RGB").convert("RGBA")


def _lamp_fixture(dr, lamp):
    lx, ly = lamp
    dr.polygon([(lx - 34, ly + 16), (lx + 34, ly + 16),
                (lx + 16, ly - 18), (lx - 16, ly - 18)],
               fill=(24, 24, 28, 255))
    dr.line([lx, ly - 18, lx, ly - 74], fill=(24, 24, 28, 255),
            width=5)
    dr.ellipse([lx - 9, ly + 2, lx + 9, ly + 20],
               fill=(255, 236, 190, 255))


def _marker_ring(dr, marker):
    mx, my = marker
    dr.ellipse([mx - 11, my - 11, mx + 11, my + 11],
               outline=(255, 255, 255, 255), width=3)
    dr.ellipse([mx - 2, my - 2, mx + 2, my + 2],
               fill=(255, 255, 255, 255))


def _flame_frame(t):
    pr = _plate("plate-flame.mp4", tail_from=0.0)
    return pr.frame(_pingpong(t, 0.45)).convert("RGBA")


# ==================================================================
# BEAT 1 — Plus: The Operator That Adds Light
# ==================================================================
def beat1(t):
    A = anchors(1)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[5]:
        im = _flame_frame(t)
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "Fire, sparks, explosions",
               f_big, FG, ease((t - A[2]) / 0.8))
        if t >= A[3]:
            _paste_band(im, ease((t - A[3]) / 0.6))
            _band_fit(im, 610, "Every particle adds its light to the pixel it covers",
                      ease((t - A[3]) / 0.6))
        return im
    FA = _lamp_field(LAMP_A, MARKER, 0.62)
    FBf = _lamp_field(LAMP_B, MARKER, 0.58)
    gain_b = ease((t - A[6]) / 2.5) if t >= A[6] else 0.0
    im = _light_img([(FA, TINT_A, 1.0), (FBf, TINT_B, gain_b)])
    if t < A[5] + 1.0:
        im = Image.blend(_flame_frame(t), im, ease((t - A[5]) / 1.0))
    dr = ImageDraw.Draw(im)
    _lamp_fixture(dr, LAMP_A)
    _lamp_fixture(dr, LAMP_B)
    _marker_ring(dr, MARKER)
    _paste_top_band(im, ease((t - A[5]) / 0.8))
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Light simply adds", f_big, FG,
           ease((t - A[5]) / 0.8))
    vA = float(FA[MARKER[1], MARKER[0]])
    vB_full = float(FBf[MARKER[1], MARKER[0]])
    if t < A[10]:
        panel_box(dr, [615, 388, 1235, 516])
        if gain_b <= 0.0:
            text_a(im, (925, 430), f"Lamp A alone at the marker: {vA:.2f}",
                   f_lab, FG, 1.0, anchor="mm")
            text_a(im, (925, 474), "One lamp, one pool of light",
                   f_sm, MUT, 1.0, anchor="mm")
        elif gain_b < 1.0:
            text_a(im, (925, 430),
                   f"Lamp A {vA:.2f} + Lamp B {vB_full * gain_b:.2f}",
                   f_lab, FG, 1.0, anchor="mm")
            text_a(im, (925, 474), f"Sum at the marker: {vA + vB_full * gain_b:.2f}",
                   f_sm, GOLD, 1.0, anchor="mm")
        else:
            text_a(im, (925, 430),
                   f"Where they cross: {vA:.2f} + {vB_full:.2f} = {vA + vB_full:.2f}",
                   f_lab, FG, 1.0, anchor="mm")
            text_a(im, (925, 474), "Past 1.0 — float keeps it, the screen clips it",
                   f_sm, GOLD, 1.0, anchor="mm")
    if t >= A[6] and t < A[12]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "Two lamps, one wall — the wall receives both",
                  ease((t - A[6]) / 0.6))
    wld = word_onset(1, 7, "linear")
    if wld <= t < A[10]:
        _chip(im, dr, (760, 96, 1180, 184), "Linear Dodge",
              "Plus, under an editor's plainer name",
              ease((t - wld) / 0.6))
    if t >= A[10]:
        panel_box(dr, [150, 120, 600, 260])
        text_a(im, (375, 160), "8-bit: the sum clips to white", f_sm, RED,
               1.0, anchor="mm")
        dr.rectangle([190, 200, 560, 228], fill=(245, 245, 245))
        panel_box(dr, [680, 120, 1130, 260])
        text_a(im, (905, 160), "Half float: headroom past one", f_sm,
               GREEN, 1.0, anchor="mm")
        dr.rectangle([720, 200, 1090, 228], outline=EDGE, width=2)
        dr.rectangle([720, 200, 720 + int(370 * 1.6 / 2.2), 228],
                     fill=(255, 214, 90))
        text_a(im, (905, 246), "Sums pile past 1.0 — intact", F(FR, 16),
               MUT, 1.0, anchor="mm")
    if t >= A[12]:
        words = ["Fire", "Sparks", "Lightning", "Bloom"]
        for i, wtxt in enumerate(words):
            tt = A[12] + i * 0.45
            a = ease((t - tt) / 0.5)
            if a > 0:
                _chip(im, dr, (120 + i * 270, 620, 120 + i * 270 + 230, 690),
                      wtxt, "", a)
    return im


# ==================================================================
# BEAT 2 — Addition Is What Light Does
# ==================================================================
_B2L = {}


def _glow_scalar(w, h, cx, cy, r, peak):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d2 = (xx - cx) ** 2 + (yy - cy) ** 2
    return (peak * np.exp(-d2 / (2.0 * (r * 0.55) ** 2))).astype(
        np.float32)


def _sum_panel(gA, gB):
    """One commutativity panel (550x270): the SAME two float layers
    under gains gA/gB — addition order lives only in which gain
    ramps first, so the finished panels are pixel-identical."""
    if "sp" not in _B2L:
        base = np.full((270, 550, 3), 0.030, np.float32)
        LA = _glow_scalar(550, 270, 205, 140, 130, 0.55)
        LB = _glow_scalar(550, 270, 345, 140, 130, 0.50)
        _B2L["sp"] = (base, LA, LB)
    base, LA, LB = _B2L["sp"]
    acc = base + (LA * np.float32(gA))[..., None] \
        * np.array(TINT_A, np.float32)[None, None, :] \
        + (LB * np.float32(gB))[..., None] \
        * np.array(TINT_B, np.float32)[None, None, :]
    img = Image.fromarray((np.clip(acc, 0, 1) * 255).astype(np.uint8),
                          "RGB")
    val = 0.030 + float(LA[140, 275]) * gA + float(LB[140, 275]) * gB
    return img, val


def _landscape_arr(w=550, h=270):
    if "land" not in _B2L:
        yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
        top = np.array([0.16, 0.20, 0.34], np.float32)
        bot = np.array([0.85, 0.55, 0.32], np.float32)
        img = top[None, None, :] * (1 - yy[..., None]) \
            + bot[None, None, :] * yy[..., None]
        im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(
            np.uint8), "RGB")
        dr = ImageDraw.Draw(im)
        dr.ellipse([366, 44, 414, 92], fill=(250, 217, 140))
        dr.polygon([(0, 150), (120, 105), (260, 148), (400, 112),
                    (550, 150), (550, 270), (0, 270)], fill=(52, 64, 86))
        dr.polygon([(0, 205), (160, 168), (330, 200), (470, 176),
                    (550, 205), (550, 270), (0, 270)], fill=(30, 40, 34))
        dr.rectangle([0, 238, 550, 270], fill=(24, 34, 44))
        _B2L["land"] = np.asarray(im).astype(np.float32) / 255.0
    return _B2L["land"]


def _smoke_arr(w=550, h=270, seed=5):
    """A warm smoke wisp with real partial alpha (blob spine, same
    construction as Ep24's pair, drawn at panel size)."""
    if "smoke" not in _B2L:
        rng = np.random.default_rng(seed)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        alpha = np.zeros((h, w), np.float32)
        for i in range(46):
            u = i / 45.0
            cx = (0.05 + 0.9 * u) * w
            cy = h * (0.46 + 0.13 * math.sin(u * 4.1 + 0.6)) \
                + float(rng.normal(0, h * 0.02))
            sig = h * (0.07 + 0.11 * math.sin(math.pi * u) ** 0.7) \
                * float(0.8 + 0.4 * rng.random())
            amp = 0.10 + 0.30 * math.sin(math.pi * u) ** 0.65
            r = int(sig * 2.8)
            x0, x1 = max(0, int(cx - r)), min(w, int(cx + r + 1))
            y0, y1 = max(0, int(cy - r)), min(h, int(cy + r + 1))
            g = np.exp(-(((xx[y0:y1, x0:x1] - cx) ** 2) / 1.9
                         + ((yy[y0:y1, x0:x1] - cy) ** 2))
                       / (2 * sig * sig))
            alpha[y0:y1, x0:x1] += amp * g
        alpha = np.clip(alpha * (0.85 / max(alpha.max(), 1e-6)),
                        0, 0.88)
        dens = np.clip(alpha / 0.85, 0, 1)
        edge = np.array([0.61, 0.56, 0.51], np.float32)
        core = np.array([0.96, 0.82, 0.63], np.float32)
        col = edge[None, None, :] \
            + (core - edge)[None, None, :] * dens[..., None]
        _B2L["smoke"] = (col.astype(np.float32), alpha.astype(
            np.float32))
    return _B2L["smoke"]


def _over(f_rgb, f_a, b_rgb):
    return f_rgb * f_a[..., None] + b_rgb * (1.0 - f_a[..., None])


def _shifted(canvas_shape, arr, ox, oy):
    """arr pasted onto a zero canvas of canvas_shape at offset
    (ox, oy), clipped — used to slide layers in."""
    out = np.zeros(canvas_shape, arr.dtype)
    h, w = arr.shape[:2]
    x0, x1 = max(0, ox), min(canvas_shape[1], ox + w)
    y0, y1 = max(0, oy), min(canvas_shape[0], oy + h)
    if x1 > x0 and y1 > y0:
        out[y0:y1, x0:x1] = arr[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
    return out


def beat2(t):
    A = anchors(2)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t < A[4]:
        # two beams cross on one wall — the phase-1 light scene
        M2 = (640, 440)
        FA = _lamp_field((430, 190), M2, 0.55)
        FBf = _lamp_field((850, 190), M2, 0.50)
        im = _light_img([(FA, TINT_A, 1.0), (FBf, TINT_B, 1.0)])
        dr = ImageDraw.Draw(im)
        _lamp_fixture(dr, (430, 190))
        _lamp_fixture(dr, (850, 190))
        _marker_ring(dr, M2)
        _paste_top_band(im, ease(t / 0.8))
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "Addition is what light does", f_big, FG,
               ease(t / 0.8))
        vA = float(FA[M2[1], M2[0]]); vB = float(FBf[M2[1], M2[0]])
        panel_box(dr, [690, 500, 1240, 610])
        text_a(im, (965, 540),
               f"Where they cross: {vA:.2f} + {vB:.2f} = {vA + vB:.2f}",
               f_lab, FG, 1.0, anchor="mm")
        text_a(im, (965, 582), "Neither lamp knows the other is on",
               f_sm, MUT, 1.0, anchor="mm")
        if t >= A[3]:
            _chip(im, dr, (80, 500, 470, 610), "Superposition",
                  "The physicists' name for it", ease((t - A[3]) / 0.6))
        return im
    if t < A[7]:
        text_a(im, (110, 84), "Addition is what light does", f_big, FG, 1.0)
        g1a = ease((t - A[4]) / 2.5); g1b = ease((t - A[5]) / 2.5) \
            if t >= A[5] else 0.0
        p1, v1 = _sum_panel(g1a, g1b)
        p2, v2 = _sum_panel(g1b, g1a)
        for (x0, ttl, panel, val) in (
                (60, "A first, then B", p1, v1),
                (640, "B first, then A", p2, v2)):
            panel_box(dr, [x0, 150, x0 + 578, 480])
            text_a(im, (x0 + 289, 182), ttl, f_lab, FG, 1.0,
                   anchor="mm")
            im.paste(panel.convert("RGBA"), (x0 + 14, 196))
            text_a(im, (x0 + 289, 512), f"At the marker: {val:.2f}",
                   f_lab, GOLD, 1.0, anchor="mm")
        dr = ImageDraw.Draw(im)
        if t >= A[6]:
            _paste_band(im, ease((t - A[6]) / 0.6))
            _band_fit(im, 610, "No front, no back — no order to get right",
                      ease((t - A[6]) / 0.6))
        return im
    if t < A[8]:
        # over, for contrast: order is everything there
        text_a(im, (110, 84), "Over is the opposite bargain", f_big, FG,
               ease((t - A[7]) / 0.8))
        land = _landscape_arr()
        scol, salpha = _smoke_arr()
        u = ease((t - A[7]) / 1.4)
        left = _over(_shifted(scol.shape, scol, int(-90 * (1 - u)), 0),
                     _shifted(salpha.shape, salpha, int(-90 * (1 - u)), 0),
                     land)
        oy = int(-270 * (1 - u))
        buried = _shifted(land.shape, land, 0, oy)
        fa = np.zeros((270, 550), np.float32)
        fa[max(0, oy):min(270, oy + 270), :] = 1.0
        right = _over(buried, fa,
                      _over(scol, salpha, np.zeros_like(land)))
        for (x0, ttl, arr) in (
                (60, "Smoke over landscape", left),
                (640, "Landscape over smoke", right)):
            panel_box(dr, [x0, 150, x0 + 578, 480])
            text_a(im, (x0 + 289, 182), ttl, f_lab, FG, 1.0,
                   anchor="mm")
            pim = Image.fromarray(
                (np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB")
            im.paste(pim.convert("RGBA"), (x0 + 14, 196))
        dr = ImageDraw.Draw(im)
        text_a(im, (929, 512), "The smoke is gone", f_lab, RED, 1.0,
               anchor="mm")
        text_a(im, (W / 2, 600), "Over spends the background — most of it never arrives",
               f_lab, FG, ease((t - A[7] - 0.8) / 0.6), anchor="mm")
        return im
    text_a(im, (110, 84), "Addition is what light does", f_big, FG, 1.0)
    p1, v1 = _sum_panel(1.0, 1.0)
    p2, v2 = _sum_panel(1.0, 1.0)
    for (x0, ttl, panel, val) in (
            (60, "A first, then B", p1, v1),
            (640, "B first, then A", p2, v2)):
        panel_box(dr, [x0, 150, x0 + 578, 480])
        text_a(im, (x0 + 289, 182), ttl, f_lab, FG, 1.0, anchor="mm")
        im.paste(panel.convert("RGBA"), (x0 + 14, 196))
        text_a(im, (x0 + 289, 512), f"At the marker: {val:.2f}",
               f_lab, GOLD, 1.0, anchor="mm")
    dr = ImageDraw.Draw(im)
    _paste_band(im, ease((t - A[8]) / 0.6))
    _band_fit(im, 610, "Plus spends nothing — every layer contributes all of its light",
              ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — Where Addition Runs the World
# ==================================================================
_P3 = {}


def _particles(A):
    if "list" not in _P3:
        rng = np.random.default_rng(7)
        n = 132
        parts = []
        for i in range(n):
            u = (i + float(rng.random()) * 0.7) / n
            spawn = A[1] + 0.3 + (A[2] - A[1] - 0.9) * (u ** 1.12)
            x = float(np.clip(rng.normal(640, 165), 90, 1190))
            y = float(648 - (rng.random() ** 1.6) * 300)
            size = float(rng.uniform(46, 120))
            warm = float(rng.uniform(0.45, 0.75))
            tint = (1.0, warm, float(rng.uniform(0.14, 0.34)))
            peak = float(rng.uniform(0.15, 0.30))
            parts.append((spawn, x, y, size, tint, peak))
        parts.sort(key=lambda p: p[0])
        _P3["list"] = parts
    return _P3["list"]


def _add_sprite(buf, x, y, size, tint, peak):
    r = int(size * 1.6)
    x0, x1 = max(0, int(x - r)), min(W, int(x + r + 1))
    y0, y1 = max(0, int(y - r)), min(H, int(y + r + 1))
    if x1 <= x0 or y1 <= y0:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    g = peak * np.exp(-(((xx - x) ** 2 + (yy - y) ** 2)
                        / (2.0 * (size * 0.42) ** 2)))
    buf[y0:y1, x0:x1] += g[..., None] \
        * np.array(tint, np.float32)[None, None, :]


def _particle_state(t, A):
    st = _P3.setdefault("st", {"n": 0, "last": -1.0, "buf": None})
    if st["buf"] is None or t < st["last"]:
        st.update(n=0, buf=np.zeros((H, W, 3), np.float32))
    st["last"] = t
    parts = _particles(A)
    while st["n"] < len(parts) and parts[st["n"]][0] <= t:
        _, x, y, size, tint, peak = parts[st["n"]]
        _add_sprite(st["buf"], x, y, size, tint, peak)
        st["n"] += 1
    return st["buf"], st["n"]


def _exposure(k, w=940, h=330):
    """One star-trail exposure: the same star field rotated a step
    around the pole. Exposure k is a pure function — the stack is
    the running sum of these arrays."""
    if "stars" not in _P3:
        rng = np.random.default_rng(11)
        n = 110
        _P3["stars"] = (
            rng.uniform(30, 430, n).astype(np.float32),
            rng.uniform(0, 2 * math.pi, n).astype(np.float32),
            rng.uniform(0.25, 1.0, n).astype(np.float32),
            rng.uniform(0.85, 1.0, (n, 3)).astype(np.float32))
    rad, ang, bri, tint = _P3["stars"]
    arr = np.full((h, w, 3), 0.012, np.float32)
    off = math.radians(2.2) * k
    px, py = w / 2.0, h * 0.46
    xs = px + rad * np.cos(ang + off)
    ys = py + rad * np.sin(ang + off) * 0.62
    for x, y, b, tn in zip(xs, ys, bri, tint):
        xi, yi = int(round(float(x))), int(round(float(y)))
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                xx2, yy2 = xi + dx, yi + dy
                if 0 <= xx2 < w and 0 <= yy2 < h:
                    wgt = float(b) * (0.85 if dx == 0 and dy == 0
                                      else 0.30)
                    arr[yy2, xx2] += tn * wgt
    return arr


def beat3(t):
    A = anchors(3)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        buf, n = _particle_state(t, A)
        amb = _wall_ambient() * np.float32(0.45)
        acc = amb + buf
        im = Image.fromarray(
            (np.clip(acc, 0.0, 1.0) * 255).astype(np.uint8),
            "RGB").convert("RGBA")
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "Where addition runs the world", f_big,
               FG, ease(t / 0.8))
        _chip(im, dr, (830, 120, 1190, 208), f"Particles added: {n}",
              "None replaces another", 1.0)
        if t >= A[1]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "A game fire — every particle adds its light, none erases",
                      ease((t - A[1]) / 0.6))
        return im
    if t < A[3]:
        # light shaft + street-lamp halo, core past 1.0 in float
        amb = _wall_ambient()
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        head = (880, 290)
        d2 = (xx - head[0]) ** 2 + (yy - head[1]) ** 2
        halo = (1.80 * np.exp(-d2 / (2.0 * 170.0 ** 2))).astype(
            np.float32)
        shaft = _lamp_field((150, 30), (520, 470), 0.42)
        im = _light_img([(shaft, (0.55, 0.68, 1.0), 1.0),
                         (halo, (1.0, 0.78, 0.45), 1.0)], amb=amb)
        dr = ImageDraw.Draw(im)
        dr.line([head[0], 660, head[0], head[1] + 8],
                fill=(20, 20, 24, 255), width=10)
        dr.ellipse([head[0] - 13, head[1] - 13, head[0] + 13,
                    head[1] + 13], fill=(255, 240, 200, 255))
        _paste_top_band(im, ease((t - A[2]) / 0.8))
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "Where addition runs the world", f_big,
               FG, 1.0)
        v = float(amb[head[1], head[0], 0]) + float(halo[head[1],
                                                         head[0]])
        _chip(im, dr, (80, 120, 580, 208), f"Lamp core in float: {v:.2f}",
              "The screen clips at 1.0 — the data keeps the sum",
              ease((t - A[2]) / 0.6))
        _paste_band(im, ease((t - A[2]) / 0.6))
        _band_fit(im, 610, "Light shafts and glow — the same sum, worn by the air",
                  ease((t - A[2]) / 0.6))
        return im
    if t < A[4]:
        # exposure stacking: eight frames, one running sum
        k = min(8, 1 + int((t - A[3]) / 1.3))
        buf = np.zeros((330, 940, 3), np.float32)
        for j in range(k):
            buf += _exposure(j)
        pim = Image.fromarray(
            (np.clip(buf, 0, 1) * 255).astype(np.uint8), "RGB")
        im = Image.new("RGBA", (W, H), BG + (255,))
        dr = ImageDraw.Draw(im)
        panel_box(dr, [156, 136, 1124, 494])
        im.paste(pim.convert("RGBA"), (170, 150))
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "Where addition runs the world", f_big,
               FG, 1.0)
        _chip(im, dr, (750, 530, 1215, 618), f"Exposures added: {k} of 8",
              "Star trails are addition, done by a camera",
              ease((t - A[3]) / 0.6))
        text_a(im, (110, 560), "One long exposure, taken in slices",
               f_lab, FG, ease((t - A[3]) / 0.6))
        return im
    # premultiplied plus: the stored values add directly
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Where addition runs the world", f_big, FG, 1.0)
    text_a(im, (110, 150), "Plus, in its stored form", f_lab, GOLD,
           ease((t - A[4]) / 0.6))

    def pchip(x0, ttl, val, a, sw, wdt=340):
        if a <= 0:
            return
        panel_box(dr, [x0, 240, x0 + wdt, 380])
        dr.rectangle([x0 + 24, 268, x0 + 84, 328], fill=sw)
        text_a(im, (x0 + 100, 282), ttl, f_lab, FG, a)
        text_a(im, (x0 + 100, 322), val, f_sm, MUT, a)

    pchip(70, "Front — stored", "0.35 · α 0.50", ease((t - A[4]) / 0.6),
          (89, 62, 32))
    text_a(im, (445, 310), "+", F(FB, 40), FG, ease((t - A[4]) / 0.6),
           anchor="mm")
    pchip(480, "Back — stored", "0.28 · α 0.40",
          ease((t - A[4] - 0.5) / 0.6), (71, 50, 26))
    if t >= A[5]:
        text_a(im, (855, 310), "=", F(FB, 40), FG,
               ease((t - A[5]) / 0.6), anchor="mm")
        pchip(885, "Plus — as stored", "0.63 · α 0.90",
              ease((t - A[5]) / 0.6), (161, 113, 58), wdt=355)
        _paste_band(im, ease((t - A[5] - 0.4) / 0.6))
        _band_fit(im, 610, "No weighting, no order — exactly as stored",
                  ease((t - A[5] - 0.4) / 0.6))
    return im


# ==================================================================
# BEAT 4 — The Rest of the Shelf
# ==================================================================
def beat4(t):
    A = anchors(4)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t < A[3]:
        text_a(im, (110, 84), "The rest of the shelf", f_big, FG,
               ease(t / 0.8))
        cards = [
            (70, "Multiply", "Can only darken", "mult"),
            (470, "Screen", "Its brightening mirror", "screen"),
            (870, "Contrast family", "Bends the middle of the range",
             "contrast"),
        ]
        for i, (x0, ttl, sub, kind) in enumerate(cards):
            a = ease((t - A[1] - i * 3.2) / 0.6)
            if a <= 0:
                continue
            panel_box(dr, [x0, 170, x0 + 340, 430])
            text_a(im, (x0 + 170, 206), ttl, f_lab, FG, a, anchor="mm")
            text_a(im, (x0 + 170, 244), sub, f_sm, MUT, a, anchor="mm")
            if kind in ("mult", "screen"):
                for j in range(10):
                    if kind == "mult":
                        v = int(235 * (1 - (j / 9.0) * 0.87))
                    else:
                        v = int(25 + (j / 9.0) * 210)
                    dr.rectangle([x0 + 24 + j * 30, 300,
                                  x0 + 48 + j * 30, 380],
                                 fill=(v, v, v))
            else:
                pts = []
                for j in range(41):
                    u = j / 40.0
                    s = u * u * (3 - 2 * u)
                    pts.append((x0 + 50 + u * 240, 380 - s * 100))
                dr.line(pts, fill=GOLD, width=4)
                dr.line([x0 + 50, 380, x0 + 290, 280], fill=MUT,
                        width=2)
        if t >= A[2]:
            names = ["Dissolve", "Darken", "Multiply", "Screen",
                     "Overlay", "Soft Light", "Hard Light",
                     "Difference", "Hue", "Luminosity"]
            for i, nm in enumerate(names):
                x0 = 70 + (i % 5) * 232
                y0 = 470 + (i // 5) * 78
                a = ease((t - A[2] - i * 0.12) / 0.5)
                if a <= 0:
                    continue
                panel_box(dr, [x0, y0, x0 + 208, y0 + 58])
                text_a(im, (x0 + 104, y0 + 29), nm, f_sm, FG, a,
                       anchor="mm")
            text_a(im, (W / 2, 668), "An atlas at the end takes the blend modes one at a time",
                   f_sm, MUT, ease((t - A[2] - 0.8) / 0.6), anchor="mm")
        return im
    if t < A[5]:
        FA = _lamp_field(LAMP_A, MARKER, 0.62)
        FBf = _lamp_field(LAMP_B, MARKER, 0.58)
        im = _light_img([(FA, TINT_A, 1.0), (FBf, TINT_B, 1.0)])
        dr = ImageDraw.Draw(im)
        _lamp_fixture(dr, LAMP_A)
        _lamp_fixture(dr, LAMP_B)
        _paste_top_band(im, ease((t - A[3]) / 0.8))
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "The rest of the shelf", f_big, FG, 1.0)
        if t < A[4]:
            _paste_band(im, ease((t - A[3] - 0.5) / 0.6))
            _band_fit(im, 610, "Never a mode at all — the one light itself uses",
                      ease((t - A[3] - 0.5) / 0.6))
        return im
    pr = _plate("plate-smoke.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t - A[5], 0.45)).convert("RGBA"),
             (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[5]) / 0.8))
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Born in encoded space", f_big, FG,
           ease((t - A[5]) / 0.8))
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "Add encoded values and the sum is easy to compute — and quietly wrong",
                  ease((t - A[6]) / 0.6))
    if t >= A[7]:
        _chip(im, dr, (700, 470, 1180, 558), "Next — the linear alternative",
              "The last episode of this section",
              ease((t - A[7]) / 0.6))
    return im



if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
