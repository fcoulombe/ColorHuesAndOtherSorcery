"""Animated clips for Depth of Field — What is Depth of Field? (1280x720).

Created Dec 28, 2026 by the F-Number split (the parent's former
Beat 3, re-opened and re-closed, re-recorded whole), then the
CINEMATIC PLATE REDO the same day under the owner's redirect
("Can't you just use the cinematic?"): no bare Python ray-cast
scene. One photographic plate (the Dec 20 depth-of-field plate:
foreground pieces, subject bottle, bokeh horizon) carries the
whole beat, with a computed focus treatment composited INTO it:
defocus per column derived from the aperture (disc radius
proportional to pupil diameter times distance from the focus
column), so the f/2 melt and the f/16 sharpening are the single
photograph being stopped down. The thin-cone diagram stays
drawn over the scene for the cone sentence.

PIL + numpy + stdlib only (the Mac build must run this). The
plate is read through the PlateReader below. Text placement
follows doc-review/text-fix-patterns-2026-12-27.md.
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
TAIL_PAD = {}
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
# CINEMATIC PLATE REDO (Dec 28, 2026, owner redirect: "Can't you
# just use the cinematic?") — the bare Python ray-cast depth scene
# of the split pass is GONE. The sequence is ONE photographic
# plate (the F-Number episode's Dec 20 depth-of-field plate:
# foreground pieces, the subject bottle at the focus distance,
# bokeh horizon — dark, photographic, no people, no readable
# text) with a computed focus treatment composited INTO it: the
# defocus applied to the plate is derived per column from the
# aperture — disc radius proportional to pupil diameter
# (2 / f-number) times the column's distance from the focus
# column — so stopping down from f/2 to f/16 melts, then
# sharpens, the single photograph itself. The thin-cone diagram
# stays drawn over the scene for the cone sentence, as the
# script specifies. Narration, timings, text wording and anchors
# are unchanged; text placement follows
# doc-review/text-fix-patterns-2026-12-27.md (M1 gating, M2
# end-gated band lines, M5 one owner per bottom baseline).
# ==================================================================
def _f_at(t, A):
    """The episode's aperture over time: f/2 until the cone beat,
    stopping down across 'Stop from F two to F sixteen', f/16 after."""
    if t < A[5]:
        return 2.0
    if t < A[6]:
        u = ease((t - A[5]) / max(0.1, A[6] - A[5]))
        return 2.0 * (8.0 ** u)      # 2 -> 16 in log space
    return 16.0


_RW, _RH = 640, 360
_BLUR_LEVELS = [0.0, 1.5, 3.0, 6.0, 11.0, 18.0]   # half-res px radii
_FOCUS_X = 150.0        # half-res column of the subject bottle


def _dof_frame(t, A):
    """One frame of the photographic DoF plate with the computed
    aperture defocus composited in. The plate's own playhead is
    held in a gentle drift around its mid-focus moment (2.5 s), so
    the scene reads as one photograph; all focus change the
    viewer sees is the computed stopping-down."""
    from PIL import ImageFilter
    fnum = _f_at(t, A)
    pupil = 2.0 / fnum                       # 1.0 at f/2, 0.125 at f/16
    src = 2.5 + 1.1 * math.sin(t * 0.23)
    frame = _plate("plate-dof.mp4", tail_from=0.0).frame(src)
    small = frame.resize((_RW, _RH))
    # per-column disc radius from the thin-lens relation: radius
    # grows with pupil diameter and with distance (in depth, here
    # mapped across the frame: foreground pieces left of the
    # focus column, horizon to the right) from the focus column
    xs = np.arange(_RW, dtype=np.float32)
    diff = np.abs(xs - _FOCUS_X) / 260.0
    diff = np.where(xs < _FOCUS_X, diff * 0.9, diff)
    r_col = 18.0 * pupil * np.clip(diff, 0.0, 1.0)      # (_RW,)
    levels = []
    for r in _BLUR_LEVELS:
        if r <= 0.0:
            levels.append(np.asarray(small, dtype=np.float32))
        else:
            levels.append(np.asarray(
                small.filter(ImageFilter.GaussianBlur(r)),
                dtype=np.float32))
    # bracketing blend between blur levels (partition of unity)
    out = np.zeros((_RH, _RW, 3), dtype=np.float32)
    idx = np.clip(np.searchsorted(_BLUR_LEVELS, r_col) - 1, 0,
                  len(_BLUR_LEVELS) - 2)
    r0 = np.asarray(_BLUR_LEVELS, dtype=np.float32)[idx]
    r1 = np.asarray(_BLUR_LEVELS, dtype=np.float32)[idx + 1]
    frac = np.clip((r_col - r0) / np.maximum(r1 - r0, 1e-6), 0.0, 1.0)
    for i in range(len(_BLUR_LEVELS)):
        w0 = ((idx == i) * (1.0 - frac)).astype(np.float32)
        w1 = ((idx + 1 == i) * frac).astype(np.float32)
        w = (w0 + w1)[None, :, None]
        if w.max() > 0:
            out += levels[i] * w
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB") \
        .resize((W, H), Image.BICUBIC)
    if fnum > 8.0:
        # stopped down: a gentle unsharp so the f/16 frame reads
        # crisper than the plate's own shallow-focus native state
        from PIL import ImageFilter as _IF
        u = (fnum - 8.0) / 8.0
        sharp = img.filter(_IF.UnsharpMask(radius=2, percent=90,
                                           threshold=2))
        img = Image.blend(img, sharp, 0.55 * u)
    return img.convert("RGBA")


# ==================================================================
# BEAT 1 — Depth of Field: What the Aperture Does to Sharpness
# in Depth (the parent's former Beat 3, re-opened and re-closed)
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = _dof_frame(t, A)
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    _paste_top_band(im, ease(t / 0.8))
    if t < A[1]:
        text_a(im, (110, 84), "The aperture's price — and prize", f_big, FG,
               hdr_gate(t))
    elif t < A[4]:
        text_a(im, (110, 84), "Focus is a plane — one distance is perfectly sharp",
               f_big, FG, ease((t - A[1]) / 0.6))
    elif t < A[5]:
        text_a(im, (110, 84), "Close the pupil — the cone stays thin",
               f_big, FG, ease((t - A[4]) / 0.6))
    else:
        text_a(im, (110, 84), "From one sharp eye — to stones and horizon",
               f_big, FG, ease((t - A[5]) / 0.8))
    w_coc = word_start(1, 3, 5)   # "circle" (of confusion)
    if A[3] <= t < A[4] and t >= w_coc:
        _chip(im, dr, (800, 120, 1210, 208), "Circle of confusion",
              "The largest disc that still reads as a point",
              ease((t - w_coc) / 0.6))
    if A[4] <= t < A[5]:
        # thin-cone diagram over the plate it explains: a near
        # point's cone through the pupil, drawn from the same
        # similar triangles; the pupil gap animates shut across
        # the sentence and the disc on the sensor shrinks with it
        u = ease((t - A[4]) / max(0.1, A[5] - A[4]))
        panel_box(dr, [748, 318, 1212, 592])
        ax_y = 470
        src = (790, ax_y)               # near point, on the axis
        lens_x, sens_x = 960, 1168
        gap = 46 * (1.0 - 0.78 * u) + 6   # pupil half-gap, px
        dr.ellipse([src[0] - 6, src[1] - 6, src[0] + 6, src[1] + 6],
                   fill=GOLD)
        text_a(im, (766, 348), "A near point", f_sm, MUT, 1.0, anchor="lm")
        # lens cross-section: two arcs with the pupil gap between
        dr.arc([lens_x - 26, 348, lens_x + 26, 584], -70, 70,
               fill=FG, width=4)
        dr.arc([lens_x - 26, 348, lens_x + 26, 584], 110, 250,
               fill=FG, width=4)
        dr.line([lens_x, 348, lens_x, ax_y - gap], fill=(24, 24, 32),
                width=10)
        dr.line([lens_x, ax_y + gap, lens_x, 584], fill=(24, 24, 32),
                width=10)
        text_a(im, (lens_x, 330), "Pupil", f_sm, MUT, 1.0, anchor="mm")
        # cone: point -> pupil edges -> sensor; the disc on the
        # sensor is the cone's width where it lands
        top_edge = (lens_x, ax_y - gap)
        bot_edge = (lens_x, ax_y + gap)
        # ray from src through top edge, extended to the sensor
        def _at_x(p, q, x):
            s = (x - p[0]) / (q[0] - p[0])
            return (x, p[1] + (q[1] - p[1]) * s)
        hit_top = _at_x(src, top_edge, sens_x)
        hit_bot = _at_x(src, bot_edge, sens_x)
        dr.line([src, hit_top], fill=(250, 240, 200), width=3)
        dr.line([src, hit_bot], fill=(250, 240, 200), width=3)
        dr.line([sens_x, 348, sens_x, 584], fill=CYAN, width=3)
        text_a(im, (1158, 348), "Sensor", f_sm, CYAN, 1.0, anchor="rm")
        disc = abs(hit_bot[1] - hit_top[1])
        dr.line([sens_x, min(hit_top[1], hit_bot[1]), sens_x,
                 max(hit_top[1], hit_bot[1])], fill=(255, 120, 110), width=7)
        text_a(im, (980, 624), "A thin cone stays narrow — the disc stays small",
               f_sm, FG, ease((t - A[4] - 0.4) / 0.6), anchor="mm")
    # band lines end-gated: one owner per y=610 baseline
    if A[5] <= t < A[6]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 610, "Stop from f/2 to f/16 — a landscape sharp from foreground stones to horizon",
                  ease((t - A[5]) / 0.6))
    if A[6] <= t < A[7]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "Focal length, subject distance and sensor size turn this dial too",
                  ease((t - A[6]) / 0.6))
    if A[7] <= t < A[8]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "Every melted background, every endless landscape — this dial, turned",
                  ease((t - A[7]) / 0.6))
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "Sharpness itself is the f-number episode's remaining subject",
                  ease((t - A[8]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    print("CLIPS DONE")
