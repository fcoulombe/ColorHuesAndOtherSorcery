"""Animated clips for the TAA episode — What is TAA?
(1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
the same day (Ep103, Anti-Aliasing section). Four beats rendered
at FULL segment length (no looping in the build), 30 fps true
unique frames, timed from the ASR sentence anchors in
timings.json. The jitter sequence is the real Halton(2,3) the
narration names; the accumulation, reprojection and ghosting
are shown, not described.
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
TAIL_PAD = {1: 0.21, 2: 0.51, 3: 0.36}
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

def _bottom_band():
    """Soft black gradient band across the lower frame (contrast pattern)."""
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

def _paste_band(im, a):
    if a <= 0:
        return
    band = BAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))

_TJ = None

def word_start(idx, s, w):
    """Fitted onset of DISPLAY word w of sentence s (0-based) of beat
    idx (1-based), from timings.json word_starts — chips land on the
    spoken word, per the series chip rule."""
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]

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
# A small game-like plate: skyline, lit windows, bright orb.
# ==================================================================
def _scene(size, shift=0.0):
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    img = np.zeros((size, size, 3), np.float32)
    img[:] = (1.15 - yy / size)[..., None] * np.array([16, 20, 32]) + \
        np.array([10, 12, 16])
    rng = np.random.default_rng(9)
    for bx, bw, bh, tone in [(0.05, 0.16, 0.45, 44), (0.24, 0.13, 0.62, 34),
                             (0.40, 0.20, 0.38, 52), (0.63, 0.12, 0.55, 38),
                             (0.78, 0.17, 0.42, 47)]:
        x0 = int((bx + shift) * size) % size
        y0 = int(size * (1 - bh))
        img[y0:, x0:min(size, x0 + int(bw * size))] = tone
        for wy in range(y0 + 8, size - 8, 14):
            for wx in range(x0 + 5, min(size, x0 + int(bw * size)) - 5, 12):
                if rng.random() < 0.4:
                    img[wy:wy + 5, wx:wx + 4] = (240, 200, 110)
    ox, oy = int((0.70 + shift) * size) % size, int(size * 0.22)
    rr = (xx - ox) ** 2 + (yy - oy) ** 2
    img[rr < 18 ** 2] = (250, 244, 230)
    img[int(size * 0.86):] = (26, 30, 26)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def _wheel(dr, cx, cy, r, ang, col, width=11, spokes=9):
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=width)
    for i in range(spokes):
        a = ang + i * 2 * math.pi / spokes
        dr.line([cx, cy, cx + r * math.cos(a), cy + r * math.sin(a)],
                fill=col, width=width)


_RNG1 = np.random.default_rng(103)


# ==================================================================
# BEAT 1 — Two Techniques, One Name
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t < A[4]:
        # The older meaning: the wagon wheel, strobed by the frame rate.
        frame = int(t * 24)
        true_ang = frame * (2 * math.pi * 7.3 / 24)
        samp_ang = (frame % 9) / 9 * 2 * math.pi * round(7.3 * 9) / 9
        _wheel(dr, 330, 380, 190, true_ang * 0.15, (70, 76, 92, 255))
        _wheel(dr, 330, 380, 190, -frame * 0.045, GOLD + (255,))
        text_a(im, (330, 606), "Sampled at 24 frames a second, it turns backward",
               F(FR, 23), MUT, 1.0, anchor="mm")
        _wheel(dr, 950, 380, 190, frame * 0.5, (70, 76, 92, 255))
        blur = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(blur)
        for k in range(6):
            _wheel(bd, 950, 380, 190, frame * 0.5 + k * 0.06,
                   GOLD + (60,))
        im.alpha_composite(blur.filter(ImageFilter.GaussianBlur(2)))
        text_a(im, (950, 606), "Its old toolbox: exposure and blur",
               F(FR, 23), MUT, 1.0, anchor="mm")
        _paste_band(im, 1.0)
        _band_fit(im, 668, "The older meaning: a class of techniques against time itself", 1.0)
        return im
    # The modern technique: supersampling spread across time.
    base = _scene(400)
    frames = 1
    if t >= A[6]:
        frames = 1 + int(min(63, (t - A[6]) * 6))
    noise = 30.0 / math.sqrt(frames)
    arr = np.asarray(base.convert("RGB")).astype(np.float32)
    noisy = arr + _RNG1.normal(0, noise, arr.shape[:2])[..., None]
    left = Image.fromarray(np.clip(noisy, 0, 255).astype(np.uint8)).convert("RGBA")
    im.alpha_composite(left, (80, 150))
    dr.rectangle([80, 150, 480, 550], outline=EDGE + (255,), width=2)
    text_a(im, (280, 578), "A few samples this frame, a few more next",
           F(FR, 23), MUT, 1.0, anchor="mm")
    if t >= A[6]:
        text_a(im, (280, 612), f"Frame {frames} of the accumulation",
               F(FR, 23), GREEN, ease((t - A[6]) / 0.6), anchor="mm")
    rt = _scene(400, shift=0.012 * math.sin(t * 0.8))
    im.alpha_composite(rt, (800, 150))
    dr.rectangle([800, 150, 1200, 550], outline=EDGE + (255,), width=2)
    text_a(im, (1000, 578), "Every frame's work, kept and blended",
           F(FR, 23), MUT, 1.0, anchor="mm")
    if t >= A[7]:
        _chip(im, dr, (780, 60, 1010, 128), "Halo: Reach", None,
              ease((t - A[7]) / 0.6))
        _chip(im, dr, (1026, 60, 1216, 128), "Crysis 2", None,
              ease((t - A[7] - 0.3) / 0.6))
    _paste_band(im, 1.0)
    _band_fit(im, 668, "The modern TAA: supersampling, amortized across time", 1.0)
    return im


# ==================================================================
# BEAT 2 — Jitter and the History Buffer
# ==================================================================
HALTON = [(0.5, 1 / 3), (0.25, 2 / 3), (0.75, 1 / 9), (0.125, 4 / 9),
          (0.625, 7 / 9), (0.375, 2 / 9), (0.875, 5 / 9), (0.0625, 8 / 9)]


def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    jx, jy, js = 80, 150, 400
    dr.rectangle([jx, jy, jx + js, jy + js], outline=(150, 158, 175, 255),
                 width=3)
    frame = int(t * 8) % 8
    for k, (hx, hy) in enumerate(HALTON):
        x, y = jx + hx * js, jy + hy * js
        cur = k == frame
        r = 11 if cur else 6
        col = GOLD if cur else (90, 98, 118)
        dr.ellipse([x - r, y - r, x + r, y + r], fill=col + (255,))
    _cap2 = "One pixel — sampled at a new position every frame"
    _szc2 = 23
    while _szc2 > 15 and tw(F(FR, _szc2), _cap2) > 540:
        _szc2 -= 1
    text_a(im, (jx + js // 2, jy + js + 28),
           _cap2, F(FR, _szc2),
           MUT, 1.0, anchor="mm")
    w = word_start(2, 1, 31)
    if t >= w:
        _chip(im, dr, (600, 150, 1000, 232), "Halton sequence",
              "The nudges, spread evenly", ease((t - w) / 0.6))
    if t >= A[4]:
        # the history buffer: a stack of past frames under the new one
        for k in range(4):
            off = (4 - k) * 16
            dr.rectangle([640 + off, 300 - off, 640 + off + 400, 300 - off + 260],
                         outline=(90, 98, 118, 255), width=2)
        dr.rectangle([640, 300, 1040, 560], outline=GOLD + (255,), width=3)
        text_a(im, (640, 592), "The history buffer: every frame blended into the last",
               F(FR, 22), MUT, ease((t - A[4]) / 0.6))
    if t >= A[6]:
        wy = 640
        k = ease((t - A[6]) / 2.2)
        dr.line([80, wy, 80 + 340 * k, wy - 40 * k], fill=FG + (255,), width=3)
        text_a(im, (80, wy + 34),
               "Hold still: dozens of samples, quietly gathered",
               F(FR, 22), GREEN, ease((t - A[6]) / 0.6))
    if t >= A[7]:
        _chip(im, dr, (880, 600, 1210, 668), "After a cut",
              "The buffer starts over from nothing",
              ease((t - A[7]) / 0.6), title_col=RED)
    return im


# ==================================================================
# BEAT 3 — Reprojection and Rejection
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    cx = 330 + 250 * (0.5 - 0.5 * math.cos(t * 0.45))
    pcx = 330 + 250 * (0.5 - 0.5 * math.cos(max(0.0, t - 1 / 30) * 0.45))
    cy, r = 360, 95
    dr.ellipse([pcx - r, cy - r, pcx + r, cy + r],
               outline=(120, 170, 230, 255), width=3)
    if t >= A[6]:
        dr.rectangle([cx + r - 6, cy - r, cx + r + 44, cy + r],
                     fill=(150, 60, 50, 255))
        text_a(im, (cx + r + 58, cy - 14),
               "Revealed this frame:", F(FB, 22), RED,
               ease((t - A[6]) / 0.6), anchor="lm")
        text_a(im, (cx + r + 58, cy + 16),
               "no honest past", F(FR, 22), RED,
               ease((t - A[6]) / 0.6), anchor="lm")
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(214, 120, 70, 255))
    if t >= A[2]:
        for a in (-0.5, 0.0, 0.5):
            x0 = pcx + r * math.cos(a) * 0.7
            y0 = cy + r * math.sin(a) * 0.7
            arrow(dr, (x0, y0), (x0 + (cx - pcx), y0),
                  fill=(120, 170, 230, 255))
    _paste_band(im, 1.0)
    _band_fit(im, 616, "Reprojection: history is fetched from where the surface was", 1.0)
    if t >= A[7]:
        _chip(im, dr, (850, 480, 1210, 562), "Ghosting",
              "The truck's colors, smeared across the wall",
              ease((t - A[7]) / 0.6), title_col=RED)
    if t >= A[8]:
        bx, by, cell = 850, 140, 44
        cols = [(120, 90, 70), (150, 110, 80), (110, 80, 60),
                (140, 100, 75), (235, 235, 240), (130, 95, 70),
                (115, 85, 65), (145, 105, 78), (125, 92, 72)]
        for k, c in enumerate(cols):
            x, y = bx + (k % 3) * cell, by + (k // 3) * cell
            dr.rectangle([x, y, x + cell - 3, y + cell - 3], fill=c + (255,))
        dr.rectangle([bx - 8, by - 8, bx + 3 * cell + 5, by + 3 * cell + 5],
                     outline=GOLD + (255,), width=3)
        _xh = "Cross-examination: depth and color, checked"
        _szx = 23
        while _szx > 14 and tw(F(FB, _szx), _xh) > 420:
            _szx -= 1
        text_a(im, (bx, by + 3 * cell + 148), _xh, F(FB, _szx), GOLD,
               ease((t - A[8]) / 0.6))
        _xf = "Fail, and the pixel starts over from this frame"
        _szf = 21
        while _szf > 13 and tw(F(FR, _szf), _xf) > 420:
            _szf -= 1
        _wf3 = word_start(3, 8, 28)
        text_a(im, (bx, by + 3 * cell + 182), _xf, F(FR, _szf),
               MUT, ease((t - _wf3) / 0.6) if t >= _wf3 else 0.0)
    return im


# ==================================================================
# BEAT 4 — Softness, Ghosts, and the Default
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t >= A[2]:
        for j, soft in enumerate((False, True)):
            x0, y0 = 60 + 610 * j, 130
            lines = Image.new("RGBA", (540, 230), (18, 20, 26, 255))
            ld = ImageDraw.Draw(lines)
            for i in range(26):
                x = 10 + i * 20
                ld.line([x, 16, x + 60, 214], fill=(225, 228, 235, 255),
                        width=2)
            if soft:
                lines = lines.filter(ImageFilter.GaussianBlur(1.6))
            im.alpha_composite(lines, (x0, y0))
            dr.rectangle([x0, y0, x0 + 540, y0 + 230],
                         outline=EDGE + (255,), width=2)
            text_a(im, (x0 + 270, y0 + 256),
                   "One frame alone" if not soft else "Blended history: a little soft",
                   F(FR, 23), MUT, ease((t - A[2]) / 0.6), anchor="mm")
    if t >= A[0] and t < A[2]:
        gy = 300
        gx = 220 + 640 * ((t - A[0]) / 1.6 % 1.0)
        for k in range(4):
            a = 1 - k * 0.24
            col = tuple(int(c * a) for c in (240, 200, 110))
            dr.ellipse([gx - k * 46 - 26, gy - 26, gx - k * 46 + 26, gy + 26],
                       outline=col + (255,), width=4)
        _paste_band(im, ease((t - A[0]) / 0.6))
        _band_fit(im, 616, "Wrong one way: ghosts trail behind everything that moves",
                  ease((t - A[0]) / 0.6))
    if t >= A[1] and t < A[2]:
        _band_fit(im, 668, "Wrong the other way: the accumulation never builds",
                  ease((t - A[1]) / 0.6))
    if t >= A[3]:
        _chip(im, dr, (60, 470, 570, 552), "Smoke, glass, particles",
              "Unreliable velocities — where the artifacts gather",
              ease((t - A[3]) / 0.6), title_col=RED)
    if t >= A[6]:
        _chip(im, dr, (700, 470, 1210, 552), "Deferred rendering",
              "Works hand in glove with it", ease((t - A[6]) / 0.6),
              title_col=GREEN)
    if t >= A[7]:
        _chip(im, dr, (700, 566, 1210, 648), "Shader aliasing",
              "Smoothed along with the silhouettes",
              ease((t - A[7]) / 0.6), title_col=GREEN)
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 668, "You can only choose where, and when, to spend your samples",
                  ease((t - A[10]) / 0.6) if t >= A[10] else 0.5)
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
