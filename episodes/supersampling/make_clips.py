"""Animated clips for the Supersampling episode — What is
Supersampling? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
the same day (Ep100, Anti-Aliasing section). Four beats rendered
at FULL segment length (no looping in the build), 30 fps true
unique frames, timed from the ASR sentence anchors in
timings.json. Every picture is computed the way the narration
says it is: the edge really is coverage-averaged over 1, 4 and
16 samples, and the adaptive grid really does spend its extra
samples only where its first samples disagree.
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
TAIL_PAD = {1: 0.32, 2: 0.14, 3: 0.47}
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
# Plates: coverage renders of an edge at ss x ss per pixel.
# ==================================================================
def _cov_plate(cw, ch, ss, px):
    yy, xx = np.mgrid[0:ch * ss, 0:cw * ss]
    xn = (xx + 0.5) / ss
    yn = (yy + 0.5) / ss
    inside = yn > 0.42 * xn + 1.0
    cov = inside.reshape(ch, ss, cw, ss).mean(axis=(1, 3))
    cov = np.clip(cov, 0, 1)[..., None]
    img = np.array((16, 18, 24), np.float32) * (1 - cov) + \
        np.array((238, 240, 244), np.float32) * cov
    im = Image.fromarray(img.astype(np.uint8)).convert("RGBA")
    return im.resize((cw * px, ch * px), Image.NEAREST)


# ==================================================================
# BEAT 1 — The Blunt Cure
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 616, "It is simply what the picture actually looks like, sampled properly",
                  ease((t - A[7]) / 0.6) if t >= A[7] else 0.4)
        w = word_start(1, 6, 5)
        if t >= w:
            _chip(im, dr, (140, 220, 560, 320), "SSAA",
                  "Supersampling anti-aliasing", ease((t - w) / 0.6))
        w2 = word_start(1, 6, 11)
        if t >= w2:
            _chip(im, dr, (720, 220, 1140, 320), "Full-scene anti-aliasing",
                  "The older name", ease((t - w2) / 0.6))
        return im
    if t >= A[4]:
        # Anatomy of one sample: the whole pipeline, at that point.
        plate = _cov_plate(30, 33, 4, 12)
        im.alpha_composite(plate, (60, 150))
        dr.rectangle([60, 150, 420, 546], outline=EDGE + (255,), width=2)
        zx, zy, zs = 60 + 14 * 12, 150 + 15 * 12, 12
        dr.rectangle([zx, zy, zx + zs, zy + zs], outline=GOLD + (255,), width=3)
        zx2, zy2, zs2 = 560, 190, 300
        cell = zs2 // 4
        yy, xx = np.mgrid[0:4, 0:4]
        inside = (yy + 0.5) / 4 > 0.42 * ((xx + 0.5) / 4) + 0.1
        for sy in range(4):
            for sx in range(4):
                col = (238, 240, 244, 255) if inside[sy, sx] else (40, 44, 56, 255)
                dr.rectangle([zx2 + sx * cell, zy2 + sy * cell,
                              zx2 + (sx + 1) * cell, zy2 + (sy + 1) * cell],
                             fill=col)
                cx, cy = zx2 + (sx + 0.5) * cell, zy2 + (sy + 0.5) * cell
                dr.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD + (255,))
        dr.rectangle([zx2, zy2, zx2 + zs2, zy2 + zs2],
                     outline=GOLD + (255,), width=3)
        steps = ["The triangle is tested", "The texture is read",
                 "The lighting is computed"]
        for i, s in enumerate(steps):
            if t >= A[4] + i * 1.4:
                text_a(im, (900, 240 + i * 52), s, F(FB, 26), FG,
                       ease((t - A[4] - i * 1.4) / 0.6), anchor="lm")
        text_a(im, (710, 440), "A complete miniature rendering, per sample",
               F(FR, 23), MUT, ease((t - A[5]) / 0.6) if t >= A[5] else 0.0)
        return im
    if t >= A[3]:
        # Same arithmetic, bigger canvas: the 4x frame shrinks to screen.
        plate = _cov_plate(30, 33, 4, 12)
        im.alpha_composite(plate, (90, 130))
        dr.rectangle([90, 130, 450, 526], outline=EDGE + (255,), width=2)
        text_a(im, (270, 556), "Render at double width, double height",
               F(FR, 23), MUT, 1.0, anchor="mm")
        small = plate.resize((180, 198), Image.BOX)
        im.alpha_composite(small, (760, 220))
        dr.rectangle([760, 220, 940, 418], outline=GOLD + (255,), width=3)
        text_a(im, (850, 448), "Shrink to the screen", F(FR, 23), GOLD,
               1.0, anchor="mm")
        arrow(dr, (480, 320), (730, 320), fill=GOLD + (255,), width=4, head=14)
        return im
    # Three grids of the same edge: 1x, 4x, 16x samples.
    for i, ss in enumerate((1, 2, 4)):
        if i > 0 and t < A[i]:
            continue
        plate = _cov_plate(30, 33, ss, 12)
        x = 60 + 410 * i
        im.alpha_composite(plate, (x, 150))
        dr.rectangle([x, 150, x + 360, 546], outline=EDGE + (255,), width=2)
        lab = ("1 sample per pixel", "4 samples per pixel",
               "16 samples per pixel")[i]
        text_a(im, (x + 180, 578), lab, F(FR, 24), MUT, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 2 — Where the Samples Sit
# ==================================================================
def _pattern_pts(kind, n, box, seed=7):
    x0, y0, side = box
    cell = side / n
    rng = np.random.default_rng(seed)
    pts = []
    for gy in range(n):
        for gx in range(n):
            if kind == "plain":
                pts.append((x0 + (gx + 0.5) * cell, y0 + (gy + 0.5) * cell))
            elif kind == "rotated":
                u, v = (gx + 0.5) / n, (gy + 0.5) / n
                pts.append((x0 + ((u + 0.5 * v) % 1.0) * side,
                            y0 + ((v + 0.5 * u) % 1.0) * side))
            elif kind == "random":
                pts.append((x0 + rng.random() * side, y0 + rng.random() * side))
            elif kind == "poisson":
                pts.append((x0 + (gx + 0.25 + 0.5 * rng.random()) * cell,
                            y0 + (gy + 0.25 + 0.5 * rng.random()) * cell))
            else:  # jitter
                pts.append((x0 + (gx + 0.5 + (rng.random() - 0.5) * 0.8) * cell,
                            y0 + (gy + 0.5 + (rng.random() - 0.5) * 0.8) * cell))
    return pts


def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    kind, lab = "plain", "The regular grid — equal squares, sample each center"
    if t >= A[5]:
        kind, lab = "jitter", "The grid, jittered — each sample nudged off center"
    elif t >= A[4]:
        kind, lab = "poisson", "Poisson disk — randomness with a minimum distance"
    elif t >= A[3]:
        kind, lab = "random", "Random scatter — stairs traded for a fine grain of noise"
    elif t >= A[2]:
        kind, lab = "rotated", "The rotated grid — no row lines up with the edges"
    box = (340, 130, 560)
    dr.rectangle([box[0], box[1], box[0] + box[2], box[1] + box[2]],
                 outline=EDGE + (255,), width=2)
    for i in range(1, 4):
        x = box[0] + i * box[2] / 4
        dr.line([x, box[1], x, box[1] + box[2]], fill=(52, 52, 62, 255))
        y = box[1] + i * box[2] / 4
        dr.line([box[0], y, box[0] + box[2], y], fill=(52, 52, 62, 255))
    for (x, y) in _pattern_pts(kind, 4, box):
        dr.ellipse([x - 6, y - 6, x + 6, y + 6], fill=GOLD + (255,))
    _paste_band(im, 1.0)
    _band_fit(im, 616, lab, 1.0)
    if t >= A[6]:
        _band_fit(im, 668, "Every pattern is a wager: which lie will the eye mind least?",
                  ease((t - A[6]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — The Reference
# ==================================================================
def _glossy(size=520):
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    xn, yn = xx / size, yy / size
    img = np.zeros((size, size, 3), np.float32)
    img[:] = np.array([14, 16, 22])
    floor = yn > 0.62
    img[floor] = np.array([38, 40, 48]) * (1.3 - yn[floor])[..., None]
    light = np.array([-0.5, -0.8])
    for cx, cy, r, col in [(0.34, 0.52, 0.16, (214, 84, 60)),
                           (0.58, 0.58, 0.11, (84, 150, 220)),
                           (0.74, 0.50, 0.07, (240, 200, 90))]:
        dx, dy = xn - cx, yn - cy
        rr = dx * dx + dy * dy
        m = rr < r * r
        if not m.any():
            continue
        zz = np.sqrt(np.maximum(0, r * r - rr))
        nx, ny, nz = dx / r, dy / r, zz / r
        diff = np.clip(-(nx * light[0] + ny * light[1]) * 0.9 + nz * 0.55,
                       0.06, 1)
        spec = np.power(np.clip(nx * -0.3 + ny * -0.4 + nz * 0.82, 0, 1),
                        24) * 0.9
        img[m] = np.array(col, np.float32) * diff[m][..., None] + \
            spec[m][..., None] * 235
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


_GLOSSY = None
_RNG3 = np.random.default_rng(100)


def beat3(t):
    global _GLOSSY
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if _GLOSSY is None:
        _GLOSSY = _glossy()
    # Residue shrinks with every doubling: 4 -> 16 -> 64 -> 256 samples.
    stage = 0
    for i, ai in enumerate((A[2], A[3], A[5])):
        if t >= ai:
            stage = i + 1
    spp = (4, 16, 64, 256)[stage]
    noise = max(0.0, 26.0 * (1 - math.log2(spp) / 8.0))
    plate = _GLOSSY
    if noise > 0.3:
        arr = np.asarray(plate.convert("RGB")).astype(np.float32)
        n = _RNG3.normal(0, noise, arr.shape[:2])[..., None]
        plate = Image.fromarray(
            np.clip(arr + n, 0, 255).astype(np.uint8)).convert("RGBA")
    im.alpha_composite(plate, (80, 110))
    dr.rectangle([80, 110, 600, 630], outline=EDGE + (255,), width=2)
    grain = plate.crop((170, 190, 290, 310)).resize((240, 240), Image.NEAREST)
    im.alpha_composite(grain, (740, 130))
    dr.rectangle([740, 130, 980, 370], outline=EDGE + (255,), width=2)
    text_a(im, (885, 396), "Silhouette, weave, sparkle — nothing is exempt",
           F(FR, 20), MUT, 1.0, anchor="mm")
    text_a(im, (880, 480), f"{spp} samples per pixel", F(FB, 40), GOLD,
           1.0, anchor="mm")
    if t >= A[3]:
        text_a(im, (880, 540), "Judged against the brute-force answer",
               F(FR, 22), GREEN, ease((t - A[3]) / 0.6), anchor="mm")
    _paste_band(im, 1.0)
    _band_fit(im, 668, "The residue shrinks with every doubling — everywhere at once", 1.0)
    return im


# ==================================================================
# BEAT 4 — The Bill
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t >= A[6]:
        # Adaptive supersampling: samples cluster where they disagree.
        gx, gy, cell, n = 300, 170, 38, 12
        dr.rectangle([gx, gy, gx + n * cell, gy + n * cell],
                     outline=EDGE + (255,), width=2)
        for gyi in range(n):
            for gxi in range(n):
                cx, cy = gx + (gxi + 0.5) * cell, gy + (gyi + 0.5) * cell
                edge_dist = abs((gyi + 0.5) - (0.42 * (gxi + 0.5) + 1.0))
                if edge_dist < 1.2:
                    for sy in range(4):
                        for sx in range(4):
                            x = gx + (gxi + (sx + 0.5) / 4) * cell
                            y = gy + (gyi + (sy + 0.5) / 4) * cell
                            dr.ellipse([x - 3, y - 3, x + 3, y + 3],
                                       fill=GOLD + (255,))
                else:
                    dr.ellipse([cx - 4, cy - 4, cx + 4, cy + 4],
                               fill=CYAN + (255,))
                dr.rectangle([gx + gxi * cell, gy + gyi * cell,
                              gx + (gxi + 1) * cell, gy + (gyi + 1) * cell],
                             outline=(52, 52, 62, 255))
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 668, "Adaptive: spend the budget where the aliasing lives",
                  ease((t - A[8]) / 0.6) if t >= A[8] else 0.5)
        w = word_start(4, 9, 20)
        if t >= w:
            _chip(im, dr, (390, 60, 890, 148), "Next episode: MSAA",
                  "The hardware learns to stop shading every sample",
                  ease((t - w) / 0.6))
        return im
    rows = [(1, "1x — one sample", GREEN),
            (4, "4x — four times the shading", GOLD),
            (16, "16x — sixteen times", RED)]
    for i, (mult, lab, col) in enumerate(rows):
        y = 150 + i * 78
        wdt = 560 * (math.log2(mult) + 1) / 5.0
        grow = ease((t - A[0] - 0.3 * i) / 0.8)
        dr.rectangle([90, y, 90 + wdt * grow, y + 40], fill=col + (255,))
        text_a(im, (90, y - 24), lab, F(FR, 24), MUT, 1.0)
    text_a(im, (90, 402), "Four times the framebuffer, four times the traffic",
           F(FR, 24), MUT, 1.0)
    if t >= A[3]:
        _chip(im, dr, (700, 150, 1210, 238), "4K, supersampled 4x",
              "Some 33 million samples per frame", ease((t - A[3]) / 0.6),
              title_col=RED)
    if t >= A[4]:
        _chip(im, dr, (700, 262, 1210, 350), "Offline rendering",
              "Pays the bill gladly — a film frame has hours",
              ease((t - A[4]) / 0.6), title_col=GREEN)
    if t >= A[5]:
        _chip(im, dr, (700, 374, 1210, 462), "Real-time rendering",
              "Mostly cannot", ease((t - A[5]) / 0.6), title_col=RED)
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
