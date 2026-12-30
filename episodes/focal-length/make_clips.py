"""Render the two beat clips for What is Focal Length? (Ep46).

Re-cut Dec 26, 2026 (beats 1-2 of the original four; beats
3-4 became What is Angle of View?). Beat 1 was re-recorded
whole for the partnership seam repair.

3D UPGRADE (owner direction, Dec 27, 2026): the flat drawn
lens diagrams are replaced by a genuine numpy 3D renderer
(half-res HDR, tone-mapped, in the scattering / reflection /
convex-lens pattern). Every lens is a real biconvex solid —
the intersection of two spheres — and every ray is traced
through both spherical surfaces with Snell's law (n = 1.52),
so each focal point's distance EMERGES from the glass: a
weak lens (flat spheres, thin) throws its focus far behind
it, a strong lens (deep spheres, thick) pulls it close, and
the opening morphs one lens's power while its focus breathes
in and out. Beat 2 adds a four-element stack traced element
by element, the rear principal plane in the same 3D space,
the telephoto trick (that plane parked in front of the
glass), and a sensor plane whose image circle grows as the
focal length grows. All on-screen text, chips, bands,
gating and timings are unchanged from the 2D version —
visuals only — except the owner-flagged label fix: "H' —
parked in front of the lens" was centred at x=190 and
clipped at the left frame edge; it is now centred at x=255,
fully inside the frame (same wording, timing, typography).
2D CONSTRUCTION REDRAW (Dec 28, 2026, optics 2D construction
standard): every ray/geometric construction is now drawn as a
clean 2D diagram on a solid dark panel (10,10,14) — true
biconvex profiles from circular arcs at hero size, GOLD rays
width 6, F / F' ticks the textbook way, measured distances as
in-plane dimension lines, and PARENT SPHERES where curvature
meets power (beat 1's short/long passage): the surface arc
extended DASHED into its full circle, centre of curvature
marked on the axis — small sphere = strong curve = short
focus, large sphere = gentle curve = long focus. The beat-1
opening keeps its cinematic 3D morph over the moon plate (a
scene, not a construction). All text wording, anchors and
gating preserved; construction-tied labels in beat 2's last
scene now follow the standard's final-beat exit fade, and the
"H' — parked in front of the lens" label is staggered to
y=520 (M4: at y=180 its ink overlapped the "Rear principal
plane H'" label by 36 px — measured).

PIL + numpy + stdlib only (the Mac build runs this).
Output: clips/beatN.mp4 (portrait is derived from the
landscape segments by build_umbrella.py).
"""

import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (12, 12, 16); FG = (240, 240, 235); MUT = (172, 172, 168)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255)
def _font(name, system_path):
    local = os.path.join(HERE, "fonts", name)
    return local if os.path.exists(local) else system_path


FB = _font("DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
FR = _font("DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.39}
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


# ============================================================
# CINEMATIC PLATE BACKDROP (Dec 28, 2026 — owner redo: "use the
# cinematic"). Every scene is composited over the episode's
# generated cinematic plate: the plate replaces the bare black
# background (smooth luminance key on the scene frame) and is
# graded dark/soft so the computed optics and all text stay
# legible and in the Ep1 photographic register. Narration, text
# wording, gating, timings and durations are untouched.
# ============================================================
from PIL import ImageFilter as _CineIF  # noqa: E402
_CINE_PLATE = os.path.join(CLIPS, "plate-moon.mp4")


class _PlateBG:
    """Sequential looping reader for the cinematic plate, graded."""

    def __init__(self, path, w, h):
        self.w, self.h, self.path = w, h, path
        self.proc = None

    def _open(self):
        vf = (f"scale={self.w}:{self.h}:force_original_aspect_ratio=increase,"
              f"crop={self.w}:{self.h},gblur=sigma=1.3")
        self.proc = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", self.path,
             "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-r", "30", "-"],
            stdout=subprocess.PIPE)

    def next(self):
        n = self.w * self.h * 3
        if self.proc is None:
            self._open()
        buf = self.proc.stdout.read(n)
        if len(buf) < n:
            self._open()
            buf = self.proc.stdout.read(n)
        a = np.frombuffer(buf, dtype=np.uint8).astype(np.float32)
        return a.reshape(self.h, self.w, 3) * 0.46


_PLATE_CACHE = {}


def _cine(im):
    """Composite one rendered scene frame over the cinematic plate."""
    im = im.convert("RGB")
    w, h = im.size
    if (w, h) not in _PLATE_CACHE:
        _PLATE_CACHE[(w, h)] = _PlateBG(_CINE_PLATE, w, h)
    b = _PLATE_CACHE[(w, h)].next()
    a = np.asarray(im).astype(np.float32)
    lum = a.max(axis=2, keepdims=True)
    m = np.clip((lum - 20.0) / 44.0, 0.0, 1.0)
    m = m * m * (3.0 - 2.0 * m)
    return Image.fromarray(np.clip(b * (1.0 - m) + a * m, 0, 255).astype(np.uint8))


def render(idx, fn):
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    fd = os.path.join(FRAMES, f"beat{idx}"); os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd):
        os.remove(os.path.join(fd, old))
    for k in range(n):
        t = k / FPS
        frame = fn(t)
        # Panel mode: 2D constructions sit on the clean dark
        # panel — NO cinematic plate composite. Beat 1's opening
        # (t < A[3]) is a scene and keeps the plate; everything
        # else in both beats is a construction.
        panel = (idx == 2) or (idx == 1 and t >= anchors(1)[3])
        if panel:
            bgf = Image.new("RGB", (W, H), (10, 10, 14))
            bgf.paste(frame.convert("RGBA"), (0, 0), frame.convert("RGBA"))
            bgf.save(os.path.join(fd, f"{k:04d}.png"))
        else:
            _cine(frame).save(os.path.join(fd, f"{k:04d}.png"))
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


def tw(font, text):
    return _scratch.textlength(text, font=font)

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

def disp_col(light, scale=8.0):
    return tuple(int(255 * clamp(c / scale)) for c in light)


def _bottom_band():
    """Soft black gradient band across the lower frame: transparent
    above y=515, ramping to alpha 120 by y=575, holding to y=640,
    feathering out by y=675. Keeps lower-frame overlay text legible
    over bright plate footage."""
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


def _top_band():
    """Soft black gradient band across the TOP of the frame (mirror
    of BAND): alpha 110 at the top edge, feathering out by y=200."""
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 70:
            a = 1.0
        elif y < 200:
            a = 1.0 - (y - 70) / 130.0
        else:
            a = 0.0
        prof[y] = a * 110.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")


TOPBAND = _top_band()


def _paste_top_band(im, a):
    if a <= 0:
        return
    band = TOPBAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))


def _paste_band(im, a):
    """Composite the shared BAND onto im at global alpha a."""
    if a <= 0:
        return
    band = BAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))

# ==================================================================

_TJ = None


def word_start(idx, s, w):
    """Fitted onset of DISPLAY word w of sentence s (0-based) of beat
    idx (1-based), from timings.json word_starts."""
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]


def _pingpong(t, rate):
    u = (t * rate) % 20.0
    return u if u <= 10.0 else 20.0 - u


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


def dashed(dr, p0, p1, fill, width=3, dash=14, gap=10):
    x0, y0 = p0
    x1, y1 = p1
    d = math.hypot(x1 - x0, y1 - y0)
    if d == 0:
        return
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    t = 0.0
    while t < d:
        t2 = min(d, t + dash)
        dr.line([x0 + ux * t, y0 + uy * t, x0 + ux * t2, y0 + uy * t2],
                fill=fill, width=width)
        t += dash + gap


