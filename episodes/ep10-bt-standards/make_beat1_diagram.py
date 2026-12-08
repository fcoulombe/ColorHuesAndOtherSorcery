#!/usr/bin/env python3
"""Beat 1 visual — ITU-R Recommendations (Episode 14, BT Standards).

Programmatic animated diagram (PIL frames piped to ffmpeg), NO generated
video and NO Ken Burns: the diagram itself animates. Replaces the old
10 s "BT = broadcast television" clip (Nov 26, 2026) after beat 1's
narration was expanded to introduce the ITU-R properly, with Rec.709
and Rec.2020 as the headline examples, before the BT table beats.

Phase timing constants below are anchored to ASR-measured word onsets
(timings.json, Dec 3, 2026 — the beat-1 rewrite that opens by naming
Rec.709 / Rec.2020 / ST 2084 re-timed every phase to the new take).
Story, timed to the narration:
  A. A stack of ITU-R documents slides in ("ITU-R / RECOMMENDATIONS",
     caption: International Telecommunication Union, a UN agency); a
     shelf of Recommendation series chips appears (BS, BT, M, P, S, SM)
     and the BT chip lights up — "BT — Broadcasting (Television)".
  B. Crossfade to the CIE 1931 chromaticity diagram: a BT.709 document
     card appears and its gamut triangle traces; then a BT.2020 card
     appears and the much larger Rec.2020 triangle traces around the
     709 triangle (exact primaries from the source table, D65 marked).
  C. Both triangles hold; closing caption: the documents pin down the
     numbers, so a program made anywhere plays correctly everywhere.

Rendered to the full beat-1 segment length (narration / ATEMPO) at
30 fps so the build never loops it. Output: clips/beat1.mp4
(1280x720), h264, 30 fps, video-only — same format as the other clips.
Portrait is derived from the landscape segment by build_umbrella.py
(blurred pad), so no portrait-native clip is needed.
"""
import json
import math
import os
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from matplotlib.path import Path

HERE = os.path.dirname(os.path.abspath(__file__))
ATEMPO = 0.92
FPS = 30
W, H = 1280, 720
BG = (16, 16, 20)
FG = (240, 240, 235)
MUT = (175, 175, 170)
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)
CYAN = (0, 220, 255)
DARK = (28, 28, 34)
PAPER = (228, 225, 218)
FD = "/usr/share/fonts/truetype/dejavu"
FB = f"{FD}/DejaVuSans-Bold.ttf"
FR = f"{FD}/DejaVuSans.ttf"

LOCUS = [(0.174, 0.005), (0.173, 0.005), (0.171, 0.005), (0.164, 0.011), (0.157, 0.018), (0.144, 0.030), (0.124, 0.058), (0.091, 0.133), (0.045, 0.295), (0.008, 0.538), (0.014, 0.750), (0.074, 0.834), (0.155, 0.806), (0.230, 0.754), (0.302, 0.692), (0.373, 0.625), (0.444, 0.555), (0.513, 0.487), (0.575, 0.424), (0.627, 0.373), (0.665, 0.335), (0.691, 0.308), (0.707, 0.293), (0.726, 0.274), (0.735, 0.265)]
T709 = [(0.640, 0.330), (0.300, 0.600), (0.150, 0.060)]
T2020 = [(0.708, 0.292), (0.170, 0.797), (0.131, 0.046)]
D65 = (0.3127, 0.3290)
# plot box: chromaticity x 0..0.78, y 0..0.85 lands inside (620..1104, 121..648)
OX, OY, SC = 620, 648, 620


