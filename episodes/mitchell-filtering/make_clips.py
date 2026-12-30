#!/usr/bin/env python3
"""Animated clips for What is Mitchell Filtering? (Ep102, Filtering).

Cinematic-first (Dec 25-26 standard): the episode opens on the
facade plate dissolving into its sample lattice and rebuilding
through a widening kernel — the weighted sum acted out on a live
scanline strip — and every later visual is computed from the TRUE
Mitchell-Netravali formula (Mitchell & Netravali, SIGGRAPH 1988)
applied to the episode's own photographic plates:

  beat 1  the facade dissolves to samples; a magnified scanline
          strip shows each output pixel as a weighted sum under
          the moving kernel; the tent morph shows bilinear's
          softness on the same pixels.
  beat 2  the kernel curve itself, morphing through (B, C) space
          — B-spline (1, 0), Catmull-Rom (0, 1/2), Mitchell
          (1/3, 1/3) — with the rooftop-edge profile rebuilt live
          by whatever the knobs currently say.
  beat 3  the trade-off measured: the ivy wall shrunk by the
          B-spline (detail kept, computed) and the rooftop edge
          rebuilt by Catmull-Rom (undershoot, computed), then the
          (B, C) plane with the B + 2C = 1 line and a live travel
          along it.
  beat 4  where it lives: pbrt's default, ffmpeg's bicubic,
          ImageMagick's enlarge default, the 16-vs-4 sample
          footprint against the texture path's five samplers.

Every number on screen is computed in this file from the plates
at render time (detail-kept percentages, edge overshoot and
width, kernel minima). Renders 1280x720 landscape and 720x1280
portrait at 30 fps, one clip per beat, durations from the fitted
Umbrella takes (ffprobe / 0.92 + TAIL_PAD). Sentence and word
anchors come from timings.json (ASR-measured).
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402

FPS = 30
TAIL_PAD = panels.TAIL_PAD
ATEMPO = 0.92

# ---------- fonts (bundled first — the Mac has no /usr/share/fonts) ----
FD = os.path.join(HERE, "fonts")


def F(name, size):
    p = os.path.join(FD, name)
    if not os.path.exists(p):
        p = "/usr/share/fonts/truetype/dejavu/" + name
    return ImageFont.truetype(p, size)


def FB(size):
    return F("DejaVuSans-Bold.ttf", size)


def FR(size):
    return F("DejaVuSans.ttf", size)


# ---------- series palette ---------------------------------------------
BG = (13, 16, 24)
FG = (232, 236, 242)
MUT = (148, 158, 172)
EDGE = (70, 80, 95)
PANEL = (18, 22, 31)
GOLD = (233, 171, 60)
RED = (235, 90, 80)
TEAL = (96, 200, 190)


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return a + (b - a) * u


# ---------- the true kernels -------------------------------------------
def mitchell(B, C, x):
    x = np.abs(np.asarray(x, dtype=np.float64))
    x2, x3 = x * x, x * x * x
    inner = ((12 - 9 * B - 6 * C) * x3 + (-18 + 12 * B + 6 * C) * x2
             + (6 - 2 * B)) / 6.0
    outer = ((-B - 6 * C) * x3 + (6 * B + 30 * C) * x2 + (-12 * B - 48 * C) * x
             + (8 * B + 24 * C)) / 6.0
    return np.where(x < 1, inner, np.where(x < 2, outer, 0.0))


def tent(x):
    return np.maximum(0.0, 1.0 - np.abs(np.asarray(x, dtype=np.float64)))


def kernel_min(B, C):
    xs = np.linspace(0, 2, 801)
    return float(mitchell(B, C, xs).min())


# ---------- separable resampling (normalized weights) -------------------
def _pass(mat, kern, support, factor, axis, down):
    n = mat.shape[axis]
    ks = np.arange(n, dtype=np.float64)
    if down:
        m = n // factor
        idx = (np.arange(m) + 0.5) * factor - 0.5
        d = (idx[:, None] - ks[None, :]) / factor
    else:
        m = n * factor
        idx = (np.arange(m) + 0.5) / factor - 0.5
        d = idx[:, None] - ks[None, :]
    Wm = kern(d)
    Wm[np.abs(d) > support] = 0.0
    wsum = Wm.sum(axis=1, keepdims=True)
    Wm = Wm / np.where(wsum == 0, 1.0, wsum)
    moved = np.moveaxis(mat, axis, 0)
    out = Wm @ moved.reshape(n, -1)
    out = out.reshape((m,) + moved.shape[1:])
    return np.moveaxis(out, 0, axis)


def resize(img, kern, support, factor, down):
    return _pass(_pass(img, kern, support, factor, 1, down),
                 kern, support, factor, 0, down)


def resample1d(sig, kern, support, up=8):
    n = len(sig)
    xs = np.linspace(0, n - 1, (n - 1) * up + 1)
    ks = np.arange(n, dtype=np.float64)
    d = xs[:, None] - ks[None, :]
    Wm = kern(d)
    Wm[np.abs(d) > support] = 0.0
    wsum = Wm.sum(axis=1)
    out = (Wm @ sig) / np.where(wsum == 0, 1.0, wsum)
    return xs, out


# ---------- plates and precomputed resamples ----------------------------
PLATES = os.path.join(HERE, "plates")
facade = np.asarray(Image.open(os.path.join(PLATES, "facade.jpg"))
                    .convert("RGB"), dtype=np.float64) / 255.0
skyline = np.asarray(Image.open(os.path.join(PLATES, "skyline.jpg"))
                     .convert("RGB"), dtype=np.float64) / 255.0
foliage = np.asarray(Image.open(os.path.join(PLATES, "foliage.jpg"))
                     .convert("RGB"), dtype=np.float64) / 255.0

K_MITCH = (lambda B, C: (lambda x: mitchell(B, C, x)))
K_TENT = tent
K_BS = K_MITCH(1.0, 0.0)
K_CR = K_MITCH(0.0, 0.5)
K_MI = K_MITCH(1 / 3, 1 / 3)

# beat 1: facade thumbnail (tent down 6x) and its two reconstructions
FAC_W = 960
fac_small = resize(facade, K_TENT, 1, 6, True)          # 341x192
fac_recon_mi = resize(fac_small, K_MI, 2, 2, False)     # 682x384
fac_recon_tent = resize(fac_small, K_TENT, 1, 2, False)
fac_base = resize(facade, K_TENT, 1, 2, True)           # 1024x576 ref
# full-frame reconstructions from a 5x thumbnail, for beat 1's wipe:
# same framing as the plate itself, so the wipe aligns window for window
fac_small5 = resize(facade, K_TENT, 1, 5, True)         # 409x230
fac_full_mi = resize(fac_small5, K_MI, 2, 5, False)
fac_full_tent = resize(fac_small5, K_TENT, 1, 5, False)

# the rooftop-edge scanline (verified clean tower edge, y=767)
SKY_ROW = 767
EDGE_X = 1660
edge_line = skyline[SKY_ROW, EDGE_X - 34:EDGE_X + 35].mean(axis=1)  # 69 samples
EDGE_LO = float(np.median(edge_line[-10:]))
EDGE_HI = float(np.median(edge_line[:10]))
edge_step = (edge_line - EDGE_LO) / (EDGE_HI - EDGE_LO)

# beat 3: ivy wall shrunk 3x by four kernels + detail measurement
FOL_CROP = foliage[80:1080, 120:1920]
fol_down = {}
for _name, _k, _s in (("bspline", K_BS, 2), ("mitchell", K_MI, 2),
                      ("catmull", K_CR, 2), ("tent", K_TENT, 1)):
    fol_down[_name] = resize(FOL_CROP, _k, _s, 3, True)


def _lap_energy(img):
    g = img.mean(axis=2)
    lap = (np.roll(g, 1, 0) + np.roll(g, -1, 0) + np.roll(g, 1, 1)
           + np.roll(g, -1, 1) - 4 * g)
    return float((lap ** 2).mean())


_fh, _fw = FOL_CROP.shape[:2]
_area_ref = FOL_CROP[:_fh // 3 * 3, :_fw // 3 * 3].reshape(
    _fh // 3, 3, _fw // 3, 3, 3).mean(axis=(1, 3))
_REF_E = _lap_energy(_area_ref)
DETAIL_KEPT = {k: _lap_energy(v) / _REF_E * 100.0
               for k, v in fol_down.items()}


def edge_metrics1d(kern, support):
    """Fast 1D variant (the (B, C) plane's shading only — not quoted)."""
    xs, ys = resample1d(edge_step, kern, support, up=8)
    mid = xs[np.argmin(np.abs(ys - 0.5))]
    near = np.abs(xs - mid) <= 4.5
    win = (np.arange(len(edge_step)) >= 28) & (np.arange(len(edge_step)) <= 41)
    ref_hi = edge_step[win].max()
    ref_lo = edge_step[win].min()
    over = max(0.0, float(ys[near].max()) - ref_hi) * 100
    under = max(0.0, ref_lo - float(ys[near].min())) * 100

    def cross(level):
        s = (ys >= level).astype(int)
        idx = np.where(np.diff(s) != 0)[0]
        return xs[idx[0]] if len(idx) else float("nan")
    return over, under, cross(0.1) - cross(0.9)


# The quoted edge numbers come from the 2D reconstruction itself —
# the same pixels beat 3 displays: the tower-edge crop upscaled 6x,
# profiled along the verified scanline (plate row 767).
_EDGE_CROP_L = skyline[735:805, 1595:1765].mean(axis=2)
_EDGE_ROW = 767 - 735
_EDGE_SRC = _EDGE_CROP_L[_EDGE_ROW]
_EG = np.abs(np.diff(_EDGE_SRC))
_EX = int(np.argmax(_EG))
_EWIN = (np.arange(len(_EDGE_SRC)) >= _EX - 6) & \
        (np.arange(len(_EDGE_SRC)) <= _EX + 7)
_REF_HI = float(_EDGE_SRC[_EWIN].max())
_REF_LO = float(_EDGE_SRC[_EWIN].min())
_SKY_LVL = float(np.median(_EDGE_SRC[_EX - 24:_EX - 12]))
_DARK_LVL = float(np.median(_EDGE_SRC[_EX + 13:_EX + 25]))
_PROF_CACHE = {}


def edge_profile(kern, support, B=None, C=None):
    key = (B, C) if B is not None else id(kern)
    if key in _PROF_CACHE:
        return _PROF_CACHE[key]
    up = resize(_EDGE_CROP_L, kern, support, 6, False)
    prof = up[_EDGE_ROW * 6 + 3]
    xs = (np.arange(len(prof)) + 0.5) / 6 - 0.5
    n = (prof - _DARK_LVL) / (_SKY_LVL - _DARK_LVL)
    _PROF_CACHE[key] = (xs, n)
    return xs, n


def edge_metrics(kern, support, B=None, C=None):
    """Overshoot/undershoot (% of the edge's own range, referenced to
    the source samples' local extrema) and 10-90 width, measured on
    the 2D reconstruction of the rooftop-edge crop."""
    xs, n = edge_profile(kern, support, B, C)
    rng = _SKY_LVL - _DARK_LVL
    prof = n * rng + _DARK_LVL
    near = np.abs(xs - (_EX + 0.5)) <= 4.5
    over = max(0.0, float(prof[near].max()) - _REF_HI) / rng * 100
    under = max(0.0, _REF_LO - float(prof[near].min())) / rng * 100

    def cross(level):
        s = (n >= level).astype(int)
        idx = np.where(np.diff(s) != 0)[0]
        return xs[idx[0]] if len(idx) else float("nan")
    return over, under, cross(0.1) - cross(0.9)


EDGE_M = {"tent": edge_metrics(K_TENT, 1), "bspline": edge_metrics(K_BS, 2),
          "mitchell": edge_metrics(K_MI, 2), "catmull": edge_metrics(K_CR, 2)}

# (B, C) behaviour plane for beat 3: blur width + kernel minimum per cell
PLANE_B = np.linspace(0.0, 1.5, 61)
PLANE_C = np.linspace(-0.25, 1.0, 51)
PLANE_MIN = np.zeros((len(PLANE_C), len(PLANE_B)))
PLANE_WID = np.zeros_like(PLANE_MIN)
for _i, _c in enumerate(PLANE_C):
    for _j, _b in enumerate(PLANE_B):
        PLANE_MIN[_i, _j] = kernel_min(_b, _c)
        PLANE_WID[_i, _j] = edge_metrics1d(K_MITCH(_b, _c), 2)[2]


# ---------- timings ------------------------------------------------------
def seg_dur(i):
    p = os.path.join(HERE, "audio-umbrella", f"beat{i}.mp3")
    d = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
    return d / ATEMPO + TAIL_PAD.get(i, 0.0)


_T = json.load(open(os.path.join(HERE, "timings.json")))
BEATS = _T["beats"]


def sent_win(beat, idx):
    """(start, end) seconds of sentence idx (0-based) in beat (1-based)."""
    b = BEATS[beat - 1]
    return b["sentences"][idx]["start"], b["sentences"][idx]["end"]


def word_onset(beat, sidx, word):
    b = BEATS[beat - 1]
    ws = b["sentences"][sidx]["word_starts"]
    target = panels.DISPLAY[beat - 1]
    sents = panels.split_sentences(target)
    words = sents[sidx].replace("—", " ").split()
    for i, w in enumerate(words):
        if w.strip(".,:;").lower() == word.lower() and i < len(ws):
            return ws[i]
    return ws[0]


# ---------- drawing helpers ----------------------------------------------
def put(img, arr, x, y):
    h, w = arr.shape[:2]
    img.paste(Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8)),
              (int(x), int(y)))


