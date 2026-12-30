"""Animated clips for the Shutter Speed episode — What is Shutter Speed?
(1280x720). Split rework, Dec 28, 2026: parent of the Rolling Shutter
split (beats 1, 2 and old 4, trimmed and re-recorded). CINEMATIC REDO
(owner redirect, Dec 28, 2026): the opening, Beat 2's mechanics and
Beat 3's (old Beat 4) sync passage are built the Ep1 way — photographic
plates as the base register (the turning propeller, the aperture
blades, the flashing still life), with the curtain slit, leaf iris,
readout sweep and flash pulse COMPOSITED into the plate and graded to
match: a travelling band of light over the propeller plate, an iris
matte over the photographic blades, a flash pulse through the slit
over the flash plate. No bare software renders. Drawn diagrams survive
only where genuinely diagrammatic (the reciprocity graph). Text
follows doc-review/text-fix-patterns-2026-12-27.md (header-pill
gating, caption end-gates, one owner per baseline)."""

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
TAIL_PAD = {1: 0.51, 2: 0.21, 3: 0.00}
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
               _fit_font(FB, 30, title, max_w), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")



# ==================================================================
# Cinematic plate composites (owner redirect, Dec 28, 2026 — the
# Ep1 way): photographic plates are the base register; the shutter
# mechanics are composited INTO the plate as graded light/shadow
# treatments. The curtain is a travelling band of light (bright,
# warm, feathered) between two shadowed curtain fields; the leaf is
# an iris matte over the photographic aperture blades; the readout
# is a cool grade behind a glowing read line. Nothing here is a
# naked synthetic render.
# ==================================================================
def _rows_smooth(lo, hi, feather=16.0):
    """Per-row exposure weight: 1 inside [lo, hi], 0 outside, with a
    smoothstep feather of `feather` px at both edges."""
    y = np.arange(H, dtype=np.float32)
    w_in = np.clip((y - (lo - feather)) / (2 * feather), 0.0, 1.0)
    w_out = np.clip(((hi + feather) - y) / (2 * feather), 0.0, 1.0)
    w = np.minimum(w_in, w_out)
    return w * w * (3 - 2 * w)


def _curtain_grade(arr, lo, hi, flash=0.0):
    """Composite the focal-plane curtain treatment into a plate
    frame (float RGB array): rows inside the exposed band keep the
    plate, slightly lifted and warmed; rows under a curtain fall to
    a deep blue-grey shadow; the slit edges carry a warm glow; a
    flash pulse (0..1) fires through the band."""
    w = _rows_smooth(lo, hi)[:, None, None]
    shadow = arr * np.array([0.38, 0.40, 0.46], dtype=np.float32) \
        + np.array([3.0, 4.0, 7.0], dtype=np.float32)
    lit = arr * np.array([1.13, 1.07, 0.97], dtype=np.float32) + 7.0
    out = shadow + (lit - shadow) * w
    # warm glow hugging the two slit edges
    y = np.arange(H, dtype=np.float32)
    for e in (lo, hi):
        if -30.0 <= e <= H + 30.0:
            g = np.exp(-((y - e) / 9.0) ** 2).astype(np.float32)
            out += g[:, None, None] * np.array([34.0, 20.0, 5.0],
                                               dtype=np.float32)
    if flash > 0:
        # multiplicative-dominant pulse: it lifts the plate's own
        # texture (never a flat block, even on the plate's dark
        # phase), tinted warm like flash light
        out = out + w * flash * (arr * np.array([1.35, 1.24, 0.99],
                                                dtype=np.float32)
                                 + np.array([30.0, 27.0, 21.0],
                                            dtype=np.float32))
        out = out * (1.0 + 0.10 * flash) + 8.0 * flash
    return out


def shutter_rig(t, mode="slow", flash=0.0, plate="plate-propeller.mp4"):
    """The focal-plane shutter composited over a photographic plate
    (default: the turning propeller at dusk). mode 'slow': the first
    curtain opens the whole frame, it sits open, the second curtain
    closes it; 'fast'/'sync': a travelling slit — every point still
    gets the dialed time; flash 0..1 fires a pulse through the slit.
    Returns an RGBA frame."""
    pr = _plate(plate, tail_from=0.0)
    arr = np.asarray(pr.frame(_pingpong(t, 0.45)).convert("RGB")) \
        .astype(np.float32)
    if mode == "slow":
        u = (t % 3.4) / 3.4
        if u < 0.36:
            lo, hi = 0.0, H * ease(u / 0.36)
        elif u < 0.62:
            lo, hi = 0.0, float(H)
        else:
            lo, hi = H * ease((u - 0.62) / 0.38), float(H)
    else:  # fast / sync: slit sweeps down, wraps
        u = (t % 2.3) / 2.3
        slit = 195.0
        lo = -slit - 30.0 + (H + 2 * slit + 60.0) * u
        hi = lo + slit
    out = _curtain_grade(arr, lo, hi, flash)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8),
                           "RGB").convert("RGBA")


