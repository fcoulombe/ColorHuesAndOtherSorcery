#!/usr/bin/env python3
"""Animated programmatic clips for Episode 17 — How does paint work?

Visual standards (owner feedback Nov 25–26, 2026): the diagram itself
animates (no Ken Burns), key terms/labels/values rendered on screen by
this code. ALL diagrams are computed, never generated: spectrum bars are
built wavelength-by-wavelength from transmittance functions, and the CMY
overlap in beat 5 is a true per-channel multiply (ImageChops.multiply)
of cyan, magenta and yellow layers, so the centre comes out BLACK — the
standing project rule after a generated Venn got its overlaps wrong.

Standard #12 pass (Nov 27, 2026): NO PROGRESSIVE REVEAL. Every page is
complete and readable from frame 1 — the reflectance curve is drawn
whole, the catalogue rows of beat 6 are all present, the ink bars sit at
100%. The only motions left are (a) genuine demonstrations — the output
spectrum blending to its filtered state as the narration describes the
filtering (beat 1), the blue and yellow blobs merging into green
(beat 4). (A white narration highlight ring used to follow the
sentence windows — retired series-wide Nov 28, 2026.) Clips render at native 30 fps at FULL segment length
(standard #10), so the build never loops them.
"""
import json, os, re, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True)
os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (16, 16, 20)
FG = (240, 240, 235)
MUT = (175, 175, 170)
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(p, s):
    return ImageFont.truetype(p, s)


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def sstep(x):
    return ease(x)


def wl_rgb(wl):
    """Rough wavelength -> RGB (0..1), 380-700 nm."""
    if wl < 440:
        r, g, b = (440 - wl) / 60, 0.0, 1.0
    elif wl < 490:
        r, g, b = 0.0, (wl - 440) / 50, 1.0
    elif wl < 510:
        r, g, b = 0.0, 1.0, (510 - wl) / 20
    elif wl < 580:
        r, g, b = (wl - 510) / 70, 1.0, 0.0
    elif wl < 645:
        r, g, b = 1.0, (645 - wl) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    if wl < 420:
        f = 0.35 + 0.65 * (wl - 380) / 40
    elif wl > 660:
        f = 0.35 + 0.65 * (700 - wl) / 40
    else:
        f = 1.0
    return (r * f, g * f, b * f)


def spec_img(w, h, trans):
    """Spectrum bar image: each column is its wavelength colour scaled by
    trans(wl) in 0..1."""
    arr = np.zeros((h, w, 3), dtype=np.uint8)
    for i in range(w):
        wl = 380 + 320 * i / (w - 1)
        c = wl_rgb(wl)
        t = trans(wl)
        arr[:, i] = [int(255 * max(0.0, min(1.0, ch * t))) for ch in c]
    return Image.fromarray(arr)


def T_ALL(wl):
    return 1.0


def T_RED(wl):  # red paint: absorbs most of the non-red spectrum
    return 0.05 + 0.95 * sstep((wl - 580) / 40)


def T_YELLOW(wl):  # yellow layer: absorbs blue
    return sstep((wl - 475) / 30)


def T_GREEN(wl):  # yellow + blue layers: only the shared green band survives
    return T_YELLOW(wl) * (1.0 - sstep((wl - 575) / 30))


SPEC = spec_img(1000, 84, T_ALL)
SPEC_RED = spec_img(1000, 84, T_RED)
SPEC_YEL = spec_img(1000, 84, T_YELLOW)
SPEC_GRN = spec_img(1000, 84, T_GREEN)
SPEC_DIM = spec_img(1000, 84, lambda wl: 0.12)
SPEC_GREY = spec_img(1000, 84, lambda wl: T_GREEN(wl) * 0.45 + 0.10)


def bar(im, x, y, w, h, img):
    im.paste(img.resize((w, h)), (x, y))
    ImageDraw.Draw(im).rectangle([x, y, x + w, y + h], outline=(120, 120, 128), width=2)


