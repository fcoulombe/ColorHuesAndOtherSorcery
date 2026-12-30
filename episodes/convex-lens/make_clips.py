"""Animated clips for the Convex Lens episode — What is a Convex Lens? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
the same day. Two beats (the Dec 26, 2026 split moved the old
beats 3-4 to "What is a Real Image?") rendered at FULL segment
length (no looping in the build), 30 fps true unique frames,
timed from the ASR sentence anchors in timings.json.

2D CONSTRUCTION REDRAW (Dec 28, 2026 — owner: "Redo all Optics
constructions as clean 2D diagrams", doc-review/
optics-2d-construction-standard-2026-12-28.md): the 3D renderer
and the cinematic plate composite are GONE. Every construction
now sits on a clean dark panel (10, 10, 14) in the section's one
diagram language: a true biconvex profile drawn from two
circular arcs (height 280 px, glass blue fill, pale outline,
textbook rim arrowheads), gold width-6 rays, grey axis, focal
ticks with "F" below the axis. At the lens's introduction each
surface's arc is extended DASHED into its full parent circle
(§2 PARENT SPHERE, mandatory for this episode): both centers of
curvature are marked on the axis (cross + dot) with a radius
line to each surface — strong curve, small sphere, readable at
a glance. Build-up follows the narration: axis/lens (named
"Convex lens") -> parent spheres -> rays -> focal point ->
rules; the burning-glass demonstration is redrawn in the same
2D language on the same panel. All on-screen text wording,
anchors and gating are unchanged from the cinematic version,
except that the old 3D scenes' baked-in focal glow dots are
replaced by the standard tick + label marks. PIL + numpy +
stdlib only (the Mac build must run this).
"""

import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (10, 10, 14); FG = (240, 240, 235); MUT = (172, 172, 168)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GLASS = (120, 170, 255); GLASS_EDGE = (200, 220, 255)
SPHERE = (140, 180, 240)


def _font(name):
    """Bundled copy first (identical bytes on the VM and the
    Mac, so text renders the same on both), then the system
    DejaVu location."""
    for cand in (os.path.join(HERE, "fonts", name),
                 f"/usr/share/fonts/truetype/dejavu/{name}"):
        if os.path.exists(cand):
            return cand
    return f"/usr/share/fonts/truetype/dejavu/{name}"


FB = _font("DejaVuSans-Bold.ttf")
FR = _font("DejaVuSans.ttf")
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.35}
_SEG_DUR_CACHE = {}

def seg_dur(idx):
    if idx in _SEG_DUR_CACHE:
        return _SEG_DUR_CACHE[idx]
    p = os.path.join(HERE, "audio-umbrella", f"beat{idx}.mp3")
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", p],
                         capture_output=True, text=True)
    d = float(json.loads(out.stdout)["format"]["duration"]) / ATEMPO \
        + TAIL_PAD.get(idx, 0.0)
    _SEG_DUR_CACHE[idx] = d
    return d

_ANCH = {}
def anchors(idx):
    if idx not in _ANCH:
        tj = json.load(open(os.path.join(HERE, "timings.json")))
        _ANCH[idx] = [s["start"] for s in tj["beats"][idx - 1]["sentences"]]
    return _ANCH[idx]


def render(idx, fn):
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    fd = os.path.join(FRAMES, f"beat{idx}"); os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd):
        os.remove(os.path.join(fd, old))
    for k in range(n):
        fn(k / FPS).save(os.path.join(fd, f"{k:04d}.png"))
        if k % 300 == 0:
            print(f"  beat{idx} frame {k}/{n}", flush=True)
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(fd, "%04d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out, f"({n} frames, {n / FPS:.2f}s)")

_scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))

def text_a(im, xy, text, font, fill, alpha=1.0, anchor=None):
    if alpha <= 0: return
    if alpha >= 0.999 and anchor is None:
        ImageDraw.Draw(im).text(xy, text, font=font, fill=fill); return
    bb = _scratch.textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0] + 4, bb[3] - bb[1] + 4
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-bb[0] + 2, -bb[1] + 2), text, font=font,
                             fill=fill + (255,))
    tmp.putalpha(tmp.split()[3].point(lambda v: int(v * alpha)))
    x, y = xy
    if anchor == "mm":
        x, y = x - w / 2 + 2, y - h / 2 + 2
    elif anchor == "rm":
        x, y = x - w + 2, y - h / 2 + 2
    elif anchor == "lm":
        x, y = x + 2, y - h / 2 + 2
    im.alpha_composite(tmp, (int(x) - 2, int(y) - 2))

