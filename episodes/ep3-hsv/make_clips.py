#!/usr/bin/env python3
"""Animated programmatic clips for Episode 3 — HSV — v2 visual standard
(owner feedback Nov 25, 2026): the diagram itself animates (no Ken Burns /
zoompan). A real HSV cylinder / cone / double-cone is drawn with PIL/numpy:
hue sweeps around the circumference with a live degree readout, a marker
moves radially for saturation and vertically for value, an S x V cross-
section slice is shown, and H/S/V sliders with live values drive an
updating swatch. Each beat opens with its topic header as on-screen text
(~3 s, the Doc's subheadings) and key terms / labels / values are rendered
by this code throughout (localizable — nothing is baked into generated
clips; there are no generated clips). Frames: PIL at 1280x720, drawn and
encoded at 30 fps (native 30 fps since the Nov 27, 2026 pass — visual
standard 10). Each clip is rendered at the beat's exact segment duration
(audio-umbrella length / atempo 0.92, the same basis build_umbrella.py
uses) so the build plays it exactly once, no looping.

No-progressive-reveal pass (Nov 27, 2026, visual standard 12): every
readable element is on screen from frame 1 at its final value — beat 1's
"People say: deep orange..." example line with its labelled swatch and
the "HSV CYLINDER" endpoint caption, beat 4's closing lightness
definition, and beat 6's closing line were previously gated to appear
late in their beats and are now drawn unconditionally. The remaining
motion is genuine demonstration: the cube-slices-to-cylinder morph
(beat 1), the hue sweep (beat 2), the saturation marker passes (beat 3),
the value/lightness marker travel (beat 4), the rotating, morphing
solids (beat 5) and the worked-example slider cycle (beat 6) ARE the
concepts being explained, already synced to the narration, so no
highlight rings are added — there are no static information pages in
this episode for a ring to tour.
"""
import colorsys
import json
import math
import os
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True)
os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (16, 16, 20)
FG = (240, 240, 235)
MUT = (175, 175, 170)
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)  # in-episode text is white (owner, Nov 29, 2026: orange text removed); ACC stays for shapes only
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FPS = 30
ATEMPO = 0.92


def F(p, s):
    return ImageFont.truetype(p, s)


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", path],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


SEG_DUR = {b: dur(os.path.join(HERE, "audio-umbrella", f"beat{b}.mp3")) / ATEMPO
           for b in range(1, 7)}


def hsv_arr(h, s, v):
    h = np.mod(h, 1.0)
    i = np.floor(h * 6).astype(int)
    f = h * 6 - i
    p = v * (1 - s)
    q = v * (1 - f * s)
    t = v * (1 - (1 - f) * s)
    i = i % 6
    r = np.choose(i, [v, q, p, p, t, v])
    g = np.choose(i, [t, v, v, q, p, p])
    b = np.choose(i, [p, p, t, v, v, q])
    return np.stack([r, g, b], -1)


def hsl_rgb_arr(h, s, l):
    c = (1 - np.abs(2 * l - 1)) * s
    v = l + c / 2
    sv = np.where(v <= 1e-9, 0, c / np.maximum(v, 1e-9))
    return hsv_arr(h, sv, v)


def rgb1(h, s, v):
    return tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h % 1.0, s, v))


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def _header_img(text, a):
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).rectangle([0, 24, W, 116], fill=(0, 0, 0, int(200 * a)))
    td = ImageDraw.Draw(tmp)
    size = 44
    f = F(FB, size)
    while td.textlength(text, font=f) > W - 72 and size > 24:
        size -= 2
        f = F(FB, size)
    td.text((36, 44), text, font=f, fill=(255, 255, 255, int(255 * a)))
    return tmp


def header(dr, text, t):
    """RETIRED (Nov 28, 2026): headers are no longer baked into the
    clips. They were the series outlier — a black band with orange
    left text inside the landscape clip, which shrank mid-frame in
    portrait. Titles now live in build_umbrella.py as overlay PNGs
    (landscape: brief, recreating this band's look; portrait: Ep2-style
    top banner, PERSISTENT for the whole subsection). Returning None
    here keeps every clip header-free so no portrait frame can show a
    duplicated (baked + overlay) title. _header_img is kept for
    reference only."""
    return None


def header_at(text, t, t0, dur=3.6):
    """RETIRED with header() (Nov 28, 2026): the timed "What is
    Lightness?" title is now an overlay in build_umbrella.py, timed at
    the same word-share start (SEG_DUR[4] * 28/77)."""
    return None


def compose(base, draw_fn, t, head):
    im = base.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    draw_fn(dr, im, t)
    ov = header(dr, head, t)
    if ov is not None:
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    return im


def render(idx, draw_fn, head, base=None):
    only = os.environ.get("EP3_BEATS")
    if only and str(idx) not in only.split(","):
        print("skip beat", idx)
        return
    n = int(math.ceil(SEG_DUR[idx] * FPS)) + 2
    fd = os.path.join(FRAMES, f"beat{idx}")
    os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd):
        os.remove(os.path.join(fd, old))
    b = base if base is not None else Image.new("RGB", (W, H), BG)
    for k in range(n):
        compose(b, draw_fn, k / FPS, head).save(os.path.join(fd, f"{k:04d}.png"))
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(fd, "%04d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out, f"{n} frames, {SEG_DUR[idx]:.2f}s")


# ---------------------------------------------------------------- geometry
def hue_disc_img(size):
    """HSV disc: hue clockwise from top, saturation outward, V=1 (RGBA)."""
    y, x = np.mgrid[0:size, 0:size].astype(float)
    cx = cy = size / 2
    dx, dy = x - cx, y - cy
    r = np.sqrt(dx * dx + dy * dy) / (size / 2)
    ang = np.mod(np.degrees(np.arctan2(dx, -dy)), 360) / 360.0
    rgb = hsv_arr(ang, np.clip(r, 0, 1), np.ones_like(r))
    out = np.zeros((size, size, 4), dtype=np.uint8)
    out[..., :3] = (rgb * 255).astype(np.uint8)
    out[..., 3] = (np.clip((1.0 - r) * size / 2 + 1, 0, 1) * 255).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def cylinder_body(w, hgt, hue_center=0.0):
    """Side of the HSV cylinder: front half of hues across, V top->bottom."""
    y, x = np.mgrid[0:hgt, 0:w].astype(float)
    hue = hue_center + (x / max(w - 1, 1) - 0.5) * 0.5
    v = 1 - y / max(hgt - 1, 1)
    rgb = hsv_arr(hue, np.ones_like(hue), v)
    return Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8))


def draw_cylinder(im, cx, top_y, R, hgt, hue_center=0.0, body=None, disc=None):
    """Stylised 3D HSV cylinder: squashed hue-disc top + gradient body."""
    squash = 0.34
    ry = int(R * squash)
    if body is None:
        body = cylinder_body(2 * R, hgt, hue_center)
    im.paste(body, (cx - R, top_y))
    if disc is None:
        disc = hue_disc_img(2 * R)
    top = disc.resize((2 * R, 2 * ry))
    im.paste(top, (cx - R, top_y - ry), top)
    dr = ImageDraw.Draw(im)
    dr.ellipse([cx - R, top_y - ry, cx + R, top_y + ry], outline=(225, 225, 230), width=3)
    dr.line([cx - R, top_y, cx - R, top_y + hgt], fill=(225, 225, 230), width=3)
    dr.line([cx + R, top_y, cx + R, top_y + hgt], fill=(225, 225, 230), width=3)
    dr.arc([cx - R, top_y + hgt - ry, cx + R, top_y + hgt + ry], 0, 180,
           fill=(225, 225, 230), width=3)
    return ry


