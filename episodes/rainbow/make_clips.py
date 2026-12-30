"""Shared clip-render helpers (cloned from the Reflection episode's
make_clips.py pattern, Dec 20, 2026): full-segment-length animated
clips at 30 fps, timed from the ASR sentence anchors in timings.json.
PIL + numpy + stdlib only."""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (12, 12, 16); FG = (240, 240, 235); MUT = (172, 172, 168)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255); VIOLET = (178, 132, 255)
ORANGE = (255, 150, 60)
def _font(name):
    """Bundled copy first (identical bytes on the VM and the
    Mac, so text renders the same on both), then the system
    DejaVu location."""
    for cand in (os.path.join(HERE, "fonts", name),
                 f"/usr/share/fonts/truetype/dejavu/{name}"):
        if os.path.exists(cand):
            return cand
    return f"/usr/share/fonts/truetype/dejavu/{name}"


FR = _font("DejaVuSans.ttf")
FB = _font("DejaVuSans-Bold.ttf")
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92
TAIL_PAD = {1: 0.5, 2: 0.5, 3: 0.5}
_SEG = {}
def seg_dur(idx):
    if idx not in _SEG:
        p = os.path.join(HERE, "audio-umbrella", f"beat{idx}.mp3")
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                              "format=duration", "-of", "json", p],
                             capture_output=True, text=True)
        _SEG[idx] = float(json.loads(out.stdout)["format"]["duration"]) / ATEMPO + TAIL_PAD.get(idx, 0.0)
    return _SEG[idx]
_ANCH = {}
def anchors(idx):
    if idx not in _ANCH:
        tj = json.load(open(os.path.join(HERE, "timings.json")))
        _ANCH[idx] = [s["start"] for s in tj["beats"][idx - 1]["sentences"]]
    return _ANCH[idx]
def frac(idx, t, s0, s1=None):
    """Progress 0..1 of time t between sentence anchors s0..s1 (1-based
    sentence numbers; s1 defaults to the next sentence / beat end)."""
    a = anchors(idx)
    start = a[s0 - 1]
    if s1 is not None:
        end = a[s1 - 1]
    elif s0 < len(a):
        end = a[s0]
    else:
        end = seg_dur(idx)
    return clamp((t - start) / max(0.01, end - start))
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
def tw(font, text): return _scratch.textlength(text, font=font)
def text_a(im, xy, text, font, fill, alpha=1.0, anchor=None):
    if alpha <= 0: return
    if alpha >= 0.999 and anchor is None:
        ImageDraw.Draw(im).text(xy, text, font=font, fill=fill); return
    bb = _scratch.textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0] + 4, bb[3] - bb[1] + 4
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-bb[0] + 2, -bb[1] + 2), text, font=font, fill=fill + (255,))
    tmp.putalpha(tmp.split()[3].point(lambda v: int(v * alpha)))
    x, y = xy
    if anchor == "mm": x, y = x - w / 2 + 2, y - h / 2 + 2
    elif anchor == "rm": x, y = x - w + 2, y - h / 2 + 2
    elif anchor == "lm": x, y = x + 2, y - h / 2 + 2
    im.alpha_composite(tmp, (int(x) - 2, int(y) - 2))
def band(im, y, s, alpha, size=27):
    sz = size
    while sz > 17 and tw(F(FB, sz), s) > 1170: sz -= 1
    text_a(im, (W / 2, y), s, F(FB, sz), FG, alpha, anchor="mm")
def chip(im, x, y, s, alpha, fill=GOLD, size=24):
    if alpha <= 0: return
    f = F(FB, size); w = tw(f, s)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    dr.rounded_rectangle([x, y, x + w + 36, y + 46], 12, fill=(14, 14, 20, int(200 * alpha)), outline=EDGE + (int(255 * alpha),), width=2)
    ov.putalpha(ov.split()[3].point(lambda v: int(v * 1.0)))
    im.alpha_composite(ov)
    text_a(im, (x + 18, y + 23), s, f, fill, alpha, anchor="lm")
def seq_out(u):
    """M2 chip-succession fix (text-fix 2026-12-27): when two labels
    share the SAME chip box in succession, the outgoing label must be
    fully gone before the incoming one appears — no frame with both
    at partial alpha in the same box. Outgoing: fades out over the
    first 30% of the successor sentence's progress u."""
    return 1 - ease(u / 0.30)


def seq_in(u):
    """Incoming half of the sequential chip swap: stays at 0 until
    u = 0.40 (outgoing already fully out at u = 0.30), then fades in
    over u 0.40..0.70."""
    return ease((u - 0.40) / 0.30)


def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)
def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da), p1[1] + head * math.sin(ang + da))], fill=fill, width=width)
def gradient_bg(top, bottom):
    arr = np.zeros((H, W, 4), dtype=np.uint8)
    for i in range(4):
        arr[:, :, i] = np.linspace(top[i], bottom[i], H, dtype=np.float32).astype(np.uint8)[:, None]
    return Image.fromarray(arr, "RGBA")
def spec_color(u):
    """u 0..1 violet->red spectrum colour."""
    stops = [(0.0, (148, 0, 211)), (0.2, (75, 0, 255)), (0.35, (0, 120, 255)),
             (0.5, (0, 200, 120)), (0.65, (255, 235, 0)), (0.82, (255, 127, 0)), (1.0, (255, 0, 0))]
    for (u0, c0), (u1, c1) in zip(stops, stops[1:]):
        if u <= u1:
            return mix(c0, c1, (u - u0) / max(1e-6, u1 - u0))
    return stops[-1][1]

