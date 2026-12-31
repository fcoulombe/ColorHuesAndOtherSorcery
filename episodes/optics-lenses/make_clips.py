#!/usr/bin/env python3
"""Animated clips for Episode 42 — What is Optics and Lenses? (beats 1-7).

Dec 27, 2026 — 3D UPGRADE (owner direction): the flat 2D programmatic
scene graphics are replaced by a genuine numpy 3D renderer in the
series' current register (the Dec 26-27 Light-section reworks are the
bar): a perspective camera, a biconvex glass lens element ray-traced
per pixel (two spherical surfaces, Snell refraction computed at entry
and exit, per-channel dispersion, Fresnel reflection, coating tint),
additive glowing ray bundles whose bends are solved through the same
spherical surfaces, a physical 3D aperture iris for the F-number
beat, a 3D candle for the candela beat, and light accumulating on a
sensor plane for exposure. Dark cinematic Ep1 register, no people,
no readable text baked into scenes.

HARD PRESERVATION (Dec 27, 2026): narration, audio, subtitle text and
timings are untouched. Every on-screen text element keeps its exact
wording, timing windows, positions and gating from the previous
version — the hdr_gate()/HDR_CLEAR = 3.0 header-pill gating, the
end-gated caption bands and the single bottom-baseline owner
(y 585-640) are preserved verbatim in the overlay functions below;
only the scene graphics underneath changed. Beat 5's cinematic plate
is replaced by the 3D iris/lens render, driven by the SAME
PLATE_APERTURE profile so the f-number readout stays synced to the
aperture exactly as before. Beat 7 is the new lenses close (Scope B):
a 3D multi-element montage previewing the section ahead.

Frames: scene rendered at half resolution in HDR, tone-mapped and
upscaled; text drawn at full 1280x720. Clips are streamed to ffmpeg
(rawvideo pipe) at native 30 fps, FULL segment length per beat
(segment = narration duration / 0.92 + 0.6 s pad), so the build never
loops them. Portrait versions are rendered natively by
make_portrait_clips.py from the same scene engine.

Dec 28, 2026 — OPTICS 2D CONSTRUCTION STANDARD pass: beats 2-6
are redrawn as clean 2D diagrams on a clean dark panel (see the
2D CONSTRUCTIONS section below); beats 1 and 7 keep their 3D
scenes and cinematic plates, with beat 7 fading to the clean
panel at its final sentence. Narration, audio, subtitles,
timings, durations and all overlay text wording/positions/
gating are unchanged.
"""
import json, os, re, subprocess, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
os.makedirs(CLIPS, exist_ok=True)
W, H = 1280, 720
BG = (16, 16, 20); FG = (240, 240, 235); MUT = (175, 175, 170); ACC = (255, 128, 0); ACC_TXT = (255, 255, 255)
CYAN = (90, 200, 255); GOLD = (255, 200, 70); RED = (255, 90, 80); GREEN = (90, 230, 140)
FB = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf"))
FR = ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf"))
def F(p, s): return ImageFont.truetype(p, s)
def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
def clamp(u): return min(1.0, max(0.0, u))
FPS = 30

# ---- M1 header-pill gate (text-fix program, Dec 27, 2026) ----
# The build overlays the beat's header pill over the clip's first
# ~2.9 s (SEG_HDR_FILTER: fade in 0-0.3 s, fade out st=2.6 d=0.3;
# pill y 26..130, centred). This episode's beat headlines live in
# that zone, so they are drawn per-frame through hdr_gate() instead
# of being baked into the base images: alpha 0 until the pill is
# gone, then an eased fade-in (canonical M1 idiom).
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def _gated_headline(im, xy, s, font, fill, t, extra=1.0):
    """Draw a beat headline with hdr_gate(t) alpha (RGBA overlay,
    the b5 lay/paste pattern). `extra` multiplies the alpha (used by
    beat 7's final-beat exit fade, standard §4)."""
    a = hdr_gate(t) * extra
    if a <= 0:
        return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.text(xy, s, font=font, fill=fill + (int(255 * a),))
    im.paste(lay, (0, 0), lay)

# ---- segment lengths + narration-sentence windows (narration timing) ----
import panels  # noqa: E402  (NARR = the spoken text the timings derive from)
ATEMPO = 0.92
def _dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", path],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])
SEG_DUR = {b: _dur(os.path.join(HERE, "audio-umbrella", f"beat{b}.mp3")) / ATEMPO
           for b in range(1, 8)}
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
WIN = {b: windows(b) for b in range(1, 8)}
def clip_dur(beat):
    """Clip length for a beat: its segment length + 0.6 s pad, so the
    clip never runs short under the narration."""
    return SEG_DUR[beat] + 0.6

# ==================================================================
# 3D ENGINE (numpy, PIL + stdlib only — Mac build runs this unchanged)
# World: X = lens axis (light travels -X -> +X), Y up, Z toward the
# side camera. A biconvex lens element is the intersection of two
# spheres of radius R centred on the axis at x = +/-(R - t).
# ==================================================================
RW, RH = 640, 360  # landscape scene render res (upscaled x2)


class Cam:
    def __init__(self, pos, look, fov=46.0):
        self.pos = np.asarray(pos, np.float32)
        fwd = np.asarray(look, np.float32) - self.pos
        fwd = fwd / np.linalg.norm(fwd)
        right = np.cross(fwd, np.array([0, 1, 0], np.float32))
        right = right / np.linalg.norm(right)
        up = np.cross(right, fwd)
        self.fwd, self.right, self.up = fwd, right, up
        self.tanf = math.tan(math.radians(fov) / 2.0)

    def rays(self, rw, rh):
        xs = ((np.arange(rw) + 0.5) / rw * 2 - 1) * self.tanf * (rw / rh)
        ys = ((np.arange(rh) + 0.5) / rh * 2 - 1) * self.tanf
        d = (self.fwd[None, None, :]
             + xs[None, :, None] * self.right[None, None, :]
             - ys[:, None, None] * self.up[None, None, :])
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        return d.astype(np.float32)

    def project(self, P, w, h):
        """World point -> (x, y, depth) in a w x h image; None if behind."""
        v = np.asarray(P, np.float32) - self.pos
        z = float(v @ self.fwd)
        if z <= 0.05:
            return None
        xn = float(v @ self.right) / (z * self.tanf * (w / h))
        yn = float(v @ self.up) / (z * self.tanf)
        return ((xn * 0.5 + 0.5) * w, (0.5 - yn * 0.5) * h, z)


def portrait_cam(cam, look=(0.3, 0.0, 0.0)):
    """Portrait framing of a landscape camera: dolly back (x1.35)
    and widen the vertical fov (tanf x1.9) so the same world action
    stays inside the narrower portrait frame."""
    pos = tuple(float(v) for v in cam.pos * np.float32(1.35))
    c = Cam(pos, look, 46.0)
    c.tanf = cam.tanf * 1.9
    return c


_SPRITES = {}
def _sprite(r):
    if r not in _SPRITES:
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
        d2 = (xx * xx + yy * yy) / float(r * r)
        _SPRITES[r] = (np.exp(-2.2 * d2)
                       * np.clip(1 - d2, 0, None) ** 2).astype(np.float32)
    return _SPRITES[r]


def stamp(hdr, x, y, r, col, gain):
    if gain <= 0.001 or r < 1:
        return
    spr = _sprite(int(r))
    h, w = hdr.shape[:2]
    rr = int(r)
    x0, y0 = int(round(x)) - rr, int(round(y)) - rr
    x1, y1 = x0 + 2 * rr + 1, y0 + 2 * rr + 1
    sx0, sy0 = max(0, -x0), max(0, -y0)
    sx1, sy1 = 2 * rr + 1 - max(0, x1 - w), 2 * rr + 1 - max(0, y1 - h)
    if x1 <= 0 or y1 <= 0 or x0 >= w or y0 >= h or sx1 <= sx0 or sy1 <= sy0:
        return
    hdr[y0 + sy0:y0 + sy1, x0 + sx0:x0 + sx1] += \
        spr[sy0:sy1, sx0:sx1, None] * (np.asarray(col, np.float32) * np.float32(gain))


def draw_ray(hdr, cam, pts, col, gain, w_img, h_img, step=2.5, r=6):
    """Glow-stamp chain along a projected 3D polyline (volumetric ray)."""
    scr = []
    for P in pts:
        p = cam.project(P, w_img, h_img)
        if p is None:
            return
        scr.append((p[0], p[1]))
    for (x0, y0), (x1, y1) in zip(scr, scr[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / step))
        for i in range(n):
            u = i / n
            stamp(hdr, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, r, col, gain)


def _refract(D, N, eta):
    """Vectorised Snell refraction. D, N: (..., 3) unit, N against D.
    Returns (refracted dir, tir mask)."""
    cosi = -np.sum(D * N, axis=-1, keepdims=True)
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    tir = k < 0
    out = eta * D + (eta * cosi - np.sqrt(np.maximum(k, 0.0))) * N
    refl = D + 2.0 * cosi * N
    return np.where(tir, refl, out), tir[..., 0]


def _sphere_interval(O, D, C, R):
    """(t_in, t_out) of ray O + tD through sphere (C, R); NaN if miss."""
    oc = O - np.asarray(C, np.float32)
    b = np.sum(D * oc, axis=-1)
    c = np.sum(oc * oc, axis=-1) - R * R
    disc = b * b - c
    sq = np.sqrt(np.maximum(disc, 0.0))
    return np.where(disc > 0, -b - sq, np.nan), np.where(disc > 0, -b + sq, np.nan)


class Lens:
    """Biconvex element on the X axis: centre cx, half-thickness th,
    aperture radius ap. Sphere radius R = (ap^2 + th^2) / (2 th),
    centres at cx +/- (R - th)."""
    def __init__(self, cx, th, ap, coat=0.0):
        self.cx, self.th, self.ap = cx, th, ap
        self.R = (ap * ap + th * th) / (2 * th)
        self.d = self.R - th
        self.coat = coat

    def surfaces(self):
        return ((self.cx + self.d, 0.0, 0.0), (self.cx - self.d, 0.0, 0.0))