def rim_point(cx, top_y, R, deg):
    """Point on the cylinder's top rim/disc for hue angle deg (0=top, cw)."""
    a = math.radians(deg)
    return (cx + R * math.sin(a), top_y - R * 0.34 * math.cos(a))


def disc_point(cx, cy, R, deg, frac=1.0):
    a = math.radians(deg)
    return (cx + R * frac * math.sin(a), cy - R * frac * math.cos(a))


HUE_NAMES = [(15, "red"), (45, "orange"), (75, "yellow"), (165, "green"),
             (195, "cyan"), (255, "blue"), (285, "violet"), (345, "magenta"),
             (361, "red")]


def hue_name(deg):
    for lim, name in HUE_NAMES:
        if deg < lim:
            return name.capitalize()
    return "Red"


def slider(dr, x, y, w, label, frac, val_text, col):
    dr.text((x, y - 6), label, font=F(FB, 30), fill=FG)
    dr.rounded_rectangle([x + 70, y, x + w, y + 22], 11, fill=(52, 52, 60))
    fw = max(22, int((w - 70) * frac))
    dr.rounded_rectangle([x + 70, y, x + 70 + fw, y + 22], 11, fill=col)
    kx = x + 70 + (w - 70) * frac
    dr.ellipse([kx - 15, y - 4, kx + 15, y + 26], fill=(255, 255, 255),
               outline=(20, 20, 24), width=3)
    dr.text((x + w + 22, y - 8), val_text, font=F(FB, 32), fill=ACC_TXT)


def swatch(dr, x, y, w, h, col, outline=(225, 225, 230)):
    dr.rounded_rectangle([x, y, x + w, y + h], 12, fill=col,
                         outline=outline, width=3)


# ---------------------------------------------------------------- beat 1
# Rework (Nov 27, 2026, owner review): the old schematic cube — three flat
# dark faces, six floating corner dots, the example point nowhere in it —
# and the rainbow outline-ring "restack" are replaced. Left: a real
# rendered RGB cube (every visible point carries its own color; the
# example point is plotted inside with construction lines). Centre: the
# transformation made explicit — the same cube stood on its black corner
# is cut into TRUE cross-section slices (planes x+y+z = const, i.e.
# constant level along the grey diagonal); the slice carrying the
# example point slides out and morphs into a disc by a radial remap that
# carries each color with it; then every disc stacks into the episode's
# HSV cylinder, the point tracked the whole way to its plotted position
# (angle = hue, radius = saturation, height = value — the same plotting
# convention beat 6 uses).
DISC_BIG = hue_disc_img(560)
BODY1 = cylinder_body(480, 330)
DISC1 = hue_disc_img(480)

EX_H, EX_S, EX_V = 30.0, 0.90, 0.62            # the example paint, as HSV
# Canonical example color (owner decision Nov 27, 2026): the stated HSV
# numbers are the source of truth and the plotted RGB is DERIVED from
# them: H 30 / S 90% / V 62% -> RGB (0.620, 0.341, 0.062). The old
# plotted triple (0.80, 0.20, 0.10) was really H 8.6 / S 88% / V 80%
# and did not convert to the stated numbers.
EX_RGB = colorsys.hsv_to_rgb(EX_H / 360.0, EX_S, EX_V)
EX_COL = tuple(int(round(c * 255)) for c in EX_RGB)

# ---- the RGB cube -------------------------------------------------------
_CUBE_C = (248, 336)
_CUBE_S = 148.0
_CUBE_TILT = 21.0
_CUBE_AZ0 = -33.0
_CORNERS = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
_EDGES = [(a, b) for a in _CORNERS for b in _CORNERS
          if a < b and sum(abs(a[i] - b[i]) for i in range(3)) == 1]
# faces as (axis, value, corners); a corner's color IS its (r, g, b)
_FACES = [
    (2, 0, ((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0))),
    (0, 1, ((1, 0, 0), (1, 0, 1), (1, 1, 1), (1, 1, 0))),
    (1, 1, ((0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1))),
    (2, 1, ((0, 0, 1), (0, 1, 1), (1, 1, 1), (1, 0, 1))),
    (0, 0, ((0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1))),
    (1, 0, ((0, 0, 0), (0, 0, 1), (1, 0, 1), (1, 0, 0))),
]


def _cube_proj(az_deg):
    az = math.radians(az_deg)
    ti = math.radians(_CUBE_TILT)
    ca, sa, ct, st = math.cos(az), math.sin(az), math.cos(ti), math.sin(ti)

    def proj(p):
        x, y, z = p[0] - 0.5, p[1] - 0.5, p[2] - 0.5
        x1 = x * ca + z * sa
        z1 = -x * sa + z * ca
        y2 = y * ct - z1 * st
        z2 = y * st + z1 * ct
        w = 1.0 / (1.0 + 0.16 * z2)
        return (_CUBE_C[0] + _CUBE_S * x1 * w,
                _CUBE_C[1] - _CUBE_S * y2 * w), z2
    return proj


def _raster_tri(arr, p0, p1, p2, c0, c1, c2):
    """Fill one triangle of a cube face. The corner colors are the
    corners' own RGB coordinates, so barycentric interpolation renders
    the face's true color gradient."""
    h, w = arr.shape[:2]
    minx = max(0, int(math.floor(min(p0[0], p1[0], p2[0]))))
    maxx = min(w - 1, int(math.ceil(max(p0[0], p1[0], p2[0]))))
    miny = max(0, int(math.floor(min(p0[1], p1[1], p2[1]))))
    maxy = min(h - 1, int(math.ceil(max(p0[1], p1[1], p2[1]))))
    if maxx < minx or maxy < miny:
        return
    ys, xs = np.mgrid[miny:maxy + 1, minx:maxx + 1].astype(float)
    xs += 0.5
    ys += 0.5
    d = ((p1[1] - p2[1]) * (p0[0] - p2[0])
         + (p2[0] - p1[0]) * (p0[1] - p2[1]))
    if abs(d) < 1e-9:
        return
    a = ((p1[1] - p2[1]) * (xs - p2[0]) + (p2[0] - p1[0]) * (ys - p2[1])) / d
    b = ((p2[1] - p0[1]) * (xs - p2[0]) + (p0[0] - p2[0]) * (ys - p2[1])) / d
    c = 1.0 - a - b
    m = (a >= -0.002) & (b >= -0.002) & (c >= -0.002)
    if not m.any():
        return
    col = (a[..., None] * np.array(c0, float)
           + b[..., None] * np.array(c1, float)
           + c[..., None] * np.array(c2, float))
    sub = arr[miny:maxy + 1, minx:maxx + 1]
    sub[m] = col[m]


_CUBE_CACHE = {}
_CUBE_BOX = None