# ------------------------------------------------------------------
# What is a Rainbow? (Ep42) — REWORK Dec 26, 2026 (owner direction:
# "impressive 3D rendering"). The droplet sequences are a genuine
# per-pixel 3D ray trace of a water sphere (Snell refraction with
# dispersion, one or two internal reflections, Fresnel front
# reflection, environment sampling), with the light paths inside
# computed by the same vector Snell trace in the sphere's symmetry
# plane. The sky bows are rendered per-pixel from the geometry:
# every pixel's angle from the antisolar axis is computed, and the
# color profile uses the rainbow angles derived from the droplet
# trace itself (primary 42.3 deg red -> 41.4 deg blue at 470 nm;
# secondary 50.5 deg red -> 52.2 deg blue, reversed; the band
# between them is Alexander's). Photographic plates (generated)
# carry the landscape; the bows live in the rain.
# ------------------------------------------------------------------
from PIL import ImageFilter
import random
random.seed(42)

# ---------------- photographic plates ----------------
_PL = {}
def plate(name):
    if name not in _PL:
        _PL[name] = Image.open(os.path.join(
            HERE, "plates", name + ".webp")).convert("RGB").resize(
            (W, H), Image.LANCZOS)
    return _PL[name]

def plate_f(name):
    return np.asarray(plate(name), dtype=np.float32) / 255.0

def push(im, u, z1=1.07, cx=0.5, cy=0.46):
    """Slow push-in: crop toward (cx, cy) by factor up to z1."""
    if u <= 0:
        return im
    z = 1 + (z1 - 1) * ease(u)
    w2, h2 = int(W / z), int(H / z)
    x0 = int(min(max(cx * W - w2 / 2, 0), W - w2))
    y0 = int(min(max(cy * H - h2 / 2, 0), H - h2))
    return im.crop((x0, y0, x0 + w2, y0 + h2)).resize((W, H), Image.LANCZOS)