def leaf_rig(t):
    """Leaf shutter composited over the photographic aperture-blade
    plate: a feathered iris matte opens and closes over the blades —
    outside the iris the plate falls into blade shadow, the rim
    carries a warm edge of light. The whole frame is exposed at one
    instant, so there is no travelling band."""
    pr = _plate("plate-aperture.mp4", tail_from=0.0)
    arr = np.asarray(pr.frame(_pingpong(t, 0.45)).convert("RGB")) \
        .astype(np.float32)
    u = (t % 3.2) / 3.2
    open_u = ease(min(1.0, u * 3)) if u < 0.5 else ease(min(1.0, (1 - u) * 3))
    r = 105.0 + 265.0 * open_u
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - W / 2) ** 2 + (yy - (H / 2 - 6)) ** 2)
    w = np.clip((r + 55.0 - d) / 110.0, 0.0, 1.0)
    w = (w * w * (3 - 2 * w))[..., None]
    shadow = arr * np.array([0.30, 0.31, 0.36], dtype=np.float32)
    out = shadow + (arr * 1.05 - shadow) * w
    rim = np.exp(-((d - r) / 7.0) ** 2).astype(np.float32)
    out += rim[..., None] * np.array([26.0, 17.0, 4.0], dtype=np.float32)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8),
                           "RGB").convert("RGBA")


def readout_rig(t):
    """Electronic shutter composited over the propeller plate: rows
    already read carry a cool cyan grade, rows still waiting stay in
    shadow, and the read line itself glows as it sweeps — read out
    line by line, in the photographic scene."""
    pr = _plate("plate-propeller.mp4", tail_from=0.0)
    arr = np.asarray(pr.frame(_pingpong(t, 0.45)).convert("RGB")) \
        .astype(np.float32)
    sweep = ((t % 3.0) / 3.0) * (H + 90.0) - 45.0
    y = np.arange(H, dtype=np.float32)
    read = np.clip((sweep - y) / 26.0, 0.0, 1.0)
    read = (read * read * (3 - 2 * read))[:, None, None]
    cool = arr * np.array([0.90, 1.03, 1.14], dtype=np.float32)
    wait = arr * np.array([0.52, 0.55, 0.62], dtype=np.float32)
    out = wait + (cool - wait) * read
    g = np.exp(-((y - sweep) / 8.0) ** 2).astype(np.float32)
    out += g[:, None, None] * np.array([16.0, 52.0, 68.0],
                                       dtype=np.float32)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8),
                           "RGB").convert("RGBA")