def _cube_layer(az):
    """(image, (bx, by)) of the cube's visible faces at azimuth az,
    rendered supersampled x2 and cached on a 0.2-degree grid."""
    global _CUBE_BOX
    azq = round(az * 5) / 5.0
    if _CUBE_BOX is None:
        pts = []
        for azx in (-42.0, -24.0):
            pr = _cube_proj(azx)
            pts += [pr(c)[0] for c in _CORNERS]
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        _CUBE_BOX = (max(0, int(min(xs)) - 34), max(0, int(min(ys)) - 34),
                     int(max(xs)) + 34, int(max(ys)) + 34)
    if azq in _CUBE_CACHE:
        return _CUBE_CACHE[azq]
    bx, by, ex, ey = _CUBE_BOX
    ss = 2
    arr = np.zeros(((ey - by) * ss, (ex - bx) * ss, 3), float)
    arr[:] = np.array(BG, float) / 255.0
    proj = _cube_proj(azq)

    def sp(p):
        (sx, sy), _ = proj(p)
        return ((sx - bx) * ss, (sy - by) * ss)

    faces = []
    for ax, val, corn in _FACES:
        ctr = tuple(sum(c[i] for c in corn) / 4 for i in range(3))
        _, z2 = proj(ctr)
        if z2 > 0:
            faces.append((z2, corn))
    for _, corn in sorted(faces):
        pts = [sp(c) for c in corn]
        cols = [tuple(float(v) for v in c) for c in corn]
        _raster_tri(arr, pts[0], pts[1], pts[2], cols[0], cols[1], cols[2])
        _raster_tri(arr, pts[0], pts[2], pts[3], cols[0], cols[2], cols[3])
    img = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8))
    img = img.resize((ex - bx, ey - by), Image.LANCZOS)
    _CUBE_CACHE[azq] = (img, (bx, by))
    return _CUBE_CACHE[azq]


