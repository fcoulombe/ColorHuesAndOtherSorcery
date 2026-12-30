"""Animated clips for the Reflection episode — What is Reflection? (1280x720).

Re-cut Dec 26, 2026 (Light and Perception split, Package A): the
former beats 3-4 are now the separate Fresnel Effect episode
(Ep32); this folder keeps beats 1-2 only, as Ep31. Two beats
rendered at FULL segment length (no looping in the build), 30 fps
true unique frames, timed from the ASR sentence anchors in
timings.json.

3D REWORK (Dec 27, 2026, owner verdict: "the animations look
crap — make 3D animation sequences to illustrate what you're
saying"): every scene is now a genuine 3D render — an analytic
ray tracer at 640x360 in HDR (tone-mapped, upscaled, dithered,
the engine pattern proven in episodes/scattering), with
volumetric beams ray-marched through the scene and measured
overlays (angles, normals, labels) projected from the same 3D
geometry, so what the overlay claims is what the render does:

  Beat 1 — a dark mirror world (glowing orbs over a polished
  floor, their images formed by true reflected rays); the law of
  reflection staged in 3D: a source orb, volumetric incident and
  reflected beams at exactly 30 degrees either side of a standing
  normal, arcs and readouts projected from the geometry, and the
  translucent plane of incidence fading in on its spoken line;
  back to the mirror world for specular reflection, parallel
  beams keeping formation across the floor.
  Beat 2 — a rough matte surface under parallel beams, each
  impact blooming into a diffuse dome; a cutaway into the
  material: photons rattling among ray-traced grains and fibres,
  each bounce an exact specular reflection; a field of tilted
  mirror facets, each obeying the law about its own normal;
  the red book — coloured photons inside its material, the
  green and blue drunk on the wander, the red share climbing
  back out; and a Lambertian close: a matte patch whose
  brightness holds while the camera orbits, beside a polished
  strip whose reflection swings.

Narration, audio, subtitles and timings are UNCHANGED; every
on-screen string and its timing is carried over from the
previous cut verbatim. PIL + numpy + stdlib only (the Mac build
must run this). Deterministic: seeded fields and simulations,
so the VM and the Mac render identical frames.
"""
import json, math, os, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (12, 12, 16); FG = (240, 240, 235); MUT = (172, 172, 168)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255)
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
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.30}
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
        fn(k / FPS).convert("RGB").save(os.path.join(fd, f"{k:04d}.png"))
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
    of BAND): alpha 110 at the top edge, feathering out by y=200.
    Keeps the title legible over bright footage."""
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
    idx (1-based), from timings.json word_starts — used to land the
    format-name chips (RGBA16F / OpenEXR / scRGB / ACES) on the
    spoken word, per the series chip rule."""
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]


def _fit_font(path, size, text, max_w):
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
        text_a(im, (cx, cy), title, F(FB, 32), title_col, alpha, anchor="mm")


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


# ==================================================================
# 3D ENGINE (adapted from episodes/scattering, Dec 26-27, 2026):
# analytic ray tracing at RW x RH in HDR, ray-marched volumetric
# beams, float tonemap + upscale + fixed dither. Deterministic.
# ==================================================================
RW, RH = 640, 360


def _v3(x, y, z):
    return np.array([x, y, z], np.float32)


def _norm(v):
    v = np.asarray(v, np.float32)
    return v / max(1e-9, float(np.linalg.norm(v)))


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


def _hit_spheres(org, d, spheres):
    """spheres: list of dicts with c (center) and r. Returns
    (depth, normal, index) at render resolution."""
    depth = np.full((RH, RW), 1e9, np.float32)
    norm = np.zeros((RH, RW, 3), np.float32)
    idxm = np.full((RH, RW), -1, np.int32)
    for i, sph in enumerate(spheres):
        c = np.asarray(sph["c"], np.float32); r = float(sph["r"])
        oc = org - c
        b = np.einsum('ijk,k->ij', d, oc)
        cc = float(oc @ oc) - r * r
        disc = b * b - cc
        t = -b - np.sqrt(np.maximum(disc, 0))
        m = (disc > 0) & (t > 0.05) & (t < depth)
        if not m.any():
            continue
        depth = np.where(m, t, depth)
        p = org[None, None, :] + d * t[..., None]
        n = (p - c[None, None, :]) / r
        norm = np.where(m[..., None], n, norm)
        idxm = np.where(m, i, idxm)
    return depth, norm, idxm


def _hit_plane_y(org, d, y):
    t = (y - org[1]) / np.where(np.abs(d[..., 1]) < 1e-6, 1e-6, d[..., 1])
    return np.where((d[..., 1] < -1e-5) & (t > 0.05), t, 1e9).astype(np.float32)


def _hit_plane(org, d, p0, n):
    """General plane through p0 with unit normal n (front face)."""
    n = np.asarray(n, np.float32); p0 = np.asarray(p0, np.float32)
    dn = np.einsum('ijk,k->ij', d, n)
    t = np.einsum('k,k->', p0 - org, n) / np.where(np.abs(dn) < 1e-6, 1e-6, dn)
    return np.where((dn < -1e-5) & (t > 0.05), t, 1e9).astype(np.float32)


def _hit_box(org, d, bmin, bmax):
    """Axis-aligned box: returns (depth, normal)."""
    bmin = np.asarray(bmin, np.float32); bmax = np.asarray(bmax, np.float32)
    inv = 1.0 / np.where(np.abs(d) < 1e-7, 1e-7, d)
    t0 = (bmin - org) * inv; t1 = (bmax - org) * inv
    tsm = np.minimum(t0, t1); tbg = np.maximum(t0, t1)
    tmin = np.max(tsm, axis=2); tmax = np.min(tbg, axis=2)
    ok = (tmax > np.maximum(tmin, 0.05))
    depth = np.where(ok, tmin, 1e9).astype(np.float32)
    norm = np.zeros((RH, RW, 3), np.float32)
    if ok.any():
        ax = np.argmax(np.where(ok[..., None], tsm, -1e9), axis=2)
        sgn = np.where(np.take_along_axis(
            t0, ax[..., None], axis=2)[..., 0]
            < np.take_along_axis(t1, ax[..., None], axis=2)[..., 0],
            -1.0, 1.0)
        yy, xx = np.mgrid[0:RH, 0:RW]
        norm[yy, xx, ax] = np.where(ok, sgn, 0.0)
    return depth, norm


def _hit_cyl_y(org, d, cx, cz, r, y0, y1):
    """Finite vertical cylinder (side + top cap): (depth, normal)."""
    ocx = org[0] - cx; ocz = org[2] - cz
    dx = d[..., 0]; dz = d[..., 2]
    A = dx * dx + dz * dz
    B = 2.0 * (dx * ocx + dz * ocz)
    C = ocx * ocx + ocz * ocz - r * r
    disc = B * B - 4.0 * np.maximum(A, 1e-9) * C
    sq = np.sqrt(np.maximum(disc, 0))
    t = (-B - sq) / (2.0 * np.maximum(A, 1e-9))
    yhit = org[1] + t * d[..., 1]
    ok = (disc > 0) & (t > 0.05) & (yhit >= y0) & (yhit <= y1)
    depth = np.where(ok, t, 1e9).astype(np.float32)
    norm = np.zeros((RH, RW, 3), np.float32)
    if ok.any():
        P = org[None, None, :] + d * depth[..., None]
        n = np.stack([(P[..., 0] - cx) / r, np.zeros_like(P[..., 0]),
                      (P[..., 2] - cz) / r], axis=2)
        norm = np.where(ok[..., None], n, norm)
    tc = _hit_plane_y(org, d, y1)
    Pc = org[None, None, :] + d * tc[..., None]
    okc = (tc < depth) & ((Pc[..., 0] - cx) ** 2 + (Pc[..., 2] - cz) ** 2 < r * r)
    depth = np.where(okc, tc, depth)
    up = np.zeros((RH, RW, 3), np.float32); up[..., 1] = 1.0
    norm = np.where(okc[..., None], up, norm)
    return depth, norm


def _march(org, d, surf_depth, density_fn, source_fn, far=16.0, steps=16,
           power=1.3):
    """Single-scattering volume integration (scattering engine's
    march, verbatim logic): fixed sample distances masked at
    surf_depth with partial-step weights, so the beam integral
    never depends on what a ray happens to hit."""
    end = np.minimum(surf_depth, np.float32(far))
    L = np.zeros((RH, RW, 3), np.float32)
    T = np.ones((RH, RW, 3), np.float32)
    edges = np.power(np.linspace(0, 1, steps + 1), power)
    for i in range(steps):
        s0, s1 = float(edges[i]), float(edges[i + 1])
        dist = np.float32(0.08 + (s0 + s1) / 2 * (far - 0.08))
        dt = np.float32((s1 - s0) * (far - 0.08))
        P = org[None, None, :] + d * dist
        sig = density_fn(P)
        src = source_fn(P, d, sig)
        sig3 = sig[..., None] if sig.ndim == 2 else sig
        w = np.clip((end - (dist - dt / 2)) / dt, 0.0, 1.0)
        act = (w > 0)[..., None]
        wf = w[..., None]
        L += np.where(act, T * src * (dt * wf), 0.0)
        T *= np.where(act, np.exp(-sig3 * (dt * wf)), 1.0)
    return L, T


def _seg_dist(P, a, b):
    """Distance from points P (...,3) to segment a-b, and the
    axial parameter u in [0,1]."""
    a = np.asarray(a, np.float32); b = np.asarray(b, np.float32)
    ab = b - a
    L2 = float(ab @ ab)
    u = np.clip(np.einsum('...k,k->...', P - a, ab) / max(L2, 1e-9), 0, 1)
    q = a + u[..., None] * ab
    return np.sqrt(np.sum((P - q) ** 2, axis=-1)), u


