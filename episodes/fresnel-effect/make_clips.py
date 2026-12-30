"""Animated clips for the Fresnel Effect episode — What is the Fresnel Effect? (1280x720).

Split Dec 26, 2026 (Light and Perception split, Package A) from
Reflection beats 3-4, inherited verbatim (narration, timings,
drawn sections); Ep32. Two beats rendered at FULL segment length
(no looping in the build), 30 fps true unique frames, timed from
the ASR sentence anchors in timings.json.

  Beat 1 — NEW cinematic opening (t < A[2]): the plate-grazing
  plate (a generated still photograph of a dusk lake, encoded as
  a 10 s static plate — video generation was unavailable, so the
  camera glide is carried programmatically as a slow push-in
  crop easing downward) with a live readout of the angle of
  arrival and the reflected share from the true _fresnel_r
  curve; then the inherited drawn Fresnel curve (the true
  unpolarized curve for n = 1.5, computed in code) with the
  head-on formula band and the glass / water chips (about
  4% / about 2% — the draft's hedges kept), the grazing 100%,
  and the wet-road plate for the closing examples.
  Beat 2 — the non-metal, whose flat split panel (surface line,
  white triangle, red box) was replaced Dec 26, 2026 on the
  owner's verdict ("this scene should animate the light going
  through — this graphics is kind of ugly") with an animated
  light-transport scene: a beam arrives at a textured red slab,
  the specular share leaves in the light's own color, the rest
  bends in, rattles among the grains, drinks the other
  wavelengths and climbs back out spread and red — each phase
  timed to its sentence and its spoken words. The metal side
  got its comparable animation Dec 27, 2026 (owner: "you should
  have a comparable animation for metal"): the static spectrum
  bars were replaced by a brushed-metal slab where a white
  beam is turned back at the surface itself and leaves wearing
  the metal's color — gold, copper at the spoken word, silver
  last, coming back white. The same pass gated the beat's
  gleam band to its own window: it had run on under the copper
  band at the same y, garbling both lines.

PIL + numpy + stdlib only (the Mac build must run this). Plates
are read through the PlateReader below and ping-ponged so there
is no loop join.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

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
TAIL_PAD = {1: 0.34}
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
# BEAT 1 — Fresnel: How Much Bounces at All
# ==================================================================
def _fresnel_r(deg, n=1.5):
    th = math.radians(deg)
    st = math.sin(th) / n
    if st >= 1.0:
        return 1.0
    ct, ctt = math.cos(th), math.sqrt(1 - st * st)
    rs = ((ct - n * ctt) / (ct + n * ctt)) ** 2
    rp = ((n * ct - ctt) / (n * ct + ctt)) ** 2
    return (rs + rp) / 2

# Opening angle path (Package A, Dec 26, 2026): as the camera
# glides low, the angle of arrival (measured from the normal, as
# on the curve below) climbs linearly from 15 degrees at t = 0
# to 88 degrees at the end of the opening section.
OPEN_ANGLE_START, OPEN_ANGLE_END = 15.0, 88.0


def _opening_angle(t, t_end):
    if t_end <= 0:
        return OPEN_ANGLE_END
    return OPEN_ANGLE_START + (OPEN_ANGLE_END - OPEN_ANGLE_START) * clamp(t / t_end)


def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        # ---- NEW cinematic opening (Package A, Dec 26, 2026) ----
        # plate-grazing: camera gliding low over a lake toward a
        # grazing angle, the reflection sharpening into a mirror.
        # The plate is a static photograph, so the glide is carried
        # programmatically: a slow push-in crop whose window eases
        # downward as the viewpoint drops. The live readout's angle
        # climbs linearly 15 -> 88 degrees over this section (see
        # _opening_angle) and its reflected share is _fresnel_r at
        # that exact angle — the same curve drawn below.
        pr = _plate("plate-grazing.mp4", tail_from=0.0)
        base = pr.frame(_pingpong(t, 0.45)).convert("RGBA")
        u = clamp(t / A[2])
        cw = int(W * (1.0 - 0.08 * u)); ch = int(H * (1.0 - 0.08 * u))
        cx = (W - cw) // 2; cy = int((H - ch) * (0.30 + 0.40 * u))
        base = base.crop((cx, cy, cx + cw, cy + ch)).resize((W, H))
        im.paste(base, (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        if t < A[1]:
            text_a(im, (110, 84), "The law says where the bounce goes", f_big,
                   FG, ease(t / 0.8))
        else:
            text_a(im, (110, 84), "It says nothing about how much bounces",
                   f_big, FG, ease((t - A[1]) / 0.6))
        ang = _opening_angle(t, A[2])
        pct = _fresnel_r(ang) * 100.0
        a_read = ease(t / 0.8)
        panel_box(dr, [64, 536, 580, 660], fill=mix(BG, PANEL, a_read),
                  edge=mix(BG, EDGE, a_read))
        text_a(im, (92, 560), f"Angle of arrival: {ang:.0f}\u00b0", F(FB, 30),
               FG, a_read)
        text_a(im, (92, 608), f"Reflected: {pct:.1f}%", F(FB, 30), GOLD,
               a_read)
        return im
    if t >= A[9]:
        pr = _plate("plate-road.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[9]) / 0.8))
        text_a(im, (110, 84), "Grazing angles make mirrors", f_big, FG,
               ease((t - A[9]) / 0.8))
        _paste_band(im, ease((t - A[9]) / 0.8))
        _band_fit(im, 610, "A wet road ahead mirrors the sky — a lake at sunset is a sheet of glare",
                  ease((t - A[9]) / 0.8))
        return im
    # ---- the Fresnel curve (drawn; the graph is the information) ----
    x0, x1, y0, y1 = 200, 1080, 560, 180
    dr.line([x0, y0, x1, y0], fill=MUT, width=2)
    dr.line([x0, y0, x0, y1], fill=MUT, width=2)
    for deg, lab in [(0, "0°"), (45, "45°"), (90, "90°")]:
        x = x0 + (x1 - x0) * deg / 90
        text_a(im, (x, y0 + 26), lab, f_sm, MUT, 1.0, anchor="mm")
    for pct, lab in [(0, "0%"), (50, "50%"), (100, "100%")]:
        y = y0 - (y0 - y1) * pct / 100
        text_a(im, (x0 - 16, y), lab, f_sm, MUT, 1.0, anchor="rm")
    text_a(im, ((x0 + x1) / 2, y0 + 58), "Angle of arrival", f_sm, MUT, 1.0,
           anchor="mm")
    text_a(im, (110, 84), "The Fresnel equations — how much bounces", f_big, FG,
           ease((t - A[2]) / 0.6))
    pts = []
    for i in range(181):
        deg = i * 0.5
        pts.append((x0 + (x1 - x0) * deg / 90,
                    y0 - (y0 - y1) * _fresnel_r(deg)))
    u = clamp((t - A[2]) / max(0.1, (A[7] - A[2])))
    npts = max(2, int(len(pts) * u))
    dr.line(pts[:npts], fill=GOLD, width=4)
    w_fres = word_start(1, 2, 11)   # "Fresnel"
    if w_fres <= t < A[6]:
        _chip(im, dr, (700, 96, 1050, 168), "Fresnel equations",
              "The bookkeeping of the bounce", ease((t - w_fres) / 0.6))
    if t >= A[3]:
        _paste_band(im, ease((t - A[3]) / 0.6))
        _band_fit(im, 610, "Head-on: R = ((n1 − n2) / (n1 + n2))²",
                  ease((t - A[3]) / 0.6))
    if t >= A[3] and t < A[6]:
        _chip(im, dr, (236, 300, 520, 388), "Glass, head-on",
              "About 4% reflected", ease((t - A[3]) / 0.6))
    if t >= A[5] and t < A[7]:
        _chip(im, dr, (236, 408, 520, 496), "Water, head-on",
              "About 2% reflected", ease((t - A[5]) / 0.6))
    if t >= A[6]:
        gx = x0 + (x1 - x0) * 0.985
        gy = y0 - (y0 - y1) * _fresnel_r(88.7)
        dr.ellipse([gx - 9, gy - 9, gx + 9, gy + 9], fill=CYAN)
        text_a(im, (gx + 14, gy - 40), "100%", f_big, CYAN,
               ease((t - A[6]) / 0.6), anchor="lm")
    if t >= A[8]:
        text_a(im, (W / 2, 130), "Every surface turns into a mirror at a shallow enough angle",
               f_lab, GOLD, ease((t - A[8]) / 0.7), anchor="mm")
    return im


# ==================================================================
# BEAT 2, non-metal side — animated light transport (owner rework,
# Dec 26, 2026). The scene box is [lx, 150, lx+520, 600]; the
# surface line sits at scene-local y 180 (absolute 330) and the
# slab runs to local 398, leaving a dark strip below for the
# diffuse label. Everything procedural (fixed-seed numpy texture)
# so the VM and the Mac render identical pixels.
# ==================================================================
_NM_W, _NM_H = 520, 450
_NM_SURF = 180
_NM_SLAB_BOT = 398
_NM_STAGE = None
_NM_GLOW = None


def _nm_stage():
    """The still stage the transport plays on: dark air over a
    textured red slab (the apple's material), built once."""
    global _NM_STAGE
    if _NM_STAGE is not None:
        return _NM_STAGE
    rng = np.random.default_rng(20261226)
    img = Image.new("RGBA", (_NM_W, _NM_H), BG + (255,))
    air = np.zeros((_NM_SURF, _NM_W, 3), np.float32)
    for y in range(_NM_SURF):
        u = y / _NM_SURF
        air[y, :, :] = (17 - 6 * u, 18 - 6 * u, 25 - 9 * u)
    img.paste(Image.fromarray(np.clip(air, 0, 255).astype(np.uint8),
                              "RGB").convert("RGBA"), (0, 0))
    slab_h = _NM_SLAB_BOT - _NM_SURF
    top = np.array([140, 39, 32], np.float32)
    bot = np.array([82, 20, 18], np.float32)
    base = np.zeros((slab_h, _NM_W, 3), np.float32)
    for y in range(slab_h):
        base[y, :, :] = top + (bot - top) * (y / slab_h)
    n1 = np.asarray(Image.fromarray(
        (rng.random((27, 65)) * 255).astype(np.uint8)).resize(
        (_NM_W, slab_h), Image.BICUBIC), np.float32) / 255.0 - 0.5
    n2 = np.asarray(Image.fromarray(
        (rng.random((109, 260)) * 255).astype(np.uint8)).resize(
        (_NM_W, slab_h), Image.BICUBIC), np.float32) / 255.0 - 0.5
    base += (n1 * 26 + n2 * 12)[..., None] * np.array([1.0, 0.55, 0.5])
    img.paste(Image.fromarray(np.clip(base, 0, 255).astype(np.uint8),
                              "RGB").convert("RGBA"), (0, _NM_SURF))
    dr = ImageDraw.Draw(img, "RGBA")
    # grains inside the material — the specks the light rattles among
    for _ in range(130):
        gx = rng.uniform(14, _NM_W - 14)
        gy = rng.uniform(_NM_SURF + 16, _NM_SLAB_BOT - 12)
        r = rng.uniform(0.9, 2.2)
        c = (255, int(rng.uniform(130, 170)), int(rng.uniform(105, 135)))
        dr.ellipse([gx - r, gy - r, gx + r, gy + r], fill=c + (78,))
    # the glossy skin: a soft sheen riding on the surface line
    for i, a in enumerate((26, 44, 66)):
        dr.line([6, _NM_SURF - 3 + i, _NM_W - 6, _NM_SURF - 3 + i],
                fill=(255, 244, 230, a), width=1)
    dr.line([0, _NM_SURF, _NM_W, _NM_SURF], fill=(215, 210, 200, 235),
            width=2)
    _NM_STAGE = img
    return img


def _nm_glow_sprite():
    global _NM_GLOW
    if _NM_GLOW is not None:
        return _NM_GLOW
    s = 96
    yy, xx = np.mgrid[0:s, 0:s]
    d = np.sqrt((xx - s / 2) ** 2 + (yy - s / 2) ** 2) / (s / 2)
    a = np.clip(1 - d, 0, 1) ** 2
    img = np.zeros((s, s, 4), np.uint8)
    img[..., 0] = 255; img[..., 1] = 122; img[..., 2] = 96
    img[..., 3] = (a * 255).astype(np.uint8)
    _NM_GLOW = Image.fromarray(img, "RGBA")
    return _NM_GLOW


def _paste_glow(im, cx, cy, size, alpha):
    if alpha <= 0:
        return
    sp = _nm_glow_sprite().resize((size, size))
    if alpha < 0.999:
        sp = sp.copy()
        sp.putalpha(sp.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(sp, (int(cx - size / 2), int(cy - size / 2)))


def _beam(im, p0, p1, u, col, core=5):
    """A light beam drawn on from p0 toward p1 by fraction u: a
    blurred halo layer under a crisp core, so it reads as light,
    not as a drawn line."""
    if u <= 0:
        return
    ex = p0[0] + (p1[0] - p0[0]) * u
    ey = p0[1] + (p1[1] - p0[1]) * u
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    dl.line([p0, (ex, ey)], fill=col + (64,), width=core * 4)
    dl.line([p0, (ex, ey)], fill=col + (120,), width=core * 2)
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(im).line([p0, (ex, ey)], fill=col + (255,), width=core)


def _gleam(im, cx, cy, s):
    """The specular gleam riding on the surface at the impact
    point: a wide, thin white flare, blurred halo + bright core."""
    if s <= 0:
        return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    dl.ellipse([cx - 52, cy - 9, cx + 52, cy + 9],
               fill=(255, 250, 240, int(120 * clamp(s))))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(5)))
    dr = ImageDraw.Draw(im)
    dr.ellipse([cx - 30, cy - 4, cx + 30, cy + 4],
               fill=(255, 252, 245, int(235 * clamp(s))))


