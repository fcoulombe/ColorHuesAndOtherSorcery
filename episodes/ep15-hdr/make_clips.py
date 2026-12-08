#!/usr/bin/env python3
"""Animated programmatic clips for Episode 12 — What is HDR? (landscape).

Visual standards: the diagram itself animates (curves, playheads, markers);
NO Ken Burns; NO progressive reveal (standard 12, Nov 26, 2026) — every
information page is COMPLETE from frame 1; the only motion is the
genuine demonstrations (the PQ marker sweeping code value → nits, the
per-scene metadata playhead). A narration highlight ring followed the
sentence windows until it was retired series-wide Nov 28, 2026.
All text is PIL-rendered here
(programmatic, localizable), capitalization standard (Dec 7, 2026: Title Case titles, sentence case annotations). Frames:
1280x720, 30 fps native (standard 10), FULL segment length per beat
(segment = narration duration / 0.92, the build's own formula), so the
build never loops these clips. Beats:
  1 the HDR package — brightness range bar SDR→HDR; three pillars
    (Transfer PQ/HLG, gamut to Rec.2020, 10/12-bit) under a Rec.2100
    bracket.
  2 coverage bars at their final 35.9 / 53.6 / 75.8% of CIE 1931 from
    frame 1; 16-bit note + ACES chip present throughout.
  3 PQ curve (full, beside a gamma curve) + banding comparison strips,
    all from frame 1; a marker sweeps the curve with a live nits readout
    while the narration explains the code-value → light mapping.
  4 HLG curve: gamma segment and log segment, halves highlighted in
    turn as the narration discusses them; labels, backward-compatible
    badge and format note present throughout.
  5 metadata: film strip; one static HDR10 card vs per-scene dynamic
    cards — all visible from frame 1; a playhead sweeps the dynamic
    cards while the narration explains per-scene updates.
  6 Dolby Vision: 2014 first-format title, dual-layer stack complete
    from frame 1, dynamic-metadata notes, 99% DCI-P3 coverage bar at its
    final value.
"""
import json, os, re, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
STILLS = os.path.join(HERE, "stills")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(STILLS, exist_ok=True)
W, H = 1280, 720
FPS = 30
BG = (16, 16, 20); FG = (240, 240, 235); MUT = (170, 170, 165)
ACC = (255, 128, 0); ACC_TXT = (255, 255, 255); CYAN = (90, 200, 255); RED = (255, 80, 70)
GREEN = (90, 230, 140); GRID = (45, 45, 52); AXIS = (110, 110, 118)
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
    x0, y, bw = 90, 120, 1100
    dr.text((90, 62), "Brightness range (log scale)", font=F(FB, 28), fill=FG)
    sdr_w = int(bw * 0.5)
    dr.rectangle([x0, y, x0 + sdr_w, y + 64], fill=(90, 90, 100))
    dr.text((x0 + 14, y + 18), "SDR — up to 100 nits", font=F(FB, 25), fill=FG)
    ex = x0 + sdr_w; ew = bw - sdr_w
    grad = np.linspace(0.35, 1.0, ew)
    strip = np.repeat((np.stack([grad, grad * 0.82, grad * 0.45], -1) * 255).astype(np.uint8)[None, :, :], 64, axis=0)
    im.paste(Image.fromarray(strip), (ex, y)); dr = ImageDraw.Draw(im)
    dr.text((ex + 14, y + 18), "HDR — up to 10,000 nits", font=F(FB, 25), fill=(20, 16, 8))
    cards = [("Transfer", "PQ / HLG", "New curves,\nnot gamma", ACC),
             ("Color gamut", "Up to Rec.2020", "Far more\ncolors", CYAN),
             ("Bit depth", "10 / 12-bit", "No visible\nbanding", GREEN)]
    for i, (h1, h2, sub, col) in enumerate(cards):
        cx = 90 + i * 375; cy = 280
        dr.rounded_rectangle([cx, cy, cx + 350, cy + 210], 14, outline=col, width=4)
        dr.text((cx + 24, cy + 20), h1, font=F(FB, 27), fill=ACC_TXT if col == ACC else col)
        dr.text((cx + 24, cy + 62), h2, font=F(FB, 36), fill=FG)
        dr.multiline_text((cx + 24, cy + 122), sub, font=F(FR, 25), fill=MUT, spacing=4)
    dr.line([90, 540, 1190, 540], fill=ACC, width=4)
    dr.line([90, 540, 90, 522], fill=ACC, width=4); dr.line([1190, 540, 1190, 522], fill=ACC, width=4)
    tw = dr.textlength("Standardized as Rec.2100", font=F(FB, 34))
    dr.text(((W - tw) / 2, 566), "Standardized as Rec.2100", font=F(FB, 34), fill=FG)
    return im