def trace_through_lens(P0, D0, lens):
    """Trace one ray (python floats) through the lens with real Snell
    bends. Returns the polyline points [P0, entry, exit, end] where
    end is the ray extended 14 units past the exit, or None."""
    O = np.asarray(P0, np.float64); D = np.asarray(D0, np.float64)
    D = D / np.linalg.norm(D)
    CA, CB = lens.surfaces()
    best = None
    for C in (CA, CB):
        oc = O - np.asarray(C)
        b = float(D @ oc); c = float(oc @ oc) - lens.R ** 2
        disc = b * b - c
        if disc <= 0:
            continue
        sq = math.sqrt(disc)
        for t in (-b - sq, -b + sq):
            if t <= 1e-4:
                continue
            P = O + D * t
            if abs(P[1]) <= lens.ap and abs(P[2]) <= lens.ap and \
                    math.hypot(P[1], P[2]) <= lens.ap + 1e-6:
                # inside the other sphere?
                other = CB if C == CA else CA
                if np.sum((P - np.asarray(other)) ** 2) <= lens.R ** 2 + 1e-6:
                    if best is None or t < best[0]:
                        best = (t, P, C)
    if best is None:
        return None
    t1, P1, C1 = best
    N1 = (P1 - np.asarray(C1)) / lens.R
    if float(N1 @ D) > 0:
        N1 = -N1
    D2, tir = _refract(D[None, :], N1[None, :], 1.0 / 1.52)
    D2 = D2[0]
    if tir[0]:
        return None
    # exit: from P1 along D2, leave the lens volume
    best2 = None
    for C in (CA, CB):
        oc = P1 - np.asarray(C)
        b = float(D2 @ oc); c = float(oc @ oc) - lens.R ** 2
        disc = b * b - c
        if disc <= 0:
            continue
        sq = math.sqrt(disc)
        for t in (-b - sq, -b + sq):
            if t <= 1e-4:
                continue
            P = P1 + D2 * t
            if math.hypot(P[1], P[2]) <= lens.ap + 1e-6:
                if best2 is None or t > best2[0]:
                    best2 = (t, P, C)
    if best2 is None:
        return None
    _t2, P2, C2 = best2
    N2 = (P2 - np.asarray(C2)) / lens.R
    if float(N2 @ D2) < 0:
        N2 = -N2
    D3, tir = _refract(D2[None, :], -N2[None, :], 1.52)
    D3 = D3[0]
    if tir[0]:
        return None
    return [tuple(O), tuple(P1), tuple(P2), tuple(P2 + D3 * 14.0)]


def shade_lenses(hdr, cam, lenses, blobs, exposure=1.0, sensor_x=None):
    """Per-pixel ray trace of the lens elements into the HDR buffer.
    blobs: (dir_y, dir_z, (r,g,b), size) emissive scene lights seen
    through the glass (sampled along the twice-refracted ray, with
    per-channel dispersion). sensor_x: plane x where refracted rays
    landing add a warm sensor glow."""
    rh, rw = hdr.shape[:2]
    D = cam.rays(rw, rh)
    O = cam.pos
    for lens in lenses:
        CA, CB = lens.surfaces()
        # screen bbox of the lens bounding box
        xs, ys = [], []
        for dx in (-lens.th, lens.th):
            for dy in (-lens.ap, lens.ap):
                for dz in (-lens.ap, lens.ap):
                    p = cam.project((lens.cx + dx, dy, dz), rw, rh)
                    if p:
                        xs.append(p[0]); ys.append(p[1])
        if not xs:
            continue
        x0 = max(0, int(min(xs)) - 3); x1 = min(rw, int(max(xs)) + 4)
        y0 = max(0, int(min(ys)) - 3); y1 = min(rh, int(max(ys)) + 4)
        if x1 <= x0 or y1 <= y0:
            continue
        d = D[y0:y1, x0:x1]
        shp = d.shape[:2]
        tA0, tA1 = _sphere_interval(O, d, CA, lens.R)
        tB0, tB1 = _sphere_interval(O, d, CB, lens.R)
        t_in = np.maximum(tA0, tB0)
        t_out = np.minimum(tA1, tB1)
        hit = (t_in < t_out) & (t_out > 0) & np.isfinite(t_in)
        if not hit.any():
            continue
        P1 = O[None, None, :] + d * np.where(hit, t_in, 0)[..., None]
        cen = np.where((tA0 >= tB0)[..., None], np.asarray(CA, np.float32),
                       np.asarray(CB, np.float32))
        N1 = (P1 - cen) / lens.R
        flip = np.sum(N1 * d, axis=-1, keepdims=True) > 0
        N1 = np.where(flip, -N1, N1)
        sub = hdr[y0:y1, x0:x1]
        for ch in range(3):
            eta = (1.0 / 1.52) * (1.0 + 0.014 * (ch - 1))
            D2, _tir = _refract(d, N1, eta)
            # exit along D2 from P1: far intersection with either sphere
            t_out2 = np.full(shp, -1.0, np.float32)
            C2 = np.zeros(shp + (3,), np.float32)
            for C in (CA, CB):
                _ti, to = _sphere_interval(P1, D2, C, lens.R)
                m = np.isfinite(to) & (to > 1e-3) & (to > t_out2)
                t_out2 = np.where(m, to, t_out2)
                C2 = np.where(m[..., None], np.asarray(C, np.float32), C2)
            P2 = P1 + D2 * np.where(hit, np.maximum(t_out2, 0), 0)[..., None]
            N2 = (P2 - C2) / lens.R
            flip2 = np.sum(N2 * D2, axis=-1, keepdims=True) < 0
            N2 = np.where(flip2, -N2, N2)
            D3, _t3 = _refract(D2, -N2, 1.52 / (1.0 + 0.014 * (ch - 1)))
            # scene radiance along the refracted ray (direction space)
            rad = np.zeros(shp, np.float32)
            for (by, bz, col, size) in blobs:
                ang2 = (D3[..., 1] - by) ** 2 + (D3[..., 2] - bz) ** 2
                rad += col[ch] * np.exp(-ang2 / (size * size))
            rad += 0.10  # faint ambient through glass
            if sensor_x is not None:
                with np.errstate(divide="ignore", invalid="ignore"):
                    ts = (sensor_x - P2[..., 0]) / np.where(
                        np.abs(D3[..., 0]) < 1e-6, 1e-6, D3[..., 0])
                hy = P2[..., 1] + D3[..., 1] * ts
                hz = P2[..., 2] + D3[..., 2] * ts
                on_s = (ts > 0) & (np.abs(hy) < 1.7) & (np.abs(hz) < 1.15)
                rad += np.where(on_s, 0.55, 0.0)
            cosi = np.clip(-np.sum(d * N1, axis=-1), 0, 1)
            fres = 0.04 + 0.96 * (1 - cosi) ** 5
            coat_tint = (0.55, 0.85, 1.0) if ch != 1 else (0.75, 0.65, 1.0)
            val = rad * (1.0 - fres) * 1.6 + fres * (0.35 + 0.85 * lens.coat * coat_tint[ch])
            sub[..., ch] = np.where(hit, np.maximum(sub[..., ch], val * exposure),
                                    sub[..., ch])
        hdr[y0:y1, x0:x1] = sub
        # rim glint: bright edge where the two surfaces meet
        rim = hit & (np.abs(np.sum(d * N1, axis=-1)) < 0.30)
        sub2 = hdr[y0:y1, x0:x1]
        sub2[rim] += np.asarray((0.25, 0.30, 0.38), np.float32) * exposure
        hdr[y0:y1, x0:x1] = sub2


def bg_gradient(rw, rh, top=(0.012, 0.014, 0.022), bot=(0.004, 0.004, 0.008)):
    arr = np.zeros((rh, rw, 3), np.float32)
    g = np.linspace(1.0, 0.0, rh, dtype=np.float32)[:, None]
    for i in range(3):
        arr[:, :, i] = bot[i] + (top[i] - bot[i]) * g
    return arr