# The wander inside the material, as (dx, dy) from (lx, surface):
# refract in steepening toward the normal, rattle among the
# grains, and climb back out at a chance point up-surface.
_NM_PATH = [(205, 0), (226, 38), (266, 68), (242, 110), (296, 142),
            (344, 102), (324, 62), (352, 4)]
_NM_TINTS = [(0.0, (255, 246, 230)), (0.45, (255, 178, 120)),
             (1.0, (255, 84, 64))]


def _tint_at(u):
    for (u0, c0), (u1, c1) in zip(_NM_TINTS, _NM_TINTS[1:]):
        if u <= u1:
            return mix(c0, c1, (u - u0) / max(1e-6, u1 - u0))
    return _NM_TINTS[-1][1]


def _nonmetal(im, t, A):
    """The animated non-metal scene. lx follows the beat's layout
    (centered alone, left once the metal panel joins at A[3])."""
    lx = 90 if t >= A[3] else 335
    sy = 150 + _NM_SURF
    ix = lx + 205
    im.paste(_nm_stage(), (lx, 150))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21)
    a_head = ease(t / 0.8)
    text_a(im, (lx + 4, 178), "Non-metal", f_lab, FG, a_head, anchor="lm")
    text_a(im, (lx + 4, 206), "Glass, plastic, water, skin", f_sm, MUT,
           a_head, anchor="lm")
    w_surf = word_start(2, 1, 5)          # "surface"
    # -- the beam arrives (spoken over S0 into "…the surface…") --
    u_in = ease_out((t - 1.1) / max(0.1, w_surf - 1.1))
    _beam(im, (lx + 46, 246), (ix, sy), u_in, (248, 246, 238))
    # -- the specular share leaves at once, in the light's color --
    u_spec = ease_out((t - w_surf) / 1.7) if u_in >= 0.98 else 0.0
    _beam(im, (ix, sy), (lx + 372, 240), u_spec, (248, 246, 238))
    g = u_spec
    if t >= A[2]:
        g = u_spec * (0.9 + 0.1 * math.sin(t * 1.3))
    _gleam(im, ix, sy, g)
    # -- the rest bends in and rattles among the grains, tinting --
    pts = [(lx + dx, sy + dy) for dx, dy in _NM_PATH]
    segs = [math.hypot(b[0] - a[0], b[1] - a[1])
            for a, b in zip(pts, pts[1:])]
    total = sum(segs)
    u_path = clamp((t - (w_surf + 0.7)) / 10.4)
    if u_path > 0:
        want = u_path * total
        acc = 0.0
        for i, (p0, p1) in enumerate(zip(pts, pts[1:])):
            col = _tint_at((acc + segs[i] / 2) / total)
            if want >= acc + segs[i]:
                _beam(im, p0, p1, 1.0, col, core=4)
                _paste_glow(im, p1[0], p1[1], 54, 0.30)
            elif want > acc:
                _beam(im, p0, p1, (want - acc) / segs[i], col, core=4)
                _paste_glow(im, p0[0] + (p1[0] - p0[0]) * (want - acc) / segs[i],
                            p0[1] + (p1[1] - p0[1]) * (want - acc) / segs[i],
                            54, 0.30)
            acc += segs[i]
    # -- and climbs back out, spread and red --
    u_exit = ease((t - 14.6) / 4.2)
    if u_exit > 0:
        ex = lx + 352
        _paste_glow(im, ex, sy - 4, 200, 0.50 * u_exit)
        _paste_glow(im, lx + 300, sy - 2, 120, 0.32 * u_exit)
        for j, dx in enumerate((-72, -36, 0, 36, 72)):
            _beam(im, (ex, sy), (ex + dx, sy - 80),
                  clamp(u_exit * 1.3 - j * 0.06), (255, 96, 76), core=3)
    # -- labels land on their spoken words, clear of the beams --
    w_hi = word_start(2, 1, 31)           # "highlight"
    text_a(im, (lx + 516, 178), "Highlight — the light's color", f_sm,
           (248, 246, 238), ease((t - w_hi) / 0.6), anchor="rm")
    w_ob = word_start(2, 1, 40)           # "object"
    text_a(im, (lx + 260, 578), "Diffuse bounce — the object's color",
           f_sm, FG, ease((t - w_ob) / 0.6), anchor="mm")
    if t < 0.8:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).rectangle(
            [lx, 150, lx + _NM_W, 600],
            fill=BG + (int((1 - a_head) * 255),))
        im.alpha_composite(ov)