def _dash(dr, p0, p1, fill, width=2, dash=7, gap=6):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    if L < 2:
        return
    n = int(L // (dash + gap)) + 1
    for i in range(n):
        a0 = i * (dash + gap) / L
        a1 = min(1.0, (i * (dash + gap) + dash) / L)
        dr.line([p0[0] + dx * a0, p0[1] + dy * a0,
                 p0[0] + dx * a1, p0[1] + dy * a1], fill=fill, width=width)


def _marker(dr, x, y, r, col=EX_COL):
    dr.ellipse([x - r * 2.1, y - r * 2.1, x + r * 2.1, y + r * 2.1],
               fill=(col[0], col[1], col[2], 46))
    dr.ellipse([x - r * 1.45, y - r * 1.45, x + r * 1.45, y + r * 1.45],
               fill=(col[0], col[1], col[2], 84))
    dr.ellipse([x - r, y - r, x + r, y + r], fill=col + (255,),
               outline=(245, 245, 248, 255), width=3)


# ---- slices of the cube -> discs -> the cylinder -------------------------
_EU = np.array([0.0, 1.0, -1.0]) / math.sqrt(2.0)   # section basis, screen x
_EV = np.array([2.0, -1.0, -1.0]) / math.sqrt(6.0)  # section basis, up (red)
_EX_LEVEL = sum(EX_RGB) / 3.0    # the example point's diagonal level
_LEVELS = [0.10, 0.22, _EX_LEVEL, 0.50, 0.63, 0.76, 0.89]
_STAR = 2                        # slice carrying the example point
_DSTAR = _LEVELS[_STAR]          # == mean of EX_RGB (0.341), its level
_PS = 150.0                      # px per plane unit, stack view
_SQ = 0.40                       # vertical squash, stack view
_SL_W, _SL_H = 320, 170
_MX = 638                        # centre stage x
_STACK_Y = 520
_STACK_H = 235


def _bound_grid(d, theta):
    """Distance from the grey point (d, d, d) to the cube's boundary
    along the in-plane direction theta (closed form per component)."""
    dirv = np.stack([np.sin(theta) * _EU[i] + np.cos(theta) * _EV[i]
                     for i in range(3)], -1)
    with np.errstate(divide="ignore", invalid="ignore"):
        thi = np.where(dirv > 1e-9,
                       (1.0 - d) / np.where(dirv > 1e-9, dirv, 1.0), np.inf)
        tlo = np.where(dirv < -1e-9,
                       -d / np.where(dirv < -1e-9, dirv, 1.0), np.inf)
    return np.minimum(np.min(thi, -1), np.min(tlo, -1))


_TH = np.linspace(0, 2 * math.pi, 1440)
_BCIRC = {d: float(_bound_grid(d, _TH).mean()) for d in _LEVELS}


def _slice_img(d):
    """The true cross-section of the RGB cube at diagonal level d:
    every pixel is the actual RGB color of that point of the cube."""
    ss = 2
    w, h = _SL_W * ss, _SL_H * ss
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    u = (xs - w / 2 + 0.5) / (_PS * ss)
    v = -(ys - h / 2 + 0.5) / (_PS * ss * _SQ)
    p = (d + u[..., None] * _EU[None, None, :]
         + v[..., None] * _EV[None, None, :])
    inside = np.all((p >= -0.002) & (p <= 1.002), -1)
    out = np.zeros((h, w, 4), dtype=np.uint8)
    out[..., :3] = (np.clip(p, 0, 1) * 255).astype(np.uint8)
    out[..., 3] = (inside * 255).astype(np.uint8)
    return Image.fromarray(out, "RGBA").resize((_SL_W, _SL_H), Image.LANCZOS)


_SLICE_IMGS = {d: _slice_img(d) for d in _LEVELS}


def _morph_arr(d, m, K, squash, wpx, hpx):
    """Slice d remapped toward a disc (m = 0: the true cross-section;
    m = 1: a disc). Each direction's radius is rescaled by B/Bm, so
    every color of the slice is carried into the disc — the disc's rim
    holds exactly the slice's boundary colors."""
    ys, xs = np.mgrid[0:hpx, 0:wpx].astype(float)
    u = (xs - wpx / 2 + 0.5) / K
    v = -(ys - hpx / 2 + 0.5) / (K * squash)
    theta = np.arctan2(u, v)
    r = np.hypot(u, v)
    B = _bound_grid(d, theta)
    Bm = (1 - m) * B + m * _BCIRC[d]
    f = B / np.maximum(Bm, 1e-9)
    dirv = np.stack([np.sin(theta) * _EU[i] + np.cos(theta) * _EV[i]
                     for i in range(3)], -1)
    p = d + (r * f)[..., None] * dirv
    aa = np.clip((Bm - r) * K * 0.8, 0, 1)
    out = np.zeros((hpx, wpx, 4), dtype=np.uint8)
    out[..., :3] = (np.clip(p, 0, 1) * 255).astype(np.uint8)
    out[..., 3] = (aa * 255).astype(np.uint8)
    return out


def _cyl_layer():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    body = BODY1.resize((420, 300))
    disc = DISC1.resize((420, 420))
    draw_cylinder(im, 1040, 230, 210, 300, body=body, disc=disc)
    return im


_CYL = _cyl_layer()
_CYL_CX, _CYL_TOP, _CYL_R, _CYL_H = 1040, 230, 210, 300

_DP = np.array(EX_RGB) - _DSTAR
_UP = float(_DP @ _EU)
_VP = float(_DP @ _EV)
_TH_P = math.atan2(_UP, _VP)
_B_P = float(_bound_grid(_DSTAR, np.array([_TH_P]))[0])
_R_P = float(np.linalg.norm(_DP))


def b1_base():
    return Image.new("RGB", (W, H), BG)


def b1(dr, im, t):
    D = SEG_DUR[1]
    # ---------------- left: the RGB cube, gently swaying ----------------
    az = _CUBE_AZ0 + 8.0 * math.sin(2 * math.pi * t / D)
    layer, (bx, by) = _cube_layer(az)
    im.paste(layer, (bx, by))
    dr = ImageDraw.Draw(im, "RGBA")
    proj = _cube_proj(round(az * 5) / 5.0)
    P = {c: proj(c) for c in _CORNERS}
    vis = {}
    for ax, val, corn in _FACES:
        ctr = tuple(sum(c[i] for c in corn) / 4 for i in range(3))
        vis[(ax, val)] = proj(ctr)[1] > 0
    for a, b in _EDGES:
        axv = [i for i in range(3) if a[i] != b[i]][0]
        front = any(vis[(i, a[i])] for i in range(3) if i != axv)
        (x0, y0), _ = P[a]
        (x1, y1), _ = P[b]
        if front:
            dr.line([x0, y0, x1, y1], fill=(232, 232, 238, 255), width=3)
        else:
            dr.line([x0, y0, x1, y1], fill=(200, 200, 210, 52), width=2)
    for c in _CORNERS:
        (x, y), _ = P[c]
        col = tuple(int(v * 255) for v in c)
        if any(vis[(i, c[i])] for i in range(3)):
            dr.ellipse([x - 7, y - 7, x + 7, y + 7], fill=col + (255,),
                       outline=(245, 245, 248, 255), width=2)
        else:
            dr.ellipse([x - 5, y - 5, x + 5, y + 5], fill=col + (110,),
                       outline=(245, 245, 248, 110), width=1)
    for txt, c in (("R", (1, 0, 0)), ("G", (0, 1, 0)), ("B", (0, 0, 1))):
        (x, y), _ = P[c]
        dx, dy = x - _CUBE_C[0], y - _CUBE_C[1]
        L = math.hypot(dx, dy) or 1.0
        dr.text((x + dx / L * 27, y + dy / L * 27), txt, font=F(FB, 26),
                fill=FG, anchor="mm")
    ep = EX_RGB
    (ex_x, ex_y), _ = proj(ep)
    for ax in range(3):
        lo = list(ep)
        lo[ax] = 0.0
        hi = list(ep)
        hi[ax] = 1.0
        (lx, ly), _ = proj(tuple(lo))
        (hx, hy), _ = proj(tuple(hi))
        _dash(dr, (lx, ly), (hx, hy), (255, 255, 255, 120), width=2)
        for q, val in ((lo, 0), (hi, 1)):
            if vis[(ax, val)]:
                (qx, qy), _ = proj(tuple(q))
                dr.ellipse([qx - 4, qy - 4, qx + 4, qy + 4],
                           fill=(255, 255, 255, 220))
    _marker(dr, ex_x, ex_y, 9)
    dr.text((430, 318), "\u2192", font=F(FB, 56), fill=ACC)
    dr.text((824, 318), "\u2192", font=F(FB, 56), fill=ACC)

    # ---------------- centre: slices -> discs -> cylinder ----------------
    sep = ease((t - 9) / 3) if t > 9 else 0.0
    out_u = ease((t - 12) / 3.5) if t > 12 else 0.0
    morph = ease((t - 15.5) / 4) if t > 15.5 else 0.0
    fly = ease((t - 19.5) / 3.5) if t > 19.5 else 0.0
    cyl = ease((t - 21.5) / 3) if t > 21.5 else 0.0
    disc_alpha = 1.0 - cyl

    def stack_pos(i):
        return (_MX, _STACK_Y - _LEVELS[i] * _STACK_H + (i - 3) * 9 * sep)

    def slot_pos(i):
        return (_CYL_CX, _CYL_TOP + (1 - _LEVELS[i]) * _CYL_H)

    outlines = []
    for i, d in enumerate(_LEVELS):
        if i == _STAR:
            continue
        mu = ease((t - 14.5 - i * 0.4) / 4) if t > 14.5 + i * 0.4 else 0.0
        if mu <= 0.0:
            img = _SLICE_IMGS[d]
            cx, cy = stack_pos(i)
            im.paste(img, (int(cx - _SL_W / 2), int(cy - _SL_H / 2)), img)
        else:
            mm = ease((t - 14.5 - i * 0.4) / 3) if t > 14.5 + i * 0.4 else 0.0
            K = _PS + (210.0 / _BCIRC[d] - _PS) * mu
            sq = _SQ + (0.34 - _SQ) * mu
            sx, sy = stack_pos(i)
            tx, ty = slot_pos(i)
            cx = sx + (tx - sx) * mu
            cy = sy + (ty - sy) * mu
            img = Image.fromarray(_morph_arr(d, mm, K, sq, 480, 220), "RGBA")
            if disc_alpha < 1.0:
                img.putalpha(img.getchannel("A").point(
                    lambda v: int(v * disc_alpha)))
            im.paste(img, (int(cx - 240), int(cy - 110)), img)
            outlines.append((cx, cy, K, sq, mm, d))
    dr = ImageDraw.Draw(im, "RGBA")
    for (cx, cy, K, sq, mm, d) in outlines:
        ths = np.linspace(0, 2 * math.pi, 73)
        Bm = (1 - mm) * _bound_grid(d, ths) + mm * _BCIRC[d]
        pts = [(cx + Bm[j] * math.sin(ths[j]) * K,
                cy - Bm[j] * math.cos(ths[j]) * K * sq)
               for j in range(len(ths))]
        dr.line(pts, fill=(232, 232, 238, int(150 * disc_alpha)),
                width=2, joint="curve")

    # the star slice: stacked -> slides out -> morphs -> flies to its slot
    sx, sy = stack_pos(_STAR)
    solo = (605, 478)
    tx, ty = slot_pos(_STAR)
    if fly > 0.0:
        cx = solo[0] + (tx - solo[0]) * fly
        cy = solo[1] + (ty - solo[1]) * fly - 26 * math.sin(math.pi * fly)
        K = (118.0 + (210.0 - 118.0) * fly) / _BCIRC[_DSTAR]
        sq = 1.0 + (0.34 - 1.0) * fly
        m = 1.0
    elif out_u > 0.0 or morph > 0.0:
        cx = sx + (solo[0] - sx) * out_u
        cy = sy + (solo[1] - sy) * out_u
        K = _PS + (174.0 - _PS) * out_u
        K = K + (118.0 / _BCIRC[_DSTAR] - K) * morph
        sq = _SQ + (0.52 - _SQ) * out_u
        sq = sq + (1.0 - sq) * morph
        m = morph
    else:
        cx, cy = sx, sy
        K, sq, m = _PS, _SQ, 0.0
    if out_u <= 0.0 and fly <= 0.0:
        img = _SLICE_IMGS[_DSTAR]
        im.paste(img, (int(cx - _SL_W / 2), int(cy - _SL_H / 2)), img)
        mxp = cx + _UP * _PS
        myp = cy - _VP * _PS * _SQ
        mr = 7
    else:
        img = Image.fromarray(_morph_arr(_DSTAR, m, K, sq, 480, 480), "RGBA")
        if disc_alpha < 1.0:
            img.putalpha(img.getchannel("A").point(
                lambda v: int(v * disc_alpha)))
        im.paste(img, (int(cx - 240), int(cy - 240)), img)
        dr = ImageDraw.Draw(im, "RGBA")
        if sep > 0.0 and cyl < 1.0:
            ths = np.linspace(0, 2 * math.pi, 73)
            Bm = (1 - m) * _bound_grid(_DSTAR, ths) + m * _BCIRC[_DSTAR]
            pts = [(cx + Bm[j] * math.sin(ths[j]) * K,
                    cy - Bm[j] * math.cos(ths[j]) * K * sq)
                   for j in range(len(ths))]
            dr.line(pts, fill=(255, 128, 0, int(235 * disc_alpha)),
                    width=3, joint="curve")
        w = ease((morph - 0.55) / 0.45) if morph > 0.55 else 0.0
        Bm_p = (1 - morph) * _B_P + morph * _BCIRC[_DSTAR]
        r_geo = _R_P * Bm_p / _B_P
        r_m = r_geo + (EX_S * _BCIRC[_DSTAR] - r_geo) * w
        th_m = _TH_P + (math.radians(EX_H) - _TH_P) * w
        mxp = cx + r_m * math.sin(th_m) * K
        myp = cy - r_m * math.cos(th_m) * K * sq
        mr = 8.5
    # the finished cylinder fades in over the assembled discs; the point
    # settles from its disc position to its plotted cylinder position
    if cyl > 0.0:
        tmp = _CYL.copy()
        tmp.putalpha(tmp.getchannel("A").point(lambda v: int(v * cyl)))
        im.paste(tmp, (0, 0), tmp)
        dr = ImageDraw.Draw(im, "RGBA")
        fx = _CYL_CX + EX_S * _CYL_R * math.sin(math.radians(EX_H))
        fy = _CYL_TOP + _CYL_H * (1 - EX_V)
        mxp = mxp + (fx - mxp) * cyl
        myp = myp + (fy - myp) * cyl
        _dash(dr, (_CYL_CX, myp), (mxp, myp),
              (255, 255, 255, int(150 * cyl)), width=2)
        mr = 9
    _marker(dr, mxp, myp, mr)

    # ---------------- static text (unchanged from the previous pass) -----
    dr.text((120, 480), "RGB CUBE", font=F(FB, 32), fill=FG)
    dr.text((120, 522), "( 0.62 , 0.34 , 0.06 )", font=F(FB, 30), fill=ACC_TXT)
    dr.text((120, 566), "Machine coordinates", font=F(FR, 25), fill=MUT)
    swatch(dr, 120, 606, 120, 56, rgb1(30 / 360, 0.9, 0.62))
    dr.text((256, 622), "The paint", font=F(FR, 23), fill=MUT)
    dr.text((_MX, 600), "Same cube, re-stacked:", font=F(FR, 24),
            fill=MUT, anchor="ma")
    dr.text((_MX, 632), "slices become discs", font=F(FR, 24),
            fill=MUT, anchor="ma")
    dr.text((850, 622), "HSV CYLINDER", font=F(FB, 30), fill=FG)
    dr.text((850, 662), "Same colors \u2014 human words:", font=F(FR, 24),
            fill=MUT)
    dr.text((60, 130), "People say: deep orange, quite vivid, fairly dark",
            font=F(FB, 30), fill=ACC_TXT)
    dr.text((60, 170), "H 30\u00b0 \u00b7 S 90% \u00b7 V 62%",
            font=F(FR, 21), fill=MUT)
    swatch(dr, 460, 182, 120, 48, rgb1(30 / 360, 0.9, 0.62))
    dr.text((596, 184), "Deep orange", font=F(FB, 27), fill=FG)


render(1, b1, "HSV / HSL", base=b1_base())
# ---------------------------------------------------------------- beat 2
BODY2 = cylinder_body(440, 320)
DISC2 = hue_disc_img(440)


def b2(dr, im, t):
    D = SEG_DUR[2]
    cx, top_y, R, hgt = 330, 240, 220, 320
    draw_cylinder(im, cx, top_y, R, hgt, body=BODY2, disc=DISC2)
    dr = ImageDraw.Draw(im, "RGBA")
    # sweep 0 -> 360 over the narration's tour, then hold at red
    if t < 3.5:
        deg = 0.0
    elif t < D - 4:
        deg = 360 * ease((t - 3.5) / (D - 7.5))
    else:
        deg = 360.0
    dmod = deg % 360
    px, py = rim_point(cx, top_y, R, dmod)
    dr.line([cx, top_y, px, py], fill=(255, 255, 255), width=5)
    dr.ellipse([px - 16, py - 16, px + 16, py + 16], fill=(255, 255, 255),
               outline=(15, 15, 18), width=4)
    for dgr in (0, 120, 240):
        qx, qy = rim_point(cx, top_y, R + 26, dgr)
        dr.text((qx - 30, qy - 16), f"{dgr}\u00b0", font=F(FB, 24), fill=MUT)
    dr.text((150, 622), "Hue = angle around the cylinder", font=F(FR, 26), fill=MUT)
    # right: live readout + swatch + hue bar with synced pointer
    col = rgb1(dmod / 360, 1.0, 1.0)
    dr.text((660, 170), f"H = {int(round(deg)) % 360 if deg < 360 else 360}\u00b0",
            font=F(FB, 72), fill=ACC_TXT)
    dr.text((660, 262), hue_name(dmod), font=F(FB, 44), fill=FG)
    swatch(dr, 660, 330, 300, 150, col)
    dr.text((980, 380), "Current hue", font=F(FR, 26), fill=MUT)
    # hue bar 0..360 with pointer
    bx, bw = 660, 540
    bar = Image.fromarray((hsv_arr(np.linspace(0, 1, bw)[None, :],
                                   np.ones((1, bw)), np.ones((1, bw))) * 255
                           ).astype(np.uint8)).resize((bw, 34))
    im.paste(bar, (bx, 540))
    dr = ImageDraw.Draw(im, "RGBA")
    kx = bx + bw * dmod / 360
    dr.polygon([(kx, 528), (kx - 11, 512), (kx + 11, 512)], fill=(255, 255, 255))
    for dgr in (0, 120, 240, 360):
        tx = bx + bw * dgr / 360
        dr.text((tx - 22, 586), f"{dgr}\u00b0", font=F(FR, 22), fill=MUT)
    dr.text((660, 640), "Red 0\u00b0 \u00b7 green 120\u00b0 \u00b7 blue 240\u00b0 \u00b7 red 360\u00b0",
            font=F(FR, 24), fill=FG)


render(2, b2, "What is a Hue?")

# ---------------------------------------------------------------- beat 3
def sv_plane(w, h, hue=0.0):
    y, x = np.mgrid[0:h, 0:w].astype(float)
    s = x / max(w - 1, 1)
    v = 1 - y / max(h - 1, 1)
    rgb = hsv_arr(np.full_like(s, hue), s, v)
    return Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8))