_DITHER = {}
def finish(hdr, w, h, exposure=1.15):
    """Tonemap in float, upscale in float, quantise once with dither."""
    img = 1.0 - np.exp(-np.maximum(hdr, 0) * exposure)
    chans = []
    for c in range(3):
        f = Image.fromarray(img[..., c].astype(np.float32)).resize((w, h), Image.BICUBIC)
        chans.append(np.asarray(f, np.float32))
    arr = np.stack(chans, axis=2)
    for _ in range(2):
        p = np.pad(arr, ((0, 0), (1, 1), (0, 0)), mode="edge")
        arr = (p[:, :-2] + 2 * p[:, 1:-1] + p[:, 2:]) * 0.25
        p = np.pad(arr, ((1, 1), (0, 0), (0, 0)), mode="edge")
        arr = (p[:-2] + 2 * p[1:-1] + p[2:]) * 0.25
    key = (w, h)
    if key not in _DITHER:
        rng = np.random.RandomState(777)
        _DITHER[key] = (rng.rand(h, w, 1).astype(np.float32) - 0.5) * (1.5 / 255.0)
    out = np.clip((arr + _DITHER[key]) * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGB")


WARM = (1.0, 0.93, 0.78)
COOL = (0.62, 0.74, 1.0)

# scene lights (direction-space blobs) for the hero lens
HERO_BLOBS = [(-0.02, 0.05, (1.0, 0.88, 0.62), 0.30),
              (0.28, -0.30, (0.45, 0.65, 1.0), 0.22),
              (-0.34, -0.22, (1.0, 0.55, 0.30), 0.20),
              (0.05, 0.38, (0.55, 1.0, 0.75), 0.18),
              (-0.15, 0.02, (1.0, 0.97, 0.90), 0.10)]


def _sensor(hdr, cam, cx, w_img, h_img, glow, t=0.0, hy=1.7, hz=1.15):
    """Sensor plane at x=cx: dark slab (the formed image glow is
    stamped at the bundle/sensor intersections by the caller)."""
    corners = [(cx, -hy, -hz), (cx, hy, -hz), (cx, hy, hz), (cx, -hy, hz)]
    scr = [cam.project(P, w_img, h_img) for P in corners]
    if any(p is None for p in scr):
        return scr
    img = Image.fromarray(np.clip(hdr * 255, 0, 255).astype(np.uint8))
    dr = ImageDraw.Draw(img, "RGBA")
    dr.polygon([(p[0], p[1]) for p in scr], fill=(10, 12, 18, 255),
               outline=(86, 94, 110, 255), width=2)
    hdr[:] = np.asarray(img, np.float32) / 255.0
    return scr


def _bundle_set(hdr, cam, lens, sources, aim_y, w_img, h_img, t,
                col=WARM, gain=0.16, pulses=True, sensor_x=4.6, spot_gain=0.55):
    """Bundles from scene points through the lens; stamps the sensor
    image spots where they land. Returns the sensor spot list."""
    spots = []
    for S in sources:
        for ay in aim_y:
            path = trace_through_lens(S, (lens.cx - S[0], ay - S[1], 0.0 - S[2]), lens)
            if path is None:
                continue
            draw_ray(hdr, cam, path[:3], col, gain, w_img, h_img, r=6)
            P2, end = np.asarray(path[2]), np.asarray(path[3])
            D3 = end - P2
            if abs(D3[0]) > 1e-6:
                ts = (sensor_x - P2[0]) / D3[0]
                if ts > 0:
                    hit = P2 + D3 * ts
                    spots.append(tuple(hit))
                    p = cam.project(tuple(hit), w_img, h_img)
                    if p and spot_gain > 0:
                        stamp(hdr, p[0], p[1], 9, col, spot_gain)
            if pulses:
                # a pulse travels source -> lens -> sensor
                total = SEG_PULSE_LEN
                u = (t * 0.55 + (S[1] + 2.0) * 0.13 + ay) % 1.0
                pts = [np.asarray(q, np.float64) for q in path[:3]]
                pts.append(np.asarray(spots[-1]) if spots else np.asarray(path[3]))
                lens_seg = [float(np.linalg.norm(pts[i + 1] - pts[i])) for i in range(3)]
                L = sum(lens_seg)
                s = u * L
                for i in range(3):
                    if s <= lens_seg[i]:
                        P = pts[i] + (pts[i + 1] - pts[i]) * (s / max(lens_seg[i], 1e-6))
                        pp = cam.project(tuple(P), w_img, h_img)
                        if pp:
                            stamp(hdr, pp[0], pp[1], 7, (1.0, 0.98, 0.92), 0.8)
                        break
                    s -= lens_seg[i]
    return spots


SEG_PULSE_LEN = 1.0  # placeholder (pulse phase is unit-interval)

SIDE = Cam((0.4, 1.5, 8.6), (0.3, 0.0, 0.0), 46.0)


# ==================================================================
# SCENES — scene(beat, t, rw, rh, portrait) -> HDR buffer.
# Landscape text overlays are drawn afterwards at full res; the
# portrait renderer uses these scenes with no overlay at all.
# ==================================================================

def _cam_for(base, portrait, look=(0.3, 0.0, 0.0)):
    return portrait_cam(base, look) if portrait else base


def scene1(t, rw, rh, portrait=False):
    """Beat 1 — HERO OPENING: light from a glowing scene enters a
    real glass element, bends at both spherical surfaces (Snell),
    and converges into an image on the sensor plane. Slow dolly."""
    u = 0.5 + 0.5 * math.sin(t * 0.10)
    base = Cam((0.4 + 0.5 * math.sin(t * 0.07), 1.5, 8.6 - 0.7 * ease(t / 12.0)),
               (0.3, 0.0, 0.0), 46.0)
    cam = _cam_for(base, portrait)
    hdr = bg_gradient(rw, rh)
    lens = Lens(0.0, 0.55, 1.55, coat=0.25)
    # the scene being imaged: five glowing points at x = -6
    srcs = [(-6.0, yy, 0.0) for yy in (-1.35, -0.7, 0.0, 0.7, 1.35)]
    cols = [(1.0, 0.80, 0.45), (0.55, 0.75, 1.0), (1.0, 0.97, 0.90),
            (1.0, 0.55, 0.30), (0.55, 1.0, 0.75)]
    for S, c in zip(srcs, cols):
        p = cam.project(S, rw, rh)
        if p:
            stamp(hdr, p[0], p[1], 16, c, 0.85)
            stamp(hdr, p[0], p[1], 6, (1.0, 0.99, 0.95), 1.1)
    _sensor(hdr, cam, 4.6, rw, rh, 0.0)
    shade_lenses(hdr, cam, [lens], HERO_BLOBS, exposure=1.05, sensor_x=4.6)
    # volumetric cone through the lens (soft body of the bundle)
    for S, c in zip(srcs, cols):
        _bundle_set(hdr, cam, lens, [S], (-0.5, 0.0, 0.5), rw, rh, t,
                    col=c, gain=0.10, pulses=True)
    return hdr, cam


def scene2(t, rw, rh, portrait=False):
    """Beat 2 — luminance: an emissive surface patch throws a cone
    of light (a solid angle) through a small lens to a detector eye;
    pulses travel along the computed rays."""
    base = Cam((0.4, 1.5, 8.6), (0.1, 0.0, 0.0), 46.0)
    cam = _cam_for(base, portrait, (0.1, 0.0, 0.0))
    hdr = bg_gradient(rw, rh)
    # emissive patch (a vertical slab at x = -4.2): filled quad + glow
    _sensor(hdr, cam, -4.2, rw, rh, 0.0, hy=0.95, hz=0.65)
    for gy in np.linspace(-0.85, 0.85, 9):
        for gz in np.linspace(-0.55, 0.55, 5):
            p = cam.project((-4.2, gy, gz), rw, rh)
            if p:
                stamp(hdr, p[0], p[1], 11, (1.0, 0.85, 0.55), 0.60)
    lens = Lens(0.6, 0.34, 0.95, coat=0.15)
    shade_lenses(hdr, cam, [lens],
                 [(0.0, 0.0, (1.0, 0.87, 0.60), 0.35)], exposure=0.9)
    # eye: a shaded sphere with an iris disc facing the patch
    ep = cam.project((4.3, 0.2, 0.0), rw, rh)
    if ep:
        stamp(hdr, ep[0], ep[1], 30, (0.82, 0.84, 0.88), 0.55)
        stamp(hdr, ep[0] - 12, ep[1] - 8, 13, (0.95, 0.96, 1.0), 0.5)
        stamp(hdr, ep[0] - 16, ep[1], 10, (0.25, 0.55, 0.95), 0.85)
        stamp(hdr, ep[0] - 16, ep[1], 5, (0.05, 0.06, 0.10), 1.0)
    srcs = [(-4.2, yy, 0.0) for yy in (-0.8, -0.4, 0.0, 0.4, 0.8)]
    _bundle_set(hdr, cam, lens, srcs, (-0.35, 0.0, 0.35), rw, rh, t,
                col=(1.0, 0.87, 0.58), gain=0.13, pulses=True, sensor_x=4.3,
                spot_gain=0.0)
    # direct cone edges patch -> eye (the solid angle itself)
    for yy in (-0.85, 0.85):
        draw_ray(hdr, cam, [(-4.2, yy, 0.0), (4.3, 0.2, 0.0)],
                 (1.0, 0.87, 0.58), 0.05, rw, rh, step=3.0, r=4)
    return hdr, cam


_CANDLE_PHOTO = None
# flame-tip and wax-base positions inside plate-candle.png,
# measured from the plate itself (fractions of width / height)
_CANDLE_FLAME_XY = (0.4895, 0.1267)
_CANDLE_BASE_Y = 0.889


def _candle_hdr(rw, rh, flame_pt, base_pt):
    """The candle photograph as an HDR buffer aligned to the
    scene: flame tip on flame_pt, wax base on base_pt's row.
    Values are inverse-tonemapped so finish() returns the
    photograph; its black background stays ~0 and keys out to the
    episode's cinematic plate in _cine, like the old scene."""
    global _CANDLE_PHOTO
    if _CANDLE_PHOTO is None:
        _CANDLE_PHOTO = Image.open(
            os.path.join(CLIPS, "plate-candle.png")).convert("RGB")
    src = _CANDLE_PHOTO
    fx, fy = flame_pt
    _bx, by = base_pt
    scale = (by - fy) / ((_CANDLE_BASE_Y - _CANDLE_FLAME_XY[1])
                         * src.height)
    nw = max(2, int(round(src.width * scale)))
    nh = max(2, int(round(src.height * scale)))
    ox = int(round(fx - _CANDLE_FLAME_XY[0] * nw))
    oy = int(round(fy - _CANDLE_FLAME_XY[1] * nh))
    small = src.resize((nw, nh), Image.LANCZOS)
    v = np.asarray(small, dtype=np.float32) / 255.0 * 0.97
    phdr = -np.log(1.0 - np.clip(v, 0.0, 0.999)) / 1.15
    out = np.zeros((rh, rw, 3), dtype=np.float32)
    x0, y0 = max(0, ox), max(0, oy)
    x1, y1 = min(rw, ox + nw), min(rh, oy + nh)
    if x1 > x0 and y1 > y0:
        out[y0:y1, x0:x1] = phdr[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
    return out


def scene3(t, rw, rh, portrait=False):
    """Beat 3 — candela: a photographic candle plate (icon audit,
    Dec 31, 2026 — replaces the stamp-rendered pictogram candle)
    radiating per solid angle; the ray fan, the solid-angle wedge
    and the travelling pulses are unchanged and still originate
    at the flame."""
    base = Cam((0.2, 0.7, 8.6), (-0.6, -0.3, 0.0), 46.0)
    cam = _cam_for(base, portrait, (-0.6, -0.3, 0.0))
    hdr = bg_gradient(rw, rh, top=(0.010, 0.010, 0.016), bot=(0.003, 0.003, 0.006))
    cx, cz = -3.4, 0.0
    top_y, bot_y = -0.55, -2.3
    fp = cam.project((cx, top_y + 0.28, cz), rw, rh)
    bp = cam.project((cx, bot_y, cz), rw, rh)
    if fp and bp:
        hdr = np.maximum(hdr, _candle_hdr(rw, rh, fp, bp))
    # rays per solid angle: a fan in the XY plane + two off-plane rays
    org = (cx, top_y + 0.28, cz)
    for i, ang in enumerate(np.linspace(-0.95, 1.05, 7)):
        end = (cx + 4.6 * math.cos(ang), org[1] + 4.6 * math.sin(ang), 0.0)
        draw_ray(hdr, cam, [org, end], (1.0, 0.85, 0.50), 0.10, rw, rh, step=3.0, r=4)
        u = (t / 2.6 + i * 0.15) % 1.0
        P = (org[0] + (end[0] - org[0]) * u, org[1] + (end[1] - org[1]) * u, 0.0)
        pp = cam.project(P, rw, rh)
        if pp:
            stamp(hdr, pp[0], pp[1], 6, (1.0, 0.96, 0.82), 0.85)
    for ang in (-0.5, 0.45):
        end = (cx + 4.2 * math.cos(ang), org[1] + 3.4 * math.sin(ang), 1.6)
        draw_ray(hdr, cam, [org, end], (1.0, 0.85, 0.50), 0.06, rw, rh, step=3.0, r=4)
    # the solid-angle wedge fill
    for u in np.linspace(0.06, 1.0, 12):
        for ang in np.linspace(-0.95, 1.05, 9):
            P = (cx + 4.6 * u * math.cos(ang), org[1] + 4.6 * u * math.sin(ang), 0.0)
            pp = cam.project(P, rw, rh)
            if pp:
                stamp(hdr, pp[0], pp[1], 10, (1.0, 0.83, 0.45), 0.028)
    return hdr, cam


def _expo_cycle(t):
    """Beat 4's live demonstration values (identical to the overlay's
    cycle): (time_v, f-number, luminance, exposure)."""
    cyc = (t % 8) / 8
    time_v = [0.5, 1, 2, 1][min(3, int(cyc * 4))]
    fn = [8, 5.6, 4, 5.6][min(3, int(cyc * 4))]
    lum = 100
    expo = time_v * (64 / fn ** 2) * lum / 100
    return time_v, fn, lum, expo


def scene4(t, rw, rh, portrait=False):
    """Beat 4 — exposure: light through a lens accumulates on a
    sensor surface; the sensor's glow follows the same live exposure
    value the diagram computes. Kept dim: the factor boxes (genuinely
    diagrammatic) ride over it."""
    base = Cam((0.4, 1.5, 8.6), (0.3, 0.0, 0.0), 46.0)
    cam = _cam_for(base, portrait)
    hdr = bg_gradient(rw, rh, top=(0.008, 0.009, 0.014), bot=(0.003, 0.003, 0.005))
    _t_v, _fn, _lum, expo = _expo_cycle(t)
    glow = min(1.0, expo / 2.2)
    lens = Lens(-1.4, 0.42, 1.15, coat=0.15)
    shade_lenses(hdr, cam, [lens], HERO_BLOBS, exposure=0.55, sensor_x=3.6)
    _sensor(hdr, cam, 3.6, rw, rh, 0.0, hy=1.25, hz=0.90)
    srcs = [(-5.6, yy, 0.0) for yy in (-0.9, 0.0, 0.9)]
    for S in srcs:
        p = cam.project(S, rw, rh)
        if p:
            stamp(hdr, p[0], p[1], 10, (1.0, 0.85, 0.5), 0.35)
    spots = _bundle_set(hdr, cam, lens, srcs, (-0.3, 0.3), rw, rh, t,
                         col=(1.0, 0.88, 0.58), gain=0.07, pulses=False,
                         sensor_x=3.6)
    # accumulation: the whole sensor face warms with the exposure value
    sp = cam.project((3.6, 0.0, 0.0), rw, rh)
    if sp:
        stamp(hdr, sp[0], sp[1], 52, (1.0, 0.86, 0.55), 0.10 + 0.38 * glow)
        stamp(hdr, sp[0], sp[1], 26, (1.0, 0.92, 0.70), 0.10 + 0.30 * glow)
    return hdr, cam


# ---- beat 5: f-number / 3D aperture iris ----
STOPS = [(1.4, 1.0), (2.0, 0.5), (2.8, 0.25), (4.0, 0.125), (5.6, 0.0625), (8.0, 0.03125), (11.0, 0.0156), (16.0, 0.0078)]
# The aperture's diameter as a fraction of its widest, sampled from
# the approved plate's frames (Dec 17, 2026) — kept as the drive
# profile so the 3D iris and the readout follow the exact motion the
# plate had (closing = stopping down toward f/16, opening = back
# toward f/1.4). The arc is NOT linear in time.
PLATE_APERTURE = [(0.0, 1.00), (0.5, 0.95), (1.0, 0.80), (1.5, 0.70),
                  (2.0, 0.55), (2.5, 0.40), (3.0, 0.28), (3.5, 0.20),
                  (4.0, 0.13), (4.6, 0.10), (5.0, 0.12), (5.5, 0.18),
                  (6.0, 0.25), (6.5, 0.38), (7.0, 0.55), (7.5, 0.75),
                  (8.0, 0.90), (8.5, 0.97), (9.0, 1.00), (10.0, 1.00)]
PLATE_DUR = 10.0


def _plate_aperture_frac(src_t):
    prof = PLATE_APERTURE
    if src_t <= prof[0][0]:
        return prof[0][1]
    if src_t >= prof[-1][0]:
        return prof[-1][1]
    for (t0, d0), (t1, d1) in zip(prof, prof[1:]):
        if t0 <= src_t <= t1:
            return d0 + (d1 - d0) * (src_t - t0) / (t1 - t0)
    return prof[-1][1]


def _plate_stop(src_t, plate_dur=PLATE_DUR):
    """The stop the aperture is passing, as (f-number, light
    throughput) from STOPS: the aperture's area share (diameter^2,
    from PLATE_APERTURE) is converted to stops below full — one stop
    per halving — and snapped to the nearest stop."""
    dia = _plate_aperture_frac(src_t)
    idx = int(round(-math.log2(max(dia, 0.01) ** 2)))
    return STOPS[min(len(STOPS) - 1, max(0, idx))]


def scene5(t, rw, rh, portrait=False):
    """Beat 5 — a physical aperture iris in 3D: the camera looks into
    the barrel; nine blade discs close/open around a glass element
    whose transmitted glow follows the aperture area. src_t maps the
    beat onto the plate's 10 s arc exactly as the plate version did."""
    T = SEG_DUR[5] + 0.6
    src_t = t * (PLATE_DUR / T)
    frac = _plate_aperture_frac(src_t)
    base = Cam((6.9, 0.65, 2.7), (-0.4, 0.0, 0.0), 42.0)
    cam = _cam_for(base, portrait, (-0.4, 0.0, 0.0))
    hdr = bg_gradient(rw, rh, top=(0.006, 0.007, 0.011), bot=(0.002, 0.002, 0.004))
    D = cam.rays(rw, rh)
    O = cam.pos
    # iris plane at x = 0.9; glass element centred x = -0.7
    with np.errstate(divide="ignore", invalid="ignore"):
        ti = (0.9 - O[0]) / np.where(np.abs(D[..., 0]) < 1e-6, 1e-6, D[..., 0])
    P = O[None, None, :] + D * ti[..., None]
    r = np.sqrt(P[..., 1] ** 2 + P[..., 2] ** 2)
    ang = np.arctan2(P[..., 2], P[..., 1])
    Rap = 0.25 + 1.95 * frac          # aperture radius (world units)
    Rb = 1.55                          # blade disc radius
    dc = Rap + Rb * 0.92               # blade centre distance
    blade = np.zeros((rh, rw), bool)
    shade = np.zeros((rh, rw), np.float32)
    for i in range(9):
        th = i * 2 * math.pi / 9 + 0.35 * (1.0 - frac)
        cy, cz = dc * math.cos(th), dc * math.sin(th)
        d2 = (P[..., 1] - cy) ** 2 + (P[..., 2] - cz) ** 2
        m = d2 < Rb * Rb
        blade |= m
        shade = np.where(m, 0.16 + 0.10 * math.cos(th), shade)
    valid = (ti > 0) & (r < 2.45)
    # glass behind the opening: sphere shade with a bright heart
    lens = Lens(-0.7, 0.5, 1.9, coat=0.3)
    glass = np.zeros((rh, rw, 3), np.float32)
    t0, t1 = _sphere_interval(O, D, (-0.7 + lens.d, 0, 0), lens.R)
    t0b, t1b = _sphere_interval(O, D, (-0.7 - lens.d, 0, 0), lens.R)
    tin = np.maximum(t0, t0b)
    hitg = np.isfinite(tin) & (tin > 0)
    Pg = O[None, None, :] + D * np.where(hitg, tin, 0)[..., None]
    Ng = (Pg - np.asarray((-0.7 + lens.d, 0, 0), np.float32)) / lens.R
    cosi = np.clip(-np.sum(D * Ng, axis=-1), 0, 1)
    fres = 0.04 + 0.96 * (1 - cosi) ** 5
    heart = np.exp(-(r / (0.9 + 1.3 * frac)) ** 2) if True else 0
    thr = frac * frac
    for ch, cc in enumerate((1.0, 0.90, 0.66)):
        glass[..., ch] = (heart * (0.25 + 1.5 * thr) * cc
                          + fres * 0.30) * hitg
    img = np.where(valid[..., None], np.asarray((0.015, 0.017, 0.024), np.float32), hdr)
    img = np.where((valid & blade)[..., None],
                   np.stack([shade * 0.8, shade * 0.9, shade * 1.15], axis=-1), img)
    img = np.where((valid & ~blade)[..., None], glass, img)
    # barrel wall outside the iris plane disc
    wall = (ti > 0) & (r >= 2.45) & (r < 3.4)
    groove = 0.5 + 0.5 * np.sin(ang * 24)
    img = np.where(wall[..., None],
                   np.asarray((0.020, 0.022, 0.030), np.float32)[None, None, :]
                   * (0.7 + 0.5 * groove)[..., None], img)
    hdr = img.astype(np.float32)
    # specular glint sweeping the blade ring
    gp = cam.project((0.9, Rap * 0.9, Rap * 0.55), rw, rh)
    if gp:
        stamp(hdr, gp[0], gp[1], 8, (0.9, 0.95, 1.0), 0.5)
    return hdr, cam


def scene6(t, rw, rh, portrait=False):
    """Beat 6 — exposure range: a real scene with a wide luminance
    ramp (dim room to a bright window) seen past a lens silhouette;
    the range bars (the diagram) ride over it in the overlay."""
    base = Cam((0.4, 1.5, 8.6), (0.3, -0.2, 0.0), 46.0)
    cam = _cam_for(base, portrait, (0.3, -0.2, 0.0))
    hdr = bg_gradient(rw, rh, top=(0.008, 0.009, 0.013), bot=(0.003, 0.003, 0.005))
    # luminance ramp across a back wall at z = -5 (a glowing horizon
    # band low in the frame, under the range bars): 14 stops of glow
    for i in range(28):
        x = -6.5 + i * (13.0 / 27)
        g = (i / 27.0) ** 2.2
        for wy in (-2.30, -2.02, -1.74):
            p = cam.project((x, wy, -5.0), rw, rh)
            if p:
                stamp(hdr, p[0], p[1], 20, (1.0, 0.93, 0.80), 0.04 + 0.55 * g)
    # bright window at the hot end
    p = cam.project((6.2, -2.0, -5.0), rw, rh)
    if p:
        stamp(hdr, p[0], p[1], 30, (1.0, 0.97, 0.90), 1.1)
    return hdr, cam


def scene7(t, rw, rh, portrait=False):
    """Beat 7 — the road ahead: a three-element lens montage.
    Sentence phases (WIN[7], word-share): S1-2 elements converge
    light into a sharp image; S3 the middle element slides — focal
    length changes; S4 the image fringes (aberrations); S5 a coating
    sheen sweeps the glass and the elements slide (zoom); S6 the
    clean hero settle."""
    base = Cam((0.4, 1.4, 8.8), (0.4, 0.0, 0.0), 46.0)
    cam = _cam_for(base, portrait, (0.4, 0.0, 0.0))
    hdr = bg_gradient(rw, rh)
    w = WIN[7]
    def ph(i, t0=None, t1=None):
        a, b = w[i]
        return ease((t - a) / max(0.01, b - a))
    slide = ph(2) * (1 - 0.4 * ph(4))          # S3 focal slide
    aberr = ph(3) * (1 - ph(4))                # S4 aberration amount
    coat = ph(4)                               # S5 coating sweep
    zoom = ph(4)                               # S5 element spread
    xs = [-1.55 - 0.35 * zoom, 0.0 + 0.55 * slide + 0.15 * zoom, 1.55 + 0.35 * zoom]
    lenses = [Lens(xs[0], 0.34, 1.05, coat=coat),
              Lens(xs[1], 0.44, 1.25, coat=coat),
              Lens(xs[2], 0.34, 1.05, coat=coat)]
    _sensor(hdr, cam, 4.7, rw, rh, 0.0)
    shade_lenses(hdr, cam, lenses, HERO_BLOBS, exposure=1.0, sensor_x=4.7)
    srcs = [(-6.2, yy, 0.0) for yy in (-1.1, 0.0, 1.1)]
    cols = [(1.0, 0.82, 0.48), (1.0, 0.97, 0.90), (0.55, 0.75, 1.0)]
    for S, c in zip(srcs, cols):
        p = cam.project(S, rw, rh)
        if p:
            stamp(hdr, p[0], p[1], 12, c, 0.7)
    mid = lenses[1]
    spots = _bundle_set(hdr, cam, mid, srcs, (-0.4, 0.4), rw, rh, t,
                        col=(1.0, 0.90, 0.66), gain=0.10, pulses=True,
                        sensor_x=4.7)
    # aberration phase: the sensor image splits into fringes
    if aberr > 0.02 and spots:
        sp = cam.project(spots[len(spots) // 2], rw, rh)
        if sp:
            for dx, c in ((-7, (1.0, 0.25, 0.15)), (7, (0.25, 0.55, 1.0)),
                          (0, (0.4, 1.0, 0.5))):
                stamp(hdr, sp[0] + dx * aberr, sp[1], 13, c, 0.40 * aberr)
            stamp(hdr, sp[0], sp[1], 20, (1.0, 0.95, 0.85), 0.25 * aberr)
    # coating sheen: a bright violet-green sweep across the elements
    if 0.02 < coat < 0.98:
        for L in lenses:
            p = cam.project((L.cx, 0.55, 0.9), rw, rh)
            if p:
                stamp(hdr, p[0], p[1], 15, (0.65, 0.55, 1.0), 0.5 * math.sin(coat * math.pi))
                stamp(hdr, p[0] + 6, p[1], 10, (0.45, 1.0, 0.75), 0.4 * math.sin(coat * math.pi))
    return hdr, cam


SCENES = {1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5,
          6: scene6, 7: scene7}


def render_scene(beat, t, rw, rh, portrait=False):
    return SCENES[beat](t, rw, rh, portrait)


# ==================================================================
# TEXT OVERLAYS — preserved verbatim from the previous version
# (wording, positions, fonts, gating); only the scene underneath
# changed. Beats 2/3/4/6 keep their exact strings; beat 5 keeps its
# exact overlay stack; beat 7 carries the new close's text.
# ==================================================================

def _bottom_band():
    """Soft black gradient band across the lower frame (beat 5):
    transparent above y=490, ramping to alpha 130 by y=610."""
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 490:
            a = 0.0
        elif y < 610:
            a = (y - 490) / 120.0
        else:
            a = 1.0
        prof[y] = a * 130.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")


BAND = _bottom_band()


def ov2(im, dr, t, T):
    _gated_headline(im, (90, 120), "LUMINANCE  =  luminous intensity  /  unit area", F(FB, 36), ACC_TXT, t)
    dr.text((90, 175), "Light in a given direction  ·  per solid angle", font=F(FR, 28), fill=FG)
    dr.text((90, 480), "Surface area  A", font=F(FB, 28), fill=FG)
    dr.text((990, 430), "Your eye", font=F(FR, 26), fill=MUT)
    dr.text((90, 580), "Passes through · emitted · reflected", font=F(FR, 28), fill=MUT)
    dr.text((760, 580), "Standardized: CIE · ISO", font=F(FB, 28), fill=GREEN)


def ov3(im, dr, t, T):
    _gated_headline(im, (90, 110), "CANDELA  (cd)  —  SI unit of luminous intensity", F(FB, 36), ACC_TXT, t)
    dr.text((90, 165), "Luminous power  per solid angle  in a direction", font=F(FR, 28), fill=FG)
    dr.text((700, 300), "One wax candle", font=F(FB, 34), fill=FG)
    dr.text((700, 350), "≈  1 cd", font=F(FB, 52), fill=GOLD)
    dr.rectangle([700, 470, 1205, 560], outline=FG, width=3)
    dr.text((720, 496), "Luminance: cd/m² = nit", font=F(FB, 30), fill=CYAN)
    dr.text((724, 600), "Nit — from Latin nitēre, “to shine”", font=F(FR, 26), fill=MUT)


def ov4(im, dr, t, T):
    _gated_headline(im, (90, 100), "EXPOSURE  =  time  ×  aperture  ×  scene luminance", F(FB, 36), ACC_TXT, t)
    boxes = [("TIME", CYAN), ("f-NUMBER", GOLD), ("LUMINANCE", GREEN)]
    for i, (lab, col) in enumerate(boxes):
        x = 90 + i * 380
        dr.rounded_rectangle([x, 220, x + 320, 380], 14, outline=col, width=4)
        dr.text((x + 24, 245), lab, font=F(FB, 28), fill=MUT)
        if i < 2:
            dr.text((x + 332, 275), "×", font=F(FB, 44), fill=FG)
    dr.text((560, 435), "=", font=F(FB, 44), fill=FG)
    dr.rectangle([90, 500, 990, 556], outline=FG, width=3)
    time_v, fn, lum, expo = _expo_cycle(t)
    vals = [(f"{time_v:g} s", CYAN), (f"f/{fn:g}", GOLD), (f"{lum} cd/m²", GREEN)]
    for i, (val, col) in enumerate(vals):
        x = 90 + i * 380
        dr.text((x + 24, 295), val, font=F(FB, 44), fill=col)
    bw = int(min(1.0, expo / 2.2) * 900)
    dr.rectangle([93, 503, 93 + bw, 553], fill=ACC)
    dr.text((90, 580), f"EXPOSURE  {expo:.1f}  lx·s      from EV + scene luminance", font=F(FB, 30), fill=FG)


def ov5(im, dr, t, T):
    # Overlay stack preserved verbatim from the plate version: the
    # readout follows the aperture profile in stops; the formula,
    # f/N line and closing line are gated on their narration
    # sentences (WIN[5] word-share windows). Only the picture under
    # them changed (3D iris render for the plate).
    src_t = t * (PLATE_DUR / T)
    fn, thr = _plate_stop(src_t, PLATE_DUR)
    a_read = ease((t - WIN[5][1][0]) / 0.6) if t >= WIN[5][1][0] else 0.0
    a_form = ease((t - WIN[5][2][0]) / 0.6) if t >= WIN[5][2][0] else 0.0
    a_fn = ease((t - WIN[5][3][0]) / 0.6) if t >= WIN[5][3][0] else 0.0
    a_close = ease((t - WIN[5][4][0]) / 0.6) if t >= WIN[5][4][0] else 0.0
    if a_read > 0:
        band = BAND.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a_read)))
        im.paste(band, (0, 0), band)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    def txt(xy, s, font, fill, a):
        if a > 0:
            ld.text(xy, s, font=font, fill=fill + (int(255 * a),),
                    anchor="mm")
    txt((640, 66), "f-number = focal length ÷ entrance-pupil diameter",
        F(FB, 30), FG, a_form)
    txt((640, 110), "Written as f/N — dimensionless", F(FR, 24), MUT, a_fn)
    txt((640, 536), "Depth of field · diffraction · exposure",
        F(FB, 25), GREEN, a_close)
    txt((640, 592), f"f/{fn:g}", F(FB, 52), FG, a_read)
    txt((640, 638),
        f"Light through: {thr * 100:.1f}% · one stop = half the light",
        F(FR, 25), FG, a_read)
    if a_read > 0:
        ld.rectangle([340, 662, 940, 682], outline=FG + (int(255 * a_read),),
                     width=3)
        ld.rectangle([343, 665, 343 + int(594 * thr), 679],
                     fill=GOLD + (int(255 * a_read),))
    im.paste(lay, (0, 0), lay)


def ov6(im, dr, t, T):
    _gated_headline(im, (90, 100), "EXPOSURE RANGE  —  stops  =  log₂ (contrast ratio)", F(FB, 36), ACC_TXT, t)
    x0, x1, y = 90, 1190, 260
    total = 14
    seg = (x1 - x0) / total
    for i in range(total):
        g = int(30 + 200 * i / (total - 1))
        dr.rectangle([x0 + i * seg + 1, y, x0 + (i + 1) * seg - 1, y + 80], fill=(g, g, int(g * 0.9)))
    dr.text((90, 200), "NEGATIVE FILM  —  ≈ 14 stops", font=F(FB, 30), fill=FG)
    dr.rectangle([x0, y + 150, x0 + seg * 5.5, y + 230], fill=CYAN)
    dr.text((90, y + 245), "STANDARD-DEFINITION VIDEO  —  ≈ 5.5 stops", font=F(FB, 30), fill=CYAN)
    dr.text((90, 620), "Changing exposure moves you INSIDE the range — the range itself stays", font=F(FB, 28), fill=FG)
    # the exposure marker slides inside the range for the whole clip;
    # the range itself never moves (the demonstration)
    mx = x0 + (0.5 + 0.35 * math.sin(t * 0.9)) * (x1 - x0)
    dr.polygon([(mx, y - 28), (mx - 14, y - 56), (mx + 14, y - 56)], fill=RED)


def _chip7(im, x, y, s, alpha, fill=GOLD, size=25):
    """Bottom-baseline chip (single owner of the y 585-640 zone in
    beat 7), in the series chip idiom."""
    if alpha <= 0:
        return
    f = F(FB, size)
    tw_ = ImageDraw.Draw(im).textlength(s, font=f)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([x, y, x + tw_ + 36, y + 44], 12,
                         fill=(14, 14, 20, int(205 * alpha)),
                         outline=(110, 110, 125, int(255 * alpha)), width=2)
    im.paste(lay, (0, 0), lay)
    lay2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld2 = ImageDraw.Draw(lay2)
    ld2.text((x + 18, y + 9), s, font=f, fill=fill + (int(255 * alpha),))
    im.paste(lay2, (0, 0), lay2)


def ov7(im, dr, t, T):
    # New close (Dec 27, 2026): headline through the preserved
    # hdr_gate; section-preview chips on the single bottom baseline,
    # gated on their narration sentences; the closing line is
    # end-gated on the final sentence.
    w = WIN[7]
    # Final-beat exit (standard §4): the headline fades out with the
    # construction starting at the last sentence's anchor; the
    # closing line below then stands alone on the panel.
    exit_a = ease((t - w[5][0]) / 1.5) if t >= w[5][0] else 0.0
    _gated_headline(im, (60, 55), "A LENS IS NOT A WINDOW — IT FORMS THE IMAGE", F(FB, 34), ACC_TXT, t, extra=1.0 - exit_a)
    def sent_alpha(i, fade=0.6):
        a, b = w[i]
        if t < a:
            return 0.0
        # fade OUT completes at the sentence end (not after it), so a
        # chip never shares the bottom baseline with the next element
        out = (1.0 - ease((t - (b - fade)) / fade)) if i < 5 else 1.0
        return ease((t - a) / fade) * out
    _chip7(im, 90, 596, "Focal Length", sent_alpha(2), fill=GOLD)
    _chip7(im, 330, 596, "Aberrations", sent_alpha(3), fill=RED)
    _chip7(im, 570, 596, "Coatings · Zoom", sent_alpha(4), fill=CYAN)
    a_end = ease((t - w[5][0]) / 0.8) if t >= w[5][0] else 0.0
    if a_end > 0:
        s = "That Is the Road Ahead"
        f = F(FB, 30)
        tw_ = dr.textlength(s, font=f)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        ld.text(((W - tw_) / 2, 596), s, font=f, fill=FG + (int(255 * a_end),))
        im.paste(lay, (0, 0), lay)


OVERLAYS = {2: ov2, 3: ov3, 4: ov4, 5: ov5, 6: ov6, 7: ov7}




# ==================================================================
# 2D CONSTRUCTIONS (Dec 28, 2026 — Optics 2D Construction Standard)
# Beats 2-6 are redrawn as clean 2D diagrams on a clean dark panel
# (RGB (10, 10, 14), faint top gradient band): true biconvex profile
# from circular arcs at hero size, gold real rays, cyan dashed
# virtuals, textbook axis / F / screen / eye language, elements
# stepping in at their narration-sentence anchors (fade <= 0.8 s).
# These beats BYPASS the cinematic plate composite entirely.
# Parent sphere (standard §2, amended Dec 28, 2026 19:49 EST):
# applied in beat 5, where the lens is introduced as a subject —
# the exit surface's arc is extended dashed into its full circle
# with the center of curvature marked "C" (gated in after the
# header pill clears, out before the formula line lands; the radius
# line is omitted because the narration speaks of focal length,
# not radius — the focal length carries its own dimension line).
# Skipped in beat 2: luminance is the subject there, and a full
# R~242 dashed circle would cross the beat's always-on bottom text
# lines (the standard's clutter exemption). Beat 4's construction
# is the factor-product diagram itself (no lens icon — the subject
# is the product, not curvature). Beat 7 stays a 3D scene but its
# construction fades fully out at the last sentence's anchor so
# the closing line stands alone on the panel (standard §4).
# All overlay TEXT (ov2-ov7) keeps its wording, positions and
# gating verbatim; only the scene graphics changed.
# Review fixes (Dec 28, 2026, finishing pass): beat 2's eye now
# fades in with its rays (sentence 3, not 4); beat 5's landscape
# construction sits 15 px higher and its focal-length dimension
# 8 px higher so the parent-sphere's bottom arc clears the f/
# readout and the dimension line clears the closing line; the
# "Entrance Pupil Diameter" label moved left in both orientations
# so the lens-plane extension line no longer crosses it.
# ==================================================================
PANEL_RGB = (10, 10, 14)
GLASS_FILL = (120, 170, 255)
GLASS_EDGE = (200, 220, 255)
SPHERE_COL = (140, 180, 255)
AXIS_COL = (172, 172, 168)
RAY_COL = (255, 214, 90)
PANEL_BEATS = (2, 3, 4, 5, 6)


def _fade(t, t0, d=0.8):
    return ease((t - t0) / d) if t > t0 else 0.0


def _panel(w, h):
    arr = np.zeros((h, w, 3), np.float32)
    top = np.array((0.075, 0.075, 0.095), np.float32)
    bot = np.array((10 / 255.0, 10 / 255.0, 14 / 255.0), np.float32)
    g = np.clip(1.0 - np.arange(h, dtype=np.float32) / max(1.0, h * 0.55),
                0.0, 1.0)[:, None, None]
    arr[:] = bot[None, None, :] + (top - bot)[None, None, :] * g
    return Image.fromarray(np.clip(arr * 255, 0, 255).astype(np.uint8), "RGB")


def _lay(w, h):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def _paste(im, lay, a):
    if a <= 0.001:
        return
    if a < 0.999:
        lay = lay.copy()
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    im.paste(lay, (0, 0), lay)


def _lens_geom(cx, cy, hh, th):
    """Biconvex profile points + sphere radius/centre offset.
    Returns (pts, R, d): left arc is part of the circle centred at
    (cx + d, cy), right arc of the circle at (cx - d, cy)."""
    R = ((hh / 2.0) ** 2 + th * th) / (2.0 * th)
    d = R - th
    ys = np.linspace(-hh / 2.0, hh / 2.0, 41)
    left = [((cx + d) - math.sqrt(max(R * R - y * y, 0.0)), cy + y) for y in ys]
    right = [((cx - d) + math.sqrt(max(R * R - y * y, 0.0)), cy + y)
             for y in ys[::-1]]
    return left + right, R, d


def _lens_x_at(cx, d, R, y, cy, side):
    """Glass surface x at height y ('left' / 'right' surface)."""
    dx = math.sqrt(max(R * R - (y - cy) ** 2, 0.0))
    return (cx + d) - dx if side == "left" else (cx - d) + dx


def _draw_lens(im, cx, cy, hh, th, a, name=None, name_xy=None, name_size=24):
    w, h = im.size
    pts, _R, _d = _lens_geom(cx, cy, hh, th)
    lay = _lay(w, h)
    dr = ImageDraw.Draw(lay)
    dr.polygon(pts, fill=GLASS_FILL + (95,))
    dr.line(pts + [pts[0]], fill=GLASS_EDGE + (255,), width=6, joint="curve")
    # textbook lens symbol: arrowheads at the rim ends, on the axis
    dr.polygon([(cx - 9, cy - hh / 2 + 4), (cx + 9, cy - hh / 2 + 4),
                (cx, cy - hh / 2 - 15)], fill=GLASS_EDGE + (255,))
    dr.polygon([(cx - 9, cy + hh / 2 - 4), (cx + 9, cy + hh / 2 - 4),
                (cx, cy + hh / 2 + 15)], fill=GLASS_EDGE + (255,))
    _paste(im, lay, a)
    if name and name_xy:
        lay = _lay(w, h)
        dr = ImageDraw.Draw(lay)
        dr.text(name_xy, name, font=F(FB, name_size), fill=FG + (255,),
                anchor="mm")
        _paste(im, lay, a)


def _draw_axis(im, y, x0, x1, a):
    w, h = im.size
    lay = _lay(w, h)
    dr = ImageDraw.Draw(lay)
    dr.line([(x0, y), (x1 - 14, y)], fill=AXIS_COL + (255,), width=3)
    dr.polygon([(x1, y), (x1 - 16, y - 7), (x1 - 16, y + 7)],
               fill=AXIS_COL + (255,))
    _paste(im, lay, a)


def _arrowhead(dr, tip, ang, size, col, alpha):
    for s in (-0.42, 0.42):
        dr.line([tip, (tip[0] - size * math.cos(ang + s),
                       tip[1] - size * math.sin(ang + s))],
                fill=col + (alpha,), width=5)


def _draw_ray(im, pts, a, col=RAY_COL, width=6, glow=True, dashed=False,
              arrow_end=False, arrow_at=None):
    w, h = im.size
    lay = _lay(w, h)
    dr = ImageDraw.Draw(lay)
    if dashed:
        # dashed polyline: dash 16, gap 12 along the path
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L = math.hypot(x1 - x0, y1 - y0)
            if L < 1:
                continue
            ux, uy = (x1 - x0) / L, (y1 - y0) / L
            s = 0.0
            while s < L:
                e = min(L, s + 16)
                dr.line([(x0 + ux * s, y0 + uy * s),
                         (x0 + ux * e, y0 + uy * e)],
                        fill=col + (255,), width=width)
                s += 28
    else:
        if glow:
            dr.line(pts, fill=col + (50,), width=12, joint="curve")
        dr.line(pts, fill=col + (255,), width=width, joint="curve")
    if arrow_end:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        _arrowhead(dr, (x1, y1), math.atan2(y1 - y0, x1 - x0), 20, col, 255)
    if arrow_at is not None:
        i = arrow_at
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        _arrowhead(dr, (mx, my), math.atan2(y1 - y0, x1 - x0), 20, col, 255)
    _paste(im, lay, a)


def _dashed_circle(im, cx, cy, R, col, a, width=4):
    w, h = im.size
    lay = _lay(w, h)
    dr = ImageDraw.Draw(lay)
    step = 14.0
    total = 2 * math.pi * R
    s = 0.0
    while s < total:
        if int(s // (step * 2)) % 2 == 0:
            seg = []
            for u in np.linspace(s, min(total, s + step + 2), 5):
                th = u / R
                seg.append((cx + R * math.cos(th), cy + R * math.sin(th)))
            dr.line(seg, fill=col + (255,), width=width)
        s += step
    _paste(im, lay, a)


def _draw_eye(im, cx, cy, ew, eh, a):
    w, h = im.size
    lay = _lay(w, h)
    dr = ImageDraw.Draw(lay)
    dr.ellipse([cx - ew / 2, cy - eh / 2, cx + ew / 2, cy + eh / 2],
               outline=FG + (255,), width=5)
    r = eh * 0.27
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], outline=CYAN + (255,),
               width=4)
    dr.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=FG + (255,))
    _paste(im, lay, a)


