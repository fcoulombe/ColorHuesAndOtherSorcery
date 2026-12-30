"""Animated clips for the F-Number episode — What is an F-Number? (1280x720).

Split pass Dec 28, 2026 (beats 1, 2 and the former beat 4,
re-recorded whole), then the CINEMATIC PLATE REDO the same day
under the owner's redirect ("Can't you just use the cinematic?"):
no bare Python ray-traced sequences anywhere. Cinematic
photographic plates (the Dec 20 iris plate) carry the scene
beats; the concept is acted out by elements composited INTO the
plates, graded to match — the Ep1 register. Computed quantities
(pupil areas, sensor brightness, the Airy scale) are presented
photographically. Genuinely diagrammatic material (the root-two
ladder, the two-walls curve, the surface-loss sketch, the eye)
stays drawn:

  Beat 1 — the iris plate (f-number chip on its spoken word, the
  50 mm / 25 mm = f/2 band), then two photographic lens panels
  at f/4 (the 200 mm panel a 2x centre crop of the plate) with
  ray bundles and accumulating sensor patches composited over
  them, ending on the computed-equal brightness.
  Beat 2 — the drawn ladder f/1 to f/22 with the square-law
  lines and the root-two chip, the iris plate itself scrubbed
  through its closing travel walking the ladder, and the
  flood / trickle panels (the same plate, open vs stopped down
  and graded by the square-law factor).
  Beat 3 — the drawn two-walls curve; the computed Airy disk
  composited over the iris plate as the pupil shrinks; the
  surface-loss sketch, the T-stop chip, and the drawn eye.

PIL + numpy + stdlib only (the Mac build must run this). Plates
are read through the PlateReader below and ping-ponged so there
is no loop join. Text placement follows
doc-review/text-fix-patterns-2026-12-27.md.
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
TAIL_PAD = {2: 0.05}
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
# just use the cinematic?") — the bare Python ray-traced sequences
# of the split pass are GONE. Every sequence below is a cinematic
# photographic plate (the episode's Dec 20 iris / DoF plates, dark,
# photographic, no people, no readable text) carrying the scene,
# with the concept acted out by elements composited INTO the plate
# and graded to match — exactly the Ep1 / fleet register. Where a
# quantity is claimed (pupil areas, sensor brightness, the Airy
# scale) it is computed from the stated numbers, but it is
# PRESENTED photographically, never as a naked synthetic render.
# The genuinely diagrammatic material (the root-two ladder, the
# two-walls curve, the surface-loss sketch, the eye) stays drawn,
# per the standing craft rule. Narration, timings, text wording
# and anchors are unchanged from the split pass; text placement
# follows doc-review/text-fix-patterns-2026-12-27.md (M1 header
# gating, M2 end-gates, M5 one owner per bottom baseline).
# ==================================================================
_LADDER = ["f/1", "f/1.4", "f/2", "f/2.8", "f/4", "f/5.6", "f/8", "f/11",
           "f/16", "f/22"]


def _plate_rgba(name, src_t):
    return _plate(name, tail_from=0.0).frame(src_t).convert("RGBA")


def _grade(img, gain):
    """Multiply a plate frame by a brightness gain (graded to the
    plate, in place of any synthetic brightness assertion)."""
    if abs(gain - 1.0) < 0.01:
        return img
    a = np.asarray(img.convert("RGB")).astype(np.float32) * gain
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8),
                           "RGB").convert("RGBA")


def _flux_numbers():
    """The cancellation, computed from the spoken numbers: pupil
    areas from the stated diameters (25 mm and 50 mm at f/4), image
    areas in the ratio the narration states (2x tall, 2x wide =
    4x). Returns (pupil_a, pupil_b, brightness_a, brightness_b)
    with brightness normalised so the 100 mm lens reads 1.000."""
    pa_a = math.pi * 12.5 ** 2          # 25 mm pupil
    pa_b = math.pi * 25.0 ** 2          # 50 mm pupil = 4x the area
    img_a = pa_a                        # normalisation unit
    img_b = 4.0 * img_a                 # image 2x tall, 2x wide
    return pa_a, pa_b, pa_a / img_a, pa_b / img_b


def _ray_fan(im, cx, cy, t, alpha, n=9, reach=250, pulse_ph=0.0):
    """A bundle of light rays composited over a lens plate: gold
    lines converging into the pupil centre, with a travelling
    brightness pulse — drawn ON the photograph, graded warm, never
    a scene of its own."""
    if alpha <= 0:
        return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    odr = ImageDraw.Draw(ov)
    for i in range(n):
        u = i / max(1, n - 1) - 0.5
        y0 = cy + u * 2 * reach * 0.62
        x0 = cx - reach
        pulse = 0.75 + 0.35 * math.sin(t * 5.0 - abs(u) * 6.0 + pulse_ph)
        a = int(120 * alpha * pulse)
        odr.line([(x0, y0), (cx, cy)], fill=(255, 214, 90, a), width=3)
        odr.ellipse([cx - 5, cy - 5, cx + 5, cy + 5],
                    fill=(255, 230, 150, int(160 * alpha)))
    im.alpha_composite(ov)


def _sensor_patch(im, box, b):
    """The sensor's accumulated brightness as a warm patch
    composited low in a lens panel: fill brightness IS the
    computed sensor brightness b (0..1)."""
    dr = ImageDraw.Draw(im)
    fill = tuple(int(28 + 215 * b * c) for c in (1.0, 0.93, 0.78))
    dr.rounded_rectangle(box, 8, fill=fill + (255,),
                         outline=(200, 200, 210, 255), width=2)
    cx = (box[0] + box[2]) / 2
    cy = (box[1] + box[3]) / 2
    rr = max(5.0, (box[3] - box[1]) * 0.22)
    dr.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=fill + (255,))


# ==================================================================
# BEAT 1 — A Ratio, Because Brightness Is a Ratio
# ==================================================================
def beat1(t):
    A = anchors(1)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[4]:
        # ---- photographic iris plate, the f-number chip on its
        # spoken word, the 50 mm / 25 mm = f/2 band ----
        im = _plate_rgba("plate-aperture.mp4", _pingpong(t, 0.45))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "The f-number — a ratio", f_big, FG, hdr_gate(t))
        w_fn = word_start(1, 0, 5)   # "F" (of F number)
        if t >= w_fn and hdr_gate(t, 0.6) > 0:
            _chip(im, dr, (800, 120, 1200, 208), "f-number",
                  "Focal length ÷ entrance pupil diameter",
                  ease((t - w_fn) / 0.6) * hdr_gate(t, 0.6))
        if A[1] <= t < A[2]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "50 mm of focal length behind a 25 mm opening is an f/2 lens",
                      ease((t - A[1]) / 0.6))
        if t >= A[2]:
            _paste_band(im, ease((t - A[2]) / 0.6))
            _band_fit(im, 610, "Why report a ratio? Size alone says nothing about the photograph",
                      ease((t - A[2]) / 0.6))
        return im
    # ---- two photographic lens plates at f/4: the same iris plate
    # in two panels; the 200 mm panel is a 2x centre crop of the
    # plate (its image really is twice as tall and twice as wide).
    # Ray bundles and sensor patches are composited over the
    # plates; the patches accumulate flux / image-area and end at
    # the computed-equal brightness. ----
    im = Image.new("RGBA", (W, H), BG + (255,))
    src = 3.2 + 0.3 * math.sin(t * 0.5)     # mid-opening: the f/4 moment
    plate = _plate_rgba("plate-aperture.mp4", src)
    left = plate.resize((588, 380))
    crop = plate.crop((320, 180, 960, 540)).resize((588, 380))
    im.alpha_composite(left, (36, 150))
    im.alpha_composite(crop, (656, 150))
    dr = ImageDraw.Draw(im)
    for box in ((36, 150, 624, 530), (656, 150, 1244, 530)):
        dr.rounded_rectangle(box, 10, outline=EDGE, width=2)
    u_acc = ease((t - A[5]) / max(0.1, A[8] - A[5])) if t >= A[5] else 0.0
    _pa_a, _pa_b, br_a, br_b = _flux_numbers()
    b_a = 0.85 * u_acc * br_a
    b_b = 0.85 * u_acc * br_b
    _ray_fan(im, 330, 340, t, 0.55 + 0.45 * u_acc, n=9, reach=270)
    _ray_fan(im, 950, 340, t, 0.55 + 0.45 * u_acc, n=17, reach=270,
             pulse_ph=1.3)
    _sensor_patch(im, (240, 486, 420, 522), b_a)
    _sensor_patch(im, (860, 486, 1040, 522), b_b)
    # dark shade low in each panel so the pupil captions stay
    # legible over the plate's bright bokeh
    prof = np.zeros(H, dtype=np.float32)
    prof[428:475] = np.linspace(0, 105, 47)
    prof[475:531] = 105
    sharr = np.zeros((H, W, 4), dtype=np.uint8)
    sharr[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    shade = Image.fromarray(sharr, "RGBA")
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rectangle([36, 428, 624, 530], fill=255)
    ImageDraw.Draw(mask).rectangle([656, 428, 1244, 530], fill=255)
    shade.putalpha(Image.composite(shade.split()[3], Image.new("L", (W, H), 0), mask))
    im.alpha_composite(shade)
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[4]) / 0.8))
    if t >= A[11]:
        # the band backdrop is pasted BEFORE the panel captions so
        # it never dims them; the band line itself is drawn last
        # in this block and still owns the y=610 baseline alone
        _paste_band(im, ease((t - A[11]) / 0.6))
    text_a(im, (110, 84), "Watch two lenses gather light", f_big, FG,
           ease((t - A[4]) / 0.6))
    if t >= A[5]:
        text_a(im, (330, 562), "100 mm at f/4", f_lab, FG,
               ease((t - A[5]) / 0.6), anchor="mm")
        text_a(im, (330, 468), "Pupil 25 mm wide", f_sm, FG,
               ease((t - A[5]) / 0.6), anchor="mm")
    if t >= A[6]:
        text_a(im, (950, 562), "200 mm at f/4", f_lab, FG,
               ease((t - A[6]) / 0.6), anchor="mm")
        text_a(im, (950, 468), "Pupil 50 mm — four times the area",
               f_sm, FG, ease((t - A[6]) / 0.6), anchor="mm")
    if A[7] <= t < A[9]:
        text_a(im, (940, 640), "Image 2× tall, 2× wide — four times the sensor",
               f_sm, CYAN, ease((t - A[7]) / 0.6), anchor="mm")
    if A[8] <= t < A[11]:
        text_a(im, (640, 600), "The two effects cancel exactly", f_lab, GOLD,
               ease((t - A[8]) / 0.6), anchor="mm")
    if A[9] <= t < A[11]:
        text_a(im, (W / 2, 648), "Same f-number, same brightness on the sensor — any focal length",
               f_lab, FG, ease((t - A[9]) / 0.6), anchor="mm")
    if t >= A[10]:
        _chip(im, dr, (800, 120, 1200, 208), "Measured equal",
              f"Sensor brightness {br_a:.3f} vs {br_b:.3f}",
              ease((t - A[10]) / 0.6))
    if t >= A[11]:
        _band_fit(im, 610, "f/2.8 is f/2.8 — on a phone, a portrait lens, or a telescope",
                  ease((t - A[11]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — The Ladder of Square Roots of Two
# ==================================================================
_THIRDS = [1.4, 1.6, 1.8, 2.0, 2.2, 2.5, 2.8, 3.2, 3.6, 4.0, 4.5, 5.0,
           5.6, 6.3, 7.1, 8.0, 9.0, 10.0, 11.0]


def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[4]:
        text_a(im, (110, 84), "The numbers on the aperture ring", f_big, FG,
               hdr_gate(t))
        for i, lab in enumerate(_LADDER):
            x = 105 + i * 118
            a = ease((t - i * 0.35) / 0.6)
            if a <= 0:
                continue
            dr.rounded_rectangle([x, 300, x + 104, 356], 8,
                                 fill=mix(BG, (58, 74, 96), a),
                                 outline=mix(BG, EDGE, a), width=2)
            text_a(im, (x + 52, 328), lab, f_lab, FG, a, anchor="mm")
        if t >= A[1]:
            text_a(im, (240, 480), "Brightness falls with the SQUARE of the f-number",
                   f_lab, GOLD, ease((t - A[1]) / 0.6))
            text_a(im, (240, 530), "Double the f-number — four times dimmer, not two",
                   f_sm, MUT, ease((t - A[1] - 0.4) / 0.6))
        w_root = word_start(2, 2, 25)   # "square" (root of two), DISPLAY index
        if t >= w_root:
            _chip(im, dr, (800, 96, 1200, 184), "√2 ≈ 1.41",
                  "Each stop shrinks the diameter by root two",
                  ease((t - w_root) / 0.6))
        if t >= A[3]:
            _paste_band(im, ease((t - A[3]) / 0.6))
            _band_fit(im, 610, "Rounded powers of root two — the ring's strange sequence falls out",
                      ease((t - A[3]) / 0.6))
        return im
    if t < A[5]:
        # ---- the photographic iris plate itself, scrubbed through
        # its own closing travel (the plate opens 0-5 s, closes
        # 5-10 s; 5.2 s = wide open, 9.5 s = nearly shut) as the
        # spoken f-number climbs the third-stop ladder ----
        u = clamp((t - A[4]) / max(0.1, A[5] - A[4]))
        fi = u * (len(_THIRDS) - 1)
        fnum = _THIRDS[min(len(_THIRDS) - 1, int(fi))]
        src = 5.2 + 4.3 * ease(u)
        im = _plate_rgba("plate-aperture.mp4", src)
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[4]) / 0.8))
        text_a(im, (110, 84), "The iris walks the ladder", f_big, FG,
               ease((t - A[4]) / 0.8))
        _chip(im, dr, (950, 120, 1210, 208), f"f/{fnum:g}",
              "Third-stop steps", 0.95)
        _paste_band(im, ease((t - A[4]) / 0.6))
        _band_fit(im, 610, "A ring of overlapping blades — modern cameras subdivide the climb into third-stops",
                  ease((t - A[4]) / 0.6))
        return im
    # ---- flood vs trickle: the same photographic plate twice —
    # wide open and bright above, stopped down and graded dim
    # below by the computed square-law factor (1.4/16)^2 ----
    im = Image.new("RGBA", (W, H), BG + (255,))
    top = _plate_rgba("plate-aperture.mp4", 4.8) \
        .crop((0, 224, 1280, 496)).resize((1060, 225))
    # presentation grade for the trickle panel: the square-law
    # factor (1.4/16)^2 ~ 0.008 would crush the photograph to
    # black; 0.45 keeps the stopped-down hole legible while the
    # panel still reads far dimmer than the flood above it
    bot = _grade(_plate_rgba("plate-aperture.mp4", 9.3), 0.45) \
        .crop((0, 242, 1280, 478)).resize((1060, 195))
    im.alpha_composite(top, (110, 150))
    im.alpha_composite(bot, (110, 425))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([110, 150, 1170, 375], 10, outline=EDGE, width=2)
    dr.rounded_rectangle([110, 425, 1170, 620], 10, outline=EDGE, width=2)
    text_a(im, (110, 84), "Fix the direction of travel", f_big, FG,
           ease((t - A[5]) / 0.6))
    text_a(im, (640, 402), "Small f-number — a flood of light",
           f_lab, FG, ease((t - A[5]) / 0.6), anchor="mm")
    text_a(im, (640, 652), "Large f-number — a trickle",
           f_lab, FG, ease((t - A[5]) / 0.6), anchor="mm")
    return im


# ==================================================================
# BEAT 3 — Two Walls, and the Tax the Glass Collects
# (the parent's former Beat 4; the two-walls curve stays drawn —
# genuinely diagrammatic — while the Airy disk is a computed
# diffraction pattern composited OVER the photographic iris plate
# as the pupil shrinks)
# ==================================================================
def _j1(x):
    """Bessel J1 via its power series (numpy, |x| < ~18)."""
    x = np.asarray(x, np.float64)
    term = x / 2.0
    out = term.copy()
    k = 1
    while k <= 14:
        term = term * (-(x * x) / 4.0) / (k * (k + 1))
        out = out + term
        k += 1
    return out


_AIRY_CACHE = {}


def _airy_panel(rp_frac):
    """Airy intensity pattern for pupil fraction rp_frac (1 = wide).
    Pattern scale ∝ 1/rp: as the pupil shrinks the disk grows."""
    key = round(rp_frac, 2)
    if key in _AIRY_CACHE:
        return _AIRY_CACHE[key]
    n = 220
    yy, xx = np.mgrid[-n // 2:n // 2, -n // 2:n // 2].astype(np.float64)
    r = np.sqrt(xx * xx + yy * yy) / (n / 2)     # 0..~1.41
    x = r * 9.0 * (0.35 / max(rp_frac, 0.05))
    inten = np.ones_like(x)
    nz = x > 1e-6
    inten[nz] = (2 * _j1(x[nz]) / x[nz]) ** 2
    img = np.clip(inten, 0, 1) ** 0.45
    arr = np.zeros((n, n, 3), np.uint8)
    arr[..., 0] = (img * 255).astype(np.uint8)
    arr[..., 1] = (img * 225).astype(np.uint8)
    arr[..., 2] = (img * 180).astype(np.uint8)
    pil = Image.fromarray(arr, "RGB")
    _AIRY_CACHE[key] = pil
    return pil


def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[6]:
        if A[4] <= t < A[5]:
            # ---- computed Airy disk composited over the
            # photographic iris plate: the plate is scrubbed
            # through its closing travel as the pupil shrinks and
            # the diffraction disk grows over the photograph ----
            u = clamp((t - A[4]) / max(0.1, A[5] - A[4]))
            rp_frac = 1.0 - 0.72 * u          # pupil shrinks
            src = 4.4 - 3.2 * u               # plate: open -> stopped down
            im = _grade(_plate_rgba("plate-aperture.mp4", src), 0.82)
            dr = ImageDraw.Draw(im)
            _paste_top_band(im, ease((t - A[4]) / 0.8))
            text_a(im, (110, 84), "Sharpness lives between two walls",
                   f_big, FG, ease((t - A[4]) / 0.6))
            # the gold ring tracks the plate's OWN aperture hole
            # (centre 640,362; ~215 px open, ~95 px stopped down)
            pupil_r = int(92 + 158 * math.sin(math.pi * src / 10.0) ** 1.2)
            # the computed Airy pattern composited on the pupil
            # centre, over a dark backing disc so its rings read
            # against the plate's bright bokeh; it grows as the
            # pupil (and rp_frac) shrinks
            asz = int(150 + 120 * (1.0 - rp_frac) / 0.72)
            back = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(back).ellipse(
                [640 - asz // 2, 362 - asz // 2, 640 + asz // 2,
                 362 + asz // 2], fill=(0, 0, 0, 120))
            from PIL import ImageFilter as _IF2
            back = back.filter(_IF2.GaussianBlur(14))
            # rescale alpha after blur (blur spreads it): peak ~50
            im.alpha_composite(back)
            airy = _airy_panel(rp_frac).resize((asz, asz))
            aa = np.asarray(airy.convert("L")).astype(np.float32)
            yy, xx = np.mgrid[0:asz, 0:asz].astype(np.float32)
            rr = np.sqrt((xx - asz / 2) ** 2 + (yy - asz / 2) ** 2) / (asz / 2)
            aa *= np.clip((1.0 - rr) / 0.25, 0.0, 1.0)
            airy_rgba = airy.convert("RGBA")
            airy_rgba.putalpha(Image.fromarray(aa.astype(np.uint8), "L"))
            im.alpha_composite(airy_rgba, (640 - asz // 2, 362 - asz // 2))
            dr = ImageDraw.Draw(im)
            dr.ellipse([640 - pupil_r, 362 - pupil_r, 640 + pupil_r,
                        362 + pupil_r], outline=GOLD, width=3)
            text_a(im, (430, 624), "The pupil shrinks", f_sm, FG, 1.0,
                   anchor="mm")
            text_a(im, (850, 624), "The disk grows", f_sm, FG, 1.0,
                   anchor="mm")
            text_a(im, (640, 148), "A point, spread by diffraction",
                   f_lab, FG, ease((t - A[4]) / 0.6), anchor="mm")
            return im
        text_a(im, (110, 84), "Sharpness lives between two walls", f_big, FG,
               hdr_gate(t))
        x0, x1, y0, y1 = 220, 1060, 520, 200
        dr.line([x0, y0, x1, y0], fill=MUT, width=2)
        dr.line([x0, y0, x0, y1], fill=MUT, width=2)
        pts = []
        for i in range(81):
            u = i / 80
            v = math.exp(-((u - 0.45) ** 2) / 0.05)
            pts.append((x0 + (x1 - x0) * u, y0 - (y0 - y1) * v))
        dr.line(pts, fill=GOLD, width=4)
        for i, lab in enumerate(_LADDER):
            x = x0 + (x1 - x0) * i / 9
            text_a(im, (x, y0 + 26), lab, f_sm, MUT, 1.0, anchor="mm")
        if t >= A[1]:
            text_a(im, (300, 190), "Aberrations — soft wide open", f_lab,
                   (255, 120, 110), ease((t - A[1]) / 0.6), anchor="mm")
        if t >= A[3]:
            text_a(im, (1010, 190), "Diffraction — Episode 35's tax", f_lab,
                   (255, 120, 110), ease((t - A[3]) / 0.6), anchor="mm")
        if t >= A[5]:
            sx0 = x0 + (x1 - x0) * 5 / 9; sx1 = x0 + (x1 - x0) * 6 / 9
            dr.rectangle([sx0, y1 - 30, sx1, y0], outline=GREEN, width=3)
            text_a(im, ((sx0 + sx1) / 2, y1 - 58), "The sweet spot", f_lab, GREEN,
                   ease((t - A[5]) / 0.6), anchor="mm")
            _paste_band(im, ease((t - A[5]) / 0.6))
            _band_fit(im, 610, "For modern lenses, the sweet spot sits near f/5.6 to f/8",
                      ease((t - A[5]) / 0.6))
        return im
    if t < A[8]:
        text_a(im, (110, 84), "The glass keeps its few percent", f_big, FG,
               ease((t - A[6]) / 0.6))
        dr.ellipse([440, 180, 840, 540], outline=FG, width=3)
        dr.ellipse([490, 180, 890, 540], outline=MUT, width=2)
        dr.line([140, 300, 500, 330], fill=(250, 240, 200), width=4)
        dr.line([500, 330, 240, 210], fill=(255, 120, 110), width=3)
        dr.line([560, 350, 1140, 390], fill=(250, 240, 200), width=4)
        text_a(im, (250, 168), "Reflected away — a few percent per surface",
               f_sm, (255, 120, 110), ease((t - A[6]) / 0.6))
        if t >= A[7]:
            _paste_band(im, ease((t - A[7]) / 0.6))
            _band_fit(im, 610, "Episode 31's four percent — Episode 49's coatings fight it toward one",
                      ease((t - A[7]) / 0.6))
        return im
    if t < A[10]:
        text_a(im, (110, 84), "The corrected number cinema wears", f_big, FG,
               ease((t - A[8]) / 0.6))
        w_tstop = word_start(3, 8, 7)   # "T-stop"
        if t >= w_tstop:
            _chip(im, dr, (830, 120, 1200, 208), "T-stop",
                  "f-number ÷ the square root of transmittance",
                  ease((t - w_tstop) / 0.6))
        if t >= A[9]:
            _paste_band(im, ease((t - A[9]) / 0.6))
            _band_fit(im, 610, "An f/2 lens passing three quarters of its light is a T2.3",
                      ease((t - A[9]) / 0.6))
        return im
    # ---- the eye ----
    text_a(im, (110, 84), "Your own eye runs the same system", f_big, FG,
           ease((t - A[10]) / 0.6))
    dr.ellipse([440, 160, 840, 560], outline=FG, width=3)
    pr_ = 90 - 55 * (0.5 + 0.5 * math.sin((t - A[10]) * 0.9))
    dr.ellipse([640 - 110, 360 - 110, 640 + 110, 360 + 110], fill=(70, 90, 140))
    dr.ellipse([640 - pr_, 360 - pr_, 640 + pr_, 360 + pr_], fill=(8, 8, 10))
    text_a(im, (W / 2, 620), "About f/2 in the dark — about f/8 in bright sun",
           f_lab, FG, ease((t - A[10] - 0.4) / 0.6), anchor="mm")
    if t >= A[11]:
        text_a(im, (W / 2, 668), "The pupil is the original aperture", f_big,
               GOLD, ease((t - A[11]) / 0.7), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    print("CLIPS DONE")