def to_im(arr):
    return Image.fromarray(
        (np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")

def add_light(im, light):
    arr = np.asarray(im.convert("RGB"), dtype=np.float32) / 255.0
    arr = np.clip(arr + light, 0, 1)
    return to_im(arr)

# ---------------- droplet optics (vector Snell) ----------------
def n_water(wl):
    """Refractive index of water, Cauchy fit (wl in nm):
    1.343 at 400 nm, 1.333 at 589 nm, 1.331 at 700 nm."""
    l = wl / 1000.0
    return 1.324 + 0.00311 / (l * l)

def _refr(d, n, eta):
    cosi = -float(d @ n)
    k = 1 - eta * eta * (1 - cosi * cosi)
    if k < 0:
        return None
    return eta * d + (eta * cosi - math.sqrt(k)) * n

def _refl(d, n):
    return d - 2 * float(d @ n) * n

POSTL = {1: 1.55, 2: 1.30}   # fan length past the drop, in radii
SUN2D = np.array([1.0, 0.30])
SUN2D = SUN2D / np.linalg.norm(SUN2D)   # sun rays travel right, slightly down

def trace_drop(h, wl, bounces=1):
    """Full path of one ray through the unit drop, in the symmetry
    plane (screen coords, y down). h = impact parameter (fraction of
    R, + toward the top of the drop). Returns (vertices, exit_dir,
    leak_dir): vertices are unit-drop coords from entry to the final
    inner point; leak_dir is the ray leaving the first back point."""
    n = n_water(wl)
    perp = np.array([SUN2D[1], -SUN2D[0]])
    E = perp * h - SUN2D * math.sqrt(max(0.0, 1 - h * h))
    d = _refr(SUN2D, E, 1.0 / n)
    pts = [E]
    leak = None
    P, dd = E, d
    for b in range(bounces):
        t = -2 * float(P @ dd)
        P = P + dd * t
        pts.append(P.copy())
        if b == 0:
            leak = _refr(dd, -P, n)
        dd = _refl(dd, -P)
    t = -2 * float(P @ dd)
    P2 = P + dd * t
    out = _refr(dd, -P2, n)
    pts.append(P2)
    return pts, out, leak

def _rainbow_angle(wl, bounces):
    hs = np.linspace(0.05, 0.98, 400)
    angs = []
    for h in hs:
        _, out, _ = trace_drop(float(h), wl, bounces)
        if out is None:
            angs.append(np.nan)
        else:
            angs.append(math.degrees(
                math.acos(np.clip(out @ (-SUN2D), -1, 1))))
    angs = np.array(angs)
    i = int(np.nanargmax(angs)) if bounces == 1 else int(np.nanargmin(angs))
    return float(angs[i]), float(hs[i])

RAIN_ANG = {}   # (bounces, wl) -> rainbow angle in degrees
CHIEF_H = {}    # bounces -> impact parameter of the rainbow ray
for _b in (1, 2):
    for _wl in (650, 530, 470):
        RAIN_ANG[(_b, _wl)], CHIEF_H[_b] = _rainbow_angle(_wl, _b)

# ---------------- environment for the droplet ----------------
_SUND = np.array([-0.38, 0.30, 0.87])
_SUND = _SUND / np.linalg.norm(_SUND)

def env_rgb(dx, dy, dz):
    """Environment light in direction (dx, dy, dz) (z toward the
    camera): warm horizon, blue zenith, a dark tree line and ground
    below, one sun. Transitions are smooth — no hard bands."""
    up = np.clip(dy, -1, 1)
    sky = np.zeros(dx.shape + (3,), np.float32)
    t = np.clip(up * 1.6 + 0.25, 0, 1)[..., None]
    horizon = np.array([0.99, 0.82, 0.58], np.float32)
    zenith = np.array([0.30, 0.46, 0.72], np.float32)
    ground = np.array([0.13, 0.11, 0.09], np.float32)
    base = horizon * (1 - t) + zenith * t
    g = np.clip((-up - 0.02) * 3.2, 0, 1)[..., None]     # below horizon
    sky[:] = base * (1 - g) + ground * g
    tree = np.exp(-((up + 0.055) / 0.10) ** 2)[..., None]  # tree line
    sky[:] = sky * (1 - 0.30 * tree) + np.array(
        [0.05, 0.07, 0.045], np.float32) * tree
    cl1 = np.exp(-(((dx + 0.35) / 0.55) ** 2 + ((dy - 0.42) / 0.20) ** 2))
    cl2 = np.exp(-(((dx - 0.45) / 0.65) ** 2 + ((dy - 0.55) / 0.24) ** 2))
    sky[:] = sky * (1 - 0.22 * cl1[..., None] - 0.16 * cl2[..., None])
    ca = np.clip(dx * _SUND[0] + dy * _SUND[1] + dz * _SUND[2], 0, 1)
    sun = (1.9 * ca ** 260 + 0.5 * ca ** 10 + 0.12 * ca ** 2.5)
    sky += sun[..., None] * np.array([1.0, 0.90, 0.74], np.float32)
    return sky

def env_soft(dx, dy, dz):
    """The environment as a pre-rendered, blurred lat/lon image,
    bilinearly sampled — the droplet's refracted view comes out
    soft and photographic, never banded."""
    arr = _env_array()
    eh, ew = arr.shape[:2]
    lon = np.arctan2(dx, -dz)
    lat = np.arcsin(np.clip(dy, -1, 1))
    fx = ((lon / (2 * np.pi) + 0.5) * ew) % ew
    fy = np.clip((0.5 - lat / np.pi) * eh, 0, eh - 1.001)
    x0 = np.floor(fx).astype(int)
    y0 = np.floor(fy).astype(int)
    x1 = (x0 + 1) % ew
    y1 = np.minimum(y0 + 1, eh - 1)
    wx = (fx - x0)[..., None]
    wy = (fy - y0)[..., None]
    top = arr[y0, x0] * (1 - wx) + arr[y0, x1] * wx
    bot = arr[y1, x0] * (1 - wx) + arr[y1, x1] * wx
    return top * (1 - wy) + bot * wy

_ENVARR = None
def _env_array():
    global _ENVARR
    if _ENVARR is None:
        ew, eh = 720, 360
        lon = np.linspace(-np.pi, np.pi, ew, endpoint=False)
        lat = np.linspace(np.pi / 2, -np.pi / 2, eh)
        LON, LAT = np.meshgrid(lon, lat)
        dx = (np.cos(LAT) * np.sin(LON)).astype(np.float32)
        dy = np.sin(LAT).astype(np.float32)
        dz = (-np.cos(LAT) * np.cos(LON)).astype(np.float32)
        arr = env_rgb(dx, dy, dz)
        im = Image.fromarray(
            (np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").filter(
            ImageFilter.GaussianBlur(5))
        _ENVARR = np.asarray(im, dtype=np.float32) / 255.0
    return _ENVARR

# ---------------- the 3D droplet render ----------------
_DROP = {}
def drop_render(cx, cy, R):
    """Per-pixel ray trace of the water sphere: camera ray refracts
    in (per-channel index), reflects once off the back inner
    surface, refracts out into the environment; plus the Fresnel
    front-surface reflection. Returns an RGBA image sized to the
    drop's bounding box and its (x0, y0) origin."""
    key = (cx, cy, R)
    if key in _DROP:
        return _DROP[key]
    x0, y0 = int(cx - R - 3), int(cy - R - 3)
    x1, y1 = int(cx + R + 4), int(cy + R + 4)
    xs, ys = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1))
    u = (xs - cx) / R
    v = (cy - ys) / R
    r2 = u * u + v * v
    inside = r2 < 1.0
    z = np.sqrt(np.clip(1 - r2, 0, None))
    Ix, Iy = u * 0.22, v * 0.22
    Iz = -np.ones_like(u)
    il = np.sqrt(Ix * Ix + Iy * Iy + Iz * Iz)
    Ix, Iy, Iz = Ix / il, Iy / il, Iz / il
    img = np.zeros(u.shape + (4,), np.float32)
    for ci, wl in enumerate((650, 530, 470)):
        n = n_water(wl)
        eta = 1.0 / n
        cosi = -(Ix * u + Iy * v + Iz * z)
        k = 1 - eta * eta * (1 - cosi * cosi)
        sq = np.sqrt(np.clip(k, 0, None))
        f1 = eta * cosi - sq
        Tx, Ty, Tz = eta * Ix + f1 * u, eta * Iy + f1 * v, eta * Iz + f1 * z
        t2 = -2 * (u * Tx + v * Ty + z * Tz)
        Bx, By, Bz = u + Tx * t2, v + Ty * t2, z + Tz * t2
        dn = -(Tx * Bx + Ty * By + Tz * Bz)
        Rx, Ry, Rz = (Tx + 2 * dn * Bx, Ty + 2 * dn * By, Tz + 2 * dn * Bz)
        t3 = -2 * (Bx * Rx + By * Ry + Bz * Rz)
        Cx, Cy, Cz = Bx + Rx * t3, By + Ry * t3, Bz + Rz * t3
        cosi2 = Rx * Cx + Ry * Cy + Rz * Cz
        k2 = 1 - n * n * (1 - cosi2 * cosi2)
        sq2 = np.sqrt(np.clip(k2, 0, None))
        f2 = n * cosi2 - sq2
        Ox = n * Rx - f2 * Cx
        Oy = n * Ry - f2 * Cy
        Oz = n * Rz - f2 * Cz
        thru = env_soft(Ox, Oy, Oz)[..., ci]
        F = 0.02 + 0.98 * np.clip(1 - cosi, 0, 1) ** 5
        di = Ix * u + Iy * v + Iz * z
        Fx = Ix - 2 * di * u
        Fy = Iy - 2 * di * v
        Fz = Iz - 2 * di * z
        fres = env_rgb(Fx, Fy, Fz)[..., ci]
        img[..., ci] = np.where(inside, thru * (1 - F) * 0.97 + fres * F, 0)
    edge = np.clip((1 - r2) * R * 0.6, 0, 1)
    img[..., 3] = np.where(inside, edge, 0)
    rgb = img[..., :3] / (1 + 0.30 * img[..., :3])
    out = np.dstack([np.clip(rgb, 0, 1), img[..., 3:4]])
    pim = Image.fromarray((out * 255).astype(np.uint8), "RGBA")
    _DROP[key] = (pim, x0, y0)
    return _DROP[key]

def paste_drop(im, cx, cy, R, alpha=1.0):
    pim, x0, y0 = drop_render(cx, cy, R)
    if alpha < 0.999:
        a = pim.split()[3].point(lambda q: int(q * alpha))
        pim = pim.copy()
        pim.putalpha(a)
    im.alpha_composite(pim, (x0, y0))

def stage(alpha_bg=1.0):
    """Dark studio stage for the droplet scenes."""
    top = (16, 20, 30)
    bot = (6, 7, 10)
    arr = np.zeros((H, W, 3), np.float32)
    g = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    for i in range(3):
        arr[:, :, i] = top[i] / 255 * (1 - g) + bot[i] / 255 * g
    # warm glow behind upper left (the sun side)
    xs, ys = np.meshgrid(np.arange(W), np.arange(H))
    d2 = ((xs - 180) / 620) ** 2 + ((ys - 130) / 420) ** 2
    arr += np.exp(-d2)[..., None] * np.array([0.16, 0.11, 0.04], np.float32)
    return to_im(arr)

def drop_shadow(im, cx, cy, R, alpha=0.5):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    dr.ellipse([cx - R * 0.92, cy + R * 0.94, cx + R * 0.92, cy + R * 1.10],
               fill=(0, 0, 0, int(150 * alpha)))
    im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(14)))