def blend_bar(im, x, y, w, h, img_a, img_b, u):
    a = img_a.resize((w, h))
    b = img_b.resize((w, h))
    im.paste(Image.blend(a, b, u), (x, y))
    ImageDraw.Draw(im).rectangle([x, y, x + w, y + h], outline=(120, 120, 128), width=2)


def arrow(dr, x, y0, y1, col=ACC):
    dr.line([x, y0, x, y1], fill=col, width=6)
    dr.polygon([(x - 11, y1 - 16), (x + 11, y1 - 16), (x, y1 + 4)], fill=col)


# ---- segment lengths + narration-sentence windows (narration timing) ----
import panels  # noqa: E402  (NARR = the spoken text the timings derive from)
ATEMPO = 0.92


def _dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", path],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


SEG_DUR = {b: _dur(os.path.join(HERE, "audio-umbrella", f"beat{b}.mp3")) / ATEMPO
           for b in range(1, 7)}


def _sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


def windows(beat):
    """(start, end) per narration sentence, word-share of the segment —
    the same timing basis as the burned-in captions."""
    ss = _sentences(panels.NARR[beat - 1])
    total = sum(len(s.split()) for s in ss)
    out, t = [], 0.0
    for s in ss:
        d = SEG_DUR[beat] * len(s.split()) / total
        out.append((t, t + d))
        t += d
    return out


WIN = {b: windows(b) for b in range(1, 7)}


FPS = 30


