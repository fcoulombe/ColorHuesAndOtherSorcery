"""Animated clips for the OKLCH episode — What is OKLCH? (1280x720),
Episode 123, in the Color Spaces and Models atlas.

Created Dec 30, 2026, from scratch under the owner's atlas commission.
Four beats rendered at FULL segment length (no looping in the build),
30 fps true unique frames, timed from the ASR sentence anchors in
timings.json. Flat 2D computed diagrams (the Dec 28, 2026 standard):
every color on screen is a REAL conversion — OKLab and its polar
form OKLCH are computed in numpy in this file (Ottosson's OKLab
matrices, Dec 2020; the sRGB gamut boundary is found by binary
search on the real transform, and the beat-4 gamut mapping runs the
CSS Color 4 algorithm: hold L and h, binary-search C down until the
result is within a just-noticeable difference, Delta E OK 0.02, of
the clipped color):

  Beat 1 — one real color in the a-b plane, first addressed by its
  Cartesian (a, b), then by its polar (C, h): the radius and the
  angle are drawn from the same computed point.
  Beat 2 — a lightness ramp at fixed hue and chroma and a hue wheel
  at fixed lightness and chroma, every swatch a real OKLCH -> sRGB
  conversion; the CSS ranges; the powerless hue of a gray.
  Beat 3 — the computed sRGB gamut boundary in the a-b plane at
  several lightnesses against the cylinder's circle; maximum chroma
  peaks for yellow (high L) and blue (low L); two impossible triples.
  Beat 4 — one out-of-gamut color three ways: as requested, after
  naive RGB channel clipping (its computed L and h both move), and
  after the CSS Color 4 chroma-reduction mapping (L and h held);
  the Munsell hand-off.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (10, 10, 14); FG = (240, 240, 235); MUT = (172, 172, 168)
HDR_CLEAR = 3.0   # header pill holds the headline line until ~2.9 s (Dec 27 gate)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255); PURPLE = (190, 120, 255)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.29, 2: 0.27, 3: 0.36}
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

def _bottom_band():
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 515: a = 0.0
        elif y < 575: a = (y - 515) / 60.0
        elif y <= 640: a = 1.0
        elif y < 675: a = 1.0 - (y - 640) / 35.0
        else: a = 0.0
        prof[y] = a * 120.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")

BAND = _bottom_band()

def _paste_band(im, a):
    if a <= 0: return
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

def _swatch(dr, box, rgb, edge=EDGE, width=2):
    dr.rounded_rectangle(box, 10, fill=rgb, outline=edge, width=width)

# ==================================================================
# REAL color math — OKLab / OKLCH (Ottosson, Dec 2020)
# ==================================================================
def lin_srgb_to_oklab(rgb):
    rgb = np.asarray(rgb, dtype=np.float64)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = np.cbrt(l), np.cbrt(m), np.cbrt(s)
    return np.stack([
        0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
        1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
        0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_],
        axis=-1)

def oklab_to_lin_srgb(lab):
    lab = np.asarray(lab, dtype=np.float64)
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    l_ = L + 0.3963377774 * A + 0.2158037573 * B
    m_ = L - 0.1055613458 * A - 0.0638541728 * B
    s_ = L - 0.0894841775 * A - 1.2914855480 * B
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    return np.stack([
        +4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s], axis=-1)

def lab_to_lch(lab):
    L, A, B = float(lab[0]), float(lab[1]), float(lab[2])
    return L, math.hypot(A, B), math.degrees(math.atan2(B, A)) % 360.0

def lch_to_lab(L, C, h):
    r = math.radians(h)
    return np.array([L, C * math.cos(r), C * math.sin(r)])

def _encode(lin):
    lin = np.asarray(lin, dtype=np.float64)
    srgb = np.where(lin <= 0.0031308, 12.92 * lin,
                    1.055 * np.power(np.clip(lin, 0, None), 1 / 2.4) - 0.055)
    return tuple(int(round(c)) for c in np.clip(srgb, 0, 1) * 255)

def lch_swatch(L, C, h):
    """(rgb255, in_gamut) for an OKLCH triple."""
    lin = oklab_to_lin_srgb(lch_to_lab(L, C, h))
    in_g = bool(np.all(lin >= -1e-9) and np.all(lin <= 1 + 1e-9))
    return _encode(lin), in_g

def max_chroma(L, h):
    """Largest in-gamut chroma at (L, h) in sRGB, by binary search
    on the real transform."""
    lo, hi = 0.0, 0.45
    for _ in range(36):
        mid = (lo + hi) / 2
        if lch_swatch(L, mid, h)[1]:
            lo = mid
        else:
            hi = mid
    return lo

def gamut_boundary(L, step=3.0):
    """(a, b) polygon of the sRGB gamut boundary in the a-b plane at
    lightness L — computed, not drawn."""
    pts = []
    n = int(round(360 / step))
    for k in range(n + 1):
        h = k * step
        pts.append(lch_to_lab(L, max_chroma(L, h), h)[1:])
    return pts

def css_gamut_map(L, C, h):
    """The CSS Color 4 gamut mapping: hold L and h, binary-search C
    down until the color is within Delta E OK 0.02 (the spec's
    just-noticeable difference) of its clipped result. Returns the
    mapped (L, C', h)."""
    lab0 = lch_to_lab(L, C, h)
    lin0 = oklab_to_lin_srgb(lab0)
    if np.all(lin0 >= 0) and np.all(lin0 <= 1):
        return L, C, h
    clip_lab = lin_srgb_to_oklab(np.clip(lin0, 0, 1))
    if float(np.linalg.norm(lab0 - clip_lab)) <= 0.02:
        return tuple(lab_to_lch(clip_lab))
    lo, hi = 0.0, C
    for _ in range(40):
        mid = (lo + hi) / 2
        lab_m = lch_to_lab(L, mid, h)
        clip_m = lin_srgb_to_oklab(np.clip(oklab_to_lin_srgb(lab_m), 0, 1))
        if float(np.linalg.norm(lab_m - clip_m)) <= 0.02:
            lo = mid
        else:
            hi = mid
    return L, lo, h

def clip_result(L, C, h):
    """Naive per-channel RGB clipping: -> (rgb255, clipped OKLCH)."""
    lin = oklab_to_lin_srgb(lch_to_lab(L, C, h))
    lab_c = lin_srgb_to_oklab(np.clip(lin, 0, 1))
    return _encode(np.clip(lin, 0, 1)), lab_to_lch(lab_c)

# The beat-1 / beat-4 hero colors (computed from the transforms).
HERO_LAB = lin_srgb_to_oklab(np.array([0.05, 0.15, 0.90]))
HERO_LCH = lab_to_lch(HERO_LAB)
MAP_LCH = (0.65, 0.24, 150.0)            # out of gamut green
MAP_CLIP_RGB, MAP_CLIP_LCH = clip_result(*MAP_LCH)
MAP_DONE = css_gamut_map(*MAP_LCH)       # (L, C', h) after mapping

# ==================================================================
# BEAT 1 — Same Space, New Coordinates
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    cx, cy, sc = 470, 425, 1150.0     # a-b plane centre / px per unit
    L, C, h = HERO_LCH
    px = cx + sc * float(HERO_LAB[1]); py = cy - sc * float(HERO_LAB[2])
    # axes
    dr.line([cx - 330, cy, cx + 330, cy], fill=MUT, width=2)
    dr.line([cx, cy + 250, cx, cy - 250], fill=MUT, width=2)
    text_a(im, (cx + 342, cy), "+a red", f_sm, RED, 1.0, anchor="lm")
    text_a(im, (cx - 342, cy), "−a green", f_sm, GREEN, 1.0, anchor="rm")
    text_a(im, (cx, cy - 272), "+b yellow", f_sm, GOLD, 1.0, anchor="mm")
    text_a(im, (cx, cy + 276), "−b blue", f_sm, BLUE, 1.0, anchor="mm")
    rgb, _ = lch_swatch(L, C, h)
    if t < A[2]:
        text_a(im, (96, 84), "Every color a point in a box: OKLab",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        # Cartesian address: dashed guides to the axes
        dr.line([px, py, px, cy], fill=CYAN, width=2)
        dr.line([px, py, cx, py], fill=CYAN, width=2)
        dr.ellipse([px - 13, py - 13, px + 13, py + 13], fill=rgb,
                   outline=FG, width=2)
        _swatch(dr, [900, 200, 1090, 390], rgb)
        panel_box(dr, [860, 430, 1130, 560])
        text_a(im, (995, 466), f"L {L:.2f}", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (995, 504), f"a {float(HERO_LAB[1]):+.3f}", f_lab, CYAN,
               1.0, anchor="mm")
        text_a(im, (995, 542), f"b {float(HERO_LAB[2]):+.3f}", f_lab, CYAN,
               1.0, anchor="mm")
        return im
    # polar address: radius + angle on the same point
    text_a(im, (96, 84), "Same point, new coordinates: OKLCH",
           f_big, FG, ease((t - A[2]) / 0.6))
    u = ease((t - A[2]) / 1.2)
    r_px = sc * C * u
    dr.ellipse([cx - r_px, cy - r_px, cx + r_px, cy + r_px],
               outline=GOLD, width=3)
    dr.line([cx, cy, px, py], fill=GOLD, width=4)
    # angle arc
    arc_r = 120
    steps = 40
    pts = []
    for k in range(steps + 1):
        ang = math.radians(h) * k / steps
        pts.append((cx + arc_r * math.cos(ang), cy - arc_r * math.sin(ang)))
    dr.line(pts, fill=PURPLE, width=4)
    dr.ellipse([px - 13, py - 13, px + 13, py + 13], fill=rgb,
               outline=FG, width=2)
    text_a(im, (cx + 150, cy - 66), f"h {h:.0f}°", F(FB, 28), PURPLE, 1.0)
    if t >= A[3]:
        _chip(im, dr, (880, 190, 1210, 278), "C = √(a² + b²)",
              "Chroma — distance from the gray axis",
              ease((t - A[3]) / 0.6))
    if t >= A[4]:
        _chip(im, dr, (880, 300, 1210, 388), "h = atan2(b, a)",
              "Hue — the angle, in degrees",
              ease((t - A[4]) / 0.6), title_col=PURPLE)
    if t >= A[5]:
        panel_box(dr, [860, 430, 1130, 560])
        text_a(im, (995, 466), f"L {L:.2f}", f_lab, FG,
               ease((t - A[5]) / 0.6), anchor="mm")
        text_a(im, (995, 504), f"C {C:.3f}", f_lab, GOLD,
               ease((t - A[5]) / 0.6), anchor="mm")
        text_a(im, (995, 542), f"h {h:.0f}°", f_lab, PURPLE,
               ease((t - A[5]) / 0.6), anchor="mm")
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 640, "Nothing about the color changes — only its address changes",
                  ease((t - A[5]) / 0.6))
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 640, "A blue, this strong, this light",
                  ease((t - A[6]) / 0.6))
    return im