def fmark(im, dr, x, y, label, col, alpha=1.0, dy=-26):
    dr.ellipse([x - 6, y - 6, x + 6, y + 6], fill=mix(BG, col, alpha))
    if label:
        text_a(im, (x, y + dy), label, F(FB, 24), col, alpha, anchor="mm")


def bracket_h(im, dr, x0, x1, y, label, col=FG, above=True, label_y=None):
    dr.line([x0, y, x1, y], fill=col, width=3)
    for x in (x0, x1):
        dr.line([x, y - 8, x, y + 8], fill=col, width=3)
    ly = label_y if label_y is not None else (y - 24 if above else y + 24)
    text_a(im, ((x0 + x1) / 2, ly), label,
           F(FB, 24), col, 1.0, anchor="mm")



# ==================================================================
# 2D CONSTRUCTION HELPERS (Dec 28, 2026 standard) — coarse bold
# diagram language on the clean dark panel.
# ==================================================================
PANEL_BG = (10, 10, 14)
GLASS = (120, 170, 255); GLASS_EDGE = (200, 220, 255)
SPHERE_COL = (130, 150, 185)
AXIS_Y = 360


def _panel():
    im = Image.new("RGBA", (W, H), PANEL_BG + (255,))
    _paste_top_band(im, 1.0)
    return im


def _lens_pts(cx, cy, half_h, sag):
    """True biconvex profile from circular arcs. sag = half the
    centre thickness. Returns (polygon, R, centre-of-curvature
    x of the RIGHT surface)."""
    R = (half_h * half_h + sag * sag) / (2.0 * sag)
    pts = []
    n = 30
    crx = cx + sag - R
    for i in range(n + 1):
        y = -half_h + 2 * half_h * i / n
        pts.append((crx + math.sqrt(max(0.0, R * R - y * y)), cy + y))
    clx = cx - sag + R
    for i in range(n + 1):
        y = half_h - 2 * half_h * i / n
        pts.append((clx - math.sqrt(max(0.0, R * R - y * y)), cy + y))
    return pts, R, crx


def _draw_lens(im, cx, cy, half_h, sag, alpha=1.0):
    if alpha <= 0:
        return
    pts, R, crx = _lens_pts(cx, cy, half_h, sag)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.polygon(pts, fill=GLASS + (int(95 * alpha),))
    od.line(pts + [pts[0]], fill=GLASS_EDGE + (int(255 * alpha),),
            width=6, joint="curve")
    for sgn in (-1, 1):   # textbook symbol: rim arrowheads, outward
        tip = (cx, cy + sgn * (half_h + 7))
        base_y = cy + sgn * (half_h - 13)
        od.polygon([(cx - 10, base_y), (cx + 10, base_y), tip],
                   fill=GLASS_EDGE + (int(255 * alpha),))
    im.alpha_composite(ov)


def _draw_sphere(im, cx, cy, half_h, sag, alpha=1.0):
    """PARENT SPHERE of the right surface: its arc extended
    DASHED (width 4) into the full circle; centre of curvature
    marked cross + dot on the axis, label "C" just below."""
    if alpha <= 0:
        return
    _pts, R, crx = _lens_pts(cx, cy, half_h, sag)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    col = SPHERE_COL + (int(205 * alpha),)
    steps = 96
    for i in range(steps):
        a0 = 2 * math.pi * i / steps
        a1 = 2 * math.pi * (i + 0.55) / steps
        od.line([(crx + R * math.cos(a0), cy + R * math.sin(a0)),
                 (crx + R * math.cos(a1), cy + R * math.sin(a1))],
                fill=col, width=4)
    od.line([(crx - 9, cy), (crx + 9, cy)], fill=col, width=4)
    od.line([(crx, cy - 9), (crx, cy + 9)], fill=col, width=4)
    od.ellipse([crx - 4, cy - 4, crx + 4, cy + 4], fill=col)
    im.alpha_composite(ov)
    text_a(im, (max(crx, 42), cy + 32), "C", F(FB, 24), SPHERE_COL,
           alpha, anchor="mm")


def _axis2d(im, x0, x1, y=AXIS_Y, alpha=1.0):
    if alpha <= 0:
        return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    col = (172, 172, 168) + (int(255 * alpha),)
    od.line([(x0, y), (x1, y)], fill=col, width=3)
    od.polygon([(x1, y), (x1 - 14, y - 6), (x1 - 14, y + 6)], fill=col)
    im.alpha_composite(ov)


def _ray2d(im, pts, alpha=1.0, col=GOLD, arrow=False):
    if alpha <= 0:
        return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.line(pts, fill=col + (int(50 * alpha),), width=12, joint="curve")
    od.line(pts, fill=col + (int(255 * alpha),), width=6, joint="curve")
    if arrow:
        (ax_, ay_), (bx_, by_) = pts[0], pts[1]
        ang = math.atan2(by_ - ay_, bx_ - ax_)
        mx, my = (ax_ + bx_) / 2, (ay_ + by_) / 2
        for da in (2.7, -2.7):
            od.line([(mx, my), (mx + 17 * math.cos(ang + da),
                                my + 17 * math.sin(ang + da))],
                    fill=col + (int(255 * alpha),), width=5)
    im.alpha_composite(ov)


def _ftick(im, x, y, label, alpha=1.0, col=GOLD):
    if alpha <= 0:
        return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.line([(x, y - 9), (x, y + 9)], fill=col + (int(255 * alpha),),
            width=4)
    od.ellipse([x - 5, y - 5, x + 5, y + 5],
               fill=col + (int(255 * alpha),))
    im.alpha_composite(ov)
    if label:
        text_a(im, (x, y + 30), label, F(FB, 24), col, alpha, anchor="mm")


def _sensor2d(im, x, y=AXIS_Y, half_h=160, alpha=1.0, disc_r=0,
              disc_alpha=0.0):
    if alpha <= 0:
        return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.rectangle([x - 5, y - half_h, x + 5, y + half_h],
                 fill=(52, 56, 68) + (int(255 * alpha),),
                 outline=EDGE + (int(255 * alpha),), width=3)
    if disc_r > 0 and disc_alpha > 0:
        od.rectangle([x - 5, y - disc_r, x + 5, y + disc_r],
                     fill=(225, 228, 235) + (int(230 * disc_alpha),))
    im.alpha_composite(ov)


def _bracket_a(im, x0, x1, y, label, alpha, label_y=None):
    """bracket_h with a global alpha (for construction fades)."""
    if alpha <= 0:
        return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    col = FG + (int(255 * alpha),)
    od.line([x0, y, x1, y], fill=col, width=3)
    for x in (x0, x1):
        od.line([x, y - 8, x, y + 8], fill=col, width=3)
    im.alpha_composite(ov)
    ly = label_y if label_y is not None else y + 24
    text_a(im, ((x0 + x1) / 2, ly), label, F(FB, 24), FG, alpha,
           anchor="mm")