# ==================================================================
# BEAT 1 — A Number That Is a Length of Time
# ==================================================================
def beat1(t):
    A = anchors(1)
    if t < A[6]:
        im = shutter_rig(t, "slow" if t < A[3] else "fast")
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "A shutter speed is a length of time", F(FB, 32), FG,
               hdr_gate(t))
    else:
        im = Image.new("RGBA", (W, H), BG + (255,))
        pr = _plate("plate-trails.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "A shutter speed is a length of time", F(FB, 32), FG,
               hdr_gate(t))
        panel_box(dr, (150, 250, 1130, 480))
        rows = [("1 s", "2 s", "4 s", "8 s"),
                ("1/125", "1/250", "1/500", "1/1000")]
        for ri, row in enumerate(rows):
            for ci, lab in enumerate(row):
                x = 240 + ci * 210
                y = 300 + ri * 100
                dr.rounded_rectangle([x, y, x + 170, y + 62], 10,
                                     outline=EDGE, width=2)
                text_a(im, (x + 85, y + 31), lab, F(FB, 30), FG,
                       ease((t - A[6]) / 0.6), anchor="mm")
        text_a(im, (W / 2, 528), "Every step doubles or halves the time — one stop per step",
               F(FB, 28), GOLD, ease((t - A[6] - 0.3) / 0.6), anchor="mm")
    w = word_start(1, 5, 19)
    if t >= w:
        _chip(im, dr, (740, 110, 1210, 198), "1/125",
              "A display reading 125 means a 125th of a second",
              ease((t - w) / 0.6))
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "The marked 1/125 is really 1/128 — but the doubling is exact",
                  ease((t - A[7]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — Curtains, Leaves, and Lines of Pixels (plate composites)
# ==================================================================
def beat2(t):
    A = anchors(2)
    if t >= A[9]:
        im = readout_rig(t)
        dr = ImageDraw.Draw(im)
        text_a(im, (W / 2, 620), "The electronic shutter — read out line by line",
               F(FR, 30), FG, 1.0, anchor="mm")
    elif t >= A[6]:
        im = leaf_rig(t)
        dr = ImageDraw.Draw(im)
        text_a(im, (W / 2, 620), "The leaf shutter — the whole frame at one instant",
               F(FR, 30), FG, 1.0, anchor="mm")
    elif t >= A[4]:
        im = shutter_rig(t, "fast")
        dr = ImageDraw.Draw(im)
        text_a(im, (W / 2, 620), "Fast: a slit travels — every point still gets the dialed time",
               F(FR, 30), FG, 1.0, anchor="mm")
    else:
        im = shutter_rig(t, "slow")
        dr = ImageDraw.Draw(im)
        text_a(im, (W / 2, 620), "Slow: the frame sits fully open between the curtains",
               F(FR, 30), FG, 1.0, anchor="mm")
    w = word_start(2, 1, 4)
    if t >= w and t < A[6]:
        _chip(im, dr, (60, 96, 470, 184), "Focal-plane shutter",
              "Two curtains in front of the sensor", ease((t - w) / 0.6))
    w = word_start(2, 6, 1)
    if t >= w and t < A[9]:
        _chip(im, dr, (60, 96, 470, 184), "Leaf shutter",
              "Blades in the lens — the whole frame at one instant",
              ease((t - w) / 0.6))
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 660, "Most stop near 1/500 — the blades must open and close inside the time they measure",
                  ease((t - A[7]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — Sync Speed, and the Law That Fails at the Edges
# (old Beat 4; the flash pulse fires through the slit over the plate)
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    if t >= A[6]:
        dr = ImageDraw.Draw(im)
        x0, x1, y0, y1 = 300, 980, 190, 520
        dr.line([x0, y1, x1, y1], fill=FG, width=3)
        dr.line([x0, y1, x0, y0], fill=FG, width=3)
        dr.line([x0 + 30, y1 - 30, x1 - 30, y0 + 90], fill=MUT + (255,), width=3)
        pts = []
        for i in range(81):
            u = i / 80
            x = x0 + 30 + u * (x1 - x0 - 60)
            base = (y1 - 30) - u * (y1 - y0 - 120)
            bend = 60 * max(0.0, u - 0.62) ** 1.5 * 2.6
            pts.append((x, base + bend))
        dr.line(pts, fill=GOLD + (255,), width=5)
        text_a(im, (W / 2, 116), "Brightness × time — the product is all",
               F(FB, 34), FG, ease((t - A[6]) / 0.6), anchor="mm")
        text_a(im, (W / 2, 586), "On film, at the extremes, the law fails",
               F(FR, 30), FG, ease((t - A[6] - 0.3) / 0.6), anchor="mm")
        text_a(im, (x1 - 40, y1 + 22), "Time →", F(FR, 24), MUT, 1.0, anchor="mm")
    elif t >= A[4]:
        # high-speed sync: the same rig, flash pulsing through the slit
        ph = (t - A[4]) % 0.55
        flash = max(0.0, 1.0 - ph / 0.16) if ph < 0.16 else 0.0
        im = shutter_rig(t, "sync", flash=flash, plate="plate-flash.mp4")
        dr = ImageDraw.Draw(im)
        text_a(im, (W / 2, 606), "Faster than sync: the flash pulses to paint through the slit",
               F(FR, 30), FG, 1.0, anchor="mm")
    else:
        pr = _plate("plate-flash.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "The first edge that bites back is flash",
               F(FB, 32), FG, hdr_gate(t))
    if t >= A[2] and t < A[4]:
        _paste_band(im, ease((t - A[2]) / 0.6))
        _band_fit(im, 610, "Sync speed ≈ 1/200–1/250 — the fastest setting at which the frame is fully open",
                  ease((t - A[2]) / 0.6))
    if t >= A[4] and t < A[6]:
        _paste_band(im, ease((t - A[4]) / 0.6))
        _band_fit(im, 660, "Unless the flash pulses to paint through the slit — at a steep cost in power",
                  ease((t - A[4]) / 0.6))
    w = word_start(3, 9, 0)
    if t >= w:
        _chip(im, dr, (60, 200, 500, 288), "Reciprocity failure",
              "Schwarzschild, 1899 — film makers print correction tables",
              ease((t - w) / 0.6))
    if t >= A[12]:
        text_a(im, (W / 2, 656), "It is the one that decides what time does to a picture.",
               F(FB, 32), GOLD, ease((t - A[12]) / 0.6), anchor="mm")
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    print("CLIPS DONE")