def _band_fit(im, y, s, alpha, size=26, max_w=1170):
    """One centered band line, font shrunk until it fits the frame."""
    sz = size
    while sz > 17 and tw(F(FB, sz), s) > max_w:
        sz -= 1
    text_a(im, (W / 2, y), s, F(FB, sz), FG, alpha, anchor="mm")


def tw(font, text):
    return _scratch.textlength(text, font=font)


# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate().
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)


def _bottom_band():
    """Soft black gradient band across the lower frame: transparent
    above y=515, ramping to alpha 120 by y=575, holding to y=640,
    feathering out by y=675. Keeps lower-frame overlay text legible."""
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 515:
            a = 0.0
        elif y < 575:
            a = (y - 515) / 60.0
        elif y <= 640:
            a = 1.0
        elif y < 675:
            a = 1.0 - (y - 640) / 35.0
        else:
            a = 0.0
        prof[y] = a * 120.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")


BAND = _bottom_band()


def _paste_band(im, a):
    """Composite the shared BAND onto im at global alpha a."""
    if a <= 0:
        return
    band = BAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))


_TJ = None


def word_start(idx, s, w):
    """Fitted onset of DISPLAY word w of sentence s (0-based) of beat
    idx (1-based), from timings.json word_starts — used to land
    elements on the spoken word."""
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    # shrink-to-fit: title/sub never wider than the box
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(FB, 30, title, max_w), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")


# ==================================================================
# 2D CONSTRUCTION LANGUAGE (standard, Dec 28, 2026)
#
# The biconvex profile is two circular arcs of radius R_CURV
# meeting at the rim points (LENS_CX, AXIS_Y +/- LENS_H2); each
# surface's centre of curvature sits on the axis at distance
# R_CURV - SAG from the centre. The focal distance (198 px) is
# the lensmaker value for this profile at n = 1.52, rounded —
# the same geometry the old 3D solid traced.
# ==================================================================
AXIS_Y = 360
LENS_CX = 520
LENS_H2 = 140                    # half height -> 280 px hero lens
SAG = 55                         # half the centre thickness
R_CURV = (LENS_H2 ** 2 + SAG ** 2) / (2.0 * SAG)   # 205.7 px
C_OFF = R_CURV - SAG             # centre-of-curvature offset, 150.7
C_LEFT = (LENS_CX + C_OFF, AXIS_Y)    # centre of the LEFT surface
C_RIGHT = (LENS_CX - C_OFF, AXIS_Y)   # centre of the RIGHT surface
FOCAL_X = LENS_CX + 198
NFOCAL_X = LENS_CX - 198
RAY_X0 = 70
RAY_X1 = 1150


def _panel():
    """The clean dark panel ground, with the faint top gradient
    band the standard allows (it also serves the header pill)."""
    im = Image.new("RGBA", (W, H), BG + (255,))
    grad = np.zeros((200, W, 4), dtype=np.uint8)
    prof = (np.linspace(26, 0, 200)).astype(np.uint8)
    grad[..., 3] = np.repeat(prof[:, None], W, axis=1)
    grad[..., 0] = 200; grad[..., 1] = 210; grad[..., 2] = 235
    im.alpha_composite(Image.fromarray(grad, "RGBA"), (0, 0))
    return im


def _overlay_alpha(ov, a):
    if a >= 0.999:
        return ov
    ov = ov.copy()
    ov.putalpha(ov.split()[3].point(lambda v: int(v * a)))
    return ov