# ==================================================================
# BEAT 2, metal side — animated light transport (owner rework,
# Dec 27, 2026: "you should have a comparable animation for
# metal"). The mirror of the non-metal scene, built on the
# opposite behavior: a white beam arrives and is TURNED BACK AT
# THE SURFACE ITSELF — a hair of it pokes in and is snuffed at
# once (the skin depth) — and the beam that leaves wears the
# metal's color: gold, then copper at the spoken word, then
# silver, whose reflection comes back white. The slab is a
# brushed-metal luminance field tinted per frame, so the color
# change lives in the material and in the beam that leaves it.
# The scene sits inside the panel [670, 150, 1190, 600], its
# surface line at absolute y 330 — level with the non-metal's.
# ==================================================================
_MT_W, _MT_H = 516, 359          # scene region: abs (672, 239) down
_MT_SURF = 91                    # surface line, scene-local (abs 330)
_MT_SLAB_BOT = 273               # slab bottom, scene-local (abs 512)
_MT_STAGE = None
_MT_TINTS = {"gold": (255, 199, 96), "copper": (255, 148, 102),
             "silver": (233, 237, 243)}


def _mt_stage():
    """(base_rgb float32, slab_lum float32) for the scene region,
    built once: a dark air gradient with a soft glow hugging the
    surface line, over a brushed-metal slab — horizontal streak
    noise, a soft diagonal specular band, a bright skin at the
    top rows — over a dark strip that carries the panel caption.
    The slab is kept as pure luminance; the metal's color is
    multiplied in per frame."""
    global _MT_STAGE
    if _MT_STAGE is not None:
        return _MT_STAGE
    rng = np.random.default_rng(20261227)
    base = np.zeros((_MT_H, _MT_W, 3), np.float32)
    for y in range(_MT_H):
        u = y / _MT_H
        base[y, :, :] = (19 - 6 * u, 19 - 6 * u, 25 - 8 * u)
    for dy in range(1, 8):       # light pooling just above the skin
        base[_MT_SURF - dy] += np.array(
            (255, 250, 240), np.float32) * (0.045 * (8 - dy) / 7)
    sh = _MT_SLAB_BOT - _MT_SURF
    lum = np.zeros((sh, _MT_W), np.float32)
    for y in range(sh):
        lum[y, :] = 0.98 + (0.52 - 0.98) * (y / sh)
    streak = np.asarray(Image.fromarray(
        (rng.random((sh, 66)) * 255).astype(np.uint8)).resize(
        (_MT_W, sh), Image.BICUBIC), np.float32) / 255.0 - 0.5
    grain = rng.random((sh, _MT_W)).astype(np.float32) - 0.5
    lum += streak * 0.13 + grain * 0.045
    yy, xx = np.mgrid[0:sh, 0:_MT_W]
    band = np.exp(-(((xx - yy * 0.55 - 150) / 130.0) ** 2))
    lum += band * 0.10 * (1.0 - yy / sh)
    lum[0, :] = 1.10; lum[1, :] = 1.04
    _MT_STAGE = (base, np.clip(lum, 0.0, 1.12))
    return _MT_STAGE