# ---------------- light paths inside the drop ----------------
def _sxy(p, cx, cy, R):
    # trace_drop works in screen coords (y down) already
    return (cx + p[0] * R, cy + p[1] * R)

def ray_paths(cx, cy, R, bounces=1, bundle=False):
    """Screen-space polylines for the light paths. Returns a list of
    dicts: pts (full path incl. outside segments), and for the chief
    ray a per-wavelength list of exit polylines."""
    out = []
    hs = [0.55, 0.66, 0.75, 0.815, 0.86, 0.90, 0.94] if bundle else [CHIEF_H[bounces]]
    for h in hs:
        pts_u, outd, leak = trace_drop(h, 550, bounces)
        pts = [_sxy(pts_u[0] - SUN2D * 1.55, cx, cy, R)]
        pts += [_sxy(p, cx, cy, R) for p in pts_u]
        if outd is not None:
            pts.append(_sxy(pts_u[-1] + outd * POSTL[bounces], cx, cy, R))
        leak_pt = None
        if leak is not None:
            leak_pt = (_sxy(pts_u[1], cx, cy, R),
                       _sxy(pts_u[1] + leak * 1.25, cx, cy, R))
        out.append({"pts": pts, "leak": leak_pt, "chief": abs(h - CHIEF_H[bounces]) < 0.01})
    return out

def _draw_run(dr, pts, reveal, color, width):
    """Draw a polyline up to fraction `reveal` of its total length."""
    if reveal <= 0:
        return
    lens = []
    tot = 0.0
    for a, b in zip(pts, pts[1:]):
        l = math.hypot(b[0] - a[0], b[1] - a[1])
        lens.append(l)
        tot += l
    budget = reveal * tot
    for (a, b), l in zip(zip(pts, pts[1:]), lens):
        if budget <= 0:
            break
        if budget >= l:
            dr.line([a, b], fill=color, width=width)
            budget -= l
        else:
            u = budget / max(l, 1e-6)
            dr.line([a, (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)],
                    fill=color, width=width)
            budget = 0