# ==================================================================
# 3D ENGINE (owner direction, Dec 27, 2026) — genuine numpy 3D
# renderer in the scattering/reflection/convex-lens pattern:
# half-resolution HDR, tone-mapped and upscaled, text drawn at
# full resolution afterwards. A lens is a real biconvex solid
# (intersection of two spheres of radius RS, centre half-
# thickness HT); camera rays refract through BOTH surfaces
# with Snell's law (n = 1.52), and the golden bundle rays are
# traced through the same solids ray-by-ray, so the focal
# point's distance is measured from the traced geometry,
# never assumed. Lens power is a parameter: WEAK (flat, thin)
# throws its focus far; STRONG (deep, thick) pulls it close.
# ==================================================================
RW, RH = 640, 360
N_GLASS = 1.52


class Geom:
    """One biconvex element: sphere radius RS, half centre
    thickness HT. C_OFF / APERT derived; FOCAL measured by
    tracing a paraxial ray through the solid."""

    def __init__(self, RS, HT):
        self.RS = float(RS)
        self.HT = float(HT)
        self.C_OFF = self.RS - self.HT
        self.APERT = math.sqrt(max(0.05, self.RS ** 2 - self.C_OFF ** 2))
        self.FOCAL = self._measure()

    def _measure(self):
        cenA = np.array([self.C_OFF, 0, 0], np.float64)
        cenB = np.array([-self.C_OFF, 0, 0], np.float64)
        pts, d = _trace1(np.array([-6.0, 0.04, 0.0]),
                         np.array([1.0, 0, 0]), cenA, cenB, self.RS)
        p = pts[-2]
        if abs(d[1]) < 1e-9:
            return 99.0
        s = -p[1] / d[1]
        return float(p[0] + d[0] * s)


def _geom_lerp(g1, g2, u):
    return Geom(g1.RS + (g2.RS - g1.RS) * u,
                g1.HT + (g2.HT - g1.HT) * u)


GEOM_WEAK = None   # built after _trace1 is defined (see below)
GEOM_HERO = None
GEOM_STRONG = None


class _Cam:
    def __init__(self, pos, look, fov=50.0):
        self.pos = np.asarray(pos, np.float32)
        fwd = np.asarray(look, np.float32) - self.pos
        fwd = fwd / np.linalg.norm(fwd)
        right = np.cross(fwd, np.array([0, 1, 0], np.float32))
        right = right / np.linalg.norm(right)
        up = np.cross(right, fwd)
        self.fwd, self.right, self.up = fwd, right, up
        self.tanf = math.tan(math.radians(fov) / 2.0)

    def rays(self):
        xs = ((np.arange(RW) + 0.5) / RW * 2 - 1) * self.tanf * (RW / RH)
        ys = ((np.arange(RH) + 0.5) / RH * 2 - 1) * self.tanf
        d = (self.fwd[None, None, :]
             + xs[None, :, None] * self.right[None, None, :]
             - ys[:, None, None] * self.up[None, None, :])
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        return d.astype(np.float32)

    def project(self, P):
        """World point -> full-res (x, y, depth); None if behind."""
        v = np.asarray(P, np.float32) - self.pos
        z = float(v @ self.fwd)
        if z <= 0.05:
            return None
        xn = float(v @ self.right) / (z * self.tanf * (RW / RH))
        yn = float(v @ self.up) / (z * self.tanf)
        return ((xn * 0.5 + 0.5) * W, (0.5 - yn * 0.5) * H, z)


def _cam_lerp(a, b, u):
    u = ease(clamp(u))
    pos = tuple(float(x + (y - x) * u) for x, y in zip(a[0], b[0]))
    look = tuple(float(x + (y - x) * u) for x, y in zip(a[1], b[1]))
    return _Cam(pos, look, a[2] + (b[2] - a[2]) * u)


_SUN = np.array([-0.58, 0.34, 0.55], np.float32)
_SUN = _SUN / np.linalg.norm(_SUN)     # direction TOWARD the key light


def _env(d):
    """Studio environment radiance for a ray direction (H,W,3)."""
    y = d[..., 1]
    top = np.asarray((0.006, 0.008, 0.013), np.float32)
    hor = np.asarray((0.020, 0.023, 0.030), np.float32)
    bot = np.asarray((0.003, 0.003, 0.005), np.float32)
    up = np.clip(y, 0, 1)[..., None]
    dn = np.clip(-y, 0, 1)[..., None]
    col = hor[None, None, :] * (1 - up - dn) + top[None, None, :] * up \
        + bot[None, None, :] * dn
    ds = np.clip(d @ _SUN, 0, 1)
    col = col + (np.power(ds, 14)[..., None]
                 * np.asarray((0.30, 0.20, 0.08), np.float32)[None, None, :])
    col = col + (np.power(ds, 220)[..., None]
                 * np.asarray((1.5, 1.1, 0.62), np.float32)[None, None, :])
    sb1 = np.array([-0.30, 0.10, 0.95], np.float32)
    sb1 = sb1 / np.linalg.norm(sb1)
    col = col + (np.power(np.clip(d @ sb1, 0, 1), 3.0)[..., None]
                 * np.asarray((0.10, 0.13, 0.17), np.float32)[None, None, :])
    sb2 = np.array([0.85, 0.05, -0.45], np.float32)
    sb2 = sb2 / np.linalg.norm(sb2)
    col = col + (np.power(np.clip(d @ sb2, 0, 1), 4.0)[..., None]
                 * np.asarray((0.05, 0.07, 0.10), np.float32)[None, None, :])
    dc = np.clip(d @ np.asarray((0.65, -0.05, -0.55), np.float32), 0, 1)
    col = col + (np.power(dc, 10)[..., None]
                 * np.asarray((0.03, 0.05, 0.09), np.float32)[None, None, :])
    return col.astype(np.float32)


_SPR = {}


def _sprite(r):
    if r not in _SPR:
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
        d2 = (xx * xx + yy * yy) / float(r * r)
        _SPR[r] = (np.exp(-2.4 * d2)
                   * np.clip(1 - d2, 0, None) ** 2).astype(np.float32)
    return _SPR[r]


def _stamp(glow, x, y, r, col, gain):
    """Additive gaussian stamp into the half-res HDR buffer;
    x, y are HALF-res coordinates."""
    if gain <= 0.001:
        return
    spr = _sprite(r)
    h, w = glow.shape[:2]
    x0, y0 = int(round(x)) - r, int(round(y)) - r
    x1, y1 = x0 + 2 * r + 1, y0 + 2 * r + 1
    sx0, sy0 = max(0, -x0), max(0, -y0)
    sx1, sy1 = 2 * r + 1 - max(0, x1 - w), 2 * r + 1 - max(0, y1 - h)
    if x1 <= 0 or y1 <= 0 or x0 >= w or y0 >= h or sx1 <= sx0 or sy1 <= sy0:
        return
    glow[y0 + sy0:y0 + sy1, x0 + sx0:x0 + sx1] += \
        spr[sy0:sy1, sx0:sx1, None] * (np.asarray(col, np.float32)
                                       * np.float32(gain))


_DITHER = None