PLANE3 = sv_plane(560, 400)
DISC3 = hue_disc_img(220)


def b3(dr, im, t):
    D = SEG_DUR[3]
    x0, y0, pw, ph = 90, 170, 560, 400
    im.paste(PLANE3, (x0, y0))
    dr = ImageDraw.Draw(im, "RGBA")
    dr.rectangle([x0, y0, x0 + pw, y0 + ph], outline=(225, 225, 230), width=3)
    dr.text((x0, y0 - 44), "Cross-section at hue 0\u00b0 (red) — the S \u00d7 V plane",
            font=F(FB, 27), fill=FG)
    dr.text((x0, y0 + ph + 14), "S \u2192  saturation", font=F(FB, 25), fill=FG)
    dr.text((x0 - 6, y0 + ph + 48), "Centre axis: grey", font=F(FR, 23), fill=MUT)
    dr.text((x0 + pw - 190, y0 + ph + 48), "Edge: vivid", font=F(FR, 23), fill=MUT)
    # vertical axis label
    dr.text((x0 + pw + 16, y0 + 6), "V", font=F(FB, 27), fill=FG)
    # marker: travels S 0->1 at V=0.85, then a second pass lower (V=0.5)
    if t < 4:
        s_frac, v_frac = 0.0, 0.85
    elif t < D * 0.55:
        s_frac, v_frac = ease((t - 4) / (D * 0.55 - 4)), 0.85
    elif t < D - 3:
        s_frac = ease((t - D * 0.55) / (D - 3 - D * 0.55))
        v_frac = 0.5
    else:
        s_frac, v_frac = 1.0, 0.5
    mx = x0 + pw * s_frac
    my = y0 + ph * (1 - v_frac)
    dr.ellipse([mx - 15, my - 15, mx + 15, my + 15], fill=(255, 255, 255),
               outline=(15, 15, 18), width=4)
    # right column: disc inset with radial marker, slider, swatch
    dcx, dcy, dR = 900, 300, 110
    disc = DISC3
    im.paste(disc, (dcx - dR, dcy - dR), disc)
    dr = ImageDraw.Draw(im, "RGBA")
    rx, ry = disc_point(dcx, dcy, dR, 0, s_frac)
    dr.line([dcx, dcy, rx, ry], fill=(255, 255, 255), width=4)
    dr.ellipse([rx - 11, ry - 11, rx + 11, ry + 11], fill=(255, 255, 255),
               outline=(15, 15, 18), width=3)
    dr.text((dcx - dR, dcy + dR + 12), "Same move, on the disc:", font=F(FR, 23), fill=MUT)
    dr.text((dcx - dR, dcy + dR + 42), "Centre \u2192 edge", font=F(FB, 24), fill=FG)
    col = rgb1(0.0, s_frac, v_frac)
    slider(dr, 730, 560, 380, "S", s_frac, f"{int(round(s_frac * 100))}%", col)
    swatch(dr, 730, 606, 150, 62, col)
    dr.text((900, 624), "Grey \u2192 washed out \u2192 vivid", font=F(FR, 23), fill=MUT)