def fan_overlay(cx, cy, R, bounces, reveal, disp=0.0, bundle=True,
                leak_a=0.30, white=1.0):
    """The animated light paths as a glow overlay (RGBA image):
    white bundle rays, the chief ray dispersing into its spectrum
    fan as `disp` goes 0 -> 1 along the exit leg."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    paths = ray_paths(cx, cy, R, bounces, bundle=bundle)
    wcol = (255, 250, 238, int(200 * white))
    for p in paths:
        if p["chief"]:
            continue
        # bundle rays: entry and the crossing only — the fan that
        # matters is the chief ray's; the rest scatter out of frame
        _draw_run(dr, p["pts"][:-1], reveal, (255, 250, 238, 55), 3)
    # chief ray, per wavelength: white until the exit point, then
    # the exit leg disperses into the fan as `disp` goes 0 -> 1
    def _plen(pts):
        return sum(math.hypot(b[0] - a[0], b[1] - a[1])
                   for a, b in zip(pts, pts[1:]))
    for wl in (700, 650, 600, 550, 500, 450, 400):
        pts_u, outd, leak = trace_drop(CHIEF_H[bounces], wl, bounces)
        pre = [_sxy(pts_u[0] - SUN2D * 1.55, cx, cy, R)]
        pre += [_sxy(p, cx, cy, R) for p in pts_u]
        post = [_sxy(pts_u[-1], cx, cy, R)]
        if outd is not None:
            post.append(_sxy(pts_u[-1] + outd * POSTL[bounces], cx, cy, R))
        la, lb = _plen(pre), _plen(post)
        budget = reveal * (la + lb)
        _draw_run(dr, pre, clamp(budget / max(la, 1e-6)), wcol, 5)
        col = spec_color((wl - 400) / 300.0)
        mixc = tuple(int(round(wc * (1 - disp) + cc * disp))
                     for wc, cc in zip((255, 250, 238), col))
        _draw_run(dr, post, clamp((budget - la) / max(lb, 1e-6)),
                  mixc + (int(215 * white),), 5)
        if wl == 550 and leak is not None and reveal > 0.45:
            a = _sxy(pts_u[1], cx, cy, R)
            b = _sxy(pts_u[1] + leak * 1.25, cx, cy, R)
            dr.line([a, b], fill=(255, 250, 238, int(255 * leak_a)), width=4)
    glow = ov.filter(ImageFilter.GaussianBlur(5))
    core = ov.filter(ImageFilter.GaussianBlur(1.2))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(glow)
    out.alpha_composite(core)
    return out

# ---------------- the sky: bows from the geometry ----------------
_THETA = {}
def theta_map(cx, cy, f):
    key = (round(cx), round(cy), f)
    if key not in _THETA:
        xs, ys = np.meshgrid(np.arange(W, dtype=np.float32),
                             np.arange(H, dtype=np.float32))
        vx = (xs - cx) / f
        vy = (ys - cy) / f
        th = np.degrees(np.arctan(np.sqrt(vx * vx + vy * vy)))
        _THETA[key] = th
    return _THETA[key]

def bow_light(cx, cy, f, p_int=1.0, s_int=0.0):
    """Additive spectral light of both bows for an antisolar center
    at (cx, cy) with focal length f px, using the traced rainbow
    angles. Also returns the Alexander darkening factor."""
    th = theta_map(cx, cy, f)
    out = np.zeros((H, W, 3), np.float32)
    for ci, wl in enumerate((650, 530, 470)):
        t1 = RAIN_ANG[(1, wl)]
        prof = (np.exp(-((th - t1) / 1.12) ** 2)
                + 0.20 * np.exp(-((th - t1) / 2.8) ** 2))
        interior = 0.06 * np.clip((t1 - th) / 13.0, 0, 1) * (th < t1)
        out[..., ci] += p_int * (prof * 0.85 + interior)
        if s_int > 0:
            t2 = RAIN_ANG[(2, wl)]
            prof2 = (np.exp(-((th - t2) / 1.7) ** 2)
                     + 0.18 * np.exp(-((th - t2) / 3.0) ** 2))
            exterior = 0.09 * np.clip((th - t2) / 15.0, 0, 1) * (th > t2)
            out[..., ci] += s_int * (prof2 * 0.7 + exterior)
    m = out.mean(axis=2, keepdims=True)
    return np.clip(m + (out - m) * 1.45, 0, None)

def alexander_dark(cx, cy, f, amt):
    """Multiplicative darkening of the band between the bows."""
    if amt <= 0:
        return None
    th = theta_map(cx, cy, f)
    m = ((th > 43.0) & (th < 50.0)).astype(np.float32)
    # soften the band edges
    m = np.clip(m * 1.6 - 0.3 * np.abs(th - 46.5) / 3.5, 0, 1)
    return 1 - 0.42 * amt * m

def win(u, a, b):
    """Smooth 0 -> 1 -> 0 window over u in [a, b] (0.07 ramps)."""
    return ease(clamp((u - a) / 0.07)) * (1 - ease(clamp((u - b) / 0.07)))

def _plate_arr(name, pan_x=0):
    im = plate(name)
    if pan_x:
        w2 = int(W * 0.90)
        x0 = int(min(max((W - w2) / 2 + pan_x, 0), W - w2))
        im = im.crop((x0, 0, x0 + w2, H)).resize((W, H), Image.LANCZOS)
    return np.asarray(im, dtype=np.float32) / 255.0

def sky_scene(plate_name, cx, cy, f, p_int, s_int=0.0, dark=0.0,
              rain_gain=1.0, pan_x=0, glow=0.0):
    """Photographic plate + geometrically rendered bows living in
    its rain, with optional Alexander darkening and camera pan."""
    arr = _plate_arr(plate_name, pan_x)
    lum = arr.mean(axis=2)
    rain = np.clip(0.30 + lum * 0.9, 0, 1) * rain_gain
    # the bow lives in the rain shaft and the sky: it fades out
    # over the foreground, where no rain hangs between us and it
    vfall = np.clip((560 - np.arange(H, dtype=np.float32)) / 170.0,
                    0.05, 1.0)[:, None]
    rain = rain * vfall
    dk = alexander_dark(cx, cy, f, dark)
    if dk is not None:
        arr *= dk[..., None]
    light = bow_light(cx, cy, f, p_int, s_int) * rain[..., None]
    arr = np.clip(arr + light * 1.0, 0, 1)
    if glow > 0:
        xs, ys = np.meshgrid(np.arange(W), np.arange(H))
        d2 = ((xs - 60) / 700) ** 2 + ((ys - 690) / 500) ** 2
        arr += (np.exp(-d2) * glow)[..., None] * np.array(
            [0.20, 0.13, 0.04], np.float32)
    return to_im(arr)

_GLINTS = None
def glint_field(cx, cy, f, t, n=420, seed=7, gain=1.0):
    """Droplets hanging in the rain volume, each lit by the bow
    color of its own angle from the antisolar point."""
    global _GLINTS
    if _GLINTS is None:
        rng = random.Random(seed)
        _GLINTS = [(rng.uniform(-0.95, 0.95), rng.uniform(-0.62, 0.30),
                    rng.uniform(0.65, 1.5), rng.uniform(0, 6.28))
                   for _ in range(n)]
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    for gx, gy, gz, ph in _GLINTS:
        px = cx + f * gx / gz
        py = cy + f * gy / gz
        if not (-10 < px < W + 10 and -10 < py < H + 10):
            continue
        th = math.degrees(math.hypot(gx, gy))
        tw = 0.72 + 0.28 * math.sin(t * 1.7 + ph)
        for bounces, inten in ((1, 1.0), (2, 0.55)):
            a_r = RAIN_ANG[(bounces, 650)]
            a_b = RAIN_ANG[(bounces, 470)]
            t1 = (a_r + a_b) / 2
            d = abs(th - t1)
            if d < 2.6:
                u = clamp(1 - d / 2.6)
                wl = 470 + (th - a_b) * 180.0 / (a_r - a_b)
                col = spec_color(clamp((wl - 400) / 300.0))
                r = (2.6 / gz) * (0.8 + 0.5 * u)
                a = int(200 * u * tw * gain * inten)
                if a > 4:
                    dr.ellipse([px - r, py - r, px + r, py + r],
                               fill=col + (a,))
    return ov.filter(ImageFilter.GaussianBlur(1.4))

def marker(im, x, y, alpha, label=None):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    a = int(230 * alpha)
    dr.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(255, 244, 214, a))
    dr.ellipse([x - 13, y - 13, x + 13, y + 13],
               outline=(255, 244, 214, int(a * 0.8)), width=2)
    im.alpha_composite(ov)
    if label:
        text_a(im, (x + 22, y), label, F(FR, 20), (235, 230, 215), alpha,
               anchor="lm")

def silhouette(im, x, y, s, alpha):
    """A viewer's dark head-and-shoulders at bottom frame."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    a = int(235 * alpha)
    dr.ellipse([x - 26 * s, y - 96 * s, x + 26 * s, y - 44 * s],
               fill=(5, 5, 8, a))
    dr.pieslice([x - 62 * s, y - 52 * s, x + 62 * s, y + 60 * s],
                180, 360, fill=(5, 5, 8, a))
    dr.rectangle([x - 62 * s, y - 4 * s, x + 62 * s, y + 60 * s],
                 fill=(5, 5, 8, a))
    im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(2)))