def _dim_h(im, x0, x1, y, a, col=MUT):
    """Horizontal dimension line with end ticks + outward arrowheads."""
    w, h = im.size
    lay = _lay(w, h)
    dr = ImageDraw.Draw(lay)
    dr.line([(x0, y), (x1, y)], fill=col + (255,), width=3)
    for x in (x0, x1):
        dr.line([(x, y - 9), (x, y + 9)], fill=col + (255,), width=3)
    _arrowhead(dr, (x0, y), math.pi, 15, col, 255)
    _arrowhead(dr, (x1, y), 0.0, 15, col, 255)
    _paste(im, lay, a)


def _text(im, xy, s, font, fill, a, anchor="mm"):
    if a <= 0.001:
        return
    w, h = im.size
    lay = _lay(w, h)
    dr = ImageDraw.Draw(lay)
    dr.text(xy, s, font=font, fill=fill + (255,), anchor=anchor)
    _paste(im, lay, a)


# ---- Beat 2: luminance — patch -> biconvex lens -> eye, solid angle ----
def diagram2(t, w, h, portrait=False):
    im = _panel(w, h).convert("RGBA")
    W2 = WIN[2]
    if portrait:
        ay, ax0, ax1 = 640, 40, 680
        px0, px1, py0, py1 = 92, 110, 550, 730
        pc = ((px0 + px1) / 2, (py0 + py1) / 2)
        lcx, lcy = 360, 640
        eye = (610, 640)
        name_xy, dim_y, dim_lab = (360, 448), 800, (209, 820)
    else:
        ay, ax0, ax1 = 385, 70, 1210
        px0, px1, py0, py1 = 170, 192, 295, 475
        pc = ((px0 + px1) / 2, (py0 + py1) / 2)
        lcx, lcy = 640, 385
        eye = (1050, 385)
        name_xy, dim_y, dim_lab = (770, 222), 520, (390, 538)
    hh, th = 300, 52
    _pts, R, d = _lens_geom(lcx, lcy, hh, th)
    _draw_axis(im, ay, ax0, ax1, _fade(t, 0.0))
    a_patch = _fade(t, W2[1][0])
    lay = _lay(w, h)
    dr = ImageDraw.Draw(lay)
    dr.rectangle([px0, py0, px1, py1], fill=(255, 190, 90) + (225,),
                 outline=FG + (255,), width=3)
    _paste(im, lay, a_patch)
    a_lens = _fade(t, W2[1][0])
    _draw_lens(im, lcx, lcy, hh, th, a_lens, name="Biconvex Lens",
               name_xy=name_xy, name_size=24 if portrait else 26)
    # distance dimension: patch -> lens plane (with patch/lens step)
    lx_apex = lcx - th
    _dim_h(im, pc[0], lx_apex, dim_y, a_patch)
    _text(im, dim_lab, "Distance", F(FR, 20 if portrait else 22), MUT,
          a_patch)
    a_ray = _fade(t, W2[2][0])
    # solid-angle cone edges: patch corners -> eye point
    _draw_ray(im, [(px1, py0), eye], a_ray * 0.85, width=5, glow=False)
    _draw_ray(im, [(px1, py1), eye], a_ray * 0.85, width=5, glow=False)
    # rays from the patch through the lens to the eye (bent at the lens)
    for i, sy in enumerate((pc[1] - 60, pc[1], pc[1] + 60)):
        ly = lcy + (sy - pc[1]) * 0.55
        xl = _lens_x_at(lcx, d, R, ly, lcy, "left")
        xr = _lens_x_at(lcx, d, R, ly, lcy, "right")
        path = [(px1, sy), (xl, ly), (xr, ly), eye]
        _draw_ray(im, path, a_ray, arrow_end=True)
        if a_ray > 0.05:
            # a light pulse travels patch -> lens -> eye
            segs = [math.hypot(path[j + 1][0] - path[j][0],
                               path[j + 1][1] - path[j][1])
                    for j in range(3)]
            L = sum(segs)
            s = ((t * 0.45 + i * 0.33) % 1.0) * L
            for j in range(3):
                if s <= segs[j]:
                    u = s / max(segs[j], 1e-6)
                    P = (path[j][0] + (path[j + 1][0] - path[j][0]) * u,
                         path[j][1] + (path[j + 1][1] - path[j][1]) * u)
                    lay = _lay(w, h)
                    dr = ImageDraw.Draw(lay)
                    dr.ellipse([P[0] - 6, P[1] - 6, P[0] + 6, P[1] + 6],
                               fill=(255, 250, 230) + (255,))
                    _paste(im, lay, a_ray)
                    break
                s -= segs[j]
    _draw_eye(im, eye[0], eye[1], 92 if portrait else 110,
              54 if portrait else 64, _fade(t, W2[2][0]))
    return im.convert("RGB")