render(3, b3, "What is Saturation?")

# ---------------------------------------------------------------- beat 4
def profile_img(kind, w, h, hue=0.62):
    y, x = np.mgrid[0:h, 0:w].astype(float)
    v = 1 - y / max(h - 1, 1)
    xn = x / max(w - 1, 1)
    if kind == "hsv":
        half = np.full_like(v, 0.5)
        inside = np.abs(xn - 0.5) <= half
        s = np.abs(xn - 0.5) / 0.5
        rgb = hsv_arr(np.full_like(xn, hue), s, v)
    else:
        half = 0.5 * (1 - np.abs(2 * v - 1))
        inside = np.abs(xn - 0.5) <= half
        s = np.where(half > 1e-6, np.abs(xn - 0.5) / np.maximum(half, 1e-6), 0)
        rgb = hsl_rgb_arr(np.full_like(xn, hue), s, v)
    out = np.zeros((h, w, 4), dtype=np.uint8)
    out[..., :3] = (np.clip(rgb, 0, 1) * 255).astype(np.uint8)
    out[..., 3] = (inside * 255).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


PROF_HSV = profile_img("hsv", 300, 380)
PROF_HSL = profile_img("hsl", 300, 380)
HUE4 = 0.62


def b4(dr, im, t):
    D = SEG_DUR[4]
    # markers travel bottom -> top twice (slow), synced in both solids
    cyc = ((t - 3) % ((D - 6) / 2)) / ((D - 6) / 2) if t > 3 else 0.0
    frac = ease(cyc) if t > 3 else 0.0
    for (px, prof, title, kind) in [(110, PROF_HSV, "HSV \u00b7 VALUE", "hsv"),
                                    (700, PROF_HSL, "HSL \u00b7 LIGHTNESS", "hsl")]:
        im.paste(prof, (px, 190), prof)
        dr = ImageDraw.Draw(im, "RGBA")
        my = 190 + 380 * (1 - frac)
        dr.line([px - 14, my, px + 314, my], fill=(255, 255, 255), width=4)
        dr.polygon([(px + 314, my), (px + 300, my - 9), (px + 300, my + 9)],
                   fill=(255, 255, 255))
        dr.text((px, 596), title, font=F(FB, 29), fill=FG)
        if kind == "hsv":
            col = rgb1(HUE4, 1.0, frac)
            lab = f"V = {int(round(frac * 100))}%"
            note = "Black \u2192 pure hue"
        else:
            col = tuple(int(c * 255) for c in colorsys.hls_to_rgb(HUE4, frac, 1.0))
            lab = f"L = {int(round(frac * 100))}%"
            note = "Black \u2192 pure hue \u2192 white"
        swatch(dr, px, 636, 110, 46, col)
        dr.text((px + 126, 642), lab, font=F(FB, 27), fill=ACC_TXT)
        dr.text((px, 150), note, font=F(FR, 23), fill=MUT)
    # "vs" centred between the two profiles (owner frame check,
    # Nov 28, 2026): profiles are pasted at px=110 and px=700, each
    # 300 wide x 380 tall at y=190, so their spans are 110-410 and
    # 700-1000 — the centre between them is x=555 and the profiles'
    # vertical centre is y=190+190=380. The old (470, 330) top-left
    # draw landed its visual centre around (494, 350), ~61 px left
    # and ~30 px up. anchor="mm" centres the glyph box on (555, 380).
    dr.text((555, 380), "vs", font=F(FB, 40), fill=ACC_TXT, anchor="mm")
    # the beat's definition — readable content, present from frame 1
    # (standard 12; it was gated to the last 9 s before this pass, and sat
    # at y=90 inside the header band — moved to y=122 to clear it)
    dr.text((110, 122), "Lightness = perception of luminance, judged against its surroundings",
            font=F(FR, 25), fill=FG)
    # the "What is Lightness?" sub-section starts mid-beat, at the
    # sentence "H S L calls it lightness instead." — word 29 of 77 in
    # the narration, so its title is timed by word share (audit fix,
    # Nov 27, 2026; the beat itself opens on Value, which has no
    # manuscript sub-section, and carries a plain content title)
    ov = header_at("What is Lightness?", t, SEG_DUR[4] * 28.0 / 77.0)
    if ov is not None:
        im.paste(ov, (0, 0), ov)


render(4, b4, "Value vs Lightness")

# ---------------------------------------------------------------- beat 5
# Rework (Nov 27, 2026, owner review): the old graphic showed three FLAT
# cross-sections (rectangle / triangle / diamond) while the narration
# names 3D solids — the viewer had to revolve a slice mentally. Beat 5
# now renders the real solids as rotating surfaces with true colors,
# sequenced with the narration: the HSV cylinder first, annotated
# (hue around, saturation centre -> edge, value black base -> bright
# rim); then the bottom face collapses into the black point — the HSV
# cone; then the top pulls into a white point — the HSL double-cone,
# purest colors around the middle; finally a color-picker sketch
# beside the double-cone for the closing line (the shapes in
# disguise). The theta readout stays synced to the rotation, as before.

_B5_CX, _B5_BASE, _B5_R, _B5_H = 640, 548, 200, 330
_B5_SQ = 0.34


def _b5_profile(v, u1, u2):
    """Radius factor at height v (0 bottom, 1 top): cylinder 1 ->
    cone v -> double-cone 1 - |2v - 1|, blended by u1 / u2."""
    r = (1 - u1) * 1.0 + u1 * v
    return (1 - u2) * r + u2 * (1 - np.abs(2 * v - 1))


