"""Animated clips for the merged episode \u2014 What is Refraction:
Dispersion and Critical Angle? (1280x720).

Created Dec 27, 2026 (REFRACTION MERGE PASS, owner ruling, Color
chat) by combining the Dispersion episode (former Ep34) as beat 1
and the Critical Angle episode (former Ep35, slug
total-internal-reflection) as beat 2. Each beat renders at FULL
segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.
Beat 1 is the Dispersion folder's make_clips.py beat1 verbatim
(prism plate opening, index-vs-wavelength curve, prism fan, the
3D lens defect and crown+flint doublet, and the programmatic
prism finale); beat 2 is the Critical Angle folder's beat1
verbatim, re-based anchors(1)\u2192anchors(2) and
word_start(1,\u2026)\u2192word_start(2,\u2026) (trapped-light plate opening,
glass-block diagram, fiber plate, diamond scene). Cinematic
plates carry the scene beats per the owner's Dec 14, 2026
cinematic-first ruling; programmatic overlays carry the
information. PIL + numpy + stdlib only (the Mac build must run
this). Plates are read through the PlateReader below and
ping-ponged so there is no loop join.
"""
import json, math, os, subprocess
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
def _font(name):
    """Bundled copy first (identical bytes on the VM and the
    Mac, so text renders the same on both), then the system
    DejaVu location."""
    for cand in (os.path.join(HERE, "fonts", name),
                 f"/usr/share/fonts/truetype/dejavu/{name}"):
        if os.path.exists(cand):
            return cand
    return f"/usr/share/fonts/truetype/dejavu/{name}"


FB = _font("DejaVuSans-Bold.ttf")
FR = _font("DejaVuSans.ttf")
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.40}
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


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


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



# ------------------------------------------------------------------
# FINALE (t >= A[7]) — the closing two sentences as an animated
# sequence (owner ruling, Dec 26, 2026: the inherited slide was
# text only — "Build a cool animation sequence"). A white beam
# crosses the darkness to a glass prism while the lead-in lands;
# on "white light was never one thing" it reaches the glass,
# enters and bends, still white; on "every color traveling
# together" the colors separate inside the glass into a tight
# bundle; on "a bend" the bundle arrives at the second face;
# on "sort them" it fans out — red least, violet most — into
# the full spectrum and the colors travel apart. Geometry is
# the episode's own physics (sentences 3-4): deviation toward
# the base, violet bending hardest at both faces.
# ------------------------------------------------------------------
_PRISM = ((706, 176), (516, 544), (896, 544))   # apex, base L, base R
_E1 = (638.0, 308.0)          # beam entry point on the left face
_E2W = (800.0, 357.0)         # white-light exit point, right face
_E2R = (794.0, 347.0)         # red exit (bends least)
_E2V = (806.0, 369.0)         # violet exit (bends most)
_BEAM_Y = 308.0
_NRAYS = 25


def _wave_rgb(wl):
    """Visible wavelength (nm) -> (r, g, b) in 0..1 (standard
    piecewise approximation with edge falloff)."""
    if wl < 440:
        r, g, b = (440 - wl) / 60.0, 0.0, 1.0
    elif wl < 490:
        r, g, b = 0.0, (wl - 440) / 50.0, 1.0
    elif wl < 510:
        r, g, b = 0.0, 1.0, (510 - wl) / 20.0
    elif wl < 580:
        r, g, b = (wl - 510) / 70.0, 1.0, 0.0
    elif wl < 645:
        r, g, b = 1.0, (645 - wl) / 65.0, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    if wl < 420:
        a = 0.32 + 0.68 * (wl - 380) / 40.0
    elif wl > 660:
        a = 0.32 + 0.68 * (700 - wl) / 40.0
    else:
        a = 1.0
    return (r * a) ** 0.85, (g * a) ** 0.85, (b * a) ** 0.85


def _ray_col(f, scale):
    r, g, b = _wave_rgb(685.0 - 300.0 * f)
    return (int(255 * scale * r), int(255 * scale * g),
            int(255 * scale * b))


