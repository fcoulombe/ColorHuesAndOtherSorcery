#!/usr/bin/env python3
"""Portrait-native clips for Episode 12 — What is HDR? (720x1280).

Same pages as make_clips.py, re-laid-out natively for portrait: no
persistent panel — after build_umbrella.py's brief topic header, the
visual fills the full frame. NO progressive reveal (standard 12,
Nov 26, 2026): every page is complete from frame 1; the only motion
is the PQ marker sweep and the per-scene metadata playhead, which
demonstrate their concepts. (The narration-synced highlight ring was
retired series-wide Nov 28, 2026.)
Capitalization standard throughout (Dec 7, 2026). 30 fps native (standard 10),
FULL segment length per beat (narration duration / 0.92, the build's
own formula), so the build never loops these clips.
Output: clips/portrait/beatN.mp4.
"""
import json, os, re, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips", "portrait")
os.makedirs(CLIPS, exist_ok=True)
W, H = 720, 1280
FPS = 30
BG = (16, 16, 20); FG = (240, 240, 235); MUT = (170, 170, 165)
ACC = (255, 128, 0); ACC_TXT = (255, 255, 255); CYAN = (90, 200, 255); RED = (255, 80, 70)
GREEN = (90, 230, 140); GRID = (45, 45, 52)
FD = "/usr/share/fonts/truetype/dejavu"
FB = f"{FD}/DejaVuSans-Bold.ttf"; FR = f"{FD}/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def ease(u):
    u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
def plot_frame(dr, x0, y0, x1, y1):
    for i in range(1, 5):
        gx = x0 + (x1 - x0) * i / 5; gy = y0 + (y1 - y0) * i / 5
        dr.line([gx, y0, gx, y1], fill=GRID, width=1)
        dr.line([x0, gy, x1, gy], fill=GRID, width=1)
    dr.rectangle([x0, y0, x1, y1], outline=(70, 70, 78), width=2)

import panels  # noqa: E402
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
    ss = _sentences(panels.NARR[beat - 1])
    total = sum(len(s.split()) for s in ss)
    out, t = [], 0.0
    for s in ss:
        d = SEG_DUR[beat] * len(s.split()) / total
        out.append((t, t + d)); t += d
    return out
WIN = {b: windows(b) for b in range(1, 7)}
def active(beat, t):
    for i, (a, b) in enumerate(WIN[beat]):
        if a <= t < b: return i
    return len(WIN[beat]) - 1
_BASE = {}
def base(key, builder):
    if key not in _BASE: _BASE[key] = builder()
    return _BASE[key].copy()

def name_chip(dr, x, y, w, name, sub, edge, a):
    """Timed name plate for a spoken standard designation (Dec 5, 2026
    standing rule; Ep10/Ep14 design): dark rounded chip — designation in
    bold white, small caption under it, outline in a standard colour —
    fading and rising in with alpha a (0..1)."""
    if a <= 0:
        return
    def _b(c1, c2):
        return tuple(int(c1[i] + (c2[i] - c1[i]) * a) for i in range(3))
    y = y + int((1 - ease(a)) * 10)
    dr.rounded_rectangle([x, y, x + w, y + 84], 10, fill=_b(BG, (26, 26, 34)),
                         outline=_b(BG, edge), width=3)
    dr.text((x + 24, y + 11), name, font=F(FB, 30), fill=_b(BG, FG))
    dr.text((x + 24, y + 51), sub, font=F(FR, 18), fill=_b(BG, MUT))

