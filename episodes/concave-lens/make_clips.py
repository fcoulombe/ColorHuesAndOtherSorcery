"""Animated clips for the Concave Lens episode — What is a Concave Lens? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
the same day (Ep46). Four beats rendered at FULL segment length (no
looping in the build), 30 fps true unique frames, timed from the
ASR sentence anchors in timings.json.

3D UPGRADE (owner direction, Dec 27, 2026): the flat drawn lens
diagrams are replaced by a genuine numpy 3D renderer (half-res
HDR, tone-mapped, in the scattering/reflection/convex-lens
pattern). The lens is a real biconcave solid — thin centre, thick
rim, bounded by two spherical surfaces (centres on the axis,
radius RS) and a rim cylinder — and every bundle ray is traced
through both surfaces with Snell's law (n = 1.52). Parallel rays
DIVERGE after the glass; the virtual focal point is found by
tracing the diverged rays backward (dashed virtual rays), the
virtual image by intersecting those backward extensions, and the
page-through-the-lens beat samples a bar-pattern wall along the
refracted view rays, so the minification is computed, not drawn.
Beat 4's eye is a shaded sphere with the focus falling short of
(resp. slid back onto) its back surface, and the Galilean pairing
traces one bundle through a biconvex objective and the biconcave
eyepiece in sequence. All on-screen text, chips, bands, gating
and timings are unchanged from the 2D version — visuals only.
PIL + numpy + stdlib only (the Mac build must run this).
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
GREEN = (110, 220, 130); BLUE = (110, 150, 255)
def _font(name):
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
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.20, 2: 0.25, 3: 0.49}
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
_CINE_PLATE = os.path.join(CLIPS, "plate-glasses.mp4")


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


def _plate_frame():
    """The next graded cinematic plate frame as a finished image —
    for a beat that IS the plate: a photographic hero shot used
    full-frame (panel-flagged by the caller, so render() does not
    key a scene over it a second time)."""
    if (W, H) not in _PLATE_CACHE:
        _PLATE_CACHE[(W, H)] = _PlateBG(_CINE_PLATE, W, H)
    b = _PLATE_CACHE[(W, H)].next()
    return Image.fromarray(np.clip(b, 0, 255).astype(np.uint8))


def render(idx, fn):
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    fd = os.path.join(FRAMES, f"beat{idx}"); os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd):
        os.remove(os.path.join(fd, old))
    for k in range(n):
        fr = fn(k / FPS)
        if _PANEL[0]:
            fr = fr.convert("RGB").convert("RGBA")
        else:
            fr = _cine(fr)
        fr.save(os.path.join(fd, f"{k:04d}.png"))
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

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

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


def _bottom_band():
    """Soft black gradient band across the lower frame (keeps
    lower-frame overlay text legible over bright footage)."""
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
    if a <= 0:
        return
    band = BAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))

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


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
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


def fmark(im, dr, x, y, label, col, alpha=1.0, dy=-26):
    dr.ellipse([x - 6, y - 6, x + 6, y + 6], fill=mix(BG, col, alpha))
    if label:
        text_a(im, (x, y + dy), label, F(FB, 24), col, alpha, anchor="mm")


# ==================================================================
# 3D RENDERER (numpy, half-res HDR — the scattering/reflection/
# convex-lens pattern). Lens solids are axis-aligned (axis = +x
# unless a lens carries another U): a BICONVEX lens is the
# intersection of two spheres; a BICONCAVE lens is the region
# OUTSIDE two spheres (centres on the axis beyond the faces) and
# INSIDE the rim cylinder — thin centre, thick rim. Every ray is
# refracted with Snell's law (n = 1.52) at the surface it meets.
# ==================================================================
RW, RH = 640, 360
N_GLASS = 1.52


def _mk_lens(kind, C0=(0.0, 0.0, 0.0), U=(1.0, 0.0, 0.0)):
    U = np.asarray(U, np.float64); U = U / np.linalg.norm(U)
    C0 = np.asarray(C0, np.float64)
    if kind == "convex":
        R, coff = 2.55, 2.13
        apert = math.sqrt(R * R - coff * coff)
    else:  # concave
        R, coff = 2.55, 2.69
        apert = 1.55
    return {"kind": kind, "C0": C0, "U": U, "R": R, "coff": coff,
            "apert": apert,
            "cen1": C0 - coff * U, "cen2": C0 + coff * U}


CONCAVE0 = _mk_lens("concave")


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
_SUN = _SUN / np.linalg.norm(_SUN)


def _env(d):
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
# Scalar ray tracing through one lens solid
# ------------------------------------------------------------------
def _sph_hit(org, dirv, cen, R):
    oc = org - cen
    b = float(dirv @ oc)
    cc = float(oc @ oc) - R * R
    disc = b * b - cc
    if disc <= 0:
        return None
    sq = math.sqrt(disc)
    return (-b - sq, -b + sq)


def _refract(I, N, eta):
    cosi = -float(I @ N)
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    if k < 0:
        return None
    return eta * I + (eta * cosi - math.sqrt(k)) * N


def _radial(p, L):
    rel = p - L["C0"]
    return rel - (rel @ L["U"]) * L["U"]


def _trace_lens(org, dirv, L, extend=11.0):
    """Trace one ray through lens L. Returns (points, out_dir) with
    both bends computed by Snell's law at the spherical surfaces
    (rim-cylinder exit handled for steep internal rays)."""
    org = np.asarray(org, np.float64)
    dirv = np.asarray(dirv, np.float64)
    dirv = dirv / np.linalg.norm(dirv)
    R, U = L["R"], L["U"]
    if L["kind"] == "convex":
        hA = _sph_hit(org, dirv, L["cen1"], R)
        hB = _sph_hit(org, dirv, L["cen2"], R)
        if hA is None or hB is None:
            return [org, org + dirv * extend], dirv
        t_in = max(hA[0], hB[0])
        if t_in <= 0 or t_in >= min(hA[1], hB[1]):
            return [org, org + dirv * extend], dirv
        cen_in = L["cen1"] if hA[0] >= hB[0] else L["cen2"]
        p_in = org + dirv * t_in
        n_in = (p_in - cen_in) / R
        d_in = _refract(dirv, n_in, 1.0 / N_GLASS)
        if d_in is None:
            return [org, org + dirv * extend], dirv
        best = None
        for cen in (L["cen1"], L["cen2"]):
            h = _sph_hit(p_in, d_in, cen, R)
            if h is not None and h[1] > 1e-4 and (best is None or h[1] < best[0]):
                best = (h[1], cen)
        if best is None:
            return [org, p_in], d_in
        p_out = p_in + d_in * best[0]
        n_out = (p_out - best[1]) / R
        d_out = _refract(d_in, -n_out, N_GLASS)
        if d_out is None:
            d_out = d_in - 2 * float(d_in @ n_out) * n_out
        return [org, p_in, p_out, p_out + d_out * extend], d_out
    # --- biconcave: entry = FAR root of either sphere, at a point
    # outside the other sphere and inside the rim radius ---
    cand = None
    for cen, other in ((L["cen1"], L["cen2"]), (L["cen2"], L["cen1"])):
        h = _sph_hit(org, dirv, cen, R)
        if h is None:
            continue
        t = h[1]
        if t <= 1e-4:
            continue
        p = org + dirv * t
        if float(np.linalg.norm(p - other)) < R - 1e-9:
            continue
        if float(np.linalg.norm(_radial(p, L))) > L["apert"] + 1e-6:
            continue
        edge = L["coff"] - math.sqrt(max(L["R"] ** 2 - L["apert"] ** 2, 0.0))
        if abs(float((p - L["C0"]) @ L["U"])) > edge + 1e-6:
            continue
        if cand is None or t < cand[0]:
            cand = (t, cen)
    if cand is None:
        return [org, org + dirv * extend], dirv
    p_in = org + dirv * cand[0]
    n_out_in = -(p_in - cand[1]) / R     # glass outward normal at entry
    if float(dirv @ n_out_in) > 0:       # ray arriving from inside the rim side
        return [org, org + dirv * extend], dirv
    d_in = _refract(dirv, n_out_in, 1.0 / N_GLASS)
    if d_in is None:
        return [org, org + dirv * extend], dirv
    # exit: NEAR root of either sphere (entering a sphere = leaving
    # the solid), or the rim cylinder's far root
    best = None
    edge_x = L["coff"] - math.sqrt(max(R ** 2 - L["apert"] ** 2, 0.0))
    for cen in (L["cen1"], L["cen2"]):
        h = _sph_hit(p_in, d_in, cen, R)
        if h is not None and h[0] > 1e-4 and (best is None or h[0] < best[0]):
            p = p_in + d_in * h[0]
            if abs(float((p - L["C0"]) @ L["U"])) > edge_x + 0.05:
                continue
            best = (h[0], -(p - cen) / R)
    rel = _radial(p_in, L)
    drel = d_in - (d_in @ U) * U
    a2 = float(drel @ drel)
    if a2 > 1e-9:
        b2 = float(rel @ drel)
        c2 = float(rel @ rel) - L["apert"] ** 2
        disc = b2 * b2 - a2 * c2
        if disc > 0:
            t = (-b2 + math.sqrt(disc)) / a2
            if t > 1e-4 and (best is None or t < best[0]):
                p = p_in + d_in * t
                edge = L["coff"] - math.sqrt(max(L["R"] ** 2 - L["apert"] ** 2, 0.0))
                if abs(float((p - L["C0"]) @ L["U"])) <= edge + 1e-6:
                    best = (t, _radial(p, L) / L["apert"])
    if best is None:
        return [org, p_in], d_in
    p_out = p_in + d_in * best[0]
    d_out = _refract(d_in, -best[1], N_GLASS)
    if d_out is None:
        d_out = d_in - 2 * float(d_in @ best[1]) * best[1]
    return [org, p_in, p_out, p_out + d_out * extend], d_out


def _trace_multi(org, dirv, lenses, extend=11.0):
    """Trace through several lenses in axis order."""
    pts = [np.asarray(org, np.float64)]
    d = np.asarray(dirv, np.float64)
    d = d / np.linalg.norm(d)
    cur = pts[0]
    for L in lenses:
        p, d = _trace_lens(cur, d, L, extend=extend)
        for q in p[1:]:
            pts.append(q)
        cur = pts[-1]
        # restart the next lens from its entry: drop the far point
        pts = pts[:-1]
        cur = pts[-1]
    pts.append(cur + d * extend)
    return pts, d


def _virtual_focal(L):
    """Virtual focal point (world) of a concave lens: trace a
    paraxial parallel ray and cross its BACKWARD extension with
    the axis."""
    org = L["C0"] - L["U"] * 6.0 + np.array([0.0, 0.04, 0.0])
    pts, d = _trace_lens(org, L["U"], L)
    p = pts[-2]
    # axis point nearest approach of the backward line
    rel = p - L["C0"]
    axial = rel @ L["U"]
    perp = rel - axial * L["U"]
    d_ax = d @ L["U"]
    d_pp = d - d_ax * L["U"]
    denom = float(d_pp @ d_pp)
    s = -float(perp @ d_pp) / denom if denom > 1e-9 else 0.0
    return p + d * s


FOCAL_V0 = _virtual_focal(CONCAVE0)   # ~(-2.4, 0, 0) for the unit lens


def _line_intersect(p1, d1, p2, d2):
    """Intersection of two 2D (x, y) lines — for the virtual image."""
    A = np.array([[d1[0], -d2[0]], [d1[1], -d2[1]]], np.float64)
    try:
        s, _ = np.linalg.solve(A, np.array([p2[0] - p1[0], p2[1] - p1[1]]))
    except np.linalg.LinAlgError:
        return None
    return p1 + d1 * s


# ------------------------------------------------------------------
# Vectorised camera-ray shading of the lens solids
# ------------------------------------------------------------------
def _shade_one(org, d, L):
    """Returns (hit, t_in, col, alpha, td_out, P_exit)."""
    R = np.float32(L["R"])
    C0 = L["C0"].astype(np.float32)
    U = L["U"].astype(np.float32)
    cen1 = L["cen1"].astype(np.float32)
    cen2 = L["cen2"].astype(np.float32)
    o = org.astype(np.float32)

    def sph_far(cen):
        oc = o - cen
        b = np.einsum('ijk,k->ij', d, oc)
        cc = float(oc @ oc) - R * R
        disc = b * b - cc
        sq = np.sqrt(np.maximum(disc, 0))
        return -b + sq, disc

    def sph_roots_from(P0, dv, cen):
        oc = P0 - cen[None, None, :]
        b = np.einsum('ijk,ijk->ij', dv, oc)
        cc = np.einsum('ijk,ijk->ij', oc, oc) - R * R
        disc = b * b - cc
        sq = np.sqrt(np.maximum(disc, 0))
        return -b - sq, -b + sq, disc

    if L["kind"] == "convex":
        tn1, tf1, dd1 = sph_roots_from(
            np.broadcast_to(o, (RH, RW, 3)).copy(), d, cen1)
        tn2, tf2, dd2 = sph_roots_from(
            np.broadcast_to(o, (RH, RW, 3)).copy(), d, cen2)
        t_in = np.maximum(tn1, tn2)
        t_far = np.minimum(tf1, tf2)
        hit = (dd1 > 0) & (dd2 > 0) & (t_in > 0.05) & (t_in < t_far)
        P = o[None, None, :] + d * np.maximum(t_in, 0)[..., None]
        cen_in = np.where((tn1 >= tn2)[..., None], cen1[None, None, :],
                          cen2[None, None, :])
        N = (P - cen_in) / R
        mode_cyl = np.zeros_like(hit)
    else:
        tf1, dd1 = sph_far(cen1)
        tf2, dd2 = sph_far(cen2)
        o3 = np.broadcast_to(o, (RH, RW, 3))
        P1 = o3 + d * np.maximum(tf1, 0)[..., None]
        P2c = o3 + d * np.maximum(tf2, 0)[..., None]
        def outside(P, cen):
            return np.sum((P - cen[None, None, :]) ** 2, axis=2) > R * R
        def radial2(P):
            rel = P - C0[None, None, :]
            ax = np.einsum('ijk,k->ij', rel, U)[..., None] * U[None, None, :]
            rr = rel - ax
            return np.sum(rr * rr, axis=2)
        ap2 = np.float32(L["apert"] ** 2)
        edgef = np.float32(L["coff"] - math.sqrt(max(L["R"] ** 2 - L["apert"] ** 2, 0.0)))
        ax1 = np.abs(np.einsum('ijk,k->ij', P1 - C0[None, None, :], U))
        ax2 = np.abs(np.einsum('ijk,k->ij', P2c - C0[None, None, :], U))
        ok1 = (dd1 > 0) & (tf1 > 0.05) & outside(P1, cen2) & (radial2(P1) <= ap2) & (ax1 <= edgef)
        ok2 = (dd2 > 0) & (tf2 > 0.05) & outside(P2c, cen1) & (radial2(P2c) <= ap2) & (ax2 <= edgef)
        # rim cylinder near root, valid where the point is outside both spheres
        rel0 = o - C0
        drel = d - np.einsum('ijk,k->ij', d, U)[..., None] * U[None, None, :]
        rrel = rel0[None, None, :] - (float(rel0 @ U)) * U[None, None, :]
        a2 = np.sum(drel * drel, axis=2)
        b2 = np.einsum('ijk,ijk->ij', drel, np.broadcast_to(rrel, (RH, RW, 3)))
        c2 = float(rel0 @ rel0 - (rel0 @ U) ** 2) - ap2
        discc = b2 * b2 - np.maximum(a2, 1e-9) * c2
        tcyl = np.where(a2 > 1e-9,
                        (-b2 - np.sqrt(np.maximum(discc, 0))) / np.maximum(a2, 1e-9),
                        -1.0)
        Pc = o3 + d * np.maximum(tcyl, 0)[..., None]
        edge = np.float32(L["coff"] - math.sqrt(max(L["R"] ** 2 - L["apert"] ** 2, 0.0)))
        axc0 = np.einsum('ijk,k->ij', Pc - C0[None, None, :], U)
        okc = (discc > 0) & (tcyl > 0.05) & outside(Pc, cen1) & outside(Pc, cen2) \
            & (np.abs(axc0) <= edge)
        INF = np.float32(1e9)
        t1 = np.where(ok1, tf1, INF)
        t2 = np.where(ok2, tf2, INF)
        tc = np.where(okc, tcyl, INF)
        t_in = np.minimum(np.minimum(t1, t2), tc)
        hit = t_in < INF * 0.5
        P = o3 + d * np.where(hit, t_in, 0)[..., None]
        use1 = hit & (t_in == t1)
        use2 = hit & (t_in == t2) & ~use1
        mode_cyl = hit & ~use1 & ~use2
        cen_in = np.where(use1[..., None], cen1[None, None, :],
                          cen2[None, None, :])
        Nsph = -(P - cen_in) / R
        rel = P - C0[None, None, :]
        ax = np.einsum('ijk,k->ij', rel, U)[..., None] * U[None, None, :]
        Ncyl = (rel - ax) / np.float32(L["apert"])
        N = np.where(mode_cyl[..., None], Ncyl, Nsph)
    V = -d
    ndv = np.clip(np.einsum('ijk,ijk->ij', N, V), 0, 1)
    fres = 0.04 + 0.96 * np.power(1.0 - ndv, 5.0)
    eta = np.float32(1.0 / N_GLASS)
    k = 1.0 - eta * eta * (1.0 - ndv * ndv)
    td = eta * d + (eta * ndv - np.sqrt(np.maximum(k, 0)))[..., None] * N
    # exit: convex = far roots; concave = near roots (entering a
    # sphere leaves the solid), plus the rim cylinder far root
    tf1, tf2 = None, None
    ex1, ex2, exc = None, None, None
    r1a, r1b, _ = sph_roots_from(P, td, cen1)
    r2a, r2b, _ = sph_roots_from(P, td, cen2)
    if L["kind"] == "convex":
        ex1, ex2 = r1b, r2b
    else:
        ex1, ex2 = r1a, r2a
    INF = np.float32(1e9)
    e1 = np.where(ex1 > 1e-3, ex1, INF)
    e2 = np.where(ex2 > 1e-3, ex2, INF)
    if L["kind"] == "concave":
        edgef2 = np.float32(L["coff"] - math.sqrt(max(L["R"] ** 2 - L["apert"] ** 2, 0.0)))
        for _e in ("e1", "e2"):
            pass
        Pe1 = P + td * np.where(e1 < INF * 0.5, e1, 0)[..., None]
        Pe2 = P + td * np.where(e2 < INF * 0.5, e2, 0)[..., None]
        axe1 = np.abs(np.einsum('ijk,k->ij', Pe1 - C0[None, None, :], U))
        axe2 = np.abs(np.einsum('ijk,k->ij', Pe2 - C0[None, None, :], U))
        e1 = np.where(axe1 <= edgef2 + 0.05, e1, INF)
        e2 = np.where(axe2 <= edgef2 + 0.05, e2, INF)
    if L["kind"] == "concave":
        rel = P - C0[None, None, :]
        axc = np.einsum('ijk,k->ij', rel, U)
        relr = rel - axc[..., None] * U[None, None, :]
        tdr = td - np.einsum('ijk,k->ij', td, U)[..., None] * U[None, None, :]
        a2 = np.sum(tdr * tdr, axis=2)
        b2 = np.einsum('ijk,ijk->ij', tdr, relr)
        c2v = np.sum(relr * relr, axis=2) - np.float32(L["apert"] ** 2)
        discc = b2 * b2 - np.maximum(a2, 1e-9) * c2v
        exc = np.where((discc > 0) & (a2 > 1e-9),
                       (-b2 + np.sqrt(np.maximum(discc, 0))) / np.maximum(a2, 1e-9),
                       -1.0)
        ec = np.where(exc > 1e-3, exc, INF)
        Pexc = P + td * np.where(ec < INF * 0.5, ec, 0)[..., None]
        axex = np.einsum('ijk,k->ij', Pexc - C0[None, None, :], U)
        edge2 = np.float32(L["coff"] - math.sqrt(max(L["R"] ** 2 - L["apert"] ** 2, 0.0)))
        ec = np.where(np.abs(axex) <= edge2 + 0.05, ec, INF)
    else:
        ec = np.full_like(e1, INF)
    t_exit = np.minimum(np.minimum(e1, e2), ec)
    t_exit = np.where(t_exit < INF * 0.5, t_exit, 0.0)
    P2 = P + td * t_exit[..., None]
    use1 = (t_exit == e1) & (t_exit > 0)
    usec = (t_exit == ec) & (t_exit > 0) & ~use1 & (L["kind"] == "concave")
    cen_out = np.where(use1[..., None], cen1[None, None, :],
                       cen2[None, None, :])
    if L["kind"] == "convex":
        N2 = (P2 - cen_out) / R
    else:
        rel = P2 - C0[None, None, :]
        ax = np.einsum('ijk,k->ij', rel, U)[..., None] * U[None, None, :]
        Ncyl2 = (rel - ax) / np.float32(L["apert"])
        N2 = np.where(usec[..., None], Ncyl2, -(P2 - cen_out) / R)
    eta2 = np.float32(N_GLASS)
    cosi2 = np.clip(np.einsum('ijk,ijk->ij', td, N2), 0, 1)
    k2 = 1.0 - eta2 * eta2 * (1.0 - cosi2 * cosi2)
    tir = k2 < 0
    td_out = eta2 * td - (eta2 * cosi2 - np.sqrt(np.maximum(k2, 0)))[..., None] * N2
    refl_in = td - 2.0 * np.einsum('ijk,ijk->ij', td, N2)[..., None] * N2
    td_out = np.where(tir[..., None], refl_in, td_out)
    td_out = td_out / np.maximum(
        np.linalg.norm(td_out, axis=2, keepdims=True), 1e-6)
    Rr = 2.0 * ndv[..., None] * N - V
    Rr = Rr / np.maximum(np.linalg.norm(Rr, axis=2, keepdims=True), 1e-6)
    env_r = _env(Rr)
    spec = np.power(np.clip(np.einsum('ijk,k->ij', Rr, _SUN), 0, 1), 90.0)
    wrap = np.clip((np.einsum('ijk,k->ij', N, _SUN) + 0.6) / 1.6, 0, 1)
    thick = np.clip(t_exit, 0, 3)
    body = np.asarray((0.045, 0.095, 0.155), np.float32)[None, None, :] \
        * (0.40 + 1.05 * wrap[..., None]) \
        * np.exp(-thick[..., None]
                 * np.asarray((0.10, 0.05, 0.02), np.float32)[None, None, :])
    if L["kind"] == "concave":
        body = np.where(mode_cyl[..., None], body * 0.45, body)
    rim = np.power(1.0 - ndv, 3.0)
    col = env_r * (fres[..., None] * 2.2) + body \
        + (rim * (0.25 + 0.75 * wrap))[..., None] \
        * np.asarray((0.10, 0.16, 0.24), np.float32)[None, None, :] \
        + (spec * 3.5)[..., None] \
        * np.asarray((1.0, 0.93, 0.78), np.float32)[None, None, :]
    alpha = np.clip(0.26 + 1.05 * fres, 0, 0.94)
    return hit, np.where(hit, t_in, np.float32(1e9)), col.astype(np.float32), \
        alpha.astype(np.float32), td_out, P2


def _wall_pattern_at(P):
    """Bar-pattern page wall radiance at world points P (..., 3):
    light page, darker grey bars (no readable text, by design)."""
    y = P[..., 1]
    inside = (np.abs(y) < 2.3) & (np.abs(P[..., 2]) < 3.4)
    frac = ((y + 2.3) / 0.52) % 1.0
    bar = (frac < 0.42).astype(np.float32)
    lum = 0.50 - 0.30 * bar
    col = np.stack([lum * 1.02, lum * 1.0, lum * 0.94], axis=-1) \
        .astype(np.float32)
    return np.where(inside[..., None], col,
                    np.zeros_like(col)), inside


_MOTE_RNG = np.random.RandomState(4301)
_MOTES = []
for _ in range(90):
    _MOTES.append((_MOTE_RNG.uniform(-6.5, 6.5), _MOTE_RNG.uniform(-2.4, 2.6),
                   _MOTE_RNG.uniform(-1.8, 1.8), _MOTE_RNG.uniform(0, 6.28),
                   _MOTE_RNG.uniform(0.3, 1.0)))


def _render_scene(cam, t, ray_specs, lenses=None, paper=None,
                  backwall=None, eye=None, glow_pt=None, glow_gain=1.0,
                  exposure=1.12):
    """Render one 3D frame. Returns (full-res RGBA image, info);
    info carries projected ray polylines and the virtual focal
    point of the first concave lens."""
    if lenses is None:
        lenses = [CONCAVE0]
    org = cam.pos.astype(np.float64)
    d = cam.rays()
    hdr = _env(d)
    light_pt = np.asarray(glow_pt, np.float64) if glow_pt is not None \
        else (lenses[0]["C0"] if lenses else np.zeros(3))
    # --- floor plane y = -2.60 ---
    tfloor = (-2.60 - org[1]) / np.where(np.abs(d[..., 1]) < 1e-6, 1e-6,
                                         d[..., 1])
    Pf = org[None, None, :] + d * tfloor[..., None]
    Lv = light_pt[None, None, :] - Pf
    dist = np.sqrt(np.sum(Lv * Lv, axis=2)) + 1e-4
    diff = np.clip(Lv[..., 1] / dist, 0, 1) / (1.0 + dist * dist * 0.22)
    pool = (diff * 0.9)[..., None] \
        * np.asarray((1.0, 0.80, 0.45), np.float32)[None, None, :]
    C0f = lenses[0]["C0"] if lenses else np.zeros(3)
    shad = np.exp(-(((Pf[..., 0] - C0f[0]) ** 2) / 2.6
                    + ((Pf[..., 2] - C0f[2]) ** 2) / 0.9))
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
    # --- bar-pattern back wall (the page, beat 3) ---
    if backwall is not None:
        denom = d[..., 0]
        twall = (backwall - org[0]) / np.where(np.abs(denom) < 1e-6, 1e-6, denom)
        Pw = org[None, None, :] + d * twall[..., None]
        wcol, winside = _wall_pattern_at(Pw)
        mw = (twall > 0.05) & winside
        hdr = np.where(mw[..., None], wcol, hdr)
    # --- paper / screen quad ---
    paper_mask = None
    if paper is not None:
        pc, pn, pu, pv, hw, hh = paper
        denom = np.einsum('ijk,k->ij', d, pn.astype(np.float32))
        tp = ((pc - org) @ pn) / np.where(np.abs(denom) < 1e-6, 1e-6, denom)
        Pp = org[None, None, :] + d * tp[..., None]
        rel = Pp - pc[None, None, :]
        lu = np.einsum('ijk,k->ij', rel, pu.astype(np.float32))
        lv = np.einsum('ijk,k->ij', rel, pv.astype(np.float32))
        paper_mask = (tp > 0.05) & (np.abs(lu) < hw) & (np.abs(lv) < hh)
        sunl = np.clip(np.einsum('ijk,k->ij', np.broadcast_to(
            pn.astype(np.float32)[None, None, :], (RH, RW, 3)), _SUN), 0, 1)
        pcol = np.asarray((0.40, 0.40, 0.38), np.float32)[None, None, :] \
            * (0.30 + 0.70 * sunl[..., None])
        hdr = np.where(paper_mask[..., None], pcol, hdr)
    # --- eye sphere (beat 4) ---
    eye_t = None
    if eye is not None:
        ec, er = eye
        oc = org - ec
        b = np.einsum('ijk,k->ij', d, oc.astype(np.float32))
        cc = float(oc @ oc) - er * er
        disc = b * b - cc
        sq = np.sqrt(np.maximum(disc, 0))
        te = -b - sq
        Pe = org[None, None, :] + d * np.maximum(te, 0)[..., None]
        Ne = (Pe - ec[None, None, :]) / er
        dif = np.clip(np.einsum('ijk,k->ij', Ne, _SUN), 0, 1)
        ecol = np.asarray((0.16, 0.13, 0.11), np.float32)[None, None, :] \
            * (0.25 + 0.85 * dif[..., None])
        look = np.clip(np.einsum('ijk,k->ij', Ne,
                                 np.asarray((-1, 0, 0), np.float32)), 0, 1)
        iris = np.clip((look - 0.90) / 0.08, 0, 1)
        pupil = np.clip((look - 0.975) / 0.02, 0, 1)
        ecol = ecol * (1 - iris[..., None]) \
            + iris[..., None] * np.asarray((0.10, 0.16, 0.30), np.float32)[None, None, :]
        ecol = ecol * (1 - pupil[..., None]) + pupil[..., None] * 0.01
        spec = np.power(np.clip(np.einsum('ijk,ijk->ij',
                        2 * np.einsum('ijk,k->ij', Ne, _SUN)[..., None] * Ne
                        - _SUN[None, None, :], -d), 0, 1), 60.0)
        ecol = ecol + (spec * 1.4)[..., None] \
            * np.asarray((1.0, 0.95, 0.85), np.float32)[None, None, :]
        m_eye = (disc > 0) & (te > 0.05)
        eye_t = np.where(m_eye, te, np.float32(1e9))
        hdr = np.where(m_eye[..., None], ecol, hdr)
    # --- trace the bundle rays and stamp their glow ---
    info = {"polys": [], "vfocal_xy": None}
    glow = np.zeros((RH, RW, 3), np.float32)
    for spec in ray_specs:
        if "points" in spec:
            pts = [np.asarray(p, np.float64) for p in spec["points"]]
        elif lenses:
            pts, _d = _trace_multi(spec["origin"], spec["dir"], lenses,
                                   extend=spec.get("extend", 11.0))
        else:
            o = np.asarray(spec["origin"], np.float64)
            dv = np.asarray(spec["dir"], np.float64)
            dv = dv / np.linalg.norm(dv)
            pts = [o, o + dv * spec.get("extend", 11.0)]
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
    for (mx, my, mz, ph, zz) in _MOTES:
        pp = cam.project((mx + 0.25 * math.sin(0.11 * t + ph),
                          my + 0.20 * math.cos(0.09 * t + ph * 1.7), mz))
        if pp:
            _stamp(glow, pp[0] / 2, pp[1] / 2, 2, (0.55, 0.65, 0.85),
                   0.05 * zz)
    hdr = hdr + glow
    # --- the glass itself ---
    for L in lenses:
        hit, tg, gcol, galpha, td_out, P2 = _shade_one(cam.pos, d, L)
        if backwall is not None:
            denom2 = td_out[..., 0]
            tw2 = (backwall - P2[..., 0]) / np.where(
                np.abs(denom2) < 1e-6, 1e-6, denom2)
            Pw2 = P2 + td_out * np.maximum(tw2, 0)[..., None]
            wcol, winside = _wall_pattern_at(Pw2)
            through = np.where((winside & (tw2 > 0.01))[..., None], wcol,
                               _env(td_out))
            through = through * np.asarray((0.82, 0.92, 1.05), np.float32)
        else:
            through = _env(td_out) * np.asarray((0.82, 0.92, 1.05), np.float32)
        lens_col = through * (1 - galpha[..., None]) + gcol
        lens_col = lens_col + glow * 0.45
        nearer = hit if eye_t is None else (hit & (tg < eye_t))
        hdr = np.where(nearer[..., None], lens_col, hdr)
    # --- focal glow point (the eye beat's focus) ---
    if glow_pt is not None and glow_gain > 0.003:
        pp = cam.project(np.asarray(glow_pt, np.float64))
        if pp:
            info["focal_xy"] = (pp[0], pp[1])
            pulse = 0.9 + 0.18 * math.sin(t * 5.1)
            _stamp(hdr, pp[0] / 2, pp[1] / 2, 26, (1.0, 0.82, 0.45),
                   0.50 * glow_gain * pulse)
            _stamp(hdr, pp[0] / 2, pp[1] / 2, 11, (1.0, 0.90, 0.62),
                   0.90 * glow_gain * pulse)
            _stamp(hdr, pp[0] / 2, pp[1] / 2, 5, (1.0, 0.97, 0.88),
                   1.4 * glow_gain)
    for L in lenses:
        if L["kind"] == "concave":
            vf = _virtual_focal(L)
            pp = cam.project(vf)
            if pp:
                info["vfocal_xy"] = (pp[0], pp[1])
                info["vfocal_world"] = vf
            break
    im = _r3_finish(hdr, exposure=exposure)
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


def _arrow_ov(im, cam, base, top, col, alpha=1.0, width=5):
    """Projected upright arrow (object / virtual image) drawn as a
    full-res overlay from its 3D base and top points."""
    pb = cam.project(base)
    pt = cam.project(top)
    if not pb or not pt or alpha <= 0:
        return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    c = col + (int(255 * clamp(alpha)),)
    dr.line([pb[0], pb[1], pt[0], pt[1]], fill=c, width=width)
    dr.polygon([(pt[0], pt[1] - 14), (pt[0] - 8, pt[1] + 4),
                (pt[0] + 8, pt[1] + 4)], fill=c)
    dr.line([pb[0] - 12, pb[1], pb[0] + 12, pb[1]], fill=c, width=width)
    im.alpha_composite(ov)


# ==================================================================
# 2D CONSTRUCTIONS (Dec 28, 2026 — optics 2D construction standard,
# doc-review/optics-2d-construction-standard-2026-12-28.md): the
# ray constructions of beats 1-4 are redrawn as clean 2D diagrams
# on the dark panel (no plate under a construction; render()
# bypasses the plate composite while _PANEL is set). True circular-
# arc profiles at hero size, coarse strokes, stepped build-up,
# clean exits. Beat 1's opening (t < A[2]) is NOT a construction:
# it is the cinematic plate itself, full-frame (the rendered 3D
# element once keyed over it was removed Dec 31, 2026 under the
# owner's hybrid ruling — see the beat-1 branch). Beat 3's
# page-through-the-lens passage (A[7] <= t < A[8]) was a rendered
# bar-pattern scene until Dec 31, 2026, when the optics icon audit
# replaced it with a photographic plate (clips/plate-page.png) —
# see the beat-3 branch for the record. All text
# wording, anchors and gating are the pre-redraw ones; the only
# added words are the mandated introduction labels (the lens name
# "Concave lens" from the script itself, and the "C" centre-of-
# curvature symbols of amended standard section 2).
# Geometry is computed in the plane: profiles from circular arcs,
# rays refracted with Snell's law (n = 1.52) at both surfaces, so
# the spread, the virtual focal point and the virtual image are
# traced, not sketched.
# ==================================================================
PANEL_BG = (10, 10, 14)
GLASS = (120, 170, 255)
GLASS_EDGE = (200, 220, 255)
AXIS_Y = 360
R2D = 260.0      # radius of curvature of each hero concave surface
TC2D = 28.0      # centre thickness of the hero profile
AP2D = 160.0     # half-aperture (hero lens height 320 px)

_PANEL = [False]


def _set_panel(v):
    _PANEL[0] = bool(v)


def _panel_im():
    im = Image.new("RGBA", (W, H), PANEL_BG + (255,))
    _paste_top_band(im, 1.0)
    return im


def _ac(col, a):
    # Pre-blended against the panel: ImageDraw replaces pixels (it
    # does not alpha-blend), and render() drops the alpha channel
    # for panel frames, so a translucent RGBA ink would ship at
    # full brightness and every fade would pop. Returning the
    # panel-mixed opaque color makes fades real on the uniform
    # panel ground.
    return mix(PANEL_BG, col, clamp(a)) + (255,)


def _line2(dr, p0, p1, col, a, width=6, glow=False):
    if a <= 0:
        return
    if glow:
        dr.line([p0, p1], fill=_ac(col, a * 0.22), width=width + 6)
    dr.line([p0, p1], fill=_ac(col, a), width=width)


def _arrow_head(dr, p, ang, col, a, size=15):
    if a <= 0:
        return
    for da in (2.65, -2.65):
        q = (p[0] + size * math.cos(ang + da),
             p[1] + size * math.sin(ang + da))
        dr.line([p, q], fill=_ac(col, a), width=5)


def _ray2(dr, pts, col, a, width=6, arrow=True):
    if a <= 0 or len(pts) < 2:
        return
    for i in range(len(pts) - 1):
        _line2(dr, pts[i], pts[i + 1], col, a, width, glow=True)
    if arrow:
        p0, p1 = pts[-2], pts[-1]
        _arrow_head(dr, p1, math.atan2(p1[1] - p0[1], p1[0] - p0[0]),
                    col, a)


def _dashed2(dr, p0, p1, col, a, width=5, dash=16, gap=12):
    if a <= 0:
        return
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
                fill=_ac(col, a), width=width)
        t += dash + gap


def _dashed_circle(dr, c, r, col, a, width=4, dash=14, gap=10):
    if a <= 0:
        return
    step = (dash + gap) / r
    dang = dash / r
    th = 0.0
    while th < 2 * math.pi:
        th2 = min(2 * math.pi, th + dang)
        n = max(2, int((th2 - th) * r / 8))
        pts = [(c[0] + r * math.cos(th + (th2 - th) * i / n),
                c[1] + r * math.sin(th + (th2 - th) * i / n))
               for i in range(n + 1)]
        dr.line(pts, fill=_ac(col, a), width=width)
        th += step


def _axis2(dr, x0, x1, a, y=AXIS_Y):
    if a <= 0:
        return
    dr.line([(x0, y), (x1, y)], fill=_ac(MUT, a), width=3)
    _arrow_head(dr, (x1, y), 0.0, MUT, a, size=13)


def _sag(R, ap):
    return R - math.sqrt(max(R * R - ap * ap, 0.0))


def _spec(cx, kind, R, tc, ap, y0=AXIS_Y):
    return {"cx": float(cx), "kind": kind, "R": float(R),
            "tc": float(tc), "ap": float(ap), "y0": float(y0)}


HERO = _spec(640, "concave", R2D, TC2D, AP2D)
HERO1 = _spec(640, "concave", R2D, TC2D, AP2D, y0=385)


def _lens_poly(sp):
    cx, R, tc, ap, y0 = sp["cx"], sp["R"], sp["tc"], sp["ap"], sp["y0"]
    n = 28
    pts = []
    amax = math.asin(ap / R)
    if sp["kind"] == "concave":
        ccx = cx - tc / 2 - R
        for i in range(n + 1):
            th = -amax + 2 * amax * i / n
            pts.append((ccx + R * math.cos(th), y0 + R * math.sin(th)))
        ccx2 = cx + tc / 2 + R
        for i in range(n + 1):
            phi = amax - 2 * amax * i / n
            pts.append((ccx2 - R * math.cos(phi), y0 + R * math.sin(phi)))
    else:
        ccx = cx - tc / 2 + R
        for i in range(n + 1):
            th = math.pi - amax + 2 * amax * i / n
            pts.append((ccx + R * math.cos(th), y0 + R * math.sin(th)))
        ccx2 = cx + tc / 2 - R
        for i in range(n + 1):
            phi = -amax + 2 * amax * i / n
            pts.append((ccx2 + R * math.cos(phi), y0 + R * math.sin(phi)))
    return pts


def _draw_lens2(im, dr, sp, a, label=None):
    if a <= 0:
        return
    pts = _lens_poly(sp)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.polygon(pts, fill=GLASS + (int(95 * a),))
    od.line(pts + [pts[0]], fill=_ac(GLASS_EDGE, a), width=6,
            joint="curve")
    im.alpha_composite(ov)
    cx, ap, y0 = sp["cx"], sp["ap"], sp["y0"]
    col = _ac(GLASS_EDGE, a)
    if sp["kind"] == "concave":
        dr.polygon([(cx - 11, y0 - ap - 14), (cx + 11, y0 - ap - 14),
                    (cx, y0 - ap + 2)], fill=col)
        dr.polygon([(cx - 11, y0 + ap + 14), (cx + 11, y0 + ap + 14),
                    (cx, y0 + ap - 2)], fill=col)
    else:
        dr.polygon([(cx - 11, y0 - ap + 2), (cx + 11, y0 - ap + 2),
                    (cx, y0 - ap - 14)], fill=col)
        dr.polygon([(cx - 11, y0 + ap - 2), (cx + 11, y0 + ap - 2),
                    (cx, y0 + ap + 14)], fill=col)
    if label:
        text_a(im, (cx, y0 + ap + 36), label, F(FB, 24), GLASS_EDGE, a,
               anchor="mm")


def _parent_spheres(im, dr, sp, a):
    """Amended standard section 2 (mandatory for Ep45): each dished
    surface's arc extended DASHED into its full parent circle; the
    centres of curvature sit on the OPPOSITE side of each surface
    (outside the glass), marked cross + dot on the axis with a "C"
    label, and a dashed radius line from each centre to its arc."""
    if a <= 0:
        return
    cx, R, tc, y0 = sp["cx"], sp["R"], sp["tc"], sp["y0"]
    ccxL = cx - tc / 2 - R
    ccxR = cx + tc / 2 + R
    _dashed_circle(dr, (ccxL, y0), R, GLASS_EDGE, a * 0.8)
    _dashed_circle(dr, (ccxR, y0), R, GLASS_EDGE, a * 0.8)
    for ccx, ang in ((ccxL, -0.87), (ccxR, math.pi + 0.87)):
        p = (ccx + R * math.cos(ang), y0 + R * math.sin(ang))
        _dashed2(dr, (ccx, y0), p, GLASS_EDGE, a * 0.9, width=4,
                 dash=12, gap=9)
        dr.line([(ccx - 10, y0), (ccx + 10, y0)], fill=_ac(FG, a),
                width=4)
        dr.line([(ccx, y0 - 10), (ccx, y0 + 10)], fill=_ac(FG, a),
                width=4)
        dr.ellipse([ccx - 4, y0 - 4, ccx + 4, y0 + 4], fill=_ac(FG, a))
        text_a(im, (ccx, y0 + 30), "C", F(FR, 21), FG, a, anchor="mm")


def _refract2(d, n, eta):
    cosi = -(d[0] * n[0] + d[1] * n[1])
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    if k < 0:
        return None
    f = eta * cosi - math.sqrt(k)
    return (eta * d[0] + f * n[0], eta * d[1] + f * n[1])


def _trace2d(o, d, sp):
    """Trace one ray through the 2D profile sp with Snell's law at
    both surfaces. Returns (pts, d_out); pts = [o, p_in, p_out,
    p_far] (or [o, o + d*1200] on a miss)."""
    cx, R, tc, ap, y0 = sp["cx"], sp["R"], sp["tc"], sp["ap"], sp["y0"]
    ox, oy = o
    dx, dy = d
    L = math.hypot(dx, dy)
    dx, dy = dx / L, dy / L
    miss = [(ox, oy), (ox + dx * 1200, oy + dy * 1200)]
    if sp["kind"] == "concave":
        cens = [(cx - tc / 2 - R, y0), (cx + tc / 2 + R, y0)]
    else:
        cens = [(cx - tc / 2 + R, y0), (cx + tc / 2 - R, y0)]

    def roots(px, py, vx, vy, c):
        ex, ey = px - c[0], py - c[1]
        b = vx * ex + vy * ey
        cc = ex * ex + ey * ey - R * R
        disc = b * b - cc
        if disc <= 0:
            return None
        sq = math.sqrt(disc)
        return (-b - sq, -b + sq)

    if sp["kind"] == "concave":
        cand = None
        for i, c in enumerate(cens):
            r = roots(ox, oy, dx, dy, c)
            if r is None:
                continue
            t = r[1]
            if t <= 1e-6:
                continue
            p = (ox + dx * t, oy + dy * t)
            other = cens[1 - i]
            if math.hypot(p[0] - other[0], p[1] - other[1]) < R - 1e-9:
                continue
            if abs(p[1] - y0) > ap + 1e-6:
                continue
            if cand is None or t < cand[0]:
                cand = (t, c)
        if cand is None:
            return miss, (dx, dy)
        t, c = cand
        pin = (ox + dx * t, oy + dy * t)
        n_out = (-(pin[0] - c[0]) / R, -(pin[1] - c[1]) / R)
        din = _refract2((dx, dy), n_out, 1.0 / N_GLASS)
        if din is None:
            return miss, (dx, dy)
        rim_half = tc / 2 + _sag(R, ap)
        best = None
        for c2 in cens:
            r = roots(pin[0], pin[1], din[0], din[1], c2)
            if r is None:
                continue
            t2 = r[0]
            if t2 <= 1e-4:
                continue
            p = (pin[0] + din[0] * t2, pin[1] + din[1] * t2)
            if abs(p[0] - cx) > rim_half + 0.05:
                continue
            if abs(p[1] - y0) > ap + 1.0:
                continue
            if best is None or t2 < best[0]:
                best = (t2, ((p[0] - c2[0]) / R, (p[1] - c2[1]) / R))
        if abs(din[1]) > 1e-9:
            for sgn in (1, -1):
                t2 = ((y0 + sgn * ap) - pin[1]) / din[1]
                if t2 > 1e-4:
                    p = (pin[0] + din[0] * t2, pin[1] + din[1] * t2)
                    if abs(p[0] - cx) <= rim_half + 1e-6 and \
                            (best is None or t2 < best[0]):
                        best = (t2, (0.0, -float(sgn)))
        if best is None:
            return [(ox, oy), pin], din
        t2, nrm = best
        pout = (pin[0] + din[0] * t2, pin[1] + din[1] * t2)
        dout = _refract2(din, nrm, N_GLASS)
        if dout is None:
            dout = din
        return [(ox, oy), pin, pout,
                (pout[0] + dout[0] * 1200, pout[1] + dout[1] * 1200)], dout
    r1 = roots(ox, oy, dx, dy, cens[0])
    r2 = roots(ox, oy, dx, dy, cens[1])
    if r1 is None or r2 is None:
        return miss, (dx, dy)
    tin = max(r1[0], r2[0])
    tfar = min(r1[1], r2[1])
    if tin <= 0 or tin >= tfar:
        return miss, (dx, dy)
    pin = (ox + dx * tin, oy + dy * tin)
    cin = cens[0] if r1[0] >= r2[0] else cens[1]
    n_out = ((pin[0] - cin[0]) / R, (pin[1] - cin[1]) / R)
    din = _refract2((dx, dy), n_out, 1.0 / N_GLASS)
    if din is None:
        return miss, (dx, dy)
    best = None
    for c2 in cens:
        r = roots(pin[0], pin[1], din[0], din[1], c2)
        if r is None:
            continue
        t2 = r[1]
        if t2 > 1e-4 and (best is None or t2 < best[0]):
            p = (pin[0] + din[0] * t2, pin[1] + din[1] * t2)
            best = (t2, ((p[0] - c2[0]) / R, (p[1] - c2[1]) / R))
    if best is None:
        return [(ox, oy), pin], din
    t2, nrm = best
    pout = (pin[0] + din[0] * t2, pin[1] + din[1] * t2)
    dout = _refract2(din, (-nrm[0], -nrm[1]), N_GLASS)
    if dout is None:
        dout = din
    return [(ox, oy), pin, pout,
            (pout[0] + dout[0] * 1200, pout[1] + dout[1] * 1200)], dout


def _trim_x(pts, xmax):
    out = [pts[0]]
    for i in range(len(pts) - 1):
        p, q = pts[i], pts[i + 1]
        if q[0] <= xmax:
            out.append(q)
        else:
            if q[0] - p[0] > 1e-9:
                s = (xmax - p[0]) / (q[0] - p[0])
                out.append((p[0] + (q[0] - p[0]) * s,
                            p[1] + (q[1] - p[1]) * s))
            break
    return out


def _vfocal_x(sp):
    """Virtual focal point x of the 2D profile: back-project a
    paraxial traced ray to the axis."""
    pts, dout = _trace2d((sp["cx"] - 600, sp["y0"] - 30), (1, 0), sp)
    if len(pts) < 3 or abs(dout[1]) < 1e-9:
        return sp["cx"] - 250.0
    p = pts[-2]
    t = (sp["y0"] - p[1]) / dout[1]
    return p[0] + dout[0] * t


def _fmark2(im, dr, x, a, label="F"):
    if a <= 0:
        return
    _dashed2(dr, (x, AXIS_Y - 9), (x, AXIS_Y + 9), CYAN, a, width=4,
             dash=6, gap=4)
    dr.ellipse([x - 5, AXIS_Y - 5, x + 5, AXIS_Y + 5], fill=_ac(CYAN, a))
    if label:
        text_a(im, (x, AXIS_Y + 30), label, F(FB, 24), CYAN, a,
               anchor="mm")


def _obj_arrow(dr, x, top_y, col, a, width=8):
    if a <= 0:
        return
    dr.line([(x, AXIS_Y), (x, top_y)], fill=_ac(col, a), width=width)
    dr.polygon([(x, top_y - 16), (x - 9, top_y + 4), (x + 9, top_y + 4)],
               fill=_ac(col, a))
    dr.line([(x - 13, AXIS_Y), (x + 13, AXIS_Y)], fill=_ac(col, a),
            width=width)


def _virt_arrow(dr, x, top_y, col, a):
    if a <= 0:
        return
    _dashed2(dr, (x, AXIS_Y), (x, top_y), col, a, width=6, dash=10,
             gap=7)
    for sgn in (-1, 1):
        _line2(dr, (x, top_y - 16),
               (x + sgn * 9, top_y + 4), col, a, width=4)
    _dashed2(dr, (x - 13, AXIS_Y), (x + 13, AXIS_Y), col, a, width=6,
             dash=8, gap=6)


def _eye_glyph(dr, cx, cy, a):
    if a <= 0:
        return
    dr.ellipse([cx - 52, cy - 30, cx + 52, cy + 30],
               outline=_ac(FG, a), width=5)
    dr.ellipse([cx + 14, cy - 14, cx + 44, cy + 14],
               outline=_ac(FG, a), width=5)
    dr.ellipse([cx + 24, cy - 6, cx + 36, cy + 6], fill=_ac(FG, a))


def _line_int2(p1, d1, p2, d2):
    det = -d1[0] * d2[1] + d2[0] * d1[1]
    if abs(det) < 1e-12:
        return None
    rx, ry = p2[0] - p1[0], p2[1] - p1[1]
    s = (rx * (-d2[1]) + d2[0] * ry) / det
    return (p1[0] + d1[0] * s, p1[1] + d1[1] * s)




# ==================================================================
# BEAT 1 — Thin in the Middle
# ==================================================================
_B1_CAM_A = ((-4.8, 1.6, 7.2), (0.2, -0.1, 0), 50.0)
_B1_CAM_B = ((-3.0, 0.7, 8.4), (0.4, 0.0, 0), 50.0)


def beat1(t):
    A = anchors(1)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        # OPENING (Dec 31, 2026 — owner hybrid ruling: "Fix the 3
        # true hybrids, leave the 2 mild ones"): the plate itself,
        # full-frame. The eyeglasses photograph IS the hero shot
        # of a real concave lens — minus lenses, thin in the
        # middle and thick at the rim — and it now carries the
        # opening alone; the glossy rendered biconcave element
        # that used to be luminance-keyed over it (a fake-3D-over-
        # photo hybrid) is gone. Shape and behavior are taught by
        # the 2D construction that follows at A[2]. Panel-flagged:
        # the photograph is used exactly as graded, never keyed
        # over itself. Narration names no visual here — untouched.
        _set_panel(True)
        im = _plate_frame().convert("RGBA")
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Thin in the middle, thick at the rim", f_big,
               FG, hdr_gate(t))
        if t >= A[1]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "Where the convex gathers, the concave scatters",
                      ease((t - A[1]) / 0.6))
        return im
    # MAIN CONSTRUCTION (2D panel): axis -> biconcave profile, named,
    # with each surface's parent sphere at the introduction ->
    # parallel bundle spreading wider than it arrived.
    _set_panel(True)
    im = _panel_im()
    dr = ImageDraw.Draw(im)
    a_lens = ease((t - A[2]) / 0.8)
    _axis2(dr, 70, 1240, a_lens, y=385)
    a_par = a_lens
    if t >= A[3]:
        a_par = a_lens * (1 - ease((t - A[3]) / 0.6))
    _parent_spheres(im, dr, HERO1, a_par)
    dr = ImageDraw.Draw(im)
    _draw_lens2(im, dr, HERO1, a_lens, label="Concave lens")
    dr = ImageDraw.Draw(im)
    if t >= A[2] + 3.5:
        a_ray = ease((t - A[2] - 3.5) / 0.8)
        for off in (-100, -50, 0, 50, 100):
            pts, _dout = _trace2d((90, 385 + off), (1, 0), HERO1)
            _ray2(dr, _trim_x(pts, 1240), GOLD, a_ray)
    text_a(im, (110, 84), "The concave lens — the inside-out twin", f_big, FG,
           ease((t - A[2]) / 0.6))
    if t >= A[3]:
        _chip(im, dr, (120, 128, 430, 216), "Concave",
              "The shape — dished, hollowed", ease((t - A[3]) / 0.6))
        _chip(im, dr, (850, 128, 1160, 216), "Diverging",
              "The behavior — spreads the light", ease((t - A[3] - 0.3) / 0.6))
    if t >= A[5]:
        text_a(im, (W / 2, 648), "It can never bring light to a point",
               f_lab, CYAN, ease((t - A[5]) / 0.6), anchor="mm")
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "What it makes begins with a point that does not exist",
                  ease((t - A[7]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — The Point the Light Never Visits
# ==================================================================
_B2_SP = _spec(560, "concave", R2D, TC2D, AP2D)
_B2_SCREEN_X = 1000


def beat2(t):
    A = anchors(2)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    _set_panel(True)
    im = _panel_im()
    dr = ImageDraw.Draw(im)
    _axis2(dr, 70, 1240, 1.0)
    _draw_lens2(im, dr, _B2_SP, 1.0)
    dr = ImageDraw.Draw(im)
    offs = (-80, -27, 27, 80)
    traced = []
    for off in offs:
        pts, dout = _trace2d((90, AXIS_Y + off), (1, 0), _B2_SP)
        traced.append((pts, dout))
        _ray2(dr, _trim_x(pts, 1190), GOLD, 0.95)
    vfx = _vfocal_x(_B2_SP)
    if t >= A[1]:
        a = ease((t - A[1]) / 0.8)
        for pts, _dout in traced:
            _dashed2(dr, pts[-2], (vfx, AXIS_Y), CYAN, a)
    if t >= A[2]:
        a = ease((t - A[2]) / 0.6)
        _fmark2(im, dr, vfx, a, "F")
        text_a(im, (vfx, AXIS_Y - 118), "Virtual focal point", F(FB, 26),
               CYAN, a, anchor="mm")
        text_a(im, (270, AXIS_Y + 112),
               "The light behaves as if it came from here",
               f_sm, MUT, ease((t - A[2] - 0.3) / 0.6), anchor="mm")
    if t >= A[3]:
        _chip(im, dr, (120, 560, 520, 648), "Converging lens",
              "Focal length written positive", ease((t - A[3]) / 0.6),
              title_col=FG)
        _chip(im, dr, (760, 560, 1160, 648), "Diverging lens",
              "Focal length written negative", ease((t - A[3] - 0.3) / 0.6),
              title_col=FG)
    if t >= A[6]:
        a = ease((t - A[6]) / 0.6)
        # the screen and the widening patch: the patch half-height
        # is the traced bundle's actual spread at the screen plane
        ys = []
        for pts, dout in traced:
            p = pts[-2]
            s = (_B2_SCREEN_X - p[0]) / dout[0]
            ys.append(p[1] + dout[1] * s)
        half = min(max(abs(y - AXIS_Y) for y in ys), 190.0)
        dr.rectangle([_B2_SCREEN_X - 5, 150, _B2_SCREEN_X + 5, 556],
                     fill=_ac((30, 30, 38), a), outline=_ac(EDGE, a),
                     width=3)
        patch = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        pd = ImageDraw.Draw(patch)
        pd.ellipse([_B2_SCREEN_X - 26, AXIS_Y - half,
                    _B2_SCREEN_X + 26, AXIS_Y + half],
                   fill=(255, 220, 130, int(90 * a)))
        patch = patch.filter(ImageFilter.GaussianBlur(8))
        im.alpha_composite(patch)
        dr = ImageDraw.Draw(im)
        text_a(im, (_B2_SCREEN_X + 30, 200), "Screen", f_sm, MUT, a,
               anchor="lm")
        text_a(im, (615, 150), "The patch widens at a rate set by that distance",
               f_sm, FG, a, anchor="mm")
    text_a(im, (110, 84), "A focal point no ray ever visits", f_big, FG,
           hdr_gate(t))
    return im


# ==================================================================
# BEAT 3 — Only Virtual Images
# ==================================================================
_B3_SP = _spec(620, "concave", R2D, TC2D, AP2D)
_B3_OBJ_X = 210
_B3_OBJ_TOP = (_B3_OBJ_X, AXIS_Y - 145)

_PAGE_PLATE = None


def _page_plate(tau, dur):
    """The beat-3 through-lens photographic plate with a gentle
    push-in (scale 1.00 -> 1.035, smoothstepped across the
    passage). Loaded once and cached."""
    global _PAGE_PLATE
    if _PAGE_PLATE is None:
        _PAGE_PLATE = Image.open(
            os.path.join(CLIPS, "plate-page.png")).convert("RGB")
    u = ease(clamp(tau / dur)) if dur > 0 else 1.0
    s = 1.0 + 0.035 * u
    w2, h2 = int(W * s) + 2, int(H * s) + 2
    im = _PAGE_PLATE.resize((w2, h2), Image.LANCZOS)
    x = (w2 - W) // 2
    y = (h2 - H) // 2
    return im.crop((x, y, x + W, y + H)).convert("RGBA")


def beat3(t):
    A = anchors(3)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if A[7] <= t < A[8]:
        # the page through the lens: a CINEMATIC PHOTOGRAPHIC
        # PLATE (Dec 31, 2026 — optics icon audit, owner: show the
        # phenomenon on a photograph, not a pattern). The plate
        # (clips/plate-page.png) is a generated photograph of a
        # rimmed concave lens standing over a printed page; the
        # print seen through the glass is composited minified to
        # 0.55x, upright — the diverging lens's virtual view,
        # "crisp, upright — and diminished". It replaces the
        # bar-pattern ray-traced render that stood here (the bars
        # were a pattern demo of the same moment). A gentle
        # push-in keeps the still alive; text overlays and gating
        # are unchanged. _set_panel(True) because the plate is a
        # complete photographic frame: render() must NOT pass it
        # through _cine(), whose luminance composite would blend
        # it with the default scene plate (verified in the first
        # icon-audit build — double-exposure in the dark areas).
        _set_panel(True)
        im = _page_plate(t - A[7], A[8] - A[7])
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "Look through it — the page steps back", f_big,
               FG, ease((t - A[7]) / 0.6))
        text_a(im, (640, 648), "Crisp, upright — and diminished", f_lab, GOLD,
               ease((t - A[7] - 0.4) / 0.6), anchor="mm")
        return im
    _set_panel(True)
    im = _panel_im()
    dr = ImageDraw.Draw(im)
    _axis2(dr, 70, 1240, 1.0)
    _draw_lens2(im, dr, _B3_SP, 1.0)
    dr = ImageDraw.Draw(im)
    _obj_arrow(dr, _B3_OBJ_X, _B3_OBJ_TOP[1], FG, 1.0)
    text_a(im, (_B3_OBJ_X, AXIS_Y + 34), "Object", f_sm, MUT, 1.0,
           anchor="mm")
    if t >= A[1]:
        a = ease((t - A[1]) / 0.8)
        traced = []
        for aim_y in (AXIS_Y - 80, AXIS_Y, AXIS_Y + 35):
            dv = (_B3_SP["cx"] - _B3_OBJ_X, aim_y - _B3_OBJ_TOP[1])
            pts, dout = _trace2d(_B3_OBJ_TOP, dv, _B3_SP)
            traced.append((pts, dout))
            _ray2(dr, _trim_x(pts, 1180), GOLD, 0.95 * a)
        vit = _line_int2(traced[0][0][-2], traced[0][1],
                         traced[2][0][-2], traced[2][1])
        if vit is not None:
            for pts, _dout in traced:
                _dashed2(dr, pts[-2], vit, CYAN, a)
            _virt_arrow(dr, vit[0], vit[1], CYAN, a)
            text_a(im, (vit[0], AXIS_Y + 34), "Virtual image", f_sm,
                   CYAN, a, anchor="mm")
    if t >= A[3]:
        _fmark2(im, dr, _vfocal_x(_B3_SP), ease((t - A[3]) / 0.6), "F")
    _eye_glyph(dr, 1150, AXIS_Y, 1.0)
    text_a(im, (1150, AXIS_Y + 56), "The eye", f_sm, MUT, 1.0,
           anchor="mm")
    text_a(im, (110, 84), "Only virtual images — upright, smaller", f_big, FG,
           hdr_gate(t))
    if t >= A[4]:
        text_a(im, (W / 2, 150), "The convex lens's images flip and invert — this one never changes its story",
               f_lab, FG, ease((t - A[4]) / 0.6), anchor="mm")
    # band lines are end-gated: a line owns the y=610 baseline only
    # until the next line's anchor
    if A[6] <= t < A[8]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "The peephole in a door: the whole hallway, upright and miniature",
                  ease((t - A[6]) / 0.6))
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "A specialist — with two great jobs waiting for it",
                  ease((t - A[8]) / 0.6))
    return im



# ==================================================================
# BEAT 4 — Fixing the Eye, and Teaming Up
# ==================================================================
_B4_EYE = (920, AXIS_Y, 150)
_B4_LENS4 = _spec(640, "concave", R2D, 26, 120)
_B4_OBJ_SP = _spec(400, "convex", 340, 44, 105)
_B4_EYE_SP = _spec(820, "concave", R2D, 22, 105)


def _circle_hit(o, d, c, r):
    ex, ey = o[0] - c[0], o[1] - c[1]
    a2 = d[0] * d[0] + d[1] * d[1]
    b = d[0] * ex + d[1] * ey
    cc = ex * ex + ey * ey - r * r
    disc = b * b - a2 * cc
    if disc <= 0 or a2 <= 0:
        return None
    sq = math.sqrt(disc)
    for s in ((-b - sq) / a2, (-b + sq) / a2):
        if s > 1e-4:
            return s
    return None


def _b4_eye_draw(dr, a):
    ecx, ecy, er = _B4_EYE
    if a <= 0:
        return
    dr.ellipse([ecx - er, ecy - er, ecx + er, ecy + er],
               outline=_ac(FG, a), width=5)
    pts = [(ecx + er * math.cos(math.radians(th)),
            ecy + er * math.sin(math.radians(th)))
           for th in range(-42, 43, 3)]
    dr.line(pts, fill=_ac(RED, a), width=6)
    dr.ellipse([ecx - er + 8, ecy - 16, ecx - er + 40, ecy + 16],
               outline=_ac(FG, a), width=4)


def _b4_rays_uncorr(dr, a):
    if a <= 0:
        return
    ecx, ecy, er = _B4_EYE
    focus = (975, AXIS_Y)
    for off in (-115, 0, 115):
        y = AXIS_Y + off
        frontx = ecx - math.sqrt(max(er * er - off * off, 0.0))
        _ray2(dr, [(100, y), (frontx, y), focus], GOLD, 0.95 * a,
              arrow=False)
        d = (focus[0] - frontx, focus[1] - y)
        s = _circle_hit(focus, d, (ecx, ecy), er)
        if s is not None:
            rp = (focus[0] + d[0] * s, focus[1] + d[1] * s)
            _ray2(dr, [focus, rp], GOLD, 0.45 * a, arrow=False)
    dr.ellipse([focus[0] - 7, focus[1] - 7, focus[0] + 7, focus[1] + 7],
               fill=_ac(GOLD, a))


def _b4_rays_corr(dr, a):
    if a <= 0:
        return
    ecx, ecy, er = _B4_EYE
    retina_pt = (ecx + er, AXIS_Y)
    for off in (-60, 0, 60):
        y = AXIS_Y + off
        pts, dout = _trace2d((100, y), (1, 0), _B4_LENS4)
        if len(pts) < 3:
            continue
        pout = pts[-2]
        s = _circle_hit(pout, dout, (ecx, ecy), er)
        if s is None:
            continue
        front = (pout[0] + dout[0] * s, pout[1] + dout[1] * s)
        _ray2(dr, [pts[0], pts[1], pout, front, retina_pt], GOLD,
              0.95 * a, arrow=False)
    dr.ellipse([retina_pt[0] - 7, retina_pt[1] - 7,
                retina_pt[0] + 7, retina_pt[1] + 7], fill=_ac(GOLD, a))


def beat4(t):
    A = anchors(4)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    _set_panel(True)
    if t < A[3] + 0.6:
        # MYOPIA (2D side view): eye in profile, retina arc at the
        # back; parallel rays focus in front of the retina, then
        # the concave lens (true profile, named) spreads them so
        # the focus lands on the retina. The whole construction
        # fades out over 0.6 s when the pairing construction enters.
        im = _panel_im()
        dr = ImageDraw.Draw(im)
        w = ease((t - A[3]) / 0.6) if t >= A[3] else 0.0
        g = 1.0 - w
        if g > 0.003:
            u = ease((t - A[1]) / 0.8) if t >= A[1] else 0.0
            dr.line([(70, AXIS_Y), (770, AXIS_Y)], fill=_ac(MUT, g * 0.7), width=3)
            _b4_eye_draw(dr, g)
            if u < 1.0:
                _b4_rays_uncorr(dr, g * (1 - u))
            if u > 0.0:
                _draw_lens2(im, dr, _B4_LENS4, g * u)
                dr = ImageDraw.Draw(im)
                _b4_rays_corr(dr, g * u)
            a0 = ease(t / 0.8)
            ecx, ecy, er = _B4_EYE
            text_a(im, (ecx + 40, ecy + er + 36), "Retina", f_sm, RED,
                   g * a0, anchor="mm")
            if u < 1.0:
                text_a(im, (975, 178), "Focus falls short of the retina",
                       f_lab, GOLD, g * clamp(1 - 2 * u) * a0, anchor="mm")
                text_a(im, (1105, 445), "Blurred", f_sm, RED,
                       g * (1 - u) * a0, anchor="mm")
            if u > 0.0:
                text_a(im, (1070, 178), "Focus on the retina", f_lab,
                       GOLD, g * clamp(2 * u - 1), anchor="mm")
                text_a(im, (_B4_LENS4["cx"], AXIS_Y + _B4_LENS4["ap"] + 36),
                       "Concave lens", f_sm, CYAN, g * u, anchor="mm")
            if t >= A[2]:
                _paste_band(im, g * ease((t - A[2]) / 0.6))
                _band_fit(im, 610, "The prescription is written with a minus sign",
                          g * ease((t - A[2]) / 0.6))
        if t < A[3]:
            text_a(im, (110, 84), "The nearsighted eye gathers too strongly",
                   f_big, FG, hdr_gate(t))
        return im
    # GALILEAN PAIRING (2D): convex objective + concave eyepiece at
    # the SAME scale inside the tube outline, one bundle traced
    # through both; the construction fades out at the closing
    # lines' anchor (standard clean exit).
    im = _panel_im()
    dr = ImageDraw.Draw(im)
    s = ease((t - A[3] - 0.6) / 0.6)
    fade_out = 1.0 - ease((t - A[5]) / 0.8) if t >= A[5] else 1.0
    ga = s * fade_out
    if ga > 0.003:
        _axis2(dr, 70, 1240, ga)
        dr.rectangle([150, 235, 1130, 485], outline=_ac(MUT, ga),
                     width=3)
        _draw_lens2(im, dr, _B4_OBJ_SP, ga)
        _draw_lens2(im, dr, _B4_EYE_SP, ga)
        dr = ImageDraw.Draw(im)
        for off in (-70, 0, 70):
            o = (90, AXIS_Y + off)
            pts1, d1 = _trace2d(o, (1, 0), _B4_OBJ_SP)
            if len(pts1) < 3:
                _ray2(dr, _trim_x(pts1, 1210), GOLD, 0.95 * ga)
                continue
            pts2, _d2 = _trace2d(pts1[-2], d1, _B4_EYE_SP)
            full = pts1[:-1] + pts2[1:]
            _ray2(dr, _trim_x(full, 1210), GOLD, 0.95 * ga)
        if t < A[4]:
            text_a(im, (640, 200), "The first refracting telescopes",
                   f_lab, FG, ga, anchor="mm")
            text_a(im, (400, 501), "Convex objective — gathers", f_sm,
                   GOLD, ga, anchor="mm")
            text_a(im, (820, 501), "Concave eyepiece — the eye looks through",
                   f_sm, CYAN, ga, anchor="mm")
    text_a(im, (110, 84), "Teaming up — negative beside positive", f_big, FG,
           ease((t - A[3] - 0.6) / 0.6))
    if A[4] <= t:
        _paste_band(im, fade_out * ease((t - A[4]) / 0.6))
        _band_fit(im, 610, "Inside every serious camera lens, negative elements work beside positive ones",
                  fade_out * ease((t - A[4]) / 0.6))
    if t >= A[5]:
        text_a(im, (W / 2, 150), "What error does the marriage cancel?",
               f_big, GOLD, ease((t - A[5]) / 0.7), anchor="mm")
        text_a(im, (W / 2, 196), "That story is told three episodes from now",
               f_lab, MUT, ease((t - A[5] - 0.3) / 0.6), anchor="mm")
    return im
if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