def _r3_finish(hdr, exposure=1.12):
    """Tonemap in float, upscale in float, quantise once with a
    fixed dither so smooth gradients never band (scattering pattern)."""
    global _DITHER
    img = 1.0 - np.exp(-np.maximum(hdr, 0) * exposure)
    chans = []
    for c in range(3):
        f = Image.fromarray(img[..., c].astype(np.float32)) \
            .resize((W, H), Image.BICUBIC)
        chans.append(np.asarray(f, np.float32))
    arr = np.stack(chans, axis=2)
    for _ in range(2):
        p = np.pad(arr, ((0, 0), (1, 1), (0, 0)), mode="edge")
        arr = (p[:, :-2] + 2 * p[:, 1:-1] + p[:, 2:]) * 0.25
        p = np.pad(arr, ((1, 1), (0, 0), (0, 0)), mode="edge")
        arr = (p[:-2] + 2 * p[1:-1] + p[2:]) * 0.25
    if _DITHER is None:
        rng = np.random.RandomState(777)
        _DITHER = (rng.rand(H, W, 1).astype(np.float32) - 0.5) * (1.5 / 255.0)
    out = np.clip((arr + _DITHER) * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGB").convert("RGBA")


# ------------------------------------------------------------------
# Scalar ray tracing through biconvex solids (the bundle rays)
# ------------------------------------------------------------------
def _sph_hit(org, dirv, cen, RS):
    oc = org - cen
    b = float(dirv @ oc)
    cc = float(oc @ oc) - RS * RS
    disc = b * b - cc
    if disc <= 0:
        return None
    sq = math.sqrt(disc)
    return (-b - sq, -b + sq)


def _refract(I, N, eta):
    """Snell refraction; I, N unit, N opposing I. None on TIR."""
    cosi = -float(I @ N)
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    if k < 0:
        return None
    return eta * I + (eta * cosi - math.sqrt(k)) * N


def _trace1(org, dirv, cenA, cenB, RS, extend=11.0):
    """Trace one ray through ONE lens solid (sphere centres
    cenA/cenB, radius RS). Returns (points, out_dir)."""
    org = np.asarray(org, np.float64)
    dirv = np.asarray(dirv, np.float64)
    dirv = dirv / np.linalg.norm(dirv)
    hA = _sph_hit(org, dirv, cenA, RS)
    hB = _sph_hit(org, dirv, cenB, RS)
    if hA is None or hB is None:
        return [org, org + dirv * extend], dirv
    t_in = max(hA[0], hB[0])
    t_out_max = min(hA[1], hB[1])
    if t_in <= 0 or t_in >= t_out_max:
        return [org, org + dirv * extend], dirv
    cen_in = cenA if hA[0] >= hB[0] else cenB
    p_in = org + dirv * t_in
    n_in = (p_in - cen_in) / RS
    d_in = _refract(dirv, n_in, 1.0 / N_GLASS)
    if d_in is None:
        return [org, org + dirv * extend], dirv
    best = None
    for cen in (cenA, cenB):
        h = _sph_hit(p_in, d_in, cen, RS)
        if h is not None and h[1] > 1e-4 and (best is None or h[1] < best[0]):
            best = (h[1], cen)
    if best is None:
        return [org, p_in], d_in
    p_out = p_in + d_in * best[0]
    n_out = (p_out - best[1]) / RS
    d_out = _refract(d_in, -n_out, N_GLASS)
    if d_out is None:   # TIR: reflect inside (not hit by our bundles)
        d_out = d_in - 2 * float(d_in @ n_out) * n_out
    return [org, p_in, p_out, p_out + d_out * extend], d_out


def _trace_multi(org, dirv, lenses, extend=11.0):
    """Trace one ray through a stack of lens solids in axis
    order. lenses: list of (C0, U, Geom). Returns the full
    polyline (entry/exit points at every element) + out dir."""
    org = np.asarray(org, np.float64)
    dirv = np.asarray(dirv, np.float64)
    dirv = dirv / np.linalg.norm(dirv)
    pts = [org]
    cur_o, cur_d = org, dirv
    for (C0, U, G) in lenses:
        U = np.asarray(U, np.float64)
        C0 = np.asarray(C0, np.float64)
        cenA = C0 + G.C_OFF * U
        cenB = C0 - G.C_OFF * U
        seg, cur_d = _trace1(cur_o, cur_d, cenA, cenB, G.RS, extend=0.0)
        if len(seg) >= 4:
            pts.extend(seg[1:3])
            cur_o = seg[2]
        # a miss leaves cur_o/cur_d unchanged (straight through)
    pts.append(cur_o + cur_d * extend)
    return pts, cur_d


GEOM_WEAK = Geom(4.60, 0.20)     # flat + thin: focus far behind
GEOM_HERO = Geom(2.55, 0.42)     # the convex-lens episode's glass
GEOM_STRONG = Geom(1.95, 0.58)   # deep + thick: focus pulled close


# ------------------------------------------------------------------
# Vectorised camera-ray shading of one biconvex solid
# ------------------------------------------------------------------
def _shade_one(org, d, U, C0, G):
    """Per-pixel glass shading for one element. Returns
    (t_in, hit, col, alpha, td_out) — td_out is the refracted
    view direction leaving the far surface."""
    RS = np.float32(G.RS)
    cenA = (C0 + G.C_OFF * U).astype(np.float32)
    cenB = (C0 - G.C_OFF * U).astype(np.float32)

    def sph(cen):
        oc = org - cen
        b = np.einsum('ijk,k->ij', d, oc.astype(np.float32))
        cc = float(oc @ oc) - G.RS * G.RS
        disc = b * b - cc
        sq = np.sqrt(np.maximum(disc, 0))
        return -b - sq, -b + sq, disc

    tnA, tfA, dA = sph(cenA)
    tnB, tfB, dB = sph(cenB)
    t_in = np.maximum(tnA, tnB)
    t_far = np.minimum(tfA, tfB)
    hit = (dA > 0) & (dB > 0) & (t_in > 0.05) & (t_in < t_far)
    P = org[None, None, :] + d * np.maximum(t_in, 0)[..., None]
    cen_in = np.where((tnA >= tnB)[..., None], cenA[None, None, :],
                      cenB[None, None, :])
    N = (P - cen_in) / RS
    V = -d
    ndv = np.clip(np.einsum('ijk,ijk->ij', N, V), 0, 1)
    fres = 0.04 + 0.96 * np.power(1.0 - ndv, 5.0)
    eta = np.float32(1.0 / N_GLASS)
    cosi = ndv
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    td = eta * d + (eta * cosi - np.sqrt(np.maximum(k, 0)))[..., None] * N

    def sph_from(P0, dv, cen):
        oc = P0 - cen[None, None, :]
        b = np.einsum('ijk,ijk->ij', dv, oc)
        cc = np.einsum('ijk,ijk->ij', oc, oc) - G.RS * G.RS
        disc = b * b - cc
        sq = np.sqrt(np.maximum(disc, 0))
        return -b + sq, disc
    tf1, dd1 = sph_from(P, td, cenA)
    tf2, dd2 = sph_from(P, td, cenB)
    use1 = (tf1 > 1e-3) & ((tf1 <= tf2) | (tf2 <= 1e-3))
    t_exit = np.where(use1, tf1, tf2)
    cen_out = np.where(use1[..., None], cenA[None, None, :],
                       cenB[None, None, :])
    P2 = P + td * np.maximum(t_exit, 0)[..., None]
    N2 = (P2 - cen_out) / RS
    eta2 = np.float32(N_GLASS)
    cosi2 = np.clip(np.einsum('ijk,ijk->ij', td, N2), 0, 1)
    k2 = 1.0 - eta2 * eta2 * (1.0 - cosi2 * cosi2)
    tir = k2 < 0
    td_out = eta2 * td - (eta2 * cosi2 - np.sqrt(np.maximum(k2, 0)))[..., None] * N2
    refl_in = td - 2.0 * np.einsum('ijk,ijk->ij', td, N2)[..., None] * N2
    td_out = np.where(tir[..., None], refl_in, td_out)
    td_out = td_out / np.maximum(
        np.linalg.norm(td_out, axis=2, keepdims=True), 1e-6)
    R = 2.0 * ndv[..., None] * N - V
    R = R / np.maximum(np.linalg.norm(R, axis=2, keepdims=True), 1e-6)
    env_r = _env(R)
    spec = np.power(np.clip(np.einsum('ijk,k->ij', R, _SUN), 0, 1), 90.0)
    wrap = np.clip((np.einsum('ijk,k->ij', N, _SUN) + 0.6) / 1.6, 0, 1)
    thick = np.clip(t_exit, 0, 3)
    body = np.asarray((0.045, 0.095, 0.155), np.float32)[None, None, :] \
        * (0.40 + 1.05 * wrap[..., None]) \
        * np.exp(-thick[..., None]
                 * np.asarray((0.10, 0.05, 0.02), np.float32)[None, None, :])
    rim = np.power(1.0 - ndv, 3.0)
    col = env_r * (fres[..., None] * 2.2) + body \
        + (rim * (0.25 + 0.75 * wrap))[..., None] \
        * np.asarray((0.10, 0.16, 0.24), np.float32)[None, None, :] \
        + (spec * 3.5)[..., None] \
        * np.asarray((1.0, 0.93, 0.78), np.float32)[None, None, :]
    alpha = np.clip(0.26 + 1.05 * fres, 0, 0.94)
    return t_in, hit, col.astype(np.float32), alpha.astype(np.float32), td_out


# deterministic dust motes drifting in the beam volume
_MOTE_RNG = np.random.RandomState(4601)
_MOTES = []
for _ in range(90):
    _MOTES.append((_MOTE_RNG.uniform(-6.5, 6.5), _MOTE_RNG.uniform(-2.4, 2.6),
                   _MOTE_RNG.uniform(-1.8, 1.8), _MOTE_RNG.uniform(0, 6.28),
                   _MOTE_RNG.uniform(0.3, 1.0)))


def _render_scene(cam, t, ray_specs, lenses, sensor=None,
                  focal_glow=1.0, exposure=1.12, marks=None):
    """Render one 3D frame.

    lenses: list of (C0, U, Geom) — the glass solids, also used
    to trace ray_specs (each spec is traced through the whole
    stack). sensor: None or (centre, U, half_h, disc_r, disc_col,
    disc_gain) — a dark sensor plane perpendicular to U with a
    glowing image disc of radius disc_r (world units) at its
    centre. marks: {name: world point} projected into info.
    Returns (full-res RGBA image, info): info["focal_xy"] is the
    LAST lens's paraxial focal point (C0 + U * its measured
    system focus for a single lens; for the stack, the traced
    axis crossing of the marginal bundle's mean), info["proj"]
    carries the marks, info["polys"] the traced polylines."""
    org = cam.pos.astype(np.float64)
    d = cam.rays()
    hdr = _env(d)
    primary = lenses[0]
    C0p = np.asarray(primary[0], np.float64)
    Up = np.asarray(primary[1], np.float64)
    Up = Up / np.linalg.norm(Up)
    # system focal point: trace the bundle's own paraxial ray
    # through the whole stack and find its axis crossing
    ax_o = C0p - Up * 7.0 + np.array([0.04, 0.0, 0.0])
    # paraxial offset perpendicular to the axis (world Y here)
    perp = np.array([0.0, 1.0, 0.0]) - Up * float(Up @ np.array([0.0, 1.0, 0.0]))
    perp = perp / max(np.linalg.norm(perp), 1e-6)
    pts_ax, d_ax = _trace_multi(ax_o + perp * 0.0 + np.array([0.0, 0.04, 0.0]),
                                Up, lenses, extend=0.0)
    p_last = pts_ax[-2] if len(pts_ax) >= 2 else C0p
    # axis crossing: solve (p + s*d - C0p) . perp == 0
    num = -float((p_last - C0p) @ perp)
    den = float(d_ax @ perp)
    if abs(den) > 1e-9:
        focal_pt = p_last + d_ax * (num / den)
    else:
        focal_pt = C0p + Up * primary[2].FOCAL
    # --- floor plane y = -2.60, lit by the focal point light ---
    tfloor = (-2.60 - org[1]) / np.where(np.abs(d[..., 1]) < 1e-6, 1e-6,
                                         d[..., 1])
    Pf = org[None, None, :] + d * tfloor[..., None]
    Lv = focal_pt[None, None, :] - Pf
    dist = np.sqrt(np.sum(Lv * Lv, axis=2)) + 1e-4
    diff = np.clip(Lv[..., 1] / dist, 0, 1) / (1.0 + dist * dist * 0.22)
    pool = (diff * (0.55 + 0.75 * focal_glow))[..., None] \
        * np.asarray((1.0, 0.80, 0.45), np.float32)[None, None, :]
    shad = np.exp(-(((Pf[..., 0] - C0p[0]) ** 2) / 2.6
                    + ((Pf[..., 2] - C0p[2]) ** 2) / 0.9))
    base = np.asarray((0.010, 0.011, 0.015), np.float32)[None, None, :] \
        * (1.0 - 0.55 * shad[..., None]) + pool * 0.16
    dh = d.copy()
    dh[..., 1] = 0.001
    dh = dh / np.maximum(np.linalg.norm(dh, axis=2, keepdims=True), 1e-6)
    envh = _env(dh)
    fogf = (1.0 - np.exp(-np.clip(tfloor, 0, 80) * 0.045))[..., None]
    base = base * (1.0 - fogf) + envh * fogf
    m_floor = (d[..., 1] < -1e-5) & (tfloor > 0.05)
    hdr = np.where(m_floor[..., None], base, hdr)
    # --- sensor plane ---
    sensor_mask = None
    if sensor is not None:
        sc, sU, shh, disc_r, disc_col, disc_gain = sensor
        sc = np.asarray(sc, np.float64)
        sU = np.asarray(sU, np.float64)
        sU = sU / np.linalg.norm(sU)
        pn = (-sU).astype(np.float32)          # faces the lens
        pu = np.array([0.0, 0.0, 1.0]) - pn * float(pn @ np.array([0.0, 0.0, 1.0], np.float32))
        npu = np.linalg.norm(pu)
        pu = (pu / npu).astype(np.float32) if npu > 1e-4 else np.array([0.0, 0.0, 1.0], np.float32)
        pv = np.cross(pn, pu).astype(np.float32)
        denom = np.einsum('ijk,k->ij', d, pn)
        tp = ((sc - org) @ pn) / np.where(np.abs(denom) < 1e-6, 1e-6, denom)
        Pp = org[None, None, :] + d * tp[..., None]
        rel = Pp - sc[None, None, :]
        lu = np.einsum('ijk,k->ij', rel, pu)
        lv = np.einsum('ijk,k->ij', rel, pv.astype(np.float32))
        sensor_mask = (tp > 0.05) & (np.abs(lu) < shh * 1.55) & (np.abs(lv) < shh)
        rr = np.sqrt(lu * lu + lv * lv)
        disc = np.exp(-((rr / max(disc_r, 0.05)) ** 2) * 1.6)
        edge = np.clip((np.maximum(np.abs(lu) / (shh * 1.55),
                                   np.abs(lv) / shh) - 0.92) / 0.08, 0, 1)
        scol = np.asarray((0.020, 0.024, 0.034), np.float32)[None, None, :] \
            * (0.6 + 0.4 * np.clip(
                np.einsum('ijk,k->ij', np.broadcast_to(
                    pn[None, None, :], (RH, RW, 3)), _SUN), 0, 1)[..., None]) \
            + edge[..., None] * np.asarray((0.05, 0.06, 0.08), np.float32)[None, None, :] \
            + disc[..., None] * np.float32(disc_gain) \
            * np.asarray(disc_col, np.float32)[None, None, :]
        hdr = np.where(sensor_mask[..., None], scol, hdr)
    # --- trace the bundle rays and stamp their glow ---
    info = {"polys": [], "focal_xy": None, "proj": {}}
    glow = np.zeros((RH, RW, 3), np.float32)
    for spec in ray_specs:
        pts, _d = _trace_multi(spec["origin"], spec["dir"], lenses,
                               extend=spec.get("extend", 11.0))
        colf = tuple(c / 255.0 for c in spec["color"])
        proj = [cam.project(p) for p in pts]
        info["polys"].append((proj, spec))
        arc = 0.0
        for i in range(len(pts) - 1):
            pa, pb = proj[i], proj[i + 1]
            if pa is None or pb is None:
                continue
            seglen = math.hypot(pb[0] - pa[0], pb[1] - pa[1])
            steps = max(2, int(seglen / 3.0))
            for s in range(steps + 1):
                u = s / steps
                x = pa[0] + (pb[0] - pa[0]) * u
                y = pa[1] + (pb[1] - pa[1]) * u
                pulse = 0.78 + 0.34 * math.sin(
                    (arc + seglen * u) * 0.055 - t * 7.0)
                _stamp(glow, x / 2, y / 2, spec.get("width", 4), colf,
                       spec["alpha"] * 0.16 * pulse)
            arc += seglen
        for p in pts[1:-1]:
            pp = cam.project(p)
            if pp:
                _stamp(glow, pp[0] / 2, pp[1] / 2, 5, colf,
                       spec["alpha"] * 0.30)
    # --- dust motes ---
    for (mx, my, mz, ph, zz) in _MOTES:
        pp = cam.project((mx + 0.25 * math.sin(0.11 * t + ph),
                          my + 0.20 * math.cos(0.09 * t + ph * 1.7), mz))
        if pp:
            _stamp(glow, pp[0] / 2, pp[1] / 2, 2, (0.55, 0.65, 0.85),
                   0.05 * zz)
    hdr = hdr + glow
    # --- the glass itself: nearest element wins per pixel ---
    best_t = np.full((RH, RW), 1e9, np.float32)
    best_col = None
    best_alpha = None
    best_td = None
    any_hit = np.zeros((RH, RW), bool)
    for (C0, U, G) in lenses:
        t_in, hit, gcol, galpha, td_out = _shade_one(
            cam.pos, d, np.asarray(U, np.float32),
            np.asarray(C0, np.float32), G)
        take = hit & (t_in < best_t)
        through = _env(td_out) * np.asarray((0.82, 0.92, 1.05), np.float32)
        lcol = through * (1 - galpha[..., None]) + gcol + glow * 0.45
        if best_col is None:
            best_col = lcol
            best_alpha = galpha
        else:
            best_col = np.where(take[..., None], lcol, best_col)
            best_alpha = np.where(take, galpha, best_alpha)
        best_t = np.where(take, t_in, best_t)
        any_hit = any_hit | hit
    if best_col is not None:
        hdr = np.where(any_hit[..., None], best_col, hdr)
        if sensor_mask is not None:
            hdr = np.where(any_hit[..., None] & sensor_mask[..., None],
                           best_col * 0.4 + hdr * 0.6, hdr)
    # --- focal glow (outside the glass, drawn last) ---
    if focal_glow > 0.003:
        pp = cam.project(focal_pt)
        if pp:
            info["focal_xy"] = (pp[0], pp[1])
            pulse = 0.9 + 0.18 * math.sin(t * 5.1)
            _stamp(hdr, pp[0] / 2, pp[1] / 2, 30, (1.0, 0.82, 0.45),
                   0.55 * focal_glow * pulse)
            _stamp(hdr, pp[0] / 2, pp[1] / 2, 12, (1.0, 0.90, 0.62),
                   0.95 * focal_glow * pulse)
            _stamp(hdr, pp[0] / 2, pp[1] / 2, 5, (1.0, 0.97, 0.88),
                   1.5 * focal_glow)
    if marks:
        for name, P in marks.items():
            pp = cam.project(P)
            info["proj"][name] = (pp[0], pp[1]) if pp else None
    im = _r3_finish(hdr, exposure=exposure)
    # crisp ray cores at full resolution
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    odr = ImageDraw.Draw(ov)
    for proj, spec in info["polys"]:
        pts2 = [(p[0], p[1]) for p in proj if p is not None]
        if len(pts2) >= 2:
            a = int(120 * spec["alpha"])
            odr.line(pts2, fill=spec["color"] + (a,), width=2)
    im.alpha_composite(ov)
    return im, info


def _bundle(offsets, color=GOLD, alpha=1.0, width=4,
            U=(1.0, 0.0, 0.0), C0=(0.0, 0.0, 0.0), extend=11.0):
    """Parallel bundle specs: offsets are (perp1, perp2) pairs in
    the plane perpendicular to the axis direction U."""
    U = np.asarray(U, np.float64)
    U = U / np.linalg.norm(U)
    C0 = np.asarray(C0, np.float64)
    p1 = np.cross(U, np.array([0.0, 0.0, 1.0]))
    if np.linalg.norm(p1) < 0.1:
        p1 = np.cross(U, np.array([0.0, 1.0, 0.0]))
    p1 = p1 / np.linalg.norm(p1)
    p2 = np.cross(U, p1)
    specs = []
    for (a, b) in offsets:
        o = C0 - U * 7.0 + p1 * a + p2 * b
        specs.append({"origin": o, "dir": U.copy(), "color": color,
                      "alpha": alpha, "width": width, "extend": extend})
    return specs


def _axis_line_proj(im, dr, cam, x0w, x1w):
    """The optical axis as a faint dashed line through the 3D
    scene (projected), at world y=0, z=0."""
    pa = cam.project((x0w, 0.0, 0.0))
    pb = cam.project((x1w, 0.0, 0.0))
    if pa and pb:
        dashed(dr, (pa[0], pa[1]), (pb[0], pb[1]), (90, 90, 96),
               width=2, dash=10, gap=9)


# ==================================================================
# BEAT 1 — The Number on the Barrel
# (text, chips, bands and timings unchanged from the 2D version;
# only the scene graphics underneath are now genuine 3D)
# ==================================================================
_B1_CAM_A = ((-3.4, 1.35, 8.6), (0.55, -0.05, 0), 50.0)
_B1_CAM_B = ((-2.7, 0.8, 7.6), (0.6, 0.0, 0), 50.0)
_B1_CAM_C = ((-2.5, 0.55, 7.9), (0.45, 0.0, 0), 50.0)


def _moon_disc(im, cx, cy, r, alpha):
    """The Moon's image as a soft photographic disc (glow sprite
    on an overlay layer), replacing the flat 2D ellipse at the
    same centre and size."""
    if alpha <= 0:
        return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.ellipse([cx - r, cy - r, cx + r, cy + r],
               fill=(225, 228, 235, int(255 * alpha)))
    ov = ov.filter(ImageFilter.GaussianBlur(2.5))
    im.alpha_composite(ov)


def beat1(t):
    A = anchors(1)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        # OPENING: one lens morphing its power — the glass itself
        # swells from weak (flat, thin, focus far behind) to
        # strong (deep, thick, focus pulled close) and back,
        # while the traced focal point breathes in and out.
        cam = _cam_lerp(_B1_CAM_A, _B1_CAM_B, clamp(t / 16.0))
        u = 0.5 + 0.5 * math.sin(t * 0.42 - 1.1)
        G = _geom_lerp(GEOM_WEAK, GEOM_STRONG, ease(u))
        specs = _bundle([(-1.0, 0.25), (-0.62, -0.30), (-0.24, 0.15),
                         (0.0, 0.0), (0.26, -0.20), (0.64, 0.30),
                         (1.0, -0.25)],
                        color=GOLD, alpha=0.95, width=4)
        im, info = _render_scene(cam, t, specs, [((0.0, 0.0, 0.0),
                                                  (1.0, 0.0, 0.0), G)],
                                 focal_glow=1.0)
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "One number, engraved on the barrel", f_big,
               FG, hdr_gate(t))
        chips = [("50 mm", A[0]), ("24 mm", A[0] + 1.2), ("200 mm", A[0] + 2.2)]
        for i, (lab, t0) in enumerate(chips):
            # M5: chip row (y 560-632) is end-gated against the A[1]
            # band line at y=610 — the band owns y 585-640 from A[1] on.
            if t0 <= t < A[1]:
                _chip(im, dr, (120 + i * 240, 560, 320 + i * 240, 632), lab,
                      "", ease((t - t0) / 0.5), title_col=FG)
        if t >= A[1]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "That number is the focal length", ease((t - A[1]) / 0.6))
        return im
    # ------------------------------------------------------------
    # The definition — CLEAN 2D CONSTRUCTION on the dark panel.
    # Step order (narration): axis + lens (named) at A[3] -> rays
    # arriving parallel -> focal point F' at A[4] -> the measured
    # distance as a dimension line -> at A[5] the SAME lens at the
    # SAME scale in two curvatures (parent spheres drawn): strong
    # curve, small sphere, short focus; gentle curve, large
    # sphere, long focus -> hero returns at A[6] -> the Moon's
    # image doubling at A[9] (existing text/disc positions, disc 2
    # nudged left so it clears the lens glass in 2D).
    # ------------------------------------------------------------
    LX, FX = 470, 800            # lens plane x, focal point x (f=330)
    HH, SAG = 160, 48            # hero lens: height 320, true arcs
    im = _panel()
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "The definition", f_big, FG, ease((t - A[3]) / 0.6))
    in_comp = A[5] <= t < A[6]
    if t < A[5]:
        hero_a, comp_a = ease((t - A[3]) / 0.6), 0.0
    elif t < A[6]:
        hero_a, comp_a = 1 - ease((t - A[5]) / 0.6), ease((t - A[5]) / 0.6)
    else:
        hero_a, comp_a = ease((t - A[6]) / 0.6), 1 - ease((t - A[6]) / 0.6)
    # --- hero construction ---
    if hero_a > 0:
        _axis2d(im, 60, 1180, alpha=hero_a)
        _draw_lens(im, LX, AXIS_Y, HH, SAG, alpha=hero_a)
        # below the glass: at (LX, 168) the label's glyph band
        # touched the A[5] sub-line (centre 144) once it appears
        text_a(im, (LX, 562), "Lens", f_lab, FG, hero_a, anchor="mm")
        for off in (-105, -35, 35, 105):
            _ray2d(im, [(60, AXIS_Y + off), (LX, AXIS_Y + off),
                        (FX, AXIS_Y), (FX + 110, AXIS_Y - off * 110 / (FX - LX))],
                   alpha=hero_a, arrow=(off == -35))
        if t >= A[4]:
            fa = ease((t - A[4]) / 0.6) * hero_a
            _ftick(im, FX, AXIS_Y, "F\u2032", alpha=fa)
            text_a(im, (FX, AXIS_Y - 52), "Focal point", f_lab, CYAN, fa,
                   anchor="mm")
            _bracket_a(im, LX, FX, 595, "Focal length", fa)
    # --- A[5]: curvature comparison, identical framing/scale ---
    if comp_a > 0:
        CX, CHH = 430, 150
        mid = (A[5] + A[6]) / 2
        s_a = comp_a * (1 - ease((t - (mid - 0.3)) / 0.6))
        w_a = comp_a * ease((t - (mid - 0.3)) / 0.6)
        _axis2d(im, 60, 1180, alpha=comp_a)
        # strong: sag 72 -> R 192 (small sphere), f = 200
        if s_a > 0:
            _draw_sphere(im, CX, AXIS_Y, CHH, 72, alpha=s_a)
            _draw_lens(im, CX, AXIS_Y, CHH, 72, alpha=s_a)
            for off in (-100, 0, 100):
                _ray2d(im, [(60, AXIS_Y + off), (CX, AXIS_Y + off),
                            (CX + 200, AXIS_Y),
                            (CX + 290, AXIS_Y - off * 90 / 200)],
                       alpha=s_a, arrow=(off == 0))
            _ftick(im, CX + 200, AXIS_Y, "F\u2032", alpha=s_a)
            _bracket_a(im, CX, CX + 200, 595, "Focal length", s_a)
            text_a(im, (100, 168), "Short", f_lab, GOLD, s_a, anchor="mm")
        # gentle: sag 27 -> R 430 (large sphere), f = 430
        if w_a > 0:
            _draw_sphere(im, CX, AXIS_Y, CHH, 27, alpha=w_a)
            _draw_lens(im, CX, AXIS_Y, CHH, 27, alpha=w_a)
            for off in (-100, 0, 100):
                _ray2d(im, [(60, AXIS_Y + off), (CX, AXIS_Y + off),
                            (CX + 430, AXIS_Y),
                            (CX + 520, AXIS_Y - off * 90 / 430)],
                       alpha=w_a, arrow=(off == 0))
            _ftick(im, CX + 430, AXIS_Y, "F\u2032", alpha=w_a)
            _bracket_a(im, CX, CX + 430, 595, "Focal length", w_a)
            text_a(im, (100, 168), "Long", f_lab, GOLD, w_a, anchor="mm")
    if t >= A[5]:
        # M4 hard gap: sub-line centre >= 144 under a headline at
        # top 84 / size 32 (was 130, inside the headline's glyph band)
        text_a(im, (W / 2, 144),
               "Short bends fiercely, quickly \u2014 long bends gently, slowly",
               f_lab, MUT, ease((t - A[5]) / 0.6), anchor="mm")
    if t >= A[9]:
        # the Moon's disc, doubled
        a = ease((t - A[9]) / 0.8)
        _moon_disc(im, 197, 547, 27, a)
        _moon_disc(im, 360, 547, 54, a)
        dr = ImageDraw.Draw(im)
        text_a(im, (197, 606), "The Moon at f", f_sm, FG, a, anchor="mm")
        # Own baseline: this caption (x 223-545 at y=606) overlapped
        # both "The Moon at f" (x 125-269, same baseline) and the
        # "Focal length" bracket label (x 532-698, y=619). Staggered
        # to y=654 (>=46 px below the first caption, clear of the
        # bracket label's glyph band ending ~y=631).
        text_a(im, (360, 654), "The Moon at 2f \u2014 twice across", f_sm, FG, a,
               anchor="mm")
    return im