def _mt_tint(t, A):
    """The metal's color at time t: gold until the spoken word
    "copper", crossfading redder on it; silver from its sentence,
    crossfading in over the first moments."""
    w_cu = word_start(2, 5, 15)          # "copper"
    if t < w_cu:
        return _MT_TINTS["gold"]
    if t < w_cu + 1.4:
        return mix(_MT_TINTS["gold"], _MT_TINTS["copper"],
                   ease((t - w_cu) / 1.4))
    if t < A[7]:
        return _MT_TINTS["copper"]
    if t < A[7] + 1.6:
        return mix(_MT_TINTS["copper"], _MT_TINTS["silver"],
                   ease((t - A[7]) / 1.6))
    return _MT_TINTS["silver"]


def _pool(im, cx, cy, col, s):
    """A soft pool of the reflected color lying on the surface
    around an impact point (blurred halo layer, like _gleam)."""
    if s <= 0:
        return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    dl.ellipse([cx - 100, cy - 12, cx + 100, cy + 12],
               fill=col + (int(110 * clamp(s)),))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(9)))


def _metal(im, t, A, a):
    """The animated metal scene, drawn inside the panel whose box
    and headers beat2() has already placed. `a` is the panel's
    entrance fade, matched here over the scene region."""
    mx = 670
    sy = 150 + _NM_SURF                    # 330, level with the left
    base, lum = _mt_stage()
    tint = _mt_tint(t, A)
    frame = base.copy()
    frame[_MT_SURF:_MT_SLAB_BOT] = np.clip(
        lum[..., None] * np.array(tint, np.float32)[None, None, :],
        0, 255)
    im.paste(Image.fromarray(frame.astype(np.uint8), "RGB").convert("RGBA"),
             (mx + 2, 239))
    dr = ImageDraw.Draw(im)
    dr.line([mx + 8, sy, mx + 512, sy],
            fill=mix((230, 228, 222), tint, 0.3) + (255,), width=2)
    out_col = mix((248, 246, 238), tint, 0.82)
    # -- beam 1: arrives as the metal sentence opens, turned back --
    s1 = A[4] + 0.25
    ix1 = mx + 215
    u_in1 = ease_out((t - s1) / 1.1)
    _beam(im, (mx + 56, 246), (ix1, sy), u_in1, (248, 246, 238))
    land1 = s1 + 1.1
    # the hair that pokes in is snuffed at once — the skin depth
    u_stub = clamp((t - land1) / 0.55)
    if 0 < u_stub < 1 and u_in1 >= 0.99:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).line(
            [(ix1, sy), (ix1 + 4, sy + 10)],
            fill=(205, 215, 255, int(150 * (1 - u_stub))), width=3)
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
    u_sp1 = ease_out((t - land1) / 1.2) if u_in1 >= 0.99 else 0.0
    _beam(im, (ix1, sy), (mx + 385, 240), u_sp1, out_col)
    _pool(im, ix1, sy, out_col, 0.4 * u_sp1)
    # -- beam 2: a steeper arrival, for "at every angle" --
    s2 = word_start(2, 4, 19)              # "at" (every angle)
    ix2 = mx + 355
    u_in2 = ease_out((t - s2) / 0.9)
    _beam(im, (mx + 315, 230), (ix2, sy), u_in2, (248, 246, 238))
    land2 = s2 + 0.9
    u_sp2 = ease_out((t - land2) / 1.0) if u_in2 >= 0.99 else 0.0
    _beam(im, (ix2, sy), (mx + 470, 238), u_sp2, out_col)
    _pool(im, ix2, sy, out_col, 0.4 * u_sp2)
    # -- the gleams ride the impacts, shimmering once both are in --
    g1, g2 = u_sp1, u_sp2
    if t >= A[5]:
        sh = 0.9 + 0.1 * math.sin(t * 1.3)
        g1, g2 = u_sp1 * sh, u_sp2 * sh
    _gleam(im, ix1, sy, g1)
    _gleam(im, ix2, sy, g2)
    # -- entrance fade over the scene region, the panel's own --
    if a < 0.999:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).rectangle(
            [mx + 2, 237, mx + 518, 598],
            fill=BG + (int((1 - a) * 255),))
        im.alpha_composite(ov)


