"""Animated clips for the Munsell episode — What is the Munsell Color
System? (1280x720), Episode 124, Color Spaces and Models atlas.

Created Dec 30, 2026, in the Dec 29-30 pipeline pattern (CIELAB pilot
machinery). Four beats rendered at FULL segment length, 30 fps, timed
from the ASR sentence anchors in timings.json. Flat 2D diagrams on a
dark panel (10,10,14), coarse and bold:

  Beat 1 — the three scales (hue chips, value ramp, chroma ramp), each
  in equal visual steps; the 1905 book panel.
  Beat 2 — the ten-hue circle (5 principal + 5 intermediate families),
  the value/chroma axes, then the irregular "color tree" cross-section
  (schematic-but-grounded in the documented renotation shape: yellows
  peak high near value 8, reds reach farthest chroma at mid value,
  blues peak lower near value 3-4 — see source.md).
  Beat 3 — the 1943 renotation: 3,000,000 judgments, 40 observers,
  2,734 colors in CIE xyY under Illuminant C, the notation <-> CIE
  bridge, ASTM D1535.
  Beat 4 — living uses (soil, archaeology, dentistry, conservation),
  the Book of Color's roughly 1,500 chips, the OKLCH look-back and the
  Natural Color System hand-off.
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
TAIL_PAD = {1: 0.4, 2: 0.6, 3: 0.1}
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
# Munsell palette (display approximations of the ten hue families)
# ==================================================================
HUES = [("R", (198, 52, 44)), ("YR", (232, 126, 40)), ("Y", (238, 200, 60)),
        ("GY", (160, 190, 70)), ("G", (60, 168, 84)), ("BG", (50, 170, 160)),
        ("B", (58, 96, 198)), ("PB", (110, 80, 180)), ("P", (168, 72, 160)),
        ("RP", (205, 60, 110))]

def gray_of_value(v):
    g = int(round(18 + v * 22.7))
    return (g, g, g)

def chroma_mix(col, c, cmax=14.0):
    g = (128, 128, 128)
    return mix(g, col, clamp(c / cmax))

# ==================================================================
# BEAT 1 — A Painter's System
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[6]:
        text_a(im, (96, 84), "Three scales, each in equal visual steps",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        # Hue row: the five principal hues
        text_a(im, (96, 168), "Hue", f_lab, GOLD, 1.0)
        for i, (nm, col) in enumerate(HUES[::2] if False else
                                      [HUES[0], HUES[2], HUES[4], HUES[6], HUES[8]]):
            x = 300 + i * 185
            _swatch(dr, [x, 138, x + 160, 218], col)
            text_a(im, (x + 80, 240), nm, f_sm, MUT, 1.0, anchor="mm")
        # Value row: 0..10 gray ramp
        text_a(im, (96, 330), "Value", f_lab, CYAN,
               ease((t - A[3]) / 0.6) if t >= A[3] else 0.0)
        if t >= A[3]:
            for i in range(11):
                x = 300 + i * 84
                _swatch(dr, [x, 300, x + 72, 380], gray_of_value(i))
            text_a(im, (300, 404), "0 — ideal black", f_sm, MUT, 1.0)
            text_a(im, (1184, 404), "10 — ideal white", f_sm, MUT, 1.0,
                   anchor="rm")
        # Chroma row: reds walking away from gray
        text_a(im, (96, 492), "Chroma", f_lab, RED,
               ease((t - A[4]) / 0.6) if t >= A[4] else 0.0)
        if t >= A[4]:
            for i, c in enumerate([0, 2, 4, 6, 8, 10, 12, 14]):
                x = 300 + i * 108
                _swatch(dr, [x, 462, x + 92, 542],
                        chroma_mix(HUES[0][1], c))
                text_a(im, (x + 46, 566), f"{c}", f_sm, MUT, 1.0,
                       anchor="mm")
            text_a(im, (300, 610), "0 — neutral gray", f_sm, MUT, 1.0)
            text_a(im, (1184, 610), "open-ended", f_sm, GOLD, 1.0,
                   anchor="rm")
        return im
    panel_box(dr, [290, 170, 990, 470])
    text_a(im, (640, 252), "A Color Notation", F(FB, 62), GOLD,
           ease((t - A[6]) / 0.7), anchor="mm")
    text_a(im, (640, 330), "Albert H. Munsell — art teacher and painter",
           f_lab, FG, ease((t - A[6] - 0.3) / 0.7), anchor="mm")
    text_a(im, (640, 392), "1905", F(FB, 40), CYAN,
           ease((t - A[6] - 0.5) / 0.7), anchor="mm")
    _paste_band(im, ease((t - A[6]) / 0.6))
    _band_fit(im, 610, "Ordered the way it looks — not the way pigments mix",
              ease((t - A[6]) / 0.6))
    return im

# ==================================================================
# BEAT 2 — The Notation and the Tree
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (96, 84), "Ten hue families around a circle",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        cx, cy, r = 470, 400, 215
        for i, (nm, col) in enumerate(HUES):
            a0 = -90 + i * 36
            dr.pieslice([cx - r, cy - r, cx + r, cy + r], a0 + 2, a0 + 34,
                        fill=col, outline=BG, width=3)
            lx = cx + (r + 52) * math.cos(math.radians(a0 + 18))
            ly = cy + (r + 52) * math.sin(math.radians(a0 + 18))
            text_a(im, (lx, ly), nm, f_lab, col, 1.0, anchor="mm")
        text_a(im, (cx, cy), "5R", F(FB, 44), FG, 1.0, anchor="mm")
        # notation chip, timed to the spoken example (sentence 1, word 16)
        w_not = word_start(2, 0, 16)
        if t >= w_not:
            _chip(im, dr, (830, 250, 1210, 368), "5R 5/10",
                  "Hue  Value / Chroma", ease((t - w_not) / 0.6))
        if t >= A[1]:
            _chip(im, dr, (830, 402, 1210, 490), "5R",
                  "The middle red", ease((t - A[1]) / 0.6),
                  title_col=CYAN)
        text_a(im, (830, 560), "Each family: 10 steps — 100 in all",
               f_sm, MUT, ease((t - A[2]) / 0.6) if t >= A[2] else 0.0)
        return im
    if t < A[5]:
        text_a(im, (96, 84), "Value runs 0 to 10 — chroma just keeps going",
               f_big, FG, ease((t - A[3]) / 0.6))
        # value axis (vertical grays)
        for i in range(11):
            y = 560 - i * 40
            _swatch(dr, [150, y - 34, 330, y + 6], gray_of_value(i))
            text_a(im, (356, y - 14), f"{i}", f_sm, MUT, 1.0, anchor="lm")
        text_a(im, (240, 640), "Value", f_lab, CYAN, 1.0, anchor="mm")
        # chroma axis (horizontal reds at value 5)
        for i, c in enumerate([0, 2, 4, 6, 8, 10, 12, 14]):
            x = 520 + i * 88
            _swatch(dr, [x, 330, x + 76, 430], chroma_mix(HUES[0][1], c))
            text_a(im, (x + 38, 458), f"{c}", f_sm, MUT, 1.0, anchor="mm")
        dr.line([520, 500, 1210, 500], fill=MUT, width=3)
        dr.polygon([(1210, 500), (1188, 490), (1188, 510)], fill=MUT)
        text_a(im, (865, 545), "Chroma — no fixed top", f_lab, RED, 1.0,
               anchor="mm")
        if t >= A[4]:
            _chip(im, dr, (520, 120, 1210, 208), "N 5/",
                  "A neutral: no hue, no chroma",
                  ease((t - A[4]) / 0.6), title_col=FG)
        return im
    # the color tree cross-section (schematic, grounded — source.md)
    text_a(im, (96, 84), "Not a sphere: the color tree",
           f_big, FG, ease((t - A[5]) / 0.6))
    ox = 300                      # neutral axis (chroma 0)
    def X(c): return ox + c * 52
    def Y(v): return 640 - v * 50
    prof = [(0, 10), (1.5, 9.3), (4, 8.6), (9, 8.0), (7, 7.0), (10, 6.0),
            (13.5, 5.0), (11, 4.0), (7.5, 3.2), (4, 2.0), (1.5, 1.0),
            (0, 0)]
    pts = [(X(c), Y(v)) for c, v in prof]
    dr.polygon(pts + [(ox, Y(0))], fill=PANEL, outline=EDGE, width=3)
    dr.line([ox, Y(10.4), ox, Y(-0.4)], fill=MUT, width=3)
    for v in range(0, 11):
        text_a(im, (ox - 18, Y(v)), f"{v}", f_sm, MUT, 1.0, anchor="rm")
    text_a(im, (ox - 90, Y(5)), "Value", f_lab, CYAN, 1.0, anchor="mm")
    peaks = [(9, 8.0, HUES[2][1], "Saturated yellows — high, near value 8"),
             (13.5, 5.0, HUES[0][1], "Reds reach farthest — chroma 14 and more"),
             (7.5, 3.2, HUES[6][1], "Saturated blues — low, near value 3 to 4")]
    for c, v, col, lab in peaks:
        x, y = X(c), Y(v)
        dr.ellipse([x - 13, y - 13, x + 13, y + 13], fill=col,
                   outline=FG, width=2)
    text_a(im, (X(9) + 30, Y(8.0)), peaks[0][3], f_sm, HUES[2][1], 1.0,
           anchor="lm")
    text_a(im, (X(13.5) - 10, Y(5.0) - 44), peaks[1][3], f_sm, RED, 1.0,
           anchor="rm")
    text_a(im, (X(7.5) + 30, Y(3.2)), peaks[2][3], f_sm, BLUE, 1.0,
           anchor="lm")
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 640, "Every hue family bulges out as far as its pigments reach",
                  ease((t - A[6]) / 0.6))
    return im

# ==================================================================
# BEAT 3 — Three Million Judgments
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        text_a(im, (96, 84), "Were the equal-looking steps really equal?",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        for r_ in range(3):
            for c_ in range(8):
                col = HUES[(r_ * 8 + c_) % 10][1]
                col = chroma_mix(col, 4 + ((r_ * 8 + c_) % 5) * 2)
                x, y = 110 + c_ * 134, 190 + r_ * 130
                _swatch(dr, [x, y, x + 112, y + 96], col)
        text_a(im, (640, 640), "The Munsell Book of Color — 1929, page after page of painted chips",
               f_sm, MUT, ease((t - A[0] - 1.0) / 0.6) if t >= A[0] else 0.0,
               anchor="mm")
        return im
    if t < A[6]:
        text_a(im, (96, 84), "1943: the renotation",
               f_big, FG, ease((t - A[2]) / 0.6))
        text_a(im, (96, 140), "Newhall, Nickerson and Judd — for the Optical Society of America",
               f_sm, MUT, ease((t - A[2]) / 0.6))
        if t >= A[3]:
            _chip(im, dr, (110, 210, 620, 330), "3,000,000",
                  "Visual judgments", ease((t - A[3]) / 0.6))
            _chip(im, dr, (660, 210, 1170, 330), "40",
                  "Observers comparing the chips",
                  ease((t - A[3] - 0.5) / 0.6), title_col=CYAN)
        if t >= A[4]:
            w_cie = word_start(3, 4, 9)   # "tabulated"
            if t >= w_cie:
                _chip(im, dr, (110, 380, 620, 500), "2,734 Colors",
                      "Tabulated in CIE xyY, under Illuminant C",
                      ease((t - w_cie) / 0.6), title_col=GREEN)
            _chip(im, dr, (660, 380, 1170, 500), "Spectrophotometer",
                  "The chips, measured", ease((t - A[4]) / 0.6),
                  title_col=PURPLE)
        if t >= A[5]:
            text_a(im, (640, 590), "Munsell notation  <->  CIE numbers",
                   f_lab, GOLD, ease((t - A[5]) / 0.6), anchor="mm")
        return im
    text_a(im, (96, 84), "The method lives on",
           f_big, FG, ease((t - A[6]) / 0.6))
    _chip(im, dr, (290, 240, 990, 380), "ASTM D1535",
          "The standard practice today", ease((t - A[6]) / 0.6))
    _paste_band(im, ease((t - A[6] - 0.4) / 0.6))
    _band_fit(im, 610, "Equal steps, smoothed until they measurably are equal",
              ease((t - A[6] - 0.4) / 0.6))
    return im

# ==================================================================
# BEAT 4 — Where It Still Works
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (96, 84), "Where a physical sample beats a screen",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        if t >= A[1]:
            _chip(im, dr, (110, 200, 620, 320), "Soil Color Charts",
                  "Matched against the earth, in the field",
                  ease((t - A[1]) / 0.6))
        if t >= A[2]:
            _chip(im, dr, (660, 200, 1170, 320), "Archaeology",
                  "Recording a color before it changes",
                  ease((t - A[2]) / 0.6), title_col=CYAN)
            w_den = word_start(4, 2, 1)   # "dentists,"
            if t >= w_den:
                _chip(im, dr, (110, 370, 620, 490), "Dentistry",
                      "Choosing a shade that must match",
                      ease((t - w_den) / 0.6), title_col=GREEN)
            _chip(im, dr, (660, 370, 1170, 490), "Art Conservation",
                  "The same shared language",
                  ease((t - A[2] - 0.8) / 0.6), title_col=PURPLE)
        # a row of earth-tone chips under the soil panel
        if t >= A[1]:
            for i, col in enumerate([(122, 84, 52), (150, 108, 66),
                                     (96, 66, 44), (172, 138, 92),
                                     (80, 58, 40)]):
                x = 110 + i * 104
                _swatch(dr, [x, 560, x + 88, 630], col)
        return im
    if t < A[5]:
        text_a(im, (96, 84), "A book of physical standards",
               f_big, FG, ease((t - A[3]) / 0.6))
        _chip(im, dr, (240, 220, 1040, 360), "Roughly 1,500 Chips",
              "Matte and glossy collections",
              ease((t - A[3]) / 0.6))
        _paste_band(im, ease((t - A[3] - 0.6) / 0.6))
        _band_fit(im, 610, "Hold the chip beside the thing itself",
                  ease((t - A[3] - 0.6) / 0.6))
        return im
    text_a(im, (96, 84), "The same three ideas, twice",
           f_big, FG, ease((t - A[5]) / 0.6))
    _chip(im, dr, (150, 200, 620, 320), "OKLCH",
          "Polar coordinates — previous episode",
          ease((t - A[4]) / 0.6) if t >= A[4] else 0.0)
    _chip(im, dr, (660, 200, 1130, 320), "Munsell, 1905",
          "Paint, paper, and the eye",
          ease((t - A[5]) / 0.6), title_col=CYAN)
    if t >= A[6]:
        _chip(im, dr, (240, 400, 1040, 520), "Natural Color System",
              "Next: built on how colors look",
              ease((t - A[6]) / 0.6), title_col=GREEN)
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