# ==================================================================
# BEAT 2 — Walking the Hue Wheel
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Hold hue fixed, walk lightness: a shade scale",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        for i, Lv in enumerate([0.30, 0.40, 0.50, 0.60, 0.70, 0.80]):
            rgb, in_g = lch_swatch(Lv, 0.10, 264.0)
            x = 110 + i * 178
            _swatch(dr, [x, 260, x + 150, 450], rgb,
                    edge=FG if in_g else RED)
            text_a(im, (x + 75, 486), f"L {Lv:.2f}", f_sm, MUT, 1.0,
                   anchor="mm")
        text_a(im, (640, 560), "h 264° and C 0.10 held — one family, dark to light",
               f_lab, GOLD, ease((t - A[1]) / 0.6) if t >= A[1] else 0.0,
               anchor="mm")
        return im
    if t < A[4]:
        text_a(im, (96, 84), "Hold lightness and chroma, walk the angle",
               f_big, FG, ease((t - A[2]) / 0.6))
        cx, cy, rr = 640, 410, 185
        for k in range(36):
            hh = k * 10.0
            rgb, in_g = lch_swatch(0.70, 0.11, hh)
            ang = math.radians(hh)
            x, y = cx + rr * math.cos(ang), cy - rr * math.sin(ang)
            dr.ellipse([x - 20, y - 20, x + 20, y + 20], fill=rgb,
                       outline=FG if in_g else RED, width=1)
        text_a(im, (cx, cy - 16), "L 0.70", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (cx, cy + 22), "C 0.11", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (cx, 668), "The hue wheel in even steps — every swatch computed",
               f_sm, MUT, ease((t - A[3]) / 0.6) if t >= A[3] else 0.0,
               anchor="mm")
        return im
    # CSS: the function, the ranges, the powerless hue
    text_a(im, (96, 84), "CSS writes it directly", f_big, FG,
           ease((t - A[4]) / 0.6))
    w_css = word_start(2, 4, 0)      # "CSS"
    w_fn = word_start(2, 4, 5)       # "oklch,"
    if t >= w_css:
        panel_box(dr, [240, 150, 1040, 240])
        text_a(im, (640, 195), "oklch(70%  0.11  264)", F(FB, 40), GOLD,
               ease((t - w_css) / 0.6), anchor="mm")
    if t >= A[5]:
        # L bar 0..1 and C bar 0..0.4 (real gray / real chroma ramps)
        for i in range(24):
            Lv = i / 23.0
            rgb, _ = lch_swatch(Lv, 0.0, 0.0)
            dr.rectangle([240 + i * 33, 300, 240 + (i + 1) * 33, 348],
                         fill=rgb, outline=EDGE)
        text_a(im, (240, 282), "L — 0 to 1, or a percentage", f_sm, FG, 1.0)
        for i in range(24):
            Cv = 0.4 * i / 23.0
            rgb, in_g = lch_swatch(0.70, Cv, 150.0)
            dr.rectangle([240 + i * 33, 400, 240 + (i + 1) * 33, 448],
                         fill=rgb, outline=FG if in_g else RED)
        text_a(im, (240, 382), "C — displayable colors usually stay under ~0.4",
               f_sm, FG, 1.0)
    if t >= A[6]:
        gray, _ = lch_swatch(0.6, 0.0, 0.0)
        _swatch(dr, [240, 500, 360, 600], gray)
        text_a(im, (390, 536), "At C = 0 the hue is powerless:", f_lab, FG,
               ease((t - A[6]) / 0.6), anchor="lm")
        text_a(im, (390, 576), "oklch(60% 0 none)", F(FB, 28), CYAN,
               ease((t - A[6]) / 0.6), anchor="lm")
    return im