def P(x, y):
    return (OX + x * SC, OY - y * SC)


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def ease(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def blend(c1, c2, m):
    return tuple(int(round(a + (b - a) * m)) for a, b in zip(c1, c2))


def F(p, s):
    return ImageFont.truetype(p, s)


def xy2rgb_arr(x, y):
    """Vectorised version of make_clips.py's xy2rgb (same math)."""
    y = np.where(y < 1e-6, 1e-6, y)
    X = x / y
    Y = np.ones_like(x)
    Z = (1 - x - y) / y
    r = 3.2406 * X - 1.5372 * Y - 0.4986 * Z
    g = -0.9689 * X + 1.8758 * Y + 0.0415 * Z
    b = 0.0557 * X - 0.2040 * Y + 1.0570 * Z
    m = np.maximum(np.maximum(np.maximum(r, g), b), 1e-6)
    r, g, b = r / m, g / m, b / m
    out = np.stack([r, g, b], axis=-1)
    out = np.clip(out, 0, None) ** (1 / 2.2)
    return (255 * out).astype(np.uint8)


def plot_base():
    """Full-frame image: BG + CIE 1931 locus fill inside the plot box."""
    cache = os.path.join(HERE, "stills", "beat1-chroma.png")
    if os.path.exists(cache):
        return Image.open(cache).convert("RGB")
    im = Image.new("RGB", (W, H), BG)
    x0, y1 = int(OX), int(OY)
    x1, y0 = int(OX + 0.80 * SC), int(OY - 0.87 * SC)
    xs = np.arange(x0, x1)
    ys = np.arange(y0, y1)
    gx, gy = np.meshgrid((xs - OX) / SC, (OY - ys) / SC)
    inside = Path(LOCUS).contains_points(
        np.column_stack([gx.ravel(), gy.ravel()])).reshape(gx.shape)
    rgb = xy2rgb_arr(gx, gy)
    arr = np.zeros((y1 - y0, x1 - x0, 3), dtype=np.uint8)
    arr[:] = BG
    arr[inside] = rgb[inside]
    im.paste(Image.fromarray(arr), (x0, y0))
    dr = ImageDraw.Draw(im)
    pts = [P(x, y) for x, y in LOCUS] + [P(*LOCUS[0])]
    dr.line(pts, fill=(225, 225, 230), width=2)
    dr.rectangle([OX - 6, OY - 0.87 * SC - 6, OX + 0.80 * SC + 6, OY + 6],
                 outline=(90, 90, 96), width=2)
    dr.text((OX, OY - 0.87 * SC - 34), "CIE 1931 chromaticity", font=F(FB, 22), fill=MUT)
    os.makedirs(os.path.dirname(cache), exist_ok=True)
    im.save(cache)
    return im


PLOT = None  # built lazily in main()


def text_outlined(dr, xy, text, font, fill):
    x, y = xy
    for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2)):
        dr.text((x + dx, y + dy), text, font=font, fill=(8, 8, 10))
    dr.text((x, y), text, font=font, fill=fill)