def frame1(t):
    return base(1, base1)

# ---------------------------------------------------------------- beat 2
def base2():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    dr.text((90, 52), "Share of all visible colors (CIE 1931 = 100%)", font=F(FB, 29), fill=FG)
    rows = [("Rec.709  (SDR)", 35.9, (150, 150, 158)),
            ("DCI-P3", 53.6, CYAN),
            ("Rec.2020", 75.8, ACC)]
    x0, bw = 330, 700
    for i, (lab, pct, col) in enumerate(rows):
        y = 140 + i * 108
        dr.text((90, y + 12), lab, font=F(FB, 27), fill=FG)
        dr.rectangle([x0, y, x0 + bw, y + 58], outline=(90, 90, 98), width=3)
        dr.rectangle([x0 + 3, y + 3, x0 + 3 + int((bw - 6) * pct / 100), y + 55], fill=col)
        dr.text((x0 + bw + 22, y + 10), f"{pct:.1f}%", font=F(FB, 31), fill=ACC_TXT if col == ACC else col)
    dr.text((90, 486), "Wider gamut = same bits stretched further apart", font=F(FR, 27), fill=MUT)
    dr.text((90, 530), "→ Work in 16-bit to keep gradients smooth", font=F(FB, 29), fill=FG)
    dr.rounded_rectangle([90, 596, 900, 664], 12, outline=ACC, width=3)
    dr.text((114, 614), "ACES — the Academy's system, built for exactly this", font=F(FB, 26), fill=ACC_TXT)
    return im
def frame2(t):
    return base(2, base2)

# ---------------------------------------------------------------- beat 3
def pq(v):
    return np.clip((np.log10(1 + v * 9999) / 4.0) ** 0.85, 0, 1) if np.isscalar(v) else np.clip((np.log10(1 + v * 9999) / 4.0) ** 0.85, 0, 1)
def base3():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 110, 70, 800, 430
    plot_frame(dr, x0, y0, x1, y1)
    dr.text((x0 - 6, y0 - 44), "Light out (log: 0 → 10,000 nits)", font=F(FB, 25), fill=FG)
    dr.text((x1 - 150, y1 + 14), "Code value →", font=F(FR, 23), fill=MUT)
    xs = np.linspace(0, 1, 200)
    pts = [(x0 + v * (x1 - x0), y1 - (v ** 2.2) * (y1 - y0)) for v in xs]
    dr.line(pts, fill=(130, 130, 138), width=3)
    dr.text((x1 + 18, 300), "Gamma /\npower curve", font=F(FR, 23), fill=MUT)
    pts = [(x0 + v * (x1 - x0), y1 - float(pq(v)) * (y1 - y0)) for v in xs]
    dr.line(pts, fill=ACC, width=6)
    dr.text((x1 + 18, 120), "PQ — ST 2084", font=F(FB, 27), fill=ACC_TXT)
    ex, ey = pts[-1]; dr.ellipse([ex - 10, ey - 10, ex + 10, ey + 10], fill=(255, 255, 255), outline=ACC, width=3)
    w = 520
    gx = np.linspace(0, 1, w)
    for yy, vals, lab, col in ((500, (np.floor(gx * 10) / 10) ** 1.6, "Power curve: visible steps — needs 15 bits", RED),
                               (592, gx ** 1.6, "PQ at 12 bits: no visible banding", ACC)):
        strip = np.repeat((vals * 255).astype(np.uint8)[None, :], 44, axis=0)
        im.paste(Image.fromarray(np.stack([strip] * 3, -1)), (110, yy)); dr = ImageDraw.Draw(im)
        dr.rectangle([110, yy, 110 + w, yy + 44], outline=(90, 90, 98), width=2)
        dr.text((660, yy + 8), lab, font=F(FB, 23), fill=ACC_TXT if col == ACC else col)
    return im
