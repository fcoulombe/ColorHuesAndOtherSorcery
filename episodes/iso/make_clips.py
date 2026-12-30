"""Animated clips for the ISO episode — What is ISO? (1280x720).

REWORKED Dec 28, 2026 for the ISO split (Ep60, 529 words),
visuals under the owner's redirect ("use the cinematic"):
cinematic photographic plates carry every scene; the computed
elements are composited INTO the plates (photonplate) — Beat 1
opens on the night plate with the Poisson photon accumulation
composited in as it builds; Beat 2's gain chain is composited
over the dimmed night plate and the doubling is acted out on
the plate's own pixels; Beat 3's noise panel carries computed
Poisson grids. Text patterns per doc-review/text-fix-patterns-
2026-12-27.md (hdr_gate, end-gated band lines, shrink-to-fit
chips, one owner per bottom baseline).

Created Dec 20, 2026, from the owner-approved script draft of the
same day (Ep55 of the 101-episode order). Four beats rendered at
FULL segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.
Cinematic plates carry the scene beats per the owner's Dec 14,
2026 cinematic-first ruling; programmatic overlays carry the
information; the grain fields, the gain chain, the shot-noise
figures, the invariance comparison and the dual-native paths are
genuinely diagrammatic and stay drawn: the film still life
carries the emulsion beat, the night street carries the scarce
light. The invariance hedges stay exactly as drafted — never
strengthened on screen.
"""
import json, math, os, subprocess
import random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import photonplate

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
TAIL_PAD = {1: 0.23, 2: 0.30}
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


# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate().
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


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
    # shrink-to-fit: title/sub never wider than the box
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(FB, 30, title, max_w), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")


# ==================================================================
# BEAT 1 — On Film, the Number Was True
# Opening (owner redirect, Dec 28, 2026 — "use the cinematic"):
# the night photographic plate carries the scene, with the
# computed Poisson photon accumulation composited INTO it
# (photonplate.PlatePhotons): photons are counted per sensor
# cell off the plate's own luminance, so the image builds
# sparse and wobbly and settles as counts grow. The film plate
# and grain scenes then carry the emulsion passage, as before.
# ==================================================================
def _grain(im, dr, coarse, seed=7):
    rng = random.Random(seed)
    cell = 34 if coarse else 13
    for gy in range(210, 520, cell):
        for gx in range(240, 1040, cell):
            v = rng.randint(90, 215)
            pad = 2 if coarse else 1
            dr.rectangle([gx + pad, gy + pad, gx + cell - pad, gy + cell - pad],
                         fill=(v, v, v + 8, 255))
    dr.rectangle([240, 210, 1040, 520], outline=FG, width=3)


_PHOT1 = None