def _beams_fn(segments):
    """Build (density_fn, source_fn) for a set of volumetric beam
    segments: dicts a, b (endpoints), r (radius), col (HDR), I
    (intensity), sig (density scale). Segment geometry is
    precomputed once; the march calls these per step."""
    pre = []
    for sg in segments:
        a = np.asarray(sg["a"], np.float32); b = np.asarray(sg["b"], np.float32)
        ab = b - a
        pre.append((a, ab, max(float(ab @ ab), 1e-9), sg["r"],
                    np.asarray(sg["col"], np.float32), sg["I"], sg["sig"],
                    _norm(ab)))

    def _prof(P, a, ab, L2, r):
        u = np.clip(np.einsum('...k,k->...', P - a, ab) / L2, 0, 1)
        q = a + u[..., None] * ab
        dist = np.sqrt(np.sum((P - q) ** 2, axis=-1))
        return np.exp(-((dist / r) ** 2)) \
            * (0.25 + 0.75 * np.clip(np.sin(np.pi * u), 0, None) ** 0.5)

    def density(P):
        s = np.zeros(P.shape[:2], np.float32)
        for a, ab, L2, r, col, I, sig, bdir in pre:
            s = s + sig * _prof(P, a, ab, L2, r)
        return s

    def source(P, dd, sig):
        out = np.zeros(P.shape[:2] + (3,), np.float32)
        view = -dd
        for a, ab, L2, r, col, I, sig, bdir in pre:
            mu = np.einsum('ijk,k->ij', view, bdir)
            phase = 0.62 + 0.55 * np.clip(mu, 0, 1) ** 2
            out += (sig * I * _prof(P, a, ab, L2, r) * phase)[..., None] \
                * col[None, None, :]
        return out

    return density, source


def _add_beams(hdr, cam, surf_depth, segments, far=16.0, steps=16):
    if not segments:
        return hdr
    dfn, sfn = _beams_fn(segments)
    L, T = _march(cam.pos, cam.rays(), surf_depth, dfn, sfn,
                  far=far, steps=steps)
    return hdr * T + L


def _beam_glow(hdr, cam, surf_depth, segments):
    """Analytic glow for thin volumetric beams: for every pixel,
    the distance from its ray to each beam segment gives a smooth
    gaussian falloff, occluded by the scene's surface depth.
    Crisp and continuous where the fixed-step march aliases thin
    beams into disconnected blobs. Fat volumes (domes, cones)
    still go through the march."""
    if not segments:
        return hdr
    org = cam.pos
    d = cam.rays()
    for sg in segments:
        a = np.asarray(sg["a"], np.float32)
        b = np.asarray(sg["b"], np.float32)
        ab = b - a
        L2 = max(float(ab @ ab), 1e-9)
        rvec = org - a
        f = float(ab @ rvec)
        c = d @ rvec
        bb = d @ ab
        denom = np.maximum(L2 - bb * bb, 1e-6)
        u = np.clip((f - bb * c) / denom, 0.0, 1.0)
        Q = a[None, None, :] + u[..., None] * ab[None, None, :]
        t = np.einsum('ijk,ijk->ij', Q - org[None, None, :], d)
        dist = np.linalg.norm(org[None, None, :] + t[..., None] * d - Q,
                              axis=-1)
        rad = sg.get("r", 0.06)
        w = np.exp(-((dist / rad) ** 2))
        ax = 0.30 + 0.70 * np.clip(np.sin(np.pi * u), 0, None) ** 0.5
        bdir = ab / math.sqrt(L2)
        ph = 0.62 + 0.55 * np.clip(d @ bdir, 0, None) ** 2
        vis = np.clip((surf_depth + 0.35 - t) / 0.7, 0, 1) * (t > 0)
        g = w * ax * ph * vis * sg.get("I", 2.0) * (0.55 + 1.3 * rad)
        hdr = hdr + g[..., None] \
            * np.asarray(sg["col"], np.float32)[None, None, :]
    return hdr


def _stamp_world(im, cam, P, world_size, rgb, alpha):
    """Glow sprite whose diameter is world_size world units at
    world point P (sized from the camera's own projection)."""
    p0 = cam.project(np.asarray(P, np.float32))
    if p0 is None:
        return
    p1 = cam.project(np.asarray(P, np.float32)
                     + cam.right * (world_size / 2.0))
    if p1 is None:
        return
    dx = abs(p1[0] - p0[0])
    if dx < 1:
        return
    spr = _glow_sprite(120, rgb)
    _stamp(im, (p0[0], p0[1]), spr, scale=(2.0 * dx) / spr.width,
           alpha=alpha)


def _vhash(ix, iz, seed=0.0):
    s = np.sin(ix * 127.1 + iz * 311.7 + seed * 74.7) * 43758.5453
    return s - np.floor(s)


def _vnoise(x, z, seed=0.0):
    xi = np.floor(x)
    zi = np.floor(z)
    xf = x - xi
    zf = z - zi
    u = xf * xf * (3 - 2 * xf)
    v = zf * zf * (3 - 2 * zf)
    a = _vhash(xi, zi, seed)
    b = _vhash(xi + 1, zi, seed)
    c = _vhash(xi, zi + 1, seed)
    dd = _vhash(xi + 1, zi + 1, seed)
    return a + (b - a) * u + (c - a) * v + (a - b - c + dd) * u * v


def _fbm(x, z, seed=0.0):
    return (0.55 * _vnoise(x * 1.4, z * 1.4, seed)
            + 0.30 * _vnoise(x * 3.6, z * 3.6, seed + 3.1)
            + 0.15 * _vnoise(x * 9.0, z * 9.0, seed + 7.7))


_DITHER = None


def _finish(hdr, exposure=1.12):
    """Tonemap in float, upscale in float, quantise once with a
    fixed dither pattern so smooth gradients never band."""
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


# ---- shared shading helpers ----

def _env_grad(d, top=(0.012, 0.016, 0.030), hor=(0.055, 0.060, 0.072),
              bot=(0.014, 0.014, 0.016)):
    """Dark studio gradient for a direction field d (...,3)."""
    y = d[..., 1]
    up = np.clip(y, 0, 1)[..., None]
    dn = np.clip(-y, 0, 1)[..., None]
    col = np.ones(d.shape, np.float32) * np.asarray(hor, np.float32)
    col = col * (1 - up) + np.asarray(top, np.float32) * up
    col = col * (1 - dn) + np.asarray(bot, np.float32) * dn
    return col


def _shade_orbs(org, d, orbs, key_dir=(-0.45, 0.62, 0.55)):
    """Emissive orbs with a soft key-side brightening. Returns
    (depth, HDR color or None). Orb dicts: c, r, col (HDR)."""
    if not orbs:
        return np.full((RH, RW), 1e9, np.float32), None
    depth, norm, idxm = _hit_spheres(org, d, orbs)
    K = _norm(np.asarray(key_dir, np.float32))
    col = np.zeros((RH, RW, 3), np.float32)
    for i, orb in enumerate(orbs):
        m = idxm == i
        if not m.any():
            continue
        ndl = np.clip(norm[m] @ K, 0, 1)
        ndv = np.clip(np.einsum('ij,ij->i', norm[m], -d[m]), 0, 1)
        c = np.asarray(orb["col"], np.float32)[None, :] \
            * ((0.62 + 0.55 * ndl) * (0.72 + 0.28 * ndv))[:, None]
        col[m] = c
    return depth, col


def _env(d, orbs):
    """Full environment along directions d: gradient + orbs."""
    col = _env_grad(d)
    depth, ocol = _shade_orbs(np.zeros(3, np.float32), d, orbs)
    if ocol is not None:
        m = depth < 1e8
        col = np.where(m[..., None], ocol, col)
    return col


_JIT = None


def _jitter():
    """Per-pixel static random unit vectors (fixed across frames)
    used to roughen reflected rays deterministically."""
    global _JIT
    if _JIT is None:
        rng = np.random.RandomState(4242)
        v = rng.randn(RH, RW, 3).astype(np.float32)
        v /= np.linalg.norm(v, axis=2, keepdims=True)
        _JIT = v
    return _JIT


def _reflect_dir(d, n, rough):
    """Reflect direction field d about unit normals n; rough in
    [0,1] perturbs with the static jitter field."""
    r = d - 2.0 * np.einsum('ijk,ijk->ij', d, n)[..., None] * n
    if rough > 0.001:
        r = r + _jitter() * (rough * 0.85)
        r /= np.linalg.norm(r, axis=2, keepdims=True)
    return r


def _glow_sprite(size, col, peak=255):
    """Radial glow sprite (RGBA) for photon heads and light pools."""
    y, x = np.mgrid[0:size, 0:size]
    r2 = ((x - size / 2) ** 2 + (y - size / 2) ** 2) / (size / 2) ** 2
    a = np.clip(1 - r2, 0, 1) ** 2
    arr = np.zeros((size, size, 4), np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = col
    arr[..., 3] = (a * peak).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def _stamp(im, xy, sprite, scale=1.0, alpha=1.0):
    if xy is None or alpha <= 0.01:
        return
    sp = sprite
    if scale != 1.0:
        ns = max(4, int(sprite.width * scale))
        sp = sprite.resize((ns, ns), Image.BICUBIC)
    if alpha < 0.999:
        sp = sp.copy()
        sp.putalpha(sp.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(sp, (int(xy[0] - sp.width / 2), int(xy[1] - sp.height / 2)))


def _line3d(im, cam, pts, col, width=3, alpha=1.0, glow=True):
    """Draw a 3D polyline (world points) projected to the frame,
    with a soft glow pass under the core line."""
    scr = []
    for p in pts:
        q = cam.project(p)
        if q is None:
            return
        scr.append((q[0], q[1]))
    if len(scr) < 2:
        return
    if glow:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).line(scr, fill=col + (int(70 * alpha),),
                                width=width + 7, joint="curve")
        im.alpha_composite(ov, (0, 0))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).line(scr, fill=col + (int(235 * alpha),),
                            width=width, joint="curve")
    im.alpha_composite(ov, (0, 0))


