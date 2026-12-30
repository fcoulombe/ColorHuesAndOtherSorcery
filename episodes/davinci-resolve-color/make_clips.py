"""Animated clips for What is Color in DaVinci Resolve? (1280x720) — Color in Software section.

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
# EP66 — What is Color in DaVinci Resolve?
# ==================================================================
def _tri(dr, cx, cy, s, col, width=3):
    pts = [(cx, cy - s), (cx - s * 0.92, cy + s * 0.72), (cx + s * 0.92, cy + s * 0.72)]
    dr.line(pts + [pts[0]], fill=col + (255,), width=width)
    return pts

def beat1(t):
    A = anchors(1)
    im = glow_bg(t, [(0.85, 0.5, 0.3), (0.35, 0.6, 0.95), (0.6, 0.45, 0.85)])
    dr = ImageDraw.Draw(im)
    top_title(im, "The Grading Tool That Manages Itself", ease(t / 0.8))
    # unmanaged side
    panel_box(dr, (60, 200, 500, 560))
    text_a(im, (280, 240), "Unmanaged", F(FB, 26), RED, 1.0, anchor="mm")
    for i, sh in enumerate([30.0, -38.0, 12.0]):
        y = 280 + i * 88
        panel_box(dr, (90, y, 470, y + 64))
        text_a(im, (280, y + 32), f"Clip {chr(65 + i)} — its own encoding", F(FR, 20), mix(FG, [GOLD, CYAN, RED][i], 0.55), 1.0, anchor="mm")
    text_a(im, (280, 610), "The grade becomes a rumor on another screen", F(FR, 20), MUT, ease((t - A[1]) / 0.6) if t >= A[1] else 0.0, anchor="mm")
    # managed side
    if t >= A[2]:
        a = ease((t - A[2]) / 0.6)
        panel_box(dr, (620, 200, 1220, 560), fill=mix(BG, PANEL, a), edge=mix(BG, EDGE, a))
        text_a(im, (920, 240), "Project Settings — Color Management", F(FB, 24), FG, a, anchor="mm")
        rows = ["Input Color Space", "Timeline Color Space", "Output Color Space"]
        for i, r in enumerate(rows):
            y = 300 + i * 80
            panel_box(dr, (660, y, 1180, y + 58), fill=mix(BG, (30, 30, 40), a), edge=mix(BG, EDGE, a))
            text_a(im, (690, y + 29), r, F(FB, 22), GOLD, a, anchor="lm")
    if t >= word_start(1, 3, 2):
        chip(im, dr, (700, 590, 1150, 668), "Resolve Color Management", "Built into the tool — no external config", ease((t - word_start(1, 3, 2)) / 0.5))
    return im

def beat2(t):
    A = anchors(2)
    im = glow_bg(t, [(0.35, 0.65, 0.9), (0.9, 0.6, 0.3), (0.5, 0.8, 0.55)])
    dr = ImageDraw.Draw(im)
    top_title(im, "Three Color Spaces: In, Timeline, Out", ease(t / 0.8))
    menus = [(0, "Input Color Space", "What each clip actually is — camera metadata, corrected by hand"),
             (2, "Timeline Color Space", "One working space — every node, wheel and curve"),
             (5, "Output Color Space", "The deliverable — the screen the work is going to")]
    for sidx, name, sub in menus:
        j = menus.index((sidx, name, sub))
        y = 190 + j * 140
        a = ease((t - A[sidx]) / 0.6) if t >= A[sidx] else 0.0
        panel_box(dr, (140, y, 1140, y + 112), fill=mix(BG, PANEL, a), edge=mix(BG, EDGE, a))
        text_a(im, (180, y + 38), name, F(FB, 27), GOLD, a)
        text_a(im, (180, y + 78), sub, F(FR, 21), MUT, a)
    if t >= A[7] and t < A[8]:
        band_fit(im, 650, "Grade once, in the timeline space", ease((t - A[7]) / 0.5))
    if t >= A[8]:
        a = ease((t - A[8]) / 0.6)
        chip(im, dr, (170, 610, 560, 688), "Rec. 709 Television", "", 1.0 - a, title_col=FG)
        arrow(dr, (580, 649), (660, 649), fill=GOLD, width=4, head=13)
        chip(im, dr, (680, 610, 1070, 688), "HDR Master", "Every decision re-rendered", a, title_col=FG)
    return im

def beat3(t):
    A = anchors(3)
    im = glow_bg(t, [(0.5, 0.75, 0.9), (0.85, 0.55, 0.35), (0.65, 0.5, 0.9)])
    dr = ImageDraw.Draw(im)
    top_title(im, "DaVinci Wide Gamut · DaVinci Intermediate", ease(t / 0.8))
    cx, cy = 400, 430
    layers = [("Camera Capture", 62, MUT), ("Rec. 2020", 96, BLUE), ("ARRI Wide Gamut", 128, CYAN),
              ("ACES AP1", 158, GREEN), ("DaVinci Wide Gamut", 196, GOLD)]
    if t >= A[2]:
        base = A[2]
        span = max(1.0, (A[3] - A[2]) if len(A) > 3 else 20.0)
        for i, (name, s, col) in enumerate(layers):
            tt = base + span * (i / len(layers))
            a = ease((t - tt) / 0.6) if t >= tt else 0.0
            if a > 0:
                _tri(dr, cx, cy, s, mix(BG, col, a), 3)
                text_a(im, (cx + s + 26, cy + s * 0.72 - 12), name, F(FR, 20), col, a)
        text_a(im, (cx, cy + 268), "Larger than what cameras can capture", F(FR, 20), MUT, ease((t - base) / 0.8), anchor="mm")
    if t >= A[3]:
        a = ease((t - A[3]) / 0.6)
        panel_box(dr, (790, 230, 1210, 500), fill=mix(BG, PANEL, a), edge=mix(BG, EDGE, a))
        text_a(im, (1000, 268), "DaVinci Intermediate", F(FB, 24), GOLD, a, anchor="mm")
        text_a(im, (1000, 302), "A log-style encoding", F(FR, 20), MUT, a, anchor="mm")
        pts = [(830 + i * 8, 460 - 130 * (math.log1p((i / 42) * 9) / math.log1p(9))) for i in range(43)]
        dr.line(pts, fill=mix(BG, CYAN, a) + (255,), width=4)
        text_a(im, (1000, 540), "Shadows and highlights stay workable", F(FR, 20), FG, a, anchor="mm")
        text_a(im, (1000, 572), "Tools are color-space aware", F(FR, 20), MUT, a, anchor="mm")
    if t >= A[0]:
        text_a(im, (110, 150), "Introduced with Resolve 17 (2020)", F(FR, 21), MUT, ease((t - A[0]) / 0.6))
    return im

def beat4(t):
    A = anchors(4)
    im = glow_bg(t, [(0.85, 0.6, 0.3), (0.4, 0.65, 0.95), (0.55, 0.85, 0.5)])
    dr = ImageDraw.Draw(im)
    if t < A[2]:
        top_title(im, "Or Speak ACES Instead", ease(t / 0.8))
        flow = [("Input Transform", "One per camera"), ("ACEScct", "The log grading space"), ("Output Transform", "Aimed at the screen")]
        for i, (n, s) in enumerate(flow):
            x = 70 + i * 400
            a = ease((t - A[1] - i * 0.4) / 0.5) if t >= A[1] else 0.0
            chip(im, dr, (x, 280, x + 340, 400), n, s, a, title_col=FG)
            if i < 2:
                arrow(dr, (x + 348, 340), (x + 392, 340), fill=GOLD, width=4, head=13)
    elif t < A[4]:
        top_title(im, "The Same Pipeline, Drawn as Nodes", ease((t - A[2]) / 0.6))
        flow = [("Color Space Transform", "Input"), ("The Grade", "Nodes · Wheels · Curves"), ("Color Space Transform", "Output")]
        for i, (n, s) in enumerate(flow):
            x = 70 + i * 400
            a = ease((t - A[3] - i * 0.4) / 0.5) if t >= A[3] else ease((t - A[2]) / 0.5)
            chip(im, dr, (x, 280, x + 340, 400), n, s, a, title_col=FG)
            if i < 2:
                arrow(dr, (x + 348, 340), (x + 392, 340), fill=GOLD, width=4, head=13)
    else:
        top_title(im, "One Timeline, Every Deliverable", ease((t - A[4]) / 0.6))
        outs = ["Cinema Master", "Broadcast File", "Streaming Version"]
        for i, o in enumerate(outs):
            x = 70 + i * 400
            a = ease((t - A[4] - i * 0.4) / 0.5)
            chip(im, dr, (x, 250, x + 340, 350), o, "Re-rendered from the same decisions", a, title_col=FG)
        lines = [(6, "Identify the source."), (7, "Work in one honest space."), (8, "Render at the end, for the screen in front of you.")]
        for sidx, s in lines:
            if t >= A[sidx]:
                band_fit(im, 470 + (sidx - 6) * 56, s, ease((t - A[sidx]) / 0.5))
    return im


if __name__ == "__main__":
    for i in (1, 2, 3, 4):
        render(i, globals()[f"beat{i}"])
    print("CLIPS DONE")