# ==================================================================
# BEAT 2 — Why Metal Shines Colored and Plastic Shines White
# ==================================================================

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "The color of the shine itself", f_big, FG,
           ease(t / 0.8))
    # ---- left: non-metal — animated light transport ----
    _nonmetal(im, t, A)
    # The gleam band owns its window only (Dec 27, 2026 fix): it
    # used to run on under the copper band below at the same y,
    # the two lines garbling each other for A[5]..A[7] and again
    # under the closing band.
    if A[2] <= t < A[5]:
        _band_fit(im, 664, "The white gleam on a red apple is the lamp's white",
                  ease((t - A[2]) / 0.6))
    # ---- right: metal — animated light transport ----
    if t >= A[3]:
        a = ease((t - A[3]) / 0.8)
        panel_box(dr, [670, 150, 1190, 600], fill=mix(BG, PANEL, a),
                  edge=mix(BG, EDGE, a))
        text_a(im, (930, 182), "Metal", f_lab, FG, a, anchor="mm")
        text_a(im, (930, 214), "Turned back at the surface itself", f_sm, MUT,
               a, anchor="mm")
        _metal(im, t, A, a)
        if t < A[7]:
            text_a(im, (930, 560), "Gold — strong, and uneven across the spectrum",
                   f_sm, GOLD, a, anchor="mm")
        else:
            text_a(im, (930, 560), "Silver — nearly everything, nearly evenly",
                   f_sm, FG, a, anchor="mm")
    if t >= A[5] and t < A[7]:
        _band_fit(im, 664, "Copper does the same, shifted redder — for a metal, the reflection is the color",
                  ease((t - A[5]) / 0.6))
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "Next — the larger share: the light that does not bounce, and bends instead",
                  ease((t - A[8]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    print("CLIPS DONE")