def _label_at(im, cam, P, text, font, fill, alpha, off=(0, 0), anchor="mm"):
    q = cam.project(P)
    if q is None:
        return
    x = min(max(q[0] + off[0], 100), W - 100)
    y = min(max(q[1] + off[1], 64), H - 60)
    text_a(im, (x, y), text, font, fill, alpha, anchor=anchor)


def _shade_orbs_field(orgf, d, orbs, key_dir=(-0.45, 0.62, 0.55)):
    """Like _shade_orbs but the ray origins vary per pixel (orgf
    is (RH,RW,3)) — used to trace true mirror images from the
    floor points that cast the reflected rays."""
    depth = np.full((RH, RW), 1e9, np.float32)
    norm = np.zeros((RH, RW, 3), np.float32)
    idxm = np.full((RH, RW), -1, np.int32)
    for i, sph in enumerate(orbs):
        c = np.asarray(sph["c"], np.float32); r = float(sph["r"])
        oc = orgf - c
        b = np.einsum('ijk,ijk->ij', d, oc)
        cc = np.sum(oc * oc, axis=2) - r * r
        disc = b * b - cc
        t = -b - np.sqrt(np.maximum(disc, 0))
        m = (disc > 0) & (t > 0.05) & (t < depth)
        if not m.any():
            continue
        depth = np.where(m, t, depth)
        p = orgf + d * t[..., None]
        n = (p - c[None, None, :]) / r
        norm = np.where(m[..., None], n, norm)
        idxm = np.where(m, i, idxm)
    K = _norm(np.asarray(key_dir, np.float32))
    col = np.zeros((RH, RW, 3), np.float32)
    P = orgf + d * depth[..., None]
    for i, orb in enumerate(orbs):
        m = idxm == i
        if not m.any():
            continue
        ndl = np.clip(norm[m] @ K, 0, 1)
        V = orgf[m] - P[m]
        V /= np.linalg.norm(V, axis=1, keepdims=True)
        ndv = np.clip(np.einsum('ij,ij->i', norm[m], V), 0, 1)
        col[m] = np.asarray(orb["col"], np.float32)[None, :] \
            * ((0.62 + 0.55 * ndl) * (0.72 + 0.28 * ndv))[:, None]
    return depth, col


# The mirror world: glowing orbs over a dark polished floor.
_ORBS = [
    {"c": (-3.4, 2.5, -5.2), "r": 0.80, "col": (2.40, 1.90, 1.18)},
    {"c": (3.6, 1.8, -6.0), "r": 0.60, "col": (0.72, 1.05, 1.70)},
    {"c": (1.2, 1.0, -3.4), "r": 0.32, "col": (1.50, 0.36, 0.24)},
    {"c": (-1.2, 3.4, -8.5), "r": 0.50, "col": (0.85, 0.95, 1.15)},
]
_UP = np.zeros((RH, RW, 3), np.float32); _UP[..., 1] = 1.0


def _mirror_world(cam, rough=0.0, refl_gain=0.85, beams=(), beam_far=16.0):
    """Polished floor with true reflected rays: the floor's image
    is traced from the floor points themselves, so the orbs'
    reflections sit exactly where the law puts them."""
    d = cam.rays(); org = cam.pos
    depth_o, col_o = _shade_orbs(org, d, _ORBS)
    depth_f = _hit_plane_y(org, d, 0.0)
    hdr = _env_grad(d)
    mf = depth_f < depth_o
    if mf.any():
        P = org[None, None, :] + d * depth_f[..., None]
        rdir = _reflect_dir(d, _UP, rough)
        refl = _env_grad(rdir)
        depth_r, col_r = _shade_orbs_field(P, rdir, _ORBS)
        mr = depth_r < 1e8
        refl = np.where(mr[..., None], col_r, refl)
        if rough > 0.001:  # spreading rays lose the picture's contrast
            refl = refl * (1.0 - 0.45 * rough) \
                + _env_grad(d) * (0.45 * rough)
        base = np.asarray((0.016, 0.019, 0.026), np.float32)[None, None, :]
        hdr = np.where(mf[..., None], base + refl * refl_gain, hdr)
    mo = depth_o < depth_f
    hdr = np.where(mo[..., None], col_o, hdr)
    surf = np.minimum(depth_o, depth_f)
    hdr = _beam_glow(hdr, cam, surf, list(beams))
    return _finish(hdr)


# ==================================================================
# BEAT 1 — The Bounce, and Its One Law
# ==================================================================
def _b1_open(t):
    A = anchors(1)
    cam = _cam_lerp(((0.0, 1.6, 5.6), (0, 0.95, -3.0), 50.0),
                    ((0.5, 1.25, 3.9), (0, 0.95, -3.0), 50.0),
                    t / max(A[2], 0.1))
    im = _mirror_world(cam, rough=0.0, refl_gain=0.85)
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease(t / 0.8))
    # Bounce paths: orb -> floor point -> the lens, with a pulse of
    # light travelling each path in turn ("begins with a bounce").
    paths = [(_ORBS[0], (-0.5, 0.0, -0.4), 0.7, 4.6),
             (_ORBS[1], (0.7, 0.0, -0.9), 5.4, 9.6),
             (_ORBS[2], (0.25, 0.0, -0.2), 10.2, 14.2)]
    gold = _glow_sprite(90, (255, 205, 110))
    for orb, q, t0, t1 in paths:
        if not (t0 - 0.4 <= t <= t1 + 0.4):
            continue
        env = ease((t - t0) / 0.4) * (1 - ease((t - (t1 - 0.8)) / 0.8))
        if env <= 0.01:
            continue
        c = np.asarray(orb["c"], np.float32)
        qv = np.asarray(q, np.float32)
        start = c + _norm(qv - c) * orb["r"]
        endp = cam.pos + cam.fwd * 0.7   # just before the lens
        pts = [start, qv, endp]
        _line3d(im, cam, pts, (255, 214, 130), width=3, alpha=0.52 * env)
        L1 = float(np.linalg.norm(qv - start))
        L2 = float(np.linalg.norm(endp - qv))
        u = clamp((t - t0) / (t1 - t0)) * (L1 + L2)
        if u <= L1:
            p = start + (qv - start) * (u / max(L1, 1e-6))
        else:
            p = qv + (endp - qv) * ((u - L1) / max(L2, 1e-6))
        _stamp(im, cam.project(p), gold, scale=0.9, alpha=0.85 * env)
        if abs(u - L1) < 0.35:  # the instant of the bounce
            _stamp(im, cam.project(qv), gold, scale=1.5,
                   alpha=0.7 * env * (1 - abs(u - L1) / 0.35))
    text_a(im, (110, 84), "Every photograph begins with a bounce",
           F(FB, 32), FG, hdr_gate(t))
    return im


_LAW_O = np.array([0.0, 0.0, -0.8], np.float32)
_LAW_S = math.sin(math.radians(30.0))
_LAW_C = math.cos(math.radians(30.0))
_LAW_SRC = _LAW_O + np.array([-_LAW_S, _LAW_C, 0.0], np.float32) * 4.4


