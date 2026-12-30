"""Animated clips for the Trilinear Filtering episode — What
is Trilinear Filtering? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
Dec 20, 2026 (Ep97, Filtering section). Four beats rendered at
FULL segment length, 30 fps, timed from the ASR sentence
anchors in timings.json. The generated floor plate carries
the band and footprint beats per the owner's Dec 14, 2026
cinematic-first ruling; the two-level blend, the sampler menu
and the square-vs-stretched footprint are genuinely
diagrammatic and stay drawn.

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




LEVELS = [TEX]
for _k in range(8):
    LEVELS.append(LEVELS[-1].resize(
        (max(1, LEVELS[-1].width // 2), max(1, LEVELS[-1].height // 2)),
        Image.BOX))


# ==================================================================
# BEAT 1 — A Seam at a Fixed Distance
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    pr = _plate("plate-floor.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease(t / 0.8))
    text_a(im, (110, 84), "One specific embarrassment: the band", f_big,
           FG, ease(t / 0.8))
    # the seam: a bright line across the floor that sweeps slowly
    # with the camera, exactly as the narration describes
    sy = 400 + 60 * math.sin(t * 0.30)
    if t >= A[1]:
        a = ease((t - A[1]) / 0.7)
        dr.line([40, sy + 26, 1240, sy - 26], fill=mix(BG, GOLD, a),
                width=5)
        text_a(im, (180, sy - 84), "Crisp — one level", f_lab,
               mix(BG, FG, a), a)
        text_a(im, (180, sy + 62), "Soft, correctly — the next level",
               f_lab, mix(BG, FG, a), a)
    if t >= A[7]:
        # staircase vs ramp, drawn small at lower left
        gx, gy = 90, 560
        dr.line([gx, gy, gx + 300, gy], fill=MUT, width=2)
        dr.line([(gx, gy), (gx + 75, gy), (gx + 75, gy - 26),
                 (gx + 150, gy - 26), (gx + 150, gy - 52),
                 (gx + 225, gy - 52), (gx + 225, gy - 78),
                 (gx + 300, gy - 78)], fill=RED, width=3)
        dr.line([gx, gy, gx + 300, gy - 78], fill=CYAN, width=3)
        text_a(im, (gx, gy + 30), "Levels are a staircase; distance is a ramp",
               f_sm, FG, ease((t - A[7]) / 0.6))
    if t >= A[10]:
        _paste_band(im, ease((t - A[10]) / 0.6))
        _band_fit(im, 610, "A crawling artifact is one the eye cannot unsee",
                  ease((t - A[10]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — Bilinear Twice, Then Blend
# ==================================================================
def _level_panel(im, dr, x, y, level_img, label, point=(0.62, 0.42)):
    panel_box(dr, [x, y, x + 340, y + 300])
    img = level_img.resize((280, 200), Image.NEAREST)
    im.paste(img, (x + 30, y + 56))
    dr = ImageDraw.Draw(im)
    px, py = x + 30 + point[0] * 280, y + 56 + point[1] * 200
    for (i, j) in ((0, 0), (1, 0), (0, 1), (1, 1)):
        cx, cy = x + 30 + (point[0] // 0.5 + i) * 140, \
            y + 56 + (point[1] // 0.5 + j) * 100
    dr.ellipse([px - 8, py - 8, px + 8, py + 8], fill=(255, 255, 255),
               outline=(10, 10, 12), width=3)
    text_a(im, (x + 170, y + 28), label, F(FB, 24), FG, 1.0, anchor="mm")
    return (px, py)


def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Bilinear twice, then blend", f_big, FG,
           ease(t / 0.8))
    if t >= A[1]:
        text_a(im, (1050, 120), "Level 3.6", F(FB, 64), GOLD,
               ease((t - A[1]) / 0.6), anchor="mm")
    _level_panel(im, dr, 120, 170, LEVELS[3], "Level 3 — bilinear")
    _level_panel(im, dr, 820, 170, LEVELS[4], "Level 4 — bilinear")
    # the blend bar with its marker at 60%
    bx0, bx1, by = 330, 950, 560
    c3 = LEVELS[3].getpixel((150 * LEVELS[3].width // TEX.width,
                             110 * LEVELS[3].height // TEX.height))
    c4 = LEVELS[4].getpixel((150 * LEVELS[4].width // TEX.width,
                             110 * LEVELS[4].height // TEX.height))
    grad = Image.new("RGB", (bx1 - bx0, 34))
    for x in range(bx1 - bx0):
        grad.paste(mix(c3, c4, x / (bx1 - bx0)), (x, 0, x + 1, 34))
    im.paste(grad, (bx0, by))
    dr = ImageDraw.Draw(im)
    mx = bx0 + 0.6 * (bx1 - bx0)
    dr.line([mx, by - 12, mx, by + 46], fill=(255, 255, 255), width=4)
    text_a(im, (bx0, by + 66), "Level 3", f_sm, FG, 1.0)
    text_a(im, (bx1, by + 66), "Level 4", f_sm, FG, 1.0, anchor="rm")
    if t >= A[5]:
        text_a(im, (mx, by - 44), "60%", f_lab, GOLD,
               ease((t - A[5]) / 0.6), anchor="mm")
    if t >= A[6]:
        for k in range(8):
            x = 470 + k * 44
            dr.ellipse([x, 498, x + 20, 518],
                       fill=GOLD if k < 4 else CYAN)
        text_a(im, (640, 664), "Eight texels per sample — two bilinear lookups and a blend",
               f_lab, FG, ease((t - A[6]) / 0.6), anchor="mm")
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 610, "Three linears: trilinear", ease((t - A[9]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — The Menu It Completes
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "The sampler asks three questions", f_big, FG,
           ease(t / 0.8))
    rows = [("Magnification filter", "Nearest", "Linear", 1),
            ("Minification filter", "Nearest", "Linear", 1),
            ("Between levels", "Jump", "Blend", 1)]
    highlight_row = 0 if t < A[3] else (1 if t < A[4] else 2)
    for k, (lab, o1, o2, pick) in enumerate(rows):
        y = 190 + k * 120
        a = 1.0 if (t >= A[2] and k <= highlight_row) or t >= A[5] else 0.45
        text_a(im, (110, y + 30), lab, f_lab, mix(BG, FG, a), a)
        for m, opt in enumerate((o1, o2)):
            x = 620 + m * 260
            chosen = (m == pick)
            fill = mix(BG, GOLD, 0.30) if chosen else PANEL
            edge = GOLD if chosen else EDGE
            panel_box(dr, [x, y, x + 220, y + 62], fill=mix(BG, fill, a),
                      edge=mix(BG, edge, a))
            text_a(im, (x + 110, y + 31), opt, f_lab,
                   mix(BG, FG if chosen else MUT, a), a, anchor="mm")
    if t >= A[6]:
        text_a(im, (110, 580), "Point sampling — one corner: hard choices everywhere",
               f_lab, FG, ease((t - A[6]) / 0.6))
    if t >= A[7]:
        text_a(im, (110, 622), "Bilinear within a level, levels still jumping — the middle",
               f_lab, FG, ease((t - A[7]) / 0.6))
    if t >= A[8]:
        _chip(im, dr, (800, 560, 1210, 648), "Trilinear",
              "Linear within, linear between",
              ease((t - A[8]) / 0.6))
    w_gl = word_start(3, 8, 21)   # "linear" (mipmap linear)
    if t >= w_gl:
        _chip(im, dr, (70, 96, 480, 184), "Linear Mipmap Linear",
              "Its full OpenGL name is the recipe",
              ease((t - w_gl) / 0.6))
    if t >= A[9]:
        _chip(im, dr, (800, 96, 1210, 184), "Vulkan",
              "The same menu as two dials — filter × mipmap mode",
              ease((t - A[9]) / 0.6))
    if t >= A[12]:
        _paste_band(im, ease((t - A[12]) / 0.6))
        _band_fit(im, 610, "Eight texels where bilinear reads four — the cheaper corners never went away",
                  ease((t - A[12]) / 0.6))
    return im


# ==================================================================
# BEAT 4 — The Limit of Squares
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "The limit of squares", f_big, FG, ease(t / 0.8))
    # a drawn floor in perspective: converging texel grid
    hz = 210
    for k in range(9):
        y = hz + (k / 8) ** 1.7 * 420
        dr.line([70, y, 1210, y], fill=(70, 70, 82), width=2)
    for k in range(-6, 7):
        dr.line([640 + k * 46, hz, 640 + k * 190, 630], fill=(70, 70, 82),
                width=2)
    # near footprint: a square; far footprint: long and thin
    dr.rectangle([250, 470, 390, 610], outline=GOLD, width=4)
    text_a(im, (320, 656), "Near — a square", f_sm, GOLD, 1.0, anchor="mm")
    if t >= A[3]:
        a = ease((t - A[3]) / 0.7)
        dr.polygon([(560, 268), (880, 268), (960, 300), (500, 300)],
                   outline=mix(BG, CYAN, a), width=4)
        text_a(im, (730, 240), "Far — many texels long, few texels wide",
               f_sm, mix(BG, CYAN, a), a, anchor="mm")
    if t >= A[5]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 610, "Fine enough across — and the long direction shimmers, starved of averaging",
                  ease((t - A[5]) / 0.6))
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 560, "Coarse enough along — and the wide direction drowns in blur",
                  ease((t - A[6]) / 0.6))
    if t >= A[7]:
        text_a(im, (W / 2, 130), "On a runway the ratio runs to tens — and worse toward the horizon",
               f_lab, RED, ease((t - A[7]) / 0.6), anchor="mm")
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 610, "Stop demanding a square — sample the footprint the pixel actually has",
                  ease((t - A[9]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