def _quad(dr, p0, p1, w0, w1, col):
    """Tapered beam segment with round caps, drawn on the light
    layer (glow comes from the blur at composite time)."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L
    dr.polygon([(p0[0] + nx * w0, p0[1] + ny * w0),
                (p1[0] + nx * w1, p1[1] + ny * w1),
                (p1[0] - nx * w1, p1[1] - ny * w1),
                (p0[0] - nx * w0, p0[1] - ny * w0)], fill=col)
    for (px, py), wd in ((p0, w0), (p1, w1)):
        dr.ellipse([px - wd, py - wd, px + wd, py + wd], fill=col)


def _spark(dr, p, radius, col, strength=1.0):
    for rr, s in ((1.0, 0.10), (0.62, 0.28), (0.34, 0.62), (0.16, 1.0)):
        c = tuple(int(v * s * strength) for v in col)
        r = radius * rr
        dr.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)


_PRISM_OVERLAY = None


def _prism_overlay():
    """The glass prism as an RGBA overlay: soft backdrop glow, a
    vertical-gradient body, a lit entry face, bright edges.
    Built once; the caller fades it in."""
    global _PRISM_OVERLAY
    if _PRISM_OVERLAY is not None:
        return _PRISM_OVERLAY
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(glow)
    cx, cy = 706, 360
    for r, a in ((430, 10), (320, 16), (220, 26), (140, 40)):
        gd.ellipse([cx - r, cy - r * 0.78, cx + r, cy + r * 0.78],
                   fill=a)
    gd.ellipse([510, 546, 902, 578], fill=16)   # floor sheen at base
    glow = glow.filter(ImageFilter.GaussianBlur(60))
    tint = Image.new("RGBA", (W, H), (120, 150, 180, 255))
    tint.putalpha(glow)
    ov.alpha_composite(tint)
    top = np.array((36, 48, 60), dtype=np.float32)
    bot = np.array((13, 17, 23), dtype=np.float32)
    # vertical gradient with a smooth left-to-right falloff (the
    # light comes from the left): continuous glass shading, no
    # face seam
    side = 1.0 - 0.42 * np.linspace(0.0, 1.0, W,
                                    dtype=np.float32)[None, :]
    grad = np.zeros((H, W, 3), dtype=np.float32)
    for y in range(H):
        u = clamp((y - 150) / 420.0)
        grad[y, :, :] = (top + (bot - top) * u)[None, :] * side.T
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(list(_PRISM), fill=235)
    body = Image.fromarray(
        np.clip(grad, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    body.putalpha(mask)
    ov.alpha_composite(body)
    # decorations on their own layer, composited properly —
    # ImageDraw writes replace alpha, so drawing translucent
    # shapes straight onto the overlay would punch dark holes
    # in the body wherever their alpha is low
    dec = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(dec)
    pa, pb, pc = _PRISM
    # a faint sheen band running down the entry side, and an
    # inset bevel line just inside the edges
    dr.polygon([(664, 226), (700, 226), (572, 544), (536, 544)],
               fill=(190, 215, 235, 13))
    dr.line([(706, 198), (540, 534)], fill=(200, 225, 245, 34),
            width=2)
    dr.line([(706, 198), (872, 534)], fill=(200, 225, 245, 20),
            width=2)
    dr.line([pa, pb], fill=(215, 235, 250, 235), width=3)
    dr.line([pa, pc], fill=(200, 225, 245, 200), width=3)
    dr.line([pb, pc], fill=(210, 230, 245, 190), width=3)
    ov.alpha_composite(dec)
    _PRISM_OVERLAY = ov
    return ov


def _finale(t, A):
    w_white = word_start(1, 7, 12)    # "white" (…was never one thing)
    w_bend = word_start(1, 8, 9)      # "bend"
    w_sort = word_start(1, 8, 11)     # "sort"
    im = Image.new("RGBA", (W, H), BG + (255,))
    pa = ease((t - A[7]) / 1.3)
    ov = _prism_overlay()
    if pa < 0.999:
        ov = ov.copy()
        ov.putalpha(ov.split()[3].point(lambda v: int(v * pa)))
    im.alpha_composite(ov)
    # ---- light layer, composited additively (glow + core) ----
    layer = Image.new("RGB", (W, H), (0, 0, 0))
    ld = ImageDraw.Draw(layer)
    white = (255, 250, 238)
    if t < w_white:
        # the beam crosses the darkness and reaches the glass on
        # the word "white"
        u = ease_out((t - A[7]) / (w_white - A[7]))
        hx = -40.0 + (_E1[0] + 40.0) * u
        _quad(ld, (-40.0, _BEAM_Y), (hx, _BEAM_Y), 5.5, 5.5,
              tuple(int(c * (0.55 + 0.45 * u)) for c in white))
        _spark(ld, (hx, _BEAM_Y), 11, white, 0.30 + 0.30 * u)
    else:
        _quad(ld, (-40.0, _BEAM_Y), _E1, 5.5, 5.0, white)
        s = clamp(1.0 - (t - w_white) / 0.55)
        if s > 0:
            _spark(ld, _E1, 20, white, s)     # entry flash
        if t < A[8]:
            # inside the glass, still white, bending to the base
            u = ease((t - w_white) / (A[8] - w_white))
            p = (_E1[0] + (_E2W[0] - _E1[0]) * u,
                 _E1[1] + (_E2W[1] - _E1[1]) * u)
            _quad(ld, _E1, p, 5.0, 4.2, white)
            _spark(ld, p, 11, white, 0.55)
        else:
            # inside the glass the colors peel apart: each ray's
            # exit point drifts from the white exit to its own,
            # the bundle traveling together until the bend, then
            # fanning out and sorting. The shared stretch inside
            # is drawn once as a white stem; the rays' colored
            # tails are accumulated additively in a small crop
            # (the light layer itself is painter's-order, which
            # would leave whichever ray drew last sitting on top
            # of the bundle instead of the colors blending).
            sep = ease((t - A[8]) / (w_sort - A[8]))
            if t < w_bend:
                spread, reach = 0.0, 0.0
            elif t < w_sort:
                # continuous press (Dec 27 fix): the old code snapped
                # spread/reach to their full values in a single frame
                # at w_bend -- a one-frame pop -- then froze them
                # until w_sort.  Ramp them smoothly across the whole
                # bend->sort window instead; same design values.
                ub = ease((t - w_bend) / (w_sort - w_bend))
                spread, reach = 0.18 * ub, 30.0 * ub
            else:
                u5 = ease_out((t - w_sort) / 0.85)
                spread = 0.18 + 0.82 * u5
                reach = 30.0 + 730.0 * u5
            rays = []
            for i in range(_NRAYS):
                f = i / (_NRAYS - 1)
                tgt = (_E2R[0] + (_E2V[0] - _E2R[0]) * f,
                       _E2R[1] + (_E2V[1] - _E2R[1]) * f)
                e2 = (_E2W[0] + (tgt[0] - _E2W[0]) * sep,
                      _E2W[1] + (tgt[1] - _E2W[1]) * sep)
                mid = (_E1[0] + (e2[0] - _E1[0]) * 0.45,
                       _E1[1] + (e2[1] - _E1[1]) * 0.45)
                rays.append((f, mid, e2))
            BX0, BY0, BX1, BY1 = 680, 260, 860, 410
            acc = np.zeros((BY1 - BY0, BX1 - BX0, 3),
                           dtype=np.float32)
            for f, mid, e2 in rays:
                tmp = Image.new("RGB", (BX1 - BX0, BY1 - BY0),
                                (0, 0, 0))
                _quad(ImageDraw.Draw(tmp),
                      (mid[0] - BX0, mid[1] - BY0),
                      (e2[0] - BX0, e2[1] - BY0), 3.2, 2.8,
                      _ray_col(f, 0.5))
                acc += np.asarray(tmp).astype(np.float32)
            layer.paste(Image.fromarray(
                np.clip(acc, 0, 255).astype(np.uint8), "RGB"),
                (BX0, BY0))
            midw = (_E1[0] + (_E2W[0] - _E1[0]) * 0.45,
                    _E1[1] + (_E2W[1] - _E1[1]) * 0.45)
            _quad(ld, _E1, midw, 5.0, 4.4,
                  tuple(int(c * (1.0 - 0.45 * sep)) for c in white))
            if w_bend <= t < w_sort:
                _spark(ld, _E2W, 17, (255, 240, 220),
                       0.75 * (t - w_bend) / (w_sort - w_bend))
            for f, mid, e2 in rays:
                col = _ray_col(f, 0.5)
                if reach > 0:
                    th = math.radians(22.0) + (
                        math.radians(16.5 + 11.0 * f)
                        - math.radians(22.0)) * spread
                    end = (e2[0] + reach * math.cos(th),
                           e2[1] + reach * math.sin(th))
                    _quad(ld, e2, end, 2.8, 2.0, col)
                    # the fan's soft smear on the floor: shorter
                    # and fainter than the fan itself
                    rch = reach * 0.45
                    rend = (e2[0] + rch * math.cos(th),
                            e2[1] + rch * math.sin(th))
                    rcol = tuple(int(c * 0.10) for c in col)
                    _quad(ld, (e2[0], 1088 - e2[1]),
                          (rend[0], 1088 - rend[1]), 3.4, 2.6, rcol)
    glow = layer.filter(ImageFilter.GaussianBlur(13))
    base = np.asarray(im.convert("RGB")).astype(np.float32)
    out = base + np.asarray(glow).astype(np.float32) * 0.95 \
        + np.asarray(layer).astype(np.float32) * 0.85
    im = Image.fromarray(
        np.clip(out, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    # prism edges back on top, so the glass reads in front of
    # the light passing through it
    dr = ImageDraw.Draw(im)
    dr.line([_PRISM[0], _PRISM[1]], fill=(215, 235, 250), width=3)
    dr.line([_PRISM[0], _PRISM[2]], fill=(200, 225, 245), width=3)
    dr.line([_PRISM[1], _PRISM[2]], fill=(210, 230, 245), width=2)
    if t >= w_white:
        text_a(im, (W / 2, 102), "White light was never one thing",
               F(FB, 32), GOLD, ease((t - w_white) / 0.7), anchor="mm")
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.7))
        _band_fit(im, 612,
                  "It was every color traveling together, waiting "
                  "for a bend to sort them",
                  ease((t - A[8]) / 0.7))
    return im


# ==================================================================
# BEAT 1 — Dispersion: One Glass, Many Indices
# ==================================================================
# ================= genuine-3D lens / doublet (Dec 27) =================
# Ray-traced glass bodies + exact vector-Snell ray bundles.  BK7 and
# SF10 Sellmeier coefficients; the drawn dispersion is the episode's
# sanctioned exaggeration K_DISP = 10 about the d line (the same
# proportion the old wireframe drew); true (K = 1) spreads are
# measured and reported, never drawn.
_LX_RW, _LX_RH = 640, 360
_LX_KDISP = 10.0
_LX_BK7 = ((1.03961212, 0.231792344, 1.01046945),
           (0.00600069867, 0.0200179144, 103.560653))
_LX_SF10 = ((1.61625977, 0.259229334, 1.07762317),
            (0.0127534559, 0.0581983954, 116.607680))
_LX_WLS = [415.0, 440.0, 465.0, 486.1, 512.0, 538.0, 564.0, 587.6,
           610.0, 633.0, 656.3, 678.0]
_LX_INSET_WLS = [405.0, 425.0, 445.0, 465.0, 486.1, 505.0, 525.0,
                 545.0, 564.0, 587.6, 605.0, 625.0, 645.0, 656.3,
                 670.0, 685.0]


def _lx_sellmeier(wl_um, coef):
    B, C = coef
    l2 = wl_um * wl_um
    return math.sqrt(1.0 + sum(b * l2 / (l2 - c)
                               for b, c in zip(B, C)))


def _lx_n(wl_nm, coef):
    nd = _lx_sellmeier(0.5876, coef)
    return nd + _LX_KDISP * (_lx_sellmeier(wl_nm / 1000.0, coef) - nd)


class _LxCam:
    def __init__(self, pos, look, fov_deg):
        self.pos = np.asarray(pos, float)
        fwd = np.asarray(look, float) - self.pos
        fwd /= np.linalg.norm(fwd)
        right = np.cross(fwd, [0, 1, 0]); right /= np.linalg.norm(right)
        up = np.cross(right, fwd)
        self.fwd, self.right, self.up = fwd, right, up
        self.th = math.tan(math.radians(fov_deg) / 2)

    def rays(self, w, h):
        xs = (np.linspace(-1, 1, w) * self.th * (w / h))[None, :]
        ys = (-np.linspace(-1, 1, h) * self.th)[:, None]
        d = (self.fwd[None, None, :]
             + xs[..., None] * self.right[None, None, :]
             + ys[..., None] * self.up[None, None, :])
        return d / np.linalg.norm(d, axis=-1, keepdims=True)

    def project(self, p):
        v = np.asarray(p, float) - self.pos
        z = float(v @ self.fwd)
        if z <= 1e-6:
            return None
        s = (W / 2) / (self.th * (_LX_RW / _LX_RH))
        return (W / 2 + (v @ self.right) / z * s,
                H / 2 - (v @ self.up) / z * s, z)


_LX_KEY = np.array([-0.45, 0.62, 0.64]); _LX_KEY /= np.linalg.norm(_LX_KEY)
_LX_FILL = np.array([0.55, 0.25, 0.80]); _LX_FILL /= np.linalg.norm(_LX_FILL)
_LX_BACK = np.array([-0.30, 0.42, -0.86]); _LX_BACK /= np.linalg.norm(_LX_BACK)


def _lx_bg_env(D):
    t = np.clip(D[..., 1] * 0.5 + 0.5, 0, 1)[..., None]
    base = np.array([0.006, 0.008, 0.014]) * (1 - t) \
        + np.array([0.030, 0.036, 0.050]) * t
    key = np.power(np.clip(np.sum(D * _LX_KEY, axis=-1), 0, None),
                   24.0)[..., None] * np.array([0.55, 0.53, 0.48])
    fill = np.power(np.clip(np.sum(D * _LX_FILL, axis=-1), 0, None),
                    8.0)[..., None] * np.array([0.05, 0.06, 0.09])
    back = np.power(np.clip(np.sum(D * _LX_BACK, axis=-1), 0, None),
                    3.0)[..., None] * np.array([0.10, 0.13, 0.20])
    return base + key + fill + back


def _lx_bg_plane(P, D):
    t_hit = (-3.2 - P[..., 2]) / np.where(np.abs(D[..., 2]) < 1e-9,
                                          1e-9, D[..., 2])
    ok = (t_hit > 0) & (D[..., 2] < -1e-6)
    X = P + D * np.where(ok, t_hit, 0.0)[..., None]
    base = _lx_bg_env(np.broadcast_to(np.array([0.0, 0.0, 1.0]),
                                      D.shape))
    r2 = (X[..., 0] - 0.4) ** 2 + (X[..., 1] - 0.3) ** 2
    pool = np.exp(-r2 / (2 * 2.1 ** 2))[..., None] \
        * np.array([0.30, 0.33, 0.38])
    vig = np.exp(-((X[..., 0]) ** 2 + (X[..., 1]) ** 2)
                 / (2 * 4.5 ** 2))[..., None]
    return np.where(ok[..., None], (base + pool) * (0.35 + 0.65 * vig),
                    _lx_bg_env(D))


def _lx_refr_v(I, N, n1, n2):
    cosi = -np.sum(I * N, axis=-1)
    eta = n1 / n2
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    tir = (k < 0)[..., None]
    out = eta * I + (eta * cosi - np.sqrt(np.maximum(k, 0.0)))[..., None] * N
    refl = I + 2.0 * cosi[..., None] * N
    return np.where(tir, refl, out)


def _lx_sph_interval(P, D, C, R):
    oc = P - C[None, None, :]
    b = np.sum(D * oc, axis=-1)
    c = np.sum(oc * oc, axis=-1) - R * R
    disc = b * b - c
    sq = np.sqrt(np.maximum(disc, 0.0))
    return -b - sq, -b + sq, disc > 0


_LX_EXIT = {}


def _lx_finish_glass(d, N_en, cos_en, D_out, att, nd):
    trans = _lx_bg_plane(_LX_EXIT["P"], D_out) * att
    F0 = ((nd - 1) / (nd + 1)) ** 2
    cos = np.clip(cos_en, 0, 1)
    Fr = F0 + (1 - F0) * (1 - cos) ** 5
    Rdir = d - 2 * np.sum(d * N_en, axis=-1, keepdims=True) * N_en
    refl = _lx_bg_env(Rdir)
    V = -d
    Hv = _LX_KEY[None, None, :] + V
    Hv /= np.linalg.norm(Hv, axis=-1, keepdims=True)
    spec = np.power(np.clip(np.sum(N_en * Hv, axis=-1), 0, None),
                    120.0) * 1.3
    return Fr[..., None] * refl + (1 - Fr[..., None]) * trans \
        + spec[..., None] * np.array([1.0, 0.96, 0.88])


def _lx_shade_lens(cam, C1, R1, C2, R2, nd, abs_rgb, rho_rim):
    d = cam.rays(_LX_RW, _LX_RH)
    P0 = np.broadcast_to(cam.pos[None, None, :], d.shape)
    tin0, tout0, h0 = _lx_sph_interval(P0, d, C1, R1)
    tin1, tout1, h1 = _lx_sph_interval(P0, d, C2, R2)
    t_en = np.maximum(tin0, tin1)
    t_ex = np.minimum(tout0, tout1)
    valid = h0 & h1 & (t_en > 0.05) & (t_ex > t_en + 1e-4)
    en0 = tin0 >= tin1
    ex0 = tout0 <= tout1
    P = P0 + d * t_en[..., None]
    N_en = np.where(en0[..., None], (P - C1[None, None, :]) / R1,
                    (P - C2[None, None, :]) / R2)
    N_alt = np.where(en0[..., None], (P - C2[None, None, :]) / R2,
                     (P - C1[None, None, :]) / R1)
    w_en = np.clip(1.0 - np.abs(tin0 - tin1) / 0.13, 0, 1) * 0.5
    N_en = N_en * (1 - w_en[..., None]) + N_alt * w_en[..., None]
    N_en /= np.linalg.norm(N_en, axis=-1, keepdims=True)
    cos_en = -np.sum(d * N_en, axis=-1)
    D = _lx_refr_v(d, N_en, 1.0, nd)
    Pex = P0 + d * t_ex[..., None]
    N_exit = np.where(ex0[..., None], (Pex - C1[None, None, :]) / R1,
                      (Pex - C2[None, None, :]) / R2)
    N_xalt = np.where(ex0[..., None], (Pex - C2[None, None, :]) / R2,
                      (Pex - C1[None, None, :]) / R1)
    w_ex = np.clip(1.0 - np.abs(tout0 - tout1) / 0.13, 0, 1) * 0.5
    N_exit = N_exit * (1 - w_ex[..., None]) + N_xalt * w_ex[..., None]
    N_exit /= np.linalg.norm(N_exit, axis=-1, keepdims=True)
    N_exit = np.where((np.sum(D * N_exit, axis=-1) < 0)[..., None],
                      N_exit, -N_exit)
    D = _lx_refr_v(D, N_exit, nd, 1.0)
    att = np.exp(-(t_ex - t_en)[..., None]
                 * np.asarray(abs_rgb)[None, None, :])
    _LX_EXIT["P"] = Pex
    glass = _lx_finish_glass(d, N_en, cos_en, D, att, nd)
    rho_en = np.sqrt(P[..., 1] ** 2 + P[..., 2] ** 2) / rho_rim
    eu = np.clip((rho_en - 0.995) / 0.005, 0, 1)
    eu = eu * eu * (3 - 2 * eu)
    glass = glass * (1 - 0.45 * eu[..., None]) \
        + np.array([0.010, 0.012, 0.017]) * (0.45 * eu[..., None])
    return glass, valid, np.where(valid, t_en, 1e9)


def _lx_shade_meniscus(cam, C2, R2, C3, R3, rim, nd, abs_rgb):
    d = cam.rays(_LX_RW, _LX_RH)
    P0 = np.broadcast_to(cam.pos[None, None, :], d.shape)
    tin2, tout2, h2 = _lx_sph_interval(P0, d, C2, R2)
    tin3, tout3, h3 = _lx_sph_interval(P0, d, C3, R3)
    ay = P0[..., 1]; az = P0[..., 2]; dy = d[..., 1]; dz = d[..., 2]
    Aq = dy * dy + dz * dz
    Bq = 2 * (ay * dy + az * dz)
    Cq = ay * ay + az * az - rim * rim
    discq = Bq * Bq - 4 * Aq * Cq
    sqq = np.sqrt(np.maximum(discq, 0.0))
    safe = np.maximum(2 * Aq, 1e-9)
    trin = np.where(Aq > 1e-9, (-Bq - sqq) / safe, -1e9)
    trout = np.where(Aq > 1e-9, (-Bq + sqq) / safe, 1e9)
    a = np.maximum(np.maximum(tin3, trin), 0.05)
    b = np.minimum(tout3, trout)
    lenA = np.minimum(b, tin2) - a
    lenB = b - np.maximum(a, tout2)
    useB = (lenA <= 1e-4) & (lenB > 1e-4)
    t_en = np.where(useB, np.maximum(a, tout2), a)
    t_ex = np.where(useB, b, np.minimum(b, tin2))
    valid = h3 & (discq > 0) & ((lenA > 1e-4) | (lenB > 1e-4)) \
        & (t_ex > t_en)
    en_from = np.where(useB, 2, np.where(tin3 >= trin, 3, 4))
    ex_from = np.where(useB, np.where(tout3 <= trout, 3, 4),
                       np.where(tin2 <= np.minimum(tout3, trout), 2,
                                np.where(tout3 <= trout, 3, 4)))
    P = P0 + d * t_en[..., None]
    N3 = (P - C3[None, None, :]) / R3
    N2 = -(P - C2[None, None, :]) / R2
    Nrim = np.zeros_like(P)
    Nrim[..., 1] = P[..., 1]; Nrim[..., 2] = P[..., 2]
    Nrim = Nrim / np.maximum(np.linalg.norm(Nrim, axis=-1,
                                            keepdims=True), 1e-9)
    N_en = np.where(en_from[..., None] == 3, N3,
                    np.where(en_from[..., None] == 2, N2, Nrim))
    N_en = np.where((np.sum(d * N_en, axis=-1) < 0)[..., None],
                    N_en, -N_en)
    cos_en = -np.sum(d * N_en, axis=-1)
    D = _lx_refr_v(d, N_en, 1.0, nd)
    Pex = P0 + d * t_ex[..., None]
    M3 = (Pex - C3[None, None, :]) / R3
    M2 = -(Pex - C2[None, None, :]) / R2
    Mrim = np.zeros_like(Pex)
    Mrim[..., 1] = Pex[..., 1]; Mrim[..., 2] = Pex[..., 2]
    Mrim = Mrim / np.maximum(np.linalg.norm(Mrim, axis=-1,
                                            keepdims=True), 1e-9)
    N_exit = np.where(ex_from[..., None] == 3, M3,
                      np.where(ex_from[..., None] == 2, M2, Mrim))
    N_exit = np.where((np.sum(D * N_exit, axis=-1) < 0)[..., None],
                      N_exit, -N_exit)
    D = _lx_refr_v(D, N_exit, nd, 1.0)
    att = np.exp(-(t_ex - t_en)[..., None]
                 * np.asarray(abs_rgb)[None, None, :])
    _LX_EXIT["P"] = Pex
    glass = _lx_finish_glass(d, N_en, cos_en, D, att, nd)
    return glass, valid, np.where(valid, t_en, 1e9)


def _lx_shade_system(cam, surfs_d, media, rho_rim):
    d = cam.rays(_LX_RW, _LX_RH)
    P0 = np.broadcast_to(cam.pos[None, None, :], d.shape)
    col = _lx_bg_plane(P0, d)
    (C1, R1, n1), (C2, R2, _n2) = surfs_d[0], surfs_d[1]
    g1, v1, t1 = _lx_shade_lens(cam, C1, R1, C2, R2, n1, media[0],
                                rho_rim)
    best = np.where(v1[..., None], g1, col)
    bt = np.where(v1, t1, 1e9)
    if len(surfs_d) == 3:
        (C3, R3, _n3) = surfs_d[2]
        g2, v2, t2 = _lx_shade_meniscus(cam, C2, R2, C3, R3, rho_rim,
                                        surfs_d[1][2], media[1])
        take = v2 & (t2 < bt)
        best = np.where(take[..., None], g2, best)
    return best


def _lx_shade_upscale(cam, surfs_d, media, rho_rim):
    small = _lx_shade_system(cam, surfs_d, media, rho_rim)
    im = Image.fromarray(np.clip(small * 255, 0, 255).astype(np.uint8))
    big = np.asarray(im.resize((W, H), Image.BILINEAR),
                     dtype=np.float32) / 255.0
    return big / np.maximum(small.mean() / max(big.mean(), 1e-9), 1e-9)


# ---- exact ray bundles (scalar vector Snell) ----
def _lx_hit(O, D, C, R):
    oc = O - C
    b = float(D @ oc)
    c = float(oc @ oc) - R * R
    disc = b * b - c
    if disc < 0:
        return None
    sq = math.sqrt(disc)
    for tt in (-b - sq, -b + sq):
        if tt > 1e-7:
            return tt
    return None


def _lx_refr_s(I, N, n1, n2):
    cosi = -float(I @ N)
    eta = n1 / n2
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    if k < 0:
        return I + 2.0 * cosi * N
    return eta * I + (eta * cosi - math.sqrt(k)) * N


def _lx_trace(surfs, heights=(0.16, 0.34, 0.52, 0.74)):
    rays = []
    for h in heights:
        for sgn in ((1,) if h == 0 else (1, -1)):
            O = np.array([-6.0, sgn * h, 0.0])
            D = np.array([1.0, 0.0, 0.0])
            pts = [O.copy()]
            n_cur = 1.0
            ok = True
            for (C, R, n_after) in surfs:
                tt = _lx_hit(O, D, C, R)
                if tt is None:
                    ok = False
                    break
                O = O + D * tt
                pts.append(O.copy())
                N = (O - C) / R
                if float(D @ N) > 0:
                    N = -N
                D = _lx_refr_s(D, N, n_cur, n_after)
                n_cur = n_after
            if not ok:
                continue
            xc = O[0] - D[0] * O[1] / D[1] if abs(D[1]) > 1e-9 else O[0]
            ext = min(1.3, 2.6 / max(xc - O[0], 0.1))
            pts.append(O + D * (xc - O[0]) * ext)
            rays.append(pts)
    return rays


def _lx_best_focus(surfs, lo, hi):
    xs = np.linspace(lo, hi, 561)
    best, bx = 1e18, lo
    rays = _lx_trace(surfs)
    for x in xs:
        s = 0.0
        for pts in rays:
            (x0, y0, _), (x1, y1, _) = pts[-2], pts[-1]
            if abs(x1 - x0) < 1e-12:
                continue
            yy = y0 + (y1 - y0) * (x - x0) / (x1 - x0)
            s += yy * yy
        if s < best:
            best, bx = s, float(x)
    return bx


def _lx_singlet(wl_nm):
    nd = _lx_sellmeier(0.5876, _LX_BK7)
    n = _lx_n(wl_nm, _LX_BK7)
    R, th = 2.2, 0.53
    return [(np.array([R - th / 2, 0, 0]), R, n),
            (np.array([-(R - th / 2), 0, 0]), R, 1.0)], nd


_LX_RB = 5.2851
_LX_DOFF = -0.55


def _lx_doublet(wl_nm):
    nc = _lx_n(wl_nm, _LX_BK7)
    nf = _lx_n(wl_nm, _LX_SF10)
    RC, tc, tf = 1.65, 0.62, 0.20
    o = _LX_DOFF
    return [(np.array([RC - tc / 2 + o, 0, 0]), RC, nc),
            (np.array([tc / 2 - RC + o, 0, 0]), RC, nf),
            (np.array([tc / 2 + tf - _LX_RB + o, 0, 0]), _LX_RB, 1.0)]


_LX_CACHE = {}


def _lx_system_data(kind):
    if kind in _LX_CACHE:
        return _LX_CACHE[kind]
    if kind == "singlet":
        surfs_d, nd = _lx_singlet(587.6)
        media = [(0.010, 0.004, 0.010)]
        rho = 1.047
        rays = {wl: _lx_trace(_lx_singlet(wl)[0]) for wl in _LX_WLS}
        white = _lx_trace(_lx_singlet(587.6)[0])
        foci = {wl: _lx_best_focus(_lx_singlet(wl)[0], 1.2, 2.9)
                for wl in (486.1, 587.6, 656.3)}
    else:
        surfs_d = _lx_doublet(587.6)
        media = [(0.008, 0.003, 0.008), (0.016, 0.006, 0.001)]
        rho = 0.9628
        rays = {wl: _lx_trace(_lx_doublet(wl)) for wl in _LX_WLS}
        white = _lx_trace(_lx_doublet(587.6))
        foci = {587.6: _lx_best_focus(_lx_doublet(587.6), 2.0, 3.3)}
    data = dict(surfs_d=surfs_d, media=media, rho=rho, rays=rays,
                white=white, foci=foci)
    _LX_CACHE[kind] = data
    return data


def _lx_cam_lerp(a, b, u):
    pos = tuple(a[0][i] + (b[0][i] - a[0][i]) * u for i in range(3))
    look = tuple(a[1][i] + (b[1][i] - a[1][i]) * u for i in range(3))
    return _LxCam(pos, look, 40.0)


def _lx_polyline_cum(pts):
    cum = [0.0]
    for i in range(1, len(pts)):
        cum.append(cum[-1] + float(np.linalg.norm(pts[i] - pts[i - 1])))
    return cum


def _lx_clip_x(pts, x_cut):
    """Polyline points clipped at world x = x_cut (rays run +x)."""
    out = [pts[0]]
    for i in range(1, len(pts)):
        a, b = pts[i - 1], pts[i]
        if b[0] <= x_cut:
            out.append(b)
        else:
            if a[0] < x_cut:
                u = (x_cut - a[0]) / max(b[0] - a[0], 1e-9)
                out.append(a + (b - a) * u)
            break
    return out


def _lx_draw_rays(acc, cam, rays, x_cut, rgb, gain):
    if gain <= 0.003:
        return
    tmp = Image.new("RGB", (W, H), (0, 0, 0))
    dr = ImageDraw.Draw(tmp)
    col = tuple(int(round(255 * c)) for c in rgb)
    for pts in rays:
        cp = _lx_clip_x(pts, x_cut)
        if len(cp) < 2:
            continue
        scr = [cam.project(p) for p in cp]
        if any(s is None for s in scr):
            continue
        xy = [(s[0], s[1]) for s in scr]
        z = scr[len(scr) // 2][2]
        wd = max(1, int(round(2.1 * (5.6 / z))))
        dr.line(xy, fill=col, width=wd)
    acc += np.asarray(tmp, dtype=np.float32) / 255.0 * gain


def _lx_stamp(acc, xy, r, rgb, gain):
    if xy is None or gain <= 0.003:
        return
    tmp = Image.new("L", (W, H), 0)
    dr = ImageDraw.Draw(tmp)
    x, y = xy
    dr.ellipse([x - r, y - r * 0.62, x + r, y + r * 0.62], fill=255)
    tmp = tmp.filter(ImageFilter.GaussianBlur(r * 0.45))
    acc += (np.asarray(tmp, dtype=np.float32) / 255.0)[..., None] \
        * np.asarray(rgb, dtype=np.float32)[None, None, :] * gain


def _lx_finish(acc):
    tot = np.clip(acc, 0, None)
    m = tot * 2.6
    toned = m / (1.0 + m)
    toned = toned * toned * (3 - 2 * toned)
    glow_l = Image.fromarray(np.clip(tot * 255, 0, 255).astype(np.uint8))
    glow_l = np.asarray(glow_l.filter(ImageFilter.GaussianBlur(8)),
                        dtype=np.float32) / 255.0
    out = np.clip(toned + glow_l * 0.60 + tot * 0.85, 0, 1)
    return Image.fromarray((out * 255).astype(np.uint8)).convert("RGBA")


def _lx_disc_blur(u, r):
    """Fraction of a disc of radius r centred at u that lies in
    x < 0 (closed form, verified numerically)."""
    if r <= 1e-6:
        return np.where(u < 0, 1.0, 0.0)
    x = np.clip(u / r, -1.0, 1.0)
    seg = (np.arccos(x) - x * np.sqrt(np.maximum(1 - x * x, 0.0))) / np.pi
    return np.where(u <= -r, 1.0, np.where(u >= r, 0.0, seg))


_LX_INSET = None


def _lx_fringe_inset():
    """Sensor readout at the d-line best-focus plane: a backlit
    edge (top) and a point (bottom), each wavelength blurred by
    its own computed defocus disc.  318x276 tile."""
    global _LX_INSET
    if _LX_INSET is not None:
        return _LX_INSET
    xp = _lx_system_data("singlet")["foci"][587.6]
    scale = 994.0
    tw, th = 318, 276
    img = np.zeros((th, tw, 3), dtype=np.float32)
    xs = (np.arange(tw) - tw / 2) / scale
    edge = np.zeros((150, tw, 3), dtype=np.float32)
    yy, xx = np.mgrid[0:110, 0:tw]
    rho = np.sqrt(((xx - tw / 2) / scale) ** 2
                  + ((yy - 55) / scale) ** 2)
    pt = np.zeros((110, tw, 3), dtype=np.float32)
    for wl in _LX_INSET_WLS:
        surfs = _lx_singlet(wl)[0]
        xf = _lx_best_focus(surfs, 1.2, 2.9)
        rays = _lx_trace(surfs)
        top = max(rays, key=lambda p: abs(p[0][1]))
        (ax, ay, _), (bx, by, _) = top[-2], top[-1]
        slope = abs((by - ay) / max(bx - ax, 1e-9))
        r = abs(xf - xp) * slope
        rgb = np.asarray(_wave_rgb(wl), dtype=np.float32)
        edge += _lx_disc_blur(xs, r)[None, :, None] * rgb[None, None, :]
        disc = np.clip((r - rho) * scale / 1.5 + 0.5, 0, 1)
        pt += disc[..., None] * rgb[None, None, :]
    img[0:150] = np.clip(edge, 0, 1) * 0.95
    img[166:276] = np.clip(pt, 0, 1) * 0.95
    img[157:159, :] = np.array([0.25, 0.28, 0.34])
    tile = Image.fromarray((img * 255).astype(np.uint8)).convert("RGBA")
    _LX_INSET = tile
    return tile


def _lx_radii():
    """Defocus disc radii (world units) at the d plane, F/d/C."""
    xp = _lx_system_data("singlet")["foci"][587.6]
    out = {}
    for wl in (486.1, 587.6, 656.3):
        surfs = _lx_singlet(wl)[0]
        xf = _lx_system_data("singlet")["foci"][wl]
        rays = _lx_trace(surfs)
        top = max(rays, key=lambda p: abs(p[0][1]))
        (ax, ay, _), (bx, by, _) = top[-2], top[-1]
        slope = abs((by - ay) / max(bx - ax, 1e-9))
        out[wl] = abs(xf - xp) * slope
    return xp, out


def _lens_scene(t, A):
    f_big = F(FB, 32); f_lab = F(FB, 26)
    tau = t - A[5]
    data = _lx_system_data("singlet")
    u = ease(clamp(tau / 13.392))
    cam = _lx_cam_lerp(((0.2, 0.52, 5.9), (0.95, -0.02, 0)),
                       ((0.8, 0.36, 4.95), (1.12, -0.02, 0)), u)
    acc = _lx_shade_upscale(cam, data["surfs_d"], data["media"],
                            data["rho"])
    foci = data["foci"]
    xp, radii = _lx_radii()
    # sensor plane + defocus discs (fade in with the fringes line)
    fp = ease(clamp((tau - 9.9) / 0.8))
    if fp > 0.003:
        tmp = Image.new("RGB", (W, H), (0, 0, 0))
        dr = ImageDraw.Draw(tmp)
        top = cam.project((xp, 1.18, 0))
        bot = cam.project((xp, -1.18, 0))
        ctr = cam.project((xp, 0, 0))
        if top and bot:
            dr.line([top[:2], bot[:2]], fill=(90, 115, 150), width=2)
        if ctr:
            for wl in (656.3, 587.6, 486.1):
                r_px = radii[wl] * (988.0 / max(ctr[2], 0.1))
                c = tuple(int(255 * v * 0.30) for v in _wave_rgb(wl))
                dr.ellipse([ctr[0] - r_px, ctr[1] - r_px,
                            ctr[0] + r_px, ctr[1] + r_px], fill=c)
        acc += np.asarray(tmp, dtype=np.float32) / 255.0 * fp
    # axis + focal markers
    fa = ease(clamp((tau - 6.9) / 0.8))
    if fa > 0.003:
        tmp = Image.new("RGB", (W, H), (0, 0, 0))
        dr = ImageDraw.Draw(tmp)
        a0 = cam.project((0.42, 0, 0))
        a1 = cam.project((2.82, 0, 0))
        if a0 and a1:
            dr.line([a0[:2], a1[:2]], fill=(52, 62, 82), width=2)
        acc += np.asarray(tmp, dtype=np.float32) / 255.0 * fa
    # rays: white sweep-in, then the colors peel apart
    x_cut = -6.2 + 9.8 * (1 - (1 - clamp(tau / 3.1)) ** 3) \
        if tau < 3.1 else 3.8
    peel = ease(clamp((tau - 3.9) / 1.4))
    _lx_draw_rays(acc, cam, data["white"], x_cut, (1.0, 0.98, 0.93),
                  0.85 * (1 - peel))
    if peel > 0.003:
        for wl in _LX_WLS:
            _lx_draw_rays(acc, cam, data["rays"][wl], 3.8,
                          _wave_rgb(wl),
                          0.34 * peel)
    # staggered focal glows: blue, green, red
    for wl, t0 in ((486.1, 7.2), (587.6, 8.0), (656.3, 8.8)):
        a = ease(clamp((tau - t0) / 0.7))
        if a > 0.003:
            s = cam.project((foci[wl], 0, 0))
            if s:
                _lx_stamp(acc, s[:2], 30,
                          _wave_rgb(wl),
                          0.55 * a)
    im = _lx_finish(acc)
    # fringe inset
    fi = ease(clamp((tau - 10.5) / 0.9))
    if fi > 0.003:
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        panel_box(ImageDraw.Draw(layer), (902, 124, 1248, 428))
        tile = _lx_fringe_inset()
        layer.alpha_composite(tile, (916, 138))
        top = cam.project((xp, 1.18, 0))
        if top:
            dr = ImageDraw.Draw(layer)
            dr.line([top[:2], (902, 276)], fill=(170, 200, 235, 160),
                    width=2)
        la = layer.getchannel("A").point(lambda v: int(v * fi))
        layer.putalpha(la)
        im.alpha_composite(layer)
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Inside a lens, the fan is a defect",
           f_big, FG, ease(clamp(tau / 0.6)))
    text_a(im, (640, 620),
           "Each color bends a little differently \u2014 no single focus",
           f_lab, FG, ease(clamp((tau - 0.5) / 0.6)), anchor="mm")
    return im


def _doublet_scene(t, A):
    f_big = F(FB, 32); f_lab = F(FB, 26)
    tau = t - A[6]
    data = _lx_system_data("doublet")
    u = ease(clamp(tau / 10.869))
    cam = _lx_cam_lerp(((0.3, 0.5, 6.3), (1.05, -0.02, 0)),
                       ((0.6, 0.4, 5.55), (1.18, -0.02, 0)), u)
    acc = _lx_shade_upscale(cam, data["surfs_d"], data["media"],
                            data["rho"])
    # phase A: through the crown only, the fan opens; phase B: the
    # flint closes it to one focus
    if tau < 4.6:
        x_cut = -0.86 + 0.96 * ease(clamp(tau / 3.4))
    else:
        x_cut = 0.10 + 4.5 * ease(clamp((tau - 4.6) / 2.9))
    cf = ease(clamp((tau - 2.6) / 1.6))
    _lx_draw_rays(acc, cam, data["white"], x_cut, (1.0, 0.98, 0.93),
                  0.85 * (1 - 0.55 * cf))
    if cf > 0.003:
        for wl in _LX_WLS:
            _lx_draw_rays(acc, cam, data["rays"][wl], x_cut,
                          _wave_rgb(wl),
                          0.34 * cf)
    xf = data["foci"][587.6]
    tog = word_start(1, 6, 22) - A[6]
    spark = ease(clamp((tau - tog) / 0.5))
    if spark > 0.003:
        s = cam.project((xf, 0, 0))
        if s:
            _lx_stamp(acc, s[:2], 34, (1.0, 0.99, 0.96), 0.8 * spark)
    im = _lx_finish(acc)
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Two glasses, bending the fan shut",
           f_big, FG, ease(clamp(tau / 0.6)))
    pc = cam.project((_LX_DOFF + 0.0, -1.22, 0))
    pf = cam.project((_LX_DOFF + 0.41, -1.22, 0))
    if pc:
        text_a(im, (pc[0], min(pc[1], 600)), "Crown", f_lab, CYAN, 1.0,
               anchor="mm")
    if pf:
        text_a(im, (pf[0], min(pf[1], 600)), "Flint", f_lab, GOLD, 1.0,
               anchor="mm")
    text_a(im, (820, 290), "One focus again", f_lab, FG,
           ease(clamp((tau - 0.5) / 0.6)), anchor="mm")
    return im
# ================= end 3D lens / doublet =================


# ==================================================================
# BEAT 2 — Total Internal Reflection: The Bend That Gives Up (helpers)
# ==================================================================
# Diamond-scene constants, verbatim from the Critical Angle source
# episode (total-internal-reflection/make_clips.py) — the merge
# splice dropped this block, so the merged make_clips.py could not
# render beat 2's diamond scene at all (NameError: DIA_GLINTS);
# restored Dec 27, 2026 (text-fix pass) with the source's exact
# values, which produced the canonical beat-2 clip.
DIA_KEYS = [(78.62, (580, 140)), (79.30, (580, 198)), (81.74, (580, 545)),
            (82.52, (770, 493)), (83.55, (907, 258))]
DIA_BEAM_END = (1062, 75)      # end of the refracted exit beam
DIA_BOUNCES = [(81.74, (580, 545)), (82.52, (770, 493))]
DIA_EXIT_T = 83.55
# (centre time, x, y, radius) facet glints: photo fire spots at
# (505, 470) and (850, 380), table glint at (642, 415).
DIA_GLINTS = [(76.0, 505, 470, 30), (77.3, 850, 380, 26),
              (85.0, 505, 470, 34), (85.25, 642, 415, 26),
              (88.3, 642, 415, 22), (90.6, 505, 470, 22)]


def _dia_head(t):
    """Ray-head position along DIA_KEYS at clip time t (piecewise
    linear between keyframes); None before the ray appears."""
    if t < DIA_KEYS[0][0]:
        return None
    for i in range(len(DIA_KEYS) - 1):
        t0, p0 = DIA_KEYS[i]; t1, p1 = DIA_KEYS[i + 1]
        if t <= t1:
            u = (t - t0) / (t1 - t0)
            return (p0[0] + (p1[0] - p0[0]) * u,
                    p0[1] + (p1[1] - p0[1]) * u)
    return DIA_KEYS[-1][1]

def _dia_star(ov, cx, cy, r, alpha, col=(255, 244, 200)):
    """Four-point sparkle star on overlay ov at the given alpha."""
    if alpha <= 0 or r <= 1:
        return
    dr = ImageDraw.Draw(ov)
    c = col + (int(alpha),)
    dr.line([(cx - r, cy), (cx + r, cy)], fill=c, width=2)
    dr.line([(cx, cy - r), (cx, cy + r)], fill=c, width=2)
    d = r * 0.38
    dr.line([(cx - d, cy - d), (cx + d, cy + d)], fill=c, width=1)
    dr.line([(cx - d, cy + d), (cx + d, cy - d)], fill=c, width=1)
    dr.ellipse([cx - 2.5, cy - 2.5, cx + 2.5, cy + 2.5], fill=c)

def _diamond_scene(im, t, A):
    pr = _plate("plate-diamond.mp4", tail_from=None)
    im.paste(pr.frame(min(18.9, max(0.0, t - A[11]))).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    odr = ImageDraw.Draw(ov)
    # facet glints (establishing sparkle, the "flashes" burst, and
    # the quiet closing pulses)
    for (tc, gx, gy, gr) in DIA_GLINTS:
        age = (t - tc) / 0.9
        if 0.0 <= age <= 1.0:
            _dia_star(ov, gx, gy, gr * (0.55 + 0.45 * math.sin(math.pi * age)),
                      200 * math.sin(math.pi * age))
    head = _dia_head(t)
    if head is not None:
        # ray envelope: in by 78.8, full to 85.3, gone by 86.6
        env = clamp((t - 78.62) / 0.25) * (1.0 - clamp((t - 85.3) / 1.3))
        if env > 0:
            pts = [p for (kt, p) in DIA_KEYS if kt <= t]
            if not pts or pts[-1] != head:
                pts = pts + [head]
            glow = mix(BG, (150, 118, 46), env)
            core = mix(BG, (255, 246, 214), env)
            if len(pts) >= 2:
                dr.line(pts, fill=glow, width=9)
                dr.line(pts, fill=mix(BG, GOLD, env), width=4)
                dr.line(pts, fill=core, width=2)
            hx, hy = head
            dr.ellipse([hx - 10, hy - 10, hx + 10, hy + 10],
                       fill=mix(BG, (255, 240, 190), env))
            dr.ellipse([hx - 4, hy - 4, hx + 4, hy + 4], fill=core)
            # exit beam + spectral fan once the head reaches the crown
            if t >= DIA_EXIT_T:
                u = ease_out((t - DIA_EXIT_T) / 0.85)
                ex, ey = DIA_KEYS[-1][1]
                bx = ex + (DIA_BEAM_END[0] - ex) * u
                by = ey + (DIA_BEAM_END[1] - ey) * u
                dr.line([(ex, ey), (bx, by)], fill=glow, width=9)
                dr.line([(ex, ey), (bx, by)], fill=core, width=3)
                base = math.atan2(DIA_BEAM_END[1] - ey, DIA_BEAM_END[0] - ex)
                fan_cols = [(255, 70, 50), (255, 150, 40), (255, 224, 90),
                            (110, 220, 130), (90, 170, 255), (170, 120, 255)]
                for j, fc in enumerate(fan_cols):
                    ang = base + math.radians(-5.0 + 2.0 * j)
                    fx = ex + math.cos(ang) * 205 * u
                    fy = ey + math.sin(ang) * 205 * u
                    odr.line([(ex, ey), (fx, fy)],
                             fill=fc + (int(165 * env * u),), width=3)
                age = (t - DIA_EXIT_T) / 0.9
                if 0.0 <= age <= 1.0:
                    _dia_star(ov, ex, ey, 16 + 62 * ease_out(age),
                              235 * (1 - age))
                age2 = (t - 84.87) / 0.7
                if 0.0 <= age2 <= 1.0:
                    _dia_star(ov, ex, ey, 12 + 40 * ease_out(age2),
                              190 * (1 - age2))
            # bounce flashes as the head lands on each pavilion wall
            for (bt, bp) in DIA_BOUNCES:
                age = (t - bt) / 0.45
                if 0.0 <= age <= 1.0:
                    _dia_star(ov, bp[0], bp[1], 8 + 34 * ease_out(age),
                              225 * (1 - age) * env)
    im.alpha_composite(ov, (0, 0))
    return im


def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        # NEW OPENING (Dec 26, 2026 split): the prism plate carries the
        # scene while the two new self-standing sentences land. S1 states
        # the single index (crown glass, about 1.52 — the parent's own
        # figure); as S2 lands, that one value splits into the parent's
        # per-wavelength hedge: blue a slightly higher index, red a
        # slightly lower one (the parent's curve carries no per-wavelength
        # numbers, so none are printed).
        pr = _plate("plate-prism.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Dispersion — one glass, many indices", f_big, FG,
               hdr_gate(t))
        if t < A[1]:
            _chip(im, dr, (445, 470, 835, 558), "Crown glass",
                  "Index about 1.52", ease(t / 0.6))
        else:
            # chip succession: the outgoing Crown chip fades out fully
            # before the Blue/Red chips fade in — their boxes overlap
            # Crown's, so a crossfade garbles the covered text.
            out_a = 1.0 - ease((t - A[1]) / 0.4)
            if out_a > 0:
                _chip(im, dr, (445, 470, 835, 558), "Crown glass",
                      "Index about 1.52", out_a)
            u = ease((t - A[1] - 0.4) / 0.6)
            if u > 0:
                _chip(im, dr, (235, 470, 625, 558), "Blue light",
                      "A slightly higher index", u, title_col=(110, 150, 255))
                _chip(im, dr, (655, 470, 1045, 558), "Red light",
                      "A slightly lower index", u, title_col=(255, 92, 80))
        return im
    if t < A[3]:
        text_a(im, (110, 84), "The index is not a single number", f_big, FG,
               ease(t / 0.8))
        # index vs wavelength: a falling curve, blue high, red low
        x0, x1, y0, y1 = 220, 1060, 520, 200
        dr.line([x0, y0, x1, y0], fill=MUT, width=2)
        dr.line([x0, y0, x0, y1], fill=MUT, width=2)
        pts = [(x0 + (x1 - x0) * u, y0 - (y0 - y1) * (0.85 - 0.55 * u))
               for u in [i / 40 for i in range(41)]]
        dr.line(pts, fill=GOLD, width=4)
        text_a(im, ((x0 + x1) / 2, y0 + 34), "Wavelength — blue to red", f_sm,
               MUT, 1.0, anchor="mm")
        text_a(im, (120, 330), "Index", f_sm, MUT, 1.0, anchor="mm")
        if t >= A[2]:
            bx, by = pts[3]; rx, ry = pts[37]
            dr.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(110, 150, 255))
            dr.ellipse([rx - 9, ry - 9, rx + 9, ry + 9], fill=(255, 92, 80))
            text_a(im, (bx + 18, by - 6), "Blue — a slightly higher index",
                   f_lab, (110, 150, 255), ease((t - A[2]) / 0.6))
            text_a(im, (rx - 18, ry + 26), "Red — a slightly lower one",
                   f_lab, (255, 92, 80), ease((t - A[2] - 0.4) / 0.6),
                   anchor="rm")
        return im
    if t < A[5]:
        pr = _plate("plate-prism.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[3]) / 0.8))
        text_a(im, (110, 84), "Dispersion — one glass, many indices", f_big, FG,
               ease((t - A[3]) / 0.8))
        w_disp = word_start(1, 4, 3)   # "dispersion"
        if t >= w_disp:
            _chip(im, dr, (830, 120, 1180, 208), "Dispersion",
                  "The fan that sorts white light", ease((t - w_disp) / 0.6))
        if t >= A[4]:
            _paste_band(im, ease((t - A[4]) / 0.6))
            _band_fit(im, 610, "Not a prism trick — any raindrop does it to sunlight: the rainbow",
                      ease((t - A[4]) / 0.6))
        return im
    if t < A[6]:
        return _lens_scene(t, A)
    if t < A[7]:
        return _doublet_scene(t, A)
    return _finale(t, A)

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        # Cinematic opening (Dec 26, 2026, from the Critical Angle episode): the trapped-light
        # plate (a bent glass rod glowing from inside, dark register)
        # carries the scene; a bright pulse travels a zig-zag path
        # inside the rod, bouncing wall to wall and never escaping —
        # the phenomenon itself, before the diagram explains it.
        pr = _plate("plate-trapped.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Bending away from the normal has a limit",
               f_big, FG, hdr_gate(t))
        path = [(0, 165), (120, 300), (260, 295), (400, 430), (540, 340),
                (680, 240), (820, 265), (950, 345), (1090, 435), (1220, 605)]
        segs = []
        total = 0.0
        for i in range(len(path) - 1):
            dx = path[i + 1][0] - path[i][0]; dy = path[i + 1][1] - path[i][1]
            ln = math.hypot(dx, dy); segs.append(ln); total += ln
        for i in range(len(path) - 1):
            dr.line([path[i], path[i + 1]], fill=(120, 96, 40), width=2)
        u = (t % 5.5325) / 5.5325
        head = u * total
        acc = 0.0
        for i, ln in enumerate(segs):
            if head <= acc:
                break
            upto = min(ln, head - acc)
            if upto > 0:
                fx = path[i][0] + (path[i + 1][0] - path[i][0]) * upto / ln
                fy = path[i][1] + (path[i + 1][1] - path[i][1]) * upto / ln
                # trailing glow: draw the last stretch bright, the rest fading
                tail0 = max(0.0, upto - ln * 0.9)
                tx = path[i][0] + (path[i + 1][0] - path[i][0]) * tail0 / ln
                ty = path[i][1] + (path[i + 1][1] - path[i][1]) * tail0 / ln
                dr.line([(tx, ty), (fx, fy)], fill=GOLD, width=5)
                if head - acc >= ln:
                    pass
                else:
                    dr.ellipse([fx - 9, fy - 9, fx + 9, fy + 9], fill=(255, 240, 190))
            acc += ln
        if t >= A[1]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "Steeper and steeper — until there is no angle left to bend to",
                      ease((t - A[1]) / 0.6))
        return im
    if t >= A[9] and t < A[11]:
        pr = _plate("plate-fibers.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[9]) / 0.8))
        text_a(im, (110, 84), "An optical fiber — light reflects at its inner boundary",
               f_big, FG, ease((t - A[9]) / 0.8))
        if t >= A[10]:
            _paste_band(im, ease((t - A[10]) / 0.6))
            _band_fit(im, 610, "Porro prisms in classic binoculars fold the light path past the critical angle — mirrors replaced outright",
                      ease((t - A[10]) / 0.6))
        return im
    if t >= A[11]:
        _diamond_scene(im, t, A)
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "The diamond's sparkle is a trap for light", f_big,
               FG, ease((t - A[11]) / 0.6))
        if t >= A[12]:
            text_a(im, (W / 2, 648), "Bend light, trap light — the toolkit the lens episodes will spend",
                   f_lab, GOLD, ease((t - A[12]) / 0.7), anchor="mm")
        return im
    # ---- inside the glass block ----
    dr.rectangle([140, 380, 1140, 640], fill=(30, 38, 52), outline=EDGE, width=2)
    dr.line([140, 380, 1140, 380], fill=FG, width=3)
    text_a(im, (110, 84), "Bending away from the normal has a limit", f_big, FG,
           ease(t / 0.8))
    text_a(im, (170, 660), "Inside glass", f_sm, MUT, 1.0)
    text_a(im, (170, 336), "Air", f_sm, MUT, 1.0)
    ox, oy = 500, 600
    if t >= A[1]:
        dr.line([ox, oy, 640, 380], fill=GOLD, width=4)
        dr.line([640, 380, 830, 190], fill=CYAN, width=4)
    if t >= A[2]:
        dr.line([ox, oy, 760, 380], fill=GOLD, width=4)
        dr.line([760, 380, 1120, 380], fill=CYAN, width=4)
        text_a(im, (1130, 352), "90°", f_lab, CYAN, ease((t - A[2]) / 0.6),
               anchor="rm")
    if t >= A[3]:
        chips = [("Glass", "Critical angle about 42°"),
                 ("Water", "Critical angle about 49°"),
                 ("Diamond", "A mere 24°")]
        for i, (ttl, sub) in enumerate(chips):
            x = 90 + i * 400
            # chip row moved down off the headline line (y 96-184 sat
            # on the headline at y 84): y 200-288 clears the headline,
            # the "Air" label (y 336) and the glass block (y 380).
            _chip(im, dr, (x, 200, x + 360, 288), ttl, sub,
                  ease((t - A[3] - i * 0.5) / 0.6))
    if t >= A[5]:
        dr.line([ox, oy, 900, 380], fill=GOLD, width=4)
        dr.line([900, 380, 700, 590], fill=GOLD, width=4)
    w_tir = word_start(2, 6, 8)   # "total"
    if t >= w_tir:
        _chip(im, dr, (700, 470, 1120, 558), "Total internal reflection",
              "Every bit of it — perfectly", ease((t - w_tir) / 0.6))
    # band lines are end-gated: a line owns the y=610 baseline only
    # until the next line's anchor
    if A[7] <= t < A[8]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "No silvered mirror is this good — nothing is absorbed, nothing leaks",
                  ease((t - A[7]) / 0.6))
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "Engineers build on it everywhere",
                  ease((t - A[8]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    print("CLIPS DONE")
