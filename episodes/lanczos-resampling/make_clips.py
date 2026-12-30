#!/usr/bin/env python3
"""Animated clips for What is Lanczos Resampling? (Ep103, Filtering).

The sinc is the perfect reconstruction filter and it never ends;
this episode windows it. Every visual is computed from the TRUE
Lanczos kernel (sinc windowed by a stretched sinc, Turkowski,
Graphics Gems 1990) applied to the episode's own photographic
plates:

  beat 1  the facade's scanline grows a sinc copy on every sample
          and their sum redraws the signal; the tent's rebuild is
          set against what the sinc promises; a window frame
          closes over the endless curve.
  beat 2  sinc x window = Lanczos, built on stage; the product
          morphs a = 3 -> a = 2 -> a = 3 with supports and sample
          counts; integer dots prove it passes through the samples.
  beat 3  the ringing tax, measured: the ivy wall shrunk by both
          filters (detail kept, computed), the rooftop edge's
          undershoot (computed) and its clamp, the downscale
          footprint growth 16 -> 144, and the kernels' true
          frequency responses against the ideal rectangle.
  beat 4  where it lives: Ampex 1979, ImageMagick's shrink
          default, FFmpeg's lanczos, mpv and FSR's clamped
          two-lobe approximation on the GPU, the texture unit's
          sampler menu it is absent from, and a filterless shrink
          teeing up aliasing.

Every number on screen is computed in this file from the plates
at render time. Renders 1280x720 landscape and 720x1280 portrait
at 30 fps, one clip per beat, durations from the fitted Umbrella
takes (ffprobe / 0.92 + TAIL_PAD). Anchors from timings.json.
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


def sinc(x):
    return np.sinc(x)


def lanczos(a, x):
    x = np.asarray(x, dtype=np.float64)
    out = np.sinc(x) * np.sinc(x / a)
    return np.where(np.abs(x) < a, out, 0.0)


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

K_TENT = tent
K_L2 = (lambda x: lanczos(2, x))
K_L3 = (lambda x: lanczos(3, x))

# beat 1: facade shrunk 4x (tent), rebuilt by the tent and by Lanczos a=3
fac_small4 = resize(facade, K_TENT, 1, 4, True)          # 512x288
rt_tent = resize(fac_small4, K_TENT, 1, 4, False)
rt_lanc3 = resize(fac_small4, K_L3, 3, 4, False)

# the rooftop-edge scanline (verified clean tower edge, y=767)
SKY_ROW = 767
EDGE_X = 1660
edge_line = skyline[SKY_ROW, EDGE_X - 34:EDGE_X + 35].mean(axis=1)
EDGE_LO = float(np.median(edge_line[-10:]))
EDGE_HI = float(np.median(edge_line[:10]))
edge_step = (edge_line - EDGE_LO) / (EDGE_HI - EDGE_LO)

# beat 3: ivy wall shrunk 3x by the two Lanczos filters + detail kept
FOL_CROP = foliage[80:1080, 120:1920]
fol_down = {"lanc2": resize(FOL_CROP, K_L2, 2, 3, True),
            "lanc3": resize(FOL_CROP, K_L3, 3, 3, True)}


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

# the quoted edge numbers come from the 2D reconstruction itself:
# the tower-edge crop upscaled 6x, profiled along plate row 767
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


def edge_profile(kern, support):
    key = id(kern)
    if key in _PROF_CACHE:
        return _PROF_CACHE[key]
    up = resize(_EDGE_CROP_L, kern, support, 6, False)
    prof = up[_EDGE_ROW * 6 + 3]
    xs = (np.arange(len(prof)) + 0.5) / 6 - 0.5
    n = (prof - _DARK_LVL) / (_SKY_LVL - _DARK_LVL)
    _PROF_CACHE[key] = (xs, n)
    return xs, n


def edge_metrics(kern, support):
    """Overshoot/undershoot (% of the edge's own range, referenced to
    the source samples' local extrema) and 10-90 width, measured on
    the 2D reconstruction of the rooftop-edge crop."""
    xs, n = edge_profile(kern, support)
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


EDGE_M = {"tent": edge_metrics(K_TENT, 1), "lanc2": edge_metrics(K_L2, 2),
          "lanc3": edge_metrics(K_L3, 3)}

# beat 4: the same tower edge upscaled 4x, raw Lanczos a=3 vs the
# output clamped to the 2x2 source neighborhood's own range (the
# anti-ringing clamp FSR's EASU applies)
_EC4 = skyline[735:805, 1595:1765]
edge_raw4 = resize(_EC4, K_L3, 3, 4, False)


def _clamp_local(img, factor):
    """Clip every output pixel to the min/max of the 2x2 source texels
    around its source position (the bilinear footprint)."""
    h, w = img.shape[:2]
    oy = (np.arange(int(h * factor)) + 0.5) / factor - 0.5
    ox = (np.arange(int(w * factor)) + 0.5) / factor - 0.5
    y0 = np.clip(np.floor(oy).astype(int), 0, h - 2)
    x0 = np.clip(np.floor(ox).astype(int), 0, w - 2)
    g = img.mean(axis=2)
    quads = [g[np.ix_(y0 + dy, x0 + dx)] for dy in (0, 1) for dx in (0, 1)]
    lo = np.minimum.reduce(quads)
    hi = np.maximum.reduce(quads)
    return lo, hi


_lo4, _hi4 = _clamp_local(_EC4, 4)
edge_clamped4 = np.clip(edge_raw4, _lo4[..., None], _hi4[..., None])

# beat 3 closer: true frequency responses of the kernels (FFT of the
# finely sampled kernel = its continuous Fourier transform magnitude)
def _freq_response(kern, support):
    n = 32768
    xs = np.linspace(-8, 8, n)
    kv = np.where(np.abs(xs) < support, kern(xs), 0.0)
    dx = xs[1] - xs[0]
    spec = np.abs(np.fft.rfft(kv)) * dx
    freqs = np.fft.rfftfreq(n, dx)
    return freqs, spec / spec[0]


FREQ = {"tent": _freq_response(K_TENT, 1), "lanc2": _freq_response(K_L2, 2),
        "lanc3": _freq_response(K_L3, 3)}

# beat 4 closer: foliage shrunk 6x with no filter (point sampling —
# aliasing) vs Lanczos a=3
fol_lanc6 = resize(FOL_CROP, K_L3, 3, 6, True)
fol_alias6 = FOL_CROP[::6, ::6][:fol_lanc6.shape[0],
                                :fol_lanc6.shape[1]].copy()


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




# ---------- generic curve plot ---------------------------------------------
def plot_curve(dr, box, fn, xr, yr, color=GOLD, width=4, fill_neg=False,
               dots_at=None, alpha_pts=None):
    x0, y0, x1, y1 = box

    def px(x):
        return x0 + (x - xr[0]) / (xr[1] - xr[0]) * (x1 - x0)

    def py(y):
        return y0 + (yr[1] - y) / (yr[1] - yr[0]) * (y1 - y0)
    zy = py(0.0)
    if yr[0] < 0 < yr[1]:
        dr.line([x0, zy, x1, zy], fill=EDGE, width=1)
    xs = np.linspace(xr[0], xr[1], 700)
    ys = fn(xs)
    pts = [(px(float(a)), py(float(b))) for a, b in zip(xs, ys)]
    if fill_neg:
        for i in range(len(pts) - 1):
            if ys[i] < 0 or ys[i + 1] < 0:
                dr.line([pts[i][0], zy, pts[i][0], pts[i][1]], fill=RED,
                        width=2)
    dr.line(pts, fill=color, width=width, joint="curve")
    if dots_at is not None:
        for d in dots_at:
            v = float(fn(np.array([float(d)]))[0])
            cxp, cyp = px(float(d)), py(v)
            dr.ellipse([cxp - 5, cyp - 5, cxp + 5, cyp + 5], fill=FG)
    return px, py



def put_fit(img, arr, x, y, w, h):
    im = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8))
    im = im.resize((int(w), int(h)), Image.LANCZOS)
    img.paste(im, (int(x), int(y)))


SINC = (lambda x: np.sinc(x))
L2 = (lambda x: lanczos(2, x))
L3 = (lambda x: lanczos(3, x))


# ---------- beat 1: The Perfect Curve ---------------------------------------
_FROW = facade[600].mean(axis=1)
_FC = 1000
_fseg = _FROW[_FC - 42:_FC + 43]
_fmin, _fmax = float(_fseg.min()), float(_fseg.max())
FSAMP = (_fseg - _fmin) / (_fmax - _fmin)


def _strip(dr, W, y0, y1, t, a_sinc, a_window):
    """The facade scanline as samples; from a_sinc, a sinc copy rises on
    every sample and their sum draws the signal back; at a_window a
    window bracket closes over the middle."""
    n = len(FSAMP)
    x0, x1 = 0.06 * W, 0.94 * W
    step = (x1 - x0) / (n - 1)
    base = y1
    amp = (y1 - y0) * 0.92

    def Y(v):
        return base - v * amp
    xs = np.linspace(-3.4, 3.4, 340)
    if a_sinc > 0:
        u = ease(a_sinc)
        for i, v in enumerate(FSAMP):
            if i % 2:
                continue
            cx = x0 + i * step
            pts = [(cx + dx * step, Y(v * float(np.sinc(dx)) * 1.0))
                   for dx in xs[::4]]
            dr.line(pts, fill=(120, 96, 40), width=1)
        ssum = np.zeros(1201)
        gx = np.linspace(-3.4, n - 1 + 3.4, 1201)
        for i, v in enumerate(FSAMP):
            ssum += v * np.sinc(gx - i)
        top = int(1201 * u)
        if top > 1:
            pts = [(x0 + g * step, Y(float(v)))
                   for g, v in zip(gx[:top], ssum[:top])]
            dr.line(pts, fill=TEAL, width=3)
    for i, v in enumerate(FSAMP):
        cx = x0 + i * step
        dr.line([cx, base, cx, Y(float(v))], fill=MUT, width=2)
        dr.ellipse([cx - 4, Y(float(v)) - 4, cx + 4, Y(float(v)) + 4],
                   fill=FG)
    if a_window > 0:
        u = ease(a_window)
        cxm = (x0 + x1) / 2
        half = (x1 - x0) * 0.16 * u
        for sx in (cxm - half, cxm + half):
            dr.line([sx, y0 - 6, sx, y1 + 10], fill=GOLD, width=3)
        dr.line([cxm - half, y0 - 6, cxm + half, y0 - 6], fill=GOLD,
                width=3)


def beat1(t, W, H):
    a_s2 = word_onset(1, 1, "sinc")
    a_s3 = sent_win(1, 2)[0]
    a_s4 = word_onset(1, 3, "tent")
    a_s5 = word_onset(1, 4, "never")
    a_s7 = word_onset(1, 6, "window")
    dur = seg_dur(1)
    img = Image.fromarray((cover(facade, W, H) * 255).astype(np.uint8))
    dr = ImageDraw.Draw(img, "RGBA")
    dr.rectangle([0, H * 0.66, W, H], fill=(10, 13, 20, 235))
    if a_s4 <= t < a_s5:
        u = ease(min(1.0, (t - a_s4) / 1.2))
        dr.rectangle([0, 0, W, H], fill=(10, 13, 20, int(235 * u)))
        pw = int(W / 2 - 30)
        ph = int(pw * 9 / 16)
        y0 = int(H * 0.16)
        put_fit(img, rt_tent, 20, y0, pw, ph)
        put_fit(img, facade, W - 20 - pw, y0, pw, ph)
        dr = ImageDraw.Draw(img, "RGBA")
        chip(dr, 36, y0 + ph + 16, "the tent's rebuild", size=24)
        chip(dr, W - 36, y0 + ph + 16, "what the sinc promises", size=24,
             anchor="ra")
        chip(dr, 36, int(H * 0.055),
             "every filter since: a cheaper stand-in", size=25)
    else:
        aw = 0.0
        if t >= a_s7:
            aw = min(1.0, (t - a_s7) / 1.4)
        _strip(dr, W, H * 0.70, H * 0.94, t,
               0.0 if t < a_s2 else min(1.0, (t - a_s2) / 2.6), aw)
        if t >= a_s5:
            chip(dr, 36, int(H * 0.055),
                 "the sinc: exact — and endless", size=25)
            if t >= a_s7:
                chip(dr, W - 36, int(H * 0.055), "it needs a window",
                     size=25, anchor="ra")
    label(dr, 36, 24, panels.TITLES[0], color=FG, size=34, bold=True)
    return img


def beat1_p(t, W, H):
    a_s2 = word_onset(1, 1, "sinc")
    a_s4 = word_onset(1, 3, "tent")
    a_s5 = word_onset(1, 4, "never")
    a_s7 = word_onset(1, 6, "window")
    img = Image.fromarray((cover(facade, W, H) * 255).astype(np.uint8))
    dr = ImageDraw.Draw(img, "RGBA")
    dr.rectangle([0, H * 0.60, W, H], fill=(10, 13, 20, 235))
    if a_s4 <= t < a_s5:
        u = ease(min(1.0, (t - a_s4) / 1.2))
        dr.rectangle([0, 0, W, H], fill=(10, 13, 20, int(235 * u)))
        pw = W - 72
        ph = int(pw * 9 / 16)
        put_fit(img, rt_tent, 36, int(H * 0.10), pw, ph)
        put_fit(img, facade, 36, int(H * 0.10) + ph + 90, pw, ph)
        dr = ImageDraw.Draw(img, "RGBA")
        chip(dr, 36, int(H * 0.10) + ph + 14, "the tent's rebuild",
             size=23)
        chip(dr, 36, int(H * 0.10) + 2 * ph + 104,
             "what the sinc promises", size=23)
    else:
        aw = min(1.0, (t - a_s7) / 1.4) if t >= a_s7 else 0.0
        _strip(dr, W, H * 0.65, H * 0.86, t,
               0.0 if t < a_s2 else min(1.0, (t - a_s2) / 2.6), aw)
        if t >= a_s5:
            chip(dr, 36, int(H * 0.52), "the sinc: exact — and endless",
                 size=23)
    label(dr, 36, 24, panels.TITLES[0], color=FG, size=32, bold=True)
    return img


# ---------- beat 2: Cut Down to Size -----------------------------------------
def _morph(a_from, a_to, u):
    def f(x):
        return (1 - u) * lanczos(a_from, x) + u * lanczos(a_to, x)
    return f


def beat2(t, W, H):
    a_s2 = word_onset(2, 1, "Multiply")
    a_s3 = word_onset(2, 2, "stretch")
    a_s4 = word_onset(2, 3, "two")
    a_s5 = word_onset(2, 4, "three")
    a_s6 = word_onset(2, 5, "Cornelius")
    img = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(img, "RGBA")
    label(dr, 36, 24, panels.TITLES[1], color=FG, size=34, bold=True)
    if t < a_s3:
        bx = (0.07 * W, 0.93 * W)
        plot_curve(dr, (bx[0], H * 0.10, bx[1], H * 0.34),
                   SINC, (-8, 8), (-0.25, 1.1), color=MUT, width=3)
        label(dr, bx[0] + 6, H * 0.115, "the sinc", color=MUT, size=23)
        label(dr, bx[0] - 30, H * 0.40, "×", color=FG, size=34, bold=True)
        win = (lambda x: np.sinc(x / 3.0))
        plot_curve(dr, (bx[0], H * 0.44, bx[1], H * 0.64), win, (-8, 8),
                   (-0.25, 1.1), color=GOLD, width=3)
        label(dr, bx[0] + 6, H * 0.455, "the window — a stretched sinc",
              color=GOLD, size=23)
        if t >= a_s2:
            label(dr, bx[0] - 30, H * 0.70, "=", color=FG, size=34,
                  bold=True)
            u = ease(min(1.0, (t - a_s2) / 1.6))
            plot_curve(dr, (bx[0], H * 0.74, bx[1], H * 0.95), L3,
                       (-8, 8), (-0.25, 1.1), color=TEAL, width=4)
            if u > 0.7:
                label(dr, bx[0] + 6, H * 0.755, "the product: Lanczos",
                      color=TEAL, size=23)
    else:
        if t < a_s4:
            fn, sup = L3, 3.0
            chip_txt = None
        elif t < a_s5:
            u = ease(min(1.0, (t - a_s4) / 2.2))
            fn, sup = _morph(3, 2, u), 3.0 - u
            chip_txt = "a = 2 — 4 samples wide · 16 per pixel" \
                if u > 0.6 else None
        elif t < a_s6:
            u = ease(min(1.0, (t - a_s5) / 2.2))
            fn, sup = _morph(2, 3, u), 2.0 + u
            chip_txt = "a = 3 — 6 samples wide · 36 per pixel" \
                if u > 0.6 else None
        else:
            fn, sup = L3, 3
            chip_txt = None
        box = (0.07 * W, H * 0.16, 0.93 * W, H * 0.78)
        px, py = plot_curve(dr, box, fn, (-4.2, 4.2), (-0.30, 1.12),
                            color=TEAL, width=5, fill_neg=True,
                            dots_at=[-3, -2, -1, 0, 1, 2, 3]
                            if t >= a_s6 else None)
        for gx in (-sup, sup):
            dr.line([px(gx), py(-0.30), px(gx), py(1.12)], fill=EDGE,
                    width=1)
        dr.line([px(-sup), py(1.08), px(sup), py(1.08)], fill=GOLD,
                width=2)
        if chip_txt:
            chip(dr, 36, int(H * 0.84), chip_txt, size=26)
        if t >= a_s6:
            chip(dr, W - 36, int(H * 0.84),
                 "zero at every whole sample but the center", size=24,
                 anchor="ra")
    return img


def beat2_p(t, W, H):
    a_s3 = word_onset(2, 2, "stretch")
    a_s4 = word_onset(2, 3, "two")
    a_s5 = word_onset(2, 4, "three")
    img = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(img, "RGBA")
    label(dr, 36, 24, panels.TITLES[1], color=FG, size=32, bold=True)
    if t < a_s3:
        bx = (0.05 * W, 0.95 * W)
        plot_curve(dr, (bx[0], H * 0.08, bx[1], H * 0.24), SINC, (-8, 8),
                   (-0.25, 1.1), color=MUT, width=3)
        label(dr, bx[0] + 4, H * 0.09, "the sinc", color=MUT, size=21)
        plot_curve(dr, (bx[0], H * 0.30, bx[1], H * 0.46),
                   (lambda x: np.sinc(x / 3.0)), (-8, 8), (-0.25, 1.1),
                   color=GOLD, width=3)
        label(dr, bx[0] + 4, H * 0.31, "the window", color=GOLD, size=21)
        plot_curve(dr, (bx[0], H * 0.52, bx[1], H * 0.68), L3, (-8, 8),
                   (-0.25, 1.1), color=TEAL, width=4)
        label(dr, bx[0] + 4, H * 0.53, "the product: Lanczos", color=TEAL,
              size=21)
    else:
        if t < a_s4:
            fn = L3
            txt = None
        elif t < a_s5:
            u = ease(min(1.0, (t - a_s4) / 2.2))
            fn = _morph(3, 2, u)
            txt = "a = 2 — 4 wide · 16 per pixel" if u > 0.6 else None
        else:
            u = ease(min(1.0, (t - a_s5) / 2.2))
            fn = _morph(2, 3, u)
            txt = "a = 3 — 6 wide · 36 per pixel" if u > 0.6 else None
        plot_curve(dr, (0.05 * W, H * 0.14, 0.95 * W, H * 0.60), fn,
                   (-4.2, 4.2), (-0.30, 1.12), color=TEAL, width=5,
                   fill_neg=True)
        if txt:
            chip(dr, 36, int(H * 0.66), txt, size=23)
    return img


# ---------- beat 3: The Ringing Tax -------------------------------------------
def _profile_plot(dr, box, clamp_u=None):
    xs, n = edge_profile(K_L3, 3)
    sel = np.abs(xs - (_EX + 0.5)) <= 4.5
    xs, n = xs[sel], n[sel]
    x0, y0, x1, y1 = box
    YN, YP = -0.10, 1.10

    def px(x):
        return x0 + (x - xs[0]) / (xs[-1] - xs[0]) * (x1 - x0)

    def py(v):
        return y0 + (YP - v) / (YP - YN) * (y1 - y0)
    lo_n = (_REF_LO - _DARK_LVL) / (_SKY_LVL - _DARK_LVL)
    hi_n = (_REF_HI - _DARK_LVL) / (_SKY_LVL - _DARK_LVL)
    dr.line([x0, py(lo_n), x1, py(lo_n)], fill=MUT, width=1)
    dr.line([x0, py(hi_n), x1, py(hi_n)], fill=MUT, width=1)
    label(dr, x0 + 4, py(hi_n) - 26, "brightest sample read", color=MUT,
          size=19)
    label(dr, x0 + 4, py(lo_n) + 6, "darkest sample read", color=MUT,
          size=19)
    pts = [(px(float(a)), py(float(b))) for a, b in zip(xs, n)]
    if clamp_u is not None:
        nc = np.clip(n, lo_n, hi_n)
        m = (1 - clamp_u) * n + clamp_u * nc
        pts = [(px(float(a)), py(float(b))) for a, b in zip(xs, m)]
    else:
        for i in range(len(pts) - 1):
            if n[i] < lo_n or n[i + 1] < lo_n:
                dr.line([pts[i][0], py(lo_n), pts[i][0], pts[i][1]],
                        fill=RED, width=2)
    dr.line(pts, fill=TEAL, width=4, joint="curve")
    return px, py


def beat3(t, W, H):
    a_s2 = word_onset(3, 1, "ivy")
    a_s3 = word_onset(3, 2, "negative")
    a_s4 = word_onset(3, 3, "ringing")
    a_s5 = word_onset(3, 4, "Shrinking")
    a_s6 = word_onset(3, 5, "ninety")
    img = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(img, "RGBA")
    label(dr, 36, 24, panels.TITLES[2], color=FG, size=34, bold=True)
    if t < a_s2:
        plot_curve(dr, (0.10 * W, H * 0.18, 0.90 * W, H * 0.80), L3,
                   (-4.2, 4.2), (-0.30, 1.12), color=TEAL, width=5,
                   fill_neg=True)
        chip(dr, 36, int(H * 0.86),
             "the negative lobes: the product — and the price", size=25)
    elif t < a_s3:
        cw, chh = fol_down["lanc2"].shape[1], fol_down["lanc2"].shape[0]
        panel = fol_down["lanc3"].copy()
        panel[:, :cw // 2] = fol_down["lanc2"][:, :cw // 2]
        ph = int(H * 0.64)
        pw = int(ph * cw / chh)
        px0 = (W - pw) // 2
        put_fit(img, panel, px0, int(H * 0.13), pw, ph)
        dr = ImageDraw.Draw(img, "RGBA")
        dr.line([px0 + pw // 2, H * 0.13, px0 + pw // 2,
                 H * 0.13 + ph], fill=FG, width=2)
        chip(dr, px0 + 16, int(H * 0.13) + ph + 14,
             f"a = 2 — detail kept {DETAIL_KEPT['lanc2']:.0f}%", size=24)
        chip(dr, px0 + pw - 16, int(H * 0.13) + ph + 14,
             f"a = 3 — detail kept {DETAIL_KEPT['lanc3']:.0f}%", size=24,
             anchor="ra")
    elif t < a_s4:
        _profile_plot(dr, (0.07 * W, H * 0.16, 0.93 * W, H * 0.80))
        chip(dr, 36, int(H * 0.86),
             f"a = 3 dips {EDGE_M['lanc3'][1]:.1f}% under the darkest "
             f"sample it read", size=25)
    elif t < a_s5:
        u = ease(min(1.0, (t - a_s4) / 2.0))
        _profile_plot(dr, (0.07 * W, H * 0.16, 0.93 * W, H * 0.80),
                      clamp_u=u)
        chip(dr, 36, int(H * 0.86),
             "ringing — clamped back into range", size=25)
    elif t < a_s6:
        y0 = H * 0.38
        n_src = 37
        x0, x1 = 0.07 * W, 0.93 * W
        step = (x1 - x0) / (n_src - 1)
        for i in range(n_src):
            cx = x0 + i * step
            dr.ellipse([cx - 4, y0 - 4, cx + 4, y0 + 4], fill=FG)
            if i % 3 == 0:
                dr.line([cx, y0 + 14, cx, y0 + 30], fill=GOLD, width=3)
        xs = np.linspace(-2, 2, 200)
        pts = [(x0 + 18 * step + dx * step,
                y0 - 90 - float(lanczos(2, dx)) * 110) for dx in xs]
        dr.line(pts, fill=TEAL, width=3)
        label(dr, x0 + 5 * step, y0 - 218, "shrunk: the kernel stretches",
              color=MUT, size=22)
        xs3 = np.linspace(-6, 6, 400)
        pts = [(x0 + 18 * step + dx * step,
                y0 + 60 - float(lanczos(2, dx / 3.0)) * 110) for dx in xs3]
        dr.line(pts, fill=GOLD, width=3)
        chip(dr, 36, int(H * 0.78),
             "footprint per output pixel: 16 → 144 samples", size=26)
        gx, gy = 0.80 * W, H * 0.60
        for r in range(4):
            for c in range(4):
                dr.ellipse([gx + c * 16 - 3, gy + r * 16 - 3,
                            gx + c * 16 + 3, gy + r * 16 + 3], fill=TEAL)
        label(dr, gx - 6, gy + 74, "4 × 4", color=MUT, size=20)
        gx2 = gx + 130
        for r in range(12):
            for c in range(12):
                dr.ellipse([gx2 + c * 8 - 2, gy + r * 8 - 2,
                            gx2 + c * 8 + 2, gy + r * 8 + 2], fill=GOLD)
        label(dr, gx2 - 6, gy + 106, "12 × 12", color=MUT, size=20)
    else:
        box = (0.07 * W, H * 0.16, 0.93 * W, H * 0.78)
        x0, y0, x1, y1 = box
        def fx(f):
            return x0 + f / 1.05 * (x1 - x0)

        def fy(v):
            return y0 + (1.12 - v) / 1.12 * (y1 - y0)
        dr.rectangle([fx(0), fy(1.0), fx(0.5), fy(0.0)], outline=EDGE,
                     width=1)
        label(dr, fx(0.5) + 6, y0 + 4, "the ideal filter", color=MUT,
              size=20)
        for name, kern_c in (("tent", MUT), ("lanc2", GOLD),
                             ("lanc3", TEAL)):
            fr, sp = FREQ[name]
            sel = fr <= 1.05
            pts = [(fx(float(a)), fy(float(b)))
                   for a, b in zip(fr[sel], sp[sel])]
            dr.line(pts, fill=kern_c, width=3, joint="curve")
        label(dr, fx(0.06), fy(0.72), "tent", color=MUT, size=21)
        label(dr, fx(0.66), fy(0.60), "a = 2", color=GOLD, size=21)
        label(dr, fx(0.78), fy(0.28), "a = 3", color=TEAL, size=21)
        chip(dr, 36, int(H * 0.84),
             "Turkowski, 1990: a = 3 closest to the ideal shape",
             size=25)
    return img


def beat3_p(t, W, H):
    a_s2 = word_onset(3, 1, "ivy")
    a_s3 = word_onset(3, 2, "negative")
    a_s4 = word_onset(3, 3, "ringing")
    a_s5 = word_onset(3, 4, "Shrinking")
    a_s6 = word_onset(3, 5, "ninety")
    img = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(img, "RGBA")
    label(dr, 36, 24, panels.TITLES[2], color=FG, size=32, bold=True)
    if t < a_s2:
        plot_curve(dr, (0.05 * W, H * 0.10, 0.95 * W, H * 0.42), L3,
                   (-4.2, 4.2), (-0.30, 1.12), color=TEAL, width=5,
                   fill_neg=True)
        chip(dr, 36, int(H * 0.47), "the negative lobes", size=23)
    elif t < a_s3:
        cw, chh = fol_down["lanc2"].shape[1], fol_down["lanc2"].shape[0]
        panel = fol_down["lanc3"].copy()
        panel[:, :cw // 2] = fol_down["lanc2"][:, :cw // 2]
        pw = W - 72
        ph = int(pw * chh / cw)
        put_fit(img, panel, 36, int(H * 0.10), pw, ph)
        dr = ImageDraw.Draw(img, "RGBA")
        chip(dr, 52, int(H * 0.10) + ph + 14,
             f"a = 2 — {DETAIL_KEPT['lanc2']:.0f}% kept", size=22)
        chip(dr, W - 52, int(H * 0.10) + ph + 14,
             f"a = 3 — {DETAIL_KEPT['lanc3']:.0f}%", size=22, anchor="ra")
    elif t < a_s5:
        cu = None
        if t >= a_s4:
            cu = ease(min(1.0, (t - a_s4) / 2.0))
        _profile_plot(dr, (0.05 * W, H * 0.12, 0.95 * W, H * 0.44),
                      clamp_u=cu)
        chip(dr, 36, int(H * 0.49),
             f"a = 3 dips {EDGE_M['lanc3'][1]:.1f}% under" if cu is None
             else "clamped back into range", size=22)
    elif t < a_s6:
        chip(dr, 36, int(H * 0.12),
             "shrunk: the kernel stretches threefold", size=23)
        chip(dr, 36, int(H * 0.20),
             "footprint: 16 → 144 samples", size=25)
    else:
        box = (0.05 * W, H * 0.12, 0.95 * W, H * 0.50)
        x0, y0, x1, y1 = box

        def fx(f):
            return x0 + f / 1.05 * (x1 - x0)

        def fy(v):
            return y0 + (1.12 - v) / 1.12 * (y1 - y0)
        dr.line([fx(0.5), y0, fx(0.5), fy(0)], fill=MUT, width=1)
        for name, kern_c in (("tent", MUT), ("lanc2", GOLD),
                             ("lanc3", TEAL)):
            fr, sp = FREQ[name]
            sel = fr <= 1.05
            pts = [(fx(float(a)), fy(float(b)))
                   for a, b in zip(fr[sel], sp[sel])]
            dr.line(pts, fill=kern_c, width=3, joint="curve")
        chip(dr, 36, int(H * 0.55),
             "Turkowski, 1990: a = 3 closest to ideal", size=22)
    return img


# ---------- beat 4: Where It Lives ----------------------------------------------
def beat4(t, W, H):
    a_s2 = word_onset(4, 1, "Ampex")
    a_s3 = word_onset(4, 2, "ImageMagick")
    a_s4 = sent_win(4, 3)[0]
    a_s5 = word_onset(4, 4, "graphics")
    a_s6 = word_onset(4, 5, "texture")
    a_s8 = word_onset(4, 7, "name")
    img = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(img, "RGBA")
    label(dr, 36, 24, panels.TITLES[3], color=FG, size=34, bold=True)
    pw = int(W * 0.42)
    ph = int(pw * 9 / 16)
    y0 = int(H * 0.15)
    if t < a_s3:
        put_fit(img, rt_lanc3, 36, y0, pw, ph)
        dr = ImageDraw.Draw(img, "RGBA")
        chip(dr, 52, y0 + ph + 16,
             "Ampex, 1979: the best compromise found", size=24)
        label(dr, 52, y0 + ph + 78,
              "of aliasing, sharpness, and minimal ringing", color=MUT,
              size=22)
    elif t < a_s4:
        cw, chh = fol_down["lanc3"].shape[1], fol_down["lanc3"].shape[0]
        p2 = int(W * 0.52)
        put_fit(img, fol_down["lanc3"], W - 36 - p2, y0, p2,
                int(p2 * chh / cw))
        dr = ImageDraw.Draw(img, "RGBA")
        chip(dr, W - 52, y0 + int(p2 * chh / cw) + 16,
             "ImageMagick — the shrink default", size=24, anchor="ra")
    elif t < a_s5:
        x0, y1 = int(W * 0.28), int(H * 0.72)
        dr.rounded_rectangle([x0, y0, W - x0, y1], 14, fill=PANEL,
                             outline=EDGE, width=2)
        label(dr, x0 + 28, y0 + 24, "scale = lanczos", color=FG, size=30,
              bold=True)
        label(dr, x0 + 28, y0 + 76, "sinc windowed sinc", color=MUT,
              size=25)
        label(dr, x0 + 28, y0 + 122, "param0 = 3 — the width, a",
              color=MUT, size=25)
        chip(dr, x0 + 28, y1 + 18, "FFmpeg — offered by name", size=24)
    elif t < a_s6:
        cw = edge_raw4.shape[1]
        chh = edge_raw4.shape[0]
        panel = edge_clamped4.copy()
        panel[:, :cw // 2] = edge_raw4[:, :cw // 2]
        p2 = int(W * 0.52)
        put_fit(img, panel, W - 36 - p2, y0, p2, int(p2 * chh / cw))
        dr = ImageDraw.Draw(img, "RGBA")
        dr.line([W - 36 - p2 + p2 // 2, y0, W - 36 - p2 + p2 // 2,
                 y0 + int(p2 * chh / cw)], fill=FG, width=2)
        chip(dr, W - 52 - p2, y0 + int(p2 * chh / cw) + 16,
             "unclamped — the halo", size=23)
        chip(dr, W - 52, y0 + int(p2 * chh / cw) + 16,
             "clamped — FSR's fix", size=23, anchor="ra")
        chip(dr, 52, y0 + 40, "mpv — a GPU scaler", size=24)
        chip(dr, 52, y0 + 96,
             "FSR 1.0 — a two-lobe approximation", size=24)
    elif t < a_s8:
        rows = ["nearest", "bilinear", "bicubic", "Mitchell", "Lanczos"]
        ry = H * 0.18
        for i, name in enumerate(rows):
            yy = ry + i * H * 0.105
            absent = name == "Lanczos"
            col = (90, 98, 110) if (absent or name == "Mitchell") else MUT
            label(dr, 0.30 * W, yy, name, color=col, size=27, bold=True)
            if name == "Mitchell":
                label(dr, 0.52 * W, yy + 3, "— a texture setting",
                      color=MUT, size=22)
            if absent:
                label(dr, 0.52 * W, yy + 3,
                      "— not a texture setting", color=(90, 98, 110),
                      size=22)
        chip(dr, 36, int(H * 0.80),
             "the texture unit still cannot afford it", size=25)
    else:
        cw, chh = fol_alias6.shape[1], fol_alias6.shape[0]
        u = ease(min(1.0, (t - a_s8) / 2.5))
        panel = fol_lanc6.copy()
        panel[:, :int(cw * (1 - u))] = fol_alias6[:, :int(cw * (1 - u))]
        ph2 = int(H * 0.64)
        pw2 = int(ph2 * cw / chh)
        px0 = (W - pw2) // 2
        put_fit(img, panel, px0, int(H * 0.13), pw2, ph2)
        dr = ImageDraw.Draw(img, "RGBA")
        chip(dr, px0 + 16, int(H * 0.13) + ph2 + 14,
             "shrunk with no filter at all", size=24)
        chip(dr, px0 + pw2 - 16, int(H * 0.13) + ph2 + 14,
             "next: aliasing", size=24, anchor="ra")
    return img


def beat4_p(t, W, H):
    a_s3 = word_onset(4, 2, "ImageMagick")
    a_s4 = sent_win(4, 3)[0]
    a_s5 = word_onset(4, 4, "graphics")
    a_s6 = word_onset(4, 5, "texture")
    a_s8 = word_onset(4, 7, "name")
    img = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(img, "RGBA")
    label(dr, 36, 24, panels.TITLES[3], color=FG, size=32, bold=True)
    pw = W - 72
    ph = int(pw * 9 / 16)
    if t < a_s3:
        put_fit(img, rt_lanc3, 36, int(H * 0.09), pw, ph)
        dr = ImageDraw.Draw(img, "RGBA")
        chip(dr, 36, int(H * 0.09) + ph + 14,
             "Ampex, 1979: the best compromise", size=22)
    elif t < a_s4:
        cw, chh = fol_down["lanc3"].shape[1], fol_down["lanc3"].shape[0]
        put_fit(img, fol_down["lanc3"], 36, int(H * 0.09), pw,
                int(pw * chh / cw))
        dr = ImageDraw.Draw(img, "RGBA")
        chip(dr, 36, int(H * 0.09) + int(pw * chh / cw) + 14,
             "ImageMagick — shrink default", size=22)
    elif t < a_s5:
        y0 = int(H * 0.10)
        dr.rounded_rectangle([36, y0, W - 36, y0 + 190], 14, fill=PANEL,
                             outline=EDGE, width=2)
        label(dr, 60, y0 + 22, "scale = lanczos", color=FG, size=27,
              bold=True)
        label(dr, 60, y0 + 70, "sinc windowed sinc", color=MUT, size=23)
        label(dr, 60, y0 + 112, "param0 = 3 — the width, a", color=MUT,
              size=23)
        chip(dr, 36, y0 + 214, "FFmpeg — offered by name", size=22)
    elif t < a_s6:
        cw = edge_raw4.shape[1]
        chh = edge_raw4.shape[0]
        panel = edge_clamped4.copy()
        panel[:, :cw // 2] = edge_raw4[:, :cw // 2]
        put_fit(img, panel, 36, int(H * 0.09), pw,
                int(pw * chh / cw))
        dr = ImageDraw.Draw(img, "RGBA")
        chip(dr, 36, int(H * 0.09) + int(pw * chh / cw) + 14,
             "left unclamped · right clamped (FSR)", size=21)
        chip(dr, 36, int(H * 0.09) + int(pw * chh / cw) + 62,
             "mpv — a GPU scaler", size=22)
    elif t < a_s8:
        rows = ["nearest", "bilinear", "bicubic", "Mitchell", "Lanczos"]
        for i, name in enumerate(rows):
            yy = H * 0.12 + i * H * 0.062
            col = (90, 98, 110) if name in ("Lanczos", "Mitchell") else MUT
            label(dr, 0.16 * W, yy, name, color=col, size=25, bold=True)
        chip(dr, 36, int(H * 0.50),
             "not a texture setting", size=23)
    else:
        cw, chh = fol_alias6.shape[1], fol_alias6.shape[0]
        u = ease(min(1.0, (t - a_s8) / 2.5))
        panel = fol_lanc6.copy()
        panel[:, :int(cw * (1 - u))] = fol_alias6[:, :int(cw * (1 - u))]
        put_fit(img, panel, 36, int(H * 0.09), pw,
                int(pw * chh / cw))
        dr = ImageDraw.Draw(img, "RGBA")
        chip(dr, 36, int(H * 0.09) + int(pw * chh / cw) + 14,
             "no filter at all — next: aliasing", size=22)
    return img



BEATFN = {1: beat1, 2: beat2, 3: beat3, 4: beat4}
BEATFN_P = {1: beat1_p, 2: beat2_p, 3: beat3_p, 4: beat4_p}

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
                frame = (BEATFN_P if tag else BEATFN)[i](f / FPS, W, Hh)
                proc.stdin.write(
                    np.asarray(frame, dtype=np.uint8).tobytes())
            proc.stdin.close()
            proc.wait()
            print(f"wrote {out} ({frames} frames)")


if __name__ == "__main__":
    render()
