#!/usr/bin/env python3
"""Animated diagram clip for Episode 5, Beat 5 — Remapping is geometry
(added Nov 26, 2026, companion to the Doc section "Remapping between color
spaces is geometry"). Programmatic PIL frames -> ffmpeg, 30 fps, rendered
at the FULL segment length (narration / atempo + 0.5 s headroom) so
build_umbrella.py never loops it.

Story, timed to the narration:
  A (0-15 s)   chromaticity diagram: the small (sRGB) triangle draws in,
               a gold color point pulses inside it.
  B (15-36 s)  the triangle + its interior points morph into the bigger
               (Rec. 2020) triangle — stretched, rotated, sheared; a stray
               point outside the new volume flashes, then slides to the
               nearest edge (clipped back in).
  C (36 s-end) code-value grid: an 8x8 grid over the small gamut square
               stretches over a bigger square (same codes, bigger steps);
               the gold outline of the small square stays behind — its
               colors use only a fraction of the codes; below, a smooth
               gradient progressively quantizes into visible bands.
Movement is the diagram itself; no Ken Burns. Header follows the episode
convention (topic title only, first ~3.2 s)."""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
FRAMES = os.path.join(HERE, "frames_anim", "beat5")
os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (16, 16, 20); FG = (240, 240, 235); MUT = (175, 175, 170); ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)  # in-episode text is white (owner, Nov 29, 2026: orange text removed); ACC stays for shapes only
GOLD = (255, 210, 60); RED = (255, 90, 80)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)

ATEMPO = 0.92
FPS = 30

LOCUS = [(0.174, 0.005), (0.173, 0.005), (0.171, 0.005), (0.164, 0.011), (0.157, 0.018), (0.144, 0.030), (0.124, 0.058), (0.091, 0.133), (0.045, 0.295), (0.008, 0.538), (0.014, 0.750), (0.074, 0.834), (0.155, 0.806), (0.230, 0.754), (0.302, 0.692), (0.373, 0.625), (0.444, 0.555), (0.513, 0.487), (0.575, 0.424), (0.627, 0.373), (0.665, 0.335), (0.691, 0.308), (0.707, 0.293), (0.726, 0.274), (0.735, 0.265)]
SRGB = [(0.640, 0.330), (0.300, 0.600), (0.150, 0.060)]
REC = [(0.708, 0.292), (0.170, 0.797), (0.131, 0.046)]
OX, OY, SC = 300, 640, 640
def P(x, y): return (OX + x * SC, OY - y * SC)

def xy2rgb(x, y):
    if y < 1e-6: return (0, 0, 0)
    X = x / y; Y = 1.0; Z = (1 - x - y) / y
    r = 3.2406 * X - 1.5372 * Y - 0.4986 * Z
    g = -0.9689 * X + 1.8758 * Y + 0.0415 * Z
    b = 0.0557 * X - 0.2040 * Y + 1.0570 * Z
    m = max(r, g, b, 1e-6); r, g, b = r / m, g / m, b / m
    return tuple(int(255 * max(0.0, c) ** (1 / 2.2)) for c in (r, g, b))

def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)

def header(dr, text, t):
    if t < 3.2:
        a = 1.0 if t < 2.6 else max(0.0, (3.2 - t) / 0.6)
        box = Image.new("RGBA", (W, 92), (0, 0, 0, int(200 * a)))
        tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp.paste(box, (0, 24))
        td = ImageDraw.Draw(tmp)
        td.text((36, 44), text, font=F(FB, 44), fill=ACC_TXT + (int(255 * a),))
        return tmp
    return None

def draw_poly(dr, pts, col, width=5):
    dr.line(pts + [pts[0]], fill=col, width=width, joint="curve")

def draw_tri_frac(dr, tri, col, frac, width=6):
    pts = [P(x, y) for x, y in tri] + [P(*tri[0])]
    segs = []; total = 0
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); segs.append((a, b, L)); total += L
    target = total * frac; done = 0
    for a, b, L in segs:
        if done >= target: break
        f = min(1.0, (target - done) / L)
        e = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        dr.line([a, e], fill=col, width=width); done += L
    if frac >= 1.0:
        for (px, py), c in zip([P(x, y) for x, y in tri], [(255, 70, 60), (80, 255, 120), (90, 140, 255)]):
            dr.ellipse([px - 11, py - 11, px + 11, py + 11], fill=c, outline=(255, 255, 255), width=3)

# interior points in barycentric coords (fixed identity, carried by the morph)
BARY = [(0.50, 0.30, 0.20), (0.20, 0.60, 0.20), (0.25, 0.25, 0.50), (0.60, 0.20, 0.20),
        (0.15, 0.35, 0.50), (0.40, 0.45, 0.15), (0.33, 0.33, 0.34), (0.10, 0.70, 0.20),
        (0.70, 0.15, 0.15), (0.20, 0.20, 0.60), (0.45, 0.15, 0.40), (0.15, 0.50, 0.35)]