# ------------------------------------------------------------------
# Beat 1 — the bow over the valley: recipe, antisolar point, your
# own bow, the bow moves with you.
# ------------------------------------------------------------------
def beat1(t):
    idx = 1
    form = ease(frac(idx, t, 1, 3))
    cx, cy, f = 665.0, 580.0, 560.0
    pan_x = 0
    if frac(idx, t, 7, 8) > 0:
        u = frac(idx, t, 7, 8)
        pan_x = int(-46 * math.sin(u * math.pi))
    im = sky_scene("valley", cx, cy, f, p_int=form, pan_x=pan_x,
                   glow=0.5 * ease(frac(idx, t, 4, 5)))
    if frac(idx, t, 5, 7) > 0 or frac(idx, t, 7, 8) > 0:
        im.alpha_composite(glint_field(cx, cy, f, t, gain=0.8 * form))
    dr = ImageDraw.Draw(im, "RGBA")
    # the shadow of your head = the antisolar point, low center
    if frac(idx, t, 4, 6) > 0:
        a = ease(frac(idx, t, 4, 5)) * (
            1 - ease(clamp((frac(idx, t, 5, 6) - 0.45) / 0.55)))
        if a > 0.01:
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d2 = ImageDraw.Draw(ov)
            d2.ellipse([cx - 30, 668, cx + 30, 692], fill=(0, 0, 0, int(120 * a)))
            for yy in range(int(cy) + 18, 664, 14):
                d2.ellipse([cx - 2, yy, cx + 2, yy + 4],
                           fill=(255, 244, 214, int(90 * a)))
            im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(1)))
            ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d3 = ImageDraw.Draw(ov2)
            d3.ellipse([cx - 30, 668, cx + 30, 692], fill=(0, 0, 0, int(120 * a)))
            im.alpha_composite(ov2.filter(ImageFilter.GaussianBlur(6)))
            marker(im, cx, cy, a)
    if t < anchors(idx)[5] and frac(idx, t, 5, 6) > 0:
        chip(im, 60, 628, "The Antisolar Point",
             win(frac(idx, t, 5, 6), 0.05, 0.95), fill=GOLD)
    # second viewer, second bow (ghost), sentence 6: two viewers,
    # two bows — yours fades in beside the stranger's
    if anchors(idx)[5] <= t < anchors(idx)[6]:
        a = ease(frac(idx, t, 6, 7))
        ghost = bow_light(905.0, 560.0, f, p_int=0.34 * a)
        im = add_light(im, ghost * 0.8)
        silhouette(im, cx, 752, 0.85, a * 0.9)
        silhouette(im, 905, 742, 0.9, a)
        marker(im, 905, 560, a * 0.8)
    if frac(idx, t, 3, 4) > 0:
        chip(im, 60, 628, "Sun Behind You + Rain Ahead of You",
             ease(frac(idx, t, 3, 4)) * (1 - ease(frac(idx, t, 4, 5))), fill=GOLD)
    return im