_CANDLE_IMG = None


def _candle_photo(w, h, tip_x, tip_y, base_y):
    """plate-candle.png placed in a full-frame RGBA layer: flame
    tip on (tip_x, tip_y), wax base on base_y, edges feathered so
    the plate's black background melts into the panel. Flame-tip
    and base fractions measured from the plate itself."""
    global _CANDLE_IMG
    if _CANDLE_IMG is None:
        _CANDLE_IMG = Image.open(
            os.path.join(CLIPS, "plate-candle.png")).convert("RGB")
    src = _CANDLE_IMG
    scale = (base_y - tip_y) / ((0.889 - 0.1267) * src.height)
    nw = max(2, int(round(src.width * scale)))
    nh = max(2, int(round(src.height * scale)))
    ox = int(round(tip_x - 0.4895 * nw))
    oy = int(round(tip_y - 0.1267 * nh))
    small = src.resize((nw, nh), Image.LANCZOS).convert("RGBA")
    fxr = max(8, int(nw * 0.10))
    fyr = max(8, int(nh * 0.10))
    xs = np.clip(np.minimum(np.arange(nw), nw - 1 - np.arange(nw))
                 / fxr, 0, 1)
    ys = np.clip(np.minimum(np.arange(nh), nh - 1 - np.arange(nh))
                 / fyr, 0, 1)
    grad = np.minimum(ys[:, None], xs[None, :])
    small.putalpha(Image.fromarray((grad * 255).astype(np.uint8)))
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.paste(small, (ox, oy), small)
    return out