def _b5_layer(u1, u2, phi, cx, R, H):
    """RGBA layer of the solid (side surface + top disc), true colors,
    hue pattern rotated by phi degrees. Returns (image, (x0, y0))."""
    top = _B5_BASE - H
    x0 = int(cx - R - 16)
    x1 = int(cx + R + 16)
    y0 = int(top - R * _B5_SQ - 16)
    y1 = int(_B5_BASE + 16)
    w, h = x1 - x0, y1 - y0
    ys, xs = np.mgrid[y0:y1, x0:x1].astype(float)
    dx = xs - cx
    v = (_B5_BASE - ys) / H
    out = np.zeros((h, w, 4), dtype=np.uint8)
    prof = _b5_profile(np.clip(v, 0, 1), u1, u2) * R
    with np.errstate(invalid="ignore", divide="ignore"):
        s = dx / np.maximum(prof, 1e-9)
    side = (v >= 0) & (v <= 1) & (np.abs(s) <= 1) & (prof > 0.75)
    if side.any():
        th = np.mod(phi + np.degrees(np.arcsin(np.clip(s, -1, 1))),
                    360) / 360.0
        shade = 0.78 + 0.22 * np.sqrt(np.clip(1 - s * s, 0, 1))
        col = ((1 - u2) * hsv_arr(th, np.ones_like(th), np.clip(v, 0, 1))
               + u2 * hsl_rgb_arr(th, np.ones_like(th), np.clip(v, 0, 1)))
        col = np.clip(col * shade[..., None], 0, 1)
        rgb = (col * 255).astype(np.uint8)
        out[..., :3] = np.where(side[..., None], rgb, out[..., :3])
        out[..., 3] = np.where(side, 255, out[..., 3])
    if u2 < 0.999:
        rr = R * (1 - u2)
        ex = dx / max(rr, 1e-9)
        ey = (ys - top) / max(rr * _B5_SQ, 1e-9)
        rho = np.hypot(ex, ey)
        disc = rho <= 1.0
        if disc.any():
            th = np.mod(phi + np.degrees(np.arctan2(ex, -ey)), 360) / 360.0
            col = hsv_arr(th, np.clip(rho, 0, 1), np.ones_like(rho))
            col = col + (1 - col) * (u2 * 0.9)
            rgb = (np.clip(col, 0, 1) * 255).astype(np.uint8)
            out[..., :3] = np.where(disc[..., None], rgb, out[..., :3])
            out[..., 3] = np.where(disc, 255, out[..., 3])
    return Image.fromarray(out, "RGBA"), (x0, y0)


def _fc(col, a):
    return (col[0], col[1], col[2], int(255 * min(1.0, max(0.0, a))))


def _arrow(dr, p0, p1, fill, width=3):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + 13 * math.cos(ang + da),
                      p1[1] + 13 * math.sin(ang + da))],
                fill=fill, width=width)


def _b5_picker_card():
    """A flat color-picker sketch: S x V square at the episode's example
    hue with the selector on the example color, hue bar beneath."""
    card = Image.new("RGBA", (400, 378), (0, 0, 0, 0))
    dr = ImageDraw.Draw(card)
    dr.rounded_rectangle([0, 0, 399, 377], 16, fill=(24, 24, 30, 255),
                         outline=(200, 200, 208, 255), width=2)
    dr.text((24, 18), "Color picker", font=F(FB, 26), fill=FG + (255,))
    sq = sv_plane(252, 252, EX_H / 360.0).convert("RGBA")
    card.paste(sq, (24, 56))
    dr = ImageDraw.Draw(card)
    dr.rectangle([24, 56, 276, 308], outline=(225, 225, 230, 255), width=2)
    dx = 24 + EX_S * 252
    dy = 56 + (1 - EX_V) * 252
    dr.ellipse([dx - 11, dy - 11, dx + 11, dy + 11], fill=EX_COL + (255,),
               outline=(245, 245, 248, 255), width=3)
    bar = Image.fromarray((hsv_arr(np.linspace(0, 1, 252)[None, :],
                                   np.ones((1, 252)), np.ones((1, 252)))
                           * 255).astype(np.uint8)).resize((252, 16))
    card.paste(bar.convert("RGBA"), (24, 320))
    dr = ImageDraw.Draw(card)
    tx = 24 + (EX_H / 360.0) * 252
    dr.rounded_rectangle([tx - 5, 316, tx + 5, 340], 4,
                         outline=(245, 245, 248, 255), width=3)
    dr.text((200, 352), "The same shapes, in disguise", font=F(FR, 21),
            fill=MUT + (255,), anchor="ma")
    return card


_PICKER = _b5_picker_card()