def _dashed_line(dr, p0, p1, fill, width=5, dash=16, gap=12):
    x0, y0 = p0; x1, y1 = p1
    total = math.hypot(x1 - x0, y1 - y0)
    if total <= 0:
        return
    ux, uy = (x1 - x0) / total, (y1 - y0) / total
    s = 0.0
    while s < total:
        e = min(s + dash, total)
        dr.line([(x0 + ux * s, y0 + uy * s), (x0 + ux * e, y0 + uy * e)],
                fill=fill, width=width)
        s += dash + gap


def _dashed_circle(dr, c, r, fill, width=4, dash=16, gap=12):
    """Full circle in coarse dashes (arc-length dash pattern)."""
    circ = 2 * math.pi * r
    step = 2.0
    s = 0.0
    while s < circ:
        if (s % (dash + gap)) < dash:
            a0 = s / r; a1 = min(s + step, circ) / r
            dr.line([(c[0] + r * math.cos(a0), c[1] + r * math.sin(a0)),
                     (c[0] + r * math.cos(a1), c[1] + r * math.sin(a1))],
                    fill=fill, width=width)
        s += step


def _lens_pts(cx=LENS_CX, cy=AXIS_Y, h2=LENS_H2, sag=SAG, r=R_CURV,
              rot=None):
    """(left_arc, right_arc) point lists for the biconvex profile.
    rot, if given, is a (d, p) pair of unit vectors: local axis
    direction d and perpendicular p (the burning-glass tilt)."""
    coff = r - sag
    pts_l, pts_r = [], []
    n = 28
    for i in range(n + 1):
        v = -h2 + 2 * h2 * i / n
        dx = math.sqrt(max(r * r - v * v, 0.0))
        lx = (cx + coff) - dx          # left surface, centre at cx+coff
        rx = (cx - coff) + dx          # right surface, centre at cx-coff
        if rot is None:
            pts_l.append((lx, cy + v))
            pts_r.append((rx, cy + v))
        else:
            d, p = rot
            for lst, lx_ in ((pts_l, lx), (pts_r, rx)):
                u = lx_ - cx
                lst.append((cx + d[0] * u + p[0] * v,
                            cy + d[1] * u + p[1] * v))
    return pts_l, pts_r


def _draw_lens(dr, alpha=1.0, rot=None, cx=LENS_CX, cy=AXIS_Y):
    """True biconvex profile: glass-blue fill, pale outline w6,
    textbook symbol (thin centre line, outward arrowheads at the
    rim ends). Drawn on an RGBA overlay so alpha is honoured."""
    pts_l, pts_r = _lens_pts(cx=cx, cy=cy, rot=rot)
    poly = pts_l + pts_r[::-1]
    dr.polygon(poly, fill=GLASS + (int(95 * alpha),))
    dr.line(poly + [poly[0]], fill=GLASS_EDGE + (int(255 * alpha),),
            width=6, joint="curve")
    if rot is None:
        # textbook symbol: centre line + outward arrowheads at rims
        dr.line([(cx, cy - LENS_H2), (cx, cy + LENS_H2)],
                fill=GLASS_EDGE + (int(150 * alpha),), width=3)
        for sgn in (-1, 1):
            tip = (cx, cy + sgn * (LENS_H2 + 16))
            base = cy + sgn * LENS_H2
            dr.polygon([(tip[0], tip[1]), (cx - 9, base), (cx + 9, base)],
                       fill=GLASS_EDGE + (int(255 * alpha),))


def _draw_axis(dr, alpha=1.0, x0=RAY_X0, x1=1210):
    col = MUT + (int(255 * alpha),)
    dr.line([(x0, AXIS_Y), (x1, AXIS_Y)], fill=col, width=3)
    dr.polygon([(x1, AXIS_Y), (x1 - 16, AXIS_Y - 6), (x1 - 16, AXIS_Y + 6)],
               fill=col)