# ---- Beat 3: candela — candle, ray fan, solid-angle wedge ----
def diagram3(t, w, h, portrait=False):
    im = _panel(w, h).convert("RGBA")
    if portrait:
        fx, fy = 150, 655
        bx0, bx1, by0, by1 = 118, 182, 700, 830
        ray_len = 300
    else:
        fx, fy = 230, 392
        bx0, bx1, by0, by1 = 198, 262, 432, 562
        ray_len = 330
    a_c = _fade(t, 0.0)
    # photographic candle (icon audit, Dec 31, 2026): the plate's
    # flame tip lands on the fan origin and its base on the old
    # pictogram's base line, edges feathered into the panel; the
    # solid-angle fan, wedge arc and pulses below are unchanged
    if a_c > 0.001:
        ph = _candle_photo(w, h, fx, fy - 20, by1)
        ph.putalpha(ph.split()[3].point(lambda v: int(v * a_c)))
        im.paste(ph, (0, 0), ph)
    a_ray = _fade(t, WIN[3][2][0])
    if a_ray > 0.001:
        angs = [-30, -20, -10, 0, 10, 20, 30]
        ends = [(fx + ray_len * math.cos(math.radians(a)),
                 fy - ray_len * math.sin(math.radians(a))) for a in angs]
        # solid-angle wedge fill + boundary arc
        lay = _lay(w, h)
        dr = ImageDraw.Draw(lay)
        dr.polygon([(fx, fy), ends[0], ends[-1]], fill=RAY_COL + (16,))
        _paste(im, lay, a_ray)
        arc = [(fx + 120 * math.cos(math.radians(a)),
                fy - 120 * math.sin(math.radians(a)))
               for a in np.linspace(-30, 30, 25)]
        _draw_ray(im, arc, a_ray, width=4, glow=False)
        for i, e in enumerate(ends):
            _draw_ray(im, [(fx, fy), e], a_ray,
                      width=7 if i in (0, len(ends) - 1) else 5,
                      arrow_end=True)
            u = (t / 2.6 + i * 0.15) % 1.0
            P = (fx + (e[0] - fx) * u, fy + (e[1] - fy) * u)
            lay = _lay(w, h)
            dr = ImageDraw.Draw(lay)
            dr.ellipse([P[0] - 6, P[1] - 6, P[0] + 6, P[1] + 6],
                       fill=(255, 250, 230) + (255,))
            _paste(im, lay, a_ray)
    return im.convert("RGB")