# ------------------------------------------------------------------
# Beat 2 — one drop, traced in 3D: entry, the back mirror, exit,
# and the fan of color.
# ------------------------------------------------------------------
def beat2(t):
    idx = 2
    cx, cy, R = 680, 300, 240
    if t < anchors(idx)[2]:
        # the photographed drop, pushing in, until the trace takes over
        u = clamp(t / max(anchors(idx)[1], 0.01))
        im = push(plate("droplet").convert("RGBA"), u, z1=1.45, cx=0.596, cy=0.66)
        xf = ease(frac(idx, t, 2, 3))
        if xf > 0.01:
            base = stage()
            drop_shadow(base, cx, cy, R)
            paste_drop(base, cx, cy, R)
            im = Image.blend(im.convert("RGB"), base.convert("RGB"), xf).convert("RGBA")
        return im
    im = stage()
    drop_shadow(im, cx, cy, R)
    paste_drop(im, cx, cy, R)
    # reveal: entry + crossing (S3), back mirror (S4), exit (S5)
    rev = 0.0
    rev += 0.52 * ease(frac(idx, t, 3, 4))
    rev += 0.24 * ease(frac(idx, t, 4, 5))
    rev += 0.24 * ease(frac(idx, t, 5, 6))
    if t >= anchors(idx)[5]:
        rev = 1.0
    disp = ease(frac(idx, t, 7, 9))
    im.alpha_composite(fan_overlay(cx, cy, R, 1, rev, disp=disp))
    if frac(idx, t, 3, 4) > 0:
        chip(im, 60, 628, "Refraction",
             ease(frac(idx, t, 3, 4)) * seq_out(frac(idx, t, 4, 5)), fill=CYAN)
    if frac(idx, t, 4, 5) > 0:
        chip(im, 60, 628, "Reflection",
             seq_in(frac(idx, t, 4, 5)) * (1 - ease(frac(idx, t, 5, 6))), fill=GOLD)
    if t < anchors(idx)[8] and frac(idx, t, 8, 9) > 0:
        u89 = frac(idx, t, 8, 9)
        chip(im, 60, 628, "Red Bends Least", win(u89, 0.03, 0.52), fill=RED)
        chip(im, 880, 628, "Violet Bends Most", win(u89, 0.45, 0.97), fill=VIOLET)
    # every drop answers the same way: a second, smaller traced drop
    if t >= anchors(idx)[10]:
        a = ease(clamp((t - anchors(idx)[10]) / 1.6))
        paste_drop(im, 1062, 178, 92, alpha=a)
        im.alpha_composite(fan_overlay(1062, 178, 92, 1, a, disp=1.0,
                                        bundle=False, leak_a=0.2))
        band(im, 648, "Every Drop Answers the Same Way", a, size=26)
    return im

# ------------------------------------------------------------------
# Beat 3 — the cone of light: rings at 42 and 40 degrees, the arc,
# the full circle, the sinking bow.
# ------------------------------------------------------------------
def _cone_scene(t, idx):
    """The cone of light, apex at your eye: every drop that sends
    you red lies on the 42-degree cone, every drop that sends
    violet on the 40-degree cone just inside it. The far rim is
    drawn as the ring itself — spectrum sorted by radius."""
    im = stage()
    E = (1042, 452)          # your eye
    C = (352, 322)           # the ring, out in the rain
    R_OUT = 252              # red rim (42.3 deg)
    R_IN = 233               # violet rim (40.6 deg)
    a_ring = ease(frac(idx, t, 1, 2))
    a_red = ease(frac(idx, t, 2, 3))
    a_spec = ease(frac(idx, t, 3, 5))
    # cone wash: nested translucent triangles eye -> rim, tinted
    # from violet (inner cone) to red (outer cone)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d0 = ImageDraw.Draw(ov)
    top = (C[0], C[1] - R_OUT)
    bot = (C[0], C[1] + R_OUT)
    if a_red > 0:
        d0.polygon([E, top, bot], fill=(255, 110, 80, int(14 * a_red)))
    if a_spec > 0:
        for i in range(10):
            u = i / 9.0
            rr = R_IN + (R_OUT - R_IN) * u
            col = spec_color(u)
            d0.polygon([E, (C[0], C[1] - rr), (C[0], C[1] + rr)],
                       fill=col + (int(7 * a_spec),))
    im.alpha_composite(ov)
    dr = ImageDraw.Draw(im, "RGBA")
    # axis, dashed and faint
    for u in np.linspace(0.06, 0.94, 22):
        x = E[0] + (C[0] - E[0]) * u
        y = E[1] + (C[1] - E[1]) * u
        dr.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(210, 218, 235, 70))
    # surface lines to the rims
    if a_red > 0:
        for sgn in (-1, 1):
            dr.line([E, (C[0], C[1] + sgn * R_OUT)],
                    fill=(255, 92, 80, int(200 * a_red)), width=3)
    if a_spec > 0:
        for sgn in (-1, 1):
            dr.line([E, (C[0], C[1] + sgn * R_IN)],
                    fill=(178, 132, 255, int(170 * a_spec)), width=3)
    # the ring itself: ellipses sorted violet -> red by radius
    if a_ring > 0:
        rov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d2 = ImageDraw.Draw(rov)
        steps = 15
        for i in range(steps):
            u = i / (steps - 1)
            rr = R_IN + (R_OUT - R_IN) * u
            col = spec_color(u)
            inten = a_ring * (0.35 + 0.65 * a_spec)
            if a_red > 0 and i == steps - 1:
                inten = max(inten, a_red)
            d2.ellipse([C[0] - rr, C[1] - rr, C[0] + rr, C[1] + rr],
                       outline=col + (int(215 * inten),), width=3)
        im.alpha_composite(rov)
        im.alpha_composite(rov.filter(ImageFilter.GaussianBlur(3)))
    # one drop sitting on the ring
    drop_shadow(im, C[0], C[1] - R_OUT, 40)
    paste_drop(im, C[0], C[1] - R_OUT, 40)
    # drops glinting all over the ring (sentence 5)
    if frac(idx, t, 5, 6) > 0:
        a = ease(frac(idx, t, 5, 6))
        rng = random.Random(11)
        ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d3 = ImageDraw.Draw(ov2)
        for i in range(110):
            ang = rng.uniform(0, 2 * math.pi)
            u = rng.random()
            rr = R_IN + (R_OUT - R_IN) * u + rng.uniform(-7, 7)
            px = C[0] + rr * math.cos(ang)
            py = C[1] + rr * math.sin(ang)
            col = spec_color(u)
            r = rng.uniform(2.0, 4.2) * (0.8 + 0.3 * math.sin(t * 2.1 + i))
            d3.ellipse([px - r, py - r, px + r, py + r],
                       fill=col + (int(210 * a),))
            d3.ellipse([px - r * 0.42, py - r * 0.42, px + r * 0.42,
                        py + r * 0.42],
                       fill=(255, 255, 255, int(190 * a)))
        im.alpha_composite(ov2.filter(ImageFilter.GaussianBlur(1.2)))
    marker(im, E[0], E[1], 1.0, label="Your Eye")
    # the 42-degree angle, marked at the eye during sentence 3
    if t < anchors(idx)[3] and frac(idx, t, 3, 4) > 0:
        u = frac(idx, t, 3, 4)
        aa = win(u, 0.04, 0.96)
        if aa > 0.01:
            dr = ImageDraw.Draw(im, "RGBA")
            dr.arc([E[0] - 150, E[1] - 150, E[0] + 150, E[1] + 150],
                   start=180 + 10.6, end=180 + 52.9,
                   fill=(255, 214, 90, int(220 * aa)), width=3)
        chip(im, 60, 628, "42 Degrees — Red", win(u, 0.06, 0.52), fill=RED)
        chip(im, 60, 628, "40 Degrees — Violet", win(u, 0.50, 0.97),
             fill=VIOLET)
    return im

