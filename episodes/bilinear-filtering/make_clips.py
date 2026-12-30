"""Animated clips for the Bilinear Filtering episode — What is
Bilinear Filtering? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
Dec 20, 2026 (Ep95, Filtering section). Four beats rendered at
FULL segment length, 30 fps, timed from the ASR sentence
anchors in timings.json. The weight diagram, the blend tree and
the minification crowd are genuinely diagrammatic and stay
drawn; the magnification comparison is the real operation —
the same texture region upscaled by PIL NEAREST and BILINEAR.
The generated floor plate carries the openings per the owner's
Dec 14, 2026 cinematic-first ruling.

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
# BEAT 1 — Four Texels and a Set of Weights
# ==================================================================
def _weights_block(im, dr, x0, y0, cell, fx, fy, show_pct, a):
    """The 2x2 block with the landing point at fractional (fx, fy);
    the four sub-rectangles are drawn, and each texel's weight is
    the area of the rectangle on the FAR side of the point."""
    cols = [texel_color(0, 0), texel_color(1, 0), texel_color(0, 1),
            texel_color(1, 1)]
    pos = [(0, 0), (1, 0), (0, 1), (1, 1)]
    for (i, j), c in zip(pos, cols):
        dr.rectangle([x0 + i * cell, y0 + j * cell, x0 + (i + 1) * cell,
                      y0 + (j + 1) * cell], fill=c,
                     outline=(10, 10, 12), width=3)
    px, py = x0 + fx * 2 * cell, y0 + fy * 2 * cell
    # far-side rectangles (each texel's weight), outlined per texel
    rects = [  # (texel, far rect) in block coordinates
        ((0, 0), (fx, fy, 1.0, 1.0)), ((1, 0), (0.0, fy, fx, 1.0)),
        ((0, 1), (fx, 0.0, 1.0, fy)), ((1, 1), (0.0, 0.0, fx, fy))]
    wts = [(1 - fx) * (1 - fy), fx * (1 - fy), (1 - fx) * fy, fx * fy]
    for ((i, j), (rx0, ry0, rx1, ry1)), w in zip(rects, wts):
        dr.rectangle([x0 + rx0 * 2 * cell, y0 + ry0 * 2 * cell,
                      x0 + rx1 * 2 * cell, y0 + ry1 * 2 * cell],
                     outline=FG, width=2)
        if show_pct:
            text_a(im, (x0 + i * cell + cell / 2, y0 + j * cell + cell / 2),
                   f"{w * 100:.1f}%", F(FB, 34), FG, a, anchor="mm")
    dr.line([px, y0, px, y0 + 2 * cell], fill=(255, 255, 255), width=2)
    dr.line([x0, py, x0 + 2 * cell, py], fill=(255, 255, 255), width=2)
    dr.ellipse([px - 10, py - 10, px + 10, py + 10], fill=(255, 255, 255),
               outline=(10, 10, 12), width=3)
    return wts


def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Bilinear filtering — a committee of four",
           f_big, FG, ease(t / 0.8))
    if t < A[4]:
        fx = 0.30 + 0.06 * math.sin(t * 0.4)
        fy = 0.42 + 0.05 * math.sin(t * 0.31 + 1.0)
        _weights_block(im, dr, 240, 170, 150, fx, fy, False,
                       ease(t / 0.8))
        if t >= A[3]:
            text_a(im, (W / 2, 540),
                   "A texel's weight is the area of the rectangle on the far side",
                   f_lab, GOLD, ease((t - A[3]) / 0.6), anchor="mm")
        text_a(im, (W / 2, 600), "Weighted by how close the point sits to it",
               f_sm, MUT, ease((t - A[1]) / 0.6), anchor="mm")
        return im
    if t < A[6]:
        # ---- the three blends ----
        a = ease((t - A[4]) / 0.7)
        cols = [texel_color(0, 0), texel_color(1, 0), texel_color(0, 1),
                texel_color(1, 1)]
        for (i, j), c in zip(((0, 0), (1, 0), (0, 1), (1, 1)), cols):
            dr.rectangle([180 + i * 130, 200 + j * 130, 290 + i * 130,
                          310 + j * 130], fill=c, outline=(10, 10, 12),
                         width=3)
        top = mix(cols[0], cols[1], 0.7)
        bot = mix(cols[2], cols[3], 0.7)
        dr.ellipse([520 - 26, 235 - 26, 520 + 26, 235 + 26], fill=top,
                   outline=FG, width=3)
        dr.ellipse([520 - 26, 365 - 26, 520 + 26, 365 + 26], fill=bot,
                   outline=FG, width=3)
        arrow(dr, (430, 235), (488, 235), fill=GOLD, width=3)
        arrow(dr, (430, 365), (488, 365), fill=GOLD, width=3)
        res = mix(top, bot, 0.45)
        dr.ellipse([760 - 34, 300 - 34, 760 + 34, 300 + 34], fill=res,
                   outline=FG, width=3)
        arrow(dr, (552, 262), (716, 292), fill=GOLD, width=3)
        arrow(dr, (552, 338), (716, 308), fill=GOLD, width=3)
        text_a(im, (330, 480), "Blend the top pair — blend the bottom pair",
               f_lab, FG, a, anchor="mm")
        text_a(im, (760, 480), "Then blend the two results", f_lab, FG, a,
               anchor="mm")
        if t >= A[5]:
            text_a(im, (W / 2, 600),
                   "Do the axes in the other order — the answer is the same",
                   f_lab, CYAN, ease((t - A[5]) / 0.6), anchor="mm")
        return im
    # ---- the worked example: a quarter across, halfway down ----
    a = ease((t - A[6]) / 0.7)
    _weights_block(im, dr, 240, 170, 150, 0.25, 0.5, True, a)
    text_a(im, (900, 260), "A quarter of the way across", f_lab, FG, a)
    text_a(im, (900, 300), "Halfway down", f_lab, FG, a)
    text_a(im, (900, 380), "The four weights always sum to one", f_lab,
           GOLD, a)
    text_a(im, (900, 420), "Nothing created, nothing lost", f_sm, MUT, a)
    w_bi = word_start(1, 7, 7)    # "bilinear" (interpolation)
    if t >= w_bi:
        _chip(im, dr, (856, 96, 1216, 184), "Bilinear interpolation",
              "Its name in image processing", ease((t - w_bi) / 0.6))
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "Averages only mean anything in linear light — decoded from sRGB first",
                  ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — Magnification, Fixed
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Magnification, fixed", f_big, FG, ease(t / 0.8))
    crop = (96, 96, 160, 160)
    left = TEX.crop(crop).resize((430, 430), Image.NEAREST)
    right = TEX.crop(crop).resize((430, 430), Image.BILINEAR)
    im.paste(left, (110, 170)); im.paste(right, (740, 170))
    dr = ImageDraw.Draw(im)
    sx = 110 + (0.5 + 0.42 * math.sin(t * 0.25)) * 430
    dr.line([sx, 170, sx, 600], fill=(255, 255, 255), width=3)
    sx2 = 740 + (0.5 + 0.42 * math.sin(t * 0.25)) * 430
    dr.line([sx2, 170, sx2, 600], fill=(255, 255, 255), width=3)
    text_a(im, (325, 640), "Point sampling — the color steps", f_lab, FG,
           1.0, anchor="mm")
    text_a(im, (955, 640), "Bilinear — the color glides", f_lab, GOLD, 1.0,
           anchor="mm")
    if A[2] <= t < A[5]:
        text_a(im, (W / 2, 130), "The blocks dissolve into gradients",
               f_lab, CYAN, ease((t - A[2]) / 0.6), anchor="mm")
    if t >= A[5]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 560, "What it cannot do is sharpen — a crisp edge comes out softened",
                  ease((t - A[5]) / 0.6))
    w_lin = word_start(2, 7, 16)  # "linear"
    if t >= w_lin:
        _chip(im, dr, (430, 96, 850, 168), "Magnification filter",
              "The sane answer is Linear", ease((t - w_lin) / 0.6))
    return im


# ==================================================================
# BEAT 3 — One Level Is Not Enough
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if A[3] <= t < A[5]:
        text_a(im, (110, 84), "Gentle minification is kinder", f_big, FG,
               ease((t - A[3]) / 0.6))
        gentle = TEX.resize((192, 192), Image.BILINEAR).resize(
            (430, 430), Image.NEAREST)
        im.paste(gentle, (425, 150))
        dr = ImageDraw.Draw(im)
        text_a(im, (W / 2, 630),
               "At three-quarter size, the four weighted samples hold up",
               f_lab, FG, ease((t - A[4]) / 0.6), anchor="mm")
        return im
    text_a(im, (110, 84), "One level is not enough", f_big, FG,
           ease(t / 0.8))
    # the crowd: a 16x16 field of texels; one pixel covers ~10x10;
    # bilinear still reads only four of them
    x0, y0, cell = 240, 170, 26
    for j in range(16):
        for i in range(16):
            dr.rectangle([x0 + i * cell, y0 + j * cell, x0 + (i + 1) * cell,
                          y0 + (j + 1) * cell], fill=texel_color(i, j),
                         outline=(10, 10, 12), width=1)
    dr.rectangle([x0 + 3 * cell, y0 + 4 * cell, x0 + 13 * cell,
                  y0 + 14 * cell], outline=CYAN, width=4)
    text_a(im, (x0 + 8 * cell, y0 + 14 * cell + 30),
           "One pixel's footprint", f_sm, CYAN, 1.0, anchor="mm")
    for (i, j) in ((7, 8), (8, 8), (7, 9), (8, 9)):
        dr.rectangle([x0 + i * cell, y0 + j * cell, x0 + (i + 1) * cell,
                      y0 + (j + 1) * cell], outline=GOLD, width=4)
    text_a(im, (900, 300), "Bilinear reads these four", f_lab, GOLD, 1.0)
    text_a(im, (900, 344), "Four voices out of a crowd of hundreds",
           f_sm, MUT, 1.0)
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "The true average would visit every texel — four hundred fetches for one pixel",
                  ease((t - A[6]) / 0.6))
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 560, "The average is taken over the wrong set — four texels, of four hundred",
                  ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 4 — The Fix Is a Smaller Texture
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[4]:
        text_a(im, (110, 84), "Three texels instead of four", f_big, FG,
               ease(t / 0.8))
        # the triangle: three texels, lopsided weights
        tri = [(440, 220), (700, 220), (570, 440)]
        cols = [texel_color(0, 0), texel_color(1, 0), texel_color(0, 1)]
        for (x, y), c in zip(tri, cols):
            dr.ellipse([x - 62, y - 62, x + 62, y + 62], fill=c,
                       outline=FG, width=3)
        dr.polygon(tri, outline=MUT, width=2)
        dr.ellipse([570 - 10, 300 - 10, 570 + 10, 300 + 10],
                   fill=(255, 255, 255))
        text_a(im, (570, 540), "Lopsided weights skew the texture visibly",
               f_lab, FG, ease((t - A[0]) / 0.8), anchor="mm")
        w_n64 = word_start(4, 0, 11)  # "Nintendo"
        if t >= w_n64:
            _chip(im, dr, (850, 96, 1210, 184), "Nintendo 64",
                  "3-point filtering — triangulation bias",
                  ease((t - w_n64) / 0.6))
        return im
    if t < A[6]:
        text_a(im, (110, 84), "The two ends take different settings",
               f_big, FG, ease((t - A[4]) / 0.6))
        for k, (lab, val) in enumerate((("Magnification filter", "Linear"),
                                        ("Minification filter", "Linear"))):
            y = 240 + k * 130
            panel_box(dr, [240, y, 1040, y + 96])
            text_a(im, (280, y + 48), lab, f_lab, FG, 1.0, anchor="lm")
            text_a(im, (1000, y + 48), val, f_lab, GOLD, 1.0, anchor="rm")
        text_a(im, (W / 2, 560), "Nothing forces the same answer at both ends of the zoom",
               f_lab, FG, ease((t - A[4]) / 0.8), anchor="mm")
        return im
    # ---- precompute the average ----
    a = ease((t - A[6]) / 0.7)
    text_a(im, (110, 84), "Average the texture in advance — once", f_big,
           FG, a)
    im.paste(TEX.resize((300, 300), Image.NEAREST), (170, 210))
    dr = ImageDraw.Draw(im)
    arrow(dr, (500, 360), (620, 360), fill=GOLD, width=5)
    small = TEX.resize((150, 150), Image.BILINEAR)
    im.paste(small, (660, 285))
    text_a(im, (320, 545), "The original", f_sm, MUT, a, anchor="mm")
    text_a(im, (735, 470), "The smaller copy, kept beside it", f_sm, FG, a,
           anchor="mm")
    text_a(im, (1000, 330), "Pay for it once, in memory", f_lab, GOLD, a)
    text_a(im, (1000, 374), "Instead of forever, in fetches", f_lab, GOLD, a)
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "That pre-averaged family of copies is the mip chain",
                  ease((t - A[8]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
