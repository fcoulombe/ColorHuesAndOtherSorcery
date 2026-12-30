#!/usr/bin/env python3
"""Beat clips for "What is Order-Independent Transparency?" (Ep26).

FULLY PROGRAMMATIC renderer (sibling convention): the transparency
math is COMPUTED, never painted. A small software renderer at
640x360 evaluates three intersecting panes (a pinwheel whose depth
order genuinely cycles), a glass volume and a particle field as
real premultiplied fragments, and composites them four honest
ways: per-object submission order (the painter's failure, beat 1),
depth peeling + per-pixel linked lists (the exact answers,
beat 2), weighted blended OIT per McGuire & Bavoil 2013 eq. 6/7
with the revealage product (beat 3 — including a measured
draw-order invariance check), and a shipped-style diorama resolved
with the same weighted blend (beat 4). Photographic finish
(upscale, bloom, grain, vignette) puts the flat renders in the
series' dark cinematic register; text overlays are drawn at full
resolution after the finish.
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402

W, H = 1280, 720
FPS = 30
CLIPS = os.path.join(HERE, "clips")
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BG = (13, 16, 24)
FG = (232, 236, 242)
MUT = (148, 158, 172)
EDGE = (70, 80, 95)
PANEL = (18, 22, 31)
GOLD = (233, 171, 60)
RED = (235, 90, 80)
ATEMPO = 0.92
TAIL_PAD = {1: 0.05, 2: 0.16, 3: 0.44}

PANE_COL = {"A": (255, 158, 44), "B": (64, 196, 222), "C": (240, 92, 150)}
PANE_RGB = {"A": (1.0, 0.60, 0.14), "B": (0.10, 0.72, 0.85),
            "C": (0.92, 0.28, 0.55)}


def F(path, size):
    return ImageFont.truetype(path, size)


def clamp(x, lo=0.0, hi=1.0):
    return lo if x < lo else hi if x > hi else x


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def mix(c1, c2, a):
    return tuple(int(round(x + (y - x) * a)) for x, y in zip(c1, c2))


def raw_dur(i):
    p = os.path.join(HERE, "audio-umbrella", f"beat{i}.mp3")
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "csv=p=0", p],
                         capture_output=True, text=True).stdout.strip()
    return float(out)


def seg_dur(i):
    return raw_dur(i) / ATEMPO + TAIL_PAD.get(i, 0.0)


def anchors(idx):
    tj = json.load(open(os.path.join(HERE, "timings.json")))
    return [s["start"] for s in tj["beats"][idx - 1]["sentences"]]


def render(idx, fn):
    dur = seg_dur(idx)
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    if os.path.exists(out):
        d = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                            "format=duration", "-of", "csv=p=0", out],
                           capture_output=True, text=True).stdout.strip()
        if d and abs(float(d) - dur) < 0.35:
            print(f"beat{idx}: exists ({d}s), skipping", flush=True)
            return
    n = int(round(dur * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
           "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17",
           "-preset", "medium", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(n):
        im = fn(k / FPS)
        p.stdin.write(np.asarray(im.convert("RGB"), np.uint8).tobytes())
        if k % 300 == 0:
            print(f"beat{idx} frame {k}/{n}", flush=True)
    p.stdin.close()
    p.wait()
    print(f"beat{idx}: wrote {out} ({dur:.2f}s)", flush=True)


def text_a(im, xy, s, font, fill, a, anchor="la"):
    if a <= 0:
        return
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.text(xy, s, font=font, fill=fill + (255,), anchor=anchor)
    if a < 0.999:
        ov.putalpha(ov.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(ov)


def _band_fit(text, font_path, size, max_w):
    fnt = F(font_path, size)
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    while size > 10 and probe.textlength(text, font=fnt) > max_w:
        size -= 2
        fnt = F(font_path, size)
    return fnt


def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, wdt=2):
    dr.rounded_rectangle(box, radius=r, fill=fill, outline=edge, width=wdt)


def arrow(dr, p0, p1, col, a, wdt=5):
    if a <= 0:
        return
    dr.line([p0, p1], fill=mix(BG, col, a), width=wdt)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    L = 17
    for s in (2.55, -2.55):
        dr.line([p1, (p1[0] + L * math.cos(ang + s),
                      p1[1] + L * math.sin(ang + s))],
                fill=mix(BG, col, a), width=wdt)


_TJ = None


def word_start(idx, s, w):
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]


def word_onset(idx, s, word, occ=0):
    sent = panels.split_sentences(panels.DISPLAY[idx - 1])[s]
    strip = ".,;:!?()\u2014\u2013\""
    hits = [i for i, tk in enumerate(sent.split())
            if tk.strip(strip).lower() == word.strip(strip).lower()]
    if not hits:
        raise ValueError(f"word {word!r} not in beat {idx} sentence {s}")
    return word_start(idx, s, hits[occ])


def chip(im, dr, box, title, sub, a, title_col=FG, tsize=30, ssize=19):
    if a <= 0:
        return
    panel_box(dr, box, fill=mix(BG, PANEL, a), edge=mix(BG, EDGE, a))
    cx = (box[0] + box[2]) / 2
    if sub:
        text_a(im, (cx, box[1] + 32), title, F(FB, tsize), title_col, a,
               anchor="mm")
        text_a(im, (cx, box[1] + 64), sub, F(FR, ssize), MUT, a, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, F(FB, tsize), title_col, a, anchor="mm")


# ==================================================================
# Scene engine — real fragments at 640x360, float32 (float64 for
# the weighted-blend accumulation, as the paper prescribes care
# with accumulation precision).
# ==================================================================
SW, SH = 640, 360
FPX = 300.0
_yy, _xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
DX = (_xx - SW / 2) / FPX
DY = -(_yy - SH / 2) / FPX


def _rot(ax, ang):
    ax = np.array(ax, float)
    ax /= np.linalg.norm(ax)
    K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]],
                  [-ax[1], ax[0], 0]])
    return np.eye(3) + math.sin(ang) * K + (1 - math.cos(ang)) * (K @ K)


def plane_surf(P0, u, v, hu, hv, rgb, alpha, rim_boost=0.25, shade=True):
    """Finite translucent plane -> (C premult, A, Z, mask, cu, cv)."""
    P0 = np.array(P0, np.float32)
    u = np.array(u, np.float32)
    v = np.array(v, np.float32)
    n = np.cross(u, v)
    n = n / np.linalg.norm(n)
    dn = DX * n[0] + DY * n[1] + n[2]
    t = (P0 @ n) / np.where(np.abs(dn) < 1e-6, 1e-6, dn)
    rx, ry, rz = t * DX - P0[0], t * DY - P0[1], t - P0[2]
    cu = rx * u[0] + ry * u[1] + rz * u[2]
    cv = rx * v[0] + ry * v[1] + rz * v[2]
    au, av = np.abs(cu) / hu, np.abs(cv) / hv
    mask = (t > 0.5) & (au <= 1) & (av <= 1)
    edge = np.clip(np.minimum(1 - au, 1 - av) / 0.10, 0, 1)
    edge = edge * edge * (3 - 2 * edge)
    A = np.where(mask, alpha * (0.25 + 0.75 * edge), 0).astype(np.float32)
    rim = np.clip(1 - np.minimum(1 - au, 1 - av) / 0.05, 0, 1) * mask
    sh = (0.82 + 0.18 * np.clip(cv / hv, -1, 1)) if shade else 1.0
    C = np.zeros((3, SH, SW), np.float32)
    for c in range(3):
        C[c] = rgb[c] * A * sh + rim * rim_boost * A
    Z = np.where(mask, t, np.inf).astype(np.float32)
    return C, A, Z, mask, cu, cv


def pinwheel(t, alpha_scale=1.0):
    """The three panes. Pinwheel construction (centres at radius
    0.55, azimuths 90/210/330, tilt -30 deg about each tangential
    axis): measured at build time — all six depth orders occur in
    the triple-overlap region in near-equal shares and the
    front-most pane cycles A -> B -> C around the centre."""
    wob = 0.045 * math.sin(2 * math.pi * t / 39.0 + 1.0)
    spin = 0.038 * math.sin(2 * math.pi * t / 47.0)
    sizes = {"A": (1.6, 0.44), "B": (1.42, 0.48), "C": (1.72, 0.40)}
    out = {}
    for i, name in enumerate("ABC"):
        th = math.radians(90 + i * 120) + spin
        radial = np.array([math.cos(th), math.sin(th), 0.])
        tang = np.array([-math.sin(th), math.cos(th), 0.])
        R = _rot(tang, math.radians(-30) + wob)
        u = R @ radial
        v = R @ tang
        c = np.array([0., 0, 4.6]) + R @ (radial * 0.55)
        hu, al = sizes[name]
        s = plane_surf(c, u, v, hu, hu * 0.78, PANE_RGB[name],
                       al * alpha_scale)
        ctr = (SW / 2 + FPX * c[0] / c[2], SH / 2 - FPX * c[1] / c[2],
               float(c[2]))
        out[name] = s[:4] + (ctr,)
    return out


def glass_box(rim_boost=0.25):
    front = plane_surf((0, 0, 3.9), (1, 0, 0), (0, 1, 0), 1.30, 0.80,
                       (0.72, 0.83, 1.0), 0.11, rim_boost=rim_boost)[:4]
    back = plane_surf((0, 0, 5.3), (1, 0, 0), (0, 1, 0), 1.30, 0.80,
                      (0.72, 0.83, 1.0), 0.075, rim_boost=rim_boost)[:4]
    return front, back


_rng = np.random.default_rng(20261224)
_PBASE = np.stack([_rng.uniform(-1.02, 1.02, 110),
                   _rng.uniform(-0.68, 0.68, 110),
                   _rng.uniform(4.02, 5.18, 110)], axis=1)
_PPHASE = _rng.uniform(0, 2 * math.pi, (110, 3))
_PSPEED = _rng.uniform(0.25, 0.6, (110, 3))


def particle_list(t, scale_alpha=1.0):
    """110 drifting particles inside the glass volume.
    Returns list of (x, y, z, rgb, peak_alpha, radius_px)."""
    pos = _PBASE + 0.055 * np.sin(t * _PSPEED + _PPHASE)
    out = []
    for i, (x, y, z) in enumerate(pos):
        r = 19.0 / z * (0.7 + 0.6 * ((i * 37) % 10) / 10.0)
        out.append((float(x), float(y), float(z),
                    (0.92, 0.68, 0.38), 0.44 * scale_alpha, r))
    return out


def splat_layer(parts):
    """Composite a particle list back-to-front into one layer
    (C, A, Zmap) — the per-object treatment of beat 1."""
    C = np.zeros((3, SH, SW), np.float32)
    A = np.zeros((SH, SW), np.float32)
    Z = np.full((SH, SW), np.inf, np.float32)
    for (x, y, z, rgb, pa, r) in sorted(parts, key=lambda p: -p[2]):
        sx, sy = SW / 2 + FPX * x / z, SH / 2 - FPX * y / z
        x0, x1 = max(0, int(sx - r)), min(SW, int(sx + r) + 1)
        y0, y1 = max(0, int(sy - r)), min(SH, int(sy + r) + 1)
        if x1 <= x0 or y1 <= y0:
            continue
        gy, gx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        g = np.exp(-(((gx - sx) ** 2 + (gy - sy) ** 2) / (2 * (r / 2) ** 2)))
        a = (pa * g).astype(np.float32)
        keep = 1 - a
        for c in range(3):
            C[c, y0:y1, x0:x1] = rgb[c] * a + keep * C[c, y0:y1, x0:x1]
        A[y0:y1, x0:x1] = a + keep * A[y0:y1, x0:x1]
        win = Z[y0:y1, x0:x1]
        Z[y0:y1, x0:x1] = np.where(a > 0.03, np.minimum(win, z), win)
    return C, A, Z


def over(front, back):
    Cf, Af = front
    Cb, Ab = back
    return Cf + (1 - Af) * Cb, Af + (1 - Af) * Ab


def composite_submission(bg, layers):
    """Painter's algorithm: layers drawn in the given order, each
    'over' what is already there. bg is an (C, A=1) layer."""
    res = bg
    for L in layers:
        res = over(L, res)
    return res


def composite_correct(bg, surfs):
    """Per-pixel sort of (C, A, Z) surfaces, composited
    back-to-front — the ground truth every method chases."""
    Zs = np.stack([s[2] for s in surfs])
    order = np.argsort(Zs, axis=0)
    C = np.stack([s[0] for s in surfs])
    A = np.stack([s[1] for s in surfs])
    res = bg
    n = len(surfs)
    for rank in range(n - 1, -1, -1):
        idx = order[rank]
        Cr = np.take_along_axis(C, idx[None, None, :, :], axis=0)[0]
        Ar = np.take_along_axis(A, idx[None, :, :], axis=0)[0]
        res = over((Cr, Ar), res)
    return res


def wboit(frags, bg_rgb):
    """Weighted blended OIT (McGuire & Bavoil 2013, eq. 6/7).
    frags: list of (C, A, Z) full-frame surfaces and/or
    ('particles', particle_list). Accumulation in float64.
    Returns (rgb, accum_rgb, accum_a, revealage)."""
    acc = np.zeros((3, SH, SW), np.float64)
    acca = np.zeros((SH, SW), np.float64)
    rev = np.ones((SH, SW), np.float64)

    def add(C, A, Z):
        w = A * np.clip(10.0 / (1e-5 + (np.abs(Z) / 5.0) ** 2
                                + (np.abs(Z) / 200.0) ** 6),
                        1e-2, 3e3)
        for c in range(3):
            acc[c] += C[c] * w
        acca[:] += A * w
        rev[:] *= (1 - A)

    for f in frags:
        if isinstance(f[0], str):
            for (x, y, z, rgb, pa, r) in f[1]:
                sx, sy = SW / 2 + FPX * x / z, SH / 2 - FPX * y / z
                x0, x1 = max(0, int(sx - r)), min(SW, int(sx + r) + 1)
                y0, y1 = max(0, int(sy - r)), min(SH, int(sy + r) + 1)
                if x1 <= x0 or y1 <= y0:
                    continue
                gy, gx = np.mgrid[y0:y1, x0:x1].astype(np.float64)
                g = np.exp(-(((gx - sx) ** 2 + (gy - sy) ** 2)
                             / (2 * (r / 2) ** 2)))
                a = pa * g
                w = a * max(1e-2, min(3e3, 10.0 / (1e-5 + (z / 5.0) ** 2
                                                   + (z / 200.0) ** 6)))
                for c in range(3):
                    acc[c, y0:y1, x0:x1] += rgb[c] * a * w
                acca[y0:y1, x0:x1] += a * w
                rev[y0:y1, x0:x1] *= (1 - a)
        else:
            add(f[0].astype(np.float64), f[1].astype(np.float64),
                f[2].astype(np.float64))
    avg = acc / np.maximum(acca, 1e-4)[None, :, :]
    rgb = avg * (1 - rev)[None, :, :] + bg_rgb * rev[None, :, :]
    return rgb.astype(np.float32), acc, acca, rev


def backdrop(variant=0):
    """Dark photographic backdrop, float RGB (3, SH, SW)."""
    rng = np.random.default_rng(700 + variant)
    vgrad = np.linspace(0, 1, SH, dtype=np.float32)[:, None, None]
    top = np.array([0.014, 0.020, 0.040], np.float32)
    bot = np.array([0.052, 0.040, 0.030], np.float32)
    col = top[None, None, :] * (1 - vgrad) + bot[None, None, :] * vgrad
    img = np.ascontiguousarray(
        np.broadcast_to(col, (SH, SW, 3)).transpose(2, 0, 1))
    gx, gy = np.meshgrid(np.linspace(-1, 1, SW, dtype=np.float32),
                         np.linspace(-1, 1, SH, dtype=np.float32))
    glow = np.exp(-(((gx + 0.55) ** 2 + (gy + 0.45) ** 2) / 0.55))
    img += np.array([0.16, 0.10, 0.035], np.float32)[:, None, None] \
        * glow[None]
    glow2 = np.exp(-(((gx - 0.7) ** 2 + (gy - 0.2) ** 2) / 0.8))
    img += np.array([0.02, 0.06, 0.09], np.float32)[:, None, None] \
        * glow2[None]
    bok = Image.new("RGB", (SW, SH), (0, 0, 0))
    bd = ImageDraw.Draw(bok)
    for _ in range(16):
        bx, by = rng.uniform(0, SW), rng.uniform(0, SH)
        br = rng.uniform(9, 30)
        col = (int(rng.uniform(14, 40)), int(rng.uniform(12, 30)),
               int(rng.uniform(8, 22)))
        bd.ellipse([bx - br, by - br, bx + br, by + br], fill=col)
    bok = bok.filter(ImageFilter.GaussianBlur(9))
    img += np.asarray(bok, np.float32).transpose(2, 0, 1) / 255.0
    return img


_BG_CACHE = {}


def bg_layer(variant=0):
    if variant not in _BG_CACHE:
        rgb = backdrop(variant)
        _BG_CACHE[variant] = (rgb, np.ones((SH, SW), np.float32))
    return _BG_CACHE[variant]


_GRAIN = np.random.default_rng(99)


def finish(rgb, frame_no=0):
    """Float scene (3, SH, SW) -> finished 1280x720 RGBA image:
    clip, upscale, bloom, grain, vignette."""
    a = np.clip(rgb, 0, 1)
    im = Image.fromarray((a.transpose(1, 2, 0) * 255).astype(np.uint8))
    im = im.resize((W, H), Image.BICUBIC)
    bright = im.point(lambda v: max(0, v - 150))
    bloom = bright.filter(ImageFilter.GaussianBlur(18))
    arr = np.asarray(im, np.float32) + np.asarray(bloom, np.float32) * 0.25
    rng = np.random.default_rng(5000 + frame_no)
    arr += rng.normal(0, 2.6, arr.shape[:2])[:, :, None]
    gx, gy = np.meshgrid(np.linspace(-1, 1, W, dtype=np.float32),
                         np.linspace(-1, 1, H, dtype=np.float32))
    vig = 1 - 0.16 * np.clip(gx ** 2 + gy ** 2 - 0.55, 0, None)
    arr *= vig[:, :, None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)) \
        .convert("RGBA")


def zoom_view(im, center, z):
    """Crop around center (full-res px) at zoom z and upscale."""
    if z <= 1.001:
        return im
    cw, ch = W / z, H / z
    x0 = clamp(center[0] - cw / 2, 0, W - cw)
    y0 = clamp(center[1] - ch / 2, 0, H - ch)
    return im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))) \
        .resize((W, H), Image.BICUBIC)


def map_pt(p, center, z):
    cw, ch = W / z, H / z
    x0 = clamp(center[0] - cw / 2, 0, W - cw)
    y0 = clamp(center[1] - ch / 2, 0, H - ch)
    return ((p[0] - x0) * z, (p[1] - y0) * z)


def grid_pt(gx, gy):
    return (gx * 2, gy * 2)


def order_tag(im, xy, order, a, label="Front to back"):
    """Small tag: label + the pane letters in their own colors."""
    if a <= 0:
        return
    x, y = xy
    text_a(im, (x, y), label, F(FR, 17), MUT, a, anchor="lm")
    lx = x
    for name in order:
        text_a(im, (lx, y + 24), name, F(FB, 26), PANE_COL[name], a,
               anchor="lm")
        lx += 30


# ==================================================================
# Shared scene assembly
# ==================================================================
def scene_parts(t, rim_boost=0.25, part_alpha=1.0):
    panes = pinwheel(t)
    front, back = glass_box(rim_boost)
    parts = splat_layer(particle_list(t, part_alpha))
    return panes, front, back, parts


def pane_stats(panes):
    """Per pane: ((grid x, y) of the pane's true centre, centre
    depth, mean depth over the mask)."""
    out = {}
    for name, s in panes.items():
        C, A, Z, mask = s[:4]
        ctr = s[4]
        out[name] = ((ctr[0], ctr[1]), ctr[2], float(Z[mask].mean()))
    return out


_PROBE_CAND = {}


def _probe_candidates():
    """Pixels of the static scene whose true front-to-back orders
    are the three cyclic orders — candidates for the live probes."""
    if _PROBE_CAND:
        return _PROBE_CAND
    panes = pinwheel(0.0)
    Zs = np.stack([panes[n][2] for n in "ABC"])
    Ms = np.stack([panes[n][3] for n in "ABC"])
    tri = Ms.all(axis=0)
    order = np.argsort(Zs, axis=0)
    for want in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        m = tri & (order[0] == want[0]) & (order[1] == want[1]) \
            & (order[2] == want[2])
        ys, xs = np.nonzero(m)
        idx = np.linspace(0, len(xs) - 1, 90).astype(int)
        _PROBE_CAND[want] = list(zip(xs[idx], ys[idx]))
    return _PROBE_CAND


def live_probe(panes, want):
    """First candidate pixel whose CURRENT order still equals the
    wanted front-to-back order (names tuple)."""
    Zs = {n: panes[n][2] for n in "ABC"}
    for (x, y) in _probe_candidates()[tuple("ABC".index(n) for n in want)]:
        vals = sorted("ABC", key=lambda n: Zs[n][y, x])
        if tuple(vals) == want:
            return (x, y)
    return None


_FIXED_PROBES = {}


def _tag_box(tx, ty):
    """Rough ink box of an order_tag stack anchored at (tx, ty)."""
    return (tx, ty - 10, tx + 160, ty + 40)


def _boxes_hit(a, b, pad=0):
    return a[0] - pad < b[2] and b[0] - pad < a[2] \
        and a[1] - pad < b[3] and b[1] - pad < a[3]


def fixed_probes(win, t0, t1, wants, avoid_centres):
    """Probe pixels + tag anchors for one probe window (t0..t1),
    chosen ONCE and held for the whole window.

    Replaces the old per-frame live_probe() re-pick: the panes wobble
    (pinwheel), so the first candidate whose current order matched
    flipped between neighbouring pixels near a depth tie — probe
    ('A','B','C') jumped (320,180)<->(324,186) on 43 of window 1's
    153 frames — and the crosshair + letter stack anchored to it
    flickered. Here each probe takes a candidate whose TRUE order
    equals the shown order on EVERY frame of the window (checked
    against the animated depth maps, frame by frame), tie-broken by
    the largest minimum depth separation between the three panes at
    the window midpoint. (A midpoint snapshot alone is NOT enough:
    window 2's margin-tied candidate (345,247) is wrong on 88 of its
    289 frames.) Each tag anchor comes from a placement search that
    keeps the stacks clear of each other, of the crosshairs, and
    (window 1, avoid_centres) of the pane-centre callouts — the old
    default anchor put the lower stack's header right across pane
    B's centre dot, eating its last letters."""
    if win in _FIXED_PROBES:
        return _FIXED_PROBES[win]
    t_ref = (t0 + t1) / 2
    panes = pinwheel(t_ref)
    Zs = {n: panes[n][2] for n in "ABC"}
    zones = []
    if avoid_centres:
        stats = pane_stats(panes)
        for n in "ABC":
            (cx, cy), _zc, _zm = stats[n]
            px, py = grid_pt(cx, cy)
            zones.append((px - 15, py - 15, px + 15, py + 15))
            dx, dy = px - W / 2, py - H / 2
            L = max(1.0, math.hypot(dx, dy))
            tx = clamp(px + dx / L * 175, 60, W - 250)
            ty = clamp(py + dy / L * 175, 70, H - 90)
            zones.append((tx + 12, ty - 14, tx + 248, ty + 14))
    # per-candidate violation counts over every frame of the window
    cand = {w: _probe_candidates()[tuple("ABC".index(n) for n in w)]
            for w in wants}
    viol = {w: np.zeros(len(cand[w]), int) for w in wants}
    nf = int((t1 - t0) * FPS)
    for k in range(nf):
        pz = pinwheel(t0 + k / FPS)
        Zf = np.stack([pz[n][2] for n in "ABC"])
        for w in wants:
            pts = np.array(cand[w])
            vals = Zf[:, pts[:, 1], pts[:, 0]]
            order = np.argsort(vals, axis=0)
            want_idx = tuple("ABC".index(n) for n in w)
            ok = (order[0] == want_idx[0]) & (order[1] == want_idx[1]) \
                & (order[2] == want_idx[2])
            viol[w] += ~ok
    picks = []
    for want in wants:
        best = None
        for i, (x, y) in enumerate(cand[want]):
            zs = sorted(float(Zs[n][y, x]) for n in "ABC")
            margin = min(zs[1] - zs[0], zs[2] - zs[1])
            score = (int(viol[want][i]), -margin)
            if best is None or score < best[0]:
                best = (score, (x, y))
        picks.append((best[1], want))
    cross = []
    for (gx, gy), _w in picks:
        px, py = grid_pt(gx, gy)
        cross.append((px - 13, py - 13, px + 13, py + 13))
    out = []
    placed = []
    for (gx, gy), want in picks:
        px, py = grid_pt(gx, gy)
        offs = [(-150, 26 if py < 400 else -92), (-150, -92), (-150, 26),
                (36, 26), (36, -92), (-330, 26), (-330, -92),
                (-150, 118), (-150, -168)]
        anchor = None
        for dx, dy in offs:
            tx = clamp(px + dx, 30, W - 330)
            ty = clamp(py + dy, 44, H - 110)
            box = _tag_box(tx, ty)
            if any(_boxes_hit(box, z, 2) for z in zones + cross + placed):
                continue
            anchor = (tx, ty)
            break
        if anchor is None:
            tx = clamp(px - 150, 30, W - 330)
            ty = py + 26 if py < 400 else py - 92
            anchor = (tx, ty)
        placed.append(_tag_box(*anchor))
        out.append(((gx, gy), want, anchor))
    _FIXED_PROBES[win] = out
    return out


