#!/usr/bin/env python3
"""Beat clips for "What is Screen-Door Transparency?" (Ep28).

The screen-door math is COMPUTED, never painted. A small
software renderer at 640x360 applies the real test — keep a
fragment iff alpha > threshold(x, y), thresholds from the 8x8
Bayer matrix normalized to (rank + 0.5) / 64 — writes kept
fragments as opaque color into a real depth buffer, and
verifies the episode's claims from the pixels at prep time:

  * kept fractions for alpha 0.25 / 0.50 / 0.75 are EXACTLY
    16/64, 32/64, 48/64 over a pattern period;
  * two overlapping surfaces submitted in opposite orders give
    IDENTICAL output (0 differing pixels) — the depth test, not
    the submission order, decides;
  * stochastic masks accumulated over 1 / 4 / 16 / 64 frames
    converge toward the blended alpha (mean absolute coverage
    error printed at prep).

CINEMATIC PASS (Dec 26, 2026): the surfaces the test runs on
are photographic plates (rain glass, leaf canopy, dusk
terrace, wood fence — plates/), their alpha fields DERIVED
from the photographs by the rules stated at each builder, so
every census is still measured from the pixels by the same
real test. Photographic finish (upscale, bloom, grain,
vignette) puts the renders in the series' dark cinematic
register; text overlays are drawn at full resolution after
the finish.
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
BG = (13, 16, 24)
FG = (232, 236, 242)
MUT = (148, 158, 172)
EDGE = (70, 80, 95)
PANEL = (18, 22, 31)
GOLD = (233, 171, 60)
RED = (235, 90, 80)
ATEMPO = 0.92
TAIL_PAD = panels.TAIL_PAD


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


def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, wdt=2):
    dr.rounded_rectangle(box, radius=r, fill=fill, outline=edge, width=wdt)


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
# Scene engine — real screen-door pass at 640x360, float32.
# ==================================================================
SW, SH = 640, 360

_B2 = np.array([[0, 2], [3, 1]])
_B4 = np.zeros((4, 4), int)
_B4[:2, :2] = _B2 * 4 + 0
_B4[:2, 2:] = _B2 * 4 + 2
_B4[2:, :2] = _B2 * 4 + 3
_B4[2:, 2:] = _B2 * 4 + 1
BAYER8 = np.zeros((8, 8), int)
BAYER8[:4, :4] = _B4 * 4 + 0
BAYER8[:4, 4:] = _B4 * 4 + 2
BAYER8[4:, :4] = _B4 * 4 + 3
BAYER8[4:, 4:] = _B4 * 4 + 1
assert sorted(BAYER8.ravel().tolist()) == list(range(64)), "Bayer8 ranks"
THR8 = (BAYER8 + 0.5) / 64.0


def thresholds(variant=0, shape=(SH, SW)):
    """Tiled threshold field. Variants decorrelate layers:
    0 = Bayer, 1 = transposed, 2 = inverted ranks, 3 = rolled."""
    m = THR8
    if variant == 1:
        m = THR8.T
    elif variant == 2:
        m = 1.0 - THR8
    elif variant == 3:
        m = np.roll(THR8, (3, 5), axis=(0, 1))
    reps = (shape[0] // 8 + 1, shape[1] // 8 + 1)
    return np.tile(m, reps)[:shape[0], :shape[1]]


def backdrop(variant=0):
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


_BG = None


def bg_rgb():
    global _BG
    if _BG is None:
        _BG = backdrop(0)
    return _BG


def finish(rgb, frame_no=0):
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


def quad_mask(x0, y0, x1, y1, shape=(SH, SW)):
    m = np.zeros(shape, bool)
    m[y0:y1, x0:x1] = True
    return m


def shade(rgb, x0, x1):
    """Gentle horizontal light falloff across a quad, photographic
    rather than flat."""
    g = np.linspace(1.06, 0.88, x1 - x0, dtype=np.float32)
    out = np.zeros((3, SH, SW), np.float32)
    for c in range(3):
        out[c, :, x0:x1] = rgb[c] * g[None, :]
    return out


def sd_render(surfs, order=None):
    """The real pass. surfs: list of dicts {mask, alpha (scalar or
    array), rgb (3,SH,SW) or (r,g,b), z, variant}. Kept fragments
    write color + depth; the nearest kept fragment wins. Returns
    (rgb, depth, kept_union)."""
    col = bg_rgb().copy()
    dep = np.full((SH, SW), np.inf, np.float32)
    kept_any = np.zeros((SH, SW), bool)
    idxs = order if order is not None else range(len(surfs))
    for i in idxs:
        s = surfs[i]
        thr = thresholds(s.get("variant", 0))
        a = s["alpha"]
        keep = s["mask"] & (a > thr if np.isscalar(a)
                            else (a > thr))
        win = keep & (s["z"] < dep)
        rgb = s["rgb"]
        if np.ndim(rgb) == 1 or (isinstance(rgb, tuple) and
                                 np.ndim(rgb[0]) == 0):
            rgb = np.zeros((3, SH, SW), np.float32) + \
                np.array(rgb, np.float32)[:, None, None]
        for c in range(3):
            col[c] = np.where(win, rgb[c], col[c])
        dep = np.where(win, s["z"], dep)
        kept_any |= win
    return col, dep, kept_any


def blend_render(surfs):
    """Reference alpha-blended render (back-to-front over) for
    comparison shots."""
    col = bg_rgb().copy()
    for s in sorted(surfs, key=lambda s: -s["z"]):
        a = s["alpha"]
        if np.isscalar(a):
            a = np.full((SH, SW), a, np.float32)
        rgb = s["rgb"]
        if isinstance(rgb, tuple) and np.ndim(rgb[0]) == 0:
            rgb = np.zeros((3, SH, SW), np.float32) + \
                np.array(rgb, np.float32)[:, None, None]
        m = s["mask"]
        for c in range(3):
            col[c] = np.where(m, a * rgb[c] + (1 - a) * col[c], col[c])
    return col


# ==================================================================
# Cinematic plates (owner pass, Dec 26, 2026) — generated
# photographic plates (media.image_gen; generation metadata
# in plates/*.json) loaded once at render resolution. Surfaces built
# from a plate carry an alpha field DERIVED from the photograph
# by the rule stated at each builder; the screen-door test run
# on them is the same real test as everywhere else in this file
# (keep iff alpha > Bayer threshold), so every census shown is
# measured from the pixels, never painted.
# ==================================================================
PLATES = os.path.join(HERE, "plates")
_PL = {}


def plate(name):
    if name not in _PL:
        im = Image.open(os.path.join(PLATES, name)).convert("RGB")
        im = im.resize((SW, SH), Image.BICUBIC)
        _PL[name] = np.asarray(im, np.float32).transpose(2, 0, 1) \
            / 255.0
    return _PL[name]


def photo_bg():
    """The dusk-terrace plate: the photographic background for
    the cinematic shots."""
    return plate("bokeh.jpg")


def _with_bg(arr, fn, *args):
    """Run a render with the scene background swapped (sd_render
    and blend_render both start from bg_rgb())."""
    global _BG
    old = _BG
    _BG = arr
    try:
        return fn(*args)
    finally:
        _BG = old


def _lum(rgb):
    return rgb.mean(axis=0)


def _blur2d(a, radius):
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    im = im.filter(ImageFilter.GaussianBlur(radius))
    return np.asarray(im, np.float32) / 255.0


_GLASS = None


def glass_fields():
    """Rain-glass pane: rgb is the photograph; alpha is derived
    from the photograph's droplet field — droplets catch the
    light, so alpha rides on local luminance detail above a
    blurred copy of the pane, over a base sheen."""
    global _GLASS
    if _GLASS is None:
        rgb = plate("glass.jpg")
        lum = _lum(rgb)
        detail = np.clip((lum - _blur2d(lum, 7)) * 4.0, 0, 1)
        a = 0.22 + 0.60 * np.clip(detail + 0.45 * lum, 0, 1)
        _GLASS = (a.astype(np.float32), rgb)
    return _GLASS


_LEAF = None


def leaf_fields():
    """Leaf canopy: rgb is the photograph, graded into the
    series' dusk register (the plate is a bright daylight shot:
    desaturated a touch toward its own luminance and dimmed,
    Dec 26, 2026 prep fix — at the original grade it blew out
    against the dusk terrace); alpha is a green-dominance
    matte of the photograph — leaf pixels sit high, sky gaps
    and dark branch pixels low, backlit thin spots in
    between."""
    global _LEAF
    if _LEAF is None:
        rgb = plate("leaves.jpg")
        lum = _lum(rgb)
        rgb = (rgb * 0.82 + lum[None] * 0.18) * 0.66
        r, g, b = rgb[0], rgb[1], rgb[2]
        leafness = np.clip((g - 0.5 * (r + b)) * 4.2, 0, 1)
        a = np.clip(0.10 + 0.85 * leafness, 0.0, 0.95)
        _LEAF = (a.astype(np.float32), rgb)
    return _LEAF


_GOLD = {}


def gold_disc_rgb(cx=520, cy=258, r=40):
    """A gold disc's face: a warm bokeh disc cropped from the
    background plate and placed over the disc at (cx, cy, r),
    so the disc is a photographic piece of the same scene's
    light. Returns a full-frame rgb array (black outside the
    disc; only the disc mask is ever sampled)."""
    key = (cx, cy, r)
    if key not in _GOLD:
        src = Image.open(os.path.join(PLATES, "bokeh.jpg")) \
            .convert("RGB")
        w, h = src.size
        # crop centred on the plate's brightest orb cluster
        # (measured mean luminance 0.47 vs 0.22 for the
        # original upper-left crop, Dec 26, 2026 prep fix — the
        # disc now reads as gold, not as a dark blob)
        crop = src.crop((int(0.512 * w), int(0.100 * h),
                         int(0.618 * w), int(0.287 * h)))
        crop = crop.resize((2 * r, 2 * r), Image.BICUBIC)
        out = np.zeros((3, SH, SW), np.float32)
        out[:, cy - r:cy + r, cx - r:cx + r] = np.asarray(
            crop, np.float32).transpose(2, 0, 1) / 255.0
        _GOLD[key] = out
    return _GOLD[key]


_PREP = {}


def _prep():
    if _PREP:
        return _PREP
    full = np.ones((SH, SW), bool)
    fracs = {}
    for a in (0.25, 0.5, 0.75):
        keep = a > thresholds(0)
        fracs[a] = float(keep.mean())
    near = {"mask": quad_mask(120, 70, 420, 300), "alpha": 0.55,
            "rgb": (0.95, 0.55, 0.16), "z": 4.0, "variant": 0}
    far = {"mask": quad_mask(240, 110, 540, 330), "alpha": 0.55,
           "rgb": (0.12, 0.65, 0.85), "z": 6.0, "variant": 1}
    r1, _, _ = sd_render([near, far], order=[0, 1])
    r2, _, _ = sd_render([near, far], order=[1, 0])
    order_diff = int((np.abs(r1 - r2) > 1e-6).any(axis=0).sum())
    rng = np.random.default_rng(20261225)
    errs = {}
    frames = rng.random((64, SH, SW), dtype=np.float32)
    for n in (1, 4, 16, 64):
        cov = (frames[:n] < 0.5).mean(axis=0)
        errs[n] = float(np.abs(cov - 0.5).mean())
    print(f"[prep] Bayer kept fractions: "
          + ", ".join(f"a={a}: {fracs[a]:.4f}" for a in fracs))
    print(f"[prep] opposite submission orders: {order_diff} "
          f"differing pixels")
    print(f"[prep] stochastic accumulation mean |coverage - 0.5|: "
          + ", ".join(f"{n} frames: {errs[n]:.4f}" for n in errs))
    _PREP.update(fracs=fracs, order_diff=order_diff, errs=errs,
                 frames=frames)
    return _PREP


AMBER = (0.98, 0.58, 0.16)
TEAL = (0.14, 0.68, 0.88)
ROSE = (0.92, 0.30, 0.52)


def door_surfs(alpha=0.55):
    return [{"mask": quad_mask(150, 60, 490, 320), "alpha": alpha,
             "rgb": shade(AMBER, 150, 490), "z": 4.0, "variant": 0}]


# ==================================================================
# BEAT 1 — Keep or Discard
# ==================================================================
def _disc_mask(cx, cy, r, shape=(SH, SW)):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]]
    return (xx - cx) ** 2 + (yy - cy) ** 2 < r * r


_OPEN = {}


def _opening(t, dr_surfs):
    """Opening sequence (cinematic pass, Dec 26, 2026 — the
    Dec 25 sweep choreography, now on photographic plates):
    the whole frame is a rain-glass pane over the dusk
    terrace. First the pane is BLENDED, the usual way. At
    2 s the discard test sweeps across as a visible front;
    behind the front every pixel has decided by the REAL
    test on the pane's own photographic alpha field (keep
    iff alpha > threshold(x, y)) — kept pixels, the droplets
    that catch the light, snap fully opaque; discarded ones
    vanish and the terrace shows through the holes. After
    the sweep the pane's alpha breathes once, so the census
    visibly thickens and thins. Both sides of the front are
    the real renders (blend_render / sd_render of the same
    photographic surface over the same photographic
    background); the sweep only chooses which render each
    column shows. A slow push-in runs throughout."""
    if "pane" not in _OPEN:
        a, rgb = glass_fields()
        pane = {"mask": np.ones((SH, SW), bool), "alpha": a,
                "rgb": rgb, "z": 4.0, "variant": 0}
        bg = photo_bg()
        _OPEN["pane"] = pane
        _OPEN["bg"] = bg
        _OPEN["blend"] = _with_bg(bg, blend_render, [pane])
        _OPEN["sd"] = _with_bg(bg, sd_render, [pane])[0]
    pane = _OPEN["pane"]
    t_sw0, t_sw1, t_end = 2.0, 5.0, 7.109
    front = None
    if t < t_sw0:
        rgb = _OPEN["blend"]
        chip_a = clamp(t / 0.8)
    elif t < t_sw1:
        u = ease((t - t_sw0) / (t_sw1 - t_sw0))
        fx = int(20 + u * 600)
        rgb = _OPEN["blend"].copy()
        rgb[:, :, :fx] = _OPEN["sd"][:, :, :fx]
        front = fx
        chip_a = clamp((3.0 - t) / 0.6)
    else:
        u = (t - t_sw1) / (t_end - t_sw1)
        p2 = dict(pane)
        p2["alpha"] = np.clip(
            pane["alpha"] * (1.0 + 0.17 * math.sin(math.pi * u)),
            0, 1).astype(np.float32)
        rgb = _with_bg(_OPEN["bg"], sd_render, [p2])[0]
        chip_a = 0.0
    im = finish(rgb, int(t * FPS))
    # gentle push-in across the whole opening
    s = 1.0 + 0.06 * ease(t / t_end)
    cw, ch = int(W / s), int(H / s)
    cx, cy = 640, 395
    left, top = cx - cw // 2, cy - ch // 2
    im = im.crop((left, top, left + cw, top + ch)).resize((W, H),
                                                         Image.BICUBIC)
    dr = ImageDraw.Draw(im)
    if front is not None:
        x = (front * 2 - left) * s
        if 0 <= x <= W:
            dr.line([x, 60, x, 660], fill=(255, 214, 130),
                    width=3)
    if chip_a > 0:
        chip(im, dr, (390, 556, 890, 628), "Blended — the usual way",
             "", chip_a, tsize=24)
    return im


def beat1(t):
    P = _prep()
    A = anchors(1)
    dr_surfs = door_surfs(0.55)
    if t < A[1]:
        return _opening(t, dr_surfs)
    if t < A[2]:
        rgb, _, _ = sd_render(dr_surfs)
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (330, 556, 950, 628),
             "Screen-door — nothing is blended", "",
             clamp((t - A[1]) / 0.6), tsize=24)
        return im
    if t < A[3]:
        # threshold field itself, magnified over the door
        rgb, _, _ = sd_render(dr_surfs)
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        gx, gy, cell = 760, 150, 52
        for r in range(8):
            for c in range(8):
                v = THR8[r, c]
                x0, y0 = gx + c * cell, gy + r * cell
                dr.rectangle([x0, y0, x0 + cell - 2, y0 + cell - 2],
                             fill=(int(30 + 120 * v),) * 3)
                text_a(im, (x0 + cell / 2, y0 + cell / 2),
                       f"{v:.2f}", F(FB, 15), FG, 0.95, anchor="mm")
        text_a(im, (gx + 4 * cell, gy - 34), "One threshold per "
               "pixel — the 8 × 8 Bayer pattern", F(FB, 21), FG,
               0.95, anchor="mm")
        return im
    if t < A[4]:
        rgb, _, _ = sd_render(dr_surfs)
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (300, 130, 980, 216),
             "Keep if  alpha > threshold(x, y)", "", clamp((t - A[3]) / 0.5),
             tsize=30)
        chip(im, dr, (300, 556, 620, 628), "Kept — drawn opaque", "",
             clamp((t - A[3] - 0.4) / 0.5), tsize=22)
        chip(im, dr, (660, 556, 980, 628), "Below — discarded", "",
             clamp((t - A[3] - 0.8) / 0.5), tsize=22)
        return im
    if t < A[5]:
        trio = []
        for i, a in enumerate((0.25, 0.5, 0.75)):
            x0 = 30 + i * 205
            trio.append({"mask": quad_mask(x0, 80, x0 + 175, 290),
                         "alpha": a,
                         "rgb": shade((AMBER, TEAL, ROSE)[i], x0,
                                      x0 + 175),
                         "z": 4.0, "variant": 0})
        rgb, _, _ = sd_render(trio)
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        for i, a in enumerate((0.25, 0.5, 0.75)):
            kept = int(round(P["fracs"][a] * 64))
            text_a(im, ((30 + i * 205 + 87) * 2, 640),
                   f"alpha {a:.2f} — {kept} of 64 kept", F(FB, 20), FG,
                   0.97, anchor="mm")
        return im
    near = {"mask": quad_mask(120, 70, 420, 300), "alpha": 0.55,
            "rgb": shade(AMBER, 120, 420), "z": 4.0, "variant": 0}
    far = {"mask": quad_mask(240, 110, 540, 330), "alpha": 0.55,
           "rgb": shade(TEAL, 240, 540), "z": 6.0, "variant": 1}
    if t < A[6]:
        rgb, dep, _ = sd_render([near, far])
        grey = np.clip(1.15 - dep / 9.0, 0.05, 1.0)
        grey = np.where(np.isinf(dep), 0.03, grey)
        rgb = np.stack([grey] * 3).astype(np.float32)
        rgb[:, 70:300, 120:420] *= np.array([1.0, 0.75, 0.4],
                                            np.float32)[:, None, None]
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (360, 556, 920, 628),
             "The depth buffer — kept fragments write depth", "",
             clamp((t - A[5]) / 0.6), tsize=23)
        return im
    if t < A[7]:
        # wrong order vs right order: identical result
        phase = int((t - A[6]) / 1.6) % 2
        order = [1, 0] if phase == 0 else [0, 1]
        rgb, _, _ = sd_render([near, far], order=order)
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        lab = "Drawn far first — the “wrong” order" if phase == 0 \
            else "Drawn near first — the “right” order"
        chip(im, dr, (330, 548, 950, 636), lab,
             "The image does not change", clamp(0.9), tsize=24)
        return im
    if t < A[8]:
        rgb, _, _ = sd_render([near, far])
        im = finish(rgb, int(t * FPS))
        # magnify the overlap
        im = im.crop((420, 180, 900, 540)).resize((W, H), Image.BICUBIC)
        dr = ImageDraw.Draw(im)
        chip(im, dr, (240, 40, 1040, 112),
             "Near wins its pixels — far shows through the holes", "",
             clamp((t - A[7]) / 0.6), tsize=23)
        return im
    if t < A[9]:
        rgb, _, _ = sd_render([near, far])
        im = finish(rgb * 0.6, int(t * FPS))
        dr = ImageDraw.Draw(im)
        for i, txt in enumerate(("No sorting", "No blending",
                                 "Depth test only")):
            chip(im, dr, (120 + i * 360, 300, 440 + i * 360, 372), txt,
                 "", clamp((t - A[8] - i * 0.35) / 0.5), tsize=26)
        return im
    rgb, _, _ = sd_render(dr_surfs)
    im = finish(rgb, int(t * FPS))
    dr = ImageDraw.Draw(im)
    chip(im, dr, (330, 556, 950, 644), "Transparency is a census",
         "No pixel is transparent — the count is", clamp((t - A[9]) / 0.6),
         tsize=29)
    return im


# ==================================================================
# BEAT 2 — From Stipple to Hash
# ==================================================================
def _hash_field(seed=7, shape=(SH, SW)):
    rng = np.random.default_rng(seed)
    small = rng.random((shape[0] // 8, shape[1] // 8)).astype(np.float32)
    im = Image.fromarray((small * 255).astype(np.uint8)).resize(
        (shape[1], shape[0]), Image.NEAREST)
    return np.asarray(im, np.float32) / 255.0


def beat2(t):
    A = anchors(2)
    bg = photo_bg()
    # the history demos now run on a photographic surface: the
    # rain-glass plate inside the pane window, flat alpha 0.5 —
    # every test below is the same computation as before, only
    # the surface's color comes from the photograph
    base = {"mask": quad_mask(170, 70, 470, 310), "alpha": 0.5,
            "rgb": glass_fields()[1], "z": 4.0, "variant": 0}
    if t < A[1]:
        rgb, _, _ = _with_bg(bg, sd_render, [base])
        im = finish(rgb, int(t * FPS))
        return im
    if t < A[2]:
        # 1985: chunky on/off blocks — the 4x4 Bayer matrix
        # (the [::2, ::2] subsample of the 8x8, ranks 0..15)
        # normalised over its own 16 values and drawn with each
        # threshold covering a 4x4 block of pixels, so the
        # blocks read on photographic material; at alpha 0.5
        # exactly half the blocks are on. (The Dec 25 code
        # divided by 64, which kept every pixel — a solid pane,
        # not on/off blocks.)
        m4 = (BAYER8[::2, ::2] + 0.5) / 16.0
        thr4 = np.tile(np.repeat(np.repeat(m4, 4, axis=0), 4,
                                 axis=1), (23, 40))[:SH, :SW]
        keep = base["mask"] & (0.5 > thr4)
        rgb = bg.copy()
        for c in range(3):
            rgb[c] = np.where(keep, base["rgb"][c], rgb[c])
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (330, 556, 950, 628), "1985 — fully on or fully off",
             "", clamp((t - A[1]) / 0.6), tsize=24)
        return im
    if t < A[3]:
        rgb, _, _ = _with_bg(bg, sd_render, [base])
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        gx, gy, cell = 830, 170, 12
        pat = (np.indices((32, 32)).sum(axis=0) % 2)
        for r in range(32):
            for c in range(32):
                if (r * 32 + c) % 3:
                    dr.rectangle([gx + c * cell, gy + r * cell,
                                  gx + c * cell + cell - 1,
                                  gy + r * cell + cell - 1],
                                 fill=(200, 210, 220))
        text_a(im, (gx, gy - 30), "OpenGL polygon stipple — 32 × 32",
               F(FB, 20), FG, 0.95, anchor="lm")
        return im
    if t < A[4]:
        rgb, _, _ = _with_bg(bg, sd_render, [base])
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (240, 120, 1040, 206),
             "if (alpha <= threshold) discard;", "",
             clamp((t - A[3]) / 0.5), tsize=28)
        chip(im, dr, (140, 556, 600, 628), "Bayer matrix", "",
             clamp((t - A[3] - 0.3) / 0.5), tsize=23)
        chip(im, dr, (680, 556, 1140, 628), "Hash", "",
             clamp((t - A[3] - 0.6) / 0.5), tsize=23)
        return im
    if t < A[5]:
        # hashed: pattern anchored to the surface — the surface
        # slides, its threshold field slides with it; the
        # photograph's color slides with both
        dx = int(26 * math.sin(t * 0.55))
        hf = _hash_field()
        thr = np.roll(hf, dx, axis=1)
        keep = base["mask"] & (0.5 > thr)
        keep = np.roll(keep, dx, axis=1)
        slid = np.roll(base["rgb"], dx, axis=2)
        rgb = bg.copy()
        for c in range(3):
            rgb[c] = np.where(keep, slid[c], rgb[c])
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (300, 556, 980, 628),
             "Hashed — the pattern clings to the surface", "",
             clamp((t - A[4]) / 0.6), tsize=23)
        return im
    if t < A[6]:
        # stochastic transparency: one pixel, magnified 4x4 samples
        im = finish(bg * 0.5, int(t * FPS))
        dr = ImageDraw.Draw(im)
        rng = np.random.default_rng(42)
        gx, gy, cell = 380, 130, 110
        for layer, (colr, a) in enumerate(((TEAL, 0.55), (AMBER, 0.45))):
            cov = rng.random((4, 4)) < a
            ox = gx + layer * 40
            for r in range(4):
                for c in range(4):
                    if cov[r, c]:
                        dr.rectangle([ox + c * cell // 2,
                                      gy + r * cell // 2,
                                      ox + (c + 1) * cell // 2 - 3,
                                      gy + (r + 1) * cell // 2 - 3],
                                     fill=tuple(int(v * 255) for v in colr))
        text_a(im, (gx, gy - 36), "One pixel, sixteen samples — each "
               "layer covers a random share", F(FB, 21), FG, 0.95,
               anchor="lm")
        chip(im, dr, (330, 556, 950, 628),
             "Stochastic transparency — correct on average", "",
             clamp((t - A[5]) / 0.6), tsize=23)
        return im
    im = finish(bg * 0.45, int(t * FPS))
    dr = ImageDraw.Draw(im)
    steps = ("1985", "Stipple", "Bayer", "Hash", "Stochastic")
    for i, s in enumerate(steps):
        chip(im, dr, (36 + i * 248, 300, 252 + i * 248, 372), s, "",
             clamp((t - A[6] - i * 0.3) / 0.5), tsize=24)
        if i:
            text_a(im, (36 + i * 248 - 14, 336), "→", F(FB, 26), MUT, 0.9,
                   anchor="mm")
    return im

# ==================================================================
# BEAT 3 — The Price Is Noise
# ==================================================================
def beat3(t):
    P = _prep()
    A = anchors(3)
    bg = photo_bg()
    grad = np.tile(np.linspace(0.08, 0.92, SW, dtype=np.float32),
                   (SH, 1))
    # the gradient panel is now the rain-glass photograph under
    # the same alpha ramp — the split comparison below is the
    # same pair of real renders, on a photographic surface
    panel = {"mask": quad_mask(90, 80, 550, 300), "alpha": grad,
             "rgb": glass_fields()[1], "z": 4.0, "variant": 0}
    if t < A[1]:
        left = _with_bg(bg, blend_render, [panel])
        right = _with_bg(bg, sd_render, [panel])[0]
        rgb = left.copy()
        rgb[:, :, SW // 2:] = right[:, :, SW // 2:]
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        dr.line([W / 2, 120, W / 2, 660], fill=(240, 240, 240), width=3)
        text_a(im, (320, 640), "Blended", F(FB, 22), FG, 0.95,
               anchor="mm")
        text_a(im, (960, 640), "Screen-door", F(FB, 22), FG, 0.95,
               anchor="mm")
        return im
    if t < A[2]:
        rgb, _, _ = _with_bg(bg, sd_render, [panel])
        im = finish(rgb, int(t * FPS))
        im = im.crop((300, 150, 780, 510)).resize((W, H), Image.BICUBIC)
        dr = ImageDraw.Draw(im)
        chip(im, dr, (330, 40, 950, 112), "The pattern is the texture",
             "", clamp((t - A[1]) / 0.6), tsize=24)
        return im
    if t < A[3]:
        # staircase: coverage vs alpha, computed from the matrix
        im = finish(bg * 0.4, int(t * FPS))
        dr = ImageDraw.Draw(im)
        x0, y0, x1, y1 = 190, 150, 1090, 560
        dr.line([x0, y1, x1, y1], fill=(200, 200, 200), width=3)
        dr.line([x0, y0, x0, y1], fill=(200, 200, 200), width=3)
        dr.line([x0, y1, x1, y0], fill=(120, 130, 145), width=3)
        pts = []
        for k in range(65):
            xa = x0 + (k / 64) * (x1 - x0)
            ya = y1 - (k / 64) * (y1 - y0)
            pts += [(xa, ya), (x0 + ((k + 1) / 64) * (x1 - x0), ya)]
        dr.line(pts, fill=(233, 171, 60), width=4)
        text_a(im, (x0, y1 + 26), "alpha", F(FR, 20), MUT, 0.95,
               anchor="lm")
        text_a(im, (x0 - 60, y0 - 6), "kept", F(FR, 20), MUT, 0.95,
               anchor="lm")
        chip(im, dr, (330, 600, 950, 672),
             "64 thresholds — coverage climbs in steps", "",
             clamp((t - A[2]) / 0.6), tsize=23)
        return im
    if t < A[4]:
        # fine alpha detail from the canopy photograph — its
        # high-frequency luminance (veins, leaf edges, sky
        # glints) normalised to the same 0.42 peak — then
        # minified until it fails the test; the kept fraction
        # in the chip is measured from the render, as before
        lum = _lum(plate("leaves.jpg"))
        det = np.clip((lum - _blur2d(lum, 5)) * 5.0, 0, 1)
        a_full = np.where(quad_mask(90, 80, 550, 300),
                          0.42 * det, 0.0).astype(np.float32)
        u = ease((t - A[3]) / max(0.1, (A[4] - A[3]) * 0.8))
        k = 1 + int(u * 5)
        hc, wc = (SH // k) * k, (SW // k) * k
        small = a_full[:hc, :wc].reshape(hc // k, k, wc // k, k) \
            .mean(axis=(1, 3))
        a_min = np.zeros_like(a_full)
        a_min[:hc, :wc] = np.repeat(np.repeat(small, k, axis=0), k,
                                    axis=1)
        surf = {"mask": quad_mask(90, 80, 550, 300),
                "alpha": np.where(quad_mask(90, 80, 550, 300),
                                  a_min, 0.0),
                "rgb": leaf_fields()[1], "z": 4.0, "variant": 0}
        rgb, _, keep = _with_bg(bg, sd_render, [surf])
        frac = float(keep[80:300, 90:550].mean())
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (300, 556, 980, 640),
             f"Filtered alpha falls — kept detail {frac:.0%}", "",
             clamp((t - A[3]) / 0.6), tsize=23)
        return im
    if t < A[5]:
        # new random mask every frame: measurable shimmer, now
        # over the canopy photograph
        rng = np.random.default_rng(int(t * FPS))
        keep = quad_mask(120, 80, 520, 300) & (rng.random((SH, SW)) < 0.5)
        rgb = bg.copy()
        lr = leaf_fields()[1]
        for c in range(3):
            rgb[c] = np.where(keep, lr[c], rgb[c])
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (330, 556, 950, 628),
             "A new mask every frame — shimmer", "",
             clamp((t - A[4]) / 0.6), tsize=24)
        return im
    if t < A[6]:
        # screen-fixed mask, geometry slides through it
        dx = int(60 * (0.5 - 0.5 * math.cos((t - A[5]) * 0.9)))
        stripes = ((np.arange(SW)[None, :] + dx) % 46) < 30
        surf = {"mask": quad_mask(90, 80, 550, 300) &
                np.broadcast_to(stripes, (SH, SW)),
                "alpha": 0.55, "rgb": glass_fields()[1], "z": 4.0,
                "variant": 0}
        rgb, _, _ = _with_bg(bg, sd_render, [surf])
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (300, 556, 980, 628),
             "Mask fixed to the screen — geometry crawls through it",
             "", clamp((t - A[5]) / 0.6), tsize=22)
        return im
    if t < A[7]:
        # accumulation of stochastic frames converges (frames
        # pre-generated once in _prep — per-frame allocation of
        # the 64-frame stack OOM-killed ffmpeg, Dec 25, 2026);
        # the averaged coverage now blends the canopy photograph
        # over the terrace plate, and the error readout is the
        # same measured figure from _prep
        frames = P["frames"]
        n = [1, 4, 16, 64][min(3, int((t - A[6]) /
               max(0.1, (A[7] - A[6])) * 4))]
        cov = (frames[:n] < 0.5).mean(axis=0)
        region = quad_mask(120, 80, 520, 300)
        lr = leaf_fields()[1]
        rgb = np.where(region, cov[None, :, :] * lr +
                       (1 - cov[None, :, :]) * bg, bg)
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (300, 556, 980, 640),
             f"Frames averaged: {n} — error {P['errs'][n]:.3f}", "",
             0.97, tsize=23)
        return im
    rgb, _, _ = _with_bg(bg, sd_render, [panel])
    im = finish(rgb * 0.55, int(t * FPS))
    dr = ImageDraw.Draw(im)
    chip(im, dr, (290, 300, 990, 388),
         "Order independence, paid for in certainty", "",
         clamp((t - A[7]) / 0.6), tsize=27)
    return im

# ==================================================================
# BEAT 4 — Where It Lives
# ==================================================================
# REWORK (owner fix, Dec 25, 2026). What the shipped beat 4 did
# wrong, found by reading the code against timings.json and the
# built frames: (1) the "leaves" were ellipses — three overlapping
# copies read as one green heart-shaped mound, the fence was a
# full-frame lattice, and the alpha-0.95 decal read as a dotted
# white disc; (2) every visual after the scene ran exactly ONE
# SENTENCE LATE against the narration — the depth-buffer view
# played during the dithered-fades sentence, the pipeline chips
# during the glass sentence, the fade during "not the exact
# answer", the glass during "discard instruction"; (3) the
# pipeline itself was three chips floating over the dimmed scene
# with nothing flowing through them. The rework below keeps the
# same surfaces and the same real screen-door pass, but: leaves
# are drawn as leaves (pointed blade, stem, centre + side veins
# at low alpha, painted dark veins), the fence is a fence (posts
# and rails, right side, fully opaque), the decal is a solid
# gold disc; every visual sits on its own sentence; the depth
# view is labelled as the depth buffer; and the deferred
# pipeline is a clean diagram on its own ground, the leaf's data
# activating stage by stage on the spoken words.
_STAMP = None


def _leaf_stamp():
    """One leaf: (alpha, rgb) on a (210, 336) canvas, stem at the
    left, tip at the right. Blade alpha 0.92; centre vein 0.34
    and side veins 0.45, so the census thins along the veins;
    the painted colour darkens on the veins so they read in the
    kept fragments too."""
    global _STAMP
    if _STAMP is not None:
        return _STAMP
    h, w = 210, 300
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    s = xx / (w - 1)
    cy = (h - 1) / 2
    v = (yy - cy) / (h / 2)
    prof = np.sin(np.pi * np.clip(s, 0, 1) ** 0.8) ** 0.9
    blade = (np.abs(v) < prof * 0.88) & (s > 0.015)
    vein = blade & (np.abs(yy - cy) < 2.3)
    side = np.zeros_like(blade)
    for s0 in (0.20, 0.38, 0.56, 0.72):
        for sgn in (1, -1):
            x1, y1 = s0 * w, cy
            x2, y2 = (s0 + 0.30) * w, cy + sgn * 56
            px, py = xx - x1, yy - y1
            dx, dy = x2 - x1, y2 - y1
            tt = np.clip((px * dx + py * dy) / (dx * dx + dy * dy),
                         0, 1)
            side |= blade & (np.hypot(px - tt * dx, py - tt * dy)
                             < 1.9)
    a = np.where(blade, 0.92, 0.0).astype(np.float32)
    a = np.where(side, 0.45, a)
    a = np.where(vein, 0.34, a)
    A = np.zeros((h, w + 36), np.float32)
    A[:, 36:] = a
    rows = np.abs(np.arange(h) - cy) < 2.4
    A[rows, :40] = 0.9
    g = (0.82 + 0.33 * s) * (1 - 0.16 * v)
    rgb = np.zeros((3, h, w), np.float32)
    base = np.array([0.30, 0.62, 0.22], np.float32)
    for c in range(3):
        rgb[c] = base[c] * g
    rgb[:, vein | side] *= 0.5
    RGB = np.zeros((3, h, w + 36), np.float32)
    RGB[:, :, 36:] = rgb
    RGB[:, rows, :40] = np.array([0.35, 0.27, 0.15],
                                 np.float32)[:, None, None]
    _STAMP = (A, RGB)
    return _STAMP


def _stamp_place(a_dst, rgb_dst, sa, srgb, cx, cy, angle, scale):
    """Rotate/scale the leaf stamp and paint it into the scene
    fields; where the stamp's alpha beats what is already there
    it wins (place far leaves first)."""
    h, w = sa.shape
    nw, nh = max(2, int(w * scale)), max(2, int(h * scale))
    ai = Image.fromarray(
        (np.clip(sa, 0, 1) * 255).astype(np.uint8)).resize(
        (nw, nh), Image.BICUBIC).rotate(angle, resample=Image.BICUBIC,
                                        expand=True)
    ci = Image.fromarray(
        (np.clip(srgb.transpose(1, 2, 0), 0, 1) * 255).astype(
            np.uint8)).resize((nw, nh), Image.BICUBIC).rotate(
        angle, resample=Image.BICUBIC, expand=True)
    a2 = np.asarray(ai, np.float32) / 255.0
    c2 = np.asarray(ci, np.float32).transpose(2, 0, 1) / 255.0
    hh, ww = a2.shape
    x0, y0 = int(cx - ww / 2), int(cy - hh / 2)
    sx0, sy0 = max(0, -x0), max(0, -y0)
    sx1, sy1 = min(ww, SW - x0), min(hh, SH - y0)
    if sx1 <= sx0 or sy1 <= sy0:
        return
    sub_a = a2[sy0:sy1, sx0:sx1]
    dst_a = a_dst[y0 + sy0:y0 + sy1, x0 + sx0:x0 + sx1]
    take = sub_a > dst_a
    dst_a[take] = sub_a[take]
    sub_c = c2[:, sy0:sy1, sx0:sx1]
    dst_c = rgb_dst[:, y0 + sy0:y0 + sy1, x0 + sx0:x0 + sx1]
    dst_c[:, take] = sub_c[:, take]


_SCENE4 = None


def _b4_scene():
    """The beat-4 scene (cinematic pass, Dec 26, 2026 — same
    layout, depth order and sentence alignment as the Dec 25
    rework, photographic material): a canopy of real leaves
    in front — the photograph's own green-dominance matte is
    its alpha field, feathering out toward the fence — a
    wooden fence of posts and rails behind them on the right
    (the fence photograph inside the same post-and-rail
    geometry), and a solid gold decal in front of the fence,
    its face a bokeh disc cropped from the background plate.
    Foliage is the only surface whose alpha is below 1 — it
    alone comes out dotted; the fence and decal pass the
    test everywhere and render as the opaque geometry they
    are."""
    global _SCENE4
    if _SCENE4 is not None:
        return _SCENE4
    la, lrgb = leaf_fields()
    xs = np.arange(SW, dtype=np.float32)[None, :]
    feather = np.clip((452 - xs) / 40.0, 0, 1)
    fol_a = (la * feather).astype(np.float32)
    foliage = {"mask": fol_a > 0.06, "alpha": fol_a, "rgb": lrgb,
               "z": 5.0, "variant": 0}
    yy, xx = np.mgrid[0:SH, 0:SW]
    bars = np.zeros((SH, SW), bool)
    for x in range(344, SW, 44):
        bars[:, x:x + 36] = True
    for y in (84, 246):
        bars[y:y + 12, 340:] = True
    bars[:26, :] = False
    bars[334:, :] = False
    bars[:, :340] = False
    fence = {"mask": bars, "alpha": np.where(bars, 1.0, 0.0)
             .astype(np.float32),
             "rgb": plate("fence.jpg"), "z": 6.5,
             "variant": 1}
    dd = (xx - 520) ** 2 + (yy - 258) ** 2
    dec_a = np.where(dd < 40 ** 2, 1.0, 0.0).astype(np.float32)
    dec_rgb = gold_disc_rgb().copy()
    rim = (dd >= 33 ** 2) & (dd < 40 ** 2)
    for c in range(3):
        dec_rgb[c] = np.where(rim, dec_rgb[c] * 0.70, dec_rgb[c])
    decal = {"mask": dec_a > 0, "alpha": dec_a, "rgb": dec_rgb,
             "z": 6.2, "variant": 2}
    _SCENE4 = [foliage, fence, decal]
    return _SCENE4

def _onset_or(idx, s, word, fallback, occ=0):
    try:
        return word_onset(idx, s, word, occ)
    except ValueError:
        return fallback


_GLYPH = {}


_PHOTO_LEAF = None


def _photo_leaf():
    """One backlit leaf cropped from the canopy plate, on the
    glyph canvas (210x336): rgb is the photograph; alpha is
    its green-dominance matte, so the pipeline glyphs carry
    the same photographic leaf as the scene."""
    global _PHOTO_LEAF
    if _PHOTO_LEAF is None:
        src = Image.open(os.path.join(PLATES, "leaves.jpg")) \
            .convert("RGB")
        w, h = src.size
        crop = src.crop((int(0.795 * w), int(0.255 * h),
                         int(0.965 * w), int(0.475 * h)))
        crop = crop.resize((336, 210), Image.BICUBIC)
        arr = np.asarray(crop, np.float32).transpose(2, 0, 1) \
            / 255.0 * 0.9
        r, g, b = arr[0], arr[1], arr[2]
        leafness = np.clip((g - 0.5 * (r + b)) * 3.4, 0, 1)
        a = np.clip(0.15 + 0.85 * leafness, 0, 0.97)
        _PHOTO_LEAF = (a.astype(np.float32), arr)
    return _PHOTO_LEAF

def _leaf_rgba(w_px, mode="flat"):
    """The leaf stamp as an RGBA token at width w_px. The alpha
    is the REAL census: the stamp's alpha field, resized, put
    through the Bayer test in 2 px cells — kept pixels are
    opaque, discarded ones are gone. mode picks the buffer the
    token stands for in the pipeline diagram: flat = color,
    lit = the same leaf lit, depth = a depth-value ramp,
    normal = a normal-map ramp."""
    key = (w_px, mode)
    if key in _GLYPH:
        return _GLYPH[key]
    sa, srgb = _photo_leaf()
    h0, w0 = sa.shape
    h_px = max(2, int(h0 * w_px / w0))
    a = np.asarray(Image.fromarray(
        (np.clip(sa, 0, 1) * 255).astype(np.uint8)).resize(
        (w_px, h_px), Image.BICUBIC), np.float32) / 255.0
    col = np.asarray(Image.fromarray(
        (np.clip(srgb.transpose(1, 2, 0), 0, 1) * 255).astype(
            np.uint8)).resize((w_px, h_px), Image.BICUBIC),
        np.float32) / 255.0
    th = thresholds(0, (h_px // 2 + 1, w_px // 2 + 1))
    th = np.repeat(np.repeat(th, 2, axis=0), 2, axis=1)[:h_px, :w_px]
    keep = a > th
    if mode == "depth":
        g = np.clip(0.85 - 0.45 * np.linspace(0, 1, w_px,
                    dtype=np.float32)[None, :], 0, 1)
        col = np.repeat(g, h_px, axis=0)[:, :, None] * \
            np.ones((1, 1, 3), np.float32)
    elif mode == "normal":
        vv = np.linspace(-1, 1, h_px, dtype=np.float32)[:, None]
        ss = np.linspace(0, 1, w_px, dtype=np.float32)[None, :]
        col = np.stack([0.52 + 0.22 * ss + 0 * vv,
                        0.52 + 0.22 * vv + 0 * ss,
                        np.full((h_px, w_px), 0.95, np.float32)],
                       axis=-1)
    elif mode == "lit":
        col = np.clip(col * 1.30 + 0.05, 0, 1)
    out = np.zeros((h_px, w_px, 4), np.uint8)
    out[..., :3] = (col * 255).astype(np.uint8)
    out[..., 3] = np.where(keep, 255, 0).astype(np.uint8)
    im = Image.fromarray(out, "RGBA")
    _GLYPH[key] = im
    return im


def _paste_a(im, glyph, xy, a):
    if a <= 0:
        return
    g = glyph
    if a < 0.999:
        g = glyph.copy()
        g.putalpha(g.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(g, (int(xy[0]), int(xy[1])))


def _pipeline_diagram(t, t0):
    """The deferred pipeline as its own diagram (owner fix, Dec
    25, 2026): clean dark ground, three stage panels, and the
    leaf's data arriving stage by stage — Geometry as "pass" is
    spoken, Depth + G-buffer on "geometry", Lighting on the
    second "opaque" — each stage lighting up as it activates,
    the G-buffer stage showing the leaf in its three buffers.
    A progress line under the panels fills to the active stage."""
    acts = [t0 + 0.15, _onset_or(4, 1, "geometry", t0 + 2.1),
            _onset_or(4, 1, "opaque", t0 + 3.7, occ=1)]
    im = finish(bg_rgb() * 0.30, int(t * FPS))
    dr = ImageDraw.Draw(im)
    boxes = [(56, 236, 416, 484), (460, 236, 820, 484),
             (864, 236, 1224, 484)]
    titles = (("Geometry", "the leaf is drawn"),
              ("Depth + G-buffer", "depth · color · normals"),
              ("Lighting", "lit with the opaque scene"))
    glyph = _leaf_rgba(230, "flat")
    glyph_lit = _leaf_rgba(230, "lit")
    for i, (box, (title, sub)) in enumerate(zip(boxes, titles)):
        on = t >= acts[i]
        a = 1.0 if on else 0.38
        if on:
            # cinematic finish lift (Dec 26, 2026): the active
            # stage carries a soft gold halo in the new register
            glow = Image.new("RGBA", im.size, (0, 0, 0, 0))
            gd = ImageDraw.Draw(glow)
            gd.rounded_rectangle([box[0] - 7, box[1] - 7,
                                  box[2] + 7, box[3] + 7],
                                 radius=18,
                                 outline=(233, 171, 60, 110), width=10)
            im.alpha_composite(glow.filter(
                ImageFilter.GaussianBlur(6)))
        panel_box(dr, box, fill=PANEL, edge=GOLD if on else EDGE,
                  wdt=3 if on else 2)
        cx = (box[0] + box[2]) / 2
        text_a(im, (cx, box[1] + 36), title, F(FB, 27),
               FG if on else MUT, a, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, F(FR, 16), MUT, a,
               anchor="mm")
        if i == 0:
            _paste_a(im, glyph, (cx - 115, 318), a)
        elif i == 2:
            _paste_a(im, glyph_lit, (cx - 115, 318), a)
        else:
            for j, (mode, lab) in enumerate(
                    (("depth", "Depth"), ("flat", "Color"),
                     ("normal", "Normal"))):
                tile = _leaf_rgba(88, mode)
                tx = box[0] + 28 + j * 104
                _paste_a(im, tile, (tx, 350), a)
                text_a(im, (tx + 44, 428), lab, F(FR, 14), MUT, a,
                       anchor="mm")
        if i:
            lit = t >= acts[i]
            text_a(im, ((boxes[i - 1][2] + box[0]) / 2, 360), "→",
                   F(FB, 30), GOLD if lit else MUT,
                   1.0 if lit else 0.35, anchor="mm")
    centres = [236, 640, 1044]
    dr.line([centres[0], 522, centres[-1], 522], fill=EDGE + (255,),
            width=3)
    cur = centres[0]
    for i in range(3):
        if t >= acts[i]:
            cur = centres[i]
    if cur > centres[0]:
        dr.line([centres[0], 522, cur, 522], fill=GOLD + (255,),
                width=3)
    for i, cx in enumerate(centres):
        r = 7 if t >= acts[i] else 5
        col = GOLD if t >= acts[i] else MUT
        dr.ellipse([cx - r, 522 - r, cx + r, 522 + r],
                   fill=col + (255,))
    text_a(im, (640, 580),
           "The transparent leaf passes as opaque — with the "
           "opaque scene", F(FB, 23), FG,
           clamp((t - acts[2] - 0.35) / 0.5), anchor="mm")
    return im


def beat4(t):
    A = anchors(4)
    scene = _b4_scene()
    bg = photo_bg()
    w_write = _onset_or(4, 1, "write", A[1] + 6.8)
    w_pass = _onset_or(4, 1, "pass", A[2] - 5.5)
    if t < w_write:
        # S0 + S1 through "...are opaque": the scene itself,
        # subjects labelled on their spoken words.
        rgb, _, _ = _with_bg(bg, sd_render, scene)
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        labels = (("Foliage", "foliage", 300),
                  ("Fences", "fences", 820), ("Decals", "decals", 1070))
        for name, word, x in labels:
            on = _onset_or(4, 1, word, A[1])
            chip(im, dr, (x - 110, 556, x + 110, 628), name, "",
                 clamp((t - on) / 0.5), tsize=23)
        return im
    if t < w_pass:
        # "...they write a consistent depth buffer, resolve
        # visibility by depth": the depth buffer itself, labelled.
        rgb, dep, _ = _with_bg(bg, sd_render, scene)
        grey = np.clip(1.15 - dep / 9.5, 0.05, 1.0)
        grey = np.where(np.isinf(dep), 0.03, grey)
        dep_rgb = np.stack([grey] * 3).astype(np.float32)
        near = np.isfinite(dep) & (dep <= 5.01)
        tint = np.array([1.0, 0.78, 0.45], np.float32)[:, None, None]
        dep_rgb = np.where(near[None, :, :], dep_rgb * tint,
                           dep_rgb)
        im = finish(dep_rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        a_in = clamp((t - w_write) / 0.5)
        text_a(im, (64, 54), "The depth buffer", F(FB, 34), FG,
               a_in, anchor="la")
        text_a(im, (64, 102), "One depth value per pixel — written "
               "by the geometry pass", F(FR, 21), MUT, a_in,
               anchor="la")
        chip(im, dr, (290, 556, 990, 628),
             "Kept fragments write depth — the nearest surface wins",
             "", clamp((t - w_write - 0.3) / 0.5), tsize=22)
        return im
    if t < A[2]:
        # "...and can pass through a deferred renderer's geometry
        # stage with the opaque scene": the pipeline diagram.
        return _pipeline_diagram(t, w_pass)
    if t < A[3]:
        # S2: dithered fade — on its own sentence now; the
        # fading surface is a photographic gold disc, so the
        # fade thins real picture detail as its alpha falls
        u = clamp((t - A[2]) / max(0.1, A[3] - A[2]))
        a = 1.0 - 0.85 * ease(u)
        yy, xx = np.mgrid[0:SH, 0:SW]
        surf = {"mask": (xx - 320) ** 2 + (yy - 190) ** 2 < 110 ** 2,
                "alpha": a, "rgb": gold_disc_rgb(320, 190, 110),
                "z": 4.0, "variant": 0}
        rgb, _, _ = _with_bg(bg, sd_render, [surf])
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (330, 556, 950, 628),
             f"Dithered fade — alpha {a:.2f}", "",
             clamp((t - A[2]) / 0.6), tsize=24)
        return im
    if t < A[4]:
        # S3: glass canopy, decorrelated masks — on its sentence;
        # both layers are the rain-glass photograph, the far one
        # rolled to a different part of the pane
        grgb = glass_fields()[1]
        near = {"mask": quad_mask(110, 70, 430, 310), "alpha": 0.6,
                "rgb": grgb, "z": 4.0, "variant": 0}
        far = {"mask": quad_mask(230, 110, 550, 340), "alpha": 0.6,
               "rgb": np.roll(grgb, (47, 113), axis=(1, 2)),
               "z": 6.0, "variant": 1}
        rgb, _, _ = _with_bg(bg, sd_render, [near, far])
        im = finish(rgb, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (330, 556, 950, 628),
             "Glass, with decorrelated masks", "",
             clamp((t - A[3]) / 0.6), tsize=24)
        return im
    if t < A[5]:
        # S4: "not the exact answer, and it is not the smooth
        # one" — the hero scene again, unadorned.
        rgb, _, _ = _with_bg(bg, sd_render, scene)
        im = finish(rgb * 0.85, int(t * FPS))
        return im
    if t < A[6]:
        # S5: the discard instruction gets its chip on its own
        # sentence.
        rgb, _, _ = _with_bg(bg, sd_render, scene)
        im = finish(rgb * 0.55, int(t * FPS))
        dr = ImageDraw.Draw(im)
        chip(im, dr, (290, 300, 990, 388), "One discard instruction",
             "", clamp((t - A[5]) / 0.6), tsize=28)
        return im
    rgb, _, _ = _with_bg(bg, sd_render, scene)
    im = finish(rgb * 0.55, int(t * FPS))
    dr = ImageDraw.Draw(im)
    chip(im, dr, (290, 300, 990, 388), "Next — Additive Blending",
         "The light that needs no holes at all",
         clamp((t - A[6]) / 0.6), tsize=27)
    return im

if __name__ == "__main__":
    os.makedirs(CLIPS, exist_ok=True)
    _prep()
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