def _b1_law(t):
    A = anchors(1)
    cam = _cam_lerp(((3.6, 1.35, 5.4), (-0.1, 1.55, -0.8), 50.0),
                    ((3.1, 1.2, 5.7), (-0.1, 1.5, -0.8), 50.0),
                    (t - A[2]) / max(A[5] - A[2], 0.1))
    orbs = [{"c": tuple(_LAW_SRC), "r": 0.34, "col": (3.0, 2.35, 1.55)}]
    d = cam.rays(); org = cam.pos
    depth_o, col_o = _shade_orbs(org, d, orbs)
    depth_f = _hit_plane_y(org, d, 0.0)
    hdr = _env_grad(d)
    mf = depth_f < depth_o
    if mf.any():
        P = org[None, None, :] + d * depth_f[..., None]
        rdir = _reflect_dir(d, _UP, 0.0)
        refl = _env_grad(rdir)
        depth_r, col_r = _shade_orbs_field(P, rdir, orbs)
        refl = np.where((depth_r < 1e8)[..., None], col_r, refl)
        base = np.asarray((0.016, 0.019, 0.026), np.float32)[None, None, :]
        pool = np.exp(-np.sum((P - _LAW_O[None, None, :]) ** 2, axis=2)
                      / 0.9)
        hdr = np.where(mf[..., None],
                       base + refl * 0.5 + pool[..., None]
                       * np.asarray((0.30, 0.235, 0.13),
                                    np.float32)[None, None, :] * 0.55, hdr)
    hdr = np.where((depth_o < depth_f)[..., None], col_o, hdr)
    surf = np.minimum(depth_o, depth_f)
    # ---- volumetric beams, grown on their spoken lines ----
    segs = []
    u_in = ease((t - A[2]) / 1.4)
    if u_in > 0.01:
        tip = _LAW_SRC + (_LAW_O - _LAW_SRC) * u_in
        segs.append({"a": tuple(_LAW_SRC), "b": tuple(tip), "r": 0.060,
                     "col": (1.0, 0.78, 0.42), "I": 2.6, "sig": 2.2})
    if t >= A[3]:
        u_out = ease((t - A[3]) / 1.2)
        if u_out > 0.01:
            tip = _LAW_O + np.array([_LAW_S, _LAW_C, 0.0], np.float32) \
                * (4.4 * u_out)
            segs.append({"a": tuple(_LAW_O), "b": tuple(tip), "r": 0.060,
                         "col": (0.50, 0.80, 1.0), "I": 2.4, "sig": 2.0})
    # S5: one more pulse runs the whole path — the law never breaks.
    pu = (t - (A[4] + 0.9)) / 1.1
    if 0.0 <= pu <= 1.0:
        if pu < 0.5:
            v = pu * 2
            a = _LAW_SRC + (_LAW_O - _LAW_SRC) * max(0.0, v - 0.16)
            b = _LAW_SRC + (_LAW_O - _LAW_SRC) * v
        else:
            v = (pu - 0.5) * 2
            rd = np.array([_LAW_S, _LAW_C, 0.0], np.float32)
            a = _LAW_O + rd * (4.4 * max(0.0, v - 0.16))
            b = _LAW_O + rd * (4.4 * v)
        segs.append({"a": tuple(a), "b": tuple(b), "r": 0.045,
                     "col": (1.0, 0.92, 0.70), "I": 3.4, "sig": 2.6})
    hdr = _beam_glow(hdr, cam, surf, segs)
    im = _finish(hdr)
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[2]) / 0.8))
    a_norm = ease((t - A[2]) / 0.6)
    # ---- the plane of incidence, on its spoken line ----
    w_all = word_start(1, 3, 15)   # "all three lines in one plane"
    if t >= w_all:
        u_pl = ease((t - w_all) / 1.0)
        corners = [_LAW_O + np.array([x, y, 0.0], np.float32)
                   for x, y in ((-2.5, 0.02), (2.5, 0.02), (2.5, 3.3),
                                (-2.5, 3.3))]
        scr = [cam.project(p) for p in corners]
        if all(s is not None for s in scr):
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(ov).polygon([(s[0], s[1]) for s in scr],
                                       fill=(190, 205, 255, int(22 * u_pl)))
            im.alpha_composite(ov, (0, 0))
            _line3d(im, cam, corners + [corners[0]], (190, 205, 255),
                    width=2, alpha=0.45 * u_pl)
    # ---- the normal, standing square (dashed, with its marker) ----
    top = _LAW_O + np.array([0.0, 2.35, 0.0], np.float32)
    for i in range(9):
        v0, v1 = i / 9.0, (i + 0.55) / 9.0
        _line3d(im, cam,
                [_LAW_O + (top - _LAW_O) * v0, _LAW_O + (top - _LAW_O) * v1],
                (205, 205, 210), width=3, alpha=a_norm, glow=False)
    _line3d(im, cam,
            [_LAW_O + np.array([0.3, 0.0, 0.0], np.float32),
             _LAW_O + np.array([0.3, 0.3, 0.0], np.float32),
             _LAW_O + np.array([0.0, 0.3, 0.0], np.float32)],
            (205, 205, 210), width=2, alpha=0.8 * a_norm, glow=False)
    _label_at(im, cam, top, "Normal", F(FR, 21), MUT, a_norm,
              off=(16, -4), anchor="lm")
    # ---- incident / reflected labels, from the geometry ----
    m_in = (_LAW_SRC + _LAW_O) / 2
    _label_at(im, cam, m_in, "Incident ray", F(FB, 26), GOLD,
              ease((t - A[2] - 0.4) / 0.6), off=(-140, -18), anchor="rm")
    if t >= A[3]:
        a_out = ease((t - A[3]) / 0.6)
        a_lab = ease((t - A[3] - 0.5) / 0.6)
        m_out = _LAW_O + np.array([_LAW_S, _LAW_C, 0.0], np.float32) * 2.2
        _label_at(im, cam, m_out, "Reflected ray", F(FB, 26), CYAN,
                  a_out, off=(140, -18), anchor="lm")
        for sgn in (-1.0, 1.0):
            arc = []
            for k in range(13):
                phi = math.radians(30.0) * k / 12.0
                arc.append(_LAW_O + 1.18 * np.array(
                    [sgn * math.sin(phi), math.cos(phi), 0.0], np.float32))
            _line3d(im, cam, arc, FG, width=3, alpha=a_lab, glow=False)
            lp = _LAW_O + 1.66 * np.array(
                [sgn * math.sin(math.radians(15.0)),
                 math.cos(math.radians(15.0)), 0.0], np.float32)
            _label_at(im, cam, lp, "30°", F(FB, 26), FG, a_lab,
                      anchor="mm")
    text_a(im, (110, 84), "The law of reflection", F(FB, 32), FG,
           ease((t - A[2]) / 0.6))
    if t >= A[4]:
        _paste_band(im, 0.7 * ease((t - A[4]) / 0.6))
        text_a(im, (W / 2, 640),
               "Arrive at thirty degrees, leave at thirty degrees",
               F(FB, 26), FG, ease((t - A[4]) / 0.6), anchor="mm")
    return im


def _b1_spec(t):
    A = anchors(1)
    cam = _cam_lerp(((0.4, 1.5, 4.6), (0, 0.9, -2.6), 50.0),
                    ((0.15, 1.25, 3.8), (0, 0.9, -2.6), 50.0),
                    (t - A[5]) / max(seg_dur(1) - A[5], 0.1))
    # Parallel rays strike the polished floor and leave in
    # formation — the picture survives the bounce. The fan is
    # spread along world X so the four reflected beams stay
    # distinct on screen instead of stacking into one wedge.
    d_in = _norm(np.array([0.62, -0.52, 0.18], np.float32))
    env = ease((t - A[6]) / 0.8) * (1 - ease((t - (A[7] + 3.5)) / 1.5))
    segs = []
    if env > 0.01:
        for k in (-1.5, -0.5, 0.5, 1.5):
            start = np.array([-4.6 + k * 0.55, 3.4, -0.2], np.float32)
            thit = -start[1] / d_in[1]
            hit = start + d_in * thit
            rdir = d_in - 2.0 * float(d_in[1]) * np.array([0, 1, 0], np.float32)
            segs.append({"a": tuple(start), "b": tuple(hit), "r": 0.045,
                         "col": (1.0, 0.85, 0.55), "I": 1.9 * env, "sig": 1.6})
            segs.append({"a": tuple(hit), "b": tuple(hit + rdir * 3.6),
                         "r": 0.045, "col": (0.75, 0.85, 1.0),
                         "I": 1.6 * env, "sig": 1.6})
    im = _mirror_world(cam, rough=0.0, refl_gain=0.85, beams=segs)
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[5]) / 0.8))
    if t < A[7]:
        text_a(im, (110, 84), "What changes is how tidy the bounce is",
               F(FB, 32), FG, ease((t - A[5]) / 0.6))
    w_spec = word_start(1, 7, 2)   # "specular"
    if t >= w_spec:
        _chip(im, dr, (830, 128, 1180, 216), "Specular reflection",
              "The tidy bounce — forms images", ease((t - w_spec) / 0.6))
    return im


def beat1(t):
    A = anchors(1)
    if t < A[2]:
        return _b1_open(t)
    if t < A[5]:
        return _b1_law(t)
    return _b1_spec(t)


