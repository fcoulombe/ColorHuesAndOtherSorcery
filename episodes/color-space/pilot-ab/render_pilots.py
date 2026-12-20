#!/usr/bin/env python3
"""A/B PILOTS for Episode 5 (owner A/B test, Nov 29, 2026) — PILOT ONLY.
Nothing here touches production clips/panels/build files; all outputs
live in pilot-ab/.

Pilot A (beat 2, Color Gamut): a real photo's pixels lift off the photo
and accumulate as a point cloud on the filled spectral locus, plotted at
their true chromaticities. The photo is interpreted as a wide-gamut
(Rec. 2020) image — the standard gamut-demo construction — so its most
saturated cyans/greens/reds genuinely land outside the sRGB triangle;
dot colours are the photo's own displayed colours. The sRGB triangle
draws on the narration's "we draw the gamut as a triangle" (10.50 s);
outside dots are ringed/pulsed on "Every point outside" (20.96 s); an
x/y probe lands on "its x and y on the diagram" (29.15 / 29.70 s).
All timings are ASR word onsets (pilot-ab/asr-onsets.json), segment
timeline (narration atempo 0.92 already divided out).

Pilot B (beat 3, Spectral locus): the CIE xyY colour solid rendered in
3D (orthographic projection, rings scaled about D65, top face = the
episode's own filled-locus patch warped by the exact affine of the
projection), slowly rotating while the narration names the locus; a
slice plane descends, the solid flattens (height -> 0, rings -> full
scale, camera -> top-down) landing exactly on the episode's flat
diagram geometry P(x,y) = (300+640x, 640-640y); then the production
beat-3 staging runs: wavelength trace + nm readout on the curved-edge
sentence, purple line + label on the straight-edge sentence, sRGB
triangle on "every gamut triangle lives inside" (26.89 s).

Frames are streamed to ffmpeg (image2pipe) — true unique-frame 30 fps,
full segment length, no frame files on disk.
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from matplotlib.path import Path

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.dirname(HERE)
W, H = 1280, 720
BG = (16, 16, 20); FG = (240, 240, 235); MUT = (175, 175, 170); ACC = (255, 128, 0)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)

LOCUS = [(0.174,0.005),(0.173,0.005),(0.171,0.005),(0.164,0.011),(0.157,0.018),(0.144,0.030),(0.124,0.058),(0.091,0.133),(0.045,0.295),(0.008,0.538),(0.014,0.750),(0.074,0.834),(0.155,0.806),(0.230,0.754),(0.302,0.692),(0.373,0.625),(0.444,0.555),(0.513,0.487),(0.575,0.424),(0.627,0.373),(0.665,0.335),(0.691,0.308),(0.707,0.293),(0.726,0.274),(0.735,0.265)]
WL = [380,400,420,440,450,460,470,480,490,500,510,520,530,540,550,560,570,580,590,600,610,620,630,650,700]
SRGB = [(0.640,0.330),(0.300,0.600),(0.150,0.060)]
D65 = (0.3127, 0.3290)
OX, OY, SC = 300, 640, 640
def P(x, y): return (OX + x * SC, OY - y * SC)

def xy2rgb(x, y):
    if y < 1e-6: return (0, 0, 0)
    X = x / y; Y = 1.0; Z = (1 - x - y) / y
    r = 3.2406*X - 1.5372*Y - 0.4986*Z; g = -0.9689*X + 1.8758*Y + 0.0415*Z; b = 0.0557*X - 0.2040*Y + 1.0570*Z
    m = max(r, g, b, 1e-6); r, g, b = r/m, g/m, b/m
    return tuple(int(255 * max(0.0, c) ** (1/2.2)) for c in (r, g, b))

def base_chroma():
    cache = os.path.join(HERE, "chroma-base.png")
    if os.path.exists(cache):
        return Image.open(cache).convert("RGB")
    arr = np.zeros((H, W, 3), dtype=np.uint8); arr[:] = BG
    path = Path(LOCUS); xs = np.arange(W); gx = (xs - OX) / SC
    for j in range(H):
        yy = (OY - j) / SC
        pts = np.column_stack([gx, np.full_like(gx.astype(float), yy)])
        inside = path.contains_points(pts)
        for i in np.where(inside)[0]: arr[j, i] = xy2rgb(gx[i], yy)
    im = Image.fromarray(arr); im.save(cache); return im
BASE = base_chroma()

def header(im, text, t):
    if t >= 3.2: return im
    a = 1.0 if t < 2.6 else max(0.0, (3.2 - t) / 0.6)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    box = Image.new("RGBA", (W, 92), (0, 0, 0, int(200 * a)))
    ov.paste(box, (0, 24))
    td = ImageDraw.Draw(ov)
    td.text((36, 44), text, font=F(FB, 44), fill=(255, 128, 0, int(255 * a)))
    return Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")

def ease(u):
    u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)

def tri_pts(tri): return [P(x, y) for x, y in tri]
def draw_tri(dr, tri, col, width=5, frac=1.0, dots=True):
    pts = tri_pts(tri); pts = pts + [pts[0]]
    segs = []; total = 0
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0]-a[0], b[1]-a[1]); segs.append((a, b, L)); total += L
    target = total * frac; done = 0
    for a, b, L in segs:
        if done >= target: break
        f = min(1.0, (target - done) / L)
        e = (a[0] + (b[0]-a[0]) * f, a[1] + (b[1]-a[1]) * f)
        dr.line([a, e], fill=col, width=width); done += L
    if dots and frac >= 1.0:
        for (px, py), c in zip(tri_pts(tri), [(255,70,60),(80,255,120),(90,140,255)]):
            dr.ellipse([px-11, py-11, px+11, py+11], fill=c, outline=(255,255,255), width=3)
def labels_rgb(dr, tri):
    for (x, y), lab in zip(tri, ["R", "G", "B"]):
        px, py = P(x, y); dr.text((px + 16, py - 14), lab, font=F(FB, 26), fill=FG)

TEST_TIMES = None  # set to a list of seconds to render stills instead of video
def stream_frames(draw_fn, dur, out, tag):
    if TEST_TIMES is not None:
        for tt in TEST_TIMES:
            im = draw_fn(tt)
            p = os.path.join(HERE, f"test-{tag}-{tt:.1f}s.png")
            im.save(p); print("test frame", p)
        return
    n = int(math.ceil(dur * 30)) + 2
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe",
                          "-framerate", "30", "-i", "-", "-an",
                          "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
                          "-crf", "17", out], stdin=subprocess.PIPE)
    for k in range(n):
        im = draw_fn(k / 30.0)
        im.save(p.stdin, "PNG")
        if k % 300 == 0: print(f"{tag} frame {k}/{n}", flush=True)
    p.stdin.close(); p.wait()
    print("clip done", out)

# =====================================================================
# PILOT A — beat 2: photo pixel-cloud
# =====================================================================
DUR_A = 28.992 / 0.92
PHOTO_RECT = (745, 168, 500, 333)  # x, y, w, h on the 1280x720 stage

def prepare_dots():
    cache = os.path.join(HERE, "dots.npz")
    if os.path.exists(cache):
        z = np.load(cache); return z["sx"], z["sy"], z["ex"], z["ey"], z["col"], z["inside"]
    photo = Image.open(os.path.join(HERE, "photo-market.png")).convert("RGB")
    gw, gh = 170, 114  # ~19k samples -> subsample to ~11000
    small = photo.resize((gw, gh), Image.LANCZOS)
    px = np.asarray(small).astype(np.float64) / 255.0
    lin = np.where(px <= 0.04045, px / 12.92, ((px + 0.055) / 1.055) ** 2.4)
    R, G, B = lin[..., 0], lin[..., 1], lin[..., 2]
    # Rec. 2020 -> XYZ (D65): the photo read as a wide-gamut image
    X = 0.636958*R + 0.144617*G + 0.168881*B
    Y = 0.262700*R + 0.677998*G + 0.059302*B
    Z = 0.000000*R + 0.028073*G + 1.060985*B
    S = X + Y + Z; S[S < 1e-9] = 1e-9
    xs, ys = X / S, Y / S
    tri = Path(SRGB); locus = Path(LOCUS)
    pts = np.column_stack([xs.ravel(), ys.ravel()])
    inside = tri.contains_points(pts)
    in_locus = locus.contains_points(pts)
    cols = (np.asarray(small).reshape(-1, 3)).astype(np.uint8)
    keep = in_locus & (cols.max(axis=1) > 40)
    idx = np.where(keep)[0]
    rng = np.random.default_rng(7)
    if len(idx) > 11000: idx = rng.choice(idx, 11000, replace=False)
    exy = pts[idx]; ecol = cols[idx]; eins = inside[idx]
    # brightness lift so the dots read against the bright locus fill
    ecol = (255.0 * (ecol.astype(np.float64) / 255.0) ** 0.72).astype(np.uint8)
    gx = (idx % gw) / (gw - 1); gy = (idx // gw) / (gh - 1)
    sx = PHOTO_RECT[0] + gx * PHOTO_RECT[2]; sy = PHOTO_RECT[1] + gy * PHOTO_RECT[3]
    ex = OX + exy[:, 0] * SC; ey = OY - exy[:, 1] * SC
    np.savez(cache, sx=sx, sy=sy, ex=ex, ey=ey, col=ecol, inside=eins)
    return sx, sy, ex, ey, ecol, eins

def pilot_a():
    sx, sy, ex, ey, col, inside = prepare_dots()
    col_out = np.clip(col.astype(np.float64) * 1.4, 0, 255).astype(np.uint8)
    N = len(sx)
    rng = np.random.default_rng(11)
    order = rng.random(N)
    t0 = 5.28 + 10.6 * (order ** 0.85)          # stream window 5.28 -> ~15.9 (photo gone before the mix bars at 16.70)
    flight = 0.85
    arc = rng.uniform(14, 46, N) * rng.choice([-1, 1], N)
    landed = np.zeros((H, W, 3), dtype=np.uint8)
    stamped = np.zeros(N, dtype=bool)
    photo_full = Image.open(os.path.join(HERE, "photo-market.png")).convert("RGB").resize((PHOTO_RECT[2], PHOTO_RECT[3]), Image.LANCZOS)
    mix_pt = P(0.38, 0.36)
    def stamp(arr, x, y, c, r=2):
        xi, yi = int(round(x)), int(round(y))
        x0, x1 = max(0, xi-r), min(W, xi+r+1); y0, y1 = max(0, yi-r), min(H, yi+r+1)
        if x1 > x0 and y1 > y0: arr[y0:y1, x0:x1] = c
    def draw(t):
        im = BASE.copy()
        # photo: in by 2.4 s, fades as its pixels leave
        flown = float(np.mean(t > t0 + flight)) if t > 5.0 else 0.0
        if t > 0.7 and flown < 0.99:
            a = ease((t - 0.7) / 1.7) * (1.0 - ease(flown / 0.98))
            if a > 0.02:
                ph = photo_full.copy()
                if a < 1.0:
                    black = Image.new("RGB", ph.size, BG)
                    ph = Image.blend(black, ph, a)
                im.paste(ph, (PHOTO_RECT[0], PHOTO_RECT[1]))
                dr0 = ImageDraw.Draw(im)
                dr0.rectangle([PHOTO_RECT[0]-2, PHOTO_RECT[1]-2, PHOTO_RECT[0]+PHOTO_RECT[2]+2, PHOTO_RECT[1]+PHOTO_RECT[3]+2], outline=(120,120,128), width=2)
                if t < 12.0:
                    dr0.text((PHOTO_RECT[0], PHOTO_RECT[1] + PHOTO_RECT[3] + 14), "One photo — every colour in it", font=F(FR, 25), fill=MUT)
        # stamp newly landed dots into the persistent layer
        new = (t >= t0 + flight) & ~stamped
        for i in np.where(new)[0]:
            stamp(landed, ex[i], ey[i], col[i]); stamped[i] = True
        lay = Image.fromarray(landed)
        mask = Image.fromarray((landed.max(axis=2) > 0).astype(np.uint8) * 255)
        im.paste(lay, (0, 0), mask)
        dr = ImageDraw.Draw(im, "RGBA")
        # in-flight dots
        fly = (t >= t0) & (t < t0 + flight)
        for i in np.where(fly)[0]:
            u = ease((t - t0[i]) / flight)
            mx = (sx[i] + ex[i]) / 2; my = (sy[i] + ey[i]) / 2 - arc[i]
            x = (1-u)*(1-u)*sx[i] + 2*(1-u)*u*mx + u*u*ex[i]
            y = (1-u)*(1-u)*sy[i] + 2*(1-u)*u*my + u*u*ey[i]
            c = tuple(int(v) for v in col[i])
            dr.ellipse([x-2.5, y-2.5, x+2.5, y+2.5], fill=c)
        # sRGB triangle on the narration's cue (10.50 -> 12.94)
        if t >= 10.50:
            draw_tri(dr, SRGB, (255, 255, 255), 6, frac=min(1, (t - 10.50) / 2.44))
            if t >= 12.94: labels_rgb(dr, SRGB)
        # S4: mix point + R/G/B bars (16.70 -> 20.9)
        if 16.70 <= t < 20.96:
            ang = (t - 16.70) * 1.5
            wts = [0.33 + 0.3 * math.cos(ang), 0.33 + 0.3 * math.sin(ang), 0.34 - 0.3 * math.sin(ang)]
            dr.ellipse([mix_pt[0]-13, mix_pt[1]-13, mix_pt[0]+13, mix_pt[1]+13], fill=(255, 210, 60), outline=(0, 0, 0), width=3)
            dr.text((760, 180), "Any color inside = a mix", font=F(FB, 30), fill=FG)
            for i, (lab, c, v) in enumerate([("R", (255,70,60), wts[0]), ("G", (80,255,120), wts[1]), ("B", (90,140,255), wts[2])]):
                y = 250 + i * 70
                dr.text((760, y), lab, font=F(FB, 28), fill=c)
                dr.rectangle([820, y+4, 820 + max(4, v * 340), y+30], fill=c)
        # S5: outside dots ringed + pulsing (from 20.96)
        # S5: outside dots treated distinctly (from 20.96): the inside
        # of the triangle is veiled down and the outside dots light up
        # in their own colours, pulsing — no rings (they merged into a
        # white band where the wide-gamut cloud hugs the edges).
        if t >= 20.96:
            dr.polygon(tri_pts(SRGB), fill=(10, 10, 14, 115))
            out_idx = np.where(~inside)[0]
            if t < 24.13:
                pulse = 0.5 + 0.5 * math.sin((t - 20.96) * 4.2)
                r = 2.7 + 0.8 * pulse
            else:
                r = 3.0
            for i in out_idx:
                c = tuple(int(v) for v in col_out[i])
                dr.ellipse([ex[i]-r, ey[i]-r, ex[i]+r, ey[i]+r], fill=c)
            # keep the triangle + labels crisp on top
            draw_tri(dr, SRGB, (255, 255, 255), 5, frac=1.0, dots=True)
            labels_rgb(dr, SRGB)
            dr.text((760, 480), "Outside the triangle = out of gamut", font=F(FR, 26), fill=(255, 190, 170))
        # S6: x/y probe (point at 25.72 "locate", x at 29.15, y at 29.70)
        if t >= 25.72:
            px, py = mix_pt
            dr.ellipse([px-13, py-13, px+13, py+13], fill=(255, 210, 60), outline=(0, 0, 0), width=3)
            if t >= 29.15:
                for yy in range(int(py) + 18, 664, 14):
                    dr.line([px, yy, px, min(yy + 7, 664)], fill=(255, 210, 60), width=3)
                dr.text((px - 52, 672), "x = 0.38", font=F(FB, 27), fill=(255, 210, 60))
            if t >= 29.70:
                for xx in range(66, int(px) - 18, 14):
                    dr.line([xx, py, min(xx + 7, int(px) - 18), py], fill=(255, 210, 60), width=3)
                dr.text((66, py - 44), "y = 0.36", font=F(FB, 27), fill=(255, 210, 60))
        dr.text((60, 660), "CIE 1931 chromaticity — x →, y ↑", font=F(FR, 22), fill=MUT)
        return header(im, "Color Gamut", t)
    stream_frames(draw, DUR_A, os.path.join(HERE, "pilotA-beat2-clip.mp4"), "A")

# =====================================================================
# PILOT B — beat 3: 3D xyY solid -> slice -> flat shoehorn
# =====================================================================
DUR_B = 29.28 / 0.92
ZH = 0.55
CX3, CY3 = 0.37, 0.42
SCX, SCY = OX + CX3 * SC, OY - (1 - CY3) * SC  # screen centre so top-down == P()
RING_T = [0.05, 0.15, 0.26, 0.37, 0.48, 0.59, 0.70, 0.80, 0.89, 0.96, 1.0]

def _patch():
    """Filled-locus patch: x in [0, 0.8], y in [0, 0.9] at SC px/unit,
    RGBA with alpha inside the locus (same pixels as BASE)."""
    x0, y0 = int(OX), int(OY - 0.9 * SC)
    crop = BASE.crop((x0, y0, int(OX + 0.8 * SC), OY)).convert("RGBA")
    path = Path(LOCUS)
    pw, ph = crop.size
    gx = np.arange(pw) / SC
    alpha = np.zeros((ph, pw), dtype=np.uint8)
    for j in range(ph):
        yy = 0.9 - j / SC
        inside = path.contains_points(np.column_stack([gx, np.full(pw, yy)]))
        alpha[j, inside] = 255
    crop.putalpha(Image.fromarray(alpha))
    return crop
PATCH = _patch()

def proj(x, y, z, A, E, cx, cy, s):
    """Orthographic projection; at A=0, E=90deg, s=SC and the matching
    centre this is exactly P(x,y) for z=0 points (the flat diagram)."""
    dx, dy = x - CX3, y - CY3
    ca, sa = math.cos(A), math.sin(A)
    rx, ry = dx * ca - dy * sa, dx * sa + dy * ca
    se, ce = math.sin(E), math.cos(E)
    sx = cx + rx * s
    sy = cy - (ry * se + z * ce) * s
    depth = ry * ce - z * se
    return sx, sy, depth

def solid_frame(t):
    """The 3D phase + flatten morph. Returns a PIL frame."""
    # staging: rotate 0 -> 8.6; slice plane 8.7 -> 10.3; flatten 10.2 -> 13.6
    if t < 8.6:
        A = math.radians(-32 + 74 * ease(t / 8.6)); E = math.radians(27); flat = 0.0
    elif t < 10.2:
        A = math.radians(42 - 10 * ease((t - 8.6) / 1.6)); E = math.radians(27); flat = 0.0
    else:
        u = ease((t - 10.2) / 3.4); flat = u
        A = math.radians(32 * (1 - u)); E = math.radians(27 + 63 * u)
    # view: smaller + lower while 3D (the full-height solid would clip
    # the frame top), easing into exact registration with P() as it
    # flattens — the centre formula keeps every scale registered.
    s_v = 470 + (SC - 470) * flat
    cx_v = OX + CX3 * s_v; cy_v = OY - CY3 * s_v
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im, "RGBA")
    # rings: scale s(tt) -> 1 and z -> 0 as flat -> 1
    rings = []
    for tt in RING_T:
        s = tt ** 0.85; s = s + (1 - s) * flat
        z = tt * ZH * (1 - flat)
        ring = []
        for (x, y) in LOCUS:
            wx = D65[0] + (x - D65[0]) * s; wy = D65[1] + (y - D65[1]) * s
            ring.append(proj(wx, wy, z, A, E, cx_v, cy_v, s_v))
        rings.append((tt, ring))
    # side faces, painter far -> near
    faces = []
    for k in range(len(rings) - 1):
        t0_, r0 = rings[k]; t1_, r1 = rings[k + 1]
        for i in range(len(LOCUS)):
            j = (i + 1) % len(LOCUS)
            quad = [r0[i], r0[j], r1[j], r1[i]]
            dep = sum(q[2] for q in quad) / 4
            mx = (LOCUS[i][0] + LOCUS[j][0]) / 2; my = (LOCUS[i][1] + LOCUS[j][1]) / 2
            c = xy2rgb(mx, my)
            f = 0.16 + 0.84 * t1_
            col = tuple(int(v * f) for v in c)
            faces.append((dep, quad, col))
    faces.sort(key=lambda f: f[0])
    for dep, quad, col in faces:
        dr.polygon([(q[0], q[1]) for q in quad], fill=col + (255,))
    # slice plane while it descends (8.7 -> 10.3)
    if 8.7 <= t < 10.4:
        u = ease((t - 8.7) / 1.6); zp = ZH * (1 - 0.55 * u)
        ringp = [proj(x, y, zp, A, E, cx_v, cy_v, s_v) for (x, y) in LOCUS]
        dr.line([(q[0], q[1]) for q in ringp] + [(ringp[0][0], ringp[0][1])], fill=(255, 255, 255, 190), width=3, joint="curve")
    # top face: affine-warp the locus patch by the projection's xy-plane map
    zt = ZH * (1 - flat)
    p00 = proj(0.0, 0.0, zt, A, E, cx_v, cy_v, s_v); p10 = proj(0.8, 0.0, zt, A, E, cx_v, cy_v, s_v); p01 = proj(0.0, 0.9, zt, A, E, cx_v, cy_v, s_v)
    # patch pixel (i, j) <-> xy (i/SC, 0.9 - j/SC); screen is affine in xy:
    # S(x,y) = p00 + x*(p10-p00)/0.8 + y*(p01-p00)/0.9  -> build inverse for PIL
    ax, ay = (p10[0] - p00[0]) / 0.8, (p10[1] - p00[1]) / 0.8
    bx, by = (p01[0] - p00[0]) / 0.9, (p01[1] - p00[1]) / 0.9
    det = ax * by - ay * bx
    if abs(det) > 1e-9:
        # screen = p00 + x*(ax,ay) + y*(bx,by);  invert:
        # x = ( by*(sx-p00x) - bx*(sy-p00y) ) / det
        # y = ( -ay*(sx-p00x) + ax*(sy-p00y) ) / det
        # patch pixel: i = x*SC, j = (0.9 - y)*SC
        # PIL AFFINE maps output (sx, sy) -> input (i, j):
        c0 = SC * by / det
        c1 = -SC * bx / det
        c2 = SC * (-by * p00[0] + bx * p00[1]) / det
        c3 = SC * ay / det
        c4 = -SC * ax / det
        c5 = 0.9 * SC + SC * (-ay * p00[0] + ax * p00[1]) / det
        warped = PATCH.transform((W, H), Image.AFFINE, (c0, c1, c2, c3, c4, c5), resample=Image.BILINEAR)
        im = Image.alpha_composite(im.convert("RGBA"), warped).convert("RGB")
        dr = ImageDraw.Draw(im, "RGBA")
    # spectral ridge outline (top ring)
    top = rings[-1][1]
    dr.line([(q[0], q[1]) for q in top] + [(top[0][0], top[0][1])], fill=(255, 255, 255, 220), width=3, joint="curve")
    if t < 13.6:
        dr.text((60, 660), "CIE xyY colour solid — height = luminance Y", font=F(FR, 22), fill=MUT)
    return im, flat

def pilot_b():
    state = {}
    def draw(t):
        if t < 13.6:
            im, flat = solid_frame(t)
            if t >= 13.0:  # crossfade into the exact flat production frame
                u = (t - 13.0) / 0.6
                flat_im = BASE.copy()
                im = Image.blend(im, flat_im, ease(u))
            return header(im, "Spectral Locus", t)
        # ---- flat phase: production beat-3 staging on BASE ----
        im = BASE.copy(); dr = ImageDraw.Draw(im, "RGBA")
        # curved-edge trace on S4 (14.54 -> 19.9)
        n = len(LOCUS)
        if t < 19.9:
            frac = max(0.0, (t - 14.54) / 5.36)
        else:
            frac = 1.0
        m = max(2, int(n * frac))
        pts = [P(x, y) for x, y in LOCUS[:m]]
        if t >= 14.54:
            dr.line(pts, fill=(255, 255, 255), width=7, joint="curve")
            wl = WL[min(m - 1, n - 1)]
            dr.text((760, 170), f"{wl} nm", font=F(FB, 52), fill=ACC)
            dr.text((760, 240), "Pure spectral light,", font=F(FR, 28), fill=FG)
            dr.text((760, 280), "one wavelength at a time", font=F(FR, 28), fill=FG)
        if frac >= 1.0:
            dr.line([pts[-1], pts[0]], fill=(200, 120, 255), width=7)
        if t >= 20.39:
            dr.text((760, 360), "Straight edge = purples", font=F(FR, 28), fill=(200, 120, 255))
        if t >= 26.89:
            draw_tri(dr, SRGB, (255, 255, 255), 4, frac=min(1, (t - 26.89) / 2.0))
        if t >= 28.54:
            _f = F(FB, 27); _txt = "Every gamut lives inside — none fills it"
            _x = min(760, 1240 - dr.textlength(_txt, font=_f))
            dr.text((_x, 430), _txt, font=_f, fill=FG)
        dr.text((60, 660), "Spectral locus = ALL colors humans can see", font=F(FB, 24), fill=FG)
        return header(im, "Spectral Locus", t)
    stream_frames(draw, DUR_B, os.path.join(HERE, "pilotB-beat3-clip.mp4"), "B")

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "both"
    if os.environ.get("PILOT_TEST"):
        TEST_TIMES = [float(v) for v in os.environ["PILOT_TEST"].split(",")]
    if which in ("a", "both"): pilot_a()
    if which in ("b", "both"): pilot_b()