def cover(img_arr, W, H, zoom=1.0, cx=0.5, cy=0.5):
    """Crop img_arr to fill W x H at zoom, centred on (cx, cy)."""
    h, w = img_arr.shape[:2]
    s = max(W / w, H / h) * zoom
    nw, nh = int(w * s), int(h * s)
    im = Image.fromarray((np.clip(img_arr, 0, 1) * 255).astype(np.uint8))
    im = im.resize((nw, nh), Image.LANCZOS)
    x0 = int(min(max(cx * nw - W / 2, 0), nw - W))
    y0 = int(min(max(cy * nh - H / 2, 0), nh - H))
    return np.asarray(im.crop((x0, y0, x0 + W, y0 + H)), dtype=np.float64) / 255.0


def chip(dr, x, y, text, color=FG, size=25, fill=PANEL, anchor="la",
         tcol=None):
    f = FB(size)
    tw = dr.textlength(text, font=f)
    pad = 12
    x0 = x if anchor == "la" else x - tw - 2 * pad
    dr.rounded_rectangle([x0, y, x0 + tw + 2 * pad, y + size + 2 * pad],
                         9, fill=fill, outline=EDGE, width=1)
    dr.text((x0 + pad, y + pad - 2), text, font=f, fill=tcol or color)
    return x0 + tw + 2 * pad