# ==================================================================
# BEAT 2 — The Untidy Bounce That Shows Us Everything
# ==================================================================
def _lines_overlay(items):
    """One composited overlay for many line segments: items are
    (screen_pts, color, alpha, width). Drawn with RGBA blending so
    per-segment alphas accumulate correctly."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov, "RGBA")
    for pts, col, a, wdt in items:
        if a <= 0.01 or len(pts) < 2:
            continue
        dr.line(pts, fill=col + (int(255 * clamp(a)),), width=wdt,
                joint="curve")
    return ov


def _ground_nrm(P, relief=1.0):
    """Organic matte-surface normals: the gradient of a
    value-noise fbm heightfield, finite-differenced in world
    space — irregular relief with no directional weave."""
    x, z = P[..., 0], P[..., 2]
    e = 0.055
    gx = (0.35 * _fbm(x + e, z, 2.0) - 0.35 * _fbm(x - e, z, 2.0)) \
        / (2 * e) * relief
    gz = (0.35 * _fbm(x, z + e, 2.0) - 0.35 * _fbm(x, z - e, 2.0)) \
        / (2 * e) * relief
    n = np.stack([-gx, np.ones_like(x), -gz], axis=2)
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    return n


def _matte_ground(cam, albedo=(0.30, 0.25, 0.20),
                  key_dir=(-0.5, 0.8, 0.35), key_col=(1.05, 0.98, 0.86),
                  amb=(0.085, 0.09, 0.105), relief=1.0, mottle=0.30):
    """A rough matte plane, Lambert-shaded (view-independent —
    that is the point of it). Returns (hdr, depth, points)."""
    d = cam.rays(); org = cam.pos
    depth = _hit_plane_y(org, d, 0.0)
    hdr = _env_grad(d)
    m = depth < 1e8
    if m.any():
        P = org[None, None, :] + d * depth[..., None]
        N = _ground_nrm(P, relief)
        L = _norm(np.asarray(key_dir, np.float32))
        ndl = np.clip(np.einsum('ijk,k->ij', N, L), 0, 1)
        mot = 1.0 - mottle / 2 + mottle * _vnoise(
            P[..., 0] * 0.9 + 13.7, P[..., 2] * 0.9 + 7.3, 5.0)
        alb = np.asarray(albedo, np.float32)[None, None, :] * mot[..., None]
        shade = np.asarray(amb, np.float32)[None, None, :] \
            + np.asarray(key_col, np.float32)[None, None, :] * ndl[..., None]
        col = alb * shade
        fade = np.exp(-depth * 0.045)[..., None]
        col = col * fade + _env_grad(d) * (1 - fade)
        hdr = np.where(m[..., None], col, hdr)
    else:
        P = np.zeros((RH, RW, 3), np.float32)
    return hdr, depth, P


def _dome_fn(center, rad, col, I, sig):
    """Volumetric glow dome (density + source) around a point —
    the diffuse bloom where a beam meets a matte surface."""
    c = np.asarray(center, np.float32)

    def density(P):
        dist = np.sqrt(np.sum((P - c) ** 2, axis=2))
        return sig * np.exp(-((dist / rad) ** 2)) \
            * np.clip(P[..., 1] * 2.5, 0, 1)

    def source(P, dd, s):
        dist = np.sqrt(np.sum((P - c) ** 2, axis=2))
        prof = np.exp(-((dist / rad) ** 2)) * np.clip(P[..., 1] * 2.5, 0, 1)
        return (sig * I * prof)[..., None] \
            * np.asarray(col, np.float32)[None, None, :]

    return density, source


def _volume(hdr, cam, surf, pairs, far=16.0, steps=16):
    """March several (density, source) pairs in one pass."""
    if not pairs:
        return hdr

    def density(P):
        s = np.zeros(P.shape[:2], np.float32)
        for dfn, _ in pairs:
            s = s + dfn(P)
        return s

    def source(P, dd, sig):
        out = np.zeros(P.shape[:2] + (3,), np.float32)
        for dfn, sfn in pairs:
            out = out + sfn(P, dd, dfn(P))
        return out

    L, T = _march(cam.pos, cam.rays(), surf, density, source,
                  far=far, steps=steps)
    return hdr * T + L


def _b2_title(im, t):
    text_a(im, (110, 84), "Diffuse reflection — the untidy bounce",
           F(FB, 32), FG, hdr_gate(t))


_B2_HITS = [(np.array([-0.9, 0.0, -0.55], np.float32)),
            (np.array([0.15, 0.0, -0.15], np.float32)),
            (np.array([1.2, 0.0, 0.3], np.float32))]
_B2_DB = _norm(np.array([0.5, -0.78, 0.12], np.float32))


def _b2_rough(t):
    A = anchors(2)
    cam = _cam_lerp(((-0.4, 1.5, 4.6), (0.1, 0.25, -0.3), 50.0),
                    ((0.1, 0.95, 3.0), (0.1, 0.25, -0.3), 50.0),
                    t / max(A[2], 0.1))
    hdr, depth, _ = _matte_ground(cam, albedo=(0.34, 0.28, 0.22))
    segs = []
    for hp in _B2_HITS:
        start = hp - _B2_DB * 4.3
        segs.append({"a": tuple(start), "b": tuple(hp), "r": 0.07,
                     "col": (1.0, 0.93, 0.80), "I": 2.0, "sig": 1.9})
    pairs = []
    sink = ease((t - A[1]) / 2.5)
    for i, hp in enumerate(_B2_HITS):
        cc = hp + np.array([0.0, 0.30, 0.0], np.float32)
        inten = 0.85
        if i == 1:  # the central impact: its light sinks in, not off
            cc = hp + np.array([0.0, 0.30 - 0.26 * sink, 0.0], np.float32)
            inten = 0.85 + 0.35 * sink
        pairs.append(_dome_fn(tuple(cc), 0.8, (1.0, 0.90, 0.72),
                              inten, 0.5))
    hdr = _beam_glow(hdr, cam, depth, segs)
    hdr = _volume(hdr, cam, depth, pairs, far=13.0)
    im = _finish(hdr)
    _paste_top_band(im, ease(t / 0.8))
    if sink > 0.02:
        pool = _glow_sprite(150, (255, 190, 110))
        _stamp(im, cam.project(_B2_HITS[1] + np.array([0, 0.03, 0],
                                                      np.float32)),
               pool, scale=1.6, alpha=0.30 * sink)
    if t >= A[1]:
        mid = (_B2_HITS[0] - _B2_DB * 4.3 + _B2_HITS[0]) / 2
        _label_at(im, cam, mid, "Light arrives", F(FR, 21), GOLD,
                  ease((t - A[1]) / 0.6), off=(-14, -30), anchor="rm")
    _b2_title(im, t)
    return im


# ---- the wander: photons inside the material ----
_SLAB = {"x": (-3.1, 3.1), "y": (-1.6, 0.55), "z": (-1.1, 1.1)}


def _make_grains(seed, tint_base, tint_var=0.06, n=44):
    rng = random.Random(seed)
    grains = []
    for _ in range(n):
        grains.append({
            "c": (rng.uniform(-2.9, 2.9), rng.uniform(-1.45, 0.35),
                  rng.uniform(-0.95, 0.95)),
            "r": rng.uniform(0.13, 0.30),
            "tint": tuple(clamp(c + rng.uniform(-tint_var, tint_var))
                          for c in tint_base)})
    fibers = []
    for _ in range(6):
        ang = rng.uniform(0, math.pi)
        fibers.append({
            "p": (rng.uniform(-2.2, 2.2), rng.uniform(-1.3, 0.2),
                  rng.uniform(-0.8, 0.8)),
            "ax": tuple(_norm(np.array([math.cos(ang), rng.uniform(-0.25, 0.25),
                                        math.sin(ang)], np.float32))),
            "r": 0.05, "half": rng.uniform(0.6, 1.0),
            "tint": tuple(clamp(c + 0.10) for c in tint_base)})
    return grains, fibers


class _WanderSim:
    """Photons rattling among grains: every bounce is an exact
    specular reflection off the grain it strikes (the law holds
    at every microscopic facet). Deterministic per-photon seeds.
    Coloured photons may be absorbed at a bounce, per colour."""

    SPEED = 1.25

    def __init__(self, grains, spawns, t_end):
        self.cx = np.array([g["c"][0] for g in grains])
        self.cy = np.array([g["c"][1] for g in grains])
        self.cz = np.array([g["c"][2] for g in grains])
        self.cr = np.array([g["r"] for g in grains])
        self.photons = []
        for sp in spawns:
            self.photons.append(self._run(sp, t_end))

    def _run(self, sp, t_end):
        rng = random.Random(sp["seed"])
        pos = np.array(sp["pos"], np.float64)
        vel = _norm(np.array(sp["dir"], np.float64)) * self.SPEED
        dt = 1.0 / 60.0
        t = sp["t0"]
        samples = [(t, pos.copy())]
        event = None  # ("exit"|"dead", t, pos)
        steps = int((t_end - t) / dt)
        for k in range(steps):
            t += dt
            new = pos + vel * dt
            # grain collisions (nearest surface crossed)
            dx = new[0] - self.cx; dy = new[1] - self.cy; dz = new[2] - self.cz
            d2 = dx * dx + dy * dy + dz * dz
            inside = d2 < self.cr * self.cr
            if inside.any():
                i = int(np.argmin(np.where(inside, d2, 1e18)))
                n = np.array([dx[i], dy[i], dz[i]])
                n /= max(np.linalg.norm(n), 1e-9)
                pos = np.array([self.cx[i], self.cy[i], self.cz[i]]) \
                    + n * (self.cr[i] + 1e-3)
                vel = vel - 2.0 * float(vel @ n) * n
                ab = sp.get("absorb")
                if ab is not None and rng.random() < ab:
                    event = ("dead", t, pos.copy())
                    samples.append((t, pos.copy()))
                    break
                continue
            pos = new
            # slab boundaries: walls and floor reflect; the top lets out
            if pos[1] > _SLAB["y"][1] and event is None:
                event = ("exit", t, pos.copy())
                # keep flying straight, no more collisions
                for _ in range(int(0.9 / dt)):
                    t += dt
                    pos = pos + vel * dt
                    samples.append((t, pos.copy()))
                break
            if pos[0] < _SLAB["x"][0]: pos[0] = _SLAB["x"][0]; vel[0] = abs(vel[0])
            if pos[0] > _SLAB["x"][1]: pos[0] = _SLAB["x"][1]; vel[0] = -abs(vel[0])
            if pos[2] < _SLAB["z"][0]: pos[2] = _SLAB["z"][0]; vel[2] = abs(vel[2])
            if pos[2] > _SLAB["z"][1]: pos[2] = _SLAB["z"][1]; vel[2] = -abs(vel[2])
            if pos[1] < _SLAB["y"][0]: pos[1] = _SLAB["y"][0]; vel[1] = abs(vel[1])
            if k % 2 == 0:
                samples.append((t, pos.copy()))
        return {"sp": sp, "samples": samples, "event": event}

    def state(self, t):
        """(pos, trail, alpha, colkey, flashes) per live photon."""
        out = []
        for ph in self.photons:
            sp = ph["sp"]
            if t < sp["t0"]:
                continue
            sam = ph["samples"]
            if t > sam[-1][0]:
                continue
            pos = sam[-1][1]
            for s in sam:
                if s[0] <= t:
                    pos = s[1]
                else:
                    break
            trail = [s[1] for s in sam if t - 1.15 <= s[0] <= t]
            alpha = ease((t - sp["t0"]) / 0.15)
            ev = ph["event"]
            flash = None
            if ev is not None:
                age = t - ev[1]
                if ev[0] == "dead" and 0 <= age <= 0.55:
                    flash = (ev[2], 1 - age / 0.55)
                if ev[0] == "exit":
                    alpha *= clamp(1 - age / 0.9)
            out.append((pos, trail, alpha, sp["col"], flash))
        return out


def _hit_fibers(org, d, fibers):
    depth = np.full((RH, RW), 1e9, np.float32)
    norm = np.zeros((RH, RW, 3), np.float32)
    idxm = np.full((RH, RW), -1, np.int32)
    for i, f in enumerate(fibers):
        P0 = np.asarray(f["p"], np.float32)
        AX = np.asarray(f["ax"], np.float32)
        r = float(f["r"]); half = float(f["half"])
        oc = org - P0
        da = np.einsum('ijk,k->ij', d, AX)
        oa = float(oc @ AX)
        dp = d - da[..., None] * AX[None, None, :]
        op = oc - oa * AX
        Aq = np.sum(dp * dp, axis=2)
        Bq = 2.0 * np.einsum('ijk,k->ij', dp, op)
        Cq = float(op @ op) - r * r
        disc = Bq * Bq - 4.0 * Aq * Cq
        tt = (-Bq - np.sqrt(np.maximum(disc, 0))) / (2.0 * np.maximum(Aq, 1e-9))
        axial = oa + tt * da
        m = (disc > 0) & (tt > 0.05) & (np.abs(axial) <= half) & (tt < depth)
        if not m.any():
            continue
        depth = np.where(m, tt, depth)
        P = org[None, None, :] + d * tt[..., None]
        n = (P - (P0[None, None, :] + axial[..., None] * AX[None, None, :])) / r
        norm = np.where(m[..., None], n, norm)
        idxm = np.where(m, i, idxm)
    return depth, norm, idxm


_PHOTON_COL = {"w": (255, 240, 215), "r": (255, 90, 75),
               "g": (110, 230, 130), "b": (110, 160, 255)}
_PHOTON_HDR = {"w": (1.0, 0.94, 0.84), "r": (1.0, 0.35, 0.29),
               "g": (0.43, 0.90, 0.51), "b": (0.43, 0.63, 1.0)}


def _interior(t, grains, fibers, sim, beam_segs, cam, label=None):
    """The cutaway material interior: ray-traced grains and
    fibres, volumetric entry beams, simulated photons on top."""
    d = cam.rays(); org = cam.pos
    hdr = _env_grad(d, top=(0.012, 0.010, 0.010), hor=(0.038, 0.032, 0.026),
                    bot=(0.010, 0.008, 0.007))
    depth_g, norm_g, idx_g = _hit_spheres(org, d, grains)
    depth_f, norm_f, idx_f = _hit_fibers(org, d, fibers)
    L = _norm(np.array([-0.45, 0.62, 0.55], np.float32))
    for depth, norm, idx, objs, gain in (
            (depth_g, norm_g, idx_g, grains, 1.0),
            (depth_f, norm_f, idx_f, fibers, 1.15)):
        col = np.zeros((RH, RW, 3), np.float32)
        for i, ob in enumerate(objs):
            m = idx == i
            if not m.any():
                continue
            ndl = np.clip(norm[m] @ L, 0, 1)
            rim = np.power(1.0 - np.abs(np.einsum(
                'ij,ij->i', norm[m], -d[m])), 3.0)
            tint = np.asarray(ob["tint"], np.float32)
            col[m] = tint[None, :] * (0.16 + 0.95 * ndl)[:, None] * gain \
                + (rim * 0.10)[:, None] * tint[None, :]
        if objs is grains:
            hdr = np.where((depth_g < 1e8)[..., None], col, hdr)
        else:
            hdr = np.where((depth_f < depth_g)[..., None], col, hdr)
    surf = np.minimum(depth_g, depth_f)
    hdr = _beam_glow(hdr, cam, surf, beam_segs)
    im = _finish(hdr)
    # slab outline: the cut face and the top surface line
    x0, x1 = _SLAB["x"]; y0, y1 = _SLAB["y"]; zf = _SLAB["z"][1]
    rect = [(x0, y1, zf), (x1, y1, zf), (x1, y0, zf), (x0, y0, zf)]
    _line3d(im, cam, rect + [rect[0]], (168, 152, 130), width=2, alpha=0.55,
            glow=False)
    _line3d(im, cam, [(x0, y1, -zf), (x1, y1, -zf)], (168, 152, 130),
            width=2, alpha=0.3, glow=False)
    _line3d(im, cam, [(x0, y1, zf), (x0, y1, -zf)], (168, 152, 130),
            width=2, alpha=0.3, glow=False)
    _line3d(im, cam, [(x1, y1, zf), (x1, y1, -zf)], (168, 152, 130),
            width=2, alpha=0.3, glow=False)
    # photons: trails on one overlay, heads and flashes as sprites
    items_glow, items_core = [], []
    sprites = []
    for pos, trail, alpha, colkey, flash in sim.state(t):
        if alpha <= 0.01:
            continue
        col = _PHOTON_COL[colkey]
        scr = [cam.project(p) for p in trail]
        scr = [None if q is None else (q[0], q[1]) for q in scr]
        for i in range(len(scr) - 1):
            if scr[i] is None or scr[i + 1] is None:
                continue
            u = i / max(1, len(scr) - 2)
            a = alpha * (0.10 + 0.80 * u)
            items_glow.append(((scr[i], scr[i + 1]), col, a * 0.35, 9))
            items_core.append(((scr[i], scr[i + 1]), col, a, 3))
        sprites.append((cam.project(pos), colkey, alpha))
        if flash is not None:
            sprites.append((cam.project(flash[0]), colkey, 0.8 * flash[1]))
    im.alpha_composite(_lines_overlay(items_glow), (0, 0))
    im.alpha_composite(_lines_overlay(items_core), (0, 0))
    for xy, colkey, alpha in sprites:
        _stamp(im, xy, _glow_sprite(64, _PHOTON_COL[colkey]),
               scale=0.8, alpha=0.9 * alpha)
    if label is not None:
        text_a(im, label[0], label[1], F(FR, 21), MUT, label[2])
    return im


_WANDER_CACHE = {}


def _wander_sim():
    if "w" not in _WANDER_CACHE:
        A = anchors(2)
        grains, fibers = _make_grains(3107, (0.52, 0.45, 0.37))
        spawns = []
        base = _norm(np.array([0.62, -0.55, 0.08], np.float64))
        for k in range(4):
            rng = random.Random(500 + k)
            dv = base + np.array([rng.uniform(-0.1, 0.1),
                                  rng.uniform(-0.06, 0.06),
                                  rng.uniform(-0.12, 0.12)])
            spawns.append({"t0": A[2] + 0.4 + k * 3.3,
                           "pos": (-1.9, 0.55, 0.0), "dir": tuple(dv),
                           "col": "w", "seed": 500 + k})
        sim = _WanderSim(grains, spawns, seg_dur(2))
        _WANDER_CACHE["w"] = (grains, fibers, sim, spawns)
    return _WANDER_CACHE["w"]


def _b2_wander(t):
    A = anchors(2)
    grains, fibers, sim, spawns = _wander_sim()
    cam = _Cam((0.15 * math.sin(t * 0.11), 0.1, 5.6), (0, -0.45, 0), 50.0)
    segs = []
    for sp in spawns:
        dt0 = t - (sp["t0"] - 0.25)
        if 0 <= dt0 <= 2.2:
            inten = 2.2 * math.exp(-max(0.0, dt0) * 1.6) \
                * ease(dt0 / 0.25 if dt0 < 0.25 else 1.0)
            segs.append({"a": (-3.3, 2.3, 0.3), "b": tuple(sp["pos"]),
                         "r": 0.055, "col": (1.0, 0.93, 0.80),
                         "I": inten, "sig": 1.9})
    label = None
    q = cam.project(np.array([_SLAB["x"][0], _SLAB["y"][0], _SLAB["z"][1]],
                             np.float32))
    if q is not None:
        label = ((q[0] + 6, q[1] - 24), "Inside the material",
                 ease((t - A[2] - 0.3) / 0.6))
    im = _interior(t, grains, fibers, sim, segs, cam, label=label)
    _paste_top_band(im, ease(t / 0.8))
    _b2_title(im, t)
    if t >= A[3]:
        text_a(im, (W / 2, 640),
               "The law holds at every facet — the facets point every which way",
               F(FB, 26), FG, ease((t - A[3]) / 0.6), anchor="mm")
    return im


_FACETS = []
_frng = random.Random(9182)
for _ in range(7):
    _FACETS.append({
        "c": [(-1.5, -0.7), (-0.5, -1.15), (0.45, -0.55), (1.4, -1.0),
              (-1.05, 0.15), (0.15, 0.35), (1.05, 0.1)][_],
        "n": _norm(np.array([_frng.uniform(-0.55, 0.55), 1.0,
                             _frng.uniform(-0.55, 0.55)], np.float32)),
        "s": 0.62})


def _b2_facets(t):
    A = anchors(2)
    cam = _Cam((0.3, 2.3, 4.4), (0, 0.25, -0.6), 50.0)
    hdr, depth, _ = _matte_ground(cam, albedo=(0.20, 0.175, 0.15),
                                  amb=(0.05, 0.055, 0.065))
    im = _finish(hdr)
    _paste_top_band(im, ease(t / 0.8))
    d_in = _norm(np.array([0.52, -0.8, 0.3], np.float32))
    L = _norm(np.array([-0.5, 0.8, 0.35], np.float32))
    fills = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fills, "RGBA")
    items_glow, items_core = [], []
    for k, fc in enumerate(_FACETS):
        act = ease((t - (A[3] + 1.6 + k * 1.3)) / 0.5)
        if act <= 0.01:
            continue
        C = np.array([fc["c"][0], 0.02, fc["c"][1]], np.float32)
        N = fc["n"]
        u1 = _norm(np.cross(N, np.array([0, 0, 1], np.float32)))
        v1 = _norm(np.cross(N, u1))
        s = fc["s"] / 2
        corners = [C + u1 * a + v1 * b
                   for a, b in ((-s, -s), (s, -s), (s, s), (-s, s))]
        scr = [cam.project(p) for p in corners]
        if all(q is not None for q in scr):
            ndl = clamp(float(N @ L))
            base = (118, 128, 148)
            fill = tuple(int(c * (0.30 + 0.85 * ndl)) for c in base)
            fd.polygon([(q[0], q[1]) for q in scr],
                       fill=fill + (int(235 * act),))
            fd.line([(q[0], q[1]) for q in scr] + [(scr[0][0], scr[0][1])],
                    fill=(190, 200, 215, int(200 * act)), width=2)
        d_r = d_in - 2.0 * float(d_in @ N) * N
        rays = [(C - d_in * 1.35, C, GOLD), (C, C + d_r * 2.3, CYAN),
                (C, C + N * 0.55, (205, 205, 210))]
        for p0, p1, col in rays:
            q0, q1 = cam.project(p0), cam.project(p1)
            if q0 is None or q1 is None:
                continue
            items_glow.append((((q0[0], q0[1]), (q1[0], q1[1])), col,
                               0.30 * act, 9))
            items_core.append((((q0[0], q0[1]), (q1[0], q1[1])), col,
                               0.9 * act, 3))
    im.alpha_composite(fills, (0, 0))
    im.alpha_composite(_lines_overlay(items_glow), (0, 0))
    im.alpha_composite(_lines_overlay(items_core), (0, 0))
    _b2_title(im, t)
    text_a(im, (W / 2, 640),
           "The law holds at every facet — the facets point every which way",
           F(FB, 26), FG, ease((t - A[3]) / 0.6), anchor="mm")
    return im


def _cone_fn(a, dirv, length, r0, r1, col, I, sig):
    """Volumetric cone (density + source): light spreading out
    of a surface in a widening cone — a diffuse bounce leaving."""
    a = np.asarray(a, np.float32)
    dirv = _norm(np.asarray(dirv, np.float32))

    def prof(P):
        rel = P - a
        u = np.clip(np.einsum('ijk,k->ij', rel, dirv) / length, 0, 1)
        q = a + (u * length)[..., None] * dirv
        dist = np.sqrt(np.sum((P - q) ** 2, axis=2))
        rad = r0 + (r1 - r0) * u + 0.15
        p = np.clip(1 - (dist / rad) ** 2, 0, 1) \
            * (np.clip(np.sin(np.pi * np.clip(u, 0.02, 1)), 0, None) ** 0.25)
        p = np.where(u <= 0.0, 0.0, p)
        return p

    def density(P):
        return sig * prof(P)

    def source(P, dd, s):
        return (sig * I * prof(P))[..., None] \
            * np.asarray(col, np.float32)[None, None, :]

    return density, source


_BOOK = {"bmin": (-0.85, 0.0, -1.08), "bmax": (0.85, 0.56, 0.08)}
_BOOK_KEY = _norm(np.array([-0.55, 0.75, 0.45], np.float32))


def _book_scene(cam, pairs=(), beam_segs=(), book_shift=(0.0, 0.0)):
    """The red book on a dark table against a wall, Lambert-lit.
    Face albedos: red cover on top, page block on the camera side."""
    d = cam.rays(); org = cam.pos
    hdr = _env_grad(d)
    bmin = (_BOOK["bmin"][0] + book_shift[0], _BOOK["bmin"][1],
            _BOOK["bmin"][2] + book_shift[1])
    bmax = (_BOOK["bmax"][0] + book_shift[0], _BOOK["bmax"][1],
            _BOOK["bmax"][2] + book_shift[1])
    # wall
    depth_w = _hit_plane(org, d, (0, 0, -3.4), (0, 0, 1))
    Nw = np.zeros((RH, RW, 3), np.float32); Nw[..., 2] = 1.0
    # table (matte, faint relief)
    depth_t = _hit_plane_y(org, d, 0.0)
    # book
    depth_b, norm_b = _hit_box(org, d, bmin, bmax)
    L = _BOOK_KEY
    amb = np.asarray((0.105, 0.105, 0.115), np.float32)
    keyc = np.asarray((1.02, 0.96, 0.86), np.float32)
    best = np.full((RH, RW), 1e9, np.float32)
    # table first
    m = depth_t < best
    if m.any():
        P = org[None, None, :] + d * depth_t[..., None]
        N = _ground_nrm(P, 0.35)
        ndl = np.clip(np.einsum('ijk,k->ij', N, L), 0, 1)
        alb = np.asarray((0.165, 0.140, 0.115), np.float32)[None, None, :]
        col = alb * (amb[None, None, :] + keyc[None, None, :] * ndl[..., None])
        # contact shadow under the book
        cx = (bmin[0] + bmax[0]) / 2; cz = (bmin[2] + bmax[2]) / 2
        dx = np.maximum(np.abs(P[..., 0] - cx) - (bmax[0] - bmin[0]) / 2, 0)
        dz = np.maximum(np.abs(P[..., 2] - cz) - (bmax[2] - bmin[2]) / 2, 0)
        ao = 1.0 - 0.5 * np.exp(-((dx ** 2 + dz ** 2) / 0.18))
        col = col * ao[..., None]
        hdr = np.where(m[..., None], col, hdr)
        best = np.where(m, depth_t, best)
    # wall
    m = depth_w < best
    if m.any():
        ndl = float(np.clip(np.array([0, 0, 1], np.float32) @ L, 0, 1))
        alb = np.asarray((0.185, 0.165, 0.145), np.float32)
        col = alb * (amb + keyc * ndl)
        hdr = np.where(m[..., None],
                       np.ones((RH, RW, 3), np.float32) * col[None, None, :],
                       hdr)
        best = np.where(m, depth_w, best)
    # book
    m = depth_b < best
    if m.any():
        P = org[None, None, :] + d * depth_b[..., None]
        ndl = np.clip(np.einsum('ijk,k->ij', norm_b, L), 0, 1)
        alb = np.zeros((RH, RW, 3), np.float32)
        cover = np.asarray((0.40, 0.085, 0.070), np.float32)
        spine = np.asarray((0.28, 0.055, 0.045), np.float32)
        pages = np.asarray((0.70, 0.64, 0.50), np.float32)
        stripes = 0.92 + 0.08 * np.sin(P[..., 1] * 170.0)
        top = norm_b[..., 1] > 0.5
        front = norm_b[..., 2] > 0.5
        back = norm_b[..., 2] < -0.5
        sidep = np.abs(norm_b[..., 0]) > 0.5
        alb = np.where(top[..., None], cover[None, None, :], alb)
        alb = np.where(front[..., None],
                       (pages[None, None, :] * stripes[..., None]), alb)
        alb = np.where(back[..., None], spine[None, None, :], alb)
        alb = np.where(sidep[..., None],
                       (pages[None, None, :] * stripes[..., None]), alb)
        col = alb * (amb[None, None, :] + keyc[None, None, :] * ndl[..., None])
        hdr = np.where(m[..., None], col, hdr)
        best = np.where(m, depth_b, best)
    hdr = _beam_glow(hdr, cam, best, list(beam_segs))
    hdr = _volume(hdr, cam, best, list(pairs), far=13.0)
    return _finish(hdr), best


def _b2_book_reveal(t):
    A = anchors(2)
    cam = _cam_lerp(((2.6, 1.5, 3.6), (0, 0.3, -0.5), 50.0),
                    ((2.35, 1.35, 3.35), (0, 0.3, -0.5), 50.0),
                    (t - A[4]) / max(A[5] - A[4], 0.1))
    beam_u = ease((t - A[4] - 0.8) / 0.8)
    bsegs = []
    if beam_u > 0.01:
        bsegs = [{"a": (-3.2, 2.6, 0.6), "b": (-0.2, 0.56, -0.5), "r": 0.07,
                  "col": (1.0, 0.93, 0.80), "I": 2.0 * beam_u, "sig": 1.8}]
    im, _ = _book_scene(cam, (), beam_segs=bsegs)
    _paste_top_band(im, ease(t / 0.8))
    _b2_title(im, t)
    text_a(im, (640, 552), "A red book", F(FB, 26), FG,
           ease((t - A[4]) / 0.6), anchor="mm")
    if beam_u > 0.01:
        mid = np.array([-1.55, 1.48, -0.01], np.float32)
        _label_at(im, cam, mid, "Light in — all wavelengths", F(FR, 21),
                  FG, beam_u, off=(0, 36), anchor="mm")
    return im


def _colored_sim():
    if "c" not in _WANDER_CACHE:
        A = anchors(2)
        grains, fibers = _make_grains(7712, (0.46, 0.20, 0.17))
        absorb = {"r": 0.04, "g": 0.50, "b": 0.65}
        spawns = []
        cols1 = ["r", "g", "b", "r", "g"]
        cols2 = ["b", "r", "g", "r"]
        for vi, (vt, cols) in enumerate(((A[5] + 0.3, cols1),
                                         (A[5] + 5.3, cols2))):
            for j, ck in enumerate(cols):
                rng = random.Random(900 + vi * 40 + j)
                dv = np.array([0.62, -0.55, 0.08]) + np.array(
                    [rng.uniform(-0.1, 0.1), rng.uniform(-0.05, 0.05),
                     rng.uniform(-0.14, 0.14)])
                spawns.append({"t0": vt + j * 0.16,
                               "pos": (-2.05 + j * 0.14, 0.55,
                                       rng.uniform(-0.2, 0.2)),
                               "dir": tuple(dv), "col": ck,
                               "seed": 900 + vi * 40 + j,
                               "absorb": absorb[ck]})
        sim = _WanderSim(grains, spawns, seg_dur(2))
        _WANDER_CACHE["c"] = (grains, fibers, sim, spawns)
    return _WANDER_CACHE["c"]


def _b2_colored(t):
    A = anchors(2)
    grains, fibers, sim, spawns = _colored_sim()
    cam = _Cam((0.15 * math.sin(t * 0.11), 0.1, 5.6), (0, -0.45, 0), 50.0)
    segs = []
    for vt in (A[5] + 0.3, A[5] + 5.3):
        env = ease((t - vt) / 0.4) * (1 - ease((t - vt - 1.7) / 0.6))
        if env <= 0.01:
            continue
        for j, ck in enumerate(("r", "g", "b")):
            segs.append({"a": (-3.3 + j * 0.22, 2.3, 0.3 - j * 0.2),
                         "b": (-1.9 + j * 0.14, 0.55, 0.0), "r": 0.045,
                         "col": _PHOTON_HDR[ck], "I": 1.9 * env,
                         "sig": 1.8})
    im = _interior(t, grains, fibers, sim, segs, cam)
    _paste_top_band(im, ease(t / 0.8))
    _b2_title(im, t)
    _label_at(im, cam, np.array([1.9, 1.05, 0.0], np.float32),
              "Light out — the red share", F(FR, 21), FG,
              ease((t - A[5] - 3.4) / 0.6), off=(0, -12), anchor="mm")
    return im


def _b2_book_out(t):
    A = anchors(2)
    cam = _cam_lerp(((2.35, 1.35, 3.35), (0, 0.3, -0.5), 50.0),
                    ((2.2, 1.28, 3.2), (0, 0.3, -0.5), 50.0),
                    (t - A[6]) / max(A[8] - A[6], 0.1))
    cone_u = ease((t - A[6]) / 0.7)
    segs = [{"a": (-3.2, 2.6, 0.6), "b": (-0.2, 0.56, -0.5), "r": 0.07,
             "col": (1.0, 0.93, 0.80), "I": 2.2, "sig": 1.8}]
    pairs = []
    if cone_u > 0.01:
        pairs.append(_cone_fn((0.25, 0.56, -0.45), (0.55, 0.60, 0.35),
                              3.4, 0.10, 0.95, (1.0, 0.15, 0.09),
                              1.5 * cone_u, 0.85))
        pairs.append(_dome_fn((0.1, 0.62, -0.5), 0.7, (1.0, 0.2, 0.12),
                              0.5 * cone_u, 0.4))
    im, _ = _book_scene(cam, pairs, beam_segs=segs)
    _paste_top_band(im, ease(t / 0.8))
    _b2_title(im, t)
    if t >= A[6]:
        _paste_band(im, 0.8 * ease((t - A[6]) / 0.7))
        text_a(im, (W / 2, 640), "The missing share decides the object's color",
               F(FB, 32), GOLD, ease((t - A[6]) / 0.7), anchor="mm")
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 586,
                  "A red book sends back the red part — and keeps the rest",
                  ease((t - A[7]) / 0.6))
        # re-draw the gold line over the second band pass so the
        # two stacked lines stay crisp and clear of each other
        text_a(im, (W / 2, 640), "The missing share decides the object's color",
               F(FB, 32), GOLD, ease((t - A[6]) / 0.7), anchor="mm")
    return im


def _b2_lambert_a(t):
    """Matte patch vs polished strip under an orbiting camera:
    the matte brightness holds; the strip's reflection swings."""
    A = anchors(2)
    C = np.array([0.0, 0.0, -0.8], np.float32)
    th = -0.55 + 1.1 * ease((t - A[8]) / max(76.5 - A[8], 0.1))
    pos = C + np.array([math.sin(th) * 4.6, 2.0, math.cos(th) * 4.6],
                       np.float32)
    cam = _Cam(tuple(pos), tuple(C + np.array([0, 0.1, 0], np.float32)), 50.0)
    hdr, depth, P = _matte_ground(cam, albedo=(0.32, 0.27, 0.215),
                                  relief=0.8)
    orbs = [{"c": (-3.5, 3.2, -2.0), "r": 0.8, "col": (2.2, 1.75, 1.05)},
            {"c": (3.2, 2.2, -3.4), "r": 0.55, "col": (0.6, 0.9, 1.6)}]
    strip = (np.abs(P[..., 0]) < 0.45) & (P[..., 2] > -2.8) \
        & (P[..., 2] < 0.8) & (depth < 1e8)
    if strip.any():
        rdir = _reflect_dir(cam.rays(), _UP, 0.0)
        refl = _env_grad(rdir)
        depth_r, col_r = _shade_orbs_field(P, rdir, orbs)
        refl = np.where((depth_r < 1e8)[..., None], col_r, refl)
        base = np.asarray((0.030, 0.033, 0.040), np.float32)[None, None, :]
        hdr = np.where(strip[..., None], base + refl * 1.15, hdr)
    im = _finish(hdr)
    # a fine edge marks the polished plate in the matte ground
    edge = [(-0.45, 0.02, -2.8), (0.45, 0.02, -2.8), (0.45, 0.02, 0.8),
            (-0.45, 0.02, 0.8)]
    _line3d(im, cam, edge + [edge[0]], (200, 205, 215), width=2,
            alpha=0.38, glow=False)
    _paste_top_band(im, ease(t / 0.8))
    # the even fan: equal rays over the hemisphere from one point
    Q = np.array([-1.35, 0.02, -0.8], np.float32)
    fan = [(8, 0.0), (20, -0.5), (20, 0.45), (32, -0.9), (32, 0.05),
           (32, 0.95), (44, -0.55), (44, 0.5), (56, -1.05), (56, 0.0),
           (56, 1.05), (68, -0.35), (80, 0.3)]
    items_glow, items_core = [], []
    glow = _glow_sprite(70, (255, 235, 200))
    for k, (pol, az) in enumerate(fan):
        a = ease((t - (66.9 + k * 0.26)) / 0.4)
        if a <= 0.01:
            continue
        pr = math.radians(pol)
        dv = np.array([math.sin(pr) * math.sin(az), math.cos(pr),
                       math.sin(pr) * math.cos(az)], np.float32)
        e = Q + dv * 1.35
        q0, q1 = cam.project(Q), cam.project(e)
        if q0 is None or q1 is None:
            continue
        items_glow.append((((q0[0], q0[1]), (q1[0], q1[1])),
                           (255, 235, 200), 0.30 * a, 9))
        items_core.append((((q0[0], q0[1]), (q1[0], q1[1])),
                           (255, 235, 200), 0.9 * a, 3))
        _stamp(im, q1, glow, scale=0.32, alpha=0.7 * a)
    im.alpha_composite(_lines_overlay(items_glow), (0, 0))
    im.alpha_composite(_lines_overlay(items_core), (0, 0))
    _stamp(im, cam.project(Q), glow, scale=0.5, alpha=0.5)
    _b2_title(im, t)
    return im


