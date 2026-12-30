"""Animated clips for the Aliasing episode — What is Aliasing?
(1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
the same day (Ep99, opening the Anti-Aliasing section). Four
beats rendered at FULL segment length (no looping in the build),
30 fps true unique frames, timed from the ASR sentence anchors
in timings.json. The subject is genuinely diagrammatic — pixel
grids, sample points, strobed wheels, folding spectra — so the
beats are drawn, in the series' dark register: every picture is
computed the way the narration says it is (the edge really is
point-sampled at pixel centers, the wheel really is strobed at
twenty-four samples a second, the impostor curve really does
pass through the same dots as the true wiggle).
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
TAIL_PAD = {1: 0.30, 2: 0.43, 3: 0.40}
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
# Shared pixel-grid stage (beats 1): a grid of big pixels over a
# continuous scene; each pixel takes the scene's value AT ITS
# CENTER — the point sampling the narration describes.
# ==================================================================
GX, GY, CELL, COLS, ROWS = 130, 56, 60, 17, 8

def _grid_base(dr):
    for c in range(COLS + 1):
        x = GX + c * CELL
        dr.line([x, GY, x, GY + ROWS * CELL], fill=(52, 52, 62, 255), width=1)
    for r in range(ROWS + 1):
        y = GY + r * CELL
        dr.line([GX, y, GX + COLS * CELL, y], fill=(52, 52, 62, 255), width=1)

def _edge_y(x):
    """The continuous diagonal edge: y of the boundary at frame x."""
    return 470.0 - (x - GX) * 0.42

# ==================================================================
# BEAT 1 — Stairs and Stripes
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t >= A[5] and t < A[6]:
        # Moiré: a fine brick pattern point-sampled on the same grid,
        # the sampling offset drifting slowly — the bands swirl.
        drift = 14.0 * math.sin(t * 0.35)
        for r in range(ROWS):
            for c in range(COLS):
                u = (c + 0.5) * CELL + drift
                v = (r + 0.5) * CELL + drift * 0.6
                brick_w, brick_h, mortar = 46.0, 23.0, 5.0
                row = int(v // brick_h)
                uu = u + (brick_w / 2 if row % 2 else 0.0)
                in_brick = (uu % brick_w) > mortar and (v % brick_h) > mortar
                col = (168, 74, 58, 255) if in_brick else (96, 88, 84, 255)
                dr.rectangle([GX + c * CELL + 1, GY + r * CELL + 1,
                              GX + (c + 1) * CELL - 1, GY + (r + 1) * CELL - 1],
                             fill=col)
        _grid_base(dr)
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 616, "Fine detail, sampled too coarsely, buckles into bands that were never in the scene",
                  ease((t - A[5]) / 0.6))
        return im
    # The diagonal edge, point-sampled.
    for r in range(ROWS):
        for c in range(COLS):
            cx = GX + (c + 0.5) * CELL
            cy = GY + (r + 0.5) * CELL
            if t >= A[2] and cy > _edge_y(cx):
                dr.rectangle([GX + c * CELL + 1, GY + r * CELL + 1,
                              GX + (c + 1) * CELL - 1, GY + (r + 1) * CELL - 1],
                             fill=(214, 218, 226, 255))
    _grid_base(dr)
    if t >= A[2]:
        x0, x1 = GX, GX + COLS * CELL
        dr.line([x0, _edge_y(x0), x1, _edge_y(x1)], fill=GOLD + (255,), width=3)
    # Sample dots at pixel centers, arriving with the first sentences.
    for r in range(ROWS):
        for c in range(COLS):
            cx = GX + (c + 0.5) * CELL
            cy = GY + (r + 0.5) * CELL
            on = ease((t - A[0] - (c + r * COLS) * 0.012) / 0.4)
            if on > 0:
                rad = 5 * on
                dr.ellipse([cx - rad, cy - rad, cx + rad, cy + rad],
                           fill=CYAN + (255,))
    w = word_start(1, 4, 5)
    if t >= w and t < A[5]:
        _chip(im, dr, (880, 84, 1210, 172), "Jaggies",
              "The staircase an edge becomes on a grid", ease((t - w) / 0.6))
    if t >= A[6] and t < A[7]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 616, "Stairs and stripes are the same problem: detail finer than the grid of samples",
                  ease((t - A[6]) / 0.6))
    if t >= A[7] and t < A[8]:
        text_a(im, (W / 2, 616), "This is aliasing.", F(FB, 40), GOLD,
               ease((t - A[7]) / 0.6), anchor="mm")
    if t >= A[8]:
        # The grid never looks between its points: shade the gaps.
        for c in range(COLS - 1):
            x = GX + (c + 1) * CELL
            dr.rectangle([x - 3, GY + 6, x + 3, GY + ROWS * CELL - 6],
                         fill=(255, 92, 80, 90))
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 616, "Everything between two neighboring samples is never asked about",
                  ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — The Wheel That Turns Backward
# ==================================================================
def _wheel(dr, cx, cy, r, ang, col, width=13, spokes=9):
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=7)
    for i in range(spokes):
        a = ang + i * 2 * math.pi / spokes
        dr.line([cx, cy, cx + r * math.cos(a), cy + r * math.sin(a)],
                fill=col, width=width)
    dr.ellipse([cx - 17, cy - 17, cx + 17, cy + 17], fill=col)

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    # Spin ramps up over the first half of the beat; the drawn wheel
    # is STROBED at 24 samples a second — the camera's frame rate.
    ramp = ease(min(1.0, t / max(1.0, A[3])))
    revs = 0.25 + 2.9 * ramp           # revolutions per second
    rev_int = (0.25 * t + 2.9 * (t * ramp) / 2.0) if t > 0 else 0.0
    true_ang = 2 * math.pi * rev_int
    strobe_t = math.floor(t * 24) / 24
    rev_int_s = (0.25 * strobe_t + 2.9 * (strobe_t * ease(min(1.0, strobe_t / max(1.0, A[3])))) / 2.0)
    samp_ang = 2 * math.pi * rev_int_s
    _wheel(dr, 420, 320, 205, true_ang, (70, 70, 82, 255), width=7)
    _wheel(dr, 420, 320, 205, samp_ang, (226, 230, 238, 255), width=13)
    text_a(im, (420, 566), "The wheel, sampled twenty-four times a second",
           F(FR, 25), MUT, ease(t / 0.8), anchor="mm")
    # Sample ticks: one tick per camera sample along a timeline.
    tx0, tx1, ty = 730, 1200, 190
    dr.line([tx0, ty, tx1, ty], fill=MUT + (255,), width=2)
    n_tick = 24
    for i in range(n_tick + 1):
        x = tx0 + (tx1 - tx0) * i / n_tick
        hot = abs((t % 1.0) - i / n_tick) < 0.5 / n_tick
        dr.line([x, ty - (16 if hot else 9), x, ty + (16 if hot else 9)],
                fill=GOLD + (255,) if hot else MUT + (255,), width=3 if hot else 2)
    text_a(im, (965, 140), "One second of samples", F(FB, 27), FG,
           ease(t / 0.8), anchor="mm")
    text_a(im, (965, 246), "The spin is the signal — the frame rate is the sampling rate",
           F(FR, 22), MUT, ease((t - A[5]) / 0.6) if t >= A[5] else 0.0, anchor="mm")
    w = word_start(2, 3, 4)
    if t >= w and t < A[6]:
        _chip(im, dr, (730, 300, 1200, 388), "The wagon-wheel effect",
              "Aliasing wearing a clock", ease((t - w) / 0.6))
    if t >= A[4] and t < A[6]:
        # Cousin artifact: a two-blade propeller, strobed near-still.
        pcx, pcy, pr = 965, 500, 92
        pang = 2 * math.pi * (0.5 * strobe_t)
        for sgn in (0, math.pi):
            a = pang + sgn
            bend = 0.35
            x1 = pcx + pr * math.cos(a)
            y1 = pcy + pr * math.sin(a)
            xm = pcx + pr * 0.55 * math.cos(a + bend)
            ym = pcy + pr * 0.55 * math.sin(a + bend)
            dr.line([pcx, pcy, xm, ym, x1, y1], fill=(190, 198, 210, 255), width=9)
        dr.ellipse([pcx - 10, pcy - 10, pcx + 10, pcy + 10], fill=(190, 198, 210, 255))
        text_a(im, (965, 622), "Propellers frozen mid-spin", F(FR, 22), MUT,
               ease((t - A[4]) / 0.6), anchor="mm")
    if t >= A[6]:
        # Crawling: a staircase strip whose phase is re-quantized to
        # the grid every frame — it steps instead of gliding.
        y0 = 640
        ph = math.floor(t * 6) / 6 * CELL
        for c in range(COLS):
            top = y0 - (36 if ((c * CELL + ph) % (3 * CELL)) < CELL else 0)
            dr.rectangle([GX + c * CELL, top, GX + (c + 1) * CELL, 700],
                         fill=(150, 156, 168, 255))
        text_a(im, (W / 2, 60), "Nudge the camera, and the staircase starts to crawl",
               F(FB, 30), FG, ease((t - A[6]) / 0.6), anchor="mm")
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 616, "Motion does not create a new artifact. It animates the old one.",
                  ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — The Impostor
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    x0, x1, ym, amp = 120, 1160, 330, 150
    dr.line([x0, ym, x1, ym], fill=(70, 70, 82, 255), width=2)
    # True frequency grows from 1.5 to 6.5 cycles across the width;
    # 9 dots (8 intervals) sample it — sampling rate 8 per width.
    grow = ease(clamp((t - A[1]) / max(1.0, (A[6] - A[1]))))
    f_true = 1.5 + 5.0 * grow
    f_alias = f_true if f_true <= 4.0 else 8.0 - f_true
    def curve(f, col, width):
        pts = []
        for i in range(261):
            u = i / 260
            pts.append((x0 + u * (x1 - x0),
                        ym - amp * math.cos(2 * math.pi * f * u)))
        dr.line(pts, fill=col, width=width)
    if t >= A[1]:
        curve(f_true, CYAN + (255,), 3)
    if t >= A[2]:
        curve(f_alias, GOLD + (255,), 5)
    if t >= A[1]:
        for i in range(9):
            u = i / 8
            y = ym - amp * math.cos(2 * math.pi * f_true * u)
            dr.ellipse([x0 + u * (x1 - x0) - 8, y - 8,
                        x0 + u * (x1 - x0) + 8, y + 8], fill=(245, 245, 245, 255))
            dr.ellipse([x0 + u * (x1 - x0) - 8, y - 8,
                        x0 + u * (x1 - x0) + 8, y + 8], outline=GOLD + (255,), width=2)
    text_a(im, (x0, 96), "The true wiggle", F(FB, 27), CYAN,
           ease((t - A[1]) / 0.6) if t >= A[1] else 0.0)
    if t >= A[2]:
        text_a(im, (x1, 96), "The impostor", F(FB, 27), GOLD,
               ease((t - A[2]) / 0.6), anchor="rm")
        text_a(im, (W / 2, 540), "Two different signals — identical samples",
               F(FB, 30), FG, ease((t - A[2]) / 0.6), anchor="mm")
    w = word_start(3, 5, 5)
    if t >= w and t < A[6]:
        _chip(im, dr, (430, 556, 850, 644), "Alias",
              "An assumed name — a false identity", ease((t - w) / 0.6))
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 616, "Past the limit, added fineness reads back as added slowness — the spectrum folds",
                  ease((t - A[7]) / 0.6))
    return im


# ==================================================================
# BEAT 4 — The Two-Sample Law
# ==================================================================
def _wiggle(dr, box, f, spw, col_true=CYAN, col_alias=GOLD, dots=True):
    """One wiggle panel: f cycles across the box, sampled at spw
    samples per wiggle; the reconstruction drawn is the true curve
    when spw >= 2, the folded impostor when spw < 2."""
    x0, y0, x1, y1 = box
    ym = (y0 + y1) / 2
    amp = (y1 - y0) / 2 - 14
    fs = f * spw                       # samples across the width
    f_rec = fs / round(fs / f) if False else None
    # alias of f under sampling rate fs (cycles per width)
    fa = abs(f - fs * round(f / fs)) if fs > 0 else f
    if fa > fs / 2:
        fa = fs - fa
    pts = []
    for i in range(181):
        u = i / 180
        pts.append((x0 + u * (x1 - x0), ym - amp * math.cos(2 * math.pi * f * u)))
    dr.line(pts, fill=col_true + (200,), width=2)
    if spw < 2.0:
        pts = []
        for i in range(181):
            u = i / 180
            pts.append((x0 + u * (x1 - x0), ym - amp * math.cos(2 * math.pi * fa * u)))
        dr.line(pts, fill=col_alias + (255,), width=4)
    if dots:
        n = max(2, int(round(fs)))
        for i in range(n + 1):
            u = i / n
            y = ym - amp * math.cos(2 * math.pi * f * u)
            dr.ellipse([x0 + u * (x1 - x0) - 6, y - 6,
                        x0 + u * (x1 - x0) + 6, y + 6], fill=(245, 245, 245, 255))

def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    w = word_start(4, 0, 10)
    wf = word_start(4, 3, 13)
    if t >= w:
        _chip(im, dr, (480, 66, 800, 154), "Nyquist",
              "The hard line", ease((t - w) / 0.6))
    if t < A[3]:
        # One wiggle, two samples per wiggle: crest and trough.
        panel_box(dr, (90, 190, 1190, 520))
        _wiggle(dr, (130, 220, 1150, 490), 3.0, 2.0)
        if t >= A[1]:
            text_a(im, (W / 2, 566), "At least two samples per wiggle — one near the crest, one near the trough",
                   F(FB, 29), FG, ease((t - A[1]) / 0.6), anchor="mm")
        if t >= A[2]:
            text_a(im, (W / 2, 640), "Sample slower, and the impostors move in. Sample faster, and the reconstruction can be true.",
                   F(FR, 26), MUT, ease((t - A[2]) / 0.6), anchor="mm")
    elif t < A[4]:
        # Audio learned it first: a spectrum with a filter shaving
        # everything above the line before sampling.
        panel_box(dr, (90, 170, 1190, 540))
        text_a(im, (130, 208), "Audio: sample a little over twice the highest pitch we can hear",
               F(FB, 29), FG, ease((t - A[3]) / 0.6))
        bx0, bx1, by = 170, 1000, 470
        bars = 28
        nyq_x = bx0 + (bx1 - bx0) * 0.68
        for i in range(bars):
            u = i / (bars - 1)
            hgt = 190 * math.exp(-2.6 * u) * (0.75 + 0.25 * math.sin(i * 2.7))
            x = bx0 + u * (bx1 - bx0)
            col = CYAN if x <= nyq_x else RED
            a = 1.0
            if x > nyq_x:
                a = max(0.12, 1.0 - ease((t - wf) / 1.2))
            dr.rectangle([x - 9, by - hgt * a, x + 9, by], fill=col + (255,))
        dr.line([nyq_x, 250, nyq_x, by], fill=GOLD + (255,), width=3)
        text_a(im, (nyq_x + 14, 262), "The Nyquist frequency", F(FB, 25), GOLD,
               ease((t - A[3]) / 0.6))
        text_a(im, (W / 2, 506), "A filter shaves off everything above the line — before sampling",
               F(FR, 25), MUT, ease((t - wf) / 0.6), anchor="mm")
    elif t < A[6]:
        panel_box(dr, (90, 190, 1190, 520))
        _wiggle(dr, (130, 220, 1150, 490), 6.0, 1.4)
        text_a(im, (W / 2, 566), "A hard edge carries detail at every scale — finer without limit",
               F(FB, 29), FG, ease((t - A[4]) / 0.6), anchor="mm")
        if t >= A[5]:
            text_a(im, (W / 2, 640), "Some aliasing always survives.",
                   F(FB, 30), GOLD, ease((t - A[5]) / 0.6), anchor="mm")
    else:
        _chip(im, dr, (90, 250, 610, 380), "Sample faster",
              "The blunt defense — more samples per wiggle", ease((t - A[6]) / 0.6))
        _chip(im, dr, (670, 250, 1190, 380), "Remove the detail first",
              "Shave off the too-fine detail before you sample", ease((t - A[6] - 0.3) / 0.6))
        if t >= A[7]:
            text_a(im, (W / 2, 470), "The filtering episodes fought this law inside textures.",
                   F(FR, 28), MUT, ease((t - A[7]) / 0.6), anchor="mm")
        if t >= A[8]:
            text_a(im, (W / 2, 560), "It starts, next episode, with the bluntest cure of all: take more samples.",
                   F(FB, 30), GOLD, ease((t - A[8]) / 0.6), anchor="mm")
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