def label(dr, x, y, text, color=MUT, size=22, bold=False, anchor="la"):
    dr.text((x, y), text, font=FB(size) if bold else FR(size),
            fill=color, anchor=anchor)


def draw_kernel(dr, box, kern, support, color=GOLD, width=4, ybase=None,
                fill_neg=False, dots_at=None):
    """Plot kern on box=(x0,y0,x1,y1) with x in [-2.6, 2.6] (or the
    support range), y in [-0.35, 1.12]; zero line marked."""
    x0, y0, x1, y1 = box
    XN, XP = -2.6, 2.6
    YN, YP = -0.35, 1.12

    def px(x):
        return x0 + (x - XN) / (XP - XN) * (x1 - x0)

    def py(y):
        return y0 + (YP - y) / (YP - YN) * (y1 - y0)
    zy = py(0.0)
    dr.line([x0, zy, x1, zy], fill=EDGE, width=1)
    xs = np.linspace(-support, support, 400)
    ys = kern(xs)
    pts = [(px(float(a)), py(float(b))) for a, b in zip(xs, ys)]
    if fill_neg:
        for i in range(len(pts) - 1):
            if ys[i] < 0 or ys[i + 1] < 0:
                dr.line([pts[i][0], zy, pts[i][0], pts[i][1]], fill=RED,
                        width=2)
    dr.line(pts, fill=color, width=width, joint="curve")
    if dots_at is not None:
        for d in dots_at:
            v = float(kern(np.array([d]))[0])
            cxp, cyp = px(d), py(v)
            dr.ellipse([cxp - 5, cyp - 5, cxp + 5, cyp + 5], fill=FG)
    return px, py