def b5(dr, im, t):
    D = SEG_DUR[5]
    u1 = ease((t - 0.30 * D) / (0.14 * D))
    u2 = ease((t - 0.50 * D) / (0.16 * D))
    pk = ease((t - 0.74 * D) / (0.08 * D))
    ang = (t * 36) % 360
    cx = _B5_CX - 170 * pk
    R = _B5_R * (1 - 0.18 * pk)
    H = _B5_H * (1 - 0.18 * pk)
    top = _B5_BASE - H
    layer, (lx, ly) = _b5_layer(u1, u2, ang, cx, R, H)
    im.paste(layer, (lx, ly), layer)
    dr = ImageDraw.Draw(im, "RGBA")
    a_in = ease((t - 2.8) / 1.0)
    a_cyl = (1 - ease((u1 - 0.2) / 0.6)) * a_in
    a_cone = ease((u1 - 0.5) / 0.45) * (1 - ease((u2 - 0.2) / 0.6)) * a_in
    a_dc = ease((u2 - 0.5) / 0.45) * (1 - pk) * a_in
    a_rim = (1 - ease((u2 - 0.2) / 0.6)) * a_in
    # silhouette: top rim, profile sides, base arc
    if u2 < 0.999:
        rr = R * (1 - u2)
        dr.ellipse([cx - rr, top - rr * _B5_SQ, cx + rr, top + rr * _B5_SQ],
                   outline=(225, 225, 230, 255), width=3)
    profs = [float(_b5_profile(vv, u1, u2))
             for vv in np.linspace(0, 1, 26)]
    dr.line([(cx - profs[i] * R, _B5_BASE - i * H / 25) for i in range(26)],
            fill=(225, 225, 230, 255), width=3, joint="curve")
    dr.line([(cx + profs[i] * R, _B5_BASE - i * H / 25) for i in range(26)],
            fill=(225, 225, 230, 255), width=3, joint="curve")
    if profs[0] > 0.02:
        rb = profs[0] * R
        dr.arc([cx - rb, _B5_BASE - rb * _B5_SQ,
                cx + rb, _B5_BASE + rb * _B5_SQ],
               0, 180, fill=(225, 225, 230, 255), width=3)
    # ---- cylinder annotations ----
    if a_cyl > 0.02:
        dr.arc([cx - R, top - R * _B5_SQ - 30,
                cx + R, top + R * _B5_SQ - 30],
               180, 385, fill=_fc((235, 235, 240), a_cyl), width=3)
        ea = math.radians(25)
        exx = cx + R * math.cos(ea)
        eyy = (top - 30) + R * _B5_SQ * math.sin(ea)
        tx_, ty_ = -math.sin(ea), math.cos(ea)
        px_, py_ = math.cos(ea), math.sin(ea)
        dr.polygon([(exx + tx_ * 8, eyy + ty_ * 8),
                    (exx - tx_ * 12 + px_ * 7, eyy - ty_ * 12 + py_ * 7),
                    (exx - tx_ * 12 - px_ * 7, eyy - ty_ * 12 - py_ * 7)],
                   fill=_fc((235, 235, 240), a_cyl))
        dr.text((cx, top - R * _B5_SQ - 62), "Hue goes around",
                font=F(FB, 27), fill=_fc(FG, a_cyl), anchor="ma")
        sx2 = cx + R * math.sin(math.radians(35)) * 0.95
        sy2 = top - R * _B5_SQ * math.cos(math.radians(35)) * 0.95
        _arrow(dr, (cx, top), (sx2, sy2), _fc((255, 255, 255), a_cyl))
        dr.text((cx + R + 24, top - 14), "Saturation:", font=F(FB, 25),
                fill=_fc(FG, a_cyl))
        dr.text((cx + R + 24, top + 18), "grey centre \u2192 vivid edge",
                font=F(FR, 22), fill=_fc(MUT, a_cyl))
        vx = cx - R - 36
        _arrow(dr, (vx, _B5_BASE), (vx, top), _fc((255, 255, 255), a_cyl))
        dr.text((vx - 16, (top + _B5_BASE) / 2 - 18), "Value:",
                font=F(FB, 25), fill=_fc(FG, a_cyl), anchor="rm")
        dr.text((vx - 16, (top + _B5_BASE) / 2 + 12),
                "black base \u2192 bright rim", font=F(FR, 22),
                fill=_fc(MUT, a_cyl), anchor="rm")
    # ---- bright rim (cylinder + cone) ----
    if a_rim > 0.02:
        rr = R * (1 - u2)
        rx = cx + rr * math.sin(math.radians(-55))
        ry = top - rr * _B5_SQ * math.cos(math.radians(-55))
        dr.ellipse([rx - 6, ry - 6, rx + 6, ry + 6],
                   fill=_fc((255, 255, 255), a_rim))
        dr.text((rx - 14, ry - 6), "Bright rim", font=F(FB, 24),
                fill=_fc(FG, a_rim), anchor="rm")
    # ---- black base -> black point ----
    if a_cyl > 0.02:
        dr.ellipse([cx - 6, _B5_BASE - 6, cx + 6, _B5_BASE + 6],
                   fill=_fc((255, 255, 255), a_cyl))
        dr.text((cx, _B5_BASE + 18), "Black base (V = 0)", font=F(FR, 23),
                fill=_fc(MUT, a_cyl), anchor="ma")
    if a_cone > 0.02 or a_dc > 0.02:
        ab = max(a_cone, a_dc)
        dr.ellipse([cx - 6, _B5_BASE - 6, cx + 6, _B5_BASE + 6],
                   fill=_fc((255, 255, 255), ab))
        dr.text((cx, _B5_BASE + 18), "Black point", font=F(FR, 23),
                fill=_fc(MUT, ab), anchor="ma")
    # ---- double-cone annotations ----
    if a_dc > 0.02:
        dr.ellipse([cx - 6, top - 6, cx + 6, top + 6],
                   fill=_fc((255, 255, 255), a_dc))
        dr.text((cx, top - 42), "White point", font=F(FB, 24),
                fill=_fc(FG, a_dc), anchor="ma")
        eq_y = _B5_BASE - H / 2
        er = float(_b5_profile(0.5, u1, u2)) * R
        dr.arc([cx - er, eq_y - er * _B5_SQ, cx + er, eq_y + er * _B5_SQ],
               0, 180, fill=_fc(ACC, a_dc), width=4)
        dr.text((cx + er + 22, eq_y), "Purest colors", font=F(FB, 24),
                fill=_fc(FG, a_dc), anchor="lm")
    dr.text((880, 120), f"\u03b8 = {int(ang)}\u00b0", font=F(FB, 30),
            fill=ACC_TXT)
    if pk > 0.0:
        card = _PICKER.copy()
        card.putalpha(card.getchannel("A").point(lambda v: int(v * pk)))
        im.paste(card, (810, 200), card)


render(5, b5, "HSV / HSL Geometries")

# ---------------------------------------------------------------- beat 6
EXAMPLES = [("Tomato red", 0, 0.90, 0.85), ("Deep orange", 30, 0.85, 0.55),
            ("Sky blue", 205, 0.70, 0.90), ("Leaf green", 120, 0.60, 0.45),
            ("Plain grey", 0, 0.0, 0.50)]
BODY6 = cylinder_body(300, 240)
DISC6 = hue_disc_img(300)


def b6(dr, im, t):
    D = SEG_DUR[6]
    seg = D / len(EXAMPLES)
    idx = min(len(EXAMPLES) - 1, int(t / seg))
    lt = t - idx * seg
    name, hd, sv, vv = EXAMPLES[idx]
    ph, ps, pv = EXAMPLES[idx - 1][1:] if idx > 0 else EXAMPLES[0][1:]
    u = ease(lt / 1.2) if lt < 1.2 else 1.0
    # shortest-path hue interpolation
    dh = ((hd - ph + 180) % 360) - 180
    ch = (ph + dh * u) % 360
    cs = ps + (sv - ps) * u
    cv = pv + (vv - pv) * u
    col = rgb1(ch / 360, cs, cv)
    dr.text((70, 140), "HUE names the family", font=F(FB, 28), fill=FG)
    dr.text((70, 300), "SATURATION is purity", font=F(FB, 28), fill=FG)
    dr.text((70, 460), "VALUE says how bright", font=F(FB, 28), fill=FG)
    slider(dr, 70, 196, 520, "H", ch / 360, f"{int(round(ch))}\u00b0", rgb1(ch / 360, 1, 1))
    slider(dr, 70, 356, 520, "S", cs, f"{int(round(cs * 100))}%", col)
    slider(dr, 70, 516, 520, "V", cv, f"{int(round(cv * 100))}%", col)
    swatch(dr, 700, 170, 240, 170, col)
    dr.text((700, 356), name, font=F(FB, 32), fill=FG)
    dr.text((700, 398), "The swatch follows the sliders", font=F(FR, 23), fill=MUT)
    # small cylinder with live marker
    cx, top_y, R, hgt = 1095, 490, 140, 220
    body6 = BODY6.resize((2 * R, hgt))
    disc6 = DISC6.resize((2 * R, 2 * R))
    draw_cylinder(im, cx, top_y, R, hgt, body=body6, disc=disc6)
    dr = ImageDraw.Draw(im, "RGBA")
    mx, my = disc_point(cx, top_y, R, ch, cs)
    myy = top_y + hgt * (1 - cv)
    dr.ellipse([mx - 12, myy - 12, mx + 12, myy + 12], fill=(255, 255, 255),
               outline=(15, 15, 18), width=3)
    dr.text((690, 462), "Marker in the cylinder:", font=F(FR, 23), fill=MUT)
    dr.text((690, 494), "Angle = H \u00b7 radius = S", font=F(FR, 23), fill=MUT)
    dr.text((690, 526), "Height = V", font=F(FR, 23), fill=MUT)
    # closing line — readable content, present from frame 1 (standard 12;
    # it was gated to the last 6 s before this pass)
    dr.text((70, 640), "Same colors — human coordinates", font=F(FB, 34), fill=ACC_TXT)


render(6, b6, "HSV — the same colors, human coordinates")
print("all animated clips done")