def frame3(t):
    im = base(3, base3); dr = ImageDraw.Draw(im)
    idx = active(3, t)
    x0, y0, x1, y1 = 110, 70, 800, 430
    # marker: sweeps code value -> nits during the mapping sentence (idx 2),
    # then stays parked at the endpoint with its final readout
    w0, w1 = WIN[3][2]
    if idx == 2:
        u = ease((t - w0) / (w1 - w0))
    elif idx > 2:
        u = 1.0
    else:
        u = None
    if u is not None:
        mx = x0 + u * (x1 - x0); my = y1 - float(pq(u)) * (y1 - y0)
        nits = int(round(10 ** (4 * float(pq(u)))))
        dr.line([mx, my, mx, y1], fill=(120, 120, 128), width=2)
        dr.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(255, 255, 255), outline=ACC, width=3)
        dr.text((830, 380), f"→ {nits:,} nits", font=F(FB, 30), fill=FG)
    # Standard-name chips (Dec 5, 2026 standing rule; audit Dec 6, 2026):
    # the closing sentence names HDR10, HDR10+ and Dolby Vision — PQ is
    # "the engine inside" all three — but none of the three designations
    # is on screen anywhere in this beat (they exist only in the
    # captions). Chip each at its spoken word (word-share onsets within
    # sentence 6: words 7 / 11 / 17 of 18), each chip replacing the
    # previous; the last holds to the segment end. Placed in the plot's
    # empty mid-left grid, clear of both curves at every rise phase.
    s6a, s6b = WIN[3][5]
    pw = (s6b - s6a) / 18.0
    for on, off, nm, sub, col in (
            (s6a + 6 * pw, s6a + 10 * pw, "HDR10", "PQ · static metadata", ACC),
            (s6a + 10 * pw, s6a + 16 * pw, "HDR10+", "PQ · dynamic metadata", CYAN),
            (s6a + 16 * pw, None, "Dolby Vision", "PQ · dynamic, dual layer", GREEN)):
        a = ease((t - on) / 0.35)
        if off is not None and t > off - 0.6:
            a = min(a, 1 - ease((t - (off - 0.6)) / 0.6))
        name_chip(dr, 200, 176, 380, nm, sub, col, a)
    return im

# ---------------------------------------------------------------- beat 4
def hlg_curve(v):
    v = np.asarray(v, dtype=float)
    return np.where(v < 0.5, (v * 2) ** 0.5 * 0.62, 0.62 + 0.38 * np.log(np.maximum(v, 1e-9) / 0.5 + 1) / np.log(3))
def base4(phase):
    # phase: 0 = both halves lit, 1 = gamma lit, 2 = log lit
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 110, 80, 810, 470
    plot_frame(dr, x0, y0, x1, y1)
    dr.text((x0 - 6, y0 - 46), "HLG — Hybrid Log-Gamma (BBC + NHK)", font=F(FB, 27), fill=FG)
    dr.text((x1 - 150, y1 + 14), "Scene light →", font=F(FR, 23), fill=MUT)
    xs = np.linspace(0, 1, 240)
    ys = hlg_curve(xs)
    for seg, col in ((0, ACC), (1, CYAN)):
        m = xs < 0.5 if seg == 0 else xs >= 0.5
        pts = [(x0 + v * (x1 - x0), y1 - float(y) * (y1 - y0)) for v, y in zip(xs[m], ys[m])]
        lit = (phase == 0) or (phase == seg + 1)
        c = col if lit else (90, 90, 98)
        if len(pts) > 1: dr.line(pts, fill=c, width=7 if lit else 4)
    mid = x0 + 0.5 * (x1 - x0)
    dr.line([mid, y0, mid, y1], fill=(120, 120, 128), width=2)
    dr.text((130, 520), "Shadows — gamma curve", font=F(FB, 28), fill=ACC_TXT)
    dr.text((130, 562), "The SDR shape — old displays still read it", font=F(FR, 24), fill=MUT)
    dr.text((700, 520), "Highlights — log curve", font=F(FB, 28), fill=CYAN)
    dr.text((700, 562), "Room for very bright light", font=F(FR, 24), fill=MUT)
    dr.rounded_rectangle([830, 130, 1210, 196], 12, outline=GREEN, width=3)
    dr.text((856, 148), "✓ Backward compatible", font=F(FB, 25), fill=GREEN)
    dr.text((830, 224), "HLG format: BT.2020\nprimaries · 10-bit", font=F(FR, 25), fill=FG)
    return im
def frame4(t):
    idx = active(4, t)
    phase = 0 if idx < 2 else (1 if idx == 2 else (2 if idx == 3 else 0))
    im = base(f"4-{phase}", lambda: base4(phase)); dr = ImageDraw.Draw(im)
    return im

# ---------------------------------------------------------------- beat 5
SCENES = [(255, 180, 60), (90, 160, 255), (240, 240, 235), (70, 200, 120), (200, 90, 200), (255, 120, 80)]
SCENE_NITS = [820, 340, 990, 460, 610, 880]
def filmstrip(dr, y, label):
    dr.text((90, y - 54), label, font=F(FB, 26), fill=FG)
    for i, c in enumerate(SCENES):
        x = 90 + i * 183
        dr.rectangle([x, y, x + 163, y + 100], fill=c, outline=(200, 200, 205), width=3)
        for hx in range(x + 12, x + 152, 28):
            dr.rectangle([hx, y - 14, hx + 14, y - 4], fill=(60, 60, 66))
            dr.rectangle([hx, y + 104, hx + 14, y + 114], fill=(60, 60, 66))
