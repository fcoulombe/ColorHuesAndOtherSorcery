"""Animated clips for the CAM16 episode — What is CAM16? (1280x720),
Episode 128, Color Spaces and Models atlas (position 9).

Created Dec 30, 2026, from scratch under the owner's atlas commission.
Four beats rendered at FULL segment length (no looping in the build),
30 fps true unique frames, timed from the ASR sentence anchors in
timings.json. Flat 2D computed diagrams (the Dec 28, 2026 standard):
swatch colors are REAL Lab->sRGB conversions computed in numpy
(CIE 15 / ISO/CIE 11664-4, D65). The appearance demos are simplified
and labelled as such (see source.md): the Hunt-direction demo scales
a real Lab color's chroma with a luminance factor, the Stevens demo
scales gray contrast, and the simultaneous-contrast patch is a
genuinely identical RGB on two backgrounds. No full CAM16 forward
model is implemented or claimed:

  Beat 1 — the same patch in dim vs bright rooms (computed apparent
  Lab), Hunt and Stevens curves, simultaneous contrast.
  Beat 2 — the four viewing-condition inputs as chips timed to the
  narration, then the correlates diagram (J/C/h with Q/M/s/H).
  Beat 3 — CIECAM02's two spaces and its blue breakdowns vs CAM16's
  one space; the three tools CAM16 / CAT16 / CAM16-UCS.
  Beat 4 — CIECAM16 / CIE 248:2022, the HCT phone palette (hue
  rotations computed in Lab), and the IPT contrast / Adobe RGB
  hand-off.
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
TAIL_PAD = {1: 0.4, 2: 0.29, 3: 0.21}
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


# ==================================================================
# REAL color math (CIE 15 / ISO/CIE 11664-4), D65 — for swatches
# ==================================================================
M_SRGB2XYZ = np.array([
    [0.41239080, 0.35758434, 0.18048079],
    [0.21263901, 0.71516868, 0.07219232],
    [0.01933082, 0.11919478, 0.95053215]])
M_XYZ2SRGB = np.linalg.inv(M_SRGB2XYZ)
WHITE = {"D65": np.array([0.950489, 1.0, 1.088840]),
         "D50": np.array([0.964212, 1.0, 0.825188])}
DELTA = 6.0 / 29.0
def _f(t):
    t = np.asarray(t, dtype=np.float64)
    return np.where(t > DELTA ** 3, np.cbrt(t),
                    t / (3 * DELTA ** 2) + 4.0 / 29.0)
def _f_inv(ft):
    ft = np.asarray(ft, dtype=np.float64)
    return np.where(ft > DELTA, ft ** 3,
                    3 * DELTA ** 2 * (ft - 4.0 / 29.0))
def xyz_to_lab(xyz, white="D65"):
    r = np.asarray(xyz, dtype=np.float64) / WHITE[white]
    fx, fy, fz = _f(r[..., 0]), _f(r[..., 1]), _f(r[..., 2])
    return np.stack([116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)], axis=-1)
def lab_to_xyz(lab, white="D65"):
    lab = np.asarray(lab, dtype=np.float64)
    fy = (lab[..., 0] + 16) / 116.0
    fx = fy + lab[..., 1] / 500.0
    fz = fy - lab[..., 2] / 200.0
    return np.stack([_f_inv(fx), _f_inv(fy), _f_inv(fz)], axis=-1) * WHITE[white]
def xyz_to_srgb255(xyz):
    lin = np.asarray(xyz, dtype=np.float64) @ M_XYZ2SRGB.T
    srgb = np.where(lin <= 0.0031308, 12.92 * lin,
                    1.055 * np.power(np.clip(lin, 0, None), 1 / 2.4) - 0.055)
    return tuple(int(round(c)) for c in np.clip(srgb, 0, 1) * 255)
def lab_swatch(lab, white="D65"):
    xyz = lab_to_xyz(np.array(lab, dtype=np.float64), white)
    lin = xyz @ M_XYZ2SRGB.T
    in_g = bool(np.all(lin >= -1e-9) and np.all(lin <= 1 + 1e-9))
    return xyz_to_srgb255(xyz), in_g
def _swatch(dr, box, rgb, edge=EDGE, width=2):
    dr.rounded_rectangle(box, 10, fill=rgb, outline=edge, width=width)

BASE_LAB = np.array([56.0, 52.0, 34.0])  # a warm orange-red patch

def apparent_lab(lum_factor):
    """Simplified Hunt-direction demo (NOT CAM16): chroma scales
    with the adapting luminance factor; lightness lifts slightly."""
    scale = 0.42 + 0.58 * lum_factor
    return np.array([46.0 + 14.0 * lum_factor,
                     BASE_LAB[1] * scale, BASE_LAB[2] * scale])

# ==================================================================
# BEAT 1 — The Same Patch, Two Rooms
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (96, 84), "One Patch, Two Rooms — It Looks Different",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        # dim room (left)
        panel_box(dr, [70, 170, 610, 545], fill=(26, 26, 32))
        text_a(im, (340, 205), "Dim Room", f_lab, MUT, 1.0, anchor="mm")
        rgb_dim, _ = lab_swatch(apparent_lab(0.12))
        _swatch(dr, [220, 260, 460, 440], rgb_dim)
        # gray pair inside dim: low contrast (Stevens, low)
        for i, g in enumerate([118, 132]):
            dr.rectangle([250 + i * 90, 465, 320 + i * 90, 505], fill=(g, g, g), outline=EDGE)
        text_a(im, (340, 575), "Muted — Low Contrast", f_sm, MUT, 1.0, anchor="mm")
        # bright room (right)
        panel_box(dr, [670, 170, 1210, 545], fill=(196, 196, 188))
        text_a(im, (940, 205), "Bright Room", f_lab, (30, 30, 36), 1.0, anchor="mm")
        rgb_br, _ = lab_swatch(apparent_lab(1.0))
        _swatch(dr, [820, 260, 1060, 440], rgb_br)
        for i, g in enumerate([70, 185]):
            dr.rectangle([850 + i * 90, 465, 920 + i * 90, 505], fill=(g, g, g), outline=EDGE)
        text_a(im, (940, 575), "Vivid — Strong Contrast", f_sm, FG, 1.0, anchor="mm")
        text_a(im, (640, 640), "Same Patch — Same XYZ Numbers", F(FB, 24), GOLD, 1.0, anchor="mm")
        return im
    if t < A[5]:
        text_a(im, (96, 84), "Colorfulness and Contrast Rise With Light",
               f_big, FG, ease((t - A[3]) / 0.6))
        for pi, (title, col, ylab) in enumerate([
                ("Hunt Effect — Colorfulness", GOLD, "Colorfulness"),
                ("Stevens Effect — Contrast", CYAN, "Perceived Contrast")]):
            x0 = 90 + pi * 600
            panel_box(dr, [x0, 180, x0 + 520, 560])
            text_a(im, (x0 + 260, 215), title, F(FB, 22), col, 1.0, anchor="mm")
            ox, oy, sx, sy = x0 + 70, 500, 380, 230
            dr.line([ox, oy, ox + sx, oy], fill=MUT, width=2)
            dr.line([ox, oy, ox, oy - sy], fill=MUT, width=2)
            text_a(im, (ox + sx / 2, oy + 32), "Light Level (Log)", f_sm, MUT, 1.0, anchor="mm")
            xs = np.linspace(0, 1, 60)
            ys = xs ** 0.55 if pi == 0 else xs ** 0.7
            pts = [(ox + sx * float(x), oy - sy * float(y)) for x, y in zip(xs, ys)]
            u = clamp((t - A[3 + pi]) / 2.2) if t >= A[3 + pi] else (0.35 if pi == 0 else 0.0)
            if pi == 0:
                u = clamp((t - A[3]) / 2.2)
            k = max(2, int(len(pts) * ease(max(u, 0.05))))
            dr.line(pts[:k], fill=col, width=5)
        text_a(im, (640, 625), "Simplified Demonstration — the Direction CAM16 Models",
               f_sm, MUT, 1.0, anchor="mm")
        return im
    text_a(im, (96, 84), "The Background Pushes Lightness Too",
           f_big, FG, ease((t - A[5]) / 0.6))
    ident = (150, 150, 148)
    panel_box(dr, [90, 180, 590, 540], fill=(28, 28, 34))
    text_a(im, (340, 215), "Dark Background", f_lab, FG, 1.0, anchor="mm")
    _swatch(dr, [220, 280, 460, 460], ident)
    text_a(im, (340, 500), "Looks Lighter", f_sm, MUT, 1.0, anchor="mm")
    panel_box(dr, [690, 180, 1190, 540], fill=(205, 205, 198))
    text_a(im, (940, 215), "Bright Background", f_lab, (30, 30, 36), 1.0, anchor="mm")
    _swatch(dr, [820, 280, 1060, 460], ident)
    text_a(im, (940, 500), "Looks Darker", f_sm, (60, 60, 66), 1.0, anchor="mm")
    text_a(im, (640, 580), "Identical Patch — Identical RGB", F(FB, 22), GOLD, 1.0, anchor="mm")
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 640, "XYZ Has No Input for the Room", ease((t - A[6]) / 0.6))
    return im

# ==================================================================
# BEAT 2 — The Model Takes the Room
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (96, 84), "CAM16 Takes the Room as Input",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        rgb, _ = lab_swatch(BASE_LAB)
        _swatch(dr, [90, 250, 330, 490], rgb)
        text_a(im, (210, 525), "The Color (XYZ)", f_lab, FG, 1.0, anchor="mm")
        dr.line([345, 370, 415, 370], fill=GOLD, width=4)
        panel_box(dr, [430, 250, 650, 490], fill=PANEL)
        text_a(im, (540, 345), "CAM16", F(FB, 40), GOLD, 1.0, anchor="mm")
        text_a(im, (540, 400), "Appearance Model", f_sm, MUT, 1.0, anchor="mm")
        chips = [
            (A[1], (700, 165, 1210, 250), "Adopted White", "The Light Treated as White"),
            (A[1] + 1.2, (700, 270, 1210, 355), "Adapting Luminance", "How Bright That Light Is"),
            (A[2], (700, 375, 1210, 460), "Background", "What Sits Behind the Color"),
            (A[2] + 1.2, (700, 480, 1210, 565), "Surround", "Average / Dim / Dark"),
        ]
        for w0, box, ti, su in chips:
            if t >= w0:
                _chip(im, dr, box, ti, su, ease((t - w0) / 0.6))
        return im
    # correlates diagram
    text_a(im, (96, 84), "How It Looks, in Correlates",
           f_big, FG, ease((t - A[3]) / 0.6))
    rgb, _ = lab_swatch(BASE_LAB)
    _swatch(dr, [540, 290, 740, 470], rgb)
    text_a(im, (640, 505), "One Color, Described as It Looks", f_sm, MUT, 1.0, anchor="mm")
    trio = [((90, 170, 430, 255), "J — Lightness", "Relative to the White"),
            ((850, 170, 1190, 255), "C — Chroma", "Relative Colorfulness"),
            ((90, 285, 430, 370), "h — Hue Angle", "Where the Hue Sits")]
    abs_ = [((850, 285, 1190, 370), "Q — Brightness", "Absolute"),
            ((90, 500, 430, 585), "M — Colorfulness", "Absolute"),
            ((850, 500, 1190, 585), "s — Saturation", "Plus H — Hue Composition")]
    for box, ti, su in trio:
        _chip(im, dr, box, ti, su, ease((t - A[4]) / 0.6) if t >= A[4] else 0.0)
    for box, ti, su in abs_:
        _chip(im, dr, box, ti, su, ease((t - A[5]) / 0.6) if t >= A[5] else 0.0, title_col=CYAN)
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 640, "Relative: J and C — Absolute: Q and M", ease((t - A[6]) / 0.6))
    return im

# ==================================================================
# BEAT 3 — One Space, No Breakdowns
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[1]:
        text_a(im, (96, 84), "A Repair, Published in 2017",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        panel_box(dr, [290, 180, 990, 480])
        text_a(im, (640, 275), "CAM16", F(FB, 84), GOLD, ease((t - 0.4) / 0.7), anchor="mm")
        text_a(im, (640, 350), "Changjun Li and Nine Co-Authors", f_lab, FG, ease((t - 0.8) / 0.7), anchor="mm")
        text_a(im, (640, 405), "Color Research and Application, 2017", f_sm, MUT, ease((t - 1.1) / 0.7), anchor="mm")
        return im
    if t < A[4]:
        text_a(im, (96, 84), "Two Spaces — Then One",
               f_big, FG, ease((t - A[1]) / 0.6))
        # CIECAM02 left
        panel_box(dr, [70, 180, 610, 500])
        text_a(im, (340, 215), "CIECAM02", F(FB, 30), RED, 1.0, anchor="mm")
        panel_box(dr, [110, 255, 330, 340], fill=(30, 30, 38))
        text_a(im, (220, 285), "Space A", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (220, 315), "Color", f_sm, MUT, 1.0, anchor="mm")
        panel_box(dr, [350, 255, 570, 340], fill=(30, 30, 38))
        text_a(im, (460, 285), "Space B", f_lab, FG, 1.0, anchor="mm")
        text_a(im, (460, 315), "Lightness", f_sm, MUT, 1.0, anchor="mm")
        text_a(im, (340, 385), "Saturated Blues Could Break:", f_sm, FG, 1.0, anchor="mm")
        text_a(im, (340, 420), "Implausible — Even Negative", F(FB, 22), RED, 1.0, anchor="mm")
        rgb_blue, _ = lab_swatch(np.array([42.0, 18.0, -62.0]))
        _swatch(dr, [290, 440, 390, 485], rgb_blue)
        if t >= A[2]:
            panel_box(dr, [670, 180, 1210, 500])
            text_a(im, (940, 215), "CAM16", F(FB, 30), GOLD, ease((t - A[2]) / 0.6), anchor="mm")
            panel_box(dr, [760, 255, 1120, 340], fill=(30, 30, 38))
            text_a(im, (940, 285), "One Space", f_lab, GOLD, ease((t - A[2]) / 0.6), anchor="mm")
            text_a(im, (940, 315), "Both Adaptations", f_sm, MUT, ease((t - A[2]) / 0.6), anchor="mm")
            text_a(im, (940, 385), "Simpler — No Breakdowns", f_sm, FG, ease((t - A[2] - 0.4) / 0.6), anchor="mm")
            _swatch(dr, [890, 440, 990, 485], rgb_blue)
        if t >= A[3]:
            _paste_band(im, ease((t - A[3]) / 0.6))
            _band_fit(im, 640, "Predicts Appearance as Well as or Better Than CIECAM02", ease((t - A[3]) / 0.6))
        return im
    text_a(im, (96, 84), "Three Tools in One Package",
           f_big, FG, ease((t - A[4]) / 0.6))
    tools = [((70, 200, 430, 330), "CAM16", "The Appearance Model"),
             ((460, 200, 820, 330), "CAT16", "Adaptation — Replaces CAT02"),
             ((850, 200, 1210, 330), "CAM16-UCS", "Uniform Space for Differences")]
    for i, (box, ti, su) in enumerate(tools):
        _chip(im, dr, box, ti, su, ease((t - A[4] - i * 0.5) / 0.6))
    if t >= A[5]:
        panel_box(dr, [190, 420, 1090, 530])
        text_a(im, (640, 460), "CAT16 Moves Colors Between Whites", f_lab, GOLD, ease((t - A[5]) / 0.6), anchor="mm")
        text_a(im, (640, 500), "The Part Modern Color Management Uses", f_sm, MUT, ease((t - A[5]) / 0.6), anchor="mm")
    return im

# ==================================================================
# BEAT 4 — Adopted, and in Your Phone
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[1]:
        text_a(im, (96, 84), "Adopted by the CIE",
               f_big, FG, ease((t - HDR_CLEAR) / 0.8))
        panel_box(dr, [240, 190, 1040, 490])
        text_a(im, (640, 285), "CIECAM16", F(FB, 76), GOLD, 1.0, anchor="mm")
        text_a(im, (640, 360), "CIE 248:2022", F(FB, 36), CYAN, 1.0, anchor="mm")
        text_a(im, (640, 420), "The Current CIE Appearance Model", f_lab, FG, 1.0, anchor="mm")
        return im
    if t < A[4]:
        text_a(im, (96, 84), "In Your Phone: HCT and Material You",
               f_big, FG, ease((t - A[1]) / 0.6))
        # phone outline
        dr.rounded_rectangle([110, 165, 390, 585], 28, outline=EDGE, width=3, fill=PANEL)
        rgb, _ = lab_swatch(BASE_LAB)
        _swatch(dr, [160, 220, 340, 360], rgb)
        text_a(im, (250, 395), "Wallpaper Color", f_sm, FG, 1.0, anchor="mm")
        # palette generated by hue rotation in Lab (computed)
        for i in range(5):
            ang = math.radians(i * 52)
            lab = np.array([58.0, 44 * math.cos(ang + 0.6), 44 * math.sin(ang + 0.6)])
            c, _ = lab_swatch(lab)
            x = 160 + (i % 3) * 75
            y = 440 + (i // 3) * 70
            _swatch(dr, [x, y, x + 60, y + 55], c)
        text_a(im, (250, 150), "", f_sm, FG, 1.0, anchor="mm")
        chips = [((470, 190, 1210, 280), "Hue — From CAM16", "The H in HCT"),
                 ((470, 300, 1210, 390), "Chroma — From CAM16", "The C in HCT"),
                 ((470, 410, 1210, 500), "Tone — From CIELAB L*", "The T in HCT")]
        starts = [A[2], A[2] + 0.7, A[3]]
        for (box, ti, su), w0 in zip(chips, starts):
            if t >= w0:
                _chip(im, dr, box, ti, su, ease((t - w0) / 0.6))
        return im
    text_a(im, (96, 84), "The Opposite Bet to IPT",
           f_big, FG, ease((t - A[4]) / 0.6))
    panel_box(dr, [80, 190, 600, 420])
    text_a(im, (340, 240), "IPT", F(FB, 34), CYAN, 1.0, anchor="mm")
    text_a(im, (340, 300), "Adaptation Handled Beforehand", f_lab, FG, 1.0, anchor="mm")
    text_a(im, (340, 350), "No Viewing Conditions Inside", f_sm, MUT, 1.0, anchor="mm")
    panel_box(dr, [680, 190, 1200, 420])
    text_a(im, (940, 240), "CAM16", F(FB, 34), GOLD, 1.0, anchor="mm")
    text_a(im, (940, 300), "The Room Is Part of the Color", f_lab, FG, 1.0, anchor="mm")
    text_a(im, (940, 350), "Viewing Conditions Are Inputs", f_sm, MUT, 1.0, anchor="mm")
    if t >= A[5]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 640, "Next: Adobe RGB — Back to Working Spaces", ease((t - A[5]) / 0.6))
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