def bary_xy(tri, b):
    return tuple(sum(bi * v[i] for bi, v in zip(b, tri)) for i in range(2))
# vivid fills + white outlines: xy2rgb pastels wash out against the shoehorn
PT_COLS = [(255, 64, 48), (255, 150, 40), (255, 214, 64), (150, 230, 80), (36, 205, 120),
           (32, 195, 255), (84, 124, 255), (172, 96, 255), (255, 84, 184), (240, 240, 240),
           (255, 110, 90), (96, 220, 200)]

STRAY = (0.06, 0.50)  # a color with no home in the new volume
def nearest_on_tri(xy, tri):
    best, bd = None, 1e18
    for i in range(3):
        a, b = tri[i], tri[(i + 1) % 3]
        vx, vy = b[0] - a[0], b[1] - a[1]
        u = ((xy[0] - a[0]) * vx + (xy[1] - a[1]) * vy) / (vx * vx + vy * vy)
        u = min(1.0, max(0.0, u))
        q = (a[0] + u * vx, a[1] + u * vy)
        d = (xy[0] - q[0]) ** 2 + (xy[1] - q[1]) ** 2
        if d < bd: bd, best = d, q
    return best
STRAY_HOME = nearest_on_tri(STRAY, REC)

BASE = Image.open(os.path.join(HERE, "stills", "chroma-base.png")).convert("RGB")

def phase_ab(t):
    im = BASE.convert("RGBA")
    dr = ImageDraw.Draw(im, "RGBA")
    dr.text((60, 660), "CIE 1931 chromaticity \u2014 x \u2192, y \u2191", font=F(FR, 22), fill=MUT)
    if t < 15:
        # Phase A: small gamut draws in, gold point pulses
        draw_tri_frac(dr, SRGB, (255, 255, 255), min(1.0, t / 3))
        if t > 1:
            for (px, py), lab in zip([P(x, y) for x, y in SRGB], ["R", "G", "B"]):
                dr.text((px + 16, py - 14), lab, font=F(FB, 26), fill=FG)
        if t > 3:
            gx, gy = bary_xy(SRGB, (0.38, 0.34, 0.28))
            px, py = P(gx, gy)
            r = 13 + 3 * math.sin(t * 3.2)
            dr.ellipse([px - r, py - r, px + r, py + r], fill=GOLD, outline=(0, 0, 0), width=3)
            dr.text((760, 180), "Smaller gamut", font=F(FB, 40), fill=GOLD)
            dr.text((760, 250), "A color is a point", font=F(FR, 27), fill=FG)
            dr.text((760, 295), "A gamut is a volume \u2014", font=F(FR, 27), fill=MUT)
            dr.text((760, 333), "its shadow is a triangle", font=F(FR, 27), fill=MUT)
    else:
        # Phase B: morph small -> big, stray point clipped to the edge
        u = ease((t - 15) / 10)
        tri = [(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u) for a, b in zip(SRGB, REC)]
        draw_poly(dr, [P(x, y) for x, y in tri], (255, 255, 255), 6)
        for (px, py), c in zip([P(x, y) for x, y in tri], [(255, 70, 60), (80, 255, 120), (90, 140, 255)]):
            dr.ellipse([px - 11, py - 11, px + 11, py + 11], fill=c, outline=(255, 255, 255), width=3)
        for b, c in zip(BARY, PT_COLS):
            px, py = P(*bary_xy(tri, b))
            dr.ellipse([px - 10, py - 10, px + 10, py + 10], fill=c, outline=(255, 255, 255), width=2)
        if t < 22:
            dr.text((760, 180), "The volume is carried over:", font=F(FR, 27), fill=FG)
        else:
            dr.text((760, 180), "Bigger gamut", font=F(FB, 40), fill=ACC_TXT)
        if t > 17:
            dr.text((760, 250), "stretched \u00b7 rotated \u00b7 sheared", font=F(FR, 27), fill=FG)
        if t > 24:
            dr.text((760, 300), "Between RGB spaces, that move", font=F(FR, 27), fill=MUT)
            dr.text((760, 338), "is a 3\u00d73 matrix", font=F(FR, 27), fill=MUT)
        if t > 20:
            if t < 32:
                sx, sy = STRAY
                flash = (int(t * 4) % 2 == 0) if 28 <= t < 32 else False
                col = RED if flash else (255, 255, 255)
                r = 15 if flash else 12
                px, py = P(sx, sy)
                dr.ellipse([px - r, py - r, px + r, py + r], fill=col, outline=(0, 0, 0), width=3)
            elif t < 35.5:
                v = ease((t - 32) / 3.5)
                xy = (STRAY[0] + (STRAY_HOME[0] - STRAY[0]) * v,
                      STRAY[1] + (STRAY_HOME[1] - STRAY[1]) * v)
                px, py = P(*xy)
                dr.ellipse([px - 12, py - 12, px + 12, py + 12], fill=GOLD, outline=(0, 0, 0), width=3)
            else:
                px, py = P(*STRAY_HOME)
                dr.ellipse([px - 12, py - 12, px + 12, py + 12], fill=GOLD, outline=(0, 0, 0), width=3)
            if 28 <= t < 32:
                dr.text((760, 400), "Outside the new volume", font=F(FB, 28), fill=RED)
            elif t >= 32:
                dr.text((760, 400), "Clipped back to the edge", font=F(FB, 28), fill=ACC_TXT)
    return im