def readout(im, dr, tokens, a, label="Draw order — first drawn at back"):
    if a <= 0:
        return
    box = (36, 588, 676, 690)
    panel_box(dr, box, fill=mix(BG, PANEL, a), edge=mix(BG, EDGE, a))
    text_a(im, (56, box[1] + 24), label, F(FR, 16), MUT, a, anchor="lm")
    text_a(im, (56, box[1] + 62), " → ".join(tokens), F(FB, 19), FG, a,
           anchor="lm")


# ==================================================================
# BEAT 1 — The Order That Does Not Exist
# ==================================================================
_PERMS = [("A", "B", "C"), ("A", "C", "B"), ("B", "A", "C"),
          ("B", "C", "A"), ("C", "A", "B"), ("C", "B", "A")]


def beat1(t):
    A = anchors(1)
    rb = 0.25 + (0.95 if t >= A[4] else 0.0) * ease((t - A[4]) / 0.8)
    pa = 1.0 + (0.35 if t >= A[4] else 0.0) * ease((t - A[4]) / 0.8)
    panes, front, back, parts = scene_parts(t, rim_boost=rb,
                                            part_alpha=pa)
    stats = pane_stats(panes)
    by_depth = sorted("ABC", key=lambda n: -stats[n][2])
    bg = bg_layer(0)

    flicker = A[5] <= t < A[6]
    settle = t >= A[6]
    if flicker:
        k = int((t - A[5]) / 0.93) % 6
        draw = list(_PERMS[k])
    else:
        draw = by_depth
    layers = {"back": (back[0], back[1]), "front": (front[0], front[1]),
              "parts": (parts[0], parts[1])}
    for n in "ABC":
        layers[n] = (panes[n][0], panes[n][1])
    seq = ["back"] + draw + ["parts", "front"]

    if t < A[1]:
        starts = {name: 0.4 + 1.15 * i for i, name in enumerate(seq)}
        comp = bg
        for name in seq:
            m = clamp((t - starts[name]) / 1.1)
            if m <= 0:
                continue
            C, Al = layers[name]
            comp = over((C * m, Al * m), comp)
        rgb = comp[0]
        shown = [n for n in seq if clamp((t - starts[n]) / 1.1) > 0]
    elif settle:
        sub = composite_submission(bg, [layers[n] for n in seq])
        surfs = [panes[n][:3] for n in "ABC"] + [back[:3],
                 (parts[0], parts[1], parts[2]), front[:3]]
        cor = composite_correct(bg, surfs)
        u = ease((t - A[6]) / 0.7)
        rgb = sub[0] * (1 - u) + cor[0] * u
        shown = seq
    else:
        comp = composite_submission(bg, [layers[n] for n in seq])
        rgb = comp[0]
        shown = seq

    # S2 zoom toward the amber/teal seam
    z = 1.0
    seam_c = None
    if A[2] - 0.2 <= t <= A[3] + 0.4:
        Za, Zb = panes["A"][2], panes["B"][2]
        both = panes["A"][3] & panes["B"][3]
        reg1 = both & (Za < Zb)
        reg2 = both & (Zb < Za)
        if reg1.any() and reg2.any():
            y1, x1 = np.nonzero(reg1)
            y2, x2 = np.nonzero(reg2)
            seam_c = grid_pt((x1.mean() + x2.mean()) / 2,
                             (y1.mean() + y2.mean()) / 2)
            zin = ease((t - A[2]) / 1.6)
            zout = ease((t - (A[3] - 1.2)) / 1.4) if t > A[3] - 1.2 else 0.0
            z = 1 + 0.8 * zin * (1 - zout)
    im = finish(rgb, int(t * FPS))
    if z > 1.001 and seam_c:
        im = zoom_view(im, seam_c, z)
    dr = ImageDraw.Draw(im)

    tok = {"back": "Back glass", "front": "Front glass",
           "parts": "Particles"}
    tok.update({n: n for n in "ABC"})
    ra = clamp((t - 0.8) / 0.6) * (1 - clamp((t - (A[6] - 0.2)) / 0.5)) \
        if not settle else clamp((t - 0.8) / 0.6)
    if t >= A[5]:
        ra = 1.0
    readout(im, dr, [tok[n] for n in shown], ra * clamp(t / 0.8))

    # S1: one depth per object — the three centres, fanned tags
    m_on = word_onset(1, 1, "center")
    ma = clamp((t - m_on) / 0.5) * (1 - clamp((t - (A[2] - 0.4)) / 0.5))
    if ma > 0 and t < A[2]:
        for n in "ABC":
            (cx, cy), zc, _zm = stats[n]
            px, py = grid_pt(cx, cy)
            dr.ellipse([px - 6, py - 6, px + 6, py + 6],
                       fill=mix(BG, PANE_COL[n], ma),
                       outline=mix(BG, FG, ma), width=2)
            dx, dy = px - W / 2, py - H / 2
            L = max(1.0, math.hypot(dx, dy))
            tx = clamp(px + dx / L * 175, 60, W - 250)
            ty = clamp(py + dy / L * 175, 70, H - 90)
            dr.line([px, py, tx + 6, ty], fill=mix(BG, MUT, ma * 0.8),
                    width=2)
            text_a(im, (tx + 12, ty), f"{n} · centre z = {zc:.2f}",
                   F(FB, 21), PANE_COL[n], ma, anchor="lm")

    # S1 tail + S3: per-pixel probes with cyclic orders. Probe
    # pixels and tag anchors are fixed ONCE per window by
    # fixed_probes() — no per-frame re-pick (that was the flicker) —
    # and the letter stacks are drawn at the very end of the beat,
    # on top of everything else (see pending_tags below).
    p_on = word_onset(1, 1, "per-pixel")
    wants = [("A", "B", "C"), ("B", "C", "A")]
    if t >= A[3]:
        wants = [("A", "B", "C"), ("B", "C", "A"), ("C", "A", "B")]
    pa_ = 0.0
    win = 0
    if p_on <= t < A[2] - 0.2:
        pa_ = clamp((t - p_on) / 0.5)
        win = 1
    elif A[3] <= t < A[4] - 0.3:
        pa_ = clamp((t - A[3]) / 0.5) * (1 - clamp((t - (A[4] - 0.8)) / 0.5))
        win = 2
    probes = []
    pending_tags = []
    if pa_ > 0 and win:
        if win == 1:
            w0, w1 = p_on, A[2] - 0.2
        else:
            w0, w1 = A[3], A[4] - 0.3
        probes = fixed_probes(win, w0, w1, wants, win == 1)
        for (gx, gy), wnt, (tx, ty) in probes:
            px, py = grid_pt(gx, gy)
            dr.line([px - 12, py, px + 12, py], fill=mix(BG, FG, pa_),
                    width=3)
            dr.line([px, py - 12, px, py + 12], fill=mix(BG, FG, pa_),
                    width=3)
            pending_tags.append(((tx, ty), wnt, pa_))
        if t >= A[3] and len(probes) == 3:
            for i in range(3):
                o_on = word_onset(1, 3, "over", i)
                aa = clamp((t - o_on) / 0.6) * pa_
                if aa <= 0:
                    continue
                (x0, y0), _w0, _t0 = probes[i]
                (x1, y1), _w1, _t1 = probes[(i + 1) % 3]
                p0 = grid_pt(x0, y0)
                p1 = grid_pt(x1, y1)
                mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
                vx, vy = p1[0] - p0[0], p1[1] - p0[1]
                vl = max(1.0, math.hypot(vx, vy))
                mx += -vy / vl * 52
                my += vx / vl * 52
                pts = []
                for s in range(25):
                    u = s / 24
                    pts.append(((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * mx
                                + u * u * p1[0],
                                (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * my
                                + u * u * p1[1]))
                dr.line(pts, fill=mix(BG, FG, aa * 0.85), width=4)
                tx_, ty_ = pts[-1][0] - pts[-4][0], pts[-1][1] - pts[-4][1]
                tl = max(1.0, math.hypot(tx_, ty_))
                ux, uy = tx_ / tl, ty_ / tl
                tip = pts[-1]
                tri = [tip,
                       (tip[0] - 20 * ux - 9 * uy, tip[1] - 20 * uy + 9 * ux),
                       (tip[0] - 20 * ux + 9 * uy, tip[1] - 20 * uy - 9 * ux)]
                dr.polygon(tri, fill=mix(BG, FG, aa * 0.9))

    # S2 labels: the panes trade places along the seam
    if seam_c and z > 1.05:
        t_on = word_onset(1, 2, "trade")
        la = clamp((t - t_on) / 0.5) * (1 - clamp((t - (A[3] - 0.5)) / 0.5))
        if la > 0:
            Za, Zb = panes["A"][2], panes["B"][2]
            both = panes["A"][3] & panes["B"][3]
            for reg, txt in [(both & (Za < Zb), "Amber in front of Teal"),
                             (both & (Zb < Za), "Teal in front of Amber")]:
                ys, xs = np.nonzero(reg)
                c = map_pt(grid_pt(xs.mean(), ys.mean()), seam_c, z)
                chip(im, dr, (c[0] - 160, c[1] - 24, c[0] + 160,
                              c[1] + 24), txt, "", la, tsize=20)

    # S4: depth ladder — faces and particles interleave
    la = clamp((t - A[4] - 0.2) / 0.6) * (1 - clamp((t - (A[5] - 0.3)) / 0.5))
    if la > 0:
        box = (1002, 148, 1250, 478)
        panel_box(dr, box, fill=mix(BG, PANEL, la),
                  edge=mix(BG, EDGE, la))
        text_a(im, (1024, 172), "Depth", F(FB, 19), FG, la, anchor="lm")

        def yz(zv):
            return 448 - (zv - 3.4) / 2.4 * 248
        dr.line([1046, 200, 1046, 448], fill=mix(BG, MUT, la), width=2)
        rows = [(3.9, "Glass — front face", FG),
                (float(np.mean([p[2] for p in particle_list(t)])), None,
                 GOLD),
                (4.6, "Panes", FG),
                (5.3, "Glass — back face", FG)]
        plist = particle_list(t)
        for i in (8, 34, 57, 82, 104):
            zv = plist[i][2]
            dr.ellipse([1040, yz(zv) - 5, 1052, yz(zv) + 5],
                       fill=mix(BG, GOLD, la))
        text_a(im, (1064, yz(4.6) - 34), "Particles", F(FR, 18), GOLD, la,
               anchor="lm")
        for zv, txt, col in rows:
            if txt is None:
                continue
            dr.line([1038, yz(zv), 1054, yz(zv)], fill=mix(BG, col, la),
                    width=3)
            text_a(im, (1064, yz(zv)), txt, F(FR, 18), col, la, anchor="lm")

    # S6: the family is named
    ca = clamp((t - (A[6] + 0.45)) / 0.6)
    if ca > 0:
        chip(im, dr, (330, 556, 950, 644),
             "Order-Independent Transparency",
             "Transparency without sorting", ca, tsize=29)

    # probe letter stacks LAST — always on top of the panes,
    # particles, crosshairs, arcs and callouts
    for (tx, ty), wnt, ta in pending_tags:
        order_tag(im, (tx, ty), wnt, ta)
    return im


# ==================================================================
# BEAT 2 — Exact, and Expensive
# ==================================================================
_B2 = {}


def _b2_prep():
    if _B2:
        return _B2
    panes = pinwheel(0.0)
    front, back = glass_box()
    surfs = [back[:3], panes["C"][:3], panes["A"][:3], panes["B"][:3],
             front[:3]]
    Zs = np.stack([s[2] for s in surfs])
    order = np.argsort(Zs, axis=0)
    C = np.stack([s[0] for s in surfs])
    Aa = np.stack([s[1] for s in surfs])
    layers = []
    for rank in range(5):
        idx = order[rank]
        Cr = np.take_along_axis(C, idx[None, None], axis=0)[0]
        Ar = np.take_along_axis(Aa, idx[None], axis=0)[0]
        layers.append((Cr, Ar))
    bg = bg_layer(0)
    correct = composite_correct(bg, [panes[n][:3] for n in "ABC"]
                                + [back[:3], front[:3]])
    # --- linked-list patch: cells over the overlap region
    parts = particle_list(30.0)
    px0, py0, cw, chh, cols, rows = 252, 118, 7, 5, 20, 19
    cells = []
    allfrags = []
    for r in range(rows):
        for c in range(cols):
            gx, gy = px0 + c * cw + cw // 2, py0 + r * chh + chh // 2
            fl = []
            for nm, s in list(panes.items()) + [("Glass", front),
                                                ("Glass", back)]:
                if s[3][gy, gx]:
                    fl.append({"name": nm, "C": s[0][:, gy, gx].copy(),
                               "A": float(s[1][gy, gx]),
                               "Z": float(s[2][gy, gx])})
            for (x, y, z, rgb, pa_, rad) in parts:
                sx, sy = SW / 2 + FPX * x / z, SH / 2 - FPX * y / z
                if abs(sx - gx) <= cw / 2 and abs(sy - gy) <= chh / 2 \
                        and pa_ > 0:
                    fl.append({"name": "Particle",
                               "C": np.array(rgb, np.float32) * pa_,
                               "A": pa_ * 0.85, "Z": z})
            for f in fl:
                f["cell"] = (r, c)
                allfrags.append(f)
            cells.append(fl)
    rng = np.random.default_rng(4242)
    perm = rng.permutation(len(allfrags))
    for rank, fi in enumerate(perm):
        allfrags[fi]["rank"] = rank
    bgrgb = bg[0]
    cellbg = []
    for r in range(rows):
        for c in range(cols):
            gx, gy = px0 + c * cw + cw // 2, py0 + r * chh + chh // 2
            cellbg.append(bgrgb[:, gy, gx].copy())
    # --- pool counts (full frame, real): surfaces contribute one
    # fragment per covered pixel; each particle contributes its
    # whole splat footprint, overlapped or not — fragments are
    # counted per instance, as a linked-list pool would store them
    surf_frags = int(sum(int(s[3].sum()) for s in
                         [panes[n] for n in "ABC"] + [front, back]))
    foot = float(np.mean([float((splat_layer([p])[1] > 0.02).sum())
                          for p in parts[:8]]))
    typical = surf_frags + int(foot * 110)
    burst = surf_frags + int(foot * 660)
    _B2.update(layers=layers, correct=correct, surfs=surfs, bg=bg,
               cells=cells, allfrags=allfrags, cellbg=cellbg,
               patch=(px0, py0, cw, chh, cols, rows),
               typical=typical, burst=burst)
    return _B2


def _cell_color(fl, upto_rank=None, sorted_only=False):
    """Composite one cell's fragments in depth order (the resolved
    pixel). During collection (upto_rank set, sorted_only False)
    returns the provisional COLLECTED state instead — the mean of
    the arrived fragments, muted: the pixel is not composited
    until its list has been sorted, which is the beat's point."""
    sel = [f for f in fl if upto_rank is None or f["rank"] <= upto_rank]
    if not sorted_only and upto_rank is not None:
        if not sel:
            return np.zeros(3, np.float32), 0.0
        C = np.mean([f["C"] for f in sel], axis=0) * 0.8
        A = float(np.mean([f["A"] for f in sel])) * 0.8
        return C.astype(np.float32), A
    sel = sorted(sel, key=lambda f: -f["Z"])
    C = np.zeros(3, np.float32)
    A = 0.0
    for f in sel:
        C = f["C"] + (1 - f["A"]) * C
        A = f["A"] + (1 - f["A"]) * A
    return C, A


def _layer_strip(im, P, upto):
    dr = ImageDraw.Draw(im)
    bg = P["bg"]
    for i in range(5):
        x0 = 36 + i * 248
        box = (x0, 592, x0 + 228, 690)
        if i <= upto:
            th = finish(over(P["layers"][i],
                             (bg[0] * 0.16,
                              np.ones((SH, SW), np.float32)))[0])
            im.paste(th.resize((228, 98)), (x0, 592))
            dr = ImageDraw.Draw(im)
        panel_box(dr, box, fill=None, edge=mix(BG, EDGE, 0.9))
        text_a(im, (x0 + 114, 676), f"Layer {i + 1}", F(FR, 16), MUT,
               0.95, anchor="mm")
    return im


def beat2(t):
    P = _b2_prep()
    A = anchors(2)
    bg = P["bg"]

    peel_on = word_onset(2, 1, "peels")
    cad = 1.45
    if t < A[1]:
        rgb = P["correct"][0]
        im = finish(rgb, int(t * FPS))
        return im
    if t < A[2]:
        k = int((t - peel_on) / cad)
        k = max(0, min(4, k))
        local = max(0.0, (t - peel_on) - k * cad)
        dark = bg[0] * 0.16
        if local < 0.55:  # re-render sweep: everything dims
            u = clamp(local / 0.55)
            base = P["correct"][0] * (1 - 0.84 * u) + dark * (0.84 * u)
            rgb = base
        else:
            rgb = over(P["layers"][k], (dark, np.ones((SH, SW),
                             np.float32)))[0]
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (36, 148, 430, 224), f"Pass {k + 1} of 5",
             "Depth peeling — one layer per pass", clamp(local / 0.4),
             tsize=27)
        im = _layer_strip(im, P, k if local >= 0.55 else k - 1)
        return im
    if t < A[3]:
        # layers composite back-to-front into the correct image
        step = clamp((t - A[2]) / 0.75)
        n_on = int(step * 5)
        comp = (bg[0] * 0.16, np.ones((SH, SW), np.float32))
        for rank in range(4, -1, -1):
            if 4 - rank < n_on:
                comp = over(P["layers"][rank], comp)
        rgb = comp[0] * 0.9 + P["correct"][0] * 0.1 * step
        if step >= 1:
            rgb = P["correct"][0]
        im = finish(rgb, int(t * FPS))
        im = _layer_strip(im, P, 4)
        dr = ImageDraw.Draw(im)
        p_on = word_onset(2, 2, "price")
        chip(im, dr, (390, 556, 890, 632), "One full pass per layer", "",
             clamp((t - p_on) / 0.5) * (1 - clamp((t - (A[3] - 0.3)) / 0.4)),
             tsize=26)
        return im
    if t < A[4]:
        return _b2_lists(t, P, A)
    if t < A[5]:
        return _b2_pool(t, P, A)
    # closing lines over the correct image, darkened
    rgb = P["correct"][0] * 0.55
    im = finish(rgb, int(t * FPS))
    dr = ImageDraw.Draw(im)
    text_a(im, (W / 2, 268), "Correct is not the problem.", F(FB, 40), FG,
           clamp((t - A[5] - 0.2) / 0.6), anchor="mm")
    a6 = clamp((t - A[6] - 0.15) / 0.6)
    if a6 > 0:
        text_a(im, (W / 2, 330), "Correct, at sixty frames a second, is.",
               F(FB, 40), GOLD, a6, anchor="mm")
        # five pass blocks overflow one frame's budget
        bx, by = 340, 420
        dr.rounded_rectangle([bx, by, bx + 600, by + 64], radius=10,
                             outline=mix(BG, MUT, a6), width=2)
        text_a(im, (bx + 300, by - 26), "One frame — 16.7 ms", F(FR, 18),
               MUT, a6, anchor="mm")
        for i in range(5):
            bi = clamp((t - A[6] - 0.5 - i * 0.28) / 0.4)
            if bi <= 0:
                continue
            x0 = bx + 8 + i * 118
            col = GOLD if i < 3 else RED
            dr.rounded_rectangle([x0, by + 10, x0 + 106, by + 54],
                                 radius=8, fill=mix(BG, col, 0.35 * bi),
                                 outline=mix(BG, col, bi), width=2)
            text_a(im, (x0 + 53, by + 32), f"Pass {i + 1}", F(FB, 19),
                   FG, bi, anchor="mm")
    return im


def _b2_lists(t, P, A):
    px0, py0, cw, chh, cols, rows = P["patch"]
    im = finish(P["correct"][0] * 0.18, int(t * FPS))
    dr = ImageDraw.Draw(im)
    cell = 22
    ox, oy = 56, 148
    n_all = len(P["allfrags"])
    arr0, arr1 = A[3] + 0.9, word_onset(2, 3, "sorts") - 0.4
    K = int(clamp((t - arr0) / (arr1 - arr0)) * n_all)
    sort_on = word_onset(2, 3, "sorts")
    su = ease((t - sort_on) / 1.3)
    sorted_mode = t >= sort_on
    # patch cells
    for idx, fl in enumerate(P["cells"]):
        r, c = divmod(idx, cols)
        x0, y0 = ox + c * cell, oy + r * cell
        if sorted_mode:
            C, Al = _cell_color(fl, sorted_only=True)
        else:
            C, Al = _cell_color(fl, upto_rank=K)
        bgc = P["cellbg"][idx]
        col = C + (1 - Al) * bgc
        dr.rectangle([x0, y0, x0 + cell - 1, y0 + cell - 1],
                     fill=tuple(int(v * 255) for v in np.clip(col, 0, 1)))
    dr.rectangle([ox - 2, oy - 2, ox + cols * cell + 2,
                  oy + rows * cell + 2], outline=mix(BG, EDGE, 0.9),
                 width=2)
    text_a(im, (ox, oy - 30), "One patch of the frame, magnified",
           F(FR, 18), MUT, 0.95, anchor="lm")
    text_a(im, (620, oy - 30),
           f"Fragments stored: {min(K, n_all)}", F(FB, 20), FG, 0.95,
           anchor="lm")
    # hero chains (right): three cells with the most fragments
    heroes = sorted(range(len(P["cells"])),
                    key=lambda i: -len(P["cells"][i]))[:3]
    hx = 620
    hy = 170
    text_a(im, (hx, hy - 34), "Per-pixel lists — three pixels, enlarged",
           F(FR, 18), MUT, 0.95, anchor="lm")
    name_col = {"A": PANE_COL["A"], "B": PANE_COL["B"], "C": PANE_COL["C"],
                "Glass": (190, 205, 225), "Particle": GOLD}
    for hi, ci in enumerate(heroes):
        fl = P["cells"][ci]
        x0 = hx + hi * 208
        arr = [f for f in fl if sorted_mode or f["rank"] <= K]
        pos_in_fl = {id(f): j for j, f in enumerate(fl)}
        if sorted_mode:
            target = sorted(fl, key=lambda f: -f["Z"])
            pos = {id(f): j for j, f in enumerate(target)}
            arr = sorted(arr, key=lambda f: f["rank"])
            ys = []
            for f in arr:
                y_arr = 34 + pos_in_fl[id(f)] * 40
                y_tar = 34 + pos[id(f)] * 40
                ys.append(y_arr + (y_tar - y_arr) * su)
        else:
            arr = sorted(arr, key=lambda f: f["rank"])
            ys = [34 + pos_in_fl[id(f)] * 40 for f in arr]
        text_a(im, (x0 + 74, hy), "Pixel", F(FR, 16), MUT, 0.9,
               anchor="mm")
        for f, yoff in zip(arr, ys):
            y0 = hy + yoff
            colr = name_col[f["name"]]
            dr.rounded_rectangle([x0, y0, x0 + 148, y0 + 32], radius=7,
                                 fill=mix(BG, colr, 0.30),
                                 outline=mix(BG, colr, 0.95), width=2)
            text_a(im, (x0 + 10, y0 + 16), f["name"][:8], F(FB, 16),
                   FG, 0.95, anchor="lm")
            text_a(im, (x0 + 140, y0 + 16), f"z {f['Z']:.1f}", F(FR, 15),
                   MUT, 0.95, anchor="rm")
        if hi < 2:
            pass
    if sorted_mode:
        text_a(im, (hx, 640), "Sorted back to front, then composited",
               F(FR, 19), FG, clamp((t - sort_on - 1.2) / 0.5),
               anchor="lm")
    return im


def _b2_pool(t, P, A):
    im = finish(P["bg"][0] * 0.35, int(t * FPS))
    dr = ImageDraw.Draw(im)
    bx0, bx1, by = 90, 1190, 330
    text_a(im, (bx0, by - 108), "The fragment pool — one frame, full screen",
           F(FB, 26), FG, 0.97, anchor="lm")
    typ, bur = P["typical"], P["burst"]
    ph2 = word_onset(2, 4, "average")
    if t < ph2:
        cap = bur
        fill = typ * ease((t - A[4] - 0.3) / 2.2)
        lab = f"Sized for the worst frame: {bur:,} fragments"
        sub = f"A typical frame uses {typ:,} — the rest sits empty"
        over_a = 0.0
    else:
        cap = typ
        u = ease((t - ph2 - 0.2) / 2.6)
        fill = typ + (bur - typ) * u
        lab = f"Sized for the average frame: {typ:,} fragments"
        sub = "A busy frame arrives…"
        over_a = clamp((fill - cap) / max(1, (bur - typ) * 0.25))
    frac = clamp(fill / cap)
    dr.rounded_rectangle([bx0, by, bx1, by + 58], radius=10,
                         outline=mix(BG, EDGE, 0.95), width=2)
    fw = (bx1 - bx0 - 6) * frac
    if fw >= 1:
        col = GOLD if fill <= cap else RED
        if fw >= 24:
            dr.rounded_rectangle([bx0 + 3, by + 3, bx0 + 3 + fw,
                                  by + 55], radius=8,
                                 fill=mix(BG, col, 0.55))
        else:
            dr.rectangle([bx0 + 3, by + 3, bx0 + 3 + fw, by + 55],
                         fill=mix(BG, col, 0.55))
    text_a(im, (bx0, by + 92), lab, F(FB, 23), FG, 0.97, anchor="lm")
    text_a(im, (bx0, by + 128), sub, F(FR, 20), MUT, 0.97, anchor="lm")
    if over_a > 0:
        n_drop = int(26 * over_a)
        rng = np.random.default_rng(7)
        for i in range(n_drop):
            x = bx0 + 60 + rng.uniform(0, bx1 - bx0 - 160)
            y = by + 152 + (i % 5) * 24 + rng.uniform(-4, 4)
            dr.rounded_rectangle([x, y, x + 64, y + 20], radius=5,
                                 fill=mix(BG, RED, 0.30 * over_a),
                                 outline=mix(BG, RED, 0.9 * over_a),
                                 width=1)
        text_a(im, (bx1, by + 92), "Overflow — fragments dropped",
               F(FB, 23), RED, over_a, anchor="rm")
    return im


# ==================================================================
# BEAT 3 — The Approximation Everyone Ships
# ==================================================================
_B3 = {}


def _b3_prep():
    if _B3:
        return _B3
    bg = bg_layer(0)
    # bleed-through scene: near crimson pane (alpha .92) in front
    # of a bright cyan pane (alpha .85)
    near = plane_surf((-0.18, 0.0, 4.25), (0.94, 0.1, -0.33),
                      (-0.1, 0.99, 0.03), 1.55, 1.10,
                      (0.50, 0.04, 0.07), 0.92)[:4]
    far = plane_surf((0.22, 0.04, 5.7), (0.92, -0.06, 0.39),
                     (0.06, 0.99, -0.02), 1.20, 1.00,
                     (0.20, 0.90, 1.0), 0.90)[:4]
    exact = composite_correct(bg, [near[:3], far[:3]])[0]
    wb = wboit([near[:3], far[:3]], bg[0])[0]
    both = near[3] & far[3]
    lum = lambda a: (0.2126 * a[0] + 0.7152 * a[1] + 0.0722 * a[2])
    ex_l = float(lum(exact)[both].mean())
    wb_l = float(lum(wb)[both].mean())
    # draw-order invariance of the accumulation, float64
    panes = pinwheel(0.0)
    front, back = glass_box()
    parts = particle_list(10.0)
    f1 = [panes["A"][:3], panes["B"][:3], panes["C"][:3], back[:3],
          front[:3], ("particles", parts)]
    f2 = [front[:3], ("particles", parts), panes["C"][:3], back[:3],
          panes["A"][:3], panes["B"][:3]]
    w1 = wboit(f1, bg[0])
    w2 = wboit(f2, bg[0])
    inv = float(np.abs(w1[0].astype(np.float64)
                       - w2[0].astype(np.float64)).max())
    inv64 = float(np.abs(w1[1] - w2[1]).max())
    print(f"[beat3 prep] bleed overlap luminance: exact {ex_l:.4f} "
          f"vs weighted blended {wb_l:.4f} (ratio {wb_l / ex_l:.2f}x)")
    print(f"[beat3 prep] WBOIT draw-order invariance: resolved rgb "
          f"max abs diff {inv:.3e}; float64 accumulation max abs "
          f"diff {inv64:.3e} over the full frame")
    _B3.update(exact=exact, wb=wb, inv=inv, inv64=inv64,
               bleed_ratio=wb_l / ex_l)
    return _B3


def _buf_img(arr, mode):
    """Buffer array -> small PIL image for the panels. Values
    above 1 (the weighted sums) are soft-scaled x/(1+x) so their
    structure stays visible; revealage lives in [0, 1] already."""
    if mode == "rgb":
        a = arr / (1.0 + arr)
        im = Image.fromarray(
            (np.clip(a, 0, 1).transpose(1, 2, 0) * 255).astype(np.uint8))
    else:
        a = arr / (1.0 + arr) if arr.max() > 1.0 else arr
        im = Image.fromarray(
            (np.clip(a, 0, 1) * 255).astype(np.uint8)).convert("RGB")
    return im.crop((0, 70, SW, 290)).resize((336, 116), Image.BICUBIC)


def beat3(t):
    P = _b3_prep()
    A = anchors(3)
    bg = bg_layer(0)
    ts = min(t, A[7])  # scene freezes for the invariance proof
    panes, front, back, parts = scene_parts(ts)
    parts_l = particle_list(ts)
    frags_all = [panes["A"][:3], panes["B"][:3], panes["C"][:3],
                 back[:3], ("particles", parts_l), front[:3]]

    if t >= A[8]:
        u = ease((t - A[8]) / 0.8)
        live = wboit(frags_all, bg[0])[0]
        split = P["exact"].copy()
        split[:, :, SW // 2:] = P["wb"][:, :, SW // 2:]
        rgb = live * (1 - u) + split * u
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        if u > 0.5:
            dr.line([W / 2, 120, W / 2, 690], fill=mix(BG, FG, 0.8),
                    width=3)
            text_a(im, (320, 138), "Sorted \u201cover\u201d — exact",
                   F(FB, 24), FG, u, anchor="mm")
            text_a(im, (960, 138), "Weighted blended", F(FB, 24), FG, u,
                   anchor="mm")
            chip(im, dr, (60, 540, 580, 612),
                 "An average — not true occlusion", "",
                 clamp((t - A[8] - 0.4) / 0.5) * u, tsize=22)
            m_on = word_onset(3, 9, "multiplied")
            chip(im, dr, (680, 540, 1240, 612),
                 "Never multiplied by (1 \u2212 \u03b1 near)", "",
                 clamp((t - m_on) / 0.5) * u, tsize=22)
        return im

    if A[3] <= t < A[6]:
        # accumulation phase: scene window left, buffer panels right
        order = ["B", "front", "C", "particles", "A", "back"]
        starts = {n: A[3] + 0.9 + 1.45 * i for i, n in enumerate(order)}
        inc = [n for n in order if t >= starts[n]]
        fmap = {"A": panes["A"][:3], "B": panes["B"][:3],
                "C": panes["C"][:3], "front": front[:3],
                "back": back[:3], "particles": ("particles", parts_l)}
        frags = [fmap[n] for n in inc]
        if frags:
            rgb, acc, acca, rev = wboit(frags, bg[0])
        else:
            rgb, acc, acca, rev = bg[0], np.zeros((3, SH, SW)), \
                np.zeros((SH, SW)), np.ones((SH, SW))
        im = Image.new("RGBA", (W, H), BG + (255,))
        dr = ImageDraw.Draw(im)
        panel_box(dr, (16, 120, 912, 631), fill=(10, 12, 18),
                  edge=EDGE)
        win = finish(rgb, int(t * FPS)).resize((880, 495))
        im.paste(win, (24, 128))
        labels = [("Σ Weighted Color", acc, "rgb"),
                  ("Σ Weighted Alpha", acca, "gray"),
                  ("Revealage  Π (1 − α)", rev, "gray")]
        w_on = word_onset(3, 3, "weight")
        e_on = word_onset(3, 4, "exact")
        for i, (lab, arr, mode) in enumerate(labels):
            y0 = 120 + i * 168
            edge_c = GOLD if (i == 2 and t >= A[4]) else EDGE
            panel_box(dr, (928, y0, 1264, y0 + 152), fill=PANEL,
                      edge=mix(BG, edge_c, 0.95))
            im.paste(_buf_img(arr, mode), (928, y0 + 6))
            dr = ImageDraw.Draw(im)
            text_a(im, (944, y0 + 138), lab, F(FB, 18), FG, 0.97,
                   anchor="lm")
            if i == 2 and t >= e_on:
                text_a(im, (1248, y0 + 138), "Background share: exact",
                       F(FB, 16), GOLD, clamp((t - e_on) / 0.5),
                       anchor="rm")
        tok = {"back": "Back glass", "front": "Front glass",
               "particles": "Particles"}
        tok.update({n: n for n in "ABC"})
        text_a(im, (24, 652), "Draw order: " + " → ".join(
            tok[n] for n in inc) if inc else "Draw order: —",
            F(FR, 18), MUT, 0.95, anchor="lm")
        if t >= w_on:
            text_a(im, (896, 600), "Weight w(z, α) falls with depth",
                   F(FR, 17), MUT, clamp((t - w_on) / 0.5), anchor="rm")
        if t >= A[5]:
            text_a(im, (24, 92), "Revealage", F(FB, 34), GOLD,
                   clamp((t - A[5] - 0.2) / 0.5), anchor="lm")
        return im

    # full-frame resolve phases
    rgb = wboit(frags_all, bg[0])[0]
    im = finish(rgb, int(t * FPS))
    dr = ImageDraw.Draw(im)
    if t < A[3]:
        c_on = word_onset(3, 1, "McGuire")
        ca = clamp((t - c_on) / 0.5) * (1 - clamp((t - (A[2] + 2.4)) / 0.5))
        chip(im, dr, (290, 596, 990, 672),
             "McGuire & Bavoil — 2013",
             "Journal of Computer Graphics Techniques", ca, tsize=25)
        if t >= A[2]:
            perms = _PERMS
            k = int((t - A[2]) / 0.45) % 6
            readout(im, dr, ["Back glass"] + list(perms[k])
                    + ["Particles", "Front glass"],
                    clamp((t - A[2]) / 0.4))
    elif t < A[7]:
        d_on = word_onset(3, 6, "divides")
        fa = clamp((t - d_on) / 0.5)
        if fa > 0:
            panel_box(dr, (70, 512, 1210, 592),
                      fill=mix(BG, PANEL, fa), edge=mix(BG, EDGE, fa))
            text_a(im, (W / 2, 552),
                   "Resolved = ( Σ C·w / Σ α·w ) × (1 − Revealage)"
                   "  +  Background × Revealage",
                   F(FB, 24), FG, fa, anchor="mm")
    else:
        perms = _PERMS
        k = int((t - A[7]) / 0.65) % 6
        ra = 1 - clamp((t - (A[8] - 0.3)) / 0.3)
        readout(im, dr, ["Back glass"] + list(perms[k])
                + ["Particles", "Front glass"], ra)
        chip(im, dr, (720, 548, 1120, 640), "Δ = 0",
             "Same sums. Same image.",
             clamp((t - A[7] - 1.6) / 0.6) * ra, tsize=30)
    return im


# ==================================================================
# BEAT 4 — Where It Lives
# ==================================================================
def _card(cx, cz, ry, phase):
    s = plane_surf((cx, -0.02, cz),
                   (math.cos(ry), 0, -math.sin(ry)),
                   (0, 1, 0), 0.62, 0.98, (0.42, 0.26, 0.14), 0.9)
    C, A, Z, mask, cu, cv = s
    strand = 0.45 + 0.55 * (0.5 + 0.5 * np.sin(cu * 55 + phase)) ** 1.3
    sid = np.floor((cu / 0.62 + 1) * 12)
    hsh = np.abs(np.sin(sid * 12.9898 + phase) * 43758.5453) % 1.0
    jit = 0.75 + 0.45 * hsh
    hem = ((cv / 0.98 + 1) / 2 > 0.45 * hsh).astype(np.float32)
    A2 = (A * strand * jit * hem).astype(np.float32)
    tip = 0.70 + 0.55 * (np.clip(cv / 0.98, -1, 1) * 0.5 + 0.5)
    C2 = np.zeros_like(C)
    for c, v in enumerate((0.42, 0.26, 0.14)):
        C2[c] = v * A2 * tip
    return C2, A2, Z, mask


def _fountain(t):
    out = []
    rng = np.random.default_rng(31337)
    dirs = rng.uniform(-1, 1, (130, 2))
    offs = rng.uniform(0, 2.8, 130)
    L = 2.8
    for i in range(130):
        tau = (t + offs[i]) % L
        u = tau / L
        x = dirs[i, 0] * 1.05 * (u ** 0.7)
        y = -0.72 + 1.9 * u - 1.35 * u * u
        z = 4.45 + dirs[i, 1] * 0.45 * u
        a = 0.70 * math.sin(math.pi * u)
        col = (1.0, 0.75, 0.4) if i % 3 else (0.95, 0.95, 1.0)
        out.append((float(x), float(y), float(z), col, a, 34.0 / z))
    for i in range(18):  # slow smoke
        u = (t * 0.045 + i / 18) % 1.0
        out.append((float(dirs[i, 0] * 0.5), -0.55 + 1.25 * u,
                    4.55 + float(dirs[i, 1]) * 0.3,
                    (0.55, 0.58, 0.65), 0.07 * math.sin(math.pi * u),
                    85.0 / 4.55))
    return out


_GLOW = {}


def _glow_arrays():
    if _GLOW:
        return _GLOW
    gy, gx = np.mgrid[0:SH, 0:SW].astype(np.float64)

    def disc(cx, peak):
        d = np.sqrt((gx - cx) ** 2 + (gy - SH / 2) ** 2)
        return peak / (1.0 + np.exp((d - 95) / 6.0))
    A_ = disc(215, 0.45)
    B_ = disc(320, 0.55)
    mid = float(A_[SH // 2, 267] + B_[SH // 2, 267])
    print(f"[beat4 prep] additive overlap: 0.45 + 0.55 discs measure "
          f"{mid:.3f} at the midpoint")
    _GLOW.update(A=A_, B=B_, mid=mid)
    return _GLOW


def beat4(t):
    A = anchors(4)
    bg = bg_layer(1)
    if t >= A[5]:
        G = _glow_arrays()
        u = ease((t - A[5]) / 0.9)
        base = backdrop(2) * 0.45
        arr = base.copy()
        arr[0] += G["A"] * np.array(1.0) + G["B"] * 0.75
        arr[1] += G["A"] * 0.62 + G["B"] * 0.90
        arr[2] += G["A"] * 0.20 + G["B"] * 1.0
        im = finish(arr.astype(np.float32), int(t * FPS))
        dr = ImageDraw.Draw(im)
        a = clamp((t - A[5] - 0.5) / 0.6)
        if a > 0:
            text_a(im, (430, 218), "0.45", F(FB, 30), FG, a, anchor="mm")
            text_a(im, (640, 218), "0.55", F(FB, 30), FG, a, anchor="mm")
            text_a(im, (535, 360), "+", F(FB, 44), FG, a, anchor="mm")
            text_a(im, (535, 520), f"= {G['mid']:.2f}", F(FB, 34), GOLD,
                   a, anchor="mm")
        sw = t >= A[5] + 4.4
        ra = clamp((t - A[5] - 1.4) / 0.5)
        if ra > 0:
            readout(im, dr,
                    ["Cyan glow", "Amber glow"] if sw else
                    ["Amber glow", "Cyan glow"], ra,
                    label="Draw order — the sum is the sum")
        return im

    sway = 0.08 * math.sin(2 * math.pi * t / 41.0)
    tx = 0.42
    can1 = plane_surf((-0.85, 0.62, 4.6), (0.88, 0, -0.47),
                      (0, math.cos(tx), math.sin(tx)), 1.7, 0.85,
                      (0.55, 0.72, 0.95), 0.20, rim_boost=0.55)[:4]
    can2 = plane_surf((0.9, 0.55, 5.0), (0.90, 0, 0.44),
                      (0, math.cos(tx), math.sin(tx)), 1.55, 0.8,
                      (0.55, 0.72, 0.95), 0.16, rim_boost=0.55)[:4]
    card1 = _card(-0.17, 4.35, 0.48 + sway, 0.0)
    card2 = _card(0.19, 4.5, -0.46 + sway, 2.1)
    glow = plane_surf((0, -0.74, 4.8), (1, 0, 0), (0, 1, 0), 1.5, 0.30,
                      (1.0, 0.60, 0.25), 0.07, rim_boost=0.0)[:4]
    frags = [can1[:3], can2[:3], card1[:3], card2[:3], glow[:3],
             ("particles", _fountain(t))]
    dim = 0.72 if A[3] <= t < A[5] else 1.0
    rgb = wboit(frags, bg[0])[0] * dim
    im = finish(rgb, int(t * FPS))
    if A[2] <= t < A[3]:
        z = 1 + 0.3 * ease((t - A[2]) / 1.6) \
            * (1 - ease((t - (A[3] - 1.3)) / 1.2) if t > A[3] - 1.3
               else 1.0)
        if z > 1.001:
            im = zoom_view(im, (640, 390), z)
    dr = ImageDraw.Draw(im)
    if t >= A[1]:
        p_on = word_onset(4, 1, "Particle")
        chip(im, dr, (36, 556, 520, 648), "Particle systems",
             "Smoke, sparks, spray — sorting them pops",
             clamp((t - p_on) / 0.5)
             * (1 - clamp((t - (A[2] - 0.3)) / 0.5)), tsize=26)
    if A[2] <= t < A[3]:
        h_on = word_onset(4, 2, "hair")
        g_on = word_onset(4, 2, "Glass")
        chip(im, dr, (36, 148, 300, 214), "Hair cards", "",
             clamp((t - h_on) / 0.5), tsize=24)
        chip(im, dr, (36, 226, 300, 292), "Glass", "",
             clamp((t - g_on) / 0.5), tsize=24)
    if A[3] <= t < A[4]:
        rows = [("peeling", "Depth Peeling",
                 "The true order — layer by layer"),
                ("lists", "Per-Pixel Linked Lists",
                 "The true order — fragment by fragment"),
                ("weighted", "Weighted Blended",
                 "Declines the order — sums instead")]
        for i, (w, title, sub) in enumerate(rows):
            on = word_onset(4, 3, w)
            chip(im, dr, (748, 148 + i * 92, 1244, 148 + i * 92 + 80),
                 title, sub, clamp((t - on) / 0.5), tsize=23, ssize=17)
    if A[4] <= t < A[5]:
        fa = clamp((t - A[4] - 0.3) / 0.6)
        if fa > 0:
            panel_box(dr, (230, 268, 1050, 404),
                      fill=mix(BG, PANEL, fa), edge=mix(BG, EDGE, fa))
            text_a(im, (640, 322),
                   "C = C_front + (1 − α_front) · C_back", F(FB, 31),
                   FG, fa, anchor="mm")
            text_a(im, (640, 368),
                   "The Porter-Duff \u201cover\u201d operator — "
                   "Episode 24", F(FR, 20), MUT, fa, anchor="mm")
    return im


if __name__ == "__main__":
    _b3_prep()
    _glow_arrays()
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