# ---- Beat 4: exposure — landscape is the factor diagram (ov4) on the
# panel; portrait carries the source -> lens -> sensor strip ----
def diagram4(t, w, h, portrait=False):
    im = _panel(w, h).convert("RGBA")
    if not portrait:
        return im.convert("RGB")
    ay = 640
    _draw_axis(im, ay, 40, 680, _fade(t, 0.0))
    lcx, lcy, hh, th = 330, 640, 260, 44
    _pts, R, d = _lens_geom(lcx, lcy, hh, th)
    _t_v, _fn, _lum, expo = _expo_cycle(t)
    glow = min(1.0, expo / 2.2)
    a = _fade(t, 0.0)
    lay = _lay(w, h)
    dr = ImageDraw.Draw(lay)
    for sy in (590, 640, 690):
        dr.ellipse([80 - 8, sy - 8, 80 + 8, sy + 8], fill=RAY_COL + (255,))
    _paste(im, lay, a)
    _draw_lens(im, lcx, lcy, hh, th, a)
    for sy in (590, 640, 690):
        ly = lcy + (sy - lcy) * 0.6
        xl = _lens_x_at(lcx, d, R, ly, lcy, "left")
        xr = _lens_x_at(lcx, d, R, ly, lcy, "right")
        _draw_ray(im, [(88, sy), (xl, ly), (xr, ly), (596, 640)], a,
                  arrow_end=True)
    lay = _lay(w, h)
    dr = ImageDraw.Draw(lay)
    dr.rectangle([596, 540, 608, 740], fill=(40, 44, 54) + (255,),
                 outline=(120, 130, 145) + (255,), width=3)
    _paste(im, lay, a)
    lay = _lay(w, h)
    dr = ImageDraw.Draw(lay)
    dr.ellipse([560, 570, 644, 710], fill=(255, 200, 90) + (int(110 * glow),))
    _paste(im, lay, a)
    return im.convert("RGB")