def base5():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    filmstrip(dr, 130, "The film — six scenes, very different brightness")
    dr.rounded_rectangle([90, 296, 1188, 384], 12, outline=(150, 150, 158), width=3)
    dr.text((114, 308), "HDR10 — static metadata, set once for the whole film", font=F(FB, 26), fill=FG)
    dr.text((114, 342), "ST 2086 mastering display · MaxCLL · MaxFALL", font=F(FR, 23), fill=MUT)
    dr.text((90, 416), "HDR10+ / Dolby Vision — dynamic, per scene:", font=F(FB, 26), fill=ACC_TXT)
    for i in range(6):
        x = 90 + i * 183
        dr.rounded_rectangle([x, 470, x + 163, 556], 10, outline=(90, 90, 98), width=2)
        dr.text((x + 14, 486), f"Scene {i + 1}", font=F(FB, 23), fill=FG)
        dr.text((x + 14, 518), f"{SCENE_NITS[i]} nits", font=F(FB, 23), fill=(200, 200, 205))
    dr.text((90, 622), "Each display tone-maps with full information — not one average guess", font=F(FB, 26), fill=FG)
    return im
def frame5(t):
    im = base(5, base5); dr = ImageDraw.Draw(im)
    idx = active(5, t)
    if idx >= 4:
        # playhead sweep: demonstrates the metadata updating scene by scene
        w0, w1 = WIN[5][4]
        ph = (((t - w0) / (w1 - w0)) * 2) % 1.0
        px = 90 + ph * 1098
        act = min(5, int(ph * 6)); x = 90 + act * 183
        dr.rounded_rectangle([x, 470, x + 163, 556], 10, outline=ACC, width=3)
        dr.text((x + 14, 518), f"{SCENE_NITS[act]} nits", font=F(FB, 23), fill=ACC_TXT)
        dr.line([px, 452, px, 580], fill=(255, 255, 255), width=4)
        dr.polygon([(px - 9, 440), (px + 9, 440), (px, 454)], fill=(255, 255, 255))
    return im

# ---------------------------------------------------------------- beat 6
def base6():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    dr.text((90, 56), "2014 — the first HDR format", font=F(FB, 34), fill=ACC_TXT)
    x0, bw = 90, 640
    dr.text((90, 140), "Dual-layer delivery", font=F(FB, 27), fill=FG)
    base = np.tile(np.linspace(40, 150, bw).astype(np.uint8)[None, :], (110, 1))
    im.paste(Image.fromarray(np.stack([base] * 3, -1)), (x0, 190)); dr = ImageDraw.Draw(im)
    dr.rectangle([x0, 190, x0 + bw, 300], outline=(150, 150, 158), width=3)
    dr.text((x0 + 16, 228), "Base layer — a complete picture", font=F(FB, 24), fill=FG)
    enh = np.tile(np.linspace(120, 255, bw).astype(np.uint8)[None, :], (110, 1))
    rgb = np.stack([enh, (enh * 0.85).astype(np.uint8), (enh * 0.5).astype(np.uint8)], -1)
    im.paste(Image.fromarray(rgb), (x0, 330)); dr = ImageDraw.Draw(im)
    dr.rectangle([x0, 330, x0 + bw, 440], outline=ACC, width=3)
    dr.text((x0 + 16, 368), "Enhancement layer — restores full quality", font=F(FB, 24), fill=(20, 16, 8))
    dr.text((790, 190), "Dynamic metadata:", font=F(FB, 27), fill=FG)
    dr.text((790, 232), "Per shot, per frame —", font=F(FR, 26), fill=MUT)
    dr.text((790, 268), "Tuned to your display", font=F(FR, 26), fill=MUT)
    y = 520; dr.text((90, y - 42), "Mastering gamut — DCI-P3 coverage", font=F(FB, 26), fill=FG)
    dr.rectangle([90, y, 1090, y + 58], outline=(90, 90, 98), width=3)
    dr.rectangle([93, y + 3, 93 + int(994 * 99.0 / 100), y + 55], fill=CYAN)
    dr.text((1110, y + 10), "99%", font=F(FB, 31), fill=CYAN)
    dr.text((90, y + 84), "At least 99% of DCI-P3 — required for Dolby Vision mastering", font=F(FR, 24), fill=MUT)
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
    still_t = 0.45 * D
    for k in range(nfr):
        tt = k / FPS; im = fn(tt)
        if abs(tt - still_t) < 1 / FPS: im.save(os.path.join(STILLS, f"beat{beat}.png"))
        proc.stdin.write(im.tobytes())
    proc.stdin.close(); proc.wait()
    assert proc.returncode == 0, f"ffmpeg failed beat {beat}"
    print("clip", out, f"{D:.2f}s")
print("ALL LANDSCAPE CLIPS DONE")