# ==================================================================
# BEAT 3 — The Gamut Is Not a Cylinder
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (96, 84), "The cylinder promises too much",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        cx, cy, sc = 640, 400, 620.0
        # the cylinder's promise: a perfect circle at C = 0.4
        dr.ellipse([cx - sc * 0.4, cy - sc * 0.4, cx + sc * 0.4,
                    cy + sc * 0.4], outline=MUT, width=3)
        if t >= HDR_CLEAR:
            text_a(im, (cx, cy - sc * 0.4 - 30), "The promise: C up to 0.4, every hue, every lightness",
                   f_sm, MUT, ease((t - HDR_CLEAR) / 0.6), anchor="mm")
        if t >= A[2]:
            # the reality at L 0.55: the computed sRGB boundary
            pts = [(cx + sc * float(a), cy - sc * float(b))
                   for a, b in gamut_boundary(0.55)]
            dr.line(pts + [pts[0]], fill=GOLD, width=4)
            for hh in range(0, 360, 15):
                rgb, _ = lch_swatch(0.55, max_chroma(0.55, hh), hh)
                a_, b_ = lch_to_lab(0.55, max_chroma(0.55, hh), hh)[1:]
                x, y = cx + sc * float(a_), cy - sc * float(b_)
                dr.ellipse([x - 7, y - 7, x + 7, y + 7], fill=rgb)
            text_a(im, (cx, cy + sc * 0.4 + 38),
                   "The reality at L 0.55: the computed sRGB boundary",
                   f_sm, GOLD, ease((t - A[2]) / 0.6), anchor="mm")
        return im
    if t < A[6]:
        # two slices: where yellow peaks, where blue peaks
        text_a(im, (96, 84), "Peak chroma depends on hue and lightness",
               f_big, FG, ease((t - A[3]) / 0.6))
        for j, (Lv, hh, name, col) in enumerate([
                (0.85, 110.0, "Yellow peaks high", GOLD),
                (0.35, 264.0, "Blue peaks low", BLUE)]):
            cx = 320 + j * 640; cy, sc = 420, 950.0
            pts = [(cx + sc * float(a), cy - sc * float(b))
                   for a, b in gamut_boundary(Lv)]
            dr.line(pts + [pts[0]], fill=col, width=4)
            mc = max_chroma(Lv, hh)
            a_, b_ = lch_to_lab(Lv, mc, hh)[1:]
            x, y = cx + sc * float(a_), cy - sc * float(b_)
            rgb, _ = lch_swatch(Lv, mc, hh)
            dr.ellipse([x - 14, y - 14, x + 14, y + 14], fill=rgb,
                       outline=FG, width=2)
            text_a(im, (cx, 658), f"{name} — L {Lv:.2f}, max C {mc:.2f}",
                   f_lab, col, 1.0, anchor="mm")
        text_a(im, (640, 150), "Near black and near white, the solid shrinks to almost nothing",
               f_sm, MUT, ease((t - A[4]) / 0.6) if t >= A[4] else 0.0,
               anchor="mm")
        return im
    # two impossible triples
    text_a(im, (96, 84), "Triples that name colors a screen cannot show",
           f_big, FG, ease((t - A[6]) / 0.6))
    for j, (Lv, Cv, hh, name) in enumerate([
            (0.45, 0.18, 110.0, "A deep, vivid yellow"),
            (0.85, 0.20, 264.0, "A pale, blazing blue")]):
        x = 170 + j * 500
        panel_box(dr, [x, 200, x + 440, 470])
        text_a(im, (x + 220, 252), name, f_lab, FG, 1.0, anchor="mm")
        text_a(im, (x + 220, 316), f"oklch({Lv * 100:.0f}% {Cv:.2f} {hh:.0f})",
               F(FB, 30), GOLD, 1.0, anchor="mm")
        mc = max_chroma(Lv, hh)
        text_a(im, (x + 220, 372), f"At this lightness and hue, C stops at {mc:.2f}",
               f_sm, MUT, 1.0, anchor="mm")
        dr.line([x + 170, 396, x + 270, 446], fill=RED, width=6)
        dr.line([x + 170, 446, x + 270, 396], fill=RED, width=6)
        text_a(im, (x + 220, 520), "Outside the gamut", f_lab, RED, 1.0,
               anchor="mm")
    return im