def beat1(t):
    global _PHOT1
    A = anchors(1)
    if t < A[3]:
        pr = _plate("plate-night.mp4", tail_from=0.0)
        base = pr.frame(_pingpong(t, 0.45))
        if _PHOT1 is None:
            _PHOT1 = photonplate.PlatePhotons(photonplate.bright_ref(pr))
            _PHOT1._last = -1.0
        if t > _PHOT1._last:
            steps = max(1, int(round((t - _PHOT1._last) * 30)))
            for _ in range(steps):
                _PHOT1.advance(1.0 / 30.0)
            _PHOT1._last = t
        im = _PHOT1.modulate(base).convert("RGBA")
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "On film, the number was simply true", F(FB, 32), FG,
               hdr_gate(t))
        if t >= A[1]:
            sh, br = _PHOT1.measured_wobble()
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610,
                      f"Photons counted per pixel — shadows wobble ±{sh:.0f}%, bright patches ±{br:.0f}% (measured)",
                      ease((t - A[1]) / 0.6))
        return im
    im = Image.new("RGBA", (W, H), BG + (255,))
    if t >= A[5]:
        dr = ImageDraw.Draw(im)
        _grain(im, dr, True)
        if t < A[7]:
            text_a(im, (W / 2, 580), "Fast film — big, greedy grains", F(FB, 32), FG,
                   ease((t - A[5]) / 0.6), anchor="mm")
            text_a(im, (W / 2, 624), "The grains that catch scarce light are the grain you see in the print",
                   F(FR, 26), MUT, ease((t - A[5] - 0.3) / 0.6), anchor="mm")
    elif t >= A[4]:
        dr = ImageDraw.Draw(im)
        _grain(im, dr, False)
        text_a(im, (W / 2, 580), "Slow film — fine grains", F(FB, 32), FG,
               ease((t - A[4]) / 0.6), anchor="mm")
    else:
        pr = _plate("plate-film.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "On film, the number was simply true", F(FB, 32), FG,
               hdr_gate(t))
    w = word_start(1, 4, 25)
    if t >= w:
        _chip(im, dr, (730, 100, 1210, 188), "ISO 5800",
              "The standard that measures film speed — color negative",
              ease((t - w) / 0.6))
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "Digital inherited the scale, the dial and the word — and changed what the number means",
                  ease((t - A[7]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — On a Sensor, the Number Is Gain
# The night plate (dimmed) carries the scene; the gain chain is
# composited over it as series panels, and the doubling is acted
# out on the plate itself: at "Double the I S O" the same plate
# crop appears twice — the same electrons at file gain x1 and
# x2, the second twice as bright (computed gain applied to the
# photographic pixels).
# ==================================================================
def beat2(t):
    A = anchors(2)
    pr = _plate("plate-night.mp4", tail_from=0.0)
    base = pr.frame(_pingpong(t, 0.45)).convert("RGB")
    arr = np.asarray(base).astype(np.float64) * 0.55
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    dr = ImageDraw.Draw(im)
    stages = [("Photons arrive", 150), ("Electrons in the well", 430),
              ("Gain applied", 710), ("Numbers in the file", 990)]
    for label, cx in stages:
        dr.rounded_rectangle([cx - 105, 190, cx + 105, 320], 18,
                             fill=PANEL + (235,), outline=EDGE, width=3)
        parts = label.split(" ")
        mid = len(parts) // 2
        for j, line in enumerate((" ".join(parts[:mid]), " ".join(parts[mid:]))):
            if line:
                text_a(im, (cx, 232 + j * 42), line, F(FB, 29), FG, 1.0, anchor="mm")
    for i in range(3):
        arrow(dr, (stages[i][1] + 112, 255), (stages[i][1] + 168, 255),
              fill=GOLD + (255,), width=6, head=14)
    if t >= A[5]:
        crop = base.crop((340, 150, 940, 510)).resize((450, 270))
        gain2 = Image.fromarray(np.clip(
            np.asarray(crop).astype(np.float64) * 2.0, 0, 255).astype(np.uint8))
        for i, tile in enumerate((crop, gain2)):
            x0 = 170 + i * 490
            im.paste(tile.convert("RGBA"), (x0, 350))
            dr.rectangle([x0, 350, x0 + 450, 620], outline=EDGE, width=3)
        text_a(im, (395, 336), "Same electrons", F(FR, 25), FG,
               ease((t - A[5]) / 0.6), anchor="mm")
        text_a(im, (885, 336), "A file twice as bright", F(FR, 25), GOLD,
               ease((t - A[5]) / 0.6), anchor="mm")
    w = word_start(2, 2, 4)
    if t >= w:
        _chip(im, dr, (60, 96, 540, 184), "Quantum efficiency",
              "The fixed chance a photon becomes an electron",
              ease((t - w) / 0.6))
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "The sentence the dial invites — the sensor became more sensitive — is false",
                  ease((t - A[8]) / 0.6))
    if t >= A[9]:
        text_a(im, (W / 2, 656), "Not one extra photon is caught.",
               F(FB, 36), GOLD, ease((t - A[9]) / 0.6), anchor="mm")
    return im


# ==================================================================
# BEAT 3 — The Noise Was Never the ISO's Fault
# The night plate carries the scene; the panel's two photon-count
# rows carry COMPUTED Poisson grids (fresh samples every half
# second) with the wobble measured off the samples themselves.
# ==================================================================
def _poisson_grid(dr, x0, y0, cw, chh, cols, rows, mean, seed):
    rng = np.random.default_rng(seed)
    vals = rng.poisson(mean, size=(rows, cols)).astype(np.float64)
    for r in range(rows):
        for c in range(cols):
            v = vals[r, c] / mean if mean else 0.0
            g = int(255 * clamp(0.55 * v))
            dr.rectangle([x0 + c * cw, y0 + r * chh,
                          x0 + (c + 1) * cw - 2, y0 + (r + 1) * chh - 2],
                         fill=(g, g, g + 10, 255))
    wob = 100.0 * vals.std() / vals.mean() if vals.mean() > 0 else 0.0
    return wob


def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    pr = _plate("plate-night.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease(t / 0.8))
    text_a(im, (110, 84), "Scarce light means few photons", F(FB, 32), FG,
           hdr_gate(t))
    if t >= A[6]:
        panel_box(dr, (90, 130, 1190, 560))
        rows = [("10,000 photons in a pixel", "The wobble is 100 — one percent, invisible", 10000),
                ("100 photons in a pixel", "The wobble is 10 — a tenth of the whole signal", 100)]
        tick = int(t * 2)
        for i, (big, small, mean) in enumerate(rows):
            y = 218 + i * 170
            text_a(im, (150, y), big, F(FB, 42), FG, ease((t - A[6]) / 0.6))
            text_a(im, (150, y + 58), small, F(FR, 30), MUT,
                   ease((t - A[6] - 0.2) / 0.6))
            wob = _poisson_grid(dr, 880, y - 28, 16, 16, 17, 6, mean,
                                seed=5000 + i * 977 + tick)
            text_a(im, (150, y + 102), f"Measured wobble ±{wob:.0f}%", F(FR, 24), CYAN,
                   ease((t - A[6] - 0.2) / 0.6))
    w = word_start(3, 6, 2)
    if t >= w:
        _chip(im, dr, (730, 100, 1210, 188), "Shot noise",
              "The count wobbles by about the square root of the count",
              ease((t - w) / 0.6))
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 610, "Read noise — the hiss of the electronics — is the camera's smaller floor",
                  ease((t - A[9]) / 0.6))
    if t >= A[11]:
        text_a(im, (W / 2, 656), "It was bought with photons, or it was not bought.",
               F(FB, 34), GOLD, ease((t - A[11]) / 0.6), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    print("CLIPS DONE")