# ---------------------------------------------------------------- beat 1
def base1():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    dr.text((48, 120), "Brightness range (log)", font=F(FB, 30), fill=FG)
    x0, y, bw = 48, 190, 624
    dr.rectangle([x0, y, x0 + bw // 2, y + 90], fill=(90, 90, 100))
    dr.text((x0 + 14, y + 28), "SDR — 100 nits", font=F(FB, 26), fill=FG)
    ew = bw // 2
    grad = np.linspace(0.35, 1.0, ew)
    strip = np.repeat((np.stack([grad, grad * 0.82, grad * 0.45], -1) * 255).astype(np.uint8)[None, :, :], 90, axis=0)
    im.paste(Image.fromarray(strip), (x0 + bw // 2, y)); dr = ImageDraw.Draw(im)
    dr.text((x0 + bw // 2 + 12, y + 28), "HDR — 10,000", font=F(FB, 26), fill=(20, 16, 8))
    cards = [("Transfer", "PQ / HLG — new curves, not gamma", ACC),
             ("Color gamut", "Up to Rec.2020 — far more colors", CYAN),
             ("Bit depth", "10 / 12-bit — no visible banding", GREEN)]
    for i, (h1, h2, col) in enumerate(cards):
        cy = 380 + i * 190
        dr.rounded_rectangle([48, cy, 672, cy + 150], 14, outline=col, width=4)
        dr.text((72, cy + 22), h1, font=F(FB, 28), fill=ACC_TXT if col == ACC else col)
        dr.text((72, cy + 70), h2, font=F(FB, 27), fill=FG)
    dr.text((48, 990), "Standardized as", font=F(FR, 30), fill=MUT)
    dr.text((48, 1036), "Rec.2100", font=F(FB, 56), fill=FG)
    return im
def frame1(t):
    return base(1, base1)

# ---------------------------------------------------------------- beat 2
def base2():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    dr.text((48, 110), "Share of all visible colors", font=F(FB, 29), fill=FG)
    dr.text((48, 152), "CIE 1931 = 100%", font=F(FR, 26), fill=MUT)
    rows = [("Rec.709 (SDR)", 35.9, (150, 150, 158)),
            ("DCI-P3", 53.6, CYAN),
            ("Rec.2020", 75.8, ACC)]
    for i, (lab, pct, col) in enumerate(rows):
        y = 260 + i * 170
        dr.text((48, y), lab, font=F(FB, 29), fill=FG)
        dr.rectangle([48, y + 48, 672, y + 118], outline=(90, 90, 98), width=3)
        dr.rectangle([51, y + 51, 51 + int(618 * pct / 100), y + 115], fill=col)
        dr.text((48, y + 126), f"{pct:.1f}%", font=F(FB, 30), fill=ACC_TXT if col == ACC else col)
    dr.text((48, 800), "Wider gamut stretches the bits —", font=F(FR, 27), fill=MUT)
    dr.text((48, 842), "Work in 16-bit for smooth gradients", font=F(FB, 28), fill=FG)
    dr.rounded_rectangle([48, 940, 672, 1060], 12, outline=ACC, width=3)
    dr.text((70, 968), "ACES — the Academy's system,", font=F(FB, 26), fill=ACC_TXT)
    dr.text((70, 1006), "Built for exactly this", font=F(FB, 26), fill=ACC_TXT)
    return im
def frame2(t):
    return base(2, base2)

# ---------------------------------------------------------------- beat 3
def pq(v):
    return float(np.clip((np.log10(1 + v * 9999) / 4.0) ** 0.85, 0, 1))
def base3():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 56, 190, 664, 640
    plot_frame(dr, x0, y0, x1, y1)
    dr.text((48, 120), "PQ — light out (log)", font=F(FB, 30), fill=FG)
    dr.text((48, 158), "0 → 10,000 nits · ST 2084", font=F(FR, 25), fill=MUT)
    xs = np.linspace(0, 1, 200)
    pts = [(x0 + v * (x1 - x0), y1 - (v ** 2.2) * (y1 - y0)) for v in xs]
    dr.line(pts, fill=(130, 130, 138), width=3)
    pts = [(x0 + v * (x1 - x0), y1 - pq(v) * (y1 - y0)) for v in xs]
    dr.line(pts, fill=ACC, width=6)
    ex, ey = pts[-1]; dr.ellipse([ex - 10, ey - 10, ex + 10, ey + 10], fill=(255, 255, 255), outline=ACC, width=3)
    dr.text((400, y1 + 20), "Gamma (grey) vs PQ (orange)", font=F(FR, 23), fill=MUT)
    w = 624; gx = np.linspace(0, 1, w)
    for yy, vals, lab, col in ((830, (np.floor(gx * 10) / 10) ** 1.6, "Power curve: steps — needs 15 bits", RED),
                               (990, gx ** 1.6, "PQ at 12 bits: no visible banding", ACC)):
        strip = np.repeat((vals * 255).astype(np.uint8)[None, :], 70, axis=0)
        im.paste(Image.fromarray(np.stack([strip] * 3, -1)), (48, yy)); dr = ImageDraw.Draw(im)
        dr.rectangle([48, yy, 48 + w, yy + 70], outline=(90, 90, 98), width=2)
        dr.text((48, yy + 84), lab, font=F(FB, 25), fill=ACC_TXT if col == ACC else col)
    return im
def frame3(t):
    im = base(3, base3); dr = ImageDraw.Draw(im)
    idx = active(3, t)
    x0, y0, x1, y1 = 56, 190, 664, 640
    w0, w1 = WIN[3][2]
    if idx == 2:
        u = ease((t - w0) / (w1 - w0))
    elif idx > 2:
        u = 1.0
    else:
        u = None
    if u is not None:
        mx = x0 + u * (x1 - x0); my = y1 - pq(u) * (y1 - y0)
        dr.line([mx, my, mx, y1], fill=(120, 120, 128), width=2)
        dr.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(255, 255, 255), outline=ACC, width=3)
        dr.text((48, 730), f"→ {int(round(10 ** (4 * pq(u)))):,} nits", font=F(FB, 34), fill=FG)
    # Standard-name chips (Dec 5, 2026 standing rule; audit Dec 6, 2026):
    # same three gaps as landscape — HDR10, HDR10+ and Dolby Vision are
    # named in the closing sentence but appear nowhere on this page.
    # Same word-share onsets; each chip replaces the previous, the last
    # holds to the segment end. Placed right of the parked nits readout,
    # below the plot, clear of the strips and the caption zone (the
    # Ep14 portrait lesson: never under the persistent header).
    s6a, s6b = WIN[3][5]
    pw = (s6b - s6a) / 18.0
    for on, off, nm, sub, col in (
            (s6a + 6 * pw, s6a + 10 * pw, "HDR10", "PQ · static metadata", ACC),
            (s6a + 10 * pw, s6a + 16 * pw, "HDR10+", "PQ · dynamic metadata", CYAN),
            (s6a + 16 * pw, None, "Dolby Vision", "PQ · dynamic, dual layer", GREEN)):
        a = ease((t - on) / 0.35)
        if off is not None and t > off - 0.6:
            a = min(a, 1 - ease((t - (off - 0.6)) / 0.6))
        name_chip(dr, 340, 700, 332, nm, sub, col, a)
    return im

# ---------------------------------------------------------------- beat 4
def hlg_curve(v):
    v = np.asarray(v, dtype=float)
    return np.where(v < 0.5, (v * 2) ** 0.5 * 0.62, 0.62 + 0.38 * np.log(np.maximum(v, 1e-9) / 0.5 + 1) / np.log(3))
def base4(phase):
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 56, 210, 664, 680
    plot_frame(dr, x0, y0, x1, y1)
    dr.text((48, 120), "HLG — Hybrid Log-Gamma", font=F(FB, 31), fill=FG)
    dr.text((48, 162), "BBC + NHK", font=F(FR, 25), fill=MUT)
    xs = np.linspace(0, 1, 240); ys = hlg_curve(xs)
    for seg, col in ((0, ACC), (1, CYAN)):
        m = xs < 0.5 if seg == 0 else xs >= 0.5
        pts = [(x0 + v * (x1 - x0), y1 - float(y) * (y1 - y0)) for v, y in zip(xs[m], ys[m])]
        lit = (phase == 0) or (phase == seg + 1)
        c = col if lit else (90, 90, 98)
        if len(pts) > 1: dr.line(pts, fill=c, width=7 if lit else 4)
    mid = x0 + 0.5 * (x1 - x0); dr.line([mid, y0, mid, y1], fill=(120, 120, 128), width=2)
    dr.text((48, 760), "Shadows — gamma curve", font=F(FB, 29), fill=ACC_TXT)
    dr.text((48, 804), "The SDR shape — old displays read it", font=F(FR, 25), fill=MUT)
    dr.text((48, 880), "Highlights — log curve", font=F(FB, 29), fill=CYAN)
    dr.text((48, 924), "Room for very bright light", font=F(FR, 25), fill=MUT)
    dr.rounded_rectangle([48, 1010, 560, 1080], 12, outline=GREEN, width=3)
    dr.text((70, 1028), "✓ Backward compatible", font=F(FB, 27), fill=GREEN)
    dr.text((48, 1110), "HLG format: BT.2020 · 10-bit", font=F(FR, 26), fill=FG)
    return im
def frame4(t):
    idx = active(4, t)
    phase = 0 if idx < 2 else (1 if idx == 2 else (2 if idx == 3 else 0))
    im = base(f"4-{phase}", lambda: base4(phase)); dr = ImageDraw.Draw(im)
    return im

# ---------------------------------------------------------------- beat 5
SCENES = [(255, 180, 60), (90, 160, 255), (240, 240, 235), (70, 200, 120), (200, 90, 200), (255, 120, 80)]
SCENE_NITS = [820, 340, 990, 460, 610, 880]
def base5():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    dr.text((48, 110), "The film — six scenes", font=F(FB, 29), fill=FG)
    for i, c in enumerate(SCENES):
        x = 48 + (i % 3) * 216; y = 180 + (i // 3) * 150
        dr.rectangle([x, y, x + 192, y + 116], fill=c, outline=(200, 200, 205), width=3)
    dr.rounded_rectangle([48, 520, 672, 640], 12, outline=(150, 150, 158), width=3)
    dr.text((70, 542), "HDR10 — static, set once", font=F(FB, 27), fill=FG)
    dr.text((70, 584), "ST 2086 · MaxCLL · MaxFALL", font=F(FR, 24), fill=MUT)
    dr.text((48, 700), "Dynamic — per scene:", font=F(FB, 27), fill=ACC_TXT)
    for i in range(6):
        x = 48 + (i % 3) * 216; y = 760 + (i // 3) * 170
        dr.rounded_rectangle([x, y, x + 192, y + 130], 10, outline=(90, 90, 98), width=2)
        dr.text((x + 14, y + 18), f"Scene {i + 1}", font=F(FB, 24), fill=FG)
        dr.text((x + 14, y + 58), f"{SCENE_NITS[i]} nits", font=F(FB, 24), fill=(200, 200, 205))
    dr.text((48, 1130), "Full information per scene —", font=F(FB, 26), fill=FG)
    dr.text((48, 1170), "Not one average guess", font=F(FB, 26), fill=FG)
    return im
def frame5(t):
    im = base(5, base5); dr = ImageDraw.Draw(im)
    idx = active(5, t)
    if idx >= 4:
        w0, w1 = WIN[5][4]
        act = int((((t - w0) / (w1 - w0)) * 2 % 1.0) * 6) % 6
        x = 48 + (act % 3) * 216; y = 760 + (act // 3) * 170
        dr.rounded_rectangle([x, y, x + 192, y + 130], 10, outline=ACC, width=3)
        dr.text((x + 14, y + 58), f"{SCENE_NITS[act]} nits", font=F(FB, 24), fill=ACC_TXT)
    return im

# ---------------------------------------------------------------- beat 6
def base6():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    dr.text((48, 110), "2014 — the first", font=F(FB, 36), fill=ACC_TXT)
    dr.text((48, 158), "HDR format", font=F(FB, 36), fill=ACC_TXT)
    dr.text((48, 250), "Dual-layer delivery", font=F(FB, 28), fill=FG)
    bw = 624
    b = np.tile(np.linspace(40, 150, bw).astype(np.uint8)[None, :], (130, 1))
    im.paste(Image.fromarray(np.stack([b] * 3, -1)), (48, 300)); dr = ImageDraw.Draw(im)
    dr.rectangle([48, 300, 672, 430], outline=(150, 150, 158), width=3)
    dr.text((64, 348), "Base layer — complete picture", font=F(FB, 25), fill=FG)
    enh = np.tile(np.linspace(120, 255, bw).astype(np.uint8)[None, :], (130, 1))
    rgb = np.stack([enh, (enh * 0.85).astype(np.uint8), (enh * 0.5).astype(np.uint8)], -1)
    im.paste(Image.fromarray(rgb), (48, 470)); dr = ImageDraw.Draw(im)
    dr.rectangle([48, 470, 672, 600], outline=ACC, width=3)
    dr.text((64, 518), "Enhancement — full quality", font=F(FB, 25), fill=(20, 16, 8))
    dr.text((48, 680), "Dynamic metadata: per shot,", font=F(FR, 27), fill=MUT)
    dr.text((48, 720), "Per frame — tuned to your display", font=F(FR, 27), fill=MUT)
    y = 830; dr.text((48, y - 44), "Mastering — DCI-P3 coverage", font=F(FB, 27), fill=FG)
    dr.rectangle([48, y, 672, y + 76], outline=(90, 90, 98), width=3)
    dr.rectangle([51, y + 3, 51 + int(618 * 99.0 / 100), y + 73], fill=CYAN)
    dr.text((48, y + 96), "99% — at least 99% required", font=F(FB, 29), fill=CYAN)
    return im
def frame6(t):
    return base(6, base6)

FRAMES = {1: frame1, 2: frame2, 3: frame3, 4: frame4, 5: frame5, 6: frame6}
_only = os.environ.get("ONLY_BEATS")
if _only:
    FRAMES = {b: FRAMES[b] for b in (int(x) for x in _only.split(","))}
for beat, fn in FRAMES.items():
    out = os.path.join(CLIPS, f"beat{beat}.mp4")
    D = SEG_DUR[beat]; nfr = int(D * FPS) + 1
    proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
                             "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                             "-framerate", str(FPS), "-i", "-", "-c:v", "libx264",
                             "-pix_fmt", "yuv420p", "-r", "30", "-an", out], stdin=subprocess.PIPE)
    for k in range(nfr):
        proc.stdin.write(fn(k / FPS).tobytes())
    proc.stdin.close(); proc.wait()
    assert proc.returncode == 0, f"ffmpeg failed portrait beat {beat}"
    print("portrait clip", out, f"{D:.2f}s")
print("ALL PORTRAIT CLIPS DONE")