# ==================================================================
# BEAT 2 — Measured at Infinity
# (text, labels, bands and timings unchanged; scenes now 3D;
# the H' telephoto label is repositioned inside the frame)
# ==================================================================
_B2_CAM_A = ((-2.5, 0.55, 7.9), (0.6, 0.0, 0), 50.0)
_B2_CAM_B = ((-1.4, 0.6, 8.8), (0.05, 0.0, 0), 50.0)

# the four-element stack: (centre x, Geom) along the axis
_STACK = [(-1.80, Geom(5.20, 0.30)), (-0.90, Geom(6.50, 0.15)),
          (0.0, Geom(5.60, 0.28)), (0.85, Geom(6.00, 0.22))]
_STACK_LENSES = [((x, 0.0, 0.0), (1.0, 0.0, 0.0), G) for (x, G) in _STACK]


def _stack_focal_x():
    """Axis crossing (world x) of a paraxial ray traced through
    the whole stack — the system's real focal point."""
    org = np.array([-8.55, 0.04, 0.0])
    pts, d = _trace_multi(org, np.array([1.0, 0, 0]), _STACK_LENSES,
                          extend=0.0)
    p = pts[-2]
    s = -p[1] / d[1]
    return float(p[0] + d[0] * s)


def beat2(t):
    A = anchors(2)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[4]:
        # --------------------------------------------------------
        # CLEAN 2D: infinity focus. Axis + hero lens + sensor from
        # the beat start (existing label/bracket anchors kept);
        # the parallel bundle enters at A[1] (the Moon sentence);
        # at A[2] the lens rides 40 px forward (diagram scale for
        # "<3 mm"), its focal point rides with it and the image
        # disc on the fixed sensor swells and dims — the chase.
        # --------------------------------------------------------
        LX, SX = 430, 770        # lens plane, sensor plane (f=340)
        im = _panel()
        dr = ImageDraw.Draw(im)
        base_a = ease(t / 0.8)
        shift = 40 * ease((t - A[2]) / 1.0) if t >= A[2] else 0.0
        ray_a = ease((t - A[1]) / 0.8) if t >= A[1] else 0.0
        _axis2d(im, 60, 1180, alpha=base_a)
        _draw_lens(im, LX + shift, AXIS_Y, 160, 48, alpha=base_a)
        _sensor2d(im, SX, alpha=base_a,
                  disc_r=6 + 105 * shift / 340.0,
                  disc_alpha=ray_a * (0.95 - 0.45 * (shift / 40.0)))
        if ray_a > 0:
            fx = SX + shift      # focal point rides with the lens
            for off in (-105, -35, 35, 105):
                # sensor hit: line lens->focus sampled at x=SX
                y_hit = AXIS_Y + off * (fx - SX) / 340.0
                _ray2d(im, [(60, AXIS_Y + off),
                            (LX + shift, AXIS_Y + off),
                            (SX, y_hit)], alpha=ray_a, arrow=(off == -35))
            _ftick(im, fx, AXIS_Y, "F\u2032", alpha=ray_a)
        text_a(im, (110, 84), "Measured at infinity", f_big, FG, hdr_gate(t))
        text_a(im, (SX + 7, AXIS_Y + 162), "Sensor", f_sm, MUT, 1.0,
               anchor="mm")
        bracket_h(im, dr, LX, SX, 595,
                  "One focal length \u2014 at infinity focus", FG,
                  above=False)
        if t >= A[2]:
            dr.line([330, 165, 356, 165], fill=CYAN, width=4)
            text_a(im, (360, 132),
                   "Closer subject: the lens rides forward \u2014 less than 3 mm",
                   f_sm, CYAN, ease((t - A[2]) / 0.6))
        return im
    # ------------------------------------------------------------
    # CLEAN 2D: the four-element stack, its rear principal plane,
    # and the telephoto trick (plane parked in front of the glass).
    # Rays run straight through the stack and bend at the
    # principal plane — the textbook system construction. Final-
    # beat exit (standard \u00a74): from the last sentence's anchor
    # A[7] every construction element and tied label fades fully
    # out within 1.2 s; the A[6] band line then stands alone.
    # ------------------------------------------------------------
    SX = 980                     # sensor / focal point x
    HP = 615                     # rear principal plane x
    im = _panel()
    dr = ImageDraw.Draw(im)
    sa = ease((t - A[4]) / 0.6)
    xa = 1.0 - ease((t - A[7]) / 1.2) if t >= A[7] else 1.0
    eff = sa * xa
    _axis2d(im, 40, 1100, alpha=eff)
    if eff > 0:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        od.rounded_rectangle([272, 228, 578, 492], 18,
                             outline=MUT + (int(255 * eff),), width=2)
        im.alpha_composite(ov)
    for (ex, ehh, esag) in [(300, 120, 26), (385, 105, 18),
                            (470, 118, 24), (550, 108, 20)]:
        _draw_lens(im, ex, AXIS_Y, ehh, esag, alpha=eff)
    _sensor2d(im, SX, half_h=160, alpha=eff, disc_r=10,
              disc_alpha=0.9 * eff)
    for off in (-95, 0, 95):
        _ray2d(im, [(40, AXIS_Y + off), (HP, AXIS_Y + off),
                    (SX, AXIS_Y)], alpha=0.95 * eff, arrow=(off == 0))
    _ftick(im, SX, AXIS_Y, "F\u2032", alpha=eff)
    text_a(im, (110, 84), "The optical center is a plane inside the glass",
           f_big, FG, eff)
    text_a(im, (422, 562), "A real lens \u2014 many elements", f_sm, MUT,
           eff, anchor="mm")
    text_a(im, (SX + 7, AXIS_Y + 162), "Sensor", f_sm, MUT, eff,
           anchor="mm")
    if eff > 0:
        dashed(dr, (HP, 215), (HP, 505), mix(PANEL_BG, CYAN, eff),
               width=3)
    text_a(im, (HP, 180), "Rear principal plane H\u2032", f_lab, CYAN,
           eff, anchor="mm")
    if t >= A[5]:
        # the plane steps OUT of the barrel, ahead of the front element
        a = ease((t - A[5]) / 1.0) * xa
        if a > 0:
            dashed(dr, (205, 215), (205, 505), mix(PANEL_BG, CYAN, a),
                   width=3)
        # M4 stagger: this label at y=180 overlapped the "Rear
        # principal plane H'" label's ink by 36 px (measured:
        # 448-484). Same wording/timing — moved to its own
        # baseline at y=520, below the parked plane's foot, clear
        # of the stack label (y 551+) and the bracket line (595).
        text_a(im, (255, 520), "H\u2032 \u2014 parked in front of the lens",
               f_lab, CYAN, a, anchor="mm")
        # M5/M2: the bracket label's default baseline (y=619) is
        # superimposed by the A[6] band line at y=610 from A[6] on.
        # Give the label its own baseline at y=660, below the band
        # zone (band ink ~597-623), so both stay legible.
        _bracket_a(im, 205, SX, 595,
                   "400 mm of focal length \u2014 in a shorter lens", a,
                   label_y=660)
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "The number is honest \u2014 it is measured from a point that need not sit inside the lens",
                  ease((t - A[6]) / 0.6))
    return im



if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "land"):
        render(1, beat1); render(2, beat2)
    print("CLIPS DONE")
