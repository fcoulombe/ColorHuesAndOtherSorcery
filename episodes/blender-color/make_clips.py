"""Animated clips for What is Color in Blender? (1280x720) — Color in Software section.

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
# EP67 — What is Color in Blender?
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = glow_bg(t, [(0.95, 0.55, 0.25), (0.35, 0.6, 0.95), (0.5, 0.8, 0.55)])
    dr = ImageDraw.Draw(im)
    top_title(im, "The Pipeline Hiding in the Free Tool", ease(t / 0.8))
    if t >= word_start(1, 1, 6):
        chip(im, dr, (880, 120, 1230, 208), "OpenColorIO", "Ships inside Blender", ease((t - word_start(1, 1, 6)) / 0.5))
    flow = [(2, "Images In", "Named color spaces"), (3, "Scene Linear", "Rendering and compositing"), (4, "The View", "A rendering, not the scene")]
    for sidx, n, s in flow:
        i = [f[0] for f in flow].index(sidx)
        x = 70 + i * 400
        a = ease((t - A[sidx]) / 0.6) if t >= A[sidx] else 0.0
        chip(im, dr, (x, 250, x + 340, 370), n, s, a, title_col=FG)
        if i < 2:
            arrow(dr, (x + 348, 310), (x + 392, 310), fill=GOLD, width=4, head=13)
    if t >= A[5]:
        band_fit(im, 440, "Working space: linear Rec. 709 — light behaves like light", ease((t - A[5]) / 0.6))
    if t >= A[6]:
        a = ease((t - A[6]) / 0.6)
        for i, (x, lab) in enumerate([(330, "1 lamp"), (640, "1 lamp"), (950, "Both lamps")]):
            r = 34 if i < 2 else 52
            col = mix(BG, GOLD, a * (0.55 if i < 2 else 1.0))
            dr.ellipse([x - r, 540 - r, x + r, 540 + r], fill=col + (255,))
            text_a(im, (x, 640), lab, F(FR, 20), MUT, a, anchor="mm")
        text_a(im, (485, 540), "+", F(FB, 36), FG, a, anchor="mm")
        text_a(im, (795, 540), "=", F(FB, 36), FG, a, anchor="mm")
        text_a(im, (950, 470), "Values double", F(FR, 20), FG, a, anchor="mm")
    return im

def beat2(t):
    A = anchors(2)
    im = glow_bg(t, [(0.35, 0.65, 0.9), (0.9, 0.6, 0.3), (0.55, 0.85, 0.5)])
    dr = ImageDraw.Draw(im)
    top_title(im, "Textures In, Renders Out", ease(t / 0.8))
    panel_box(dr, (70, 220, 430, 420))
    text_a(im, (250, 262), "Color Texture", F(FB, 25), FG, 1.0, anchor="mm")
    text_a(im, (250, 302), "sRGB — display-encoded", F(FR, 20), MUT, 1.0, anchor="mm")
    pts = [(110 + i * 6, 388 - 52 * ((i / 46) ** 2.2)) for i in range(47)]
    dr.line(pts, fill=GOLD, width=4)
    arrow(dr, (450, 320), (540, 320), fill=GOLD, width=4, head=13)
    text_a(im, (495, 285), "Convert", F(FR, 19), GOLD, 1.0, anchor="mm")
    panel_box(dr, (560, 220, 920, 420))
    text_a(im, (740, 262), "Linear Working Space", F(FB, 25), FG, 1.0, anchor="mm")
    text_a(im, (740, 302), "Before a single ray is traced", F(FR, 20), MUT, 1.0, anchor="mm")
    pts = [(600 + i * 6, 388 - 52 * (i / 46)) for i in range(47)]
    dr.line(pts, fill=CYAN, width=4)
    panel_box(dr, (950, 220, 1230, 420))
    text_a(im, (1090, 262), "Render", F(FB, 25), FG, 1.0, anchor="mm")
    text_a(im, (1090, 302), "Floating point, scene-linear", F(FR, 19), MUT, 1.0, anchor="mm")
    if t >= word_start(2, 2, 18):
        chip(im, dr, (70, 470, 470, 558), "Non-Color Data", "Normal · roughness · masks — never converted", ease((t - word_start(2, 2, 18)) / 0.5))
    if t >= word_start(2, 3, 20):
        chip(im, dr, (500, 470, 820, 558), "OpenEXR", "The scene, stored exactly", ease((t - word_start(2, 3, 20)) / 0.5))
    if t >= A[4]:
        a = ease((t - A[4]) / 0.6)
        chip(im, dr, (850, 470, 1070, 558), "sRGB", "Most monitors", a, title_col=FG)
        chip(im, dr, (1090, 470, 1240, 558), "Display P3", "Apple displays", a, title_col=FG)
    if t >= A[5]:
        a = ease((t - A[5]) / 0.6)
        band_fit(im, 640, "PNG for the web: the view is applied — EXR: the scene survives intact", a)
    return im

def beat3(t):
    A = anchors(3)
    im = glow_bg(t, [(0.9, 0.65, 0.3), (0.4, 0.6, 0.95), (0.8, 0.45, 0.6)])
    dr = ImageDraw.Draw(im)
    top_title(im, "Filmic: Teaching the View Manners", ease(t / 0.8))
    # sky strip: plain clips, filmic rolls
    for row, (lab, filmic) in enumerate([("Plain Conversion", False), ("Filmic", True)]):
        y = 200 + row * 190
        text_a(im, (110, y - 34), lab, F(FB, 24), FG if not filmic else GOLD)
        steps = 40
        for i in range(steps):
            u = i / (steps - 1)
            v = u if not filmic else 1 - (1 - u) ** 2.4
            if not filmic and u > 0.78: v = 1.0
            c = mix((30, 45, 80), (235, 240, 245), v)
            dr.rectangle([110 + i * 26, y, 110 + (i + 1) * 26, y + 90], fill=c + (255,))
        dr.rectangle([110, y, 1150, y + 90], outline=EDGE, width=2)
        if filmic:
            text_a(im, (1150, y + 130), "Highlights roll off — contrast through the middle tones", F(FR, 20), MUT, ease((t - A[3]) / 0.6) if t >= A[3] else 0.0, anchor="rm")
        else:
            text_a(im, (1150, y + 130), "Bright skies clip flat — lamps blow out", F(FR, 20), MUT, 1.0, anchor="rm")
    if t >= word_start(3, 2, 13):
        chip(im, dr, (430, 560, 850, 648), "Filmic", "Troy Sobotka · 2017", ease((t - word_start(3, 2, 13)) / 0.5))
    if t >= A[6]:
        band_fit(im, 130, "The renderer had not changed. The view had.", ease((t - A[6]) / 0.6))
    return im

def beat4(t):
    A = anchors(4)
    im = glow_bg(t, [(0.5, 0.8, 0.9), (0.9, 0.55, 0.3), (0.6, 0.5, 0.9)])
    dr = ImageDraw.Draw(im)
    top_title(im, "AgX, and Borrowing a Studio's Config", ease(t / 0.8))
    if t < A[4]:
        box = (140, 200, 760, 500)
        dr.rectangle(box, outline=EDGE, width=2)
        pts = []
        for k in range(41):
            u = k / 40
            pts.append((box[0] + u * (box[2] - box[0]), box[3] - (u ** 0.65) * (box[3] - box[1])))
        dr.line(pts, fill=GOLD, width=4)
        dr.ellipse([box[0] + 26, box[3] - 40, box[0] + 52, box[3] - 14], fill=RED + (255,))
        dr.ellipse([box[2] - 52, box[1] + 14, box[2] - 26, box[1] + 40], fill=FG + (255,))
        text_a(im, (140, 540), "Overexposed colors head toward white", F(FR, 20), MUT)
        text_a(im, (760, 160), "Some 16.5 stops of range", F(FR, 20), FG, anchor="rm")
        if t >= word_start(4, 1, 10):
            chip(im, dr, (830, 220, 1210, 330), "AgX", "Blender 4 · 2023 — the new default", ease((t - word_start(4, 1, 10)) / 0.5))
        if t >= A[2]:
            chip(im, dr, (830, 360, 1210, 450), "Filmic — Deprecated", "Kept so old files still match", ease((t - A[2]) / 0.5), title_col=MUT)
        if t >= A[3]:
            chip(im, dr, (830, 480, 1210, 570), "Khronos PBR Neutral", "Product work — colors match the input", ease((t - A[3]) / 0.5), title_col=FG)
    else:
        a = ease((t - A[4]) / 0.6)
        chip(im, dr, (90, 240, 500, 360), "$OCIO", "Point Blender at another config", a)
        arrow(dr, (520, 300), (600, 300), fill=GOLD, width=4, head=13)
        chip(im, dr, (620, 240, 1190, 360), "A Studio's Config", "ACES configurations included", a, title_col=FG)
        band_fit(im, 500, "The free tool was never outside the pipeline", ease((t - A[5]) / 0.6) if t >= A[5] else 0.0)
        if t >= A[7]:
            band_fit(im, 580, "Next: the same machinery at sixty frames per second", ease((t - A[7]) / 0.6))
    return im


if __name__ == "__main__":
    for i in (1, 2, 3, 4):
        render(i, globals()[f"beat{i}"])
    print("CLIPS DONE")
