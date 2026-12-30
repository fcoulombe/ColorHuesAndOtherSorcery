"""Animated clips for the MSAA episode — What is MSAA?
(1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
the same day (Ep101, Anti-Aliasing section). Four beats rendered
at FULL segment length (no looping in the build), 30 fps true
unique frames, timed from the ASR sentence anchors in
timings.json. The coverage on screen is computed, not drawn: the
five-of-eight pixel is interrogated at real sample positions of
the same triangle the narration describes.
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
TAIL_PAD = {1: 0.10, 2: 0.43, 3: 0.25}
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
# Triangle coverage plates: y > 0.55x + c in grid coordinates.
# ==================================================================
def _tri(x, y):
    return y > 0.55 * x + 1.2


def _grid_plate(cw, ch, ss, px):
    yy, xx = np.mgrid[0:ch * ss, 0:cw * ss]
    xn = (xx + 0.5) / ss
    yn = (yy + 0.5) / ss
    inside = _tri(xn, yn)
    cov = inside.reshape(ch, ss, cw, ss).mean(axis=(1, 3))
    cov = np.clip(cov, 0, 1)[..., None]
    img = np.array((16, 18, 24), np.float32) * (1 - cov) + \
        np.array((238, 240, 244), np.float32) * cov
    im = Image.fromarray(img.astype(np.uint8)).convert("RGBA")
    return im.resize((cw * px, ch * px), Image.NEAREST)


# ==================================================================
# BEAT 1 — Coverage Is Not Color
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    cw, ch, px = 16, 11, 52
    x0, y0 = 50, 130
    im.alpha_composite(_grid_plate(cw, ch, 1, px), (x0, y0))
    dr.rectangle([x0, y0, x0 + cw * px, y0 + ch * px],
                 outline=EDGE + (255,), width=2)
    # test points: one per pixel center early, several per pixel from A[7]
    multi = t >= A[7]
    for gy in range(ch):
        for gx in range(cw):
            if multi:
                for sy in range(2):
                    for sx in range(2):
                        cx = x0 + (gx + (sx + 0.5) / 2) * px
                        cy = y0 + (gy + (sy + 0.5) / 2) * px
                        dr.ellipse([cx - 3, cy - 3, cx + 3, cy + 3],
                                   fill=GOLD + (255,))
            else:
                cx, cy = x0 + (gx + 0.5) * px, y0 + (gy + 0.5) * px
                dr.ellipse([cx - 4, cy - 4, cx + 4, cy + 4],
                           fill=GOLD + (255,))
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 616, "Coverage is supersampled.", ease((t - A[9]) / 0.6))
    if t >= A[10]:
        _band_fit(im, 668, "Color is not.", ease((t - A[10]) / 0.6))
    if t >= A[11]:
        _chip(im, dr, (880, 90, 1210, 178), "2x · 4x · 8x MSAA",
              "The multiplier counts coverage questions",
              ease((t - A[11]) / 0.6))
        _chip(im, dr, (880, 192, 1210, 280), "Color questions",
              "Stay at 1x, always", ease((t - A[11] - 0.3) / 0.6),
              title_col=GOLD)
    return im


# ==================================================================
# BEAT 2 — Coverage, Depth, Resolve
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    cw, ch, cell = 6, 4, 92
    x0, y0 = 80, 150
    offs = [(0.28, 0.28), (0.72, 0.28), (0.28, 0.72), (0.72, 0.72)]
    resolved = t >= A[7] + 0.8
    TRI = (238, 240, 244)
    BACKC = (16, 18, 24)
    for gy in range(ch):
        for gx in range(cw):
            px_, py_ = x0 + gx * cell, y0 + gy * cell
            cols = [TRI if _tri(gx + ox, gy + oy + 1.5) else BACKC
                    for (ox, oy) in offs]
            if resolved:
                avg = tuple(int(np.mean([c[i] for c in cols])) for i in range(3))
                dr.rectangle([px_, py_, px_ + cell, py_ + cell],
                             fill=avg + (255,))
            else:
                sc = cell // 2
                for k, c in enumerate(cols):
                    sx, sy = px_ + (k % 2) * sc, py_ + (k // 2) * sc
                    dr.rectangle([sx, sy, sx + sc, sy + sc], fill=c + (255,))
                    cx, cy = sx + sc / 2, sy + sc / 2
                    dr.ellipse([cx - 5, cy - 5, cx + 5, cy + 5],
                               fill=GOLD + (255,))
            dr.rectangle([px_, py_, px_ + cell, py_ + cell],
                         outline=EDGE + (255,), width=2)
    _paste_band(im, 1.0)
    _band_fit(im, 616,
              "Resolved: the samples averaged — the edge lands as a blend"
              if resolved else
              "Each sample point: inside? — and each keeps its own depth", 1.0)
    w = word_start(2, 0, 13)
    if t >= w:
        _chip(im, dr, (740, 150, 1210, 232), "OpenGL",
              "The multisample specification", ease((t - w) / 0.6))
    if t >= A[6]:
        ax, ay = 740, 300
        cols = [TRI] * 5 + [BACKC] * 3
        for k, c in enumerate(cols):
            sx = ax + (k % 4) * 56
            sy = ay + (k // 4) * 56
            dr.rectangle([sx, sy, sx + 48, sy + 48], fill=c + (255,))
            dr.rectangle([sx, sy, sx + 48, sy + 48],
                         outline=EDGE + (255,), width=1)
        _s58 = "Five of eight covered: 5/8 surface, 3/8 background"
        _sz58 = 22
        while _sz58 > 14 and tw(F(FR, _sz58), _s58) > 470:
            _sz58 -= 1
        text_a(im, (ax, ay + 128), _s58,
               F(FR, _sz58), MUT, ease((t - A[6]) / 0.6))
    if t >= A[5]:
        _chip(im, dr, (740, 472, 1210, 560), "Deep inside one triangle",
              "Every sample the same color — nothing spent",
              ease((t - A[5]) / 0.6), title_col=GREEN)
    return im


# ==================================================================
# BEAT 3 — Edges for Almost Free
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    im.alpha_composite(_grid_plate(16, 11, 4, 40), (50, 140))
    dr.rectangle([50, 140, 690, 580], outline=EDGE + (255,), width=2)
    if t >= A[3]:
        # the thinner-than-a-pixel mast that survives on one sample
        dr.line([430, 200, 436, 520], fill=GOLD + (255,), width=3)
        text_a(im, (446, 190), "Thinner than a pixel —",
               F(FB, 22), GOLD, ease((t - A[3]) / 0.6))
        text_a(im, (446, 218), "and it survives",
               F(FB, 22), GOLD, ease((t - A[3]) / 0.6))
    _paste_band(im, 1.0)
    _band_fit(im, 616, "Geometry edges, solved — as long as the problem is geometry",
              ease((t - A[5]) / 0.6) if t >= A[5] else 0.55)
    bx = 750
    rows = [("No anti-aliasing", 0.22, MUT, "One shading per pixel"),
            ("MSAA 4x", 0.34, GREEN, "Interiors barely cost more"),
            ("Supersampling 4x", 1.00, RED, "Full price at every sample")]
    for i, (lab, frac, col, note) in enumerate(rows):
        y = 190 + i * 96
        grow = ease((t - A[0] - 0.35 * i) / 0.9)
        text_a(im, (bx, y - 28), lab, F(FB, 24), FG, 1.0)
        dr.rectangle([bx, y, bx + 400 * frac * grow, y + 34],
                     fill=col + (255,))
        text_a(im, (bx, y + 44), note, F(FR, 20), MUT, 1.0)
    if t >= A[4]:
        _chip(im, dr, (750, 500, 1210, 582), "The sweet spot",
              "Most of the edge quality, a small multiple of the cost",
              ease((t - A[4]) / 0.6), title_col=GREEN)
    return im


# ==================================================================
# BEAT 4 — The Blind Spots
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t >= A[2] and t < A[4]:
        # Shader aliasing: a specular highlight crawling across a floor.
        fl = Image.new("RGBA", (1120, 380), (22, 24, 30, 255))
        fd = ImageDraw.Draw(fl)
        for i in range(28):
            x = i * 42
            fd.line([x, 0, x - 140, 380], fill=(44, 48, 58, 255), width=2)
        for i in range(10):
            y = int(30 + i * i * 3.6)
            fd.line([0, y, 1120, y], fill=(44, 48, 58, 255), width=2)
        hx = 560 + 300 * math.sin(t * 0.9)
        hy = 190 + 90 * math.sin(t * 1.7)
        fd.ellipse([hx - 130, hy - 34, hx + 130, hy + 34],
                   fill=(250, 244, 220, 255))
        fd.ellipse([hx - 60, hy - 16, hx + 60, hy + 16],
                   fill=(255, 255, 250, 255))
        im.alpha_composite(fl, (80, 150))
        dr.rectangle([80, 150, 1200, 530], outline=EDGE + (255,), width=2)
        _paste_band(im, ease((t - A[2]) / 0.6))
        _band_fit(im, 616, "Shader aliasing: computed once, written to every sample, unfiltered",
                  ease((t - A[2]) / 0.6))
        return im
    if t >= A[4]:
        bx, by, bw, bh = 600, 150, 580, 250
        row_h = 22
        for row in range(bh // row_h):
            y = by + row * row_h
            scale = 1.0 + 0.16 * math.sin(t * 6 + row * 1.7)
            off = (row % 2) * 30 * scale
            x = bx - 30.0
            while x < bx + bw:
                wdt = 58 * scale
                if x + off < bx + bw:
                    dr.rectangle([max(x + off, bx), y,
                                  min(x + off + wdt - 3, bx + bw),
                                  y + row_h - 3],
                                 fill=(120 + row * 6, 74, 58, 255))
                x += wdt
        dr.rectangle([bx, by, bx + bw, by + bh], outline=EDGE + (255,), width=2)
        text_a(im, (bx, by + bh + 26),
               "Texture shimmer: not MSAA's department —",
               F(FR, 22), RED, ease((t - A[4]) / 0.6))
        text_a(im, (bx, by + bh + 52),
               "the filtering episodes' problem",
               F(FR, 22), RED, ease((t - A[4]) / 0.6))
    lx, ly, ls = 80, 150, 380
    leaf = Image.new("RGBA", (ls, ls), (24, 60, 30, 255))
    ld = ImageDraw.Draw(leaf)
    ld.ellipse([40, 90, 340, 300], fill=(52, 130, 62, 255))
    ld.line([60, 280, 320, 110], fill=(30, 84, 40, 255), width=10)
    rng = np.random.default_rng(101)
    for _ in range(26):
        hx, hy = int(rng.integers(70, 320)), int(rng.integers(110, 280))
        hr = int(rng.integers(8, 22))
        ld.ellipse([hx - hr, hy - hr, hx + hr, hy + hr],
                   fill=(24, 60, 30, 255))
    im.alpha_composite(leaf, (lx, ly))
    dr.rectangle([lx, ly, lx + ls, ly + ls], outline=EDGE + (255,), width=2)
    if t >= A[3]:
        for gy in range(6):
            for gx in range(6):
                cx, cy = lx + (gx + 0.5) * ls / 6, ly + (gy + 0.5) * ls / 6
                dr.ellipse([cx - 5, cy - 5, cx + 5, cy + 5],
                           fill=GOLD + (255,))
        _sat = "Alpha-tested cutouts: every sample survives, or none does"
        _szat = 22
        while _szat > 14 and tw(F(FR, _szat), _sat) > 505:
            _szat -= 1
        text_a(im, (lx, ly + ls + 26), _sat,
               F(FR, _szat), RED, ease((t - A[3]) / 0.6))
    _paste_band(im, 1.0)
    # Band line end-gates at A[8] (M2 succession) so the FXAA chip's
    # sub-line owns the bottom zone alone from A[8] on.
    _band_a = (ease((t - A[6]) / 0.6) if t >= A[6] else 0.5) if t < A[8] else 0.0
    _band_fit(im, 668, "MSAA smooths the outlines of things; it cannot see inside them",
              _band_a)
    if t >= A[7]:
        _chip(im, dr, (600, 478, 1180, 570), "Deferred shading",
              "Made multisample buffers awkward and expensive",
              ease((t - A[7]) / 0.6), title_col=RED)
    if t >= A[8]:
        _chip(im, dr, (600, 578, 1180, 670), "Next episode: FXAA",
              "Give up on samples — fix the finished picture",
              ease((t - A[8]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