# ---- Beat 5: f-number — lens, parent sphere, pupil, focal length ----
def diagram5(t, w, h, portrait=False):
    im = _panel(w, h).convert("RGBA")
    W5 = WIN[5]
    T = clip_dur(5)
    src_t = t * (PLATE_DUR / T)
    frac = _plate_aperture_frac(src_t)
    if portrait:
        ay, ax0, ax1 = 640, 40, 680
        lcx, lcy = 272, 640
        f_dist = 260
        dim_y, dim_lab = 830, (410, 860)
        d_lab = (148, 792)
        c_lab = (430, 575)
    else:
        ay, ax0, ax1 = 315, 70, 1210
        lcx, lcy = 400, 315
        f_dist = 340
        dim_y, dim_lab = 512, (570, 486)
        d_lab = (255, 500)
        c_lab = (560, 262)
    hh, th = 300, 52
    _pts, R, d = _lens_geom(lcx, lcy, hh, th)
    fx = lcx + f_dist
    D = frac * 230.0
    _draw_axis(im, ay, ax0, ax1, _fade(t, 0.0))
    # parent sphere: exit surface extended dashed into its full
    # circle, center of curvature marked — in after the header pill,
    # out before the formula sentence (M1-safe, uncluttered)
    a_sph = _fade(t, 3.0) * (1.0 - _fade(t, W5[2][0] - 0.6, 0.6))
    if a_sph > 0.001:
        C = (lcx + d, lcy)
        _dashed_circle(im, C[0], C[1], R, SPHERE_COL, a_sph)
        lay = _lay(w, h)
        dr = ImageDraw.Draw(lay)
        dr.line([(C[0] - 10, C[1]), (C[0] + 10, C[1])],
                fill=SPHERE_COL + (255,), width=4)
        dr.line([(C[0], C[1] - 10), (C[0], C[1] + 10)],
                fill=SPHERE_COL + (255,), width=4)
        dr.ellipse([C[0] - 4, C[1] - 4, C[0] + 4, C[1] + 4],
                   fill=SPHERE_COL + (255,))
        _paste(im, lay, a_sph)
        _text(im, c_lab, "C", F(FR, 24), SPHERE_COL, a_sph)
    _draw_lens(im, lcx, lcy, hh, th, _fade(t, 0.2))
    # collimated bundle whose width IS the pupil diameter; bends at
    # the lens to the focal point, then diverges (synced to the same
    # PLATE_APERTURE profile as the f/ readout in ov5)
    a_b = _fade(t, W5[1][0])
    if a_b > 0.001:
        for yy in (lcy - D / 2, lcy + D / 2):
            if D < 10:
                continue
            xl = _lens_x_at(lcx, d, R, yy, lcy, "left")
            xr = _lens_x_at(lcx, d, R, yy, lcy, "right")
            y_end = lcy + (lcy - yy) * ((ax1 - fx) / max(fx - xr, 1.0))
            _draw_ray(im, [(ax0 + 20, yy), (xl, yy), (xr, yy), (fx, lcy),
                           (ax1, y_end)], a_b, arrow_at=0)
    # aperture stop bars + entrance-pupil dimension (ratio sentence)
    a_s = _fade(t, W5[2][0])
    if a_s > 0.001:
        lay = _lay(w, h)
        dr = ImageDraw.Draw(lay)
        sx = 5
        dr.rectangle([lcx - sx, lcy - hh / 2, lcx + sx, lcy - D / 2],
                     fill=(215, 215, 220) + (255,))
        dr.rectangle([lcx - sx, lcy + D / 2, lcx + sx, lcy + hh / 2],
                     fill=(215, 215, 220) + (255,))
        _paste(im, lay, a_s)
        # D dimension, left of the lens
        dx = lcx - 70
        lay = _lay(w, h)
        dr = ImageDraw.Draw(lay)
        dr.line([(dx, lcy - D / 2), (dx, lcy + D / 2)],
                fill=MUT + (255,), width=3)
        dr.line([(dx - 12, lcy - D / 2), (dx + 12, lcy - D / 2)],
                fill=MUT + (255,), width=3)
        dr.line([(dx - 12, lcy + D / 2), (dx + 12, lcy + D / 2)],
                fill=MUT + (255,), width=3)
        if D >= 56:
            _arrowhead(dr, (dx, lcy - D / 2), -math.pi / 2, 14, MUT, 255)
            _arrowhead(dr, (dx, lcy + D / 2), math.pi / 2, 14, MUT, 255)
        _paste(im, lay, a_s)
        _text(im, d_lab, "Entrance Pupil Diameter",
              F(FR, 20 if portrait else 22), FG, a_s)
        # focal point + focal-length dimension
        lay = _lay(w, h)
        dr = ImageDraw.Draw(lay)
        dr.line([(fx, lcy - 9), (fx, lcy + 9)], fill=FG + (255,), width=4)
        dr.line([(lcx, lcy + hh / 2 + 4), (lcx, dim_y + 4)],
                fill=MUT + (255,), width=2)
        dr.line([(fx, lcy + 14), (fx, dim_y + 4)], fill=MUT + (255,),
                width=2)
        _paste(im, lay, a_s)
        _text(im, (fx + 12, lcy + 22), "F", F(FR, 24), FG, a_s,
              anchor="mm")
        _dim_h(im, lcx, fx, dim_y, a_s)
        _text(im, dim_lab, "Focal Length", F(FR, 20 if portrait else 22),
              FG, a_s)
    return im.convert("RGB")


# ---- Beat 6: exposure range — landscape is the range bars (ov6) on
# the panel; portrait carries the two bars + sliding marker ----
def diagram6(t, w, h, portrait=False):
    im = _panel(w, h).convert("RGBA")
    if not portrait:
        return im.convert("RGB")
    a = _fade(t, 0.0)
    x0, x1 = 60, 660
    total = 14
    seg = (x1 - x0) / total
    lay = _lay(w, h)
    dr = ImageDraw.Draw(lay)
    for i in range(total):
        g = int(30 + 200 * i / (total - 1))
        dr.rectangle([x0 + i * seg + 1, 470, x0 + (i + 1) * seg - 1, 540],
                     fill=(g, g, int(g * 0.9)) + (255,))
    dr.rectangle([x0, 610, x0 + seg * 5.5, 680], fill=CYAN + (255,))
    mx = x0 + (0.5 + 0.35 * math.sin(t * 0.9)) * (x1 - x0)
    dr.polygon([(mx, 428), (mx - 14, 400), (mx + 14, 400)], fill=RED + (255,))
    _paste(im, lay, a)
    _text(im, (x0, 452), "NEGATIVE FILM  —  ≈ 14 stops", F(FB, 22), FG, a,
          anchor="lm")
    _text(im, (x0, 706), "STANDARD-DEFINITION VIDEO  —  ≈ 5.5 stops", F(FB, 22), CYAN,
          a, anchor="lm")
    return im.convert("RGB")


DIAGRAMS = {2: diagram2, 3: diagram3, 4: diagram4, 5: diagram5,
            6: diagram6}


_LUM_PLATE = {}


def _lum_plate(w, h):
    """plate-luminance.png cover-cropped to the frame, graded
    dark so the header cards and overlay text stay legible."""
    if (w, h) not in _LUM_PLATE:
        src = Image.open(os.path.join(
            CLIPS, "plate-luminance.png")).convert("RGB")
        s = max(w / src.width, h / src.height)
        nw, nh = int(round(src.width * s)), int(round(src.height * s))
        im = src.resize((nw, nh), Image.LANCZOS)
        x = (nw - w) // 2
        y = (nh - h) // 2
        im = im.crop((x, y, x + w, y + h))
        arr = np.asarray(im).astype(np.float32) * 0.82
        _LUM_PLATE[(w, h)] = Image.fromarray(
            np.clip(arr, 0, 255).astype(np.uint8))
    return _LUM_PLATE[(w, h)].copy()


def frame_image(beat, t, portrait=False):
    """One finished frame. Beats 2-6: clean 2D diagram on the dark
    panel (+ preserved text overlay for landscape; portrait carries
    the diagram's own labels only). Beats 1 and 7: the true
    photographic plate (owner's call, Dec 31, 2026); beat 7
    additionally fades to the clean panel at its final sentence
    (standard §4 exit)."""
    if beat in PANEL_BEATS:
        w, h = (720, 1280) if portrait else (W, H)
        im = DIAGRAMS[beat](t, w, h, portrait=portrait)
        if portrait:
            return im
        im = im.convert("RGBA")
        dr = ImageDraw.Draw(im, "RGBA")
        OVERLAYS[beat](im, dr, t, clip_dur(beat))
        return im.convert("RGB")
    if beat in (1, 7):
        # TRUE PHOTOGRAPHIC PLATE (owner's call, Dec 31, 2026):
        # the establishing and closing shots are a photograph — a
        # real camera lens, aperture blades and coating colours in
        # the glass — replacing the glossy rendered element
        # composited over the aperture plate video. The narration
        # names no visual, so it is untouched; beat 7 keeps its
        # fade to the panel and its flat 2D overlay.
        w, h = (720, 1280) if portrait else (W, H)
        im = _lum_plate(w, h)
        if beat == 7:
            ex = _fade(t, WIN[7][5][0], 1.5)
            if ex > 0:
                im = Image.blend(im, _panel(w, h), ex)
        if portrait:
            return im
        im = im.convert("RGBA")
        ov = OVERLAYS.get(beat)
        if ov is not None:
            dr = ImageDraw.Draw(im, "RGBA")
            ov(im, dr, t, clip_dur(beat))
        return im.convert("RGB")
    if portrait:
        rw, rh = 360, 640
        hdr, _cam = render_scene(beat, t, rw, rh, portrait=True)
        im = _cine(finish(hdr, 720, 1280, exposure=1.15))
        if beat == 7:
            ex = _fade(t, WIN[7][5][0], 1.5)
            if ex > 0:
                im = Image.blend(im, _panel(720, 1280), ex)
        return im
    hdr, _cam = render_scene(beat, t, RW, RH, portrait=False)
    im = finish(hdr, W, H, exposure=1.15)
    im = _cine(im)
    if beat == 7:
        ex = _fade(t, WIN[7][5][0], 1.5)
        if ex > 0:
            im = Image.blend(im.convert("RGB"), _panel(W, H), ex)
    im = im.convert("RGBA")
    ov = OVERLAYS.get(beat)
    if ov is not None:
        dr = ImageDraw.Draw(im, "RGBA")
        ov(im, dr, t, clip_dur(beat))
    return im.convert("RGB")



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
_CINE_PLATE = os.path.join(CLIPS, "plate-aperture.mp4")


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


def render_pipe(idx, seconds, portrait=False):
    """Stream frames to ffmpeg (rawvideo pipe) — no PNG intermediates."""
    w, h = (720, 1280) if portrait else (W, H)
    out = os.path.join(CLIPS, "portrait", f"beat{idx}.mp4") if portrait \
        else os.path.join(CLIPS, f"beat{idx}.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    n = int(seconds * FPS)
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30", out],
        stdin=subprocess.PIPE)
    for k in range(n):
        fr = frame_image(idx, k / FPS, portrait=portrait)
        proc.stdin.write(fr.tobytes())
        if k % 300 == 0:
            print(f"  beat{idx}{'p' if portrait else ''} frame {k}/{n}", flush=True)
    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed for beat {idx}")
    print("clip", out, f"{seconds:.2f}s")


def main():
    only = [int(a) for a in sys.argv[1:]]
    for idx in range(1, 8):
        if only and idx not in only:
            continue
        render_pipe(idx, clip_dur(idx), portrait=False)
    print("all clips done")


if __name__ == "__main__":
    main()
