"""Animated clips for the Delta E episode — What is Delta E? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
Dec 20, 2026 (Ep91 of the 108-episode order). Four beats rendered at
FULL segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.
The cinematic swatch plate carries the opening; the rest is
genuinely diagrammatic and stays drawn: a schematic Lab space (axes
labeled, no numeric scales), the JND ruler (the designed 1 and
Mahy et al.'s re-measured 2.3 for CIE76 only, per the draft), the
CIE94 weights, CIEDE2000's five corrections, and the brightness
axis that carries the story into HDR and ΔE ITP. The region panels
in beat 2 are perceptual illustrations of the narration's claim,
not calibrated renderings.

PIL + numpy + stdlib only (the Mac build must run this). Plates are
read through the PlateReader below and ping-ponged so there is no
loop join.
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
TAIL_PAD = {1: 0.61, 2: 0.61, 3: 0.61}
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


def _fit_left(im, x, y, s, alpha, size=32, max_w=1060, col=FG):
    """Left-anchored bold line, font shrunk until it fits max_w."""
    sz = size
    while sz > 16 and tw(F(FB, sz), s) > max_w:
        sz -= 1
    text_a(im, (x, y), s, F(FB, sz), col, alpha)


def _fit_center(im, y, s, alpha, size=25, max_w=1170, col=MUT, bold=False):
    """Centered line, font shrunk until it fits max_w."""
    path = FB if bold else FR
    sz = size
    while sz > 15 and tw(F(path, sz), s) > max_w:
        sz -= 1
    text_a(im, (W / 2, y), s, F(path, sz), col, alpha, anchor="mm")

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
    max_w = (box[2] - box[0]) - 24  # label never wider than its chip
    if sub:
        sz = 30
        while sz > 14 and tw(F(FB, sz), title) > max_w:
            sz -= 1
        text_a(im, (cx, box[1] + 34), title, F(FB, sz), title_col, alpha,
               anchor="mm")
        sz = 19
        while sz > 12 and tw(F(FR, sz), sub) > max_w:
            sz -= 1
        text_a(im, (cx, box[1] + 68), sub, F(FR, sz), MUT, alpha, anchor="mm")
    else:
        sz = 32
        while sz > 14 and tw(F(FB, sz), title) > max_w:
            sz -= 1
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, F(FB, sz), title_col, alpha, anchor="mm")



# ==================================================================
# Shared drawing helpers for this episode — a schematic Lab space
# (oblique projection; axes labeled, no numeric scales printed)
# and the JND ruler
# ==================================================================
def _fade(t, t0, d=0.6):
    return ease((t - t0) / d)


def _lab_space(im, dr, ox, oy, sc, a, p1=None, p2=None, dist_u=0.0):
    """Draw the Lab axes at origin (ox, oy); optional two color
    points with a dashed distance line growing with dist_u."""
    if a <= 0:
        return
    L = (ox, oy - 300 * sc)
    A1 = (ox + 250 * sc, oy + 90 * sc)
    B1 = (ox - 210 * sc, oy + 110 * sc)
    for tip, lab, col in ((L, "L*", FG), (A1, "a*", RED), (B1, "b*", BLUE)):
        dr.line([(ox, oy), tip], fill=mix(BG, MUT, a), width=3)
        text_a(im, (tip[0], tip[1] - 26), lab, F(FB, 24), col, a, anchor="mm")
    if p1 and p2:
        q1 = (ox + p1[0] * sc, oy - p1[1] * sc + p1[2] * sc)
        q2 = (ox + p2[0] * sc, oy - p2[1] * sc + p2[2] * sc)
        for q, col in ((q1, GOLD), (q2, CYAN)):
            dr.ellipse([q[0] - 10, q[1] - 10, q[0] + 10, q[1] + 10],
                       fill=mix(BG, col, a))
        if dist_u > 0:
            n = 9
            for i in range(n):
                u0 = i / n
                u1 = min(1.0, u0 + 0.55 / n)
                if u0 > dist_u:
                    break
                xa = q1[0] + (q2[0] - q1[0]) * u0
                ya = q1[1] + (q2[1] - q1[1]) * u0
                xb = q1[0] + (q2[0] - q1[0]) * min(u1, dist_u)
                yb = q1[1] + (q2[1] - q1[1]) * min(u1, dist_u)
                dr.line([xa, ya, xb, yb], fill=mix(BG, FG, a), width=3)
        mx, my = (q1[0] + q2[0]) / 2, (q1[1] + q2[1]) / 2 - 30
        text_a(im, (mx, my), "ΔE", F(FB, 34), FG, a * clamp(dist_u + 0.3),
               anchor="mm")


def _lab_flat(im, dr, a, dist_u=0.0):
    """CIE76 Lab construction as a clean FLAT 2D diagram (Dec 29, 2026
    redraw, replacing the perspective 3D axes that struck through the
    headline): two flat panels side by side on the dark ground, both
    fully below the headline zone (panels start at y=170; the headline
    sits at y=84). Left panel: the a*-b* chromatic plane viewed
    straight on — horizontal a* axis, vertical b* axis crossing at a
    neutral origin, two bold color points with a bold straight
    ΔE distance line growing with dist_u. Right panel: a vertical
    L* lightness axis with the same two points' heights marked in
    their colors. All strokes >= 4 px, points r=13."""
    if a <= 0:
        return
    # Left panel — the a*-b* plane, straight on
    panel_box(dr, (70, 170, 620, 560), fill=mix(BG, PANEL, a),
              edge=mix(BG, EDGE, a), width=2)
    ox, oy = 345, 365  # neutral origin
    arrow(dr, (105, oy), (585, oy), fill=mix(BG, MUT, a), width=5, head=14)
    arrow(dr, (ox, 530), (ox, 200), fill=mix(BG, MUT, a), width=5, head=14)
    text_a(im, (552, 336), "a*", F(FB, 26), RED, a, anchor="mm")
    text_a(im, (376, 216), "b*", F(FB, 26), BLUE, a, anchor="mm")
    p1, p2 = (255, 290), (465, 440)  # the two colors (gold, cyan)
    if dist_u > 0:
        ex = p1[0] + (p2[0] - p1[0]) * dist_u
        ey = p1[1] + (p2[1] - p1[1]) * dist_u
        dr.line([p1, (ex, ey)], fill=mix(BG, FG, a), width=6)
    for q, col, lab, lo in ((p1, GOLD, "1", (227, 264)),
                            (p2, CYAN, "2", (494, 466))):
        dr.ellipse([q[0] - 13, q[1] - 13, q[0] + 13, q[1] + 13],
                   fill=mix(BG, col, a), outline=mix(BG, FG, a), width=3)
        text_a(im, lo, lab, F(FB, 24), col, a, anchor="mm")
    text_a(im, (398, 320), "ΔE", F(FB, 34), FG, a * clamp(dist_u + 0.3),
           anchor="mm")
    # Right panel — the L* lightness axis, same two points' heights
    panel_box(dr, (660, 170, 910, 560), fill=mix(BG, PANEL, a),
              edge=mix(BG, EDGE, a), width=2)
    lx = 745
    arrow(dr, (lx, 525), (lx, 215), fill=mix(BG, MUT, a), width=5, head=14)
    text_a(im, (lx, 192), "L*", F(FB, 26), FG, a, anchor="mm")
    for yy, col, lab in ((305, GOLD, "1"), (415, CYAN, "2")):
        dr.line([(lx, yy), (835, yy)], fill=mix(BG, col, a), width=5)
        dr.ellipse([lx - 10, yy - 10, lx + 10, yy + 10],
                   fill=mix(BG, col, a), outline=mix(BG, FG, a), width=3)
        text_a(im, (858, yy), lab, F(FB, 24), col, a, anchor="lm")


def _jnd_ruler(im, dr, y, marker_u, a, label=None):
    x0, x1 = 190, 1090
    dr.line([x0, y, x1, y], fill=mix(BG, MUT, a), width=3)
    for v in range(0, 11):
        x = x0 + (x1 - x0) * v / 10
        dr.line([x, y - 10, x, y + 10], fill=mix(BG, MUT, a), width=2)
    mx = x0 + (x1 - x0) * (0.10 + 0.13 * marker_u)
    dr.polygon([(mx, y - 34), (mx - 11, y - 12), (mx + 11, y - 12)],
               fill=mix(BG, GOLD, a))
    if label:
        text_a(im, (mx, y - 58), label, F(FB, 22), GOLD, a, anchor="mm")


# ==================================================================
# BEAT 1 — A Ruler for Color Difference
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    if t < A[4]:
        pr = _plate("plate-swatches.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        _paste_band(im, ease(t / 0.8))
        if t < A[2]:
            text_a(im, (W / 2, 636), "One is the standard — the other is supposed to match it",
                   f_lab, FG, ease(t / 0.8), anchor="mm")
        else:
            text_a(im, (W / 2, 636), "How different are they — different to look at?",
                   f_lab, GOLD, _fade(t, A[2]), anchor="mm")
        return im
    if t < A[6]:
        a = _fade(t, A[4])
        _lab_space(im, dr, 420, 430, 1.0, a, p1=(60, 120, 30),
                   p2=(120, 170, 55), dist_u=_fade(t, A[4], 1.2))
        text_a(im, (820, 240), "Delta E", F(FB, 44), FG, a)
        text_a(im, (820, 292), "One number for the size of a color difference",
               f_lab, MUT, a)
        text_a(im, (820, 330), "as a person sees it", f_lab, MUT, a)
        if t >= A[5]:
            text_a(im, (820, 420), "E — from the German Empfindung:", f_sm,
                   FG, _fade(t, A[5]))
            text_a(im, (820, 452), "sensation", f_sm, GOLD, _fade(t, A[5]))
        return im
    if t < A[9]:
        text_a(im, (110, 84), "The anchor: 1 = a just-noticeable difference",
               f_big, FG, _fade(t, A[6]))
        _jnd_ruler(im, dr, 330, 0.0, _fade(t, A[6]), label="1 — just noticeable")
        if t >= A[7]:
            _chip(im, dr, (190, 420, 590, 516), "Below 1", "A match",
                  _fade(t, A[7]))
        if t >= A[8]:
            _chip(im, dr, (690, 420, 1090, 516), "A few units", "A visible miss",
                  _fade(t, A[8]))
        return im
    _fit_left(im, 110, 84, "Four formulas — each built because the one before measured some colors wrong",
              _fade(t, A[9]), size=32, max_w=W - 220)
    names = ["CIE76", "CIE94", "CIEDE2000", "ΔE ITP"]
    x = 70
    for i, n in enumerate(names):
        _chip(im, dr, (x, 250, x + 260, 336), n, "", _fade(t, A[9], 0.4 + i * 0.2))
        x += 295
    _fit_center(im, 430, "Build a space where equal distances mean equal differences — then measure the distance",
                _fade(t, A[9]), size=25, max_w=W - 110, col=MUT)
    if t >= A[11]:
        _paste_band(im, _fade(t, A[11]))
        text_a(im, (W / 2, 636), "The whole history of Delta E is that space refusing to cooperate",
               f_lab, GOLD, _fade(t, A[11]), anchor="mm")
    return im


# ==================================================================
# BEAT 2 — 1976: The Straight Line
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 20)
    if t < A[3]:
        a = _fade(t, A[0])
        text_a(im, (110, 84), "CIE76 — pure geometry", f_big, FG, a)
        _lab_flat(im, dr, a,
                  dist_u=_fade(t, A[1], 1.4) if t >= A[1] else 0.0)
        if t >= A[2]:
            steps = ["Three differences", "Squared", "Added", "Square-rooted"]
            y = 220
            for i, s in enumerate(steps):
                text_a(im, (950, y), s, f_lab, FG, _fade(t, A[2], 0.3 + i * 0.25))
                y += 52
        return im
    if t < A[6]:
        text_a(im, (110, 84), "Lab's promise: distances are perceptually even",
               f_big, FG, _fade(t, A[3]))
        if t >= A[4]:
            text_a(im, (110, 128), "They are not.", f_lab, RED, _fade(t, A[4]))
        if t >= A[5]:
            panels = [(70, (232, 202, 44), (240, 214, 66), "Saturated yellows",
                       "Barely visible"),
                      (470, (108, 108, 108), (152, 152, 152), "Dull greys",
                       "Shouts"),
                      (870, (52, 74, 178), (86, 66, 158), "Blues",
                       "Miscounted worst of all")]
            text_a(im, (W / 2, 196), "The same distance in Lab — three different sights",
                   f_lab, MUT, _fade(t, A[5]), anchor="mm")
            for x, c1, c2, lab, sub in panels:
                a = _fade(t, A[5])
                panel_box(dr, (x, 250, x + 340, 470), fill=mix(BG, PANEL, a),
                          edge=mix(BG, EDGE, a))
                dr.rectangle([x + 30, 290, x + 160, 390],
                             fill=mix(BG, c1, a))
                dr.rectangle([x + 180, 290, x + 310, 390],
                             fill=mix(BG, c2, a))
                text_a(im, (x + 170, 428), lab, f_sm, FG, a, anchor="mm")
                text_a(im, (x + 170, 512), sub, f_lab, GOLD, a, anchor="mm")
        return im
    if t < A[9]:
        text_a(im, (110, 84), "Even the anchor slipped", f_big, FG,
               _fade(t, A[6]))
        u = ease(clamp((t - A[7]) / 1.6)) if t >= A[7] else 0.0
        _jnd_ruler(im, dr, 360, u, _fade(t, A[6]),
                   label="JND ≈ 2.3" if u > 0.5 else "Designed: JND = 1")
        if t >= A[7]:
            text_a(im, (W / 2, 470),
                   "Mahy and colleagues, 1994 — re-measured against real discrimination data",
                   f_lab, MUT, _fade(t, A[7]), anchor="mm")
            text_a(im, (W / 2, 522),
                   "The first mark was in the wrong place — and the marks were unevenly spaced",
                   f_lab, FG, _fade(t, A[7]), anchor="mm")
        return im
    text_a(im, (W / 2, 320), "Industry did not abandon it — it patched it.",
           f_big, FG, _fade(t, A[9]), anchor="mm")
    if t >= A[10]:
        text_a(im, (W / 2, 384), "Twice.", F(FB, 44), GOLD, _fade(t, A[10]),
               anchor="mm")
    return im


# ==================================================================
# BEAT 3 — 1994 and 2000: Teaching the Ruler Where It Stands
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 20)
    if t < A[3]:
        text_a(im, (110, 84), "CIE94 — stop treating every difference alike",
               f_big, FG, _fade(t, A[0]))
        rows = [("Lightness difference", 0.55), ("Chroma difference", 0.80),
                ("Hue difference", 0.65)]
        y = 190
        for i, (lab, wgt) in enumerate(rows):
            a = _fade(t, A[1], 0.3 + i * 0.25) if t >= A[1] else 0.0
            if a > 0:
                text_a(im, (150, y + 26), lab, f_lab, FG, a, anchor="lm")
                dr.rectangle([560, y + 8, 560 + 380, y + 44],
                             outline=mix(BG, MUT, a), width=2)
                dr.rectangle([560, y + 8, 560 + int(380 * wgt), y + 44],
                             fill=mix(BG, CYAN, a))
                text_a(im, (990, y + 26), "÷ weight", f_sm, MUT, a, anchor="lm")
            y += 84
        if t >= A[2]:
            text_a(im, (150, 480), "A chroma difference between vivid colors counts for less",
                   f_sm, FG, _fade(t, A[2]))
            text_a(im, (150, 512), "than the same difference between two greys",
                   f_sm, FG, _fade(t, A[2]))
        return im
    if t < A[4]:
        a = _fade(t, A[3])
        text_a(im, (W / 2, 240), "Two sets of weights — an admission that the viewing job changes the ruler",
               f_lab, FG, a, anchor="mm")
        _chip(im, dr, (190, 330, 590, 426), "Graphic arts", "", a)
        _chip(im, dr, (690, 330, 1090, 426), "Textiles", "", a)
        return im
    if t < A[7]:
        text_a(im, (110, 84), "CIEDE2000 — rebuilt around the failure data",
               f_big, FG, _fade(t, A[4]))
        corr = ["Lightness weight", "Chroma weight", "Hue weight",
                "Near-neutral re-stretch", "Blue rotation term"]
        x, y = 90, 200
        for i, c in enumerate(corr):
            a = _fade(t, A[4], 0.4 + i * 0.22)
            _chip(im, dr, (x, y, x + 350, y + 88), c, "", a)
            x += 385
            if i == 2:
                x, y = 280, 330
        if t >= A[5]:
            text_a(im, (W / 2, 500),
                   "No longer a distance — a fitted instrument, twenty-some steps of arithmetic",
                   f_lab, MUT, _fade(t, A[5]), anchor="mm")
        if t >= A[6]:
            text_a(im, (W / 2, 552), "It worked — still the reference formula today",
                   f_lab, GOLD, _fade(t, A[6]), anchor="mm")
        return im
    a = _fade(t, A[7])
    dr.rectangle([150, 260, 1130, 330], outline=mix(BG, MUT, a), width=2)
    dr.rectangle([150, 260, 640, 330], fill=mix(BG, CYAN, a))
    text_a(im, (395, 240), "≈ 100 cd/m²", f_lab, FG, a, anchor="mm")
    text_a(im, (W / 2, 380), "Its world: paint chips and print, in ordinary light",
           f_lab, FG, a, anchor="mm")
    if t >= A[8]:
        text_a(im, (W / 2, 470), "The series has been somewhere brighter.",
               F(FB, 30), GOLD, _fade(t, A[8]), anchor="mm")
    return im


# ==================================================================
# BEAT 4 — ΔE ITP: The Difference Metric Goes HDR
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 24); f_sm = F(FR, 20)
    if t < A[2]:
        text_a(im, (110, 84), "CIEDE2000's verified range", f_big, FG,
               _fade(t, A[0]))
        x0, x1, y = 170, 1110, 330
        dr.line([x0, y, x1, y], fill=MUT, width=3)
        import math as _m
        def bx(v):
            return x0 + (x1 - x0) * (_m.log10(v) + 0.0) / 4.0
        for v, lab in ((1, "1"), (100, "100"), (1000, "1,000"), (10000, "10,000")):
            dr.line([bx(v), y - 12, bx(v), y + 12], fill=MUT, width=2)
            text_a(im, (bx(v), y + 40), lab, f_sm, MUT, _fade(t, A[0]),
                   anchor="mm")
        text_a(im, (x1, y - 44), "cd/m²", f_sm, MUT, _fade(t, A[0]),
               anchor="rm")
        a = _fade(t, A[0])
        dr.rectangle([bx(1), y - 66, bx(100), y - 30], outline=mix(BG, CYAN, a),
                     width=3)
        text_a(im, ((bx(1) + bx(100)) / 2, y - 92), "CIEDE2000 — verified",
               f_sm, CYAN, a, anchor="mm")
        if t >= A[1]:
            aa = _fade(t, A[1])
            for xx in range(int(bx(1000)), int(x1), 14):
                dr.line([xx, y - 60, xx + 7, y - 30], fill=mix(BG, GOLD, aa),
                        width=2)
            text_a(im, ((bx(1000) + x1) / 2, y - 92), "HDR — a thousand and beyond",
                   f_sm, GOLD, aa, anchor="mm")
            text_a(im, (W / 2, 520), "In 2019 the television world built its own",
                   f_lab, FG, aa, anchor="mm")
        return im
    if t < A[5]:
        text_a(im, (110, 84), "ΔE ITP — Recommendation BT.2124 (ITU, 2019)",
               f_big, FG, _fade(t, A[2]))
        if t >= A[2]:
            text_a(im, (110, 130), "Lab is left behind.", f_lab, RED,
                   _fade(t, A[2]))
        if t >= A[3]:
            a = _fade(t, A[3])
            chips = [("I", "Intensity"), ("Ct", "Chroma — teal-orange"),
                     ("Cp", "Chroma — purple-green")]
            x = 90
            for ti, su in chips:
                _chip(im, dr, (x, 230, x + 340, 330), ti, su, a)
                x += 380
            text_a(im, (W / 2, 420), "Distance in ICtCp, multiplied by 720",
                   f_lab, FG, a, anchor="mm")
        if t >= A[4]:
            text_a(im, (W / 2, 500),
                   "Once again: 1 lands on a just-noticeable difference",
                   f_lab, GOLD, _fade(t, A[4]), anchor="mm")
            text_a(im, (W / 2, 546),
                   "Same ambition as 1976 — stretched across the full HDR range",
                   f_sm, MUT, _fade(t, A[4]), anchor="mm")
        return im
    _paste_band(im, _fade(t, A[5]))
    text_a(im, (W / 2, 300), "Every formula assumed two colors measured under one light, for one observer",
           f_lab, FG, _fade(t, A[5]), anchor="mm")
    if t >= A[6]:
        text_a(im, (W / 2, 636),
               "Next: when two colors measure identical — and still are not the same",
               f_lab, GOLD, _fade(t, A[6]), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