def _b2_still_life(t):
    A = anchors(2)
    cam = _cam_lerp(((2.2, 1.35, 3.4), (0.1, 0.45, -0.9), 50.0),
                    ((1.95, 1.2, 3.15), (0.1, 0.45, -0.9), 50.0),
                    (t - 76.5) / max(seg_dur(2) - 76.5, 0.1))
    d = cam.rays(); org = cam.pos
    hdr = _env_grad(d)
    L = _BOOK_KEY
    amb = np.asarray((0.115, 0.115, 0.12), np.float32)
    keyc = np.asarray((1.02, 0.96, 0.86), np.float32)
    best = np.full((RH, RW), 1e9, np.float32)

    def shade(norm, alb):
        ndl = np.clip(np.einsum('ijk,k->ij', norm, L), 0, 1)
        return alb * (amb[None, None, :] + keyc[None, None, :] * ndl[..., None])

    depth_t = _hit_plane_y(org, d, 0.0)
    m = depth_t < best
    if m.any():
        P = org[None, None, :] + d * depth_t[..., None]
        N = _ground_nrm(P, 0.3)
        col = shade(N, np.asarray((0.175, 0.150, 0.120),
                                  np.float32)[None, None, :])
        ao = np.ones((RH, RW), np.float32)
        for (bx, bz, br) in ((-0.95, -0.95, 0.85), (0.8, -0.75, 0.55),
                             (1.35, -2.35, 0.35)):
            dd = np.sqrt((P[..., 0] - bx) ** 2 + (P[..., 2] - bz) ** 2)
            ao *= 1.0 - 0.42 * np.exp(-((dd / (br * 1.6)) ** 2))
        col = col * ao[..., None]
        hdr = np.where(m[..., None], col, hdr)
        best = np.where(m, depth_t, best)
    depth_w = _hit_plane(org, d, (0, 0, -3.6), (0, 0, 1))
    m = depth_w < best
    if m.any():
        Nw = np.zeros((RH, RW, 3), np.float32); Nw[..., 2] = 1.0
        col = shade(Nw, np.asarray((0.195, 0.175, 0.155),
                                   np.float32)[None, None, :])
        hdr = np.where(m[..., None], col, hdr)
        best = np.where(m, depth_w, best)
    depth_b, norm_b = _hit_box(org, d, (-1.7, 0.0, -1.48), (-0.2, 0.5, -0.43))
    m = depth_b < best
    if m.any():
        P = org[None, None, :] + d * depth_b[..., None]
        alb = np.zeros((RH, RW, 3), np.float32)
        cover = np.asarray((0.40, 0.085, 0.070), np.float32)
        pages = np.asarray((0.70, 0.64, 0.50), np.float32)
        stripes = 0.92 + 0.08 * np.sin(P[..., 1] * 170.0)
        alb = np.where((norm_b[..., 1] > 0.5)[..., None],
                       cover[None, None, :], alb)
        alb = np.where((norm_b[..., 2] > 0.5)[..., None],
                       (pages[None, None, :] * stripes[..., None]), alb)
        alb = np.where((np.abs(norm_b[..., 0]) > 0.5)[..., None],
                       (pages[None, None, :] * stripes[..., None]), alb)
        hdr = np.where(m[..., None], shade(norm_b, alb), hdr)
        best = np.where(m, depth_b, best)
    sph = [{"c": (0.8, 0.52, -0.75), "r": 0.52}]
    depth_s, norm_s, idx_s = _hit_spheres(org, d, sph)
    m = (depth_s < best) & (idx_s == 0)
    if m.any():
        col = shade(norm_s, np.asarray((0.72, 0.71, 0.69),
                                       np.float32)[None, None, :])
        hdr = np.where(m[..., None], col, hdr)
        best = np.where(m, depth_s, best)
    depth_c, norm_c = _hit_cyl_y(org, d, 1.35, -2.35, 0.30, 0.0, 1.5)
    m = depth_c < best
    if m.any():
        col = shade(norm_c, np.asarray((0.52, 0.53, 0.55),
                                       np.float32)[None, None, :])
        hdr = np.where(m[..., None], col, hdr)
        best = np.where(m, depth_c, best)
    im = _finish(hdr)
    _paste_top_band(im, ease(t / 0.8))
    _b2_title(im, t)
    return im


def _b2_lambert(t):
    A = anchors(2)
    if t < 76.3:
        im = _b2_lambert_a(t)
    elif t < 77.3:
        u = ease((t - 76.3) / 1.0)
        im = Image.blend(_b2_lambert_a(t).convert("RGB"),
                         _b2_still_life(t).convert("RGB"), u).convert("RGBA")
    else:
        im = _b2_still_life(t)
    dr = ImageDraw.Draw(im)
    w_lamb = word_start(2, 8, 17)   # "Lambert"
    if t >= w_lamb:
        _chip(im, dr, (856, 96, 1196, 184), "Lambertian",
              "The matte ideal — even in all directions",
              ease((t - w_lamb) / 0.6))
    return im


def beat2(t):
    A = anchors(2)
    if t < A[2]:
        return _b2_rough(t)
    if t < A[3] + 1.0:
        return _b2_wander(t)
    if t < A[4]:
        return _b2_facets(t)
    if t < A[5]:
        return _b2_book_reveal(t)
    if t < A[6]:
        return _b2_colored(t)
    if t < A[8]:
        return _b2_book_out(t)
    return _b2_lambert(t)


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    print("CLIPS DONE")
