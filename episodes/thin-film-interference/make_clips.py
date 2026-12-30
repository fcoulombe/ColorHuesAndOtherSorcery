"""Animated clips for the Thin-Film Interference episode — What is
Thin-Film Interference? (1280x720).

Split Dec 26, 2026 from What is Interference? (Ep37): beat 1 is the
former Interference beat 3 (coatings), beat 2 the former beat 4
(the Morpho), re-based to beats 1-2. Two beats rendered at FULL
segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.

  Beat 1 — opening (t < A[2]): a NEW procedural 3D soap bubble
  (Dec 27, 2026 — owner asked for an opening 3D animation and
  could not follow the flip explanation): a ray-traced sphere
  shell whose color is computed per pixel from the two-beam
  thin-film interference of its own film — thickness field with
  drainage (thin at the top, thick at the bottom) and slow
  swirling bands, angle-dependent Fresnel amplitudes, Airy
  summation, spectral integration to RGB. The colors crawl as
  the film drains and the viewpoint drifts; at t = 13.5-16 s it
  crossfades into the approved soap-film plate, which carries
  the rest of the opening (the "Now hire the same effect"
  title, the bare-glass chip at A[1], the dozen-surfaces band).
  From A[2]: the coating cross-section, REBUILT Dec 27, 2026 as
  a staged wave animation (the old static ray lines showed two
  arrows and an X and never showed a wave at all): a continuous
  wave train arrives, and BOTH reflections leave INVERTED —
  the first off the coating's front surface, the second, after
  crossing the film, off the glass beneath (each surface is a
  step up in index, so each reflection flips its wave; owner
  ruling Dec 27, 2026, with the narration's sentence 5 rewritten
  to say exactly that). Both flips are staged twice: once live
  on the cross-section and once in a magnifier inset per
  surface, the first inset under a slowed wave clock so the
  crest-to-trough moment can be read. A comparison strip then
  overlays the two returning waves on one axis — flipped
  identically, opposed by the half-wavelength round trip alone
  — before they merge and cancel under the inherited "Opposed
  — they cancel" mark. The about-1% chip and the magnesium
  fluoride chip land on their spoken words as before.
  Beat 2 — the Morpho plate (the blue dies with the grinding),
  the drawn staircase of chitin shelves (about 180 nm apart,
  around 70% of the blue returned), then the plate again with a
  shifting blue for iridescence.

Dec 27, 2026 text-sweep fixes (owner: "overlapping text" +
"clipped text" on this episode): the "Opposed — they cancel"
label used to start at x=1050 and run ~110 px off the right
edge — it is now centered in the comparison strip, fully in
frame; the bottom bands were gated open-ended (t >= A[k]) so
successive bands printed on top of each other — every band now
has an end gate and fades out as the next arrives (beat 1
A[8]/A[9] after the both-flip sentence split, beat 2
A[5]/A[6]/A[8]); the staircase's "Shelves of
chitin" label sat on the same line as the 70% band — it moves
up, clear of the band.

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
TAIL_PAD = {1: 0.16}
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


def _band_window(im, s, t, t0, t1, y=610):
    """Bottom band line gated to a WINDOW [t0, t1): fades in over
    0.6 s from t0 and back out over the 0.6 s before t1 (t1=None
    holds to the end of the beat). The Dec 27, 2026 text sweep
    found the old open-ended gates (t >= A[k]) printed successive
    bands on top of each other at the same y — every band now
    owns its window outright."""
    if t < t0 or (t1 is not None and t >= t1):
        return
    a = ease((t - t0) / 0.6)
    if t1 is not None:
        a *= 1.0 - ease((t - (t1 - 0.6)) / 0.6)
    if a <= 0:
        return
    _paste_band(im, a)
    _band_fit(im, y, s, a)


# ==================================================================
# The opening soap bubble (Dec 27, 2026) — a ray-traced sphere
# shell at half resolution, upscaled. The color of every pixel is
# the two-beam thin-film interference of the bubble's own film:
# angle-dependent Fresnel amplitudes at both interfaces, the
# Airy sum over the round trips inside the film, integrated over
# 16 wavelengths against broad camera-like RGB sensitivities
# (the narrow CIE lobes give laser colors no camera records).
# The film thickness is a
# field over the sphere — drainage makes it thin at the top and
# thick at the bottom; two travelling band systems crawl through
# it — so the Newton colors slide and swirl as the film evolves
# and the viewpoint drifts. Nothing is painted: change the
# thickness field and the colors follow the physics.
# ==================================================================
_BW, _BH = 640, 360
_BUB = {}


def _gauss_asym(x, mu, s1, s2):
    s = np.where(x < mu, s1, s2)
    return np.exp(-0.5 * ((x - mu) / s) ** 2)


def _bubble_base():
    if _BUB:
        return _BUB
    yy, xx = np.mgrid[0:_BH, 0:_BW].astype(np.float32)
    cx, cy, foc = 415.0, 172.5, 520.0
    dx = (xx - cx) / foc
    dy = (cy - yy) / foc            # y up
    dz = np.ones_like(dx)
    nrm = np.sqrt(dx * dx + dy * dy + dz * dz)
    dx, dy, dz = dx / nrm, dy / nrm, dz / nrm
    # sphere center at origin in this frame, radius R; camera (0,0,-foc)
    R = 131.0
    ocx, ocy, ocz = 0.0, 0.0, -foc
    b = ocx * dx + ocy * dy + ocz * dz
    c = ocx * ocx + ocy * ocy + ocz * ocz - R * R
    disc = b * b - c
    hit = disc > 0
    sq = np.sqrt(np.maximum(disc, 0.0))
    th = -b - sq
    px, py, pz = ocx + th * dx, ocy + th * dy, ocz + th * dz
    nx, ny, nz = px / R, py / R, pz / R
    # reflected ray (incident d, normal n): r = d - 2(d.n)n
    dn = dx * nx + dy * ny + dz * nz
    rx, ry = dx - 2 * dn * nx, dy - 2 * dn * ny
    # environment in reflection space: a lit studio cyclorama —
    # a broad overhead softbox, one bright key softbox upper-left,
    # a warm low strip. A real bubble is bright all over because
    # its surroundings are; the film's own reflectance (a few
    # percent) does the coloring.
    env = (0.20 + 0.08 * ry
           + 0.85 * np.exp(-(((rx) / 0.95) ** 2
                             + ((ry - 0.78) / 0.48) ** 2))
           + 2.60 * np.exp(-(((rx + 0.38) / 0.42) ** 2
                             + ((ry - 0.45) / 0.38) ** 2))
           + 0.42 * np.exp(-(((rx - 0.30) / 0.80) ** 2
                             + ((ry + 0.62) / 0.20) ** 2)))
    # incidence: cos_i = -d.n (d points into the surface)
    cos_i = np.clip(-dn, 0.0, 1.0)
    sin_i = np.sqrt(np.maximum(0.0, 1.0 - cos_i ** 2))
    nf = 1.33
    sin_t = np.clip(sin_i / nf, 0.0, 1.0)
    cos_t = np.sqrt(1.0 - sin_t ** 2)
    # Fresnel amplitudes, air->film and film->air (reciprocal pair)
    rs1 = (cos_i - nf * cos_t) / (cos_i + nf * cos_t)
    rp1 = (nf * cos_i - cos_t) / (nf * cos_i + cos_t)
    rs2 = (nf * cos_t - cos_i) / (nf * cos_t + cos_i)
    rp2 = (cos_t - nf * cos_i) / (cos_t + nf * cos_i)
    # wavelengths and CAMERA sensitivities: broad Gaussians, the
    # way a sensor (or a photographic bubble picture) integrates
    # the interference spectrum. Integrating the same spectrum
    # against the narrow CIE lobes instead gives laser-like,
    # out-of-gamut colors no camera would record.
    lam = np.arange(400.0, 701.0, 20.0, dtype=np.float32)
    sens = np.stack([
        np.exp(-0.5 * ((lam - 600.0) / 58.0) ** 2),
        np.exp(-0.5 * ((lam - 535.0) / 52.0) ** 2),
        np.exp(-0.5 * ((lam - 455.0) / 46.0) ** 2)], axis=1)
    cmf = sens.astype(np.float32)
    flat = cmf.sum(axis=0)                          # flat-spectrum RGB
    # background: near-black blue-grey, faint radial glow low-center
    bgx = (xx - 320.0) / 420.0
    bgy = (yy - 250.0) / 300.0
    glow = np.exp(-(bgx ** 2 + bgy ** 2)) * 10.0
    back = np.zeros((_BH, _BW, 3), dtype=np.float32)
    back[..., 0] = 9.0 + glow * 0.5
    back[..., 1] = 10.0 + glow * 0.7
    back[..., 2] = 15.0 + glow * 1.0
    _BUB.update(hit=hit, nx=nx, ny=ny, nz=nz, env=env, cos_t=cos_t,
                rs1=rs1, rp1=rp1, rs2=rs2, rp2=rp2, lam=lam, cmf=cmf,
                flat=flat, back=back,
                phi=np.arctan2(nz, nx))
    return _BUB


def _bubble_frame(t):
    """One frame of the opening bubble at full 1280x720."""
    B = _bubble_base()
    hit = B["hit"]
    ny, phi = B["ny"], B["phi"]
    # film thickness (nm): drainage profile + two crawling bands
    drain = 110.0 + 400.0 * np.power(np.clip(0.5 - 0.5 * ny, 0, 1), 1.25)
    d = (drain
         + 74.0 * np.sin(7.0 * phi + 4.5 * ny - 1.15 * t)
         + 54.0 * np.sin(11.0 * np.arccos(np.clip(ny, -1, 1))
                         - 0.62 * t + 1.7 * np.sin(3.0 * phi + 0.3 * t))
         + 30.0 * np.sin(19.0 * phi - 0.9 * t + 6.0 * ny))
    d = np.clip(d, 55.0, 720.0)
    # Airy reflectance per wavelength over the hit pixels
    idx = np.nonzero(hit)
    dd = d[idx]
    ct = B["cos_t"][idx]
    rs1, rp1, rs2, rp2 = B["rs1"][idx], B["rp1"][idx], \
        B["rs2"][idx], B["rp2"][idx]
    spec = np.zeros((dd.shape[0], 3), dtype=np.float32)
    # average over three sub-pixel thicknesses: a real film is
    # never one exact thickness inside a pixel, and the average
    # keeps the bands from going laser-narrow
    for dj in (-7.0, 0.0, 7.0):
        dth = np.clip(dd + dj, 30.0, None)
        for j, lj in enumerate(B["lam"]):
            delta = 4.0 * np.pi * 1.33 * dth * ct / float(lj)
            e = np.exp(1j * delta)
            r_s = (rs1 + rs2 * e) / (1.0 + rs1 * rs2 * e)
            r_p = (rp1 + rp2 * e) / (1.0 + rp1 * rp2 * e)
            r = 0.5 * (np.abs(r_s) ** 2 + np.abs(r_p) ** 2)
            spec += (r / 3.0)[:, None] * B["cmf"][j][None, :]
    spec = spec / np.maximum(B["flat"][None, :], 1e-6)
    img = B["back"].copy()
    env = B["env"][idx]
    # filmic shoulder: the few-percent film reflectance times a
    # bright studio needs a soft clip, not a hard one
    img[idx] = 255.0 * (1.0 - np.exp(-env[:, None] * spec * 5.5))
    im = Image.fromarray(img.astype(np.uint8), "RGB").resize((W, H),
                                                             Image.BICUBIC)
    # slow push-in + gentle bob, anchored on the bubble center
    z = 1.0 + 0.035 * clamp(t / 13.5)
    if z > 1.001:
        big = im.resize((int(W * z), int(H * z)), Image.BICUBIC)
        ox = int(830 - 830 * z)
        oy = int(345 - 345 * z) + int(5 * math.sin(0.55 * t))
        canvas = Image.new("RGB", (W, H), (10, 11, 16))
        canvas.paste(big, (ox, oy))
        im = canvas
    return im.convert("RGBA")


# ==================================================================
# Beat 1 wave staging (Dec 27, 2026; both-flip restaging the
# same day, owner ruling). One continuous wave train crosses the
# coating cross-section. All five legs share one wave clock
# Omega(t) = 2 pi FREQ * warp(t): warp runs at full rate except
# a slowed window under the first flip close-up, so the
# crest-to-trough moment crawls. Leg phases are set for exact
# continuity at every junction — except the two reflections:
# BOTH carry +pi. The coating stack is air -> MgF2 -> glass, so
# each reflection is off a denser medium and each flips its
# wave; the flips match, and what opposes the two returning
# waves is the quarter-wave round trip alone.
# ==================================================================
_LAM_AIR, _LAM_FILM = 96.0, 70.0
_FREQ = 150.0 / _LAM_AIR
_WARP_TAB = None


def _smooth01(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def _warp_rate(t):
    # slowed window under the first flip inset (37.3-41.7):
    # rate dips from 37.5, recovers by 41.5
    bump = _smooth01((t - 37.5) / 0.7) * (1.0 - _smooth01((t - 40.8) / 0.7))
    return 1.0 - 0.68 * bump


def warp(t):
    global _WARP_TAB
    if _WARP_TAB is None:
        ts = np.arange(0.0, 60.0, 0.01)
        rates = np.array([_warp_rate(float(x)) for x in ts])
        cum = np.concatenate(
            [[0.0], np.cumsum((rates[:-1] + rates[1:]) * 0.005)])
        _WARP_TAB = (ts, cum)
    ts, cum = _WARP_TAB
    return float(np.interp(t, ts, cum))


def _omega(t):
    return 2.0 * math.pi * _FREQ * warp(t)


# cross-section geometry (the inherited set)
_P1 = (560.0, 372.0)      # top surface hit point
_P2 = (620.0, 420.0)      # glass interface hit point
_LEGS = [
    # (p0, p1, lambda, color, phase_add, head_speed)
    ((480.0, 180.0), _P1, _LAM_AIR, (255, 232, 170), 0.0, 150.0),
    (_P1, (660.0, 180.0), _LAM_AIR, GOLD, math.pi, 150.0),
    (_P1, _P2, _LAM_FILM, CYAN, 0.0, 150.0 * _LAM_FILM / _LAM_AIR),
    (_P2, (740.0, 180.0), _LAM_AIR, CYAN, 0.0, 150.0),
]
_LEG_LEN = [math.hypot(b[0] - a[0], b[1] - a[1])
            for a, b, *_ in _LEGS]
# phase of each leg at its own start point. The incident leg
# ends at the top surface with phase E0. The first reflection
# starts there with E0 + pi — the flip (air into the denser
# coating). The transmitted leg chains from E0 with NO jump
# (transmission never flips), runs through the film to E2 at
# the glass interface, and the second reflection starts with
# E2 + pi — the flip again (coating into the denser glass).
_E0 = 2.0 * math.pi * _LEG_LEN[0] / _LEGS[0][2]
_E2 = _E0 + 2.0 * math.pi * _LEG_LEN[2] / _LEGS[2][2]
_LEG_PHASE = [0.0, _E0 + math.pi, _E0, _E2 + math.pi]
# warped-time onsets: the incident head leaves at warp 30.59
# and reaches the top surface at 31.98, exactly as the flip
# passage begins (sentence 5a, A[4] = 31.96 + 0.02, from the
# Dec 27, 2026 both-flip re-record's timings); the first
# reflection (leg 1) and the transmission into the film
# (leg 2) BOTH start at that instant; leg 3 chains from the
# bottom reflection.
_W0 = 31.98 - _LEG_LEN[0] / _LEGS[0][5]
_T1 = _W0 + _LEG_LEN[0] / _LEGS[0][5]
_LEG_ON = [_W0, _T1, _T1, _T1 + _LEG_LEN[2] / _LEGS[2][5]]


def _leg_pts(p0, p1, lam, phase, omega, head_d, amp=12.0):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    dmax = min(L, head_d)
    n = max(8, int(dmax / 3.0))
    pts = []
    for i in range(n + 1):
        d = dmax * i / n
        env = clamp((head_d - d) / 24.0)
        disp = amp * env * math.sin(2.0 * math.pi * d / lam - omega + phase)
        pts.append((p0[0] + ux * d + nx * disp, p0[1] + uy * d + ny * disp))
    return pts


def _draw_waves(im, t, alpha):
    """The five legs over the cross-section, with a soft glow."""
    if alpha <= 0:
        return
    om = _omega(t)
    wt = warp(t)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    for i, (p0, p1, lam, col, _pa, spd) in enumerate(_LEGS):
        head = spd * (wt - _LEG_ON[i])
        if head <= 0:
            continue
        pts = _leg_pts(p0, p1, lam, _LEG_PHASE[i], om, head,
                       amp=12.0 if lam == _LAM_AIR else 9.0)
        if len(pts) < 2:
            continue
        a = int(255 * alpha * clamp(head / 30.0))
        gd.line(pts, fill=col + (a // 3,), width=9)
        fd.line(pts, fill=col + (a,), width=4 if lam == _LAM_AIR else 3)
    glow = glow.filter(ImageFilter.GaussianBlur(6))
    im.alpha_composite(glow)
    im.alpha_composite(fg)


def _ghost_paths(dr, alpha):
    for (p0, p1, _l, col, _pa, _s) in _LEGS:
        dr.line([p0, p1], fill=col + (int(alpha),), width=2)


_INSET_BOX = (768, 100, 1256, 328)


def _inset(im, t, t0, kind):
    """Magnifier replay of one reflection. kind='flip' (the
    coating's front surface) or 'flip2' (the glass beneath).
    Both reflections flip — each surface is a step up in index
    (air -> coating, coating -> glass) — so in both insets a
    wave packet runs down to the surface line and back up on a
    3.4 s cycle, eased so it crawls through the reflection
    moment, and on the way back its displacement is negated:
    the crest visibly returns as a trough."""
    a_in = ease((t - t0) / 0.5) * (1.0 - ease((t - (t0 + 3.9)) / 0.5))
    if a_in <= 0:
        return
    box = _INSET_BOX
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(lay)
    panel_box(dr, box, fill=PANEL + (242,), edge=EDGE + (255,))
    hx, hy = 1019.0, 228.0
    top = (856.0, 172.0)
    out = (1182.0, 172.0)
    if kind == "flip":
        dr.rectangle([box[0] + 3, hy, box[2] - 3, box[3] - 3],
                     fill=(86, 130, 110, 46))
        hdr, verd = "First reflection — off the coating's front", \
            "Flipped — a crest comes back as a trough"
        hcol = GOLD
    else:
        dr.rectangle([box[0] + 3, box[1] + 3, box[2] - 3, hy],
                     fill=(86, 130, 110, 40))
        dr.rectangle([box[0] + 3, hy, box[2] - 3, box[3] - 3],
                     fill=(70, 90, 130, 60))
        hdr, verd = "Second reflection — off the glass beneath", \
            "Flipped too — a crest comes back as a trough"
        hcol = CYAN
    dr.line([(820, hy), (1218, hy)], fill=(200, 200, 205, 255), width=2)
    # the packet: one coordinate s along the bent path
    cyc = 3.8
    u = ((t - t0) % cyc) / cyc
    uu = u + 0.10 * math.sin(2.0 * math.pi * u)
    seg = math.hypot(hx - top[0], hy - top[1])
    total = 2 * seg
    head = uu * total * 1.18
    lam_i, amp_i = 92.0, 20.0
    pts_in, pts_out = [], []
    steps = 110
    for i in range(steps + 1):
        s = total * i / steps
        env = clamp((head - s) / 26.0) * clamp((s - (head - 430.0)) / 26.0)
        if env <= 0:
            continue
        disp = amp_i * env * math.sin(2.0 * math.pi * (s - head) / lam_i)
        if s <= seg:
            f = s / seg
            bx, by = top[0] + (hx - top[0]) * f, top[1] + (hy - top[1]) * f
            ux, uy = (hx - top[0]) / seg, (hy - top[1]) / seg
            pts_in.append((bx - uy * disp, by + ux * disp))
        else:
            f = (s - seg) / seg
            bx, by = hx + (out[0] - hx) * f, hy + (out[1] - hy) * f
            ux, uy = (out[0] - hx) / seg, (out[1] - hy) / seg
            d2 = -disp  # both reflections negate the displacement
            pts_out.append((bx - uy * d2, by + ux * d2))
    col = GOLD if kind == "flip" else CYAN
    if len(pts_in) > 1:
        dr.line(pts_in, fill=(255, 232, 170, 255), width=4)
    if len(pts_out) > 1:
        dr.line(pts_out, fill=col + (255,), width=4)
    dr.ellipse([hx - 4, hy - 4, hx + 4, hy + 4], fill=(255, 255, 255, 255))
    text_a(lay, (box[0] + 22, box[1] + 24), hdr, F(FB, 19), hcol, 1.0)
    # centered, shrunk until it fits the panel — the no-flip
    # verdict is the longer line and ran off the panel's right
    # edge in the first proof
    vsz = 19
    while vsz > 14 and tw(F(FB, vsz), verd) > 440:
        vsz -= 1
    text_a(lay, ((box[0] + box[2]) / 2, box[3] - 30), verd, F(FB, vsz),
           (235, 235, 230), 1.0, anchor="mm")
    if a_in < 0.999:
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a_in)))
    im.alpha_composite(lay)


def _strip(im, t):
    """Comparison strip: the two returning waves on one axis —
    flipped identically, opposed by the round trip alone —
    then their sum flattening to nothing (52.8-53.6, landing
    on the spoken "cancel"), the X and the inherited line.
    Schedule from the both-flip re-record's anchors: panel in
    at 51.9 (as the round-trip bracket clears), flatten from
    52.84 ("cancel" onset 53.74, minus 0.9), panel out
    53.86-54.56; from 54.56 the caller holds the X on the
    cross-section itself."""
    box = _INSET_BOX
    a_pan = ease((t - 51.9) / 0.7) * (1.0 - ease((t - 53.86) / 0.7))
    cx, base = 1012.0, 214.0
    if a_pan > 0:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dr = ImageDraw.Draw(lay)
        panel_box(dr, box, fill=PANEL + (242,), edge=EDGE + (255,))
        text_a(lay, (box[0] + 22, box[1] + 24),
               "The two reflections, on one axis", F(FB, 19), FG, 1.0)
        dr.line([(800, base), (1224, base)], fill=(120, 120, 130, 255),
                width=2)
        flat = ease((t - 52.84) / 0.8)
        om = _omega(t)
        for col, ph in ((GOLD, 0.0), (CYAN, math.pi)):
            pts = []
            for i in range(141):
                x = 800.0 + i * 3.0
                d = amp = 16.0 * (1.0 - flat) * math.sin(
                    2.0 * math.pi * (x - 800.0) / 110.0 - om + ph)
                pts.append((x, base + d))
            dr.line(pts, fill=col + (255,), width=3)
        if t < 53.86:
            lab = "Half a cycle out of step" if t < 53.14 else \
                "Opposed — they cancel"
            lcol = FG if t < 53.14 else (255, 120, 110)
            text_a(lay, (cx, box[3] - 30), lab, F(FB, 20), lcol, 1.0,
                   anchor="mm")
        if a_pan < 0.999:
            lay.putalpha(lay.split()[3].point(lambda v: int(v * a_pan)))
        im.alpha_composite(lay)
    # the X lands inside the panel as the sum flattens and
    # fades with it; from 54.56 s the caller holds the mark on
    # the cross-section itself, at the seat the original
    # episode used
    if a_pan > 0:
        a_x = ease((t - 53.14) / 0.5) * a_pan
        if a_x > 0:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            dr = ImageDraw.Draw(lay)
            col = (255, 120, 110, int(255 * a_x))
            dr.line([(cx - 30, base - 30), (cx + 30, base + 30)],
                    fill=col, width=6)
            dr.line([(cx + 30, base - 30), (cx - 30, base + 30)],
                    fill=col, width=6)
            im.alpha_composite(lay)


def beat1(t):
    A = anchors(1)
    soap = _plate("plate-soapfilm.mp4", tail_from=0.0)
    # ---- opening: the 3D bubble, crossfading into the plate;
    # overlays exactly as the original episode carried them ----
    if t < A[2]:
        if t < 13.5:
            im = _bubble_frame(t)
        elif t < 16.0:
            plate = soap.frame(_pingpong(t, 0.45)).convert("RGBA")
            im = Image.blend(_bubble_frame(t), plate,
                             ease((t - 13.5) / 2.5))
        else:
            im = soap.frame(_pingpong(t, 0.45)).convert("RGBA")
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Now hire the same effect", F(FB, 32), FG,
               ease(t / 0.8))
        if t >= A[1]:
            _chip(im, dr, (90, 470, 470, 556), "Bare glass",
                  "About 4% reflected per surface", ease((t - A[1]) / 0.6))
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "A zoom lens may present a dozen surfaces "
                      "— the reflections compound", ease((t - A[1]) / 0.6))
        return im
    # ---- the coating cross-section (rebuilt wave staging) ----
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "A thin film, engineered", F(FB, 32), FG,
           ease((t - A[2]) / 0.6))
    dr.rectangle([300, 420, 980, 620], fill=(36, 44, 60), outline=EDGE,
                 width=2)
    dr.rectangle([300, 372, 980, 420], fill=(86, 130, 110), outline=EDGE,
                 width=2)
    text_a(im, (640, 530), "Glass", F(FB, 26), FG, 1.0, anchor="mm")
    text_a(im, (640, 396), "Coating — a quarter wavelength thick",
           F(FR, 21), (200, 240, 210), 1.0, anchor="mm")
    _ghost_paths(dr, 40)
    _draw_waves(im, t, 1.0)
    # both-flip schedule (Dec 27, 2026 re-record anchors): the
    # front-flip inset runs under "each reflection flips its
    # wave, crest for trough" (37.67-40.65), the glass-flip
    # inset follows under the tail of 5a into "The flips match"
    _inset(im, t, 37.3, "flip")
    _inset(im, t, 41.7, "flip2")
    # round-trip measure, landing on "exactly half a wavelength"
    # (5b: "exactly" 49.44, "half" 50.11)
    if 50.0 <= t < 52.3:
        a = ease((t - 50.0) / 0.5) * (1.0 - ease((t - 51.8) / 0.5))
        dr = ImageDraw.Draw(im)
        dr.line([(560, 630), (560, 646), (644, 646), (644, 630)],
                fill=(255, 255, 255, int(200 * a)), width=2)
        text_a(im, (602, 668), "Round trip: half a wavelength",
               F(FR, 19), FG, a, anchor="mm")
    _strip(im, t)
    # the cancellation mark, held on the cross-section at the
    # seat the original episode used — X at (730, 235); its
    # label used to run off the right edge from x=1050 and is
    # now centered at (1010, 250), fully in frame (text sweep)
    if t >= 54.56:
        a = ease((t - 54.56) / 0.5)
        dr = ImageDraw.Draw(im)
        col = (255, 120, 110, int(255 * a))
        dr.line([(700, 205), (760, 265)], fill=col, width=5)
        dr.line([(760, 205), (700, 265)], fill=col, width=5)
        text_a(im, (1010, 250), "Opposed — they cancel", F(FB, 26),
               (255, 120, 110), a, anchor="mm")
    if t >= A[6]:
        _chip(im, dr, (90, 120, 470, 208), "Coated surface",
              "Reflection falls to about 1%", ease((t - A[6]) / 0.6))
    if t >= word_start(1, 7, 5):
        _chip(im, dr, (830, 120, 1200, 208), "Magnesium fluoride",
              "The classic coating material",
              ease((t - word_start(1, 7, 5)) / 0.6))
    # text sweep fix: these two bands used to share y=610 with no
    # end gates and printed on top of each other from A[9] on
    _band_window(im, "The saved light is not destroyed — denied its "
                     "reflection, it goes through", t, A[8], A[9])
    _band_window(im, "Surfaces taught to interfere — the lens is "
                     "brighter for it", t, A[9], None)
    return im


def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32)
    if t < A[3] or t >= A[5]:
        pr = _plate("plate-morpho.mp4", tail_from=0.0)
        base = pr.frame(_pingpong(t, 0.45))
        if t >= A[5]:
            arr = np.asarray(base.convert("RGB")).astype(np.float32)
            shift = 0.5 + 0.5 * math.sin((t - A[5]) * 0.7)
            arr[..., 2] = np.clip(arr[..., 2] * (0.85 + 0.3 * shift), 0, 255)
            arr[..., 1] = np.clip(arr[..., 1] * (0.9 + 0.2 * shift), 0, 255)
            base = Image.fromarray(arr.astype(np.uint8), "RGB")
        im.paste(base.convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8) if t < A[3] else ease((t - A[5]) / 0.8))
        if t < A[1]:
            text_a(im, (110, 84), "Nature found the multilayer first",
                   f_big, FG, ease(t / 0.8))
        elif t < A[3]:
            text_a(im, (110, 84), "The blue of a Morpho — with no blue in it",
                   f_big, FG, ease((t - A[1]) / 0.6))
        else:
            text_a(im, (110, 84), "The blue moves as you move", f_big, FG,
                   ease((t - A[5]) / 0.8))
        if t >= A[2] and t < A[3]:
            _paste_band(im, ease((t - A[2]) / 0.6))
            _band_fit(im, 610, "Grind the wing to powder and the blue dies "
                      "— dull brown chitin is what remains",
                      ease((t - A[2]) / 0.6))
        # text sweep fix: these three bands shared y=610 with
        # open-ended gates; from A[8] all three printed at once
        _band_window(im, "Iridescence — color that will not sit still",
                     t, A[5], A[6])
        _band_window(im, "Peacock feathers, opals, beetle shells — the "
                         "same machinery, other geometries", t, A[6], A[8])
        _band_window(im, "Color from how a material is arranged — from "
                         "distances, not ingredients", t, A[8], None)
        return im
    # ---- drawn: the staircase of shelves ----
    text_a(im, (110, 84), "A staircase of thin films", f_big, FG,
           ease((t - A[3]) / 0.6))
    for i in range(6):
        y = 240 + i * 52
        for j in range(4):
            x = 330 + j * 170 - (i % 2) * 40
            dr.rectangle([x, y, x + 130, y + 16], fill=(70, 130, 200),
                         outline=EDGE, width=1)
    dr.line([240, 150, 420, 240], fill=GOLD, width=4)
    for i in range(4):
        y = 240 + i * 52
        dr.line([420 + i * 8, y, 300 - i * 30, 130], fill=(110, 170, 255),
                width=3)
    # text sweep fix: this label sat at y=620, on the same line
    # as the 70% band below it; it moves up, clear of the band
    text_a(im, (640, 558), "Shelves of chitin and air — spaced about 180 "
           "nanometres apart", F(FB, 26), FG, ease((t - A[3] - 0.5) / 0.6),
           anchor="mm")
    _band_window(im, "The stack returns around 70% of the blue light "
                     "that strikes it", t, A[4], A[5])
    return im


def main():
    render(1, beat1)
    render(2, beat2)


if __name__ == "__main__":
    main()
