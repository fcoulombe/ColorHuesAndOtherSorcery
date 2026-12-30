"""Animated clips for What are ICC Profiles? (1280x720) — Color in Software section.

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
# EP69 — What are ICC Profiles?
# ==================================================================
def _red_patch(dr, x, y, w, h, shift):
    base = (196, 42, 38)
    c = mix(base, (120, 60, 190) if shift < 0 else (235, 120, 50), min(1.0, abs(shift) / 40.0))
    dr.rectangle([x, y, x + w, y + h], fill=c + (255,))
    dr.rectangle([x, y, x + w, y + h], outline=EDGE, width=2)

def beat1(t):
    A = anchors(1)
    im = glow_bg(t, [(0.85, 0.45, 0.35), (0.4, 0.6, 0.95), (0.6, 0.8, 0.5)])
    dr = ImageDraw.Draw(im)
    top_title(im, "The Desktop's Color Problem", ease(t / 0.8))
    devs = [("Scanner", 26.0), ("Monitor", -30.0), ("Printer", 8.0)]
    for i, (name, sh) in enumerate(devs):
        x = 90 + i * 390
        panel_box(dr, (x, 210, x + 330, 430))
        text_a(im, (x + 165, 252), name, F(FB, 25), FG, 1.0, anchor="mm")
        _red_patch(dr, x + 65, 290, 200, 100, sh)
        text_a(im, (x + 165, 462), "“Red”", F(FR, 20), MUT, 1.0, anchor="mm")
    band_fit(im, 530, "No two of them agreed about color", ease((t - A[1]) / 0.6) if t >= A[1] else 0.0)
    if t >= A[3]:
        a = ease((t - A[3]) / 0.6)
        founders = ["Adobe", "Agfa", "Apple", "Kodak", "Microsoft", "Silicon Graphics", "Sun", "Taligent"]
        for i, f in enumerate(founders):
            chip(im, dr, (40 + (i % 4) * 305, 570 + (i // 4) * 62, 300 + (i % 4) * 305, 622 + (i // 4) * 62), f, "", a, title_col=FG)
        text_a(im, (640, 552), "1993 — eight founders, one consortium", F(FR, 20), MUT, a, anchor="mm")
    if t >= word_start(1, 3, 27):
        chip(im, dr, (430, 90, 850, 168), "ICC Profile", "How one device actually behaves", ease((t - word_start(1, 3, 27)) / 0.5))
    if t >= A[5]:
        band_fit(im, 150, "1994 — built on Apple's ColorSync format, adopted in return", ease((t - A[5]) / 0.6))
    return im

def beat2(t):
    A = anchors(2)
    im = glow_bg(t, [(0.4, 0.65, 0.9), (0.9, 0.6, 0.3), (0.55, 0.85, 0.55)])
    dr = ImageDraw.Draw(im)
    top_title(im, "The Profile Connection Space", ease(t / 0.8))
    panel_box(dr, (430, 230, 850, 430))
    text_a(im, (640, 285), "Profile Connection Space", F(FB, 26), GOLD, 1.0, anchor="mm")
    text_a(im, (640, 330), "CIELAB · CIEXYZ", F(FB, 23), FG, 1.0, anchor="mm")
    text_a(im, (640, 372), "Reference white: D50", F(FR, 21), MUT, 1.0, anchor="mm")
    left = [("Scanner Profile", 200), ("Camera Profile", 330)]
    right = [("Printer Profile", 200), ("Monitor Profile", 330)]
    for name, y in left:
        panel_box(dr, (50, y, 340, y + 80))
        text_a(im, (195, y + 40), name, F(FB, 21), FG, 1.0, anchor="mm")
        arrow(dr, (350, y + 40), (420, 315 if y < 280 else 345), fill=GOLD, width=3, head=11)
    for name, y in right:
        panel_box(dr, (940, y, 1230, y + 80))
        text_a(im, (1085, y + 40), name, F(FB, 21), FG, 1.0, anchor="mm")
        arrow(dr, (860, 315 if y < 280 else 345), (930, y + 40), fill=CYAN, width=3, head=11)
    text_a(im, (640, 470), "Never a direct leap — both ends meet in the middle", F(FR, 21), FG, 1.0, anchor="mm")
    if t >= word_start(2, 5, 15):
        chip(im, dr, (430, 500, 850, 578), "Bradford Transform", "Chromatic adaptation between whites", ease((t - word_start(2, 5, 15)) / 0.5))
    if t >= A[6]:
        a = ease((t - A[6]) / 0.6)
        for i, m in enumerate(["ColorSync", "Adobe's Engine", "Little CMS"]):
            chip(im, dr, (60 + i * 400, 600, 400 + i * 400, 668), m, "Color management module", a, title_col=FG)
    if t >= A[7]:
        a = ease((t - A[7]) / 0.6)
        for i, f in enumerate(["JPEG", "PNG", "PDF"]):
            chip(im, dr, (760 + i * 160, 90, 900 + i * 160, 158), f, "Profile embedded", a, title_col=FG)
    return im

def beat3(t):
    A = anchors(3)
    im = glow_bg(t, [(0.85, 0.55, 0.3), (0.4, 0.6, 0.95), (0.7, 0.5, 0.9)])
    dr = ImageDraw.Draw(im)
    if t < A[6]:
        top_title(im, "Intents: Deciding How to Be Wrong", ease(t / 0.8))
        intents = [(2, "Perceptual", "Squeeze the whole gamut — relationships intact"),
                   (3, "Relative Colorimetric", "Exact where it fits — clip what cannot"),
                   (4, "Absolute Colorimetric", "No white adaptation — proofing, paper tint and all"),
                   (5, "Saturation", "Vividness over accuracy — charts and graphics")]
        for sidx, name, sub in intents:
            j = sidx - 2
            y = 180 + j * 118
            a = ease((t - A[sidx]) / 0.6) if t >= A[sidx] else 0.0
            chip(im, dr, (190, y, 1090, y + 96), name, sub, a, title_col=FG)
        band_fit(im, 680, "The printer's gamut is smaller — something has to give", ease((t - A[1]) / 0.6) if t >= A[1] else 0.0)
    else:
        top_title(im, "Anatomy of a Profile", ease((t - A[6]) / 0.6))
        panel_box(dr, (190, 190, 1090, 250))
        text_a(im, (640, 220), "Header — 128 bytes", F(FB, 23), FG, 1.0, anchor="mm")
        panel_box(dr, (190, 270, 1090, 330))
        text_a(im, (640, 300), "Tag Table — the table of contents", F(FB, 23), FG, 1.0, anchor="mm")
        panel_box(dr, (190, 350, 1090, 470))
        text_a(im, (640, 410), "Tagged Data — curves and lookup tables", F(FB, 23), FG, 1.0, anchor="mm")
        if t >= word_start(3, 6, 32):
            chip(im, dr, (430, 500, 850, 578), "acsp", "The signature inside every profile", ease((t - word_start(3, 6, 32)) / 0.5))
        if t >= A[7]:
            band_fit(im, 640, "ICC.1:2022 — profile version 4.4, also ISO 15076-1", ease((t - A[7]) / 0.6))
    return im

def beat4(t):
    A = anchors(4)
    im = glow_bg(t, [(0.5, 0.7, 0.9), (0.9, 0.6, 0.3), (0.6, 0.85, 0.5)])
    dr = ImageDraw.Draw(im)
    top_title(im, "Two Philosophies", ease(t / 0.8))
    cols = [(70, "ICC Profiles", [("Describes", "A device"), ("Reference", "Connection space at D50"),
                                 ("Images", "Finished — stills and print"), ("Conversion", "One at a time, two known ends")]),
            (660, "OpenColorIO", [("Describes", "A pipeline"), ("Reference", "Scene-referred spaces"),
                                 ("Images", "Still light from a scene"), ("Conversion", "Rendering happens once, at the end")])]
    for x, name, rows in cols:
        panel_box(dr, (x, 170, x + 550, 520))
        text_a(im, (x + 275, 208), name, F(FB, 26), GOLD, 1.0, anchor="mm")
        for i, (k, v) in enumerate(rows):
            y = 262 + i * 64
            text_a(im, (x + 30, y), k, F(FR, 20), MUT)
            text_a(im, (x + 520, y), v, F(FB, 20), FG, anchor="rm")
    if t >= A[5]:
        a = ease((t - A[5]) / 0.6)
        band_fit(im, 575, "ICC asks: what is this device?   ·   OpenColorIO asks: what is this production?", a)
    if t >= A[9]:
        band_fit(im, 640, "Color in software is never automatic", ease((t - A[9]) / 0.6))
    if t >= A[11]:
        band_fit(im, 690, "Somebody wrote down what the numbers mean — and every tool agreed to read it", ease((t - A[11]) / 0.6))
    return im


if __name__ == "__main__":
    for i in (1, 2, 3, 4):
        render(i, globals()[f"beat{i}"])
    print("CLIPS DONE")