def draw_tri(dr, tri, col, width=5, frac=1.0, dots=True):
    pts = [P(x, y) for x, y in tri]
    ring = pts + [pts[0]]
    segs, total = [], 0.0
    for a, b in zip(ring, ring[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        segs.append((a, b, L))
        total += L
    target, done = total * frac, 0.0
    for a, b, L in segs:
        if done >= target:
            break
        f = min(1.0, (target - done) / L)
        e = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        dr.line([a, e], fill=col, width=width)
        done += L
    if dots and frac >= 1.0:
        for (px, py), c in zip(pts, [(255, 70, 60), (80, 255, 120), (90, 140, 255)]):
            dr.ellipse([px - 10, py - 10, px + 10, py + 10], fill=c,
                       outline=(255, 255, 255), width=3)


# ---------------- Phase A: the ITU-R and its series shelf ----------------

SERIES = [("BS", "sound"), ("BT", "television"), ("M", "mobile"),
          ("P", "propagation"), ("S", "satellite"), ("SM", "spectrum")]


def frame_a(u):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    # document stack, sliding in over the first moments
    sx = -36 * (1 - ease(u / 0.05)) if u < 0.05 else 0
    for dx, dy, col in ((28, -28, (64, 64, 74)), (14, -14, (118, 118, 128)), (0, 0, PAPER)):
        dr.rounded_rectangle([90 + dx + sx, 150 + dy, 560 + dx + sx, 510 + dy],
                             10, fill=col)
    x = 120 + sx
    dr.text((x, 182), "ITU-R", font=F(FB, 62), fill=DARK)
    dr.text((x, 262), "RECOMMENDATIONS", font=F(FB, 31), fill=DARK)
    dr.rectangle([x, 312, x + 400, 317], fill=ACC)
    for i, wdt in enumerate((380, 405, 335)):
        dr.rounded_rectangle([x, 345 + i * 36, x + wdt, 355 + i * 36], 5,
                             fill=(172, 170, 162))
    dr.text((x, 468), "RADIOCOMMUNICATION SECTOR", font=F(FR, 17), fill=(140, 138, 130))
    # right-hand captions
    a1 = ease((u - 0.185) / 0.08)
    if a1 > 0:
        dr.text((620, 196), "International", font=F(FB, 36), fill=blend(BG, FG, a1))
        dr.text((620, 240), "Telecommunication Union", font=F(FB, 36), fill=blend(BG, FG, a1))
        dr.text((620, 292), "The United Nations agency for communication technology",
                font=F(FR, 22), fill=blend(BG, MUT, a1))
    a2 = ease((u - 0.326) / 0.08)
    if a2 > 0:
        dr.text((620, 356), "ITU-R publishes Recommendations:", font=F(FB, 27),
                fill=blend(BG, FG, a2))
        dr.text((620, 396), "Formal documents — each one a series + a number",
                font=F(FR, 22), fill=blend(BG, MUT, a2))
    # series shelf
    dr.text((90, 548), "RECOMMENDATION SERIES", font=F(FR, 19), fill=MUT)
    hi = ease((u - 0.469) / 0.045)  # BT highlight as its sentence lands
    for i, (code, sub) in enumerate(SERIES):
        a = ease((u - (0.311 + i * 0.022)) / 0.05)
        if a <= 0:
            continue
        cx = 90 + i * 168
        if code == "BT":
            fill = blend((52, 52, 60), ACC, hi)
            tcol = blend(MUT, (20, 20, 24), hi)
            scol = blend((120, 120, 126), (30, 30, 34), hi)
            outl = blend((52, 52, 60), ACC, max(hi, a))
        else:
            fill = blend(BG, (52, 52, 60), a)
            tcol = blend(BG, MUT, a)
            scol = blend(BG, (120, 120, 126), a)
            outl = fill
        dr.rounded_rectangle([cx, 582, cx + 150, 642], 10, fill=fill, outline=outl, width=2)
        tw = dr.textlength(code, font=F(FB, 24))
        dr.text((cx + (150 - tw) / 2, 590), code, font=F(FB, 24), fill=tcol)
        tw = dr.textlength(sub, font=F(FR, 15))
        dr.text((cx + (150 - tw) / 2, 618), sub, font=F(FR, 15), fill=scol)
    if hi > 0:
        dr.text((620, 540), "BT — Broadcasting (Television)", font=F(FB, 27),
                fill=blend(BG, ACC_TXT, hi))
    draw_name_chips(dr, u)
    return im


# ---------------- Opening name chips (Dec 5, 2026) ----------------
# The narration opens by naming Rec.709 / Rec.2020 / ST 2084 in one
# breath (ASR onsets 2.04 / 3.76 / 5.22 s) while the screen still shows
# only the document stack — owner: names that are hard to remember must
# appear on screen as they are spoken. Three name chips stack on the
# right, one per mention (dark chip, designation in bold white, small
# caption under it, outline in the standard's own card colour), and
# clear before the ITU caption lands (u 0.185). u constants are
# seconds / segment (73.478 s); the fade-in is 0.35 s.

NAME_CHIPS = [
    (0.0278, "Rec. 709", "High-definition television", CYAN),
    (0.0512, "Rec. 2020", "Ultra high definition · wide gamut", ACC),
    (0.0710, "ST 2084", "The PQ transfer function", (150, 150, 160)),
]
CHIPS_OUT = (0.150, 0.171)  # fade out 11.0 s -> 12.6 s


def name_chip(dr, x, y, w, name, sub, edge, a):
    if a <= 0:
        return
    y = y + int((1 - ease(a)) * 10)
    dr.rounded_rectangle([x, y, x + w, y + 84], 10,
                         fill=blend(BG, (26, 26, 34), a),
                         outline=blend(BG, edge, a), width=3)
    dr.text((x + 24, y + 11), name, font=F(FB, 30), fill=blend(BG, FG, a))
    dr.text((x + 24, y + 51), sub, font=F(FR, 18), fill=blend(BG, MUT, a))


def draw_name_chips(dr, u):
    out = 1.0
    if u > CHIPS_OUT[0]:
        out = 1 - ease((u - CHIPS_OUT[0]) / (CHIPS_OUT[1] - CHIPS_OUT[0]))
    if out <= 0:
        return
    for i, (on, name, sub, edge) in enumerate(NAME_CHIPS):
        a = ease((u - on) / 0.0048) * out
        name_chip(dr, 640, 168 + i * 100, 500, name, sub, edge, a)


# ---------------- Phase B: the two headline documents ----------------

def doc_card(dr, x, y, a, number, col, tag, sub, slide, ncol=None):
    if a <= 0:
        return
    x = x - 44 * (1 - ease(a))
    fill = blend(BG, (26, 26, 34), a)
    dr.rounded_rectangle([x, y, x + 480, y + 180], 12, fill=fill,
                         outline=blend(BG, col, a), width=3)
    dr.text((x + 28, y + 18), "RECOMMENDATION", font=F(FR, 19), fill=blend(BG, MUT, a))
    dr.text((x + 28, y + 44), number, font=F(FB, 54), fill=blend(BG, ncol or col, a))
    dr.text((x + 28, y + 112), tag, font=F(FB, 27), fill=blend(BG, FG, a))
    dr.text((x + 28, y + 146), sub, font=F(FR, 21), fill=blend(BG, MUT, a))


def frame_b(u):
    im = PLOT.copy()
    dr = ImageDraw.Draw(im)
    # BT.709 card + triangle
    a1 = ease((u - 0.543) / 0.045)
    doc_card(dr, 60, 105, a1, "BT.709", CYAN, "HDTV", "High-definition television", True)
    draw_tri(dr, T709, (255, 255, 255), 5, frac=ease((u - 0.578) / 0.052))
    if u > 0.630:
        text_outlined(dr, (852, 428), "BT.709", F(FB, 24), FG)
        px, py = P(*D65)
        dr.ellipse([px - 8, py - 8, px + 8, py + 8], fill=(255, 255, 255),
                   outline=(0, 0, 0), width=3)
        text_outlined(dr, (px - 54, py - 12), "D65", F(FB, 20), FG)
    # BT.2020 card + triangle
    a2 = ease((u - 0.649) / 0.045)
    doc_card(dr, 60, 315, a2, "BT.2020", ACC, "UHDTV", "Ultra high definition · wide gamut", True, ncol=ACC_TXT)
    draw_tri(dr, T2020, CYAN, 5, frac=ease((u - 0.680) / 0.059))
    if u > 0.739:
        text_outlined(dr, (742, 128), "BT.2020", F(FB, 24), CYAN)
    # closing caption
    a3 = ease((u - 0.852) / 0.07)
    if a3 > 0:
        cap = "Not loose suggestions — they pin down the numbers everyone must agree on"
        tw = dr.textlength(cap, font=F(FR, 22))
        dr.text(((W - tw) / 2, 678), cap, font=F(FR, 22), fill=blend(BG, FG, a3))
    return im


def frame(t, total):
    u = min(t / total, 1.0)
    if u < 0.522:
        return frame_a(u)
    if u > 0.566:
        return frame_b(u)
    m = ease((u - 0.522) / 0.044)
    a = frame_a(u).convert("RGB")
    b = frame_b(u).convert("RGB")
    return Image.blend(a, b, m)


def main():
    global PLOT
    PLOT = plot_base()
    seg = dur(os.path.join(HERE, "audio-umbrella", "beat1.mp3")) / ATEMPO
    total = seg + 0.5
    n = int(math.ceil(total * FPS))
    print(f"beat 1 segment: {seg:.2f}s; rendering {n} frames at {FPS} fps")
    out = os.path.join(HERE, "clips", "beat1.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
           "-r", str(FPS), out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(n):
        p.stdin.write(frame(k / FPS, seg).tobytes())
    p.stdin.close()
    p.wait()
    if p.returncode != 0:
        raise SystemExit("ffmpeg failed")
    print("rendered", out, f"{dur(out):.2f}s")


if __name__ == "__main__":
    main()