def _draw_parent_spheres(dr, alpha, radius_lines=True):
    """§2 PARENT SPHERE: each surface's arc extended dashed into
    its full circle; centre of curvature marked cross + dot on
    the axis; a radius line from each centre to its surface."""
    if alpha <= 0:
        return
    col = SPHERE + (int(165 * alpha),)
    _dashed_circle(dr, C_LEFT, R_CURV, col, width=4)
    _dashed_circle(dr, C_RIGHT, R_CURV, col, width=4)
    if radius_lines:
        # radius line from each centre to a point on ITS surface
        for c, ang in ((C_LEFT, math.radians(200.0)),
                       (C_RIGHT, math.radians(-20.0))):
            p = (c[0] + R_CURV * math.cos(ang), c[1] + R_CURV * math.sin(ang))
            dr.line([c, p], fill=GLASS_EDGE + (int(210 * alpha),), width=3)
    for c in (C_LEFT, C_RIGHT):
        cc = GLASS_EDGE + (int(255 * alpha),)
        dr.line([(c[0] - 10, c[1]), (c[0] + 10, c[1])], fill=cc, width=3)
        dr.line([(c[0], c[1] - 10), (c[0], c[1] + 10)], fill=cc, width=3)
        dr.ellipse([c[0] - 4, c[1] - 4, c[0] + 4, c[1] + 4], fill=cc)


def _surf_x(off):
    """(entry_x, exit_x) of the two surfaces at height offset off."""
    dx = math.sqrt(max(R_CURV * R_CURV - off * off, 0.0))
    return (C_LEFT[0] - dx, C_RIGHT[0] + dx)


def _ray_path(off, x0=RAY_X0, x1=RAY_X1):
    """Polyline of a parallel ray at height offset off: straight
    in, a first bend inside the glass, out through the focal
    point and on past it."""
    xin, xout = _surf_x(off)
    yin = AXIS_Y + off
    ymid = AXIS_Y + off * 0.82
    pts = [(x0, yin), (xin, yin), (xout, ymid), (FOCAL_X, AXIS_Y)]
    vx, vy = FOCAL_X - xout, AXIS_Y - ymid
    L = math.hypot(vx, vy)
    pts.append((FOCAL_X + vx / L * (x1 - FOCAL_X), AXIS_Y + vy / L * (x1 - FOCAL_X)))
    return pts


def _draw_ray(dr, pts, progress=1.0, alpha=1.0, width=6, glow=True,
              arrow=True):
    """One gold ray, drawn in to `progress` of its total length,
    with the standard soft glow pass underneath and an arrowhead
    at its live end."""
    if alpha <= 0 or progress <= 0:
        return
    segs = []
    total = 0.0
    for i in range(len(pts) - 1):
        L = math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
        segs.append(L); total += L
    target = total * clamp(progress)
    drawn = []
    acc = 0.0
    for i, L in enumerate(segs):
        if acc + L <= target:
            drawn.append(pts[i + 1]); acc += L
        else:
            u = (target - acc) / L if L > 0 else 0.0
            drawn.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u,
                          pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u))
            break
    line = [pts[0]] + drawn
    if len(line) < 2:
        return
    if glow:
        dr.line(line, fill=GOLD + (int(50 * alpha),), width=12, joint="curve")
    dr.line(line, fill=GOLD + (int(255 * alpha),), width=width, joint="curve")
    if not arrow:
        return
    # arrowhead at the live end, along the last segment direction
    (ax, ay), (bx, by) = line[-2], line[-1]
    ang = math.atan2(by - ay, bx - ax)
    head = 15
    for da in (2.7, -2.7):
        dr.line([(bx, by), (bx + head * math.cos(ang + da),
                            by + head * math.sin(ang + da))],
                fill=GOLD + (int(255 * alpha),), width=width)


def _fmark(dr, x, alpha, label=None, label_xy=None, label_col=None):
    """Focal point mark: tick across the axis (h18, w4); the
    label sits just below the axis unless label_xy overrides
    (beat 2's full-wording labels live in verified-empty wedges)."""
    if alpha <= 0:
        return
    col = FG + (int(255 * alpha),)
    dr.line([(x, AXIS_Y - 9), (x, AXIS_Y + 9)], fill=col, width=4)
    dr.ellipse([x - 5, AXIS_Y - 5, x + 5, AXIS_Y + 5], fill=col)


def _lens_name(im, alpha):
    text_a(im, (LENS_CX, 560), "Convex lens", F(FB, 26), GLASS_EDGE,
           alpha, anchor="mm")