def render(idx, draw_fn):
    dur_s = SEG_DUR[idx] + 0.5  # full segment length + headroom: never looped
    n = int(round(dur_s * FPS))
    fd = os.path.join(FRAMES, f"beat{idx}")
    os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd):
        os.remove(os.path.join(fd, old))
    for k in range(n):
        t = k / FPS
        im = Image.new("RGB", (W, H), BG)
        draw_fn(im, ImageDraw.Draw(im, "RGBA"), t)
        im.save(os.path.join(fd, f"{k:03d}.png"))
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(fd, "%03d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out, f"{dur_s:.2f}s")


# ---- Beat 1: white light through one paint layer ----
def b1(im, dr, t):
    dr.text((70, 60), "ADDITIVE: a screen emits light", font=F(FR, 27), fill=MUT)
    dr.text((70, 96), "SUBTRACTIVE: paint removes it", font=F(FB, 30), fill=FG)
    dr.text((70, 168), "White light in", font=F(FB, 26), fill=FG)
    bar(im, 70, 205, 1140, 84, SPEC)
    arrow(dr, 640, 300, 348)
    # the paint layer: present at full strength from frame 1
    lay = Image.new("RGBA", (1140, 78), (204, 40, 30, 220))
    im.paste(lay, (70, 356), lay)
    dr = ImageDraw.Draw(im, "RGBA")
    dr.rectangle([70, 356, 1210, 434], outline=(230, 90, 70), width=3)
    dr.text((92, 380), "One layer of paint — a partially absorbing medium",
            font=F(FB, 28), fill=(255, 255, 255))
    arrow(dr, 640, 444, 492)
    dr.text((70, 500), "What reaches your eye", font=F(FB, 26), fill=FG)
    # DEMONSTRATION kept: the output spectrum is filtered as the narration
    # describes the filtering (sentences 4-5: the layer filters it, some
    # wavelengths are swallowed), then holds at the filtered state.
    a, b = WIN[1][3][0], WIN[1][4][1]
    blend_bar(im, 70, 538, 1140, 84, SPEC, SPEC_RED, ease((t - a) / (b - a)))
    dr = ImageDraw.Draw(im, "RGBA")
    # closing caption: readable content — present from frame 1
    dr.rectangle([70, 648, 118, 688], fill=(215, 45, 32), outline=(200, 200, 205), width=2)
    dr.text((132, 654), "Only what the layer did not swallow survives",
            font=F(FR, 26), fill=MUT)


render(1, b1)


# ---- Beat 2: one layer — the red paint reflectance curve ----
def b2(im, dr, t):
    dr.text((70, 56), "One pigment: absorbs some wavelengths, reflects the rest",
            font=F(FB, 30), fill=FG)
    x0, y0, pw, ph = 110, 190, 900, 380
    dr.rectangle([x0, y0, x0 + pw, y0 + ph], outline=(110, 110, 118), width=2)
    for wl in (400, 500, 600, 700):
        x = x0 + pw * (wl - 380) / 320
        dr.line([x, y0 + ph, x, y0 + ph + 8], fill=MUT, width=2)
        st = f"{wl}"
        dr.text((x - dr.textlength(st, font=F(FR, 21)) / 2, y0 + ph + 14), st,
                font=F(FR, 21), fill=MUT)
    dr.text((x0 + pw - 60, y0 + ph + 44), "nm", font=F(FR, 21), fill=MUT)
    # the whole reflectance curve + filled spectrum, from frame 1
    steps = 150
    for i in range(steps):
        wl = 380 + 320 * i / steps
        x = x0 + pw * i / steps
        r = T_RED(wl)
        ytop = y0 + ph - r * (ph - 16)
        c = tuple(int(255 * ch) for ch in wl_rgb(wl))
        dr.line([x, ytop, x, y0 + ph], fill=c, width=7)
    pts = []
    for i in range(steps + 1):
        wl = 380 + 320 * i / steps
        pts.append((x0 + pw * i / steps, y0 + ph - T_RED(wl) * (ph - 16)))
    dr.line(pts, fill=(255, 255, 255), width=4, joint="curve")
    dr.rectangle([x0 + 14, y0 + 14, x0 + 430, y0 + 108], fill=(10, 10, 14, 185))
    dr.text((x0 + 26, y0 + 26), "ABSORBED", font=F(FB, 30), fill=(150, 170, 255))
    dr.text((x0 + 26, y0 + 66), "Most of the non-red spectrum", font=F(FR, 24), fill=(220, 220, 215))
    dr.rectangle([x0 + pw - 314, y0 + 14, x0 + pw - 14, y0 + 108], fill=(10, 10, 14, 185))
    dr.text((x0 + pw - 300, y0 + 26), "REFLECTED", font=F(FB, 30), fill=(255, 110, 90))
    dr.text((x0 + pw - 300, y0 + 66), "The red band", font=F(FR, 24), fill=(220, 220, 215))
    # the swatch is red from frame 1 — it is the paint's colour
    dr.rectangle([1050, 190, 1210, 350], fill=(215, 45, 32), outline=(200, 200, 205), width=3)
    dr.text((1050, 366), "“Red” paint", font=F(FB, 25), fill=FG)
    dr.text((70, 648), "The colour you see is what the paint spares",
            font=F(FB, 29), fill=ACC_TXT)


render(2, b2)


# ---- Beat 3: mixing = stacking filters ----
def b3(im, dr, t):
    rows = [
        ("White light", SPEC),
        ("After the YELLOW layer — blue absorbed", SPEC_YEL),
        ("After the BLUE layer — red absorbed too", SPEC_GRN),
    ]
    y = 120
    for lab, img in rows:
        dr.text((70, y), lab, font=F(FB, 25), fill=FG)
        bar(im, 70, y + 36, 900, 72, img)
        dr = ImageDraw.Draw(im, "RGBA")
        y += 148
    # layer chips down the right side
    for i, (c, lab) in enumerate([((255, 215, 0), "YELLOW"), ((40, 90, 220), "BLUE")]):
        yy = 268 + i * 148
        dr.rectangle([1010, yy, 1210, yy + 72], fill=c, outline=(200, 200, 205), width=2)
        tc = (20, 20, 20) if i == 0 else (255, 255, 255)
        dr.text((1030, yy + 22), lab, font=F(FB, 24), fill=tc)
    # closing lines: readable content — present from frame 1
    dr.rectangle([70, 592, 118, 640], fill=(40, 190, 70), outline=(200, 200, 205), width=2)
    dr.text((132, 602), "What both layers let through is shared:  GREEN",
            font=F(FB, 28), fill=(90, 230, 130))
    dr.text((70, 662), "Ideal block-dye model:  blue + yellow = green",
            font=F(FR, 26), fill=MUT)


render(3, b3)


# ---- Beat 4: why real paint is harder — Kubelka–Munk ----
def b4(im, dr, t):
    dr.text((70, 60), "The ideal model, alone:", font=F(FB, 29), fill=FG)
    # ideal multiply prediction at its final state from frame 1:
    # the shared band collapses toward grey
    bar(im, 70, 110, 520, 76, SPEC_GREY)
    dr = ImageDraw.Draw(im, "RGBA")
    dr.text((70, 210), "Simple multiplying points at grey…", font=F(FR, 26), fill=MUT)
    dr.text((520, 96), "?", font=F(FB, 64), fill=ACC_TXT)
    dr.text((700, 60), "A real mixture:", font=F(FB, 29), fill=FG)
    # DEMONSTRATION kept: blue and yellow blobs move together and merge
    # into green, timed to the sentence that states the real outcome
    # (sentence 2), then hold merged.
    a, b = WIN[4][1]
    m = ease((t - a) / (b - a))
    bx = 790 + 90 * m
    yx = 1130 - 90 * m
    cy = 178
    dr.ellipse([bx - 62, cy - 62, bx + 62, cy + 62], fill=(40, 90, 220))
    dr.ellipse([yx - 62, cy - 62, yx + 62, cy + 62], fill=(255, 215, 0))
    if m > 0.55:
        g = ease((m - 0.55) / 0.45)
        r = int(10 + 62 * g)
        dr.ellipse([960 - r, cy - r, 960 + r, cy + r], fill=(40, 190, 70),
                   outline=(220, 220, 225), width=3)
    dr.text((700, 256), "…and comes out green", font=F(FR, 26), fill=(90, 230, 130))
    dr.line([70, 330, 1210, 330], fill=(70, 70, 78), width=2)
    # the Kubelka–Munk block: readable content — present from frame 1
    dr.text((70, 380), "Predicting a mixture's reflectance", font=F(FB, 40), fill=FG)
    dr.text((70, 436), "from its components takes a more complex model:",
            font=F(FB, 40), fill=FG)
    dr.text((70, 520), "KUBELKA–MUNK THEORY", font=F(FB, 58), fill=ACC_TXT)
    dr.text((70, 610), "Mixing paint is not just multiplying spectra",
            font=F(FR, 29), fill=MUT)


render(4, b4)


# ---- Beat 5: CMYK — ink bars + true multiply overlap ----
def cmy_overlap(size=330):
    """Three filled circles (C, M, Y) multiplied per channel on white.
    Centre = (0,255,255)*(255,0,255)*(255,255,0) = (0,0,0) = BLACK."""
    base = Image.new("RGB", (size, size), (255, 255, 255))
    cols = [(0, 255, 255), (255, 0, 255), (255, 255, 0)]
    offs = [(0.30, 0.34), (0.62, 0.34), (0.46, 0.62)]
    r = size * 0.26
    out = base
    for c, (fx, fy) in zip(cols, offs):
        layer = Image.new("RGB", (size, size), (255, 255, 255))
        d = ImageDraw.Draw(layer)
        d.ellipse([fx * size - r, fy * size - r, fx * size + r, fy * size + r], fill=c)
        out = ImageChops.multiply(out, layer)
    return out


OVERLAP = cmy_overlap()
# sanity: centre pixel of the overlap must be black
assert OVERLAP.getpixel((165, 150)) == (0, 0, 0), OVERLAP.getpixel((165, 150))
# muddy CMY black swatch with blurred Aa (pre-rendered once)
_aa = Image.new("RGB", (80, 80), (74, 62, 52))
ImageDraw.Draw(_aa).text((10, 12), "Aa", font=F(FB, 44), fill=(30, 26, 22))
MUDDY_AA = _aa.filter(ImageFilter.GaussianBlur(3))


def b5(im, dr, t):
    dr.text((70, 56), "Making black from CMY alone:", font=F(FB, 29), fill=FG)
    inks = [("C", (0, 174, 239)), ("M", (236, 0, 140)), ("Y", (255, 235, 0))]
    y = 118
    for lab, c in inks:
        dr.text((70, y + 8), lab, font=F(FB, 30), fill=c)
        dr.rectangle([120, y, 550, y + 44], outline=(110, 110, 118), width=2)
        dr.rectangle([120, y, 550, y + 44], fill=c)  # bars at 100% from frame 1
        dr.text((566, y + 8), "100%", font=F(FR, 25), fill=MUT)
        y += 66
    # = 300% ink + muddy swatch: present from frame 1
    dr.text((70, y + 6), "= 300% ink", font=F(FB, 32), fill=(255, 90, 80))
    dr.rectangle([360, y - 6, 440, y + 74], fill=(74, 62, 52), outline=(160, 160, 165), width=2)
    im.paste(MUDDY_AA, (360, y - 6))
    dr = ImageDraw.Draw(im, "RGBA")
    dr.text((462, y + 20), "Costly, muddy", font=F(FR, 26), fill=MUT)
    dr.line([70, 438, 1210, 438], fill=(70, 70, 78), width=2)
    # the K section: complete from frame 1
    dr.text((70, 448), "With the K (key) plate instead:", font=F(FB, 29), fill=FG)
    dr.text((70, 512), "K", font=F(FB, 30), fill=FG)
    dr.rectangle([120, 506, 550, 550], outline=(110, 110, 118), width=2)
    dr.rectangle([120, 506, 550, 550], fill=(18, 18, 18))
    dr.text((566, 514), "100%", font=F(FR, 25), fill=MUT)
    dr.rectangle([730, 450, 830, 550], fill=(8, 8, 8), outline=(200, 200, 205), width=2)
    dr.text((748, 472), "Aa", font=F(FB, 52), fill=(245, 245, 245))
    dr.text((70, 596), "Less ink · consistent dark tones · sharp text",
            font=F(FB, 28), fill=ACC_TXT)
    # CMY multiply overlap, right side — static, as before
    im.paste(OVERLAP.resize((300, 300)), (890, 96))
    dr = ImageDraw.Draw(im, "RGBA")
    dr.text((918, 66), "C × M × Y overlaps,", font=F(FR, 23), fill=MUT)
    dr.text((918, 404), "Multiplied: centre = BLACK", font=F(FB, 23), fill=FG)


render(5, b5)


# ---- Beat 6: the three filters as colours + black ----
B6_ROWS = [
    ("CYAN", (0, 200, 220), "Absorbs RED", "Reflects 490–520 nm — the blue-green band",
     lambda wl: 1.0 if 490 <= wl <= 520 else 0.10),
    ("MAGENTA", (225, 60, 170), "Absorbs GREEN", "Midway between blue and red — printer's runs redder",
     lambda wl: 0.10 if 490 <= wl <= 580 else 1.0),
    ("YELLOW", (255, 215, 0), "Absorbs BLUE", "Reflects the 575–585 nm band",
     lambda wl: 1.0 if wl >= 565 else 0.10),
    ("BLACK (K)", (235, 235, 235), "Absorbs EVERYTHING", "Total absorption — achromatic, no chroma",
     lambda wl: 0.02),
]
B6_IMGS = [spec_img(560, 62, trans) for _, _, _, _, trans in B6_ROWS]


def b6(im, dr, t):
    y = 92
    for i, (name, c, absorbs, note, _trans) in enumerate(B6_ROWS):
        chip = c if name != "BLACK (K)" else (40, 40, 40)
        dr.rectangle([70, y, 150, y + 80], fill=chip, outline=(200, 200, 205), width=2)
        dr.text((172, y + 2), name, font=F(FB, 30), fill=c)
        dr.text((172, y + 42), absorbs, font=F(FR, 24), fill=MUT)
        im.paste(B6_IMGS[i], (650, y + 8))
        dr = ImageDraw.Draw(im, "RGBA")
        dr.rectangle([650, y + 8, 1210, y + 70], outline=(120, 120, 128), width=2)
        dr.text((650, y + 84), note, font=F(FR, 22), fill=MUT)
        y += 152


render(6, b6)
print("all animated clips done")