def beat3(t):
    idx = 3
    if t < anchors(idx)[5]:
        return _cone_scene(t, idx)
    if t < anchors(idx)[6]:
        # the ground cuts the circle into the arc
        u = frac(idx, t, 6, 7)
        im = sky_scene("valley", 665.0, 580.0, 560.0, p_int=1.0)
        arr = np.asarray(im.convert("RGB"), dtype=np.float32) / 255.0
        g = np.clip((np.arange(H, dtype=np.float32) - 470) / 180.0, 0, 1)[:, None]
        arr *= (1 - 0.35 * ease(u) * g[..., None])
        im = to_im(arr)
        im.alpha_composite(glint_field(665.0, 580.0, 560.0, t, gain=0.9))
        return im
    if t < anchors(idx)[7]:
        # from a plane: the full circle around the plane's shadow
        im = sky_scene("aerial", 640.0, 430.0, 400.0, p_int=0.95)
        marker(im, 640, 430, 0.9)
        return im
    # the sun climbs; the bow sinks and closes (S8-S12)
    u8 = ease(frac(idx, t, 8, 9))
    u_sink = ease(frac(idx, t, 9, 11))
    cy = 580.0 - 60 * u8 + 330 * u_sink
    inten = 1.0 - ease(frac(idx, t, 10, 12)) * 0.96
    im = sky_scene("valley", 665.0, cy, 560.0, p_int=max(inten, 0.0),
                   glow=0.4 * u8)
    if frac(idx, t, 11, 12) > 0:
        chip(im, 60, 628, "Sun Past 42 Degrees — No Bow",
             ease(frac(idx, t, 11, 12)) * (1 - ease(frac(idx, t, 12))),
             fill=GOLD)
    return im

# ------------------------------------------------------------------
# Beat 4 — two bounces: the second bow, reversed colors, and
# Alexander's dark band.
# ------------------------------------------------------------------
def beat4(t):
    idx = 4
    a2 = anchors(idx)
    if a2[1] <= t < a2[5]:
        # the double-bounce drop, traced in 3D
        cx, cy, R = 680, 300, 240
        im = stage()
        drop_shadow(im, cx, cy, R)
        paste_drop(im, cx, cy, R)
        rev = 0.0
        rev += 0.55 * ease(frac(idx, t, 2, 3))
        rev += 0.45 * ease(frac(idx, t, 3, 4))
        if t >= a2[3]:
            rev = 1.0
        disp = ease(frac(idx, t, 3, 5))
        im.alpha_composite(fan_overlay(cx, cy, R, 2, rev, disp=disp,
                                        leak_a=0.38))
        if frac(idx, t, 3, 4) > 0:
            chip(im, 60, 628, "Two Reflections",
                 ease(frac(idx, t, 3, 4)) * seq_out(frac(idx, t, 4, 5)), fill=CYAN)
        if frac(idx, t, 4, 5) > 0:
            chip(im, 60, 628, "Colors Reversed",
                 seq_in(frac(idx, t, 4, 5)) * (1 - ease(frac(idx, t, 5, 6))), fill=VIOLET)
        return im
    # the wide sky: primary + secondary, the band darkening between
    cx, cy, f = 665.0, 580.0, 560.0
    s_in = ease(frac(idx, t, 1, 2)) if t < a2[1] else 1.0
    dark = 0.0
    if t >= a2[6]:
        dark = ease(frac(idx, t, 7, 8))
    im = sky_scene("valley", cx, cy, f, p_int=1.0, s_int=0.85 * s_in,
                   dark=dark)
    im.alpha_composite(glint_field(cx, cy, f, t, gain=0.75))
    if frac(idx, t, 6, 7) > 0:
        chip(im, 60, 628, "51 Degrees",
             ease(frac(idx, t, 6, 7)) * (1 - ease(frac(idx, t, 7, 8))), fill=GOLD)
    if frac(idx, t, 8, 9) > 0:
        chip(im, 60, 628, "Alexander's Dark Band",
             ease(frac(idx, t, 8, 9)), fill=(205, 205, 218))
    return im

if __name__ == "__main__":
    for i, fn in [(1, beat1), (2, beat2), (3, beat3), (4, beat4)]:
        render(i, fn)
    print("RAINBOW CLIPS DONE")