# ==================================================================
# BEAT 1 — The Lentil That Gathers Light
# Build-up: panel/axis -> lens (named) + parent spheres ->
# (A[2]) parallel bundle gathers to the focal point -> (A[3])
# the two names as chips over the same construction.
# ==================================================================
def beat1(t):
    A = anchors(1)
    f_big = F(FB, 32); f_lab = F(FB, 26)
    im = _panel()
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    _draw_axis(dr)
    # parent spheres: in at the introduction, out as the rays
    # enter at A[2] (fade window A[2]-0.6 .. A[2])
    sph_a = 1.0 - ease((t - (A[2] - 0.6)) / 0.6) if t > A[2] - 0.6 else 1.0
    if t < A[2]:
        _draw_parent_spheres(dr, sph_a * ease(t / 0.8))
    _draw_lens(dr, alpha=ease(t / 0.8))
    if t >= A[2]:
        prog = ease((t - A[2]) / 0.8)
        offs = [(-120, 0), (-60, 0), (0, 0), (60, 0), (120, 0)] \
            if t < A[3] else [(-120, 0), (-40, 0), (40, 0), (120, 0)]
        for (off, _z) in offs:
            _draw_ray(dr, _ray_path(off), progress=prog)
        _fmark(dr, FOCAL_X, ease((t - A[2] - 0.3) / 0.6))
    im.alpha_composite(ov)
    dr = ImageDraw.Draw(im)
    if t >= A[2]:
        text_a(im, (FOCAL_X, AXIS_Y + 27), "F", F(FR, 24), FG,
               ease((t - A[2] - 0.3) / 0.6), anchor="mm")
    _lens_name(im, ease(t / 0.8))
    text_a(im, (110, 84), "Shaped like a lentil — plump in the middle",
           f_big, FG, hdr_gate(t) if t < A[3] else 0.0)
    if t < A[3]:
        if t >= A[1]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "Lens is the Latin for lentil — the shape earns both names",
                      ease((t - A[1]) / 0.6))
        if t >= A[2]:
            text_a(im, (110, 150), "Its defining trick is gathering", f_lab,
                   GOLD, ease((t - A[2]) / 0.6))
        return im
    text_a(im, (110, 84), "The convex lens", f_big, FG, ease((t - A[3]) / 0.6))
    # M3: chips moved down 110 -> 140 — headline "The convex lens" ink
    # is y 90..114, x 110..400; the old chip top (110) touched its
    # glyph band. New top 140 leaves 26 px clear; chip bottom 228
    # still clears the top ray at y 240 and the lens (x 465..575).
    _chip(im, dr, (120, 140, 430, 228), "Convex",
          "The shape — plump in the middle", ease((t - A[3]) / 0.6))
    _chip(im, dr, (850, 140, 1160, 228), "Converging",
          "The behavior — gathers the light", ease((t - A[3] - 0.3) / 0.6))
    # M2 end-gate: this bottom caption owns y 620 only until the
    # A[5] band line takes the same baseline
    if A[4] <= t < A[5]:
        text_a(im, (W / 2, 620), "A single piece of shaped glass does it alone",
               f_lab, FG, ease((t - A[4]) / 0.6), anchor="mm")
    if t >= A[5]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 610, "Everything in this section starts here — two curved surfaces, one meeting point",
                  ease((t - A[5]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — Two Bends, One Crossing
# Build-up: axis -> lens (named) + parent spheres -> (A[0]/A[1])
# the hero ray's two bends -> (A[2]) the bundle + focal point ->
# (A[4]) the burning glass -> (A[5]) the three ray rules, stepped
# by word anchors -> (A[8]) final exit: the construction fades
# out over 1.5 s and the A[7] band line stands alone.
# ==================================================================
_BURN_D = (0.943, 0.332)          # sun-ray direction (down-right)
_BURN_P = (-0.332, 0.943)         # perpendicular
_BURN_C = (560, 320)              # lens centre in the burn scene
_BURN_F = (_BURN_C[0] + _BURN_D[0] * 198, _BURN_C[1] + _BURN_D[1] * 198)


def _burn_scene(t, ga):
    A = anchors(2)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    heat = ease((t - A[4]) / 2.5)
    im = _panel()
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    cx, cy = _BURN_C
    d, p = _BURN_D, _BURN_P
    # tilted axis line through the lens to the focal point
    a0 = (cx - d[0] * 330, cy - d[1] * 330)
    a1 = (_BURN_F[0] + d[0] * 46, _BURN_F[1] + d[1] * 46)
    dr.line([a0, a1], fill=MUT + (int(200 * ga),), width=3)
    # paper: bar through the focal point, perpendicular to the rays
    pe = 130
    p0 = (_BURN_F[0] - p[0] * pe, _BURN_F[1] - p[1] * pe)
    p1 = (_BURN_F[0] + p[0] * pe, _BURN_F[1] + p[1] * pe)
    dr.line([p0, p1], fill=EDGE + (int(255 * ga),), width=10)
    # three parallel sun rays: in along d, bent inside the glass,
    # out to the focal point on the paper
    for v in (-100, 0, 100):
        xin = -SAG + (R_CURV - math.sqrt(max(R_CURV ** 2 - v * v, 0.0)))
        xout = SAG - (R_CURV - math.sqrt(max(R_CURV ** 2 - v * v, 0.0)))
        e_pt = (cx + d[0] * xin + p[0] * v, cy + d[1] * xin + p[1] * v)
        o_pt = (cx + d[0] * xout + p[0] * v, cy + d[1] * xout + p[1] * v)
        ymid = v * 0.82
        m_pt = (cx + d[0] * xout + p[0] * ymid, cy + d[1] * xout + p[1] * ymid)
        org = (e_pt[0] - d[0] * 265, e_pt[1] - d[1] * 265)
        _draw_ray(dr, [org, e_pt, m_pt, _BURN_F], progress=1.0, alpha=ga)
    _draw_lens(dr, alpha=ga, rot=(d, p), cx=cx, cy=cy)
    # the kindling hot spot on the paper, growing with `heat`
    if heat > 0:
        for r, a in ((26, 60), (15, 110), (7, 200)):
            dr.ellipse([_BURN_F[0] - r, _BURN_F[1] - r,
                        _BURN_F[0] + r, _BURN_F[1] + r],
                       fill=(255, 140, 50, int(a * heat * ga)))
    im.alpha_composite(_overlay_alpha(ov, ga))
    # the sun: a soft disc in the top-left, as in the 2D original
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([115, 95, 305, 285], fill=(255, 190, 80, int(70 * ga)))
    gd.ellipse([150, 130, 270, 250], fill=(255, 205, 100, int(110 * ga)))
    from PIL import ImageFilter
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(18)))
    dr = ImageDraw.Draw(im)
    dr.ellipse([170, 150, 250, 230], fill=(255, 214, 90, int(255 * ga)))
    text_a(im, (110, 84), "Focus — Latin for hearth", f_big, FG,
           ease((t - A[4]) / 0.6) * ga)
    text_a(im, (210, 262), "Sunlight", f_sm, MUT, ga, anchor="mm")
    text_a(im, (808, 540), "Paper", f_sm, MUT, ga, anchor="mm")
    text_a(im, (950, 300), "Hot enough to kindle", f_lab, (255, 170, 90),
           ease((t - A[4] - 0.4) / 0.6) * ga)
    return im


