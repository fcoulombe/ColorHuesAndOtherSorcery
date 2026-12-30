"""Animated clips for What is ACES? (1280x720) — Color in Software section.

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
# EP65 — What is ACES?
# ==================================================================
LOCUS = [(0.174,0.005),(0.173,0.005),(0.171,0.005),(0.164,0.011),(0.144,0.030),
         (0.124,0.058),(0.091,0.133),(0.045,0.295),(0.008,0.538),(0.014,0.750),
         (0.074,0.834),(0.155,0.806),(0.230,0.754),(0.302,0.692),(0.373,0.625),
         (0.445,0.555),(0.513,0.487),(0.575,0.424),(0.627,0.373),(0.666,0.334),
         (0.691,0.308),(0.719,0.281),(0.730,0.270),(0.735,0.265)]
def _locus_xy(p, box):
    x0, y0, x1, y1 = box
    return (x0 + (p[0] + 0.1) / 0.95 * (x1 - x0), y1 - (p[1] + 0.15) / 1.05 * (y1 - y0))

def beat1(t):
    A = anchors(1)
    im = glow_bg(t, [(0.9, 0.6, 0.25), (0.35, 0.55, 0.95), (0.8, 0.4, 0.5)])
    dr = ImageDraw.Draw(im)
    if t < A[5]:
        top_title(im, "Every Production Inventing Its Own Pipeline", ease(t / 0.8))
        cams = ["Camera A", "Camera B", "Film Scanner"]
        for i, c in enumerate(cams):
            y = 210 + i * 130
            panel_box(dr, (90, y, 330, y + 92))
            text_a(im, (210, y + 46), c, F(FB, 23), FG, 1.0, anchor="mm")
            # tangled private pipelines: wavy mismatched paths
            pts = []
            for k in range(41):
                u = k / 40
                pts.append((360 + u * 480, y + 46 + 34 * math.sin(u * 6 + i * 2.2) * (1 - u * 0.4)))
            dr.line(pts, fill=[GOLD, CYAN, RED][i], width=3)
            panel_box(dr, (870, y, 1190, y + 92))
            text_a(im, (1030, y + 46), f"Pipeline {chr(65 + i)}", F(FB, 23), MUT, 1.0, anchor="mm")
        if t >= A[1]:
            band_fit(im, 640, "The pipeline died with the production", ease((t - A[1]) / 0.6))
    else:
        a = ease((t - A[5]) / 0.7)
        top_title(im, "One System, Designed Once, in the Open", a)
        chip(im, dr, (340, 250, 940, 390), "ACES", "Academy Color Encoding System", a)
        if t >= A[4]:
            text_a(im, (240, 470), "2004 — work begins", F(FB, 24), FG, ease((t - A[4]) / 0.5), anchor="mm")
            text_a(im, (1040, 470), "Some 50 industry technologists", F(FR, 22), MUT, ease((t - A[4]) / 0.5), anchor="mm")
        if t >= A[7]:
            a2 = ease((t - A[7]) / 0.6)
            chip(im, dr, (90, 520, 560, 610), "Primetime Engineering Emmy", "2012", a2, title_col=FG)
            chip(im, dr, (720, 520, 1190, 610), "ACES 1.0", "December 2014", a2, title_col=FG)
    return im

def beat2(t):
    A = anchors(2)
    im = glow_bg(t, [(0.3, 0.6, 0.95), (0.9, 0.65, 0.3), (0.4, 0.85, 0.6)])
    dr = ImageDraw.Draw(im)
    top_title(im, "In Through the Input Transform", ease(t / 0.8))
    panel_box(dr, (60, 230, 300, 360))
    text_a(im, (180, 278), "Camera", F(FB, 25), FG, 1.0, anchor="mm")
    text_a(im, (180, 322), "Daylight · Tungsten", F(FR, 19), MUT, 1.0, anchor="mm")
    arrow(dr, (310, 295), (400, 295), fill=GOLD, width=4, head=13)
    panel_box(dr, (410, 230, 660, 360))
    text_a(im, (535, 278), "Input Transform", F(FB, 25), GOLD, 1.0, anchor="mm")
    text_a(im, (535, 322), "One per camera", F(FR, 19), MUT, 1.0, anchor="mm")
    arrow(dr, (670, 295), (760, 295), fill=GOLD, width=4, head=13)
    panel_box(dr, (770, 230, 1210, 360))
    text_a(im, (990, 278), "ACES2065-1", F(FB, 27), FG, 1.0, anchor="mm")
    text_a(im, (990, 322), "The core space — scene-referred, linear", F(FR, 19), MUT, 1.0, anchor="mm")
    if t >= word_start(2, 2, 12):
        chip(im, dr, (800, 390, 1180, 462), "SMPTE ST 2065-1", "The core space, written as a standard", ease((t - word_start(2, 2, 12)) / 0.5))
    if t >= A[3]:
        a = ease((t - A[3]) / 0.7)
        box = (90, 420, 560, 680)
        pts = [_locus_xy(p, box) for p in LOCUS]
        dr.line(pts + [pts[0]], fill=mix(BG, FG, a) + (255,), width=3)
        tri = [_locus_xy(p, box) for p in [(0.75, 0.28), (0.10, 0.88), (-0.05, -0.10)]]
        dr.line(tri + [tri[0]], fill=mix(BG, GOLD, a) + (255,), width=3)
        text_a(im, (325, 448), "Imaginary primaries enclose the spectral locus", F(FB, 20), FG, a, anchor="mm")
    if t >= A[4]:
        a = ease((t - A[4]) / 0.6)
        y = 520
        dr.line([640, y, 1180, y], fill=mix(BG, FG, a) + (255,), width=3)
        for u, lab in [(0.0, "0"), (0.18, "0.18 — 18% gray"), (0.45, "1.0 — white diffuser")]:
            x = 640 + u * 540
            dr.line([x, y - 12, x, y + 12], fill=mix(BG, GOLD, a) + (255,), width=3)
            text_a(im, (x, y + 36), lab, F(FR, 18), MUT, a, anchor="mm")
        text_a(im, (1180, y - 34), "Highlights run far above 1 — some 30 stops", F(FR, 19), FG, a, anchor="rm")
    if t >= word_start(2, 4, 40):
        chip(im, dr, (60, 560, 420, 648), "OpenEXR", "16-bit half floats — the ACES container", ease((t - word_start(2, 4, 40)) / 0.5))
    if t >= A[5]:
        band_fit(im, 150, "The camera file is gone — what remains is a measurement of the set", ease((t - A[5]) / 0.6))
    return im

def _curve_card(im, dr, box, name, sub, kind, alpha):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    text_a(im, (cx, box[1] + 36), name, F(FB, 26), GOLD, alpha, anchor="mm")
    text_a(im, (cx, box[1] + 70), sub, F(FR, 19), MUT, alpha, anchor="mm")
    x0, y0, x1, y1 = box[0] + 40, box[3] - 30, box[2] - 40, box[1] + 100
    dr.line([x0, y1, x0, y0], fill=mix(BG, MUT, alpha) + (255,), width=2)
    dr.line([x0, y1, x1, y1], fill=mix(BG, MUT, alpha) + (255,), width=2)
    pts = []
    for k in range(41):
        u = k / 40
        if kind == "linear": v = u
        elif kind == "log": v = math.log1p(u * 9) / math.log1p(9)
        else: v = math.log1p(u * 9) / math.log1p(9); v = v * 0.82 + 0.18 * u * u
        pts.append((x0 + u * (x1 - x0), y1 - v * (y1 - y0)))
    dr.line(pts, fill=mix(BG, CYAN, alpha) + (255,), width=4)

def beat3(t):
    A = anchors(3)
    im = glow_bg(t, [(0.4, 0.7, 0.9), (0.85, 0.5, 0.35), (0.55, 0.8, 0.45)])
    dr = ImageDraw.Draw(im)
    top_title(im, "Room to Work — the Working Spaces", ease(t / 0.8))
    band_fit(im, 150, "AP1 primaries — friendlier than the core, still wider than Rec. 2020", ease((t - A[1]) / 0.6) if t >= A[1] else 0.0)
    _curve_card(im, dr, (60, 210, 420, 520), "ACEScg", "Linear — rendering and compositing", "linear", ease((t - A[2]) / 0.6) if t >= A[2] else 0.0)
    _curve_card(im, dr, (460, 210, 820, 520), "ACEScc", "Log — grading", "log", ease((t - A[3]) / 0.6) if t >= A[3] else 0.0)
    _curve_card(im, dr, (860, 210, 1220, 520), "ACEScct", "Log with a toe — grading", "toe", ease((t - A[3] - 0.8) / 0.6) if t >= A[3] else 0.0)
    if t >= word_start(3, 4, 12):
        chip(im, dr, (340, 560, 940, 648), "Look Modification Transform", "A look, applied the same way to every shot", ease((t - word_start(3, 4, 12)) / 0.5))
    return im

def beat4(t):
    A = anchors(4)
    im = glow_bg(t, [(0.9, 0.55, 0.3), (0.35, 0.6, 0.95), (0.7, 0.45, 0.85)])
    dr = ImageDraw.Draw(im)
    if t < A[5]:
        top_title(im, "Out Through the Rendering — ACES 1", ease(t / 0.8))
        panel_box(dr, (60, 250, 300, 400))
        text_a(im, (180, 325), "Scene", F(FB, 25), FG, 1.0, anchor="mm")
        arrow(dr, (310, 325), (380, 325), fill=GOLD, width=4, head=13)
        panel_box(dr, (390, 250, 700, 400))
        text_a(im, (545, 282), "RRT", F(FB, 26), GOLD, 1.0, anchor="mm")
        pts = [(420 + i * 6, 372 - 52 * (1 / (1 + math.exp(-(i - 22) / 7.0)))) for i in range(45)]
        dr.line(pts, fill=CYAN, width=4)
        text_a(im, (545, 330), "Film-like S-curve", F(FR, 18), MUT, 1.0, anchor="mm")
        arrow(dr, (710, 325), (780, 325), fill=GOLD, width=4, head=13)
        outs = ["Rec. 709 TV", "Cinema Projector", "HDR Screen"]
        for i, o in enumerate(outs):
            y = 190 + i * 120
            a = ease((t - A[2] - i * 0.4) / 0.5) if t >= A[2] else 0.0
            chip(im, dr, (790, y, 1210, y + 88), "ODT — " + o, "", a, title_col=FG)
        if t >= A[4]:
            band_fit(im, 620, "The master never changes — only the rendering does", ease((t - A[4]) / 0.6))
    else:
        a = ease((t - A[5]) / 0.7)
        top_title(im, "ACES 2 — One Output Transform", a)
        chip(im, dr, (340, 220, 940, 340), "Output Transform", "Built on a color appearance model", a)
        # saturated color rolling to white: curved path in a value/saturation field
        box = (240, 400, 1040, 620)
        dr.rectangle(box, outline=mix(BG, EDGE, a) + (255,), width=2)
        pts = []
        for k in range(41):
            u = k / 40
            pts.append((box[0] + u * (box[2] - box[0]), box[3] - (u ** 0.7) * (box[3] - box[1])))
        dr.line(pts, fill=mix(BG, GOLD, a) + (255,), width=4)
        dr.ellipse([box[0] + 30, box[3] - 44, box[0] + 58, box[3] - 16], fill=mix(BG, RED, a) + (255,))
        dr.ellipse([box[2] - 58, box[1] + 16, box[2] - 30, box[1] + 44], fill=mix(BG, FG, a) + (255,))
        text_a(im, (box[0] + 44, box[3] + 28), "Fiercely saturated", F(FR, 19), MUT, a)
        text_a(im, (box[2] - 44, box[1] - 28), "Rolls smoothly to white", F(FR, 19), FG, a, anchor="rm")
        if t >= A[8]:
            band_fit(im, 160, "Transforms reach productions inside OpenColorIO's built-in configs", ease((t - A[8]) / 0.6))
    return im


if __name__ == "__main__":
    for i in (1, 2, 3, 4):
        render(i, globals()[f"beat{i}"])
    print("CLIPS DONE")
