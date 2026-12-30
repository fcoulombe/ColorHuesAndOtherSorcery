"""Animated clips for What is OpenColorIO? (1280x720) — Color in Software section.

Rendered at FULL segment length (no looping in the build), 30 fps,
timed from the ASR sentence anchors in timings.json. Cinematic-first
per the owner's Dec 14, 2026 ruling: an animated photographic glow
field (dark suite register, drifting color light, no people, no
readable text) carries every beat; programmatic overlays carry the
information; pipeline / config / gamut / curve diagrams are
genuinely diagrammatic and stay drawn. Designation chips land on
their spoken words (timings.json word onsets).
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
GREEN = (110, 220, 130); BLUE = (110, 150, 255); ORANGE = (255, 128, 0)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u): return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92
import sys
sys.path.insert(0, HERE)
import panels as _panels
TAIL_PAD = _panels.TAIL_PAD
_SEG_DUR_CACHE = {}
def seg_dur(idx):
    if idx in _SEG_DUR_CACHE: return _SEG_DUR_CACHE[idx]
    p = os.path.join(HERE, "audio-umbrella", f"beat{idx}.mp3")
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", p], capture_output=True, text=True)
    d = float(json.loads(out.stdout)["format"]["duration"]) / ATEMPO + TAIL_PAD.get(idx, 0.0)
    _SEG_DUR_CACHE[idx] = d
    return d
_ANCH = {}
def anchors(idx):
    if idx not in _ANCH:
        tj = json.load(open(os.path.join(HERE, "timings.json")))
        _ANCH[idx] = [s["start"] for s in tj["beats"][idx - 1]["sentences"]]
    return _ANCH[idx]
_TJ = None
def word_start(idx, s, w):
    global _TJ
    if _TJ is None: _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]
def render(idx, fn):
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
                           "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-threads", "2", "-pix_fmt", "yuv420p",
                           "-r", "30", out], stdin=subprocess.PIPE)
    cache = {}
    for k in range(n):
        kk = (k // 3) * 3
        if kk not in cache:
            cache = {kk: fn(kk / FPS).convert("RGB")}
        ff.stdin.write(cache[kk].tobytes())
        if k % 900 == 0: print(f"  beat{idx} frame {k}/{n}", flush=True)
    ff.stdin.close(); ff.wait()
    print("animated clip", out, f"({n} frames, {n / FPS:.2f}s)")

_scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
def text_a(im, xy, text, font, fill, alpha=1.0, anchor=None):
    if alpha <= 0: return
    if alpha >= 0.999 and anchor is None:
        ImageDraw.Draw(im).text(xy, text, font=font, fill=fill); return
    bb = _scratch.textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0] + 4, bb[3] - bb[1] + 4
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-bb[0] + 2, -bb[1] + 2), text, font=font, fill=fill + (255,))
    tmp.putalpha(tmp.split()[3].point(lambda v: int(v * alpha)))
    x, y = xy
    if anchor == "mm": x, y = x - w / 2 + 2, y - h / 2 + 2
    elif anchor == "rm": x, y = x - w + 2, y - h / 2 + 2
    elif anchor == "lm": x, y = x + 2, y - h / 2 + 2
    im.alpha_composite(tmp, (int(x) - 2, int(y) - 2))
def tw(font, text): return _scratch.textlength(text, font=font)
def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)
def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da), p1[1] + head * math.sin(ang + da))], fill=fill, width=width)
def chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    if alpha <= 0: return
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    if sub:
        text_a(im, (cx, box[1] + 34), title, F(FB, 30), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, F(FR, 19), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, F(FB, 32), title_col, alpha, anchor="mm")
def band_fit(im, y, s, alpha, size=26, max_w=1170):
    sz = size
    while sz > 17 and tw(F(FB, sz), s) > max_w: sz -= 1
    text_a(im, (W / 2, y), s, F(FB, sz), FG, alpha, anchor="mm")

# ---- animated cinematic glow field (dark suite register) ----
_SW, _SH = 320, 180
_yy, _xx = np.mgrid[0:_SH, 0:_SW].astype(np.float32)
_xx /= _SW; _yy /= _SH
def glow_bg(t, cols, drift=1.0):
    """cols: list of 3 RGB tuples (0..1 floats). Drifting radial light
    fields over a near-black base, with a slow spectral sweep along
    the bottom — photographic light motion, no geometry."""
    img = np.zeros((_SH, _SW, 3), dtype=np.float32) + 0.045
    for i, c in enumerate(cols):
        cx = 0.5 + 0.34 * math.sin(t * 0.11 * drift + i * 2.1)
        cy = 0.46 + 0.26 * math.cos(t * 0.09 * drift + i * 1.7)
        d2 = ((_xx - cx) ** 2 + ((_yy - cy) * 1.6) ** 2)
        g = np.exp(-d2 * (3.2 + 0.7 * math.sin(t * 0.05 + i)))
        for ch in range(3):
            img[..., ch] += g * c[ch] * 0.5
    # slow spectral sweep: a soft rainbow band breathing at the base
    ph = (np.linspace(0, 1, _SW, dtype=np.float32) + t * 0.008) % 1.0
    band = np.exp(-((_yy - 0.86) ** 2) * 60.0) * 0.10
    for ch, off in enumerate((0.0, 0.33, 0.67)):
        img[..., ch] += band * (0.5 + 0.5 * np.sin(2 * math.pi * (ph + off)))
    # vignette
    vx = 1.0 - 0.35 * ((_xx - 0.5) ** 2 + (_yy - 0.5) ** 2) * 2.0
    img *= vx[..., None]
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8), "RGB")
    return im.resize((W, H), Image.BILINEAR).convert("RGBA")

def top_title(im, s, alpha, y=84):
    text_a(im, (110, y), s, F(FB, 32), FG, alpha)

# ==================================================================
# EP64 — What is OpenColorIO?
# ==================================================================
def _patch(dr, x, y, w, h, hue_shift, alpha=1.0):
    """A small 'frame' whose sky hue is shifted by hue_shift degrees —
    the same picture, interpreted differently."""
    steps = 24
    for i in range(steps):
        u = i / (steps - 1)
        base = mix((64, 110, 190), (170, 205, 235), u)
        if hue_shift > 0:
            c = mix(base, (235, 170, 90), min(1.0, hue_shift / 60.0))
        elif hue_shift < 0:
            c = mix(base, (120, 90, 200), min(1.0, -hue_shift / 60.0))
        else:
            c = base
        dr.rectangle([x, y + h - (i + 1) * h / steps, x + w, y + h - i * h / steps], fill=c + (255,))
    dr.rectangle([x, y, x + w, y + h], outline=EDGE + (255,), width=2)

def beat1(t):
    A = anchors(1)
    im = glow_bg(t, [(0.25, 0.45, 0.9), (0.9, 0.5, 0.2), (0.3, 0.8, 0.6)])
    dr = ImageDraw.Draw(im)
    apps = ["Renderer", "Compositor", "Paint Tool", "Grading Suite"]
    shifts = [26.0, -32.0, 44.0, -16.0]
    conv = ease((t - A[6]) / 1.2) if t >= A[6] else 0.0
    if t < A[6]:
        top_title(im, "One Frame, Four Different Answers", ease(t / 0.8))
    else:
        top_title(im, "One Shared Piece of Machinery", ease((t - A[6]) / 0.6))
    for i, name in enumerate(apps):
        x = 70 + i * 292
        panel_box(dr, (x, 250, x + 252, 470))
        _patch(dr, x + 26, 300, 200, 110, shifts[i] * (1.0 - conv))
        text_a(im, (x + 126, 272), name, F(FB, 22), FG, 1.0, anchor="mm")
        if i < 3:
            arrow(dr, (x + 256, 360), (x + 288, 360), fill=GOLD, width=4, head=12)
    if t >= A[5] and t < A[6]:
        band_fit(im, 620, "Every studio patched the gaps with its own glue", ease((t - A[5]) / 0.6))
    if t >= word_start(1, 8, 3):
        chip(im, dr, (440, 520, 840, 608), "OpenColorIO", "One library every application can embed", ease((t - word_start(1, 8, 3)) / 0.5))
    return im

def beat2(t):
    A = anchors(2)
    im = glow_bg(t, [(0.2, 0.6, 0.9), (0.85, 0.65, 0.25), (0.5, 0.35, 0.85)])
    dr = ImageDraw.Draw(im)
    top_title(im, "One Config to Carry the Answers", ease(t / 0.8))
    panel_box(dr, (340, 170, 940, 640))
    text_a(im, (640, 205), "config.ocio", F(FB, 30), GOLD, 1.0, anchor="mm")
    dr.line([380, 238, 900, 238], fill=EDGE, width=2)
    rows = [(2, "Color Spaces", "Camera · Working · Display"),
            (3, "Roles", "scene_linear · color_picking · data"),
            (4, "Displays and Views", "Film-style · Log · Raw"),
            (5, "Looks", "Named creative transforms"),
            (6, "File Rules", "A file's space, from its name")]
    for j, (sidx, name, sub) in enumerate(rows):
        if t >= A[sidx]:
            y = 268 + j * 72
            a = ease((t - A[sidx]) / 0.6)
            text_a(im, (390, y), name, F(FB, 24), FG, a)
            text_a(im, (890, y), sub, F(FR, 20), MUT, a, anchor="rm")
    if t >= word_start(2, 7, 13):
        chip(im, dr, (960, 180, 1240, 268), "$OCIO", "One environment variable", ease((t - word_start(2, 7, 13)) / 0.5))
    if t >= A[8]:
        chip(im, dr, (60, 180, 320, 268), "CPU / GPU", "Transforms compiled on the spot", ease((t - A[8]) / 0.5))
    if t >= A[9]:
        band_fit(im, 682, "Change the show, change the config — not the software", ease((t - A[9]) / 0.6))
    return im

def beat3(t):
    A = anchors(3)
    im = glow_bg(t, [(0.85, 0.55, 0.2), (0.3, 0.5, 0.95), (0.75, 0.35, 0.6)])
    dr = ImageDraw.Draw(im)
    top_title(im, "Born at a Studio, Given to the Industry", ease(t / 0.8))
    y = 500
    dr.line([120, y, 1160, y], fill=EDGE, width=4)
    nodes = [(0, 200, "2003", "Sony Pictures Imageworks"),
             (1, 640, "2011", "Version 1.0 — released openly"),
             (3, 1080, "2019", "Academy Software Foundation")]
    for sidx, x, yr, sub in nodes:
        if t >= A[sidx]:
            a = ease((t - A[sidx]) / 0.6)
            dr.ellipse([x - 13, y - 13, x + 13, y + 13], fill=mix(BG, GOLD, a) + (255,))
            text_a(im, (x, y - 52), yr, F(FB, 34), FG, a, anchor="mm")
            text_a(im, (x, y + 48), sub, F(FR, 20), MUT, a, anchor="mm")
    if t >= A[1]:
        films = ["Spider-Man 2", "Surf's Up", "Cloudy with a Chance of Meatballs", "Alice in Wonderland"]
        for i, f in enumerate(films):
            a = ease((t - A[1] - i * 0.35) / 0.5)
            chip(im, dr, (70 + i * 300, 250, 340 + i * 300, 322), f, "", a, title_col=FG)
    if t >= A[2]:
        apps = ["Nuke", "Maya", "Blender", "Unreal Engine"]
        for i, f in enumerate(apps):
            a = ease((t - A[2] - i * 0.3) / 0.5)
            chip(im, dr, (70 + i * 300, 350, 340 + i * 300, 422), f, "", a, title_col=CYAN)
        band_fit(im, 160, "Academy Award for Scientific and Technical Achievement", ease((t - A[2]) / 0.6))
    return im

def beat4(t):
    A = anchors(4)
    im = glow_bg(t, [(0.3, 0.75, 0.85), (0.9, 0.55, 0.25), (0.45, 0.4, 0.9)])
    dr = ImageDraw.Draw(im)
    top_title(im, "Version Two, and the Cargo", ease(t / 0.8))
    if t < A[2]:
        panel_box(dr, (120, 220, 600, 470))
        text_a(im, (360, 258), "Mathematical Transform", F(FB, 24), FG, 1.0, anchor="mm")
        pts = [(160 + i * 10, 430 - 190 * (1 / (1 + math.exp(-(i - 20) / 6.0)))) for i in range(41)]
        dr.line(pts, fill=CYAN, width=4)
        panel_box(dr, (680, 220, 1160, 470))
        text_a(im, (920, 258), "Lookup Table", F(FB, 24), FG, 1.0, anchor="mm")
        for gx in range(5):
            for gy in range(4):
                dr.rectangle([730 + gx * 78, 300 + gy * 38, 792 + gx * 78, 330 + gy * 38], outline=EDGE, width=2)
        if t >= word_start(4, 1, 4):
            chip(im, dr, (470, 520, 810, 592), "LUT", "Any format a studio already owns", ease((t - word_start(4, 1, 4)) / 0.5))
        if t >= A[0]:
            band_fit(im, 160, "Faster on the GPU · Displays and Views Declared", ease((t - A[0]) / 0.6))
    else:
        a = ease((t - A[2]) / 0.6)
        chip(im, dr, (140, 240, 600, 380), "ACES CG Config", "Compact — for computer graphics", a)
        chip(im, dr, (680, 240, 1140, 380), "ACES Studio Config", "Fuller — knows the cinema cameras", a)
        band_fit(im, 160, "Finished Configs, Built into the Library", a)
    if t >= A[5]:
        a = ease((t - A[5]) / 0.6)
        dr.line([240, 560, 900, 560], fill=GOLD, width=5)
        arrow(dr, (900, 560), (960, 560), fill=GOLD, width=5, head=14)
        text_a(im, (560, 520), "OpenColorIO is the plumbing", F(FB, 24), FG, a, anchor="mm")
    if t >= word_start(4, 6, 10):
        chip(im, dr, (980, 500, 1240, 600), "ACES", "The cargo — next episode", ease((t - word_start(4, 6, 10)) / 0.5))
    return im


if __name__ == "__main__":
    for i in (1, 2, 3, 4):
        render(i, globals()[f"beat{i}"])
    print("CLIPS DONE")
