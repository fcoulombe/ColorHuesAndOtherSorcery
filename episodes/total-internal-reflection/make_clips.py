"""Animated clips for the Refraction episode — What is Refraction? (1280x720).

Created for the Total Internal Reflection episode (Dec 26, 2026,
Light and Perception split of What is Refraction?). One beat rendered at
FULL segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.
Cinematic plates carry the scene beats per the owner's Dec 14,
2026 cinematic-first ruling; programmatic overlays carry the
information; the wavefront slew, the index ladder, the dispersion
curve and the critical-angle block are genuinely diagrammatic
and stay drawn:

  Beat 1 — the prism plate under the opening (refractive-index
  chip on its spoken word, air / diamond chips), then the drawn
  wavefront diagram: wide-spaced fronts above the boundary,
  bent ray and squeezed fronts below, Snell's law chip.
  Beat 2 — the drawn index ladder (air 1.00, water 1.33, crown
  about 1.52, flint nearer 1.62, diamond 2.42), then the pool
  plate with the bent-ray / dashed-sightline overlay and the
  apparent-depth band (2 m reads as about 1.5 m).
  Beat 3 — the drawn index-vs-wavelength curve, the prism plate
  for the fan (dispersion chip on its spoken word), the drawn
  three-focus lens defect and the crown + flint doublet.
  Beat 4 — the drawn glass block: rays steepening to the 90
  degree exit, the critical-angle chips (about 42 / about 49 /
  a mere 24 — the draft's rounded figures kept), the trapped
  ray, the fiber plate, and the drawn diamond trap.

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
# Diamond scene (Dec 26, 2026 rework — replaces the drawn wireframe
# gem of the split pass): photographic brilliant plate
# (clips/plate-diamond.mp4, generated still) + a ray traced with the
# reflection law on the facet lines measured from the plate itself:
# girdle y=303 (x 264..1016), table y=198, culet (642, 592).
# Path: enter the table vertically at (580, 198) -> strike the left
# pavilion wall at (580, 545), incidence 37.6 deg -> across to the
# right pavilion wall at (770, 493), incidence 67.6 deg -> up and
# out through the right crown facet at (907, 258), incidence 7.3 deg
# (diamond n = 2.42, critical angle 24.4 deg: both internal strikes
# are past it, the exit is under it), refracting away from the
# normal into the exit beam. Keyframe times land the events on the
# spoken words (timings.json sentence 12 word_starts): the ray is in
# by "trapped" (79.848), the bounces land on "facet" (81.739) and
# "facet" (82.522), the exit lands on "returned" (83.478) and the
# flash burst on "flashes" (84.870).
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


# ==================================================================
# BEAT 1 — Total Internal Reflection: The Bend That Gives Up
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        # NEW CINEMATIC OPENING (Dec 26, 2026 split): the trapped-light
        # plate (a bent glass rod glowing from inside, dark register)
        # carries the scene; a bright pulse travels a zig-zag path
        # inside the rod, bouncing wall to wall and never escaping —
        # the phenomenon itself, before the diagram explains it.
        pr = _plate("plate-trapped.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Bending away from the normal has a limit",
               f_big, FG, ease(t / 0.8))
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
        text_a(im, (110, 84), "An optical fiber — walls light can never escape",
               f_big, FG, ease((t - A[9]) / 0.8))
        if t >= A[10]:
            _paste_band(im, ease((t - A[10]) / 0.6))
            _band_fit(im, 610, "Binocular prisms fold the light path past the critical angle — mirrors replaced outright",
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
            _chip(im, dr, (x, 96, x + 360, 184), ttl, sub,
                  ease((t - A[3] - i * 0.5) / 0.6))
    if t >= A[5]:
        dr.line([ox, oy, 900, 380], fill=GOLD, width=4)
        dr.line([900, 380, 700, 590], fill=GOLD, width=4)
    w_tir = word_start(1, 6, 8)   # "total"
    if t >= w_tir:
        _chip(im, dr, (700, 470, 1120, 558), "Total internal reflection",
              "Every bit of it — perfectly", ease((t - w_tir) / 0.6))
    if t >= A[7]:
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
    print("CLIPS DONE")