# ---------- beat 1: Rebuilding the Picture --------------------------------
def beat1(t, W, H):
    dur = seg_dur(1)
    img = Image.fromarray((cover(facade, W, H, zoom=1.0 + 0.05 * t / dur)
                           * 255).astype(np.uint8)).convert("RGB")
    dr = ImageDraw.Draw(img, "RGBA")
    s1s, s1e = sent_win(1, 0)
    s2s, s2e = sent_win(1, 1)
    s3s, _ = sent_win(1, 2)
    s5s, _ = sent_win(1, 4)
    s6s, _ = sent_win(1, 5)
    # from S3 the background becomes the reconstruction itself, in the
    # plate's own framing (Mitchell, then the tent for S5, then back)
    if t >= s3s - 0.3:
        zoom = 1.0 + 0.05 * t / dur
        top = cover(facade, W, H, zoom=zoom)
        rec_mi = cover(fac_full_mi, W, H, zoom=zoom)
        if t < s5s:
            prog = ease((t - s3s) / max(1.0, (s5s - s3s)))
            if prog >= 1.0:
                top = rec_mi
            else:
                top[:, :int(W * prog)] = rec_mi[:, :int(W * prog)]
        elif t < s6s:
            rec_t = cover(fac_full_tent, W, H, zoom=zoom)
            top = rec_mi * (1 - ease((t - s5s) / 0.8)) + rec_t * ease((t - s5s) / 0.8)
        else:
            rec_t = cover(fac_full_tent, W, H, zoom=zoom)
            top = rec_t * (1 - ease((t - s6s) / 0.8)) + rec_mi * ease((t - s6s) / 0.8)
        img = Image.fromarray((np.clip(top, 0, 1) * 255).astype(np.uint8)).convert("RGB")
        dr = ImageDraw.Draw(img, "RGBA")
    # sample lattice fades in over the facade during S1-S2
    lat = ease((t - s1s - 1.2) / 2.5) * (1 - ease((t - s3s) / 1.5) * 0.85)
    if lat > 0.02:
        step = max(26, W // 44)
        r = max(2, W // 480)
        for gx in range(step // 2, W, step):
            for gy in range(step // 2, H, step):
                dr.ellipse([gx - r, gy - r, gx + r, gy + r],
                           fill=(233, 171, 60, int(200 * lat)))
    # thumbnail card during S2 ("shrunk for a thumbnail")
    if s2s + 0.4 < t < s3s + 0.6:
        u = ease((t - s2s - 0.4) / 1.2) * (1 - ease((t - s3s - 0.1) / 0.5))
        if u > 0.02:
            tw = int(W * 0.30 * u)
            th = int(tw * fac_small.shape[0] / fac_small.shape[1])
            thumb = Image.fromarray(
                (np.clip(fac_small, 0, 1) * 255).astype(np.uint8))
            thumb = thumb.resize((tw, th), Image.NEAREST)
            tx, ty = W - tw - int(W * 0.04), int(H * 0.10)
            dr.rectangle([tx - 3, ty - 3, tx + tw + 3, ty + th + 3],
                         outline=GOLD, width=2)
            img.paste(thumb, (tx, ty))
            label(dr, tx, ty + th + 10, "the samples", GOLD, 22, True)
    # --- the reconstruction strip (S3 on): weighted sum acted out
    if t >= s3s - 0.3:
        strip_h = int(H * 0.34)
        sy = H - strip_h
        dr.rectangle([0, sy, W, H], fill=(10, 13, 20))
        dr.line([0, sy, W, sy], fill=EDGE, width=2)
        if t < s5s:
            prog = ease((t - s3s) / max(1.0, (s5s - s3s)))
            if prog < 1.0:
                dr.line([int(W * prog), 0, int(W * prog), sy],
                        fill=GOLD, width=3)
        # strip content: 25 samples of a facade scanline, kernel moving
        n = 25
        line = facade[420, 300:300 + n * 28:28].mean(axis=1)
        line = line / max(line.max(), 1e-6)
        x0, x1 = int(W * 0.07), int(W * 0.93)
        ytop, ybot = sy + int(strip_h * 0.16), sy + int(strip_h * 0.86)
        span = (s5s - s3s)
        pos = 2.0 + (n - 5.0) * (ease((t - s3s) / span) if t < s5s else 1.0)
        tent_mode = t >= s5s
        kern = (lambda x: tent(x)) if tent_mode else K_MI
        sup = 1 if tent_mode else 2
        xs = np.linspace(pos - 2.6, pos + 2.6, 300)
        ys = kern(xs - pos)

        def px(v):
            return x0 + (v + 0.5) / n * (x1 - x0)

        def py(v):
            return ybot - v * (ybot - ytop)
        dr.line([x0, py(0), x1, py(0)], fill=EDGE, width=1)
        # reconstructed curve so far
        rec_pts = []
        grid = np.linspace(0, n - 1, 220)
        for gx in grid:
            if gx > pos:
                break
            acc = 0.0
            wsum = 0.0
            for k in range(int(np.ceil(gx - sup)), int(np.floor(gx + sup)) + 1):
                if 0 <= k < n:
                    w = float(kern(np.array([gx - k]))[0])
                    acc += w * line[k]
                    wsum += w
            rec_pts.append((px(gx), py(acc / wsum if wsum else 0)))
        if len(rec_pts) > 1:
            dr.line(rec_pts, fill=TEAL, width=3, joint="curve")
        # stems + weights
        for k in range(n):
            w = float(kern(np.array([pos - k]))[0])
            if abs(w) < 0.01:
                continue
            cxp = px(k)
            dr.line([cxp, py(line[k]), cxp, py(w * 1.12)], fill=GOLD, width=2)
        kpts = [(px(v), py(w * 1.12)) for v, w in zip(xs, ys)]
        dr.line(kpts, fill=GOLD, width=3, joint="curve")
        for k in range(n):
            cxp = px(k)
            dr.ellipse([cxp - 5, py(line[k]) - 5, cxp + 5, py(line[k]) + 5],
                       fill=FG, outline=(10, 13, 20), width=2)
        dr.line([px(pos), ytop - 8, px(pos), ybot], fill=(255, 255, 255),
                width=1)
        cap = "Bilinear's tent" if tent_mode else "a weighted sum — the Mitchell kernel"
        label(dr, x0, sy + 8, cap, GOLD if not tent_mode else MUT,
              23, True)
        if t >= s6s:
            chip(dr, int(W * 0.04), int(H * 0.05),
                 "Mitchell & Netravali — 1988", GOLD, 26)
    return img


# ---------- beat 2: Two Knobs ----------------------------------------------
def _bc_track():
    """(time, B, C) keyframes from the ASR anchors."""
    t_bs = word_onset(2, 5, "B-spline")
    t_cr = word_onset(2, 6, "Catmull-Rom")
    t_mi = word_onset(2, 7, "Mitchell")
    return [(0.0, 0.35, 0.15), (t_bs, 0.35, 0.15), (t_bs + 2.4, 1.0, 0.0),
            (t_cr, 1.0, 0.0), (t_cr + 2.4, 0.0, 0.5),
            (t_mi, 0.0, 0.5), (t_mi + 2.4, 1 / 3, 1 / 3),
            (seg_dur(2) + 1.0, 1 / 3, 1 / 3)]


def _bc_at(track, t):
    for i in range(len(track) - 1):
        t0, b0, c0 = track[i]
        t1, b1, c1 = track[i + 1]
        if t0 <= t <= t1:
            u = ease((t - t0) / max(0.01, t1 - t0))
            return lerp(b0, b1, u), lerp(c0, c1, u)
    return track[-1][1], track[-1][2]


def beat2(t, W, H):
    img = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(img, "RGBA")
    B, C = _bc_at(_bc_track(), t)
    kern = K_MITCH(B, C)
    portrait = W < H
    # kernel plot
    if portrait:
        box = (int(W * 0.05), int(H * 0.10), int(W * 0.95), int(H * 0.44))
    else:
        box = (int(W * 0.04), int(H * 0.13), int(W * 0.60), int(H * 0.62))
    dr.rounded_rectangle([box[0] - 14, box[1] - 40, box[2] + 14, box[3] + 14],
                         12, fill=PANEL, outline=EDGE)
    label(dr, box[0], box[1] - 34, "The reconstruction kernel", FG, 24, True)
    fill_neg = kernel_min(B, C) < -0.004
    dots = [-2, -1, 0, 1, 2] if abs(B) < 0.02 else None
    draw_kernel(dr, box, kern, 2, GOLD, 5, fill_neg=fill_neg, dots_at=dots)
    # gauges (right of the plot, or below it in portrait)
    if portrait:
        gx, gy = int(W * 0.07), int(H * 0.50)
        gw = int(W * 0.86)
    else:
        gx, gy = int(W * 0.66), int(H * 0.16)
        gw = int(W * 0.29)
    for gi, (nm, val, mx) in enumerate((("B", B, 1.0), ("C", C, 0.6))):
        y = gy + gi * int(H * 0.11)
        label(dr, gx, y, nm, FG, 30, True)
        bx0, bx1 = gx + int(W * 0.045), gx + gw
        by = y + (14 if not portrait else 20)
        dr.rounded_rectangle([bx0, by, bx1, by + 16], 8, outline=EDGE,
                             fill=(30, 36, 48))
        fx = bx0 + (bx1 - bx0) * min(1.0, val / mx)
        dr.rounded_rectangle([bx0, by, fx, by + 16], 8, fill=GOLD)
        label(dr, bx1 + 10, y, f"{val:.2f}", MUT, 24)
    # demand chips during S1-S4
    demands = ["Symmetric", "Smooth — value and slope",
               "Zero two samples out", "Flat in, flat out"]
    dy = gy + int(H * (0.26 if not portrait else 0.20))
    for i, dtext in enumerate(demands):
        ss, _ = sent_win(2, i)
        if t >= ss + 0.3:
            chip(dr, gx, dy + i * int(H * 0.068), dtext, FG, 22)
    # setting chips
    t_bs = word_onset(2, 5, "B-spline")
    t_cr = word_onset(2, 6, "Catmull-Rom")
    t_mi = word_onset(2, 7, "Mitchell")
    cy = int(H * (0.70 if not portrait else 0.66))
    if t >= t_mi:
        chip(dr, int(W * 0.04), cy, "B = 1/3 · C = 1/3 — Mitchell", GOLD, 27)
    elif t >= t_cr:
        chip(dr, int(W * 0.04), cy, "B = 0 · C = 1/2 — Catmull-Rom", GOLD, 27)
    elif t >= t_bs:
        chip(dr, int(W * 0.04), cy, "B = 1 · C = 0 — Cubic B-spline", GOLD, 27)
    # live edge strip along the bottom: the rooftop profile rebuilt
    # by whatever the knobs currently say
    strip_y = int(H * 0.86) if not portrait else int(H * 0.90)
    xs, ys = resample1d(edge_step, kern, 2, up=8)
    x0, x1 = int(W * 0.07), int(W * 0.93)
    ytop, ybot = strip_y - int(H * 0.055), strip_y + int(H * 0.045)
    dr.line([x0, ytop, x0, ybot], fill=EDGE, width=1)
    pts = [(x0 + (x / (len(edge_step) - 1)) * (x1 - x0),
            ybot - y * (ybot - ytop)) for x, y in zip(xs, ys)]
    dr.line(pts, fill=TEAL, width=3, joint="curve")
    for k, v in enumerate(edge_step):
        cxp = x0 + (k / (len(edge_step) - 1)) * (x1 - x0)
        cyp = ybot - v * (ybot - ytop)
        dr.ellipse([cxp - 3, cyp - 3, cxp + 3, cyp + 3], fill=FG)
    label(dr, x0, ybot + 8, "the rooftop edge, rebuilt by these knobs",
          MUT, 21)
    return img


# ---------- beat 3: Blur or Ring --------------------------------------------
_EDGE_CROP = skyline[700:840, 1560:1760]
_EDGE_UP = {}


def edge_up(name, kern, sup):
    if name not in _EDGE_UP:
        _EDGE_UP[name] = resize(_EDGE_CROP, kern, sup, 4, False)
    return _EDGE_UP[name]


_PLANE_IMG = None


def plane_image():
    global _PLANE_IMG
    if _PLANE_IMG is not None:
        return _PLANE_IMG
    wid = PLANE_WID
    mn = PLANE_MIN
    wn = np.clip((wid - 1.45) / 1.45, 0, 1)
    rn = np.clip((-mn - 0.008) / 0.13, 0, 1)
    img = np.zeros((*wid.shape, 3))
    img[..., 0] = 34 + 30 * wn + 165 * rn
    img[..., 1] = 42 + 42 * wn - 6 * rn
    img[..., 2] = 56 + 62 * wn - 18 * rn
    _PLANE_IMG = np.clip(img / 255.0, 0, 1)[::-1]  # C axis upward
    return _PLANE_IMG


def _profile_graph(dr, box, kern, sup, B=None, C=None):
    x0, y0, x1, y1 = box
    xs, ys = edge_profile(kern, sup, B, C)
    lo = min(-0.06, float(ys.min()) - 0.01)
    hi = 1.08
    src = (_EDGE_SRC - _DARK_LVL) / (_SKY_LVL - _DARK_LVL)

    def px(x):
        return x0 + (x - (_EX - 16)) / 32.0 * (x1 - x0)

    def py(v):
        return y0 + (hi - v) / (hi - lo) * (y1 - y0)
    dr.line([x0, py(0.0), x1, py(0.0)], fill=RED, width=1)
    dr.line([x0, py(1.0), x1, py(1.0)], fill=EDGE, width=1)
    sel = (xs >= _EX - 16) & (xs <= _EX + 16)
    pts = [(px(float(a)), py(float(b))) for a, b in zip(xs[sel], ys[sel])]
    dr.line(pts, fill=TEAL, width=3, joint="curve")
    for k in range(_EX - 16, _EX + 17):
        v = float(src[k])
        dr.ellipse([px(k) - 3, py(v) - 3, px(k) + 3, py(v) + 3], fill=FG)
    return px, py


def beat3(t, W, H):
    portrait = W < H
    img = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(img, "RGBA")
    s2s = word_onset(3, 1, "B-spline")
    s3s = word_onset(3, 2, "Catmull-Rom")
    s4s, _ = sent_win(3, 3)
    s5s = word_onset(3, 4, "line")
    s6s, _ = sent_win(3, 5)
    # photo panels along the top
    if portrait:
        ivy_box = (int(W * 0.04), int(H * 0.03), int(W * 0.96), int(H * 0.20))
        roof_box = (int(W * 0.04), int(H * 0.215), int(W * 0.96), int(H * 0.385))
        stage_y = int(H * 0.41)
    else:
        ivy_box = (int(W * 0.03), int(H * 0.04), int(W * 0.485), int(H * 0.40))
        roof_box = (int(W * 0.515), int(H * 0.04), int(W * 0.97), int(H * 0.40))
        stage_y = int(H * 0.44)

    def panel(box, arr, nearest=False):
        x0, y0, x1, y1 = box
        im = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8))
        im = im.resize((x1 - x0, y1 - y0),
                       Image.NEAREST if nearest else Image.BILINEAR)
        img.paste(im, (x0, y0))
        dr.rectangle([x0, y0, x1, y1], outline=EDGE, width=2)
    ivy = FOL_CROP if t < s2s else fol_down["bspline"]
    panel(ivy_box, ivy if t < s2s else ivy, nearest=t >= s2s)
    roof = _EDGE_CROP if t < s3s else edge_up("catmull", K_CR, 2)
    panel(roof_box, roof)
    label(dr, ivy_box[0] + 8, ivy_box[1] + 8, "the ivy wall, shrunk to a third",
          FG, 21, True)
    label(dr, roof_box[0] + 8, roof_box[1] + 8, "the rooftop edge", FG, 21,
          True)
    if t >= s2s and t < s4s:
        chip(dr, ivy_box[0] + 10, ivy_box[3] - 52,
             f"B-spline: detail kept {DETAIL_KEPT['bspline']:.0f}%", GOLD, 23)
    if t >= s3s and t < s4s:
        chip(dr, roof_box[0] + 10, roof_box[3] - 52,
             f"Catmull-Rom: dips {EDGE_M['catmull'][1]:.1f}% under", RED, 23)
    # stage area
    if t < s4s:
        # mini kernel plots + (from S3) the measured profile
        kb = (int(W * 0.06), stage_y + int(H * 0.06),
              int(W * 0.44), stage_y + int(H * 0.30))
        if t >= s3s:
            draw_kernel(dr, kb, K_CR, 2, GOLD, 4, fill_neg=True)
            label(dr, kb[0], kb[1] - 30, "Catmull-Rom's lobes", MUT, 21)
            gb = (int(W * 0.52), stage_y + int(H * 0.06),
                  int(W * 0.96), stage_y + int(H * 0.30))
            _profile_graph(dr, gb, K_CR, 2)
            label(dr, gb[0], gb[1] - 30,
                  "the edge, rebuilt — red line: darkest sample", MUT, 21)
        elif t >= s2s:
            draw_kernel(dr, kb, K_BS, 2, GOLD, 4)
            label(dr, kb[0], kb[1] - 30, "the B-spline: no negative lobe",
                  MUT, 21)
    else:
        # the (B, C) plane
        mx0, my0 = int(W * 0.07), stage_y + int(H * 0.03)
        mx1, my1 = int(W * (0.93 if t < s6s else 0.60)), int(H * 0.94)
        pim = Image.fromarray(
            (plane_image() * 255).astype(np.uint8)).resize(
            (mx1 - mx0, my1 - my0), Image.BILINEAR)
        img.paste(pim, (mx0, my0))
        dr.rectangle([mx0, my0, mx1, my1], outline=EDGE, width=2)

        def pmap(B, C):
            return (mx0 + B / 1.5 * (mx1 - mx0),
                    my0 + (1.0 - (C + 0.25) / 1.25) * (my1 - my0))
        for (B, C, nm) in ((1.0, 0.0, "B-spline"), (0.0, 0.5, "Catmull-Rom")):
            cxp, cyp = pmap(B, C)
            dr.ellipse([cxp - 5, cyp - 5, cxp + 5, cyp + 5], fill=FG)
            label(dr, cxp + 10, cyp - 12, nm, FG, 20, True)
        label(dr, mx0, my1 + 6, "B →", MUT, 20)
        label(dr, mx0 - 34, my0, "C", MUT, 20, True)
        if t >= s4s and t < s5s:
            chip(dr, mx0, my0 - 44, "nine expert observers", GOLD, 23)
        if t >= s5s:
            p0 = pmap(1.5, -0.25)
            p1 = pmap(0.0, 0.75)
            dr.line([p0, p1], fill=GOLD, width=4)
            chip(dr, mx0, my0 - 44, "B + 2C = 1", GOLD, 25)
        if t >= s6s:
            s6e = sent_win(3, 5)[1]
            u = ease((t - s6s) / max(1.0, (s6e - s6s) * 0.8))
            B = lerp(1.0, 1 / 3, u)
            C = (1 - B) / 2
            cxp, cyp = pmap(B, C)
            dr.ellipse([cxp - 8, cyp - 8, cxp + 8, cyp + 8], fill=GOLD,
                       outline=FG, width=2)
            gb = (int(W * 0.65), stage_y + int(H * 0.06),
                  int(W * 0.96), stage_y + int(H * 0.30))
            kern = K_MITCH(B, C)
            _profile_graph(dr, gb, kern, 2, B, C)
            o, un, wd = edge_metrics(kern, 2, B, C)
            label(dr, gb[0], gb[1] - 30,
                  f"lobes {kernel_min(B, C):+.3f} · width {wd:.2f} · "
                  f"out {max(o, un):.1f}%", FG, 20, True)
            if u > 0.97:
                chip(dr, gb[0], gb[3] + 14, "Mitchell: 1/3, 1/3", GOLD, 24)
    return img


# ---------- beat 4: Where It Lives -------------------------------------------
def _sinc(x):
    x = np.asarray(x, dtype=np.float64)
    out = np.ones_like(x)
    nz = x != 0
    out[nz] = np.sin(np.pi * x[nz]) / (np.pi * x[nz])
    return out


def _lanczos(a, x):
    x = np.asarray(x, dtype=np.float64)
    return np.where(np.abs(x) < a, _sinc(x) * _sinc(x / a), 0.0)


_FAC_UP_MI = None


def fac_up_mi():
    global _FAC_UP_MI
    if _FAC_UP_MI is None:
        crop = fac_small[40:150, 90:250]
        _FAC_UP_MI = resize(crop, K_MI, 2, 6, False)
    return _FAC_UP_MI


def beat4(t, W, H):
    portrait = W < H
    s2s, _ = sent_win(4, 1)
    s3s, _ = sent_win(4, 2)
    s4s, _ = sent_win(4, 3)
    s5s, _ = sent_win(4, 4)
    s6s, _ = sent_win(4, 5)
    if t >= s6s:
        # closing: the reconstruction full-frame; in the strip the
        # cubic morphs toward a rippling windowed sinc — unnamed.
        base = cover(fac_recon_mi, W, H, zoom=1.02)
        img = Image.fromarray((base * 255).astype(np.uint8)).convert("RGB")
        dr = ImageDraw.Draw(img, "RGBA")
        u = ease((t - s6s) / 3.5)
        strip_h = int(H * 0.30)
        sy = H - strip_h
        dr.rectangle([0, sy, W, H], fill=(10, 13, 20))
        dr.line([0, sy, W, sy], fill=EDGE, width=2)
        x0, x1 = int(W * 0.08), int(W * 0.92)
        ytop, ybot = sy + int(strip_h * 0.18), sy + int(strip_h * 0.88)
        xs = np.linspace(-3.4, 3.4, 600)
        ys = (1 - u) * mitchell(1 / 3, 1 / 3, xs) + u * _lanczos(3, xs)

        def px(v):
            return x0 + (v + 3.4) / 6.8 * (x1 - x0)

        def py(v):
            return ybot - (v + 0.22) / 1.34 * (ybot - ytop)
        dr.line([x0, py(0), x1, py(0)], fill=EDGE, width=1)
        pts = [(px(float(a)), py(float(b))) for a, b in zip(xs, ys)]
        dr.line(pts, fill=GOLD, width=4, joint="curve")
        label(dr, x0, sy + 10, "the rival: the perfect curve, cut down to size",
              GOLD, 23, True)
        return img
    img = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(img, "RGBA")
    if t < s2s:
        base = cover(fac_recon_mi, W, H, zoom=1.0 + 0.03 * t / max(1.0, s2s))
        img = Image.fromarray((base * 255).astype(np.uint8)).convert("RGB")
        dr = ImageDraw.Draw(img, "RGBA")
        label(dr, int(W * 0.05), int(H * 0.06), "the family never left",
              FG, 30, True)
        return img
    # three station panels
    if portrait:
        boxes = [(int(W * 0.05), int(H * 0.04) + k * int(H * 0.185),
                  int(W * 0.95), int(H * 0.205) + k * int(H * 0.185))
                 for k in range(3)]
        band_y = int(H * 0.62)
    else:
        boxes = [(int(W * (0.03 + k * 0.325)), int(H * 0.05),
                  int(W * (0.335 + k * 0.325)), int(H * 0.58))
                 for k in range(3)]
        band_y = int(H * 0.64)
    starts = [s2s, s3s, s4s]
    for k, box in enumerate(boxes):
        if t < starts[k]:
            continue
        x0, y0, x1, y1 = box
        dr.rounded_rectangle([x0, y0, x1, y1], 10, fill=PANEL, outline=EDGE)
        if k == 0:
            arr = cover(fac_recon_mi, x1 - x0 - 8, y1 - y0 - 46, cx=0.4)
            put(img, arr, x0 + 4, y0 + 4)
            label(dr, x0 + 12, y1 - 38, "pbrt — B = C = 1/3 default",
                  GOLD, 21, True)
        elif k == 1:
            label(dr, x0 + 16, y0 + 16, "ffmpeg", FG, 26, True)
            label(dr, x0 + 16, y0 + 62, "scale = bicubic", FG, 24)
            label(dr, x0 + 16, y0 + 100, "2-tap cubic BC-spline", MUT, 22)
            label(dr, x0 + 16, y0 + 138, "param0 = B", GOLD, 24, True)
            label(dr, x0 + 16, y0 + 176, "param1 = C", GOLD, 24, True)
        else:
            arr = cover(fac_up_mi(), x1 - x0 - 8, y1 - y0 - 46, cx=0.5)
            put(img, arr, x0 + 4, y0 + 4)
            label(dr, x0 + 12, y1 - 38, "ImageMagick — enlarge default",
                  GOLD, 21, True)
    # S5 band: the texture path's menu + the footprint bill
    if t >= s5s:
        label(dr, int(W * 0.04), band_y, "the texture path's sampler menu:",
              MUT, 22)
        rows = ["Point Sampling", "Bilinear", "Mipmapping", "Trilinear",
                "Anisotropic"]
        for i, r in enumerate(rows):
            y = band_y + 34 + i * 30
            dr.ellipse([int(W * 0.045), y + 8, int(W * 0.045) + 8, y + 16],
                       fill=MUT)
            label(dr, int(W * 0.065), y, r, FG, 22)
        y = band_y + 34 + 5 * 30
        label(dr, int(W * 0.065), y, "Mitchell — not a texture setting",
              (110, 118, 132), 22, True)
        # footprints
        fx = int(W * 0.58)
        label(dr, fx, band_y, "samples read per pixel", MUT, 22)
        for gi, (n, lab) in enumerate(((2, "bilinear — 4"), (4, "Mitchell — 16"))):
            gx = fx + gi * int(W * 0.20)
            gy = band_y + 44
            for a in range(n):
                for b in range(n):
                    cxp = gx + a * 22
                    cyp = gy + b * 22
                    dr.ellipse([cxp, cyp, cxp + 13, cyp + 13],
                               fill=GOLD if gi else TEAL)
            label(dr, gx, gy + n * 22 + 8, lab, FG, 21, True)
    return img


BEATFN = {1: beat1, 2: beat2, 3: beat3, 4: beat4}


def render():
    clips = os.path.join(HERE, "clips")
    os.makedirs(clips, exist_ok=True)
    for i in (1, 2, 3, 4):
        dur = seg_dur(i)
        for (W, Hh, tag) in ((1280, 720, ""), (720, 1280, "-portrait")):
            out = os.path.join(clips, f"beat{i}{tag}.mp4")
            if os.path.exists(out):
                cur = subprocess.run(
                    ["ffprobe", "-v", "error", "-show_entries",
                     "format=duration", "-of", "csv=p=0", out],
                    capture_output=True, text=True).stdout.strip()
                if cur and abs(float(cur) - dur) < 0.35:
                    print(f"skip beat{i}{tag} (duration matches)")
                    continue
            frames = int(dur * FPS)
            cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                   "-s", f"{W}x{Hh}", "-r", str(FPS), "-i", "-",
                   "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                   "-crf", "17", "-preset", "medium", out]
            proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
            for f in range(frames):
                frame = BEATFN[i](f / FPS, W, Hh)
                proc.stdin.write(
                    np.asarray(frame, dtype=np.uint8).tobytes())
            proc.stdin.close()
            proc.wait()
            print(f"wrote {out} ({frames} frames)")


if __name__ == "__main__":
    render()
