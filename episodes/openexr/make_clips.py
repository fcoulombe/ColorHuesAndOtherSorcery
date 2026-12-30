"""Animated clips for the OpenEXR episode — What is OpenEXR? (1280x720).

Created Dec 20, 2026, from the owner-approved script draft of the
same day (Episode B of the Ep21 split). Four beats rendered at FULL
segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.
Cinematic plates carry the scene beats per the owner's Dec 14,
2026 cinematic-first ruling; programmatic overlays carry the
information; beats 2-3's layout diagrams are genuinely
diagrammatic and stay drawn:

  Beat 1 — the film-stage plate (carried over from the combined
  Episode 21's OpenEXR phase) under the history: the OpenEXR chip
  on its spoken word, the 1999 / 2003 / Academy Award / Academy
  Software Foundation beats as band lines and chips.
  Beat 2 — the generated VFX-suite plate under the channel stack:
  typed channel rows (Half / Float 32 / UInt), layer brackets,
  and the header-as-notebook panel with the Rec.709 default stamp.
  (The stereo-views sentence and its panels were cut in the
  Dec 30, 2026 trim.)
  Beat 3 — drawn layout diagrams: the scanline fill, the tile
  grid with its jumped-to patch, the in-file mip chain, the
  multi-part stack, and the deep pixel's sample list on a depth
  axis.
  Beat 4 — the generated film-scanner plate under the compression
  shelf (Piz's 35-55% band, Zip and run-length bars, B44's fixed
  44%, PXR24's 32->24 trim, DWA's quality dial, the ACES chip),
  then the drawn Radiance shape card for the closing look-back
  (shape only — the mechanism is RGBM's own episode): the tiles
  shrink into a GPU texture for RGBM, grow back for "this format
  never has to smuggle", and the close hands forward to BC6H
  (Dec 30, 2026 handoff fix).

PIL + numpy + stdlib only (the Mac build must run this). Plates
are read through the PlateReader below and ping-ponged so there
is no loop join.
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
TAIL_PAD = {1: 0.51, 2: 0.36, 3: 0.45}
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


# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate(). (Dec 27, 2026
# mechanism, doc-review/text-fix-patterns-2026-12-27.md M1; applied
# to this episode Dec 30, 2026 — the prep audit found the pill
# striking through the beat-1 and beat-2 opening lines.)
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)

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
    if sub:
        text_a(im, (cx, box[1] + 34), title, F(FB, 30), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, F(FR, 19), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, F(FB, 32), title_col, alpha, anchor="mm")


# ==================================================================
# BEAT 1 — A Format from a Film Studio
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    pr = _plate("plate-stage.mp4", tail_from=0.0)
    base = pr.frame(_pingpong(t, 0.45))
    im.paste(base.convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32)
    _paste_top_band(im, ease(t / 0.8))
    if t < A[5]:
        text_a(im, (110, 84), "Half float needed a home on disk", f_big, FG,
               hdr_gate(t))
    else:
        text_a(im, (110, 84), "Why did a film studio's house format win?",
               f_big, FG, ease((t - A[5]) / 0.6))
    w_exr = word_start(1, 1, 6)   # "OpenEXR."
    if t >= w_exr:
        _chip(im, dr, (856, 128, 1170, 216), "OpenEXR",
              "Half float's file home", ease((t - w_exr) / 0.6))
    if t >= A[2] and t < A[3]:
        _paste_band(im, ease((t - A[2]) / 0.6))
        _band_fit(im, 610,
                  "Built for its own pictures — work began in 1999, open source since 2003",
                  ease((t - A[2]) / 0.6))
    if t >= A[3] and t < A[4]:
        _paste_band(im, ease((t - A[3]) / 0.6))
        _band_fit(im, 610,
                  "The studio has reached for it on every production since",
                  ease((t - A[3]) / 0.6))
    if t >= A[4] and t < A[5]:
        w_aw = word_start(1, 4, 25)   # "Academy" (Award)
        if t >= w_aw:
            _chip(im, dr, (110, 128, 470, 216), "Academy Award",
                  "For technical achievement", ease((t - w_aw) / 0.6))
        _paste_band(im, ease((t - A[4]) / 0.6))
        _band_fit(im, 592, "Given away — and the industry took it:",
                  ease((t - A[4]) / 0.6))
        _band_fit(im, 636, "today the Academy Software Foundation looks after it",
                  ease((t - A[4] - 0.5) / 0.6))
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 592,
                  "Film needed both ends at once — the range of scanned film and rendered light,",
                  ease((t - A[6]) / 0.6))
        _band_fit(im, 636, "with fine steps where the eye looks",
                  ease((t - A[6] - 0.5) / 0.6))
    return im


# ==================================================================
# BEAT 2 — As Many Channels as the Work Needs
# ==================================================================
def _chan_row(im, dr, x, y, w, name, typ, col, alpha, note=None):
    panel_box(dr, (x, y, x + w, y + 52), fill=mix(BG, PANEL, alpha),
              edge=mix(BG, EDGE, alpha))
    dr.rounded_rectangle([x + 12, y + 14, x + 30, y + 38], 4,
                         fill=mix(BG, col, alpha))
    text_a(im, (x + 46, y + 26), name, F(FR, 20), FG, alpha, anchor="lm")
    text_a(im, (x + w - 16, y + 26), typ, F(FB, 19), col, alpha,
           anchor="rm")
    if note:
        text_a(im, (x + 46, y + 26), "", F(FR, 20), FG, alpha)


def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    pr = _plate("plate-suite-vfx.mp4", tail_from=0.0)
    base = pr.frame(_pingpong(t, 0.5))
    im.paste(base.convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 105))
    im.alpha_composite(shade, (0, 0))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32)
    _paste_top_band(im, ease(t / 0.8))
    text_a(im, (110, 84), "A file is not limited to four channels", f_big,
           FG, hdr_gate(t))
    x0, rw = 640, 530
    rows = [
        ("Color — R · G · B", "Half", CYAN),
        ("Depth", "Float 32", GOLD),
        ("Motion vectors", "Half", CYAN),
        ("Mattes", "Half", CYAN),
        ("Object IDs", "UInt", GREEN),
    ]
    n_rows = 2 if t < A[1] else 5
    for i, (nm, tp, col) in enumerate(rows[:n_rows]):
        ra = ease((t - (0.4 if i < 2 else A[1]) - (0 if i < 2 else (i - 2) * 0.45)) / 0.5) \
            if i >= 2 else ease((t - 0.4 - i * 0.5) / 0.5)
        _chan_row(im, dr, x0, 170 + i * 66, rw, nm, tp, col, clamp(ra))
    if t >= A[2] and t < A[3]:
        _paste_band(im, ease((t - A[2]) / 0.6))
        _band_fit(im, 610,
                  "Each channel picks its type — half for color, float for depth, integers for labels",
                  ease((t - A[2]) / 0.6))
    if t >= A[3] and t < A[4]:
        la = ease((t - A[3]) / 0.6)
        dr.rounded_rectangle([622, 152, 1190, 318], 10,
                             outline=mix(BG, GOLD, la), width=2)
        text_a(im, (632, 128), "Layer — Beauty", f_sm, mix(BG, GOLD, la), la)
        dr.rounded_rectangle([622, 330, 1190, 500], 10,
                             outline=mix(BG, CYAN, la), width=2)
        text_a(im, (632, 512), "Layer — One Light's Contribution", f_sm,
               mix(BG, CYAN, la), la)
        _paste_band(im, la)
        _band_fit(im, 610,
                  "Rebalance a single layer — without rendering anything again",
                  la)
    if t >= A[4]:
        na = ease((t - A[4]) / 0.6)
        panel_box(dr, (110, 170, 610, 470), fill=mix(BG, (18, 18, 25), na),
                  edge=mix(BG, EDGE, na))
        text_a(im, (140, 196), "The header — a notebook", f_lab, FG, na)
        attrs = ["Camera position", "Color timing of the day",
                 "Chromaticities — which primaries"]
        for i, s in enumerate(attrs):
            aa = ease((t - A[4] - 0.5 - i * 0.8) / 0.5) * na
            text_a(im, (140, 258 + i * 52), "·  " + s, f_sm,
                   mix(BG, FG, aa), aa)
        if t >= A[5]:
            ca = ease((t - A[5]) / 0.6)
            panel_box(dr, (126, 404, 594, 452),
                      fill=mix(BG, (40, 16, 14), ca), edge=mix(BG, RED, ca))
            text_a(im, (360, 428), "No note? Readers assume Rec.709", f_sm,
                   RED, ca, anchor="mm")
    return im


# ==================================================================
# BEAT 3 — Scan Lines, Tiles, and Deep Pixels
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32)
    fx0, fy0, fw, fh = 340, 170, 600, 400

    if t < A[2]:
        text_a(im, (110, 84), "Laid out two ways — first: scan lines", f_big,
               FG, hdr_gate(t))
        dr.rounded_rectangle([fx0, fy0, fx0 + fw, fy0 + fh], 8,
                             outline=EDGE, width=3)
        span = (A[2] - A[1]) if t >= A[1] else 1.0
        u = clamp((t - A[1]) / max(span, 0.1)) if t >= A[1] else 0.0
        rows = 16
        for r in range(rows):
            if r / rows <= u:
                y = fy0 + 14 + r * (fh - 28) / (rows - 1)
                dr.line([fx0 + 14, y, fx0 + fw - 14, y], fill=CYAN, width=5)
        if t >= A[1]:
            text_a(im, (W / 2, 620), "Row after row, top to bottom — the way a frame is read out",
                   f_lab, FG, ease((t - A[1]) / 0.6), anchor="mm")
        return im

    if t < A[3]:
        text_a(im, (110, 84), "Or as tiles — a grid of small rectangles", f_big,
               FG, ease((t - A[2]) / 0.6))
        cols, rows = 5, 4
        cw, chh = fw / cols, fh / rows
        for cx in range(cols):
            for cy in range(rows):
                dr.rounded_rectangle(
                    [fx0 + cx * cw + 3, fy0 + cy * chh + 3,
                     fx0 + (cx + 1) * cw - 3, fy0 + (cy + 1) * chh - 3],
                    5, outline=EDGE, width=2)
        hx, hy = fx0 + 2 * cw, fy0 + 1 * chh
        pulse = 0.7 + 0.3 * math.sin(t * 3.0)
        dr.rounded_rectangle([hx + 3, hy + 3, hx + cw - 3, hy + chh - 3], 5,
                             outline=mix(EDGE, GOLD, pulse), width=4)
        text_a(im, (W / 2, 620), "Jump straight to the one patch the program needs",
               f_lab, FG, ease((t - A[2] - 0.5) / 0.6), anchor="mm")
        return im

    if t < A[4]:
        text_a(im, (110, 84), "A tiled file carries its own smaller copies", f_big,
               FG, ease((t - A[3]) / 0.6))
        sizes = [(372, 248), (240, 160), (150, 100), (90, 60)]
        x = 150
        for i, (w2, h2) in enumerate(sizes):
            y = 420 - h2
            dr.rounded_rectangle([x, y, x + w2, 420], 6,
                                 outline=CYAN if i == 0 else MUT, width=2)
            text_a(im, (x + w2 / 2, 446), f"1/{2 ** i}" if i else "Full",
                   f_sm, MUT, anchor="mm")
            x += w2 + 46
        text_a(im, (W / 2, 560), "The whole mip chain — in the same file",
               f_lab, FG, ease((t - A[3] - 0.6) / 0.6), anchor="mm")
        return im

    if t < A[5]:
        text_a(im, (110, 84), "Since 2013: several complete images in one file",
               f_big, FG, ease((t - A[4]) / 0.6))
        for i, lab in enumerate(("Image 1 — its own channels",
                                 "Image 2 — its own compression",
                                 "Image 3 — in the same file")):
            y = 190 + i * 130
            pa = ease((t - A[4] - i * 0.7) / 0.5)
            panel_box(dr, (290, y, 990, y + 100),
                      fill=mix(BG, PANEL, pa), edge=mix(BG, EDGE, pa))
            text_a(im, (640, y + 50), lab, f_lab, FG, pa, anchor="mm")
        return im

    if t < A[8]:
        text_a(im, (110, 84), "Deep pixels — a list of samples, each at its own depth",
               f_big, FG, ease((t - A[5]) / 0.6))
        # one pixel cell, exploded: samples along a depth axis
        px, py = 240, 300
        dr.rounded_rectangle([px, py, px + 130, py + 130], 10,
                             outline=GOLD, width=3)
        text_a(im, (px + 65, py + 65), "1 px", f_lab, GOLD, anchor="mm")
        ax0, ax1, ay = 470, 1130, 365
        dr.line([ax0, ay, ax1, ay], fill=EDGE, width=3)
        arrow(dr, (ax1 - 30, ay), (ax1, ay), fill=MUT, width=3, head=10)
        text_a(im, (ax1, ay + 34), "Depth", f_sm, MUT, anchor="mm")
        samples = [(0.12, "Smoke", (170, 170, 180)), (0.48, "Actor", GOLD),
                   (0.85, "The set", CYAN)]
        for i, (fx, lab, col) in enumerate(samples):
            if t < A[6] + i * 0.8:
                continue
            sa = ease((t - A[6] - i * 0.8) / 0.5)
            x = ax0 + fx * (ax1 - ax0)
            dr.ellipse([x - 10, ay - 10, x + 10, ay + 10],
                       fill=mix(BG, col, sa))
            text_a(im, (x, ay - 44), lab, f_sm, mix(BG, col, sa), sa,
                   anchor="mm")
            dr.line([px + 130, py + 65, x, ay], fill=mix(BG, MUT, sa * 0.6),
                    width=1)
        if t >= A[7]:
            _band_fit(im, 580,
                      "The layers settle in depth order — no hand-drawn mattes, no fringes",
                      ease((t - A[7]) / 0.6))
        return im

    text_a(im, (W / 2, 320), "A photograph of the scene —", f_big, FG,
           ease((t - A[8]) / 0.6), anchor="mm")
    text_a(im, (W / 2, 378), "or a small database of it", f_big, GOLD,
           ease((t - A[8] - 0.6) / 0.6), anchor="mm")
    return im


# ==================================================================
# BEAT 4 — Squeezed Without Loss, and the Shape That Comes Back
# ==================================================================
def _shelf_bar(im, dr, x, y, w, frac, col, label, note, alpha):
    dr.rectangle([x, y, x + w, y + 40], fill=mix(BG, (26, 26, 34), alpha),
                 outline=mix(BG, EDGE, alpha), width=2)
    dr.rectangle([x, y, x + int(w * frac), y + 40], fill=mix(BG, col, alpha))
    text_a(im, (x, y - 34), label, F(FB, 21), FG, alpha)
    text_a(im, (x + w, y - 34), note, F(FR, 19), MUT, alpha, anchor="rm")


def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32)

    if t < A[9]:
        # ---- The compression shelf, over the scanner plate ----
        pr = _plate("plate-scanner.mp4", tail_from=0.0)
        base = pr.frame(_pingpong(t, 0.5))
        im.paste(base.convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        shade = Image.new("RGBA", (W, H), (0, 0, 0, 88))
        im.alpha_composite(shade, (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        if t < A[1]:
            text_a(im, (110, 84), "Files this rich would be unusable if huge",
                   f_big, FG, hdr_gate(t))
            return im
        text_a(im, (110, 84), "The format squeezes — carefully", f_big, FG,
               ease((t - A[1]) / 0.6))
        text_a(im, (110, 150), "Lossless — every number comes back exact",
               f_lab, CYAN, ease((t - A[1]) / 0.6))
        bx, bw = 110, 700
        if t >= A[2]:
            pa = ease((t - A[2]) / 0.6)
            # Piz: uncertainty band 35-55%
            dr.rectangle([bx, 246, bx + bw, 286], fill=(26, 26, 34),
                         outline=EDGE, width=2)
            dr.rectangle([bx, 246, bx + int(bw * 0.55), 286],
                         fill=mix(BG, (40, 90, 60), pa))
            dr.rectangle([bx + int(bw * 0.35), 246, bx + int(bw * 0.55), 286],
                         fill=mix(BG, GREEN, pa))
            text_a(im, (bx, 212), "Piz — wavelet", F(FB, 21), FG, pa)
            text_a(im, (bx + bw, 212), "35–55% of raw size, on grainy scans",
                   F(FR, 19), MUT, pa, anchor="rm")
        if t >= A[3]:
            za = ease((t - A[3]) / 0.6)
            _shelf_bar(im, dr, bx, 356, bw, 0.5, (40, 90, 60), "Zip",
                       "16 scan lines at a time", za)
            _shelf_bar(im, dr, bx, 462, bw, 0.72, (40, 90, 60),
                       "Run-length", "Serves flat artwork", za)
        if t >= A[4]:
            text_a(im, (110, 556), "Lossy — smaller, and honest about its trade",
                   f_lab, GOLD, ease((t - A[4]) / 0.6))
        if t >= A[5]:
            ba = ease((t - A[5]) / 0.6)
            _shelf_bar(im, dr, 870, 246, 300, 0.44, (120, 90, 20), "B44",
                       "Fixed 44%", ba)
        if t >= A[6]:
            pa = ease((t - A[6]) / 0.6)
            _shelf_bar(im, dr, 870, 356, 300, 0.75, (120, 90, 20), "PXR24",
                       "32-bit → 24-bit", pa)
        if t >= A[7]:
            da = ease((t - A[7]) / 0.6)
            text_a(im, (870, 428), "DWA", F(FB, 21), FG, da)
            cx, cy, r = 1010, 500, 34
            dr.arc([cx - r, cy - r, cx + r, cy + r], 180, 400,
                   fill=mix(BG, GOLD, da), width=4)
            ang = math.radians(300)
            dr.line([cx, cy, cx + r * 0.8 * math.cos(ang),
                     cy + r * 0.8 * math.sin(ang)], fill=mix(BG, GOLD, da),
                    width=4)
            text_a(im, (1070, 500), "A quality dial", F(FR, 19), MUT, da,
                   anchor="lm")
        if t >= A[8]:
            w_aces = word_start(4, 8, 6)   # "ACES"
            if t >= w_aces:
                _chip(im, dr, (856, 96, 1170, 184), "ACES",
                      "The container is this format",
                      ease((t - w_aces) / 0.6))
        return im

    # ---- The Radiance shape: the look back at RGBM, then BC6H ----
    text_a(im, (110, 84), "The instinct is older than all of it", f_big, FG,
           ease((t - A[9]) / 0.6))
    tiles = [("R", (200, 60, 50)), ("G", (60, 170, 80)),
             ("B", (70, 110, 220)), ("E", (120, 90, 30))]
    shrink = clamp((t - A[12]) / 1.2) if t >= A[12] else 0.0
    if t >= A[15]:
        # "This format never has to smuggle": the tiles grow back to
        # full size — OpenEXR stores the range natively.
        shrink *= 1.0 - clamp((t - A[15]) / 1.2)
    twd = int(180 - 120 * shrink)
    tht = int(180 - 120 * shrink)
    tx = int(190 + (640 - 190 - 2 * twd) * shrink)
    ty = int(230 + (300 - 230) * shrink)
    gap = int(36 - 24 * shrink)
    for i, (lab, col) in enumerate(tiles):
        x = tx + i * (twd + gap)
        edge = EDGE
        if lab == "E" and t >= A[10] and t < A[11]:
            edge = mix(EDGE, GOLD, 0.5 + 0.5 * math.sin((t - A[10]) * 4.0))
        dr.rounded_rectangle([x, ty, x + twd, ty + tht], 10, fill=col,
                             outline=edge, width=3)
        if shrink < 0.5:
            text_a(im, (x + twd / 2, ty + tht / 2), lab, F(FB, 44), FG,
                   1.0 - shrink, anchor="mm")
    if t < A[11]:
        text_a(im, (W / 2, 480), "Radiance — three color channels, one shared exponent",
               f_lab, FG, ease((t - A[10] - 0.5) / 0.6), anchor="mm")
    if t >= A[11] and t < A[12]:
        text_a(im, (W / 2, 580), "Remember that shape.",
               f_big, GOLD, ease((t - A[11]) / 0.7), anchor="mm")
    if t >= A[12] and t < A[13]:
        text_a(im, (W / 2, 580), "It came back — shrunk into a GPU texture",
               f_lab, FG, ease((t - A[12] - 0.8) / 0.6), anchor="mm")
    if t >= A[13] and t < A[14]:
        _paste_band(im, ease((t - A[13]) / 0.6))
        _band_fit(im, 592,
                  "Where all the hardware gives you is an ordinary 8-bit texture and an alpha channel —",
                  ease((t - A[13]) / 0.6))
        _band_fit(im, 636, "You smuggle the range through instead",
                  ease((t - A[13] - 0.5) / 0.6))
    if t >= A[14] and t < A[15]:
        text_a(im, (W / 2, 580), "That was RGBM.",
               f_big, GOLD, ease((t - A[14]) / 0.7), anchor="mm")
    if t >= A[15] and t < A[16]:
        text_a(im, (W / 2, 580), "This format never has to smuggle.",
               f_lab, FG, ease((t - A[15]) / 0.6), anchor="mm")
    if t >= A[16]:
        _paste_band(im, ease((t - A[16]) / 0.6))
        _band_fit(im, 588,
                  "The section's last word belongs to the range the hardware compresses itself —",
                  ease((t - A[16]) / 0.6))
        text_a(im, (W / 2, 638), "And that is where BC6H comes in", f_big,
               GOLD, ease((t - A[16] - 0.5) / 0.7), anchor="mm")
    return im



if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