def _main_scene(t, ga):
    """Beat 2's ray construction (everything except the A[7] band
    line, which the caller draws last so it can stand alone after
    the final exit fade)."""
    A = anchors(2)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    im = _panel()
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    _draw_axis(dr, alpha=ga)
    # parent spheres again while the two surfaces are the subject;
    # they fade out as the hero ray's bends complete at A[1]
    if t < A[1]:
        sph_a = (1.0 - ease((t - (A[1] - 0.6)) / 0.6)) if t > A[1] - 0.6 else 1.0
        _draw_parent_spheres(dr, sph_a * ease(t / 0.8) * ga)
    _draw_lens(dr, alpha=ease(t / 0.8) * ga)
    rules = t >= A[5]
    if not rules:
        # the hero ray (parallel, offset -95): incoming from A[0],
        # the two bends draw in at A[1]
        hero = _ray_path(-95)
        _draw_ray(dr, hero[:2], progress=ease(t / 0.8), alpha=ga,
                  arrow=False)
        if t >= A[1]:
            _draw_ray(dr, hero[1:], progress=ease((t - A[1]) / 0.8), alpha=ga)
        if t >= A[2]:
            ba = ease((t - A[2]) / 0.6) * ga
            for off in (-120, -60, 0, 60, 120):
                _draw_ray(dr, _ray_path(off), progress=1.0, alpha=0.85 * ba)
    else:
        # the three rules, stepped by the sentence's word anchors:
        # centre ray at the sentence start, parallel ray at word
        # 14 ("a ray arriving parallel"), near-focal ray at word
        # 24 ("a ray passing through the near focal point")
        w2 = word_start(2, 5, 14)
        w3 = word_start(2, 5, 24)
        # rule 1: through the centre, straight on
        _draw_ray(dr, [(90, 269), (1130, 488)], progress=ease((t - A[5]) / 0.8),
                  alpha=ga)
        # rule 2: parallel in, out through the focal point
        if t >= w2:
            _draw_ray(dr, _ray_path(-95), progress=ease((t - w2) / 0.8),
                      alpha=ga)
        # rule 3: through the near focal point, out parallel
        if t >= w3:
            # straight line through the near focal point (322, 360)
            # to the surface point (480, 436), a short internal
            # segment, then out parallel at y = 438
            pts = [(RAY_X0, 239), (480, 436), (560, 438),
                   (RAY_X1, AXIS_Y + 78)]
            _draw_ray(dr, pts, progress=ease((t - w3) / 0.8), alpha=ga)
    if t >= A[2]:
        _fmark(dr, FOCAL_X, ease((t - A[2]) / 0.6) * ga)
    if rules:
        _fmark(dr, NFOCAL_X, ease((t - A[5]) / 0.6) * ga)
    im.alpha_composite(ov)
    _lens_name(im, ease(t / 0.8) * ga)
    text_a(im, (110, 84), "Two bends, one crossing", f_big, FG,
           hdr_gate(t) * ga)
    if t >= A[2]:
        # full-wording focal labels on the y=470 baseline, in the
        # verified-empty wedge below the converging bundle and
        # clear of the rules-phase rays (the near-focal rule's
        # outgoing parallel runs at y=438, the bundle's extreme
        # rays cross y=470 at x=577 and x=859)
        text_a(im, (FOCAL_X, 470), "Focal point", f_lab, CYAN,
               ease((t - A[2]) / 0.6) * ga, anchor="mm")
    if rules:
        if t < A[7]:
            text_a(im, (NFOCAL_X, 470), "Near focal point", f_lab, CYAN,
                   ease((t - A[5]) / 0.6) * ga, anchor="mm")
            # M2 end-gate: this bottom caption owns y 620 only until
            # the A[7] band line takes the y 610 baseline
            text_a(im, (W / 2, 620), "Through the center: straight on · Parallel: out through the focal point · Through the near focal point: out parallel",
                   f_sm, FG, ease((t - A[5] - 0.3) / 0.6) * ga, anchor="mm")
    return im


def beat2(t):
    A = anchors(2)
    # scene changes: old construction fades out (<=0.6 s) before
    # the new one enters
    if A[4] - 0.6 <= t < A[4]:
        return _main_scene(t, 1.0 - ease((t - (A[4] - 0.6)) / 0.6))
    if A[4] <= t < A[5] - 0.6:
        return _burn_scene(t, ease((t - A[4]) / 0.6))
    if A[5] - 0.6 <= t < A[5]:
        return _burn_scene(t, 1.0 - ease((t - (A[5] - 0.6)) / 0.6))
    # final beat exit: from the last sentence's anchor the whole
    # construction (and its labels) fades out within 1.5 s; the
    # A[7] band line then stands alone on the panel
    ga = 1.0
    if t >= A[8]:
        ga = 1.0 - ease((t - A[8]) / 1.5)
    im = _main_scene(t, ga)
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "How far back the rays agree to cross — the most quoted number a lens owns",
                  ease((t - A[7]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    print("CLIPS DONE")
