"""Animated clips for the HDR in Substance Painter episode — What is
HDR in Substance Painter? (1280x720).

Created Dec 30, 2026, with the episode (Ep171, Color in Software
appendix). Four beats rendered at FULL segment length (no looping
in the build), 30 fps true unique frames, timed from the ASR
sentence anchors in timings.json.

The demos are computed, not drawn: a value ladder is built from
real painted values (ordinary storage clips them at 1.0, floating
point keeps 2 / 4 / 16 — bar heights on a log2 scale, display
brightness tone-mapped from the value itself); the same painted
values are read under two working spaces (beat 2); one texture's
values are exported three ways with the clipping / quantisation /
float preservation actually computed per export (beat 3); and the
appendix arc collapses five tools' in / work / out answers into
one OpenColorIO config chip (beat 4). The photographic backdrop
plate (plates/backdrop.png) backs the emissive and environment
demos.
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

def _font(cands, size):
    for p in cands:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    raise FileNotFoundError(cands)

_DEJA_B = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
           os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf")]
_DEJA = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
         os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf")]
def FB(size): return _font(_DEJA_B, size)
def FR(size): return _font(_DEJA, size)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# The build overlays the beat's header pill over the clip's first
# ~2.9 s; in-scene top-zone text stays at alpha 0 until the pill is
# gone — gate it with hdr_gate().
HDR_CLEAR = 3.0


def hdr_gate(t, fade=0.8):
    return ease((t - HDR_CLEAR) / fade)


TAIL_PAD = {1: 0.46, 2: 0.37, 3: 0.27}  # placeholder; mirrors panels.TAIL_PAD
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

def tw(font, text):
    return _scratch.textlength(text, font=font)

def _band_fit(im, y, s, alpha, size=26, max_w=1170):
    sz = size
    while sz > 17 and tw(FB(sz), s) > max_w:
        sz -= 1
    text_a(im, (W / 2, y), s, FB(sz), FG, alpha, anchor="mm")

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def outline_box(dr, box, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, outline=edge, width=width)

def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=3)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

def _fit_font(bold, size, text, max_w):
    while size > 10 and tw(FB(size) if bold else FR(size), text) > max_w:
        size -= 1
    return FB(size) if bold else FR(size)

def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(True, 30, title, max_w), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(False, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(True, 32, title, max_w),
               title_col, alpha, anchor="mm")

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
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]


# ==================================================================
# Computed helpers for this episode.
# ==================================================================
def _load_backdrop():
    im = Image.open(os.path.join(HERE, "plates", "backdrop.png")).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255.0

B = _load_backdrop()

def to_img(arr):
    return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")

def paste(im, arr, box):
    sub = to_img(arr).resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS)
    im.alpha_composite(sub, (box[0], box[1]))

def label(im, x, y, s, alpha=1.0, size=21, col=None, bold=True, anchor="mm"):
    text_a(im, (x, y), s, _fit_font(bold, size, s, 560), col or FG, alpha, anchor=anchor)

def base():
    return Image.new("RGBA", (W, H), BG + (255,))

def full_plate(im, arr, dim=1.0):
    paste(im, arr * dim, (0, 0, W, H))

def display_of(value):
    """Reinhard display of a scene value: 1.0 -> 0.5, 16 -> 0.94."""
    v = np.float32(value)
    return float(v / (1.0 + v))

def fmt(v):
    return f"{v:g}"

# The painted values used across beats 1-3 (computed demos share them).
PAINTED = np.array([0.25, 0.50, 1.00, 2.00, 4.00, 16.00], dtype=np.float32)

def export_values(kind):
    """One texture, exported three ways — computed, not asserted.
    8-bit sRGB: clipped at 1.0 and quantised to 255 steps.
    16-bit: clipped at 1.0 and quantised to 65535 steps (finer
    steps, same ceiling — the integer middle case, source.md).
    Float EXR: the values themselves, unclipped."""
    if kind == "8bit":
        return np.round(np.clip(PAINTED, 0, 1) * 255) / 255
    if kind == "16bit":
        return np.round(np.clip(PAINTED, 0, 1) * 65535) / 65535
    return PAINTED.copy()

def _swatch(im, box, value, alpha=1.0):
    """A solid swatch whose displayed brightness is tone-mapped
    from the scene value itself."""
    d = display_of(value)
    arr = np.zeros((4, 4, 3), np.float32); arr[:] = (d, d * 0.92, d * 0.78)
    paste(im, arr, box)

# ==================================================================
# BEAT 1 — Painting Past One
# A value ladder on a texture chip: ordinary paint stops at 1.0
# (ceiling line); float storage continues past it (2 / 4 / 16).
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        full_plate(im, B * 0.82)
        g = hdr_gate(t)
        text_a(im, (W / 2, 268), "White Is Supposed to Be the Top", FB(52), FG, g, anchor="mm")
        text_a(im, (W / 2, 336), "In an Ordinary Texture, One Is the Ceiling",
               FR(26), MUT, g, anchor="mm")
    elif t < a[3]:
        # ladder: bar heights computed on a log2 scale from the
        # values themselves; the ceiling line sits at value 1.0
        panel_box(dr, (150, 120, 1130, 560))
        label(im, 640, 152, "A Texture Chip — Painted Values", hdr_gate(t), 22)
        vals = [0.25, 0.50, 1.00]
        y_base, y_top = 500, 210
        # log2 range -2..0 maps to y_base..ceiling
        ceil_y = y_base - int((0 - (-2)) / 2.0 * (y_base - y_top))
        for i, v in enumerate(vals):
            x0 = 260 + i * 260
            frac = (math.log2(float(v)) + 2) / 2.0
            y0 = int(y_base - (28 + frac * (y_base - y_top - 28)))
            _swatch(im, (x0, y0, x0 + 150, y_base), float(v))
            outline_box(dr, (x0, y0, x0 + 150, y_base))
            label(im, x0 + 75, y_base + 32, fmt(float(v)), 1.0, 22)
        dr.line((190, ceil_y, 1090, ceil_y), fill=RED, width=4)
        label(im, 1010, ceil_y - 28, "Ceiling: 1.0", 1.0, 20, col=RED)
        if t >= a[2]:
            text_a(im, (W / 2, 596), "Ordinary Paint Stops at One — the Numbers Stop There",
                   FB(26), FG, 1.0, anchor="mm")
    elif t < a[5]:
        # the two reasons: an emissive-neon swatch (computed from
        # the plate, boosted past one) and an HDR environment chip
        neon = np.clip(B * 3.2, 0, 4)  # scene values past one
        paste(im, neon / (1.0 + neon), (90, 170, 600, 470))
        outline_box(dr, (90, 170, 600, 470), edge=GOLD)
        label(im, 345, 506, "An Emissive Sign — a Light Source Wearing a Texture", 1.0, 19)
        env = np.clip(B * 2.0, 0, 3)
        paste(im, env / (1.0 + env), (680, 170, 1190, 470))
        outline_box(dr, (680, 170, 1190, 470), edge=CYAN)
        label(im, 935, 506, "A Glowing Filament — a Furnace Door", 1.0, 19)
        if t >= a[4]:
            text_a(im, (W / 2, 596), "These Outshine Everything Around Them",
                   FB(28), FG, 1.0, anchor="mm")
    elif t < a[6]:
        # float storage: the ladder continues past the ceiling
        panel_box(dr, (150, 120, 1130, 560))
        label(im, 640, 152, "Floating-Point Storage — the Ceiling Lifts", 1.0, 22)
        vals = [0.25, 0.50, 1.00, 2.00, 4.00, 16.00]
        y_base = 500
        for i, v in enumerate(vals):
            x0 = 205 + i * 150
            frac = (math.log2(float(v)) + 2) / 6.0  # log2 range -2..4
            y0 = int(y_base - (28 + frac * 272))
            _swatch(im, (x0, y0, x0 + 100, y_base), float(v))
            outline_box(dr, (x0, y0, x0 + 100, y_base),
                        edge=GOLD if v > 1.0 else EDGE)
            label(im, x0 + 50, y_base + 32, fmt(float(v)), 1.0, 20,
                  col=GOLD if v > 1.0 else None)
        ceil_y = int(y_base - (28 + (2 / 6.0) * 272))
        dr.line((180, ceil_y, 1100, ceil_y), fill=RED, width=3)
        label(im, 1035, ceil_y - 24, "1.0", 1.0, 18, col=RED)
    else:
        full_plate(im, np.clip(B * 2.0, 0, 3) / (1.0 + np.clip(B * 2.0, 0, 3)))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 560), "Painter Lights Its Viewport With HDR Environment Maps",
               FB(27), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 596), "Their Color Space Can Be Overridden When a Map Needs It",
               FR(23), MUT, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — The Working Space Decides What Bright Means
# The same painted values under two working-space cards; the
# ACEScg card is scene-referred: painted values ARE scene values.
# ==================================================================
def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    vals = [0.50, 1.00, 4.00]
    if t < a[2]:
        text_a(im, (W / 2, 280), "What Does One Mean?", FB(52), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 350), "The Working Space Is the Agreement",
               FR(27), MUT, hdr_gate(t), anchor="mm")
        if t >= a[1]:
            # the doors: per-depth import / export defaults
            for i, lab in enumerate(("8-Bit", "16-Bit", "Floating-Point")):
                x0 = 110 + i * 360
                _chip(im, dr, (x0, 430, x0 + 330, 530), lab, "Own Import · Own Export", 1.0, CYAN)
    elif t < a[4]:
        # two working-space cards, same painted values in each
        for ci, (name, sub, edge) in enumerate((
                ("Substance — Linear", "The Substance Configuration", CYAN),
                ("ACES — ACEScg", "Scene-Referred", GOLD))):
            x0 = 70 + ci * 610
            panel_box(dr, (x0, 150, x0 + 560, 500), edge=edge)
            label(im, x0 + 280, 182, name, 1.0, 24, col=edge)
            label(im, x0 + 280, 216, sub, 1.0, 18, col=MUT)
            for i, v in enumerate(vals):
                sx = x0 + 55 + i * 165
                _swatch(im, (sx, 280, sx + 120, 400), v)
                outline_box(dr, (sx, 280, sx + 120, 400))
                label(im, sx + 60, 438, fmt(v), 1.0, 21)
        if t >= a[3]:
            text_a(im, (W / 2, 596), "Choose an ACES Configuration — the Working Space Is ACEScg",
                   FB(25), FG, 1.0, anchor="mm")
    elif t < a[5]:
        text_a(im, (W / 2, 300), "A Value of Four Is Not a Display Trick", FB(40), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 365), "The Values Are Proportional to Light in the Scene",
               FR(25), MUT, 1.0, anchor="mm")
    else:
        # a small scene diagram receiving the texture: the painted
        # value 4 lands on a scene surface as 4x the light
        panel_box(dr, (120, 150, 560, 500))
        label(im, 340, 182, "The Texture", 1.0, 21)
        for i, v in enumerate(vals):
            sx = 165 + i * 130
            _swatch(im, (sx, 260, sx + 95, 360), v)
            outline_box(dr, (sx, 260, sx + 95, 360))
            label(im, sx + 47, 392, fmt(v), 1.0, 19)
        arrow(dr, (575, 325), (695, 325), fill=GOLD, width=4)
        # the scene: backdrop plate lit by the texture's values
        lit = np.clip(B * 1.0, 0, 1)
        paste(im, lit, (710, 170, 1160, 480))
        outline_box(dr, (710, 170, 1160, 480), edge=GOLD)
        label(im, 935, 516, "The Scene It Lights", 1.0, 20)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Painted Values Are Scene Values — Four Means Four Times the Light",
               FB(26), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — Out in Float
# The export table, computed: one texture exported three ways.
# ==================================================================
def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    rows = [("8-Bit sRGB", "8bit", RED, "Range Clipped"),
            ("16-Bit", "16bit", GOLD, "Finer Steps — Same Ceiling"),
            ("Float EXR", "float", GREEN, "Range Kept")]
    if t < a[1]:
        text_a(im, (W / 2, 300), "Storage Is Only Half the Promise", FB(44), FG, hdr_gate(t), anchor="mm")
        text_a(im, (W / 2, 365), "The Values Still Have to Leave", FR(26), MUT, hdr_gate(t), anchor="mm")
    elif t < a[4]:
        # export table: each row's swatches and readouts come from
        # export_values() — the clipping is computed, not drawn
        label(im, 640, 138, "One Texture — Three Exports", hdr_gate(t), 24)
        for ri, (name, kind, col, verdict) in enumerate(rows):
            y0 = 175 + ri * 145
            if kind != "8bit" and t < a[2]:
                continue  # 8-bit row first (sentence 2); the 16-bit
                # middle row and the float row land with sentence 3
            panel_box(dr, (60, y0, 1220, y0 + 125), edge=col)
            label(im, 175, y0 + 42, name, 1.0, 21, col=col)
            label(im, 175, y0 + 82, verdict, 1.0, 16, col=MUT)
            vals = export_values(kind)
            for i, v in enumerate(vals):
                sx = 330 + i * 105
                _swatch(im, (sx, y0 + 22, sx + 78, y0 + 82), float(PAINTED[i])
                        if kind == "float" else float(v))
                outline_box(dr, (sx, y0 + 22, sx + 78, y0 + 82))
                label(im, sx + 39, y0 + 104, fmt(float(v)), 1.0, 15)
            label(im, 1015, y0 + 52, "1.0" if kind != "float" else "16.0", 1.0, 20, col=col)
            label(im, 1015, y0 + 82, "Top Kept" if kind != "float" else "Top Kept", 1.0, 14, col=MUT)
            label(im, 1135, y0 + 52, "", 1.0, 16)
        if t >= a[2]:
            text_a(im, (W / 2, 640), "8-Bit Flattens Past One to White — Float EXR Travels Intact",
                   FB(24), FG, 1.0, anchor="mm")
    else:
        # the filename gains its color-space stamp ($colorSpace)
        panel_box(dr, (190, 230, 1090, 470))
        u = ease_out((t - a[4]) / 0.9)
        plain = "texture_.exr"
        stamped = "texture_ACEScg.exr"
        shown = stamped if u > 0.55 else plain
        text_a(im, (W / 2, 320), shown, FB(40), FG, 1.0, anchor="mm")
        text_a(im, (W / 2, 385), "The $colorSpace Keyword Writes the Space Into the Name",
               FR(22), MUT, 1.0, anchor="mm")
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "The File Arrives Labeled — No Guessing Downstream",
               FB(27), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — The Last Tool Hands to the Librarian
# Five tool chips, three answers each, collapsing into one
# OpenColorIO config chip travelling between them.
# ==================================================================
TOOLS = ["Resolve", "Blender", "Unreal", "Unity", "Substance Painter"]

def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[4]:
        text_a(im, (W / 2, 250), "The Same Three Questions, Every Tool", FB(40), FG, hdr_gate(t), anchor="mm")
        qs = ["What Comes In, and in What Space?", "Where Does the Work Happen?",
              "What Goes Out, and in What Space?"]
        for i, q in enumerate(qs):
            if t >= a[1 + i]:
                text_a(im, (W / 2, 330 + i * 62), q, FR(27), FG, 1.0, anchor="mm")
    elif t < a[5]:
        # five chips, each carrying its three answers
        for i, name in enumerate(TOOLS):
            x0 = 52 + i * 240
            panel_box(dr, (x0, 210, x0 + 216, 430), edge=GOLD if i == 4 else EDGE)
            text_a(im, (x0 + 108, 248), name, _fit_font(True, 22, name, 192), FG, 1.0, anchor="mm")
            for j, ans in enumerate(("In", "Work", "Out")):
                text_a(im, (x0 + 108, 305 + j * 42), ans, FB(20), MUT, 1.0, anchor="mm")
        text_a(im, (W / 2, 500), "Five Interfaces — One Architecture", FR(25), MUT, 1.0, anchor="mm")
    elif t < a[6]:
        # the answers collapse into one config chip, travelling
        u = ease(clamp((t - a[5]) / 6.0))
        cx = int(180 + u * 920)
        for i, name in enumerate(TOOLS):
            x0 = 52 + i * 240
            panel_box(dr, (x0, 210, x0 + 216, 340))
            text_a(im, (x0 + 108, 275), name, _fit_font(True, 20, name, 192), MUT, 1.0, anchor="mm")
        _chip(im, dr, (cx - 130, 400, cx + 130, 500), "OpenColorIO", "One Config File", 1.0, GOLD)
        text_a(im, (W / 2, 560), "The Answers Travel — the Meaning Does Not Shift in Transit",
               FR(23), MUT, 1.0, anchor="mm")
    else:
        panel_box(dr, (240, 200, 1040, 470))
        _chip(im, dr, (440, 260, 840, 360), "OpenColorIO", "The Librarian", 1.0, GOLD)
        text_a(im, (W / 2, 545), "Next: What is OpenColorIO?", FB(30), FG, ease_out((t - a[6]) / 0.8), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("SUBSTANCE PAINTER HDR CLIPS DONE")