# Phase C: code grid + gradient banding (plain background)
GX, GY, GS0, GS1, CELLS = 110, 120, 340, 470, 8
def gradient_strip(levels):
    wdt, hgt = 1060, 55
    v = np.linspace(0.0, 1.0, wdt)
    if levels < 256:
        q = np.floor(v * levels) / (levels - 1)
    else:
        q = v
    c0 = np.array([20, 24, 70], dtype=float); c1 = np.array([150, 205, 255], dtype=float)
    arr = (c0[None, None, :] + (c1 - c0)[None, None, :] * q[None, :, None]).astype(np.uint8)
    return Image.fromarray(np.repeat(arr, hgt, axis=0), "RGB")

def phase_c(t):
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im, "RGBA")
    u2 = ease((t - 42) / 12)          # grid stretch 42-54 s
    size = GS0 + (GS1 - GS0) * u2
    # gold outline of the original (small) square stays behind
    dash = 14
    x0, y0 = GX, GY
    for x in range(x0, x0 + GS0, dash * 2):
        dr.line([x, y0, min(x + dash, x0 + GS0), y0], fill=GOLD, width=3)
        dr.line([x, y0 + GS0, min(x + dash, x0 + GS0), y0 + GS0], fill=GOLD, width=3)
    for y in range(y0, y0 + GS0, dash * 2):
        dr.line([x0, y, x0, min(y + dash, y0 + GS0)], fill=GOLD, width=3)
        dr.line([x0 + GS0, y, x0 + GS0, min(y + dash, y0 + GS0)], fill=GOLD, width=3)
    dr.text((x0, y0 - 34), "The small gamut's colors fill only this much", font=F(FB, 24), fill=GOLD)
    # the stretched grid itself (same 8x8 codes over the bigger square)
    step = size / CELLS
    for i in range(CELLS + 1):
        gx = x0 + i * step; gy = y0 + i * step
        dr.line([gx, y0, gx, y0 + size], fill=(95, 95, 108), width=2)
        dr.line([x0, gy, x0 + size, gy], fill=(95, 95, 108), width=2)
    dr.rectangle([x0, y0, x0 + size, y0 + size], outline=(255, 255, 255), width=4)
    # gradient strip: smooth, then quantizes into bands 50-62 s
    if t < 50:
        levels = 256
    else:
        u3 = ease((t - 50) / 12)
        levels = max(9, int(256 * (9 / 256) ** u3))
    strip = gradient_strip(levels)
    im.paste(strip, (110, 615))
    dr.rectangle([110, 615, 1170, 670], outline=(120, 120, 130), width=2)
    dr.text((600, 584), "The gradient:", font=F(FR, 22), fill=MUT)
    # right rail captions
    dr.text((760, 180), "Code values are a grid", font=F(FB, 30), fill=FG)
    dr.text((760, 240), "8 bits = 256 steps per axis", font=F(FR, 27), fill=MUT)
    if t > 44:
        dr.text((760, 320), "Same grid \u2014 bigger volume", font=F(FB, 28), fill=ACC_TXT)
        dr.text((760, 365), "Each step covers more color", font=F(FR, 27), fill=FG)
    if t > 52:
        dr.text((760, 450), "Fewer bits per color", font=F(FB, 28), fill=ACC_TXT)
        dr.text((760, 495), "\u2192 coarser steps, visible banding", font=F(FR, 27), fill=FG)
    if t > 62:
        dr.text((760, 545), "Convert in 16-bit or float", font=F(FR, 27), fill=MUT)
    return im

def frame(t):
    im = phase_c(t) if t >= 36 else phase_ab(t)
    ov = header(None, "Remapping Is Geometry", t)
    if ov: im = Image.alpha_composite(im, ov)
    return im.convert("RGB")

def main():
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "json", os.path.join(HERE, "audio-umbrella", "beat5.mp3")],
                         capture_output=True, text=True)
    raw = float(json.loads(out.stdout)["format"]["duration"])
    total = raw / ATEMPO + 0.5
    n = int(round(total * FPS))
    print(f"narration {raw:.3f}s -> segment {raw / ATEMPO:.3f}s -> clip {n / FPS:.3f}s ({n} frames @ {FPS} fps)")
    for k in range(n):
        frame(k / FPS).save(os.path.join(FRAMES, f"{k:04d}.png"))
    outp = os.path.join(CLIPS, "beat5.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i",
                    os.path.join(FRAMES, "%04d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", outp], check=True)
    print("diagram clip", outp)

if __name__ == "__main__":
    main()
