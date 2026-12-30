"""Animated clips for the Exposure episode — What is Exposure? (1280x720).

Created Dec 20, 2026, from the owner-approved script draft of the
same day (Ep52 of the 101-episode order). Four beats rendered at
FULL segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.
Cinematic plates carry the scene beats per the owner's Dec 14,
2026 cinematic-first ruling; programmatic overlays carry the
information; the product bars, the stop ladder, the EV ladder
and the range-placement diagram are genuinely diagrammatic and
stay drawn:

  Beat 1 — the tripod-at-dusk plate (exposure chip on the
  spoken lux-seconds), then the drawn brightness x time bars
  trading places under the same product, reciprocity chip.
  Beat 2 — the drawn stop ladder (doubling rungs), the two
  honest controls (aperture iris / shutter sweep, the 1/500
  vs 1/125 band), and the two price panels.
  Beat 3 — the drawn EV ladder (EV 0 = f/1 for one second),
  the snow plate for EV 15 / 14 / 13, the dusk plate darkened
  for the indoor span — EV 5 to 7 as a span, per the draft.
  Beat 4 — ISO chips doubling, the mostly-amplification band
  (the draft's hedge kept), the noise panel filling with
  speckle, and the placement diagram: the sensor's range
  sliding inside the scene's wider span.

PIL + numpy + stdlib only (the Mac build must run this). Plates
are read through the PlateReader below and ping-ponged so there
is no loop join.

TRIM + 3D REWORK (Dec 28, 2026, per
files/doc-review/cameras-trim-proposals-2026-12-28.md): narration
trimmed 803 -> 616 words, all four beats re-recorded; sentence
anchors remapped to the trimmed sentence order in every beat.
Deleted-sentence visuals removed: Beat 3's EV 14 / EV 13 rung
chip and Beat 4's mostly-amplification band. 3D conversions:
Beat 1 opens on a genuine 3D camera rig at dusk (physical iris,
sensor planes) where two equivalent exposures accumulate the
same computed charge by two routes; Beat 2's iris and shutter
sweep are that rig's physical iris (area-doubling) and curtain;
Beat 4's placement diagram is a 3D scene span sliding against
the sensor's rendered range frame. The product bars and both
ladders stay drawn (genuinely diagrammatic).

CINEMATIC REDO (Dec 28, 2026, owner redirect — "Can't you just
use the cinematic?"): the three synthetic 3D conversions above
are REPLACED by the Ep1 register — cinematic photographic
plates as the base, the concept composited into the plate,
graded to match. Beat 1's opening is the dusk camera plate
(plate-camera.mp4, this folder's own Dec 20 plate) with the
two equivalent routes composited over it as sensor-accumulation
panels: each panel's iris hole and per-cell fill are COMPUTED
(iris area ratio = duration ratio; charge = brightness x time,
equal totals by construction, read off the fill). Beat 2's two
controls are photographic insets over the darkened dusk plate:
the aperture inset is the fleet's photographic iris plate
(plate-aperture.mp4, from f-number) whose own iris opens
through the grow window, ringed by a computed gold ring whose
radius grows x sqrt(2) (one stop = area x 2); the shutter
inset is a crop of the dusk plate's light trails behind a
composited curtain that uncovers it as the duration doubles.
Beat 4's placement is the dusk plate itself — a real wide-span
scene (crushed rock shadows to blown trail highlights) — with
the sensor's range composited as a sliding gold frame: plate
outside the frame is graded crushed (left) / blown (right),
inside it holds. No bare synthetic renders remain; the product
bars and both ladders stay drawn (genuinely diagrammatic).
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
def _font(name):
    """Bundled copy first (identical bytes on the VM and the Mac,
    so text renders the same on both), then the system location."""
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
TAIL_PAD = {1: 0.30, 2: 0.21, 3: 0.25}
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


# ---- text-fix patterns (Dec 27, 2026; doc:
# files/doc-review/text-fix-patterns-2026-12-27.md) ----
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
    """Shrink-to-fit (mirrors reflection's _chip helper, Dec 27,
    2026): step the font down until the text fits max_w."""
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
    # shrink-to-fit: title/sub never wider than the box (pattern M6)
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
# CINEMATIC PLATE COMPOSITES (Dec 28, 2026 redo — the Ep1
# register: photographic plates as the base, the concept
# composited into the plate and graded to match; anything
# computed is computed for real and composited IN, never shown
# as a naked synthetic render). PIL + numpy + stdlib only.
# ==================================================================
def _text_s(im, xy, text, font, fill, alpha=1.0, anchor=None):
    """text_a with a soft black shadow pass — for text that sits
    directly on photographic plate footage."""
    if alpha <= 0:
        return
    text_a(im, (xy[0] + 2, xy[1] + 2), text, font, (0, 0, 0),
           alpha * 0.65, anchor=anchor)
    text_a(im, xy, text, font, fill, alpha, anchor=anchor)


def _accum_panel(im, dr, cx, r_hole, charge):
    """One equivalent-exposure route, composited over the dusk
    plate: a photographic-style sensor panel (340x118, centred at
    cx, y 430..548) carrying an iris glyph at its left — a dark
    disc whose hole radius r_hole encodes the route's aperture
    AREA — and an 8x3 photosite grid whose cells fill with the
    route's accumulated charge. The fill is computed, not drawn
    to taste: cell luminance = charge x a fixed per-cell
    sensitivity (the same pattern on both routes, so equal
    charges read equal)."""
    x0, x1, y0, y1 = cx - 170, cx + 170, 430, 548
    panel_box(dr, [x0, y0, x1, y1], fill=(10, 11, 16), edge=EDGE)
    # iris glyph: barrel disc + blade chords + computed hole
    icx, icy, irad = x0 + 62, (y0 + y1) // 2, 40
    dr.ellipse([icx - irad, icy - irad, icx + irad, icy + irad],
               fill=(38, 40, 50), outline=(110, 114, 130), width=2)
    for i in range(6):
        a = math.radians(i * 60 + 24)
        px, py = icx + r_hole * math.cos(a), icy + r_hole * math.sin(a)
        tx, ty = -math.sin(a), math.cos(a)
        L = irad * math.sqrt(max(0.05, 1.0 - (r_hole / irad) ** 2)) * 0.98
        dr.line([(px - tx * L, py - ty * L), (px + tx * L, py + ty * L)],
                fill=(128, 132, 148), width=2)
    dr.ellipse([icx - r_hole, icy - r_hole, icx + r_hole, icy + r_hole],
               fill=(216, 178, 110))
    # photosite grid: charge x fixed sensitivity pattern
    rng = np.random.default_rng(55)
    sens = 0.82 + 0.36 * rng.random((3, 8))
    gx0, gx1, gy0, gy1 = x0 + 122, x1 - 16, y0 + 16, y1 - 16
    cw, chh = (gx1 - gx0) / 8.0, (gy1 - gy0) / 3.0
    for r_ in range(3):
        for c_ in range(8):
            q = clamp(charge * sens[r_, c_])
            col = mix((16, 20, 30), (255, 216, 145), q)
            dr.rectangle([gx0 + c_ * cw + 1.5, gy0 + r_ * chh + 1.5,
                          gx0 + (c_ + 1) * cw - 1.5, gy0 + (r_ + 1) * chh - 1.5],
                         fill=col)


# The aperture plate (plate-aperture.mp4, the fleet's photographic
# iris close-up) opens its own iris over its first ~5 s (measured
# warm-hole area: ~23k px at 1 s, ~106k at 3 s, ~186k at 5 s) and
# closes it again by 9 s (~15k). Beat 2's grow window plays the
# opening stretch 2.4 s -> 4.4 s, across which the hole's area
# roughly doubles — one stop — while the gold ring composited
# over it states the computed value exactly: r x sqrt(2).
def _aperture_frame(grow, drift):
    src_t = 2.4 + 2.0 * grow + drift
    return _plate("plate-aperture.mp4", tail_from=0.0).frame(src_t)


def _iris_inset(im, grow, drift):
    """The aperture inset inside beat 2's left panel: a circular
    crop of the photographic iris plate, masked into the panel,
    with the computed one-stop ring over it."""
    fr = _aperture_frame(grow, drift).convert("RGB")
    crop = fr.crop((340, 60, 940, 660)).resize((200, 200), Image.BICUBIC)
    mask = Image.new("L", (200, 200), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 200, 200], fill=255)
    im.paste(crop.convert("RGBA"), (250, 222), mask)
    dr = ImageDraw.Draw(im)
    dr.ellipse([250, 222, 450, 422], outline=EDGE, width=2)
    r_ring = 55.0 * (2 ** (0.5 * grow))
    dr.ellipse([350 - r_ring, 322 - r_ring, 350 + r_ring, 322 + r_ring],
               outline=GOLD, width=3)


def _curtain_inset(im, sweep):
    """The shutter inset inside beat 2's right panel: a crop of
    the dusk plate's light trails (a real long exposure) on a
    sensor rectangle, uncovered from the top as the composited
    curtain sweeps down; the covered part sits at 12% brightness,
    the uncovered part at full — charge lands where the curtain
    has passed."""
    fr = _plate("plate-camera.mp4", tail_from=0.0).frame(4.0).convert("RGB")
    crop = fr.crop((700, 290, 1270, 620)).resize((436, 204), Image.BICUBIC)
    arr = np.asarray(crop).astype(np.float32)
    cut = int(round((1.0 - sweep) * 204))
    if cut > 0:
        arr[:cut] *= 0.12
    im.paste(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8),
                             "RGB").convert("RGBA"), (712, 218))
    dr = ImageDraw.Draw(im)
    if cut > 0:
        # the covered part reads as a curtain, not a void: faint
        # horizontal slats across it, and its leading edge lit
        for sy in range(218 + 26, 218 + cut, 26):
            dr.line([712, sy, 1148, sy], fill=(52, 54, 66), width=2)
        ey = 218 + cut if cut < 204 else 422
        dr.line([712, ey, 1148, ey], fill=(235, 235, 240), width=3)
    dr.rectangle([712, 218, 1148, 422], outline=EDGE, width=2)



# ==================================================================
# BEAT 1 — The Definition Is One Line; the Craft Is the Rest
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        # ---- CINEMATIC OPENING (Dec 28, 2026 redo): the episode's
        # own dusk plate — a camera on a tripod over a city's light
        # trails — carries the scene; the two equivalent exposures
        # are composited over it as sensor-accumulation panels.
        # Route A is bright and brief (wide iris hole, 38% of the
        # scene's time); route B is dim and long (iris AREA x 0.38,
        # the full time). Charge = brightness x time by
        # construction, so both panels reach the same total —
        # read off the fill.
        pr = _plate("plate-camera.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        D = A[2]
        u = clamp(t / D)
        dur_ratio = 0.38
        r_a = 20.0
        r_b = r_a * math.sqrt(dur_ratio)   # area ratio = duration ratio
        ch_a = clamp(u / dur_ratio)       # bright route finishes early
        ch_b = u                          # dim route uses the whole time
        _accum_panel(im, dr, 413, r_a, ch_a)
        _accum_panel(im, dr, 867, r_b, ch_b)
        dr = ImageDraw.Draw(im)
        _text_s(im, (413, 570), "Bright — short time", f_sm, FG, 1.0, anchor="mm")
        _text_s(im, (867, 570), "Dim — long time", f_sm, FG, 1.0, anchor="mm")
        if u > 0.86:
            _text_s(im, (640, 150), "Same total charge", f_lab, GOLD,
                    ease((u - 0.86) / 0.10), anchor="mm")
        _paste_top_band(im, ease(t / 0.8))
        # header-gated: the beat's header pill owns y 26..130 until
        # 2.9 s (pattern M1)
        text_a(im, (110, 84), "Exposure — brightness × time", f_big, FG,
               hdr_gate(t))
        w_lux = word_start(1, 0, 37)   # "lux-seconds" (trimmed S1)
        if t >= w_lux:
            _chip(im, dr, (810, 120, 1200, 208), "Exposure",
                  "Measured in lux-seconds", ease((t - w_lux) / 0.6))
        # band lines are end-gated (pattern M2); the deleted S3's
        # band line ("Start with the shape of the bargain") is gone
        # with its sentence — S2's line is the scene's last line
        if t >= A[1]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "How a photographer buys that amount of light — and what each way of paying costs",
                      ease((t - A[1]) / 0.6))
        return im
    # ---- the product: two bars trading places ----
    text_a(im, (110, 84), "The product is all that matters", f_big, FG,
           ease((t - A[2]) / 0.6))
    u = 0.0
    if t >= A[3]:
        u = ease((t - A[3]) / max(0.1, (A[4] - A[3])))
    bh = 300 - 180 * u; th = 120 + 180 * u
    dr.rectangle([330, 480 - bh, 470, 480], fill=mix(BG, GOLD, 0.85))
    dr.rectangle([560, 480 - th, 700, 480], fill=mix(BG, CYAN, 0.85))
    dr.line([240, 480, 1040, 480], fill=MUT, width=2)
    text_a(im, (400, 520), "Brightness", f_lab, FG, 1.0, anchor="mm")
    text_a(im, (630, 520), "Time", f_lab, FG, 1.0, anchor="mm")
    text_a(im, (880, 380), "Brightness × time — the same exposure", f_lab, FG,
           ease((t - A[2] - 0.5) / 0.6), anchor="mm")
    w_rec = word_start(1, 4, 4)   # "reciprocity" (trimmed beat: sentence 5)
    if t >= w_rec:
        _chip(im, dr, (830, 96, 1200, 184), "Reciprocity",
              "A family of equivalent settings", ease((t - w_rec) / 0.6))
    if t >= A[5]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 610, "But the rungs are not free — each control charges in a different currency",
                  ease((t - A[5]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — Stops, and the Two Honest Controls
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[1]:
        text_a(im, (110, 84), "The stop — a doubling, or a halving", f_big, FG,
               hdr_gate(t))
        for i in range(5):
            x = 260 + i * 170
            hgt = 60 + i * 62
            dr.rectangle([x, 500 - hgt, x + 110, 500], fill=mix(BG, GOLD, 0.35 + 0.13 * i))
            text_a(im, (x + 55, 530), f"{2 ** i}×", f_lab, FG, 1.0, anchor="mm")
            if i == 4:
                # the top rung's above-bar label sat centred on the
                # Stop chip's bottom edge (chip 880..1200 x 96..184):
                # place it left of the bar instead (pattern M3)
                text_a(im, (x - 14, 500 - hgt + 52), "+1 stop", f_sm, MUT,
                       1.0, anchor="rm")
            elif i:
                text_a(im, (x - 28, 500 - hgt - 10), "+1 stop", f_sm, MUT, 1.0,
                       anchor="mm")
        w_stop = word_start(2, 0, 8)   # "stop"
        if t >= w_stop:
            # the chip's word anchor (2.28 s) falls inside the header
            # window: header-gate its fade too (pattern M1)
            _chip(im, dr, (880, 96, 1200, 184), "Stop",
                  "One stop = twice the light",
                  ease((t - w_stop) / 0.6) * hdr_gate(t, 0.6))
        return im
    if t < A[5]:
        # ---- CINEMATIC CONVERSION (Dec 28, 2026 redo): the two
        # honest controls as photographic insets over the dusk
        # plate, darkened. Left: the fleet's photographic iris
        # plate, its own iris opening through the grow window,
        # ringed by the computed one-stop ring (r x sqrt(2) =
        # area x 2). Right: the dusk plate's light trails on a
        # sensor rectangle, uncovered by a composited curtain as
        # the duration doubles — charge lands where it has passed.
        pr = _plate("plate-camera.mp4", tail_from=0.0)
        base = pr.frame(_pingpong(t, 0.45)).convert("RGB")
        arr = np.asarray(base).astype(np.float32) * 0.32
        im.paste(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8),
                                 "RGB").convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        panel_box(dr, [110, 160, 590, 480], fill=(12, 12, 17))
        panel_box(dr, [690, 160, 1170, 480], fill=(12, 12, 17))
        grow = ease((t - A[2]) / 1.2) if t >= A[2] else 0.0
        drift = clamp((t - A[2] - 1.2) * 0.02) if t >= A[2] else 0.0
        _iris_inset(im, grow, min(drift, 0.35))
        sweep = ease((t - A[3]) / 1.2) if t >= A[3] else 0.0
        _curtain_inset(im, sweep)
        dr = ImageDraw.Draw(im)
        text_a(im, (350, 200), "Aperture — the rate", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (350, 440), "One stop open — twice the light per second",
               f_sm, MUT, 1.0, anchor="mm")
        text_a(im, (930, 200), "Shutter — the duration", f_lab, FG, 1.0,
               anchor="mm")
        text_a(im, (930, 440), "One stop longer — twice the total lands",
               f_sm, MUT, 1.0, anchor="mm")
        if t >= A[4]:
            _paste_band(im, ease((t - A[4]) / 0.6))
            _band_fit(im, 610, "1/500 s through a modest aperture — or 1/125 s through a smaller one: the same exposure",
                      ease((t - A[4]) / 0.6))
        return im
    panel_box(dr, [110, 170, 590, 460])
    panel_box(dr, [690, 170, 1170, 460])
    for i in range(6):
        x = 170 + i * 62
        a = 0.25 + 0.13 * i
        dr.rectangle([x, 250, x + 34, 380], fill=mix(BG, FG, a))
    text_a(im, (350, 200), "Aperture's price", f_lab, FG, 1.0, anchor="mm")
    text_a(im, (350, 420), "Depth of field — Episode 59's whole visit", f_sm,
           MUT, 1.0, anchor="mm")
    for i in range(4):
        y = 260 + i * 34
        dr.line([740, y, 1120, y + 14], fill=mix(BG, CYAN, 0.4 + 0.15 * i), width=5)
    text_a(im, (930, 200), "Shutter's price", f_lab, FG, 1.0, anchor="mm")
    text_a(im, (930, 420), "Motion — smear it, or freeze it", f_sm, MUT, 1.0,
           anchor="mm")
    text_a(im, (110, 84), "The side effects are the photograph", f_big, FG,
           ease((t - A[5]) / 0.6))
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "The light budget balanced — the prices chosen on purpose",
                  ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — Exposure Value: One Number for the Light Itself
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t >= A[4] and t < A[5]:
        pr = _plate("plate-snow.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[4]) / 0.8))
        text_a(im, (110, 84), "The number describes the scene", f_big, FG,
               ease((t - A[4]) / 0.8))
        _chip(im, dr, (90, 470, 480, 556), "Full sun — EV 15",
              "Sunny sixteen: f/16 at 1/ISO", ease((t - A[4]) / 0.6))
        # the EV 14 / EV 13 rung chip is REMOVED (trim, Dec 28,
        # 2026): its sentence (old S6) was deleted, so the chip is
        # orphaned — the ladder's middle rungs are no longer spoken
        return im
    if t >= A[5]:
        pr = _plate("plate-camera.mp4", tail_from=0.0)
        base = pr.frame(_pingpong(t, 0.45))
        arr = np.asarray(base.convert("RGB")).astype(np.float32) * 0.7
        im.paste(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[5]) / 0.8))
        text_a(im, (110, 84), "Indoors, the ladder falls fast", f_big, FG,
               ease((t - A[5]) / 0.8))
        # band lines end-gated (pattern M2), as in beat 1
        if A[5] <= t < A[6]:
            _paste_band(im, ease((t - A[5]) / 0.6))
            _band_fit(im, 610, "A lit living room sits somewhere between EV 5 and EV 7 — a street at night, lower still",
                      ease((t - A[5]) / 0.6))
        if t >= A[6]:
            _paste_band(im, ease((t - A[6]) / 0.6))
            _band_fit(im, 610, "A light meter reads a scene — and answers with one of these numbers",
                      ease((t - A[6]) / 0.6))
        return im
    text_a(im, (110, 84), "Exposure value — one name for the family", f_big, FG,
           hdr_gate(t))
    w_ev = word_start(3, 0, 17)   # "exposure" (value)
    if t >= w_ev:
        # chip moved below the headline line (pattern M3): at
        # y 96..184 it covered the headline's tail and the A[2]
        # annotation; right of the ladder at y 200..288 is empty
        _chip(im, dr, (830, 200, 1200, 288), "Exposure value (EV)",
              "One number, every equivalent pair", ease((t - w_ev) / 0.6))
    for i in range(7):
        y = 560 - i * 62
        dr.rounded_rectangle([300, y - 22, 760, y + 22], 8,
                             fill=mix(BG, (58, 74, 96), 0.5 + 0.07 * i),
                             outline=EDGE, width=2)
        text_a(im, (282, y), f"EV {i * 3}", f_lab, FG, 1.0, anchor="rm")
    if t >= A[1]:
        dr.rounded_rectangle([300, 538, 760, 582], 8, outline=GOLD, width=4)
        text_a(im, (790, 560), "EV 0 — f/1 for one second", f_lab, GOLD,
               ease((t - A[1]) / 0.6))
    if t >= A[2]:
        # sub-line centre 144: >=12 px clear of the headline's glyph
        # band (top 84 + size 32) and of the ladder's top rung (166)
        # — pattern M4 minimum gap
        text_a(im, (W / 2, 144), "Every step up halves the light — one stop per number",
               f_lab, FG, ease((t - A[2]) / 0.6), anchor="mm")
    if t >= A[3]:
        text_a(im, (W / 2, 660), "Quoted at ISO 100, the number stops describing your settings — it describes the scene",
               f_sm, GOLD, ease((t - A[3]) / 0.6), anchor="mm")
    return im


# ==================================================================
# BEAT 4 — The Third Control, and Where to Stand in the Range
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[5]:
        # headline shifted left and chip moved right (pattern M3):
        # the headline's ink ends at x=939, the chip starts at 950 —
        # at (110, 84) / chip x0=880 the chip swallowed "…light"
        text_a(im, (92, 84), "ISO — the control that does not touch the light",
               f_big, FG, hdr_gate(t))
        w_iso = word_start(4, 1, 0)   # "ISO" (trimmed S2 opens on it)
        if t >= w_iso:
            _chip(im, dr, (950, 96, 1240, 184), "ISO",
                  "The system's sensitivity", ease((t - w_iso) / 0.6))
        for i, v in enumerate((100, 200, 400, 800)):
            x = 170 + i * 250
            a = ease((t - A[2] - i * 0.3) / 0.6) if t >= A[2] else 0.0
            if a > 0:
                _chip(im, dr, (x, 240, x + 210, 328), f"ISO {v}",
                      "+1 stop of sensitivity" if i else "The reference",
                      a, title_col=FG)
        # the mostly-amplification band is REMOVED (trim, Dec 28,
        # 2026): its sentence (old S4) was deleted, so the band is
        # orphaned — Ep58 tells film truth and gain in full
        if t >= A[3]:
            # noise: a clean gradient panel filling with speckle
            panel_box(dr, [330, 420, 950, 560])
            u = ease((t - A[3]) / max(0.1, (A[5] - A[3])))
            rng = np.random.default_rng(7)
            n = int(2600 * u)
            if n:
                xs = rng.integers(345, 935, n); ys = rng.integers(435, 545, n)
                px = im.load()
                for x, y in zip(xs, ys):
                    v = int(rng.integers(90, 235))
                    dr.point((int(x), int(y)), fill=(v, v, v))
            # caption sits above the noise panel, NOT on the y=610
            # band baseline (pattern M5)
            text_a(im, (640, 392), "The price is noise — grain in film, speckle in digital",
                   f_lab, (255, 120, 110), ease((t - A[3]) / 0.6), anchor="mm")
        return im
    # ---- placement inside the range — CINEMATIC CONVERSION
    # (Dec 28, 2026 redo): the dusk plate itself is the scene —
    # crushed rock shadows at the left, blown light-trail
    # highlights at the right, a real span wider than the
    # sensor's. Two composites act the concept out on it:
    # (1) the whole plate is re-graded by the placement slide —
    # a true exposure shift (gain 2^(slide/170), highlights
    # clipping to white as it rises, shadows crushing to black
    # as it falls); (2) a span strip sampled from the plate's
    # own horizon band runs under the scene, and the sensor's
    # useful range is a gold bracket sliding along that strip —
    # narrower than the strip, choosing what to lose.
    pr = _plate("plate-camera.mp4", tail_from=0.0)
    base = pr.frame(_pingpong(t, 0.45)).convert("RGB")
    slide = 0.0
    if t >= A[7]:
        slide = 120 * math.sin((t - A[7]) * 0.8)
    gain = 2 ** (slide / 170.0)
    arr = np.asarray(base).astype(np.float32) * gain
    im.paste(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8),
                             "RGB").convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[5]) / 0.8))
    text_a(im, (110, 84), "Placement — choosing what to lose", f_big, FG,
           ease((t - A[5]) / 0.6))
    _text_s(im, (170, 250), "The scene's span — wider than the sensor's", f_sm,
            MUT, ease((t - A[5]) / 0.6))
    # span strip: a slice of the plate's own horizon band (dark
    # rocks at its left, the trails at its right), bordered
    strip = base.crop((60, 428, 1220, 468)).resize((940, 40), Image.BICUBIC)
    strip_arr = np.asarray(strip).astype(np.float32) * gain
    im.paste(Image.fromarray(np.clip(strip_arr, 0, 255).astype(np.uint8),
                             "RGB").convert("RGBA"), (170, 292))
    dr = ImageDraw.Draw(im)
    dr.rectangle([170, 292, 1110, 332], outline=EDGE, width=2)
    bx0, bx1 = int(410 + slide), int(870 + slide)
    dr.rectangle([bx0, 286, bx1, 292], fill=GOLD)
    dr.rectangle([bx0, 332, bx1, 338], fill=GOLD)
    dr.rectangle([bx0, 286, bx0 + 5, 338], fill=GOLD)
    dr.rectangle([bx1 - 5, 286, bx1, 338], fill=GOLD)
    lab = "The sensor's useful range"
    lw = tw(F(FR, 21), lab)
    panel_box(dr, [640 + slide - lw / 2 - 16, 356 - 21,
                   640 + slide + lw / 2 + 16, 356 + 21],
              fill=(10, 11, 16), edge=EDGE)
    text_a(im, (640 + slide, 356), lab, f_sm, GOLD, 1.0, anchor="mm")
    if t >= A[7]:
        lab1 = "Set low — shadows crush to black"
        w1 = tw(F(FB, 26), lab1)
        panel_box(dr, [190 - 14, 470 - 22, 190 + w1 + 14, 470 + 22],
                  fill=(10, 11, 16), edge=EDGE)
        text_a(im, (190, 470), lab1, f_lab,
               (150, 160, 255), ease((t - A[7]) / 0.6))
        lab2 = "Set high — highlights blow to white"
        w2 = tw(F(FB, 26), lab2)
        panel_box(dr, [1090 - w2 - 14, 516 - 22, 1090 + 14, 516 + 22],
                  fill=(10, 11, 16), edge=EDGE)
        # paired labels staggered 46 px vertically (pattern M4)
        text_a(im, (1090, 516), lab2, f_lab,
               (255, 200, 120), ease((t - A[7]) / 0.6), anchor="rm")
    # band lines end-gated (pattern M2), as in beat 1
    if A[8] <= t < A[9]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "When nothing fits, you cheat — several exposures of the same scene, combined later",
                  ease((t - A[8]) / 0.6))
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 610, "The HDR episodes earlier in this series begin exactly there",
                  ease((t - A[9]) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