# ==================================================================
# BEAT 4 — Mapping Without Breaking Hue
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    L0, C0, h0 = MAP_LCH
    if t < A[2]:
        text_a(im, (96, 84), "A color outside the gamut: something has to give",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        cx, cy, sc = 430, 410, 1050.0
        pts = [(cx + sc * float(a), cy - sc * float(b))
               for a, b in gamut_boundary(L0)]
        dr.line(pts + [pts[0]], fill=GOLD, width=4)
        text_a(im, (cx, cy + 268), f"The sRGB boundary at L {L0:.2f}",
               f_sm, GOLD, 1.0, anchor="mm")
        a_, b_ = lch_to_lab(L0, C0, h0)[1:]
        x, y = cx + sc * float(a_), cy - sc * float(b_)
        dr.line([cx, cy, x, y], fill=MUT, width=2)
        dr.ellipse([x - 13, y - 13, x + 13, y + 13], outline=RED, width=4)
        text_a(im, (x, y - 42), f"C {C0:.2f} — outside", f_lab, RED, 1.0,
               anchor="mm")
        if t >= A[1]:
            # naive clipping: channels clipped, hue and lightness move
            panel_box(dr, [800, 170, 1210, 470])
            text_a(im, (1005, 216), "Clip the RGB channels", f_lab, RED,
                   1.0, anchor="mm")
            _swatch(dr, [840, 250, 980, 390], MAP_CLIP_RGB)
            Lc, Cc, hc = MAP_CLIP_LCH
            text_a(im, (1050, 282), f"L {L0:.2f} → {Lc:.2f}", f_sm, FG,
                   1.0, anchor="lm")
            text_a(im, (1050, 322), f"h {h0:.0f}° → {hc:.0f}°", f_sm, FG,
                   1.0, anchor="lm")
            text_a(im, (1005, 428), "Hue and lightness dragged with it",
                   f_sm, MUT, ease((t - A[1]) / 0.6), anchor="mm")
        return im
    if t < A[4]:
        # CSS Color 4 mapping: C walks down the constant-hue ray
        text_a(im, (96, 84), "CSS Color 4: hold L and h, reduce C alone",
               f_big, FG, ease((t - A[2]) / 0.6))
        cx, cy, sc = 430, 410, 1050.0
        pts = [(cx + sc * float(a), cy - sc * float(b))
               for a, b in gamut_boundary(L0)]
        dr.line(pts + [pts[0]], fill=GOLD, width=4)
        span = max(0.1, A[3] - A[2])
        u = ease((t - A[2]) / span)
        Cm = C0 + (MAP_DONE[1] - C0) * u
        a_, b_ = lch_to_lab(L0, Cm, h0)[1:]
        x, y = cx + sc * float(a_), cy - sc * float(b_)
        a0_, b0_ = lch_to_lab(L0, C0, h0)[1:]
        x0, y0 = cx + sc * float(a0_), cy - sc * float(b0_)
        dr.line([cx, cy, x0, y0], fill=PURPLE, width=3)
        dr.ellipse([x0 - 11, y0 - 11, x0 + 11, y0 + 11], outline=MUT, width=3)
        rgbm, _ = lch_swatch(L0, Cm, h0)
        dr.ellipse([x - 14, y - 14, x + 14, y + 14], fill=rgbm,
                   outline=FG, width=2)
        panel_box(dr, [800, 170, 1210, 470])
        text_a(im, (1005, 216), "Gamut mapping", f_lab, PURPLE, 1.0,
               anchor="mm")
        text_a(im, (1005, 282), f"L {L0:.2f} — held", f_lab, FG, 1.0,
               anchor="mm")
        text_a(im, (1005, 330), f"h {h0:.0f}° — held", f_lab, FG, 1.0,
               anchor="mm")
        text_a(im, (1005, 378), f"C {C0:.2f} → {Cm:.2f}", f_lab, GOLD, 1.0,
               anchor="mm")
        text_a(im, (1005, 420), "Within a just noticeable difference",
               f_sm, MUT, 1.0, anchor="mm")
        text_a(im, (1005, 448), "of the clipped color",
               f_sm, MUT, 1.0, anchor="mm")
        if t >= A[3]:
            _paste_band(im, ease((t - A[3]) / 0.6))
            _band_fit(im, 640, "Hue survives; lightness survives; chroma pays",
                      ease((t - A[3]) / 0.6))
        return im
    # the polar bargain + the Munsell hand-off: a ring of painted chips
    text_a(im, (96, 84), "The same idea, a century earlier, in paint",
           f_big, FG, ease((t - A[4]) / 0.6))
    cx, cy = 640, 400
    for ring, (Lv, Cv, rr, rad) in enumerate([
            (0.75, 0.10, 205, 26), (0.55, 0.14, 130, 30)]):
        for k in range(20):
            hh = k * 18.0
            rgb, in_g = lch_swatch(Lv, Cv, hh)
            ang = math.radians(hh)
            x, y = cx + rr * math.cos(ang), cy - rr * math.sin(ang)
            dr.rounded_rectangle([x - rad, y - rad * 0.72, x + rad,
                                  y + rad * 0.72], 6, fill=rgb,
                                 outline=FG if in_g else EDGE, width=1)
    gray, _ = lch_swatch(0.55, 0.0, 0.0)
    dr.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=gray,
               outline=FG, width=2)
    text_a(im, (cx, 660), "Hue around, lightness up and down, chroma outward",
           f_sm, MUT, ease((t - A[5]) / 0.6) if t >= A[5] else 0.0,
           anchor="mm")
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 640, "His system is next: Munsell",
                  ease((t - A[6]) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
