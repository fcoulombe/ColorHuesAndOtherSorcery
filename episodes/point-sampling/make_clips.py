"""Animated clips for the Point Sampling episode — What is Point
Sampling? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
Dec 20, 2026 (Ep94, opening the Filtering section). Four beats
rendered at FULL segment length (no looping in the build),
30 fps true unique frames, timed from the ASR sentence anchors
in timings.json. The generated floor plate carries the opening
and the minification scene beats per the owner's Dec 14, 2026
cinematic-first ruling; the texel grids, the Voronoi cell, the
magnification blocks and the fetch scatter are genuinely
diagrammatic and stay drawn. The shimmer of beat 4 is the real
artifact: a perspective checkerboard sampled with nearest
neighbor while the camera drifts — the false waves are the
sampling's own, not a drawing of them.

PIL + numpy + stdlib only (the Mac build must run this).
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

TAIL_PAD = {1: 0.49, 2: 0.40, 3: 0.25}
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


class PlateReader:
    """Sequential frame source for one plate clip (see the
    Reflection episode's make_clips.py for the full rationale:
    ffmpeg rawvideo pipe, forward reads only, cached tail)."""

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


def _top_band():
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
    idx (1-based), from timings.json word_starts — chips land on the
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


# ------------------------------------------------------------------
# The section's shared test texture (256x256): checkerboard field,
# fine checker, diagonal stripes, a disc and a gradient ramp — every
# filtering failure shows on it.
def make_texture():
    n = 256
    y, x = np.mgrid[0:n, 0:n]
    checker = ((x // 16) + (y // 16)) % 2
    base = np.where(checker[..., None], np.array([198, 190, 172]),
                    np.array([64, 68, 84])).astype(np.uint8)
    fine = ((x + y) % 2)
    m = (x >= 128) & (y < 128)
    base[m] = np.where(fine[m][..., None], np.array([235, 235, 228]),
                       np.array([28, 28, 34])).astype(np.uint8)
    stripes = (((x + y) // 10) % 2)
    m = (x < 128) & (y >= 128)
    base[m] = np.where(stripes[m][..., None], np.array([205, 92, 60]),
                       np.array([242, 202, 92])).astype(np.uint8)
    d = (x - 64) ** 2 + (y - 64) ** 2
    base[d < 28 ** 2] = np.array([92, 172, 222])
    m = (x >= 128) & (y >= 128)
    g = ((x - 128) / 127.0 * 255).astype(np.uint8)
    ramp = np.stack([g, np.full(g.shape, 120, np.uint8),
                     (255 - g.astype(int)).astype(np.uint8)], axis=-1)
    base[m] = ramp[m]
    return Image.fromarray(base, "RGB")


TEX = make_texture()
TEX_NEAREST_BIG = TEX.resize((1024, 1024), Image.NEAREST)

# Texel palette for the drawn grids (sampled from the texture's
# own regions, so the diagrams and the texture agree).
PALETTE = [(198, 190, 172), (64, 68, 84), (92, 172, 222),
           (205, 92, 60), (242, 202, 92), (110, 220, 130),
           (150, 120, 220), (235, 235, 228)]


def texel_color(i, j):
    return PALETTE[(i * 3 + j * 5 + (i * j) % 3) % len(PALETTE)]


def draw_grid(dr, x0, y0, cell, nx, ny, hl=None, hl_col=GOLD, hl_w=5):
    for j in range(ny):
        for i in range(nx):
            c = texel_color(i, j)
            dr.rectangle([x0 + i * cell, y0 + j * cell,
                          x0 + (i + 1) * cell, y0 + (j + 1) * cell],
                         fill=c, outline=(10, 10, 12), width=2)
            dr.ellipse([x0 + i * cell + cell / 2 - 4, y0 + j * cell
                        + cell / 2 - 4, x0 + i * cell + cell / 2 + 4,
                        y0 + j * cell + cell / 2 + 4], fill=(12, 12, 16))
    if hl is not None:
        i, j = hl
        dr.rectangle([x0 + i * cell, y0 + j * cell, x0 + (i + 1) * cell,
                      y0 + (j + 1) * cell], outline=hl_col, width=hl_w)


# ==================================================================
# BEAT 1 — The Question Every Lookup Answers
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[5]:
        pr = _plate("plate-floor.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        if t < A[2]:
            text_a(im, (110, 84), "Every texture ends up in the same place",
                   f_big, FG, ease(t / 0.8))
        else:
            text_a(im, (110, 84), "A texture is a grid of stored samples — texels",
                   f_big, FG, ease((t - A[2]) / 0.6))
            _paste_band(im, ease((t - A[4]) / 0.6))
            _band_fit(im, 610, "Which texels stand for this pixel, and in what proportion?",
                      ease((t - A[4]) / 0.6))
        return im
    dr = ImageDraw.Draw(im)
    if t < A[10]:
        # ---- the two shapes of the question ----
        a = ease((t - A[5]) / 0.7)
        text_a(im, (110, 84), "The question comes in two shapes", f_big, FG, a)
        # left: magnification — one texel paints many pixels
        panel_box(dr, [90, 150, 610, 600])
        text_a(im, (350, 182), "Magnification", f_lab, FG, a, anchor="mm")
        text_a(im, (350, 214), "Too little data", f_sm, MUT, a, anchor="mm")
        dr.rectangle([170, 280, 290, 400], fill=texel_color(1, 1),
                     outline=FG, width=3)
        arrow(dr, (320, 340), (400, 340), fill=GOLD, width=4)
        for j in range(3):
            for i in range(3):
                dr.rectangle([420 + i * 42, 262 + j * 42, 462 + i * 42,
                              304 + j * 42], fill=texel_color(1, 1),
                             outline=(10, 10, 12), width=2)
        text_a(im, (350, 500), "One texel must paint a whole region", f_sm,
               FG, a, anchor="mm")
        # right: minification — many texels become one pixel
        panel_box(dr, [670, 150, 1190, 600])
        text_a(im, (930, 182), "Minification", f_lab, FG, a, anchor="mm")
        text_a(im, (930, 214), "Too much data", f_sm, MUT, a, anchor="mm")
        draw_grid(dr, 740, 262, 30, 4, 4)
        arrow(dr, (890, 322), (970, 322), fill=GOLD, width=4)
        dr.rectangle([1000, 292, 1060, 352], fill=texel_color(2, 2),
                     outline=FG, width=3)
        text_a(im, (930, 500), "Dozens of texels must become one color",
               f_sm, FG, a, anchor="mm")
        return im
    # ---- matched size, misaligned grids ----
    a = ease((t - A[10]) / 0.7)
    text_a(im, (110, 84), "Even at matched size, the grids need not agree",
           f_big, FG, a)
    draw_grid(dr, 340, 190, 100, 6, 4)
    # the pixel's footprint, shifted half a texel: parts of four texels
    fx, fy = 340 + 250, 190 + 150
    dr.rectangle([fx, fy, fx + 100, fy + 100], outline=CYAN, width=5)
    for (i, j) in ((2, 1), (3, 1), (2, 2), (3, 2)):
        dr.rectangle([340 + i * 100, 190 + j * 100, 340 + (i + 1) * 100,
                      190 + (j + 1) * 100], outline=GOLD, width=3)
    text_a(im, (fx + 50, fy - 34), "One pixel", f_lab, CYAN, a, anchor="mm")
    text_a(im, (W / 2, 652), "Shifted half a texel, one pixel covers parts of four texels",
           f_lab, FG, a, anchor="mm")
    if t >= A[12]:
        _paste_band(im, ease((t - A[12]) / 0.6))
        _band_fit(im, 610, "The first answer is the simplest imaginable",
                  ease((t - A[12]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — One Texel, No Questions Asked
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Point sampling asks nothing", f_big, FG,
           ease(t / 0.8))
    # the landing point wanders slowly; the nearest texel wins
    px = 640 + 150 * math.sin(t * 0.35)
    py = 380 + 110 * math.sin(t * 0.23 + 1.2)
    x0, y0, cell = 340, 180, 100
    ni = min(5, max(0, int((px - x0) // cell)))
    nj = min(3, max(0, int((py - y0) // cell)))
    bold = t >= A[6]
    draw_grid(dr, x0, y0, cell, 6, 4, hl=(ni, nj),
              hl_col=GOLD, hl_w=7 if bold else 5)
    if bold:
        dr.rectangle([x0 + ni * cell, y0 + nj * cell, x0 + (ni + 1) * cell,
                      y0 + (nj + 1) * cell], outline=FG, width=2)
        text_a(im, (x0 + ni * cell + cell / 2, y0 + nj * cell - 30),
               "Its cell — every point here is closest to this texel",
               f_sm, FG, ease((t - A[6]) / 0.6), anchor="mm")
    dr.ellipse([px - 9, py - 9, px + 9, py + 9], fill=(255, 255, 255),
               outline=(10, 10, 12), width=3)
    text_a(im, (px + 18, py - 26), "The pixel lands here", f_sm, FG, 1.0)
    if t >= A[6]:
        # piecewise-constant step trace along the point's path row
        gx, gy = 340, 620
        dr.line([gx, gy, gx + 600, gy], fill=MUT, width=2)
        steps = [(0, 1), (150, 1), (150, 0), (320, 0), (320, 2), (470, 2),
                 (470, 1), (600, 1)]
        pts = []
        for dx, lv in steps:
            pts.append((gx + dx, gy - lv * 22))
        dr.line(pts, fill=CYAN, width=3)
        text_a(im, (gx + 600, gy + 26), "Piecewise constant — flat, then a step",
               f_sm, CYAN, ease((t - A[6]) / 0.6), anchor="rm")
    w_nn = word_start(2, 2, 7)    # "nearest" (neighbor)
    if t >= w_nn:
        _chip(im, dr, (880, 96, 1210, 184), "Nearest neighbor",
              "The method's other name", ease((t - w_nn) / 0.6))
    w_v = word_start(2, 6, 16)    # "Voronoi"
    if t >= w_v:
        _chip(im, dr, (70, 96, 400, 184), "Voronoi diagram",
              "Each texel owns its cell", ease((t - w_v) / 0.6))
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 610, "A filter you choose on purpose — not a fallback you suffer",
                  ease((t - A[9]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — Up Close: Honest Blocks
# ==================================================================
_SPRITE = [
    ".XX.XX.",
    "XXXXXXX",
    "XX.XXX.",
    ".XXXXX.",
    "..XXX..",
    ".XX.XX.",
    "XX...XX",
]

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[4]:
        text_a(im, (110, 84), "Magnified with point sampling: honest blocks",
               f_big, FG, ease(t / 0.8))
        small = TEX.crop((32, 32, 96, 96)).resize((150, 150), Image.NEAREST)
        im.paste(small, (150, 250))
        text_a(im, (225, 428), "The texture", f_sm, MUT, 1.0, anchor="mm")
        arrow(dr, (330, 325), (430, 325), fill=GOLD, width=4)
        big = TEX.crop((32, 32, 96, 96)).resize((480, 480), Image.NEAREST)
        im.paste(big, (470, 130))
        dr.line([470, 610 - 160, 950, 610 - 430], fill=RED, width=4)
        text_a(im, (700, 652), "Edges stair-step — no in-between color is ever computed",
               f_lab, FG, ease((t - A[1]) / 0.6), anchor="mm")
        return im
    if t < A[8]:
        text_a(im, (110, 84), "Sometimes the blocks are exactly right",
               f_big, FG, ease((t - A[4]) / 0.6))
        cell = 56
        x0, y0 = 150, 190
        for j, row in enumerate(_SPRITE):
            for i, ch in enumerate(row):
                if ch == "X":
                    dr.rectangle([x0 + i * cell, y0 + j * cell,
                                  x0 + (i + 1) * cell, y0 + (j + 1) * cell],
                                 fill=(255, 120, 90), outline=(10, 10, 12),
                                 width=2)
        text_a(im, (x0 + 3 * cell, y0 + 7 * cell + 34),
               "Pixel art — drawn texel by texel", f_lab, FG,
               ease((t - A[5]) / 0.6), anchor="mm")
        # a one-texel border that stays one texel wide
        bx, by = 760, 230
        dr.rectangle([bx, by, bx + 360, by + 240], outline=None)
        for u in range(4):
            dr.rectangle([bx + u, by + u, bx + 360 - u, by + 240 - u],
                         outline=(240, 240, 235), width=1)
        dr.rectangle([bx, by, bx + 360, by + 240], outline=GOLD, width=4)
        text_a(im, (bx + 180, by + 274),
               "A border drawn one texel wide stays one texel wide",
               f_sm, FG, ease((t - A[7]) / 0.6), anchor="mm")
        return im
    # ---- data labels: 7 and 9 do not average ----
    text_a(im, (110, 84), "Data is not color — labels cannot be averaged",
           f_big, FG, ease((t - A[8]) / 0.6))
    for k, (lab, col) in enumerate((("7", CYAN), ("9", GOLD))):
        x = 240 + k * 340
        dr.rectangle([x, 220, x + 260, 480], fill=mix(BG, col, 0.35),
                     outline=col, width=4)
        text_a(im, (x + 130, 350), lab, F(FB, 120), FG, 1.0, anchor="mm")
        text_a(im, (x + 130, 512), f"Object {lab}", f_lab, FG, 1.0,
               anchor="mm")
    if t >= A[9]:
        a = ease((t - A[9]) / 0.6)
        dr.rectangle([890, 220, 1150, 480], fill=(30, 30, 36),
                     outline=MUT, width=3)
        text_a(im, (1020, 350), "8?", F(FB, 120), MUT, a, anchor="mm")
        dr.line([905, 465, 1135, 235], fill=RED, width=6)
        text_a(im, (1020, 512), "Does not exist", f_lab, RED, a, anchor="mm")
    if t >= A[11]:
        _paste_band(im, ease((t - A[11]) / 0.6))
        _band_fit(im, 610, "The nearest texel is the only answer that never invents",
                  ease((t - A[11]) / 0.6))
    return im


# ==================================================================
# BEAT 4 — Far Away: The Shimmer
# ==================================================================
_SHIM = {}

def _shimmer_frame(t):
    """Perspective checkerboard floor, point-sampled, camera
    drifting: the moiré false waves are produced by the sampling
    itself. Computed at half resolution and upscaled."""
    if "maps" not in _SHIM:
        w2, h2 = 640, 360
        hz = 150.0
        yy, xx = np.mgrid[0:h2, 0:w2].astype(np.float32)
        z = np.where(yy > hz, 900.0 / np.maximum(yy - hz, 1.0), 0.0)
        u = (xx - w2 / 2) * z / 60.0
        _SHIM["maps"] = (u, z, yy > hz)
    u, z, ground = _SHIM["maps"]
    du = t * 0.55
    dv = t * 0.9
    cu = np.floor(u + du).astype(np.int64)
    cv = np.floor(z * 2.2 + dv).astype(np.int64)
    chk = ((cu + cv) % 2).astype(np.float32)
    img = np.zeros((360, 640, 3), np.float32)
    img[..., 0] = 40 + chk * 150
    img[..., 1] = 42 + chk * 145
    img[..., 2] = 52 + chk * 130
    horizon_glow = np.clip(1.0 - np.abs(np.mgrid[0:360, 0:640][0] - 150)
                           / 90.0, 0, 1) * 26
    img += horizon_glow[..., None]
    img[~ground] = np.array([16, 16, 24], np.float32)
    return Image.fromarray(img.astype(np.uint8), "RGB").resize(
        (W, H), Image.NEAREST)


def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[8]:
        im.paste(_shimmer_frame(t).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Minification — one pixel covers hundreds of texels",
               f_big, FG, ease(t / 0.8))
        if t >= A[5]:
            _paste_band(im, ease((t - A[5]) / 0.6))
            _band_fit(im, 610, "Regular patterns collapse into broad false waves",
                      ease((t - A[5]) / 0.6))
        if t >= A[6]:
            _paste_band(im, ease((t - A[6]) / 0.6))
            _band_fit(im, 560, "The picture is not blurred; it is lying — differently every frame",
                      ease((t - A[6]) / 0.6))
        return im
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "The twist: far away, the cheap method is not even fast",
           f_big, FG, ease((t - A[8]) / 0.6))
    draw_grid(dr, 150, 190, 62, 8, 6)
    # neighboring pixels fetch scattered texels: jumping arrows
    pts = [(1, 1), (6, 4), (2, 5), (7, 0), (0, 3), (5, 2)]
    xy = [(150 + i * 62 + 31, 190 + j * 62 + 31) for i, j in pts]
    for k in range(len(xy) - 1):
        arrow(dr, xy[k], xy[k + 1], fill=RED, width=3, head=12)
    for (x, y) in xy:
        dr.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(255, 255, 255))
    text_a(im, (930, 300), "Fetches jump", f_lab, RED, 1.0)
    text_a(im, (930, 340), "instead of sweeping", f_lab, RED, 1.0)
    text_a(im, (930, 404), "Caches miss", f_lab, FG, 1.0)
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 610, "Blocks up close, shimmer far away — the simplest answer fails at both ends",
                  ease((t - A[9]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
