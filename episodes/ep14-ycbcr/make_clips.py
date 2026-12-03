#!/usr/bin/env python3
"""Animated programmatic clips for Episode 14 — What is Y'CbCr / YUV?

Visual standard (owner, Nov 25, 2026): the diagram itself animates — planes
slide apart, matrix cells fill and a sample pixel computes live, the range
band highlights, chroma samples thin out — no Ken Burns. All text is rendered
here programmatically (localizable). Frames: PIL at 30 fps, 10 s per beat,
rendered natively for landscape 1280x720 (clips/beatN.mp4) and portrait
720x1280 (clips/portrait/beatN.mp4). Numbers: BT.601 coefficients and ranges
from the linked Wikipedia YCbCr article (see manifest source-quality note).
Beat 1's separation visual decomposes a real photograph (Wikimedia Commons
toucan, assets/toucan-photo.jpg) into its true BT.601 Y′/Cb/Cr planes.
Ring retirement (owner, Nov 28, 2026): the standard-12 highlight ring —
a detached white rectangle jumping on a hard-coded schedule inside a
10 s clip that looped against a ~35–45 s narration — never actually
followed the sound, in ANY beat of this episode, and is GONE everywhere.
Beat 2 is now a full-length animated derivation timed to ASR word
onsets; beats 3–5 are full-length pages whose emphasis sits ON the
narrated element itself (brightening/glow, never a detached box), also
ASR-timed; beats 1 and 6 keep their staged animation (there the motion
IS the explanation) and never had a ring. Because beats 2–5 now follow
the whole narration, their clips render at full segment length
(audio duration / ATEMPO) instead of the old 10 s loop.
"""
import math
import os
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True)
os.makedirs(os.path.join(CLIPS, "portrait"), exist_ok=True)
BG = (16, 16, 20)
FG = (240, 240, 235)
MUT = (175, 175, 170)
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)
RED = (255, 70, 60)
GRN = (80, 255, 120)
BLU = (90, 140, 255)
CYAN = (90, 200, 255)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FPS = 30
N = 300


def F(p, s):
    return ImageFont.truetype(p, max(10, int(s)))


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def _mix(c1, c2, u):
    """Colour lerp — the emphasis mechanism that replaced the ring
    (Nov 28, 2026): elements brighten toward a target colour; mixing
    toward BG reads as a fade-in on the dark page."""
    u = min(1.0, max(0.0, u))
    return tuple(int(a + (b - a) * u) for a, b in zip(c1, c2))


def _hl(t, t0, t1=None, fade=0.45, tail=0.0):
    """Emphasis envelope for one narration window: eases in at t0,
    eases out at t1 (settling at `tail`), or holds if t1 is None.
    All windows in beats 2–5 are ASR word onsets (segment time)."""
    u = ease((t - t0) / fade)
    if t1 is None:
        return u
    v = ease((t - t1) / fade)
    return u * (1.0 - v) + tail * u * v


# ---------------------------------------------------------------- scene image
def scene_image(w=360, h=240):
    """Synthetic colourful 'photo': sky gradient, sun, hills, red barn."""
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    img = np.zeros((h, w, 3), float)
    sky = yy / (h * 0.62)
    img[:, :, 0] = 90 + 60 * sky
    img[:, :, 1] = 150 + 40 * sky
    img[:, :, 2] = 235 - 60 * sky
    sun = (xx - w * 0.72) ** 2 + (yy - h * 0.22) ** 2 < (h * 0.11) ** 2
    img[sun] = (255, 214, 70)
    hill = yy > h * 0.62 + 26 * np.sin(xx / w * 5.0)
    img[hill] = (52, 140, 62)
    hill2 = yy > h * 0.78 + 18 * np.sin(xx / w * 3.0 + 1.2)
    img[hill2] = (34, 105, 44)
    barn = (xx > w * 0.12) & (xx < w * 0.30) & (yy > h * 0.52) & (yy < h * 0.74)
    img[barn] = (196, 52, 40)
    return Image.fromarray(img.astype(np.uint8))


SCENE = scene_image()
_arr = np.asarray(SCENE).astype(float) / 255.0
YARR = 0.299 * _arr[:, :, 0] + 0.587 * _arr[:, :, 1] + 0.114 * _arr[:, :, 2]
YIMG = Image.fromarray((YARR * 255).astype(np.uint8)).convert("RGB")
_cb = np.clip(128 + (_arr[:, :, 2] - YARR) * 255, 0, 255)
CBIMG = Image.fromarray(np.stack([255 - _cb, 255 - _cb, _cb], -1).astype(np.uint8))
_cr = np.clip(128 + (_arr[:, :, 0] - YARR) * 255, 0, 255)
CRIMG = Image.fromarray(np.stack([_cr, 255 - _cr, 255 - _cr], -1).astype(np.uint8))


# ------------------------------------------------- real-photo decomposition
# Beat 1 (owner note, Nov 26, 2026): the classic YCbCr depiction — one real
# colour photo separating into its Y′ / Cb / Cr planes, prism-style. Planes
# below are the photo's TRUE BT.601 decomposition (from the gamma-encoded
# R′G′B′ values, so Y′ is luma). Cb is visualised on the blue–yellow axis,
# Cr on the red–cyan axis, neutral at mid-grey — the Wikipedia convention.
PHOTO = Image.open(os.path.join(HERE, "assets", "toucan-photo.jpg")).convert("RGB")
_pa = np.asarray(PHOTO).astype(float) / 255.0
_yp = 0.299 * _pa[:, :, 0] + 0.587 * _pa[:, :, 1] + 0.114 * _pa[:, :, 2]
_cbn = np.clip(0.5 - 0.1687 * _pa[:, :, 0] - 0.3313 * _pa[:, :, 1]
               + 0.5 * _pa[:, :, 2], 0, 1)
_crn = np.clip(0.5 + 0.5 * _pa[:, :, 0] - 0.4187 * _pa[:, :, 1]
               - 0.0813 * _pa[:, :, 2], 0, 1)
PHOTO_Y = Image.fromarray((_yp * 255).astype(np.uint8)).convert("RGB")
PHOTO_CB = Image.fromarray(np.stack(
    [(1 - _cbn) * 255, (1 - _cbn) * 255, _cbn * 255], -1).astype(np.uint8))
PHOTO_CR = Image.fromarray(np.stack(
    [_crn * 255, (1 - _crn) * 255, (1 - _crn) * 255], -1).astype(np.uint8))


def _cb_vis(v):
    """Display colour for a normalised Cb value (blue–yellow axis)."""
    return (int((1 - v) * 255), int((1 - v) * 255), int(v * 255))


def _cr_vis(v):
    """Display colour for a normalised Cr value (red–cyan axis)."""
    return (int(v * 255), int((1 - v) * 255), int((1 - v) * 255))


def _gray(v):
    g = int(v * 255)
    return (g, g, g)


# Beat 6 sample data: real pixels swept along the toucan's bill (row 270 of
# the photo). STRIP = the six followed pixels (rgb, Y′, Cb, Cr each);
# PLAN_* = twelve more samples from the same row for the planes' full width.
_SY = 270
STRIP = []
for _x in (440, 472, 504, 536, 568, 600):
    STRIP.append((PHOTO.getpixel((_x, _SY)), _yp[_SY, _x],
                  _cbn[_SY, _x], _crn[_SY, _x]))
_PLANX = [440 + i * 14 for i in range(12)]
PLAN_Y = [_yp[_SY, _x] for _x in _PLANX]
PLAN_CB = [(_cbn[_SY, _PLANX[2 * i]] + _cbn[_SY, _PLANX[2 * i + 1]]) / 2
           for i in range(6)]
PLAN_CR = [(_crn[_SY, _PLANX[2 * i]] + _crn[_SY, _PLANX[2 * i + 1]]) / 2
           for i in range(6)]


# ---------------------------------------------------------------- beat 1
def b1(dr, im, t, W, H):
    """Prism decomposition: the photo sits whole, then its three true
    Y′/Cb/Cr planes slide out from under it in a diagonal cascade —
    one solid splitting into layers (owner inspiration: the classic
    YCbCr.GIF on Wikipedia, Nov 26, 2026)."""
    port = H > W
    # landscape: a sideways fan (each plane ~75% exposed); portrait: a
    # vertical stack. Either way every plane stays readable in full.
    pw = int(W * (0.28 if not port else 0.62))
    ph = int(pw * PHOTO.height / PHOTO.width)
    x0 = int(W * 0.05) if not port else (W - pw) // 2
    y0 = int(H * (0.15 if not port else 0.085))
    dxs = 272 if not port else 0
    dys = 64 if not port else 215
    u = ease((t - 1.6) / 3.6)
    planes = [(PHOTO, "RGB — the photo"), (PHOTO_Y, "Y′ — luma (brightness)"),
              (PHOTO_CB, "Cb — blue difference"), (PHOTO_CR, "Cr — red difference")]
    pos = [(x0 + k * dxs * u, y0 + k * dys * u) for k in range(4)]
    if u > 0.03:  # edges of the 'solid' the stack split from
        (ax, ay), (bx, by) = pos[0], pos[3]
        dr.line([ax, ay + ph, bx, by + ph], fill=MUT, width=2)
        dr.line([ax + pw, ay, bx + pw, by], fill=MUT, width=2)
        dr.line([ax + pw, ay + ph, bx + pw, by + ph], fill=MUT, width=2)
    for k in (3, 2, 1, 0):
        img, lab = planes[k]
        x, y = int(pos[k][0]), int(pos[k][1])
        dr.rectangle([x + 8, y + 10, x + pw + 8, y + ph + 10], fill=(0, 0, 0))
        im.paste(img.resize((pw, ph)), (x, y))
        dr.rectangle([x, y, x + pw, y + ph], outline=(200, 200, 205), width=3)
        if k == 0 or u > 0.55:  # label chip inside the plane's bottom-right
            # (the corner no neighbouring plane ever covers, in either
            # the landscape fan or the portrait stack)
            fnt = F(FB, W * 0.024)
            tw = dr.textlength(lab, font=fnt)
            cy = y + ph - fnt.size - 24
            cx = x + pw - tw - 25
            dr.rectangle([cx - 5, cy, cx + tw + 5, cy + fnt.size + 14],
                         fill=(8, 8, 10))
            dr.text((cx, cy + 5), lab, font=fnt, fill=FG)
    dr.text((int(W * 0.05), int(H * 0.90)),
            "One brightness channel + two colour channels",
            font=F(FB, W * 0.023), fill=ACC_TXT)
    if t > 5.5:
        dr.text((int(W * 0.05), int(H * 0.90) - int(H * 0.07)),
                "JPEG · MPEG · DVB · Blu-ray",
                font=F(FR, W * 0.021), fill=MUT)


# ---------------------------------------------------------------- beat 2
# Beat 2 derivation timeline — ASR word onsets (faster-whisper small.en
# on audio-umbrella/beat2.mp3; segment time = raw / 0.92, Nov 28, 2026):
#   11.59 "Plain Y is luminance" · 16.26 "The primed Y is gamma-encoded"
#   22.04 "In BT.601, it is a weighted sum" · 26.35 "0.299 times red"
#   29.17 "0.587 times green" · 32.39 "0.114 times blue" · the sum
#   resolves 34.55–35.45 (after "blue." at 34.39, before "Cb" at 35.52)
#   35.52 "Cb is the blue-difference signal" · 38.24 "Cr is the
#   red-difference signal" · 41.24 "Green is never stored" · ends 44.77
B2_T = dict(def_y=11.59, def_yp=16.26, weights=22.04,
            onsets=(26.35, 29.17, 32.39), sum0=34.55, sum1=35.45,
            cb=35.52, cr=38.24, close=41.24)
B2_ROWS = [("R′", 0.80, 0.299, RED), ("G′", 0.50, 0.587, GRN),
           ("B′", 0.20, 0.114, BLU)]
B2_YV = 0.299 * 0.80 + 0.587 * 0.50 + 0.114 * 0.20  # 0.555


def _b2_gauge(dr, gx, gy, gw, W, H, chan_lab, chan_val, chan_col,
              name, alpha, grow):
    """One chroma difference gauge: a 0–1 axis with the channel value
    and Y′ marked; an arrow spanning the gap between them IS the
    difference signal (Cb = B′ − Y′, Cr = R′ − Y′). Vertical layout:
    title above, arrow under it, axis, then name+value under each
    marker — every element on its own line."""
    if alpha <= 0:
        return
    ax = _mix(BG, (120, 120, 128), alpha)
    yx = gx + int(gw * B2_YV)
    cx = gx + int(gw * chan_val)
    fsmall = F(FB, W * 0.017)
    # landscape's title font is tall relative to H, so its title and
    # arrow need wider spacing than portrait's (else the arrow strikes
    # through the title's descenders)
    t_off, a_off = (0.062, 0.034) if H > W else (0.075, 0.030)
    dr.text((gx, gy - int(H * t_off)), f"{name} = {chan_lab} − Y′",
            font=F(FB, W * 0.020), fill=_mix(BG, chan_col, alpha))
    # the difference arrow, growing from Y′ toward the channel value
    ay = gy - int(H * a_off)
    ex = yx + (cx - yx) * grow
    acol = _mix(BG, chan_col, alpha)
    dr.line([yx, ay, ex, ay], fill=acol, width=3)
    hd = 7 if cx >= yx else -7
    dr.polygon([(ex, ay), (ex - hd, ay - 4), (ex - hd, ay + 4)], fill=acol)
    # axis + markers
    dr.line([gx, gy, gx + gw, gy], fill=ax, width=2)
    for frac in (0.0, 1.0):
        dr.line([gx + gw * frac, gy - 5, gx + gw * frac, gy + 5],
                fill=ax, width=2)
    dr.line([yx, gy - 9, yx, gy + 9], fill=_mix(BG, FG, alpha), width=3)
    dr.line([cx, gy - 9, cx, gy + 9], fill=_mix(BG, chan_col, alpha), width=3)
    s = f"Y′ {B2_YV:.3f}"
    dr.text((yx - dr.textlength(s, font=fsmall) / 2, gy + 13), s,
            font=fsmall, fill=_mix(BG, FG, alpha))
    s = f"{chan_lab} {chan_val:.2f}"
    dr.text((cx - dr.textlength(s, font=fsmall) / 2, gy + 13), s,
            font=fsmall, fill=_mix(BG, chan_col, alpha))


def b2(dr, im, t, W, H):
    """Luma derived live, following the narration (owner, Nov 28, 2026 —
    replaces the static ring page): the prime distinction lands first,
    then each channel's weighted contribution grows in under its bar as
    its coefficient is spoken, the three contributions slide together
    into the Y′ bar (0.555), and the two chroma differences appear as
    gauges against Y′. No ring anywhere; every stage is ASR-timed
    (B2_T above). The clip renders at full segment length."""
    T = B2_T
    port = H > W
    x0 = int(W * 0.06)
    bx = x0 + int(W * 0.065)
    bw = int(W * 0.50)
    top = int(H * 0.165)
    rh = int(H * 0.080)
    pitch = int(H * 0.165)
    sub_h = int(rh * 0.44)
    lx = bx + bw + 14
    yprime_y = int(H * 0.685)
    su = min(1.0, max(0.0, (t - T["sum0"]) / (T["sum1"] - T["sum0"])))
    slide = ease(min(su / 0.65, 1.0))
    grey = ease((su - 0.5) / 0.5)
    # ---- input bars, values, spoken coefficients, contributions
    cum = 0.0
    for i, (lab, val, wgt, col) in enumerate(B2_ROWS):
        y = top + i * pitch
        o = T["onsets"][i]
        contrib = val * wgt
        dr.text((x0, y + rh * 0.16), lab, font=F(FB, W * 0.028), fill=col)
        dr.rectangle([bx, y, bx + bw, y + rh], outline=(90, 90, 96), width=2)
        dr.rectangle([bx, y, bx + int(bw * val), y + rh], fill=col)
        dr.text((lx, y + rh * 0.14), f"{val:.2f}", font=F(FB, W * 0.024),
                fill=FG)
        a = _hl(t, o, fade=0.35)
        if a > 0:
            cur = (t < T["sum0"] and
                   (i == 2 or t < T["onsets"][i + 1]))
            ccol = (255, 255, 255) if cur else FG
            dr.text((lx + int(W * 0.066), y + rh * 0.14),
                    f"× {wgt:.3f}", font=F(FB, W * 0.024),
                    fill=_mix(BG, ccol, a))
        # contribution: grows under its bar, then slides into the sum
        g = ease((t - o) / 1.1)
        if g > 0:
            sy = y + rh + int(H * 0.018)
            sx = bx
            sw_ = int(bw * contrib * g)
            if slide > 0:
                tx = bx + int(bw * cum)
                sx = sx + (tx - sx) * slide
                sy = sy + (yprime_y - sy) * slide
                sw_ = int(bw * (cum + contrib)) - int(bw * cum)
            hh = sub_h + (rh - sub_h) * slide
            cbase = tuple(int(c * 0.85) for c in col)
            dr.rectangle([sx, sy, sx + sw_, sy + hh],
                         fill=_mix(cbase, (142, 142, 142), grey))
            la = _hl(t, o + 0.8, fade=0.4) * (1 - slide)
            if la > 0:
                dr.text((lx, sy + sub_h * 0.1), f"= {contrib:.4f}",
                        font=F(FB, W * 0.019), fill=_mix(BG, MUT, la))
        cum += contrib
    # ---- why these weights (spoken at "In BT.601, it is a weighted sum")
    a = _hl(t, T["weights"], fade=0.6)
    if a > 0:
        dr.text((x0, int(H * 0.648)),
                "BT.601 — the weights track the eye's brightness "
                "sensitivity: green counts most, blue least",
                font=F(FR, W * 0.019), fill=_mix(BG, MUT, a))
    # ---- the Y′ row: empty question until the contributions land in it
    dr.text((x0, yprime_y + 6), "Y′  =", font=F(FB, W * 0.028), fill=ACC_TXT)
    dr.rectangle([bx, yprime_y, bx + bw, yprime_y + rh],
                 outline=(90, 90, 96), width=2)
    if grey > 0:
        # no solid fill here: the three contribution segments drawn
        # above tile this width exactly and crossfade to this same
        # grey (142 = 255 × 0.555) as `grey` runs — they ARE the bar.
        dr.text((lx, yprime_y + rh * 0.14), f"{B2_YV:.3f}",
                font=F(FB, W * 0.024), fill=_mix(BG, FG, grey))
    # ---- stage A: the prime distinction, as it is spoken
    a = _hl(t, T["def_y"], fade=0.5)
    if a > 0:
        dy = int(H * (0.80 if not port else 0.885))
        dr.text((x0, dy), "Y  = luminance (linear light)",
                font=F(FR, W * 0.022), fill=_mix(BG, MUT, a))
    a = _hl(t, T["def_yp"], fade=0.5)
    if a > 0:
        dy = int(H * (0.80 if not port else 0.885)) + int(H * (0.05 if not port else 0.045))
        dr.text((x0, dy),
                "Y′ = luma (gamma-encoded)  —  the prime is the point:  Y′ ≠ Y",
                font=F(FB, W * 0.022), fill=_mix(BG, ACC_TXT, a))
    # ---- stage D: chroma differences, as gauges against Y′
    if not port:
        _b2_gauge(dr, int(W * 0.695), int(H * 0.30), int(W * 0.255), W, H,
                  "B′", 0.20, BLU, "Cb",
                  _hl(t, T["cb"], fade=0.4), ease((t - T["cb"]) / 0.8))
        _b2_gauge(dr, int(W * 0.695), int(H * 0.50), int(W * 0.255), W, H,
                  "R′", 0.80, RED, "Cr",
                  _hl(t, T["cr"], fade=0.4), ease((t - T["cr"]) / 0.8))
    else:
        _b2_gauge(dr, int(W * 0.06), int(H * 0.84), int(W * 0.40), W, H,
                  "B′", 0.20, BLU, "Cb",
                  _hl(t, T["cb"], fade=0.4), ease((t - T["cb"]) / 0.8))
        _b2_gauge(dr, int(W * 0.53), int(H * 0.84), int(W * 0.40), W, H,
                  "R′", 0.80, RED, "Cr",
                  _hl(t, T["cr"], fade=0.4), ease((t - T["cr"]) / 0.8))
    # ---- closing line, on "Green is never stored"
    a = _hl(t, T["close"], fade=0.5)
    if a > 0:
        dr.text((x0, int(H * (0.925 if not port else 0.965))),
                "Cb = blue-difference · Cr = red-difference · green by subtraction",
                font=F(FR, W * 0.020), fill=_mix(BG, FG, a))


# ---------------------------------------------------------------- beat 3
MAT = [[0.299, 0.587, 0.114], [-0.169, -0.331, 0.500], [0.500, -0.419, -0.081]]
INP = [0.80, 0.50, 0.20]
OUTV = [sum(MAT[r][c] * INP[c] for c in range(3)) for r in range(3)]


def b3(dr, im, t, W, H):
    # Emphasis sits ON the narrated element (ring retired Nov 28, 2026),
    # timed to ASR word onsets (segment time): 2.98 "Multiply the RGB
    # pixel by a 3×3 matrix" · 7.37 "out come Y, Cb and Cr" · 11.33 "The
    # first row is those luma weights" · 21.65 "The other rows mix the
    # channels" · 25.78 "Going back uses the inverse matrix" · 28.67
    # "the coefficients come from the primaries". All content is on
    # screen from frame 1; only brightness moves.
    e_in = _hl(t, 2.98, 7.37)
    e_out = _hl(t, 7.37, 11.33)
    e_row = [_hl(t, 11.33, 21.65), _hl(t, 21.65, 25.78), _hl(t, 21.65, 25.78)]
    e_c1 = _hl(t, 25.78, 28.67, tail=0.55)
    e_c2 = _hl(t, 28.67)
    port = H > W
    cs = int(W * (0.105 if not port else 0.15))
    mx = int(W * (0.36 if not port else 0.28))
    my = int(H * (0.26 if not port else 0.22))
    # input vector
    ix = int(W * 0.08)
    for r, (lab, v, col) in enumerate(
            [("R′", INP[0], RED), ("G′", INP[1], GRN), ("B′", INP[2], BLU)]):
        y = my + r * cs
        dr.rectangle([ix, y, ix + cs, y + cs], outline=col,
                     width=3 + round(2 * e_in))
        dr.text((ix + cs * 0.14, y + cs * 0.30), f"{v:.2f}", font=F(FB, W * 0.022),
                fill=_mix(FG, (255, 255, 255), e_in))
        dr.text((ix, y - int(cs * 0.42)), lab, font=F(FB, W * 0.020), fill=col)
    dr.text((ix + cs + int(W * 0.015), my + cs), "×", font=F(FB, W * 0.034),
            fill=_mix(FG, (255, 255, 255), e_in))
    # matrix: all nine cells from frame 1; the narrated row warms up
    for r in range(3):
        for c in range(3):
            x = mx + c * cs
            y = my + r * cs
            dr.rectangle([x, y, x + cs, y + cs],
                         fill=_mix((34, 34, 42), (74, 60, 28), e_row[r]),
                         outline=_mix((110, 110, 118), ACC, e_row[r]), width=2)
            s = f"{MAT[r][c]:.3f}".replace("0.", ".")
            fnt = F(FB, W * 0.020)
            tw = dr.textlength(s, font=fnt)
            base = ACC_TXT if r == 0 else FG
            dr.text((x + (cs - tw) / 2, y + cs * 0.32), s, font=fnt,
                    fill=_mix(base, (255, 255, 255), e_row[r]))
    dr.text((mx, my - int(cs * 0.42)), "BT.601 matrix", font=F(FB, W * 0.020), fill=MUT)
    # output vector at its final values, from frame 1
    ox = mx + 3 * cs + int(W * 0.045)
    dr.text((ox - int(W * 0.035), my + cs), "=", font=F(FB, W * 0.034),
            fill=_mix(FG, (255, 255, 255), e_out))
    for r, (lab, col) in enumerate([("Y′", ACC), ("Cb", BLU), ("Cr", RED)]):
        y = my + r * cs
        dr.rectangle([ox, y, ox + cs, y + cs], outline=col,
                     width=3 + round(2 * e_out))
        v = OUTV[r]
        s = f"{v:+.2f}" if r else f"{v:.2f}"
        fnt = F(FB, W * 0.020)
        tw = dr.textlength(s, font=fnt)
        dr.text((ox + (cs - tw) / 2, y + cs * 0.32), s, font=fnt,
                fill=_mix(FG, (255, 255, 255), e_out))
        dr.text((ox + cs + 8, y + cs * 0.30), lab, font=F(FB, W * 0.020), fill=col)
    yb = int(H * 0.82)
    dr.text((int(W * 0.07), yb), "Back again: the inverse matrix",
            font=F(FB, W * 0.023), fill=_mix(FG, (255, 255, 255), e_c1))
    dr.text((int(W * 0.07), yb + int(H * 0.06)),
            "Coefficients come from the primaries — 601 · 709 · 2020 must match",
            font=F(FR, W * 0.021), fill=_mix(MUT, FG, e_c2))


# ---------------------------------------------------------------- beat 4
def b4(dr, im, t, W, H):
    """Range rulers. Label layout fixed Nov 26, 2026 (owner screenshot):
    each row carries ONLY its own endpoint ticks (luma 0/16/235/255,
    chroma 0/16/240/255, full 0/255) so 235 and 240 can never collide,
    and the footroom/headroom line gets its own clear band between the
    luma ticks and the chroma label."""
    x0, x1 = int(W * 0.07), int(W * 0.93)
    bh = int(H * 0.09)
    # Emphasis ON the narrated ruler (ring retired Nov 28, 2026), timed
    # to ASR word onsets (segment time): 1.98 "In limited range… luma
    # uses only code values 16 to 235" · 10.30 "chroma uses 16 to 240" ·
    # 14.06 "The values below and above are headroom and footroom" ·
    # 22.35 "Full range uses everything" · 27.22 "If a player reads
    # limited as full…". The narrated ruler runs at full brightness
    # with a heavier range box; the others sit at 74% — all present,
    # all readable, nothing withheld.
    e_lim = _hl(t, 1.98, 10.30)
    e_chr = _hl(t, 10.30, 14.06)
    e_foot = _hl(t, 14.06, 22.35)
    e_full = _hl(t, 22.35, 27.22)
    e_warn = _hl(t, 27.22)
    dim = 0.74 + 0.26 * (1 - ease((t - 1.98) / 0.45))

    def lvl(own):
        return dim + (1 - dim) * own

    def ruler(y, hi_lo, hi_hi, label, col, ticks, own, lab_col=None):
        lv = lvl(own)
        for px in range(x0, x1):
            v = int(255 * (px - x0) / (x1 - x0) * lv)
            dr.line([px, y, px, y + bh], fill=(v, v, v))
        dr.rectangle([x0, y, x1, y + bh], outline=(120, 120, 128), width=2)
        hx0 = x0 + (x1 - x0) * hi_lo / 255
        hx1 = x0 + (x1 - x0) * hi_hi / 255
        dr.rectangle([hx0, y - 10, hx1, y + bh + 10], outline=col,
                     width=5 + round(4 * own))
        dr.text((x0, y - int(H * 0.068)), label, font=F(FB, W * 0.023),
                fill=_mix(lab_col if lab_col is not None else col, (255, 255, 255), own * 0.55))
        fnt = F(FR, W * 0.018)
        for val in ticks:
            tx = x0 + (x1 - x0) * val / 255
            dr.line([tx, y + bh + 10, tx, y + bh + 20], fill=FG, width=2)
            s = str(val)
            dr.text((tx - dr.textlength(s, font=fnt) / 2, y + bh + 24),
                    s, font=fnt, fill=MUT)

    # All three rulers, the footroom line and the closing warning are
    # present from frame 1, and the luma highlight box sits at its final
    # 16–235 from frame 1 instead of shrinking in from the full range.
    # The ruler() label layout above is untouched (Nov 26 tick fix).
    ruler(int(H * 0.19), 16, 235, "LIMITED  (“TV”)  —  luma 16–235", ACC,
          (0, 16, 235, 255), e_lim, lab_col=ACC_TXT)
    dr.text((x0, int(H * 0.385)),
            "Footroom 0–15  ·  headroom 236–255  —  room for overshoot",
            font=F(FR, W * 0.020), fill=_mix(MUT, FG, e_foot))
    ruler(int(H * 0.52), 16, 240, "Chroma 16–240", CYAN,
          (0, 16, 240, 255), e_chr)
    ruler(int(H * 0.765), 0, 255, "FULL  —  0–255, everything", GRN,
          (0, 255), e_full)
    dr.text((x0, int(H * 0.93)),
            "Read it wrong → washed out, or shadows crushed to black",
            font=F(FB, W * 0.022), fill=_mix(RED, (255, 150, 140), e_warn))


# ---------------------------------------------------------------- beat 5
def b5(dr, im, t, W, H):
    """Chroma subsampling. All three modes are on screen from frame 1
    as three panels — the comparison IS the content (the old clip
    cycled 4:4:4 → 4:2:2 → 4:2:0 in a single grid, so each mode
    vanished as the next arrived). Emphasis sits ON the narrated panel
    (ring retired Nov 28, 2026): the spoken mode runs at full
    brightness while the other two sit dimmed, timed to ASR word
    onsets (segment time): 17.52 "4:4:4 keeps full color" · 21.89
    "4:2:2 keeps half" · 26.52 "4:2:0 keeps only a quarter" · 30.35
    "The edges stay sharp" (all panels back to full). Cell rendering
    is the old one, smaller: colour cell, white luma dot at every
    pixel, orange chroma dot where a chroma sample lives."""
    port = H > W
    cols, rows = 8, 4
    hues = [(214, 84, 60), (240, 178, 60), (120, 200, 80), (70, 170, 220),
            (150, 110, 220), (230, 110, 170), (90, 200, 170), (200, 200, 210)]
    modes = [(0, "4:4:4", 32), (1, "4:2:2", 16), (2, "4:2:0", 8)]
    if not port:
        cw = ch = 44
        gap = 5
        tops = [int(H * 0.19)] * 3
        lefts = [45 + i * 404 for i in range(3)]
        count_dy, grid_dy = int(H * 0.068), int(H * 0.125)
        legend_y = int(H * 0.635)
        legend_x = 45
    else:
        cw = ch = 54
        gap = 5
        tops = [int(H * 0.145) + i * int(H * 0.244) for i in range(3)]
        lefts = [(W - (cols * (cw + gap) - gap)) // 2] * 3
        count_dy, grid_dy = int(H * 0.031), int(H * 0.048)
        legend_y = int(H * 0.878)
        legend_x = lefts[0]
    grid_w = cols * (cw + gap) - gap
    grid_h = rows * (ch + gap) - gap
    # on-element emphasis: during the mode walk the two unspoken panels
    # dim toward the background; before it and at the closing line all
    # three are at full brightness
    emph = ease((t - 17.52) / 0.4) * (1 - ease((t - 30.35) / 0.4))
    hls = [_hl(t, 17.52, 21.89), _hl(t, 21.89, 26.52), _hl(t, 26.52, 30.35)]
    dims = [0.5 * emph * (1 - h) for h in hls]
    for (mode, lab, cnt), px, py, dim in zip(modes, lefts, tops, dims):
        dr.text((px, py), lab, font=F(FB, W * (0.034 if not port else 0.046)),
                fill=_mix(ACC_TXT, MUT, dim))
        dr.text((px, py + count_dy), f"{cnt} chroma samples per 32 pixels",
                font=F(FR, W * (0.019 if port else 0.016)),
                fill=_mix(MUT, BG, dim * 0.5))
        gy = py + grid_dy
        for r in range(rows):
            for c in range(cols):
                x, y = px + c * (cw + gap), gy + r * (ch + gap)
                base = hues[(r * cols + c) % len(hues)]
                grey = int(0.299 * base[0] + 0.587 * base[1] + 0.114 * base[2])
                dr.rectangle([x, y, x + cw, y + ch], fill=_mix(base, BG, dim),
                             outline=(20, 20, 24), width=1)
                # luma dot: every pixel, always
                d1 = max(6, cw // 5)
                dr.ellipse([x + 4, y + 4, x + 4 + d1, y + 4 + d1],
                           fill=_mix((245, 245, 245), BG, dim * 0.7))
                has = (mode == 0) or (mode == 1 and c % 2 == 0) or \
                      (mode == 2 and c % 2 == 0 and r % 2 == 0)
                d2 = max(9, cw // 3)
                if has:
                    dr.ellipse([x + cw - 4 - d2, y + ch - 4 - d2,
                                x + cw - 4, y + ch - 4],
                               fill=_mix(ACC, BG, dim * 0.7),
                               outline=(0, 0, 0), width=2)
                else:
                    mix = tuple(int(base[i] * 0.45 + grey * 0.55) for i in range(3))
                    dr.rectangle([x + cw - 4 - d2, y + ch - 4 - d2,
                                  x + cw - 4, y + ch - 4],
                                 outline=_mix(mix, BG, dim), width=2)
    fleg = F(FR, W * 0.021)
    s1 = "○ Luma: every pixel"
    dr.text((legend_x, legend_y), s1, font=fleg, fill=FG)
    dr.text((legend_x + dr.textlength(s1, font=fleg) + int(W * 0.03), legend_y),
            "● chroma sample", font=fleg, fill=ACC)
    dr.text((int(W * 0.06), int(H * 0.90)),
            "Eyes resolve brightness detail far better than colour detail",
            font=F(FB, W * 0.022), fill=_mix(FG, MUT, 0.55 * emph))


# ---------------------------------------------------------------- beat 6
def b6(dr, im, t, W, H):
    """Memory order, drawn as the FINAL settled layout from frame 1
    (owner, Nov 28, 2026: the packed→planar cell-flight animation
    looped against the narration, so a Cr cell sat mid-flight over
    the "Planar" heading in his grab — "show the image or dont").
    Owner rule from this: an animation that loops without adding
    information gets cut to the still image. So: six real pixels from
    the photo, the PACKED interleaved row, and the three PLANAR
    arrays (12 Y′ / 6 Cb / 6 Cr) — complete, in place, for the whole
    beat. No flights, no waves, no time dependence at all."""
    port = H > W
    x0 = int(W * 0.07)
    gap = 5
    if not port:
        sw, sh = int(W * 0.070), 64
        strip_y = int(H * 0.155)
        pack_lab_y, pack_y = int(H * 0.30), int(H * 0.345)
        cw, chh = int(W * 0.048), 56
        plan_lab_y = int(H * 0.475)
        row_y = [int(H * f) for f in (0.525, 0.630, 0.735)]
        close_y = (int(H * 0.86), int(H * 0.915))
    else:
        sw, sh = int(W * 0.115), 72
        strip_y = int(H * 0.10)
        pack_lab_y, pack_y = int(H * 0.20), int(H * 0.24)
        cw, chh = int(W * 0.062), 52
        plan_lab_y = int(H * 0.33)
        row_y = [int(H * f) for f in (0.40, 0.49, 0.58)]
        close_y = (int(H * 0.70), int(H * 0.755))

    def cell(x, y, w, h, col, lab=None):
        dr.rectangle([x, y, x + w, y + h], fill=col,
                     outline=(15, 15, 18), width=1)
        if lab:
            fnt = F(FB, W * 0.016)
            tw = dr.textlength(lab, font=fnt)
            dr.text((x + (w - tw) / 2, y + h * 0.34), lab, font=fnt,
                    fill=(10, 10, 12))

    # ---- the source strip: six real pixels, in read order
    dr.text((x0, strip_y - int(H * (0.052 if not port else 0.040))),
            "Six pixels from the photo, in read order",
            font=F(FB, W * 0.023), fill=FG)
    for k, (rgb, yv, cbv, crv) in enumerate(STRIP):
        x = x0 + k * (sw + gap)
        dr.rectangle([x, strip_y, x + sw, strip_y + sh], fill=rgb,
                     outline=(200, 200, 205), width=2)

    # ---- packed: one array, components interleaved (complete)
    PACK = []
    for j in range(3):
        a, b = STRIP[2 * j], STRIP[2 * j + 1]
        PACK += [("Y′", _gray(a[1])),
                 ("Cb", _cb_vis((a[2] + b[2]) / 2)),
                 ("Y′", _gray(b[1])),
                 ("Cr", _cr_vis((a[3] + b[3]) / 2))]
    dr.text((x0, pack_lab_y), "Packed — one array, components interleaved",
            font=F(FB, W * 0.023), fill=FG)
    for i, (lab, col) in enumerate(PACK):
        cell(x0 + i * (cw + gap), pack_y, cw, chh, col, lab)

    # ---- planar: one array per component (complete)
    dr.text((x0, plan_lab_y), "Planar — one array per component",
            font=F(FB, W * 0.023), fill=FG)
    rows = [("Y′ plane", [_gray(v) for v in PLAN_Y], "Y′"),
            ("Cb plane", [_cb_vis(v) for v in PLAN_CB], "Cb"),
            ("Cr plane", [_cr_vis(v) for v in PLAN_CR], "Cr")]
    for j, (lab, cols, cell_lab) in enumerate(rows):
        yy = row_y[j]
        if port:
            dr.text((x0, yy - int(H * 0.030)), lab,
                    font=F(FB, W * 0.019), fill=FG)
        else:
            dr.text((x0 + len(cols) * (cw + gap) + 9, yy + chh * 0.28),
                    lab, font=F(FB, W * 0.019), fill=FG)
        for k, col in enumerate(cols):
            cell(x0 + k * (cw + gap), yy, cw, chh, col, cell_lab)
    dr.text((x0, close_y[0]), "YUV420 planar — the most common video layout",
            font=F(FB, W * 0.024), fill=ACC_TXT)
    dr.text((x0, close_y[1]),
            "“YUV” strictly = analog PAL · FourCC codes kill the ambiguity",
            font=F(FR, W * 0.020), fill=MUT)


BEATS = [b1, b2, b3, b4, b5, b6]
ATEMPO = 0.92  # must match build_umbrella.py


# build_umbrella.py TAIL_PAD, mirrored: those beats' segments run
# this much longer than the fitted narration (join tail room). The
# clip must cover the PADDED segment length, or loop_fc takes its
# xfade loop path and the page crossfades back to its first frame
# during the tail — for beat 2 that is the empty start page.
TAIL_PAD = {2: 0.700, 4: 0.466, 5: 0.361}


def beat_frames(idx):
    """Frame count for one beat's clip. Beat 1 keeps its 10 s staged
    loop (its motion is the demonstration) and beat 6 renders the
    same 10 s of identical frames (static final layout since Nov 28,
    2026); the build loops both. Beats 2–5 follow their whole
    narration since the Nov 28, 2026 ring retirement, so they render
    at full padded segment length (narration duration / ATEMPO +
    TAIL_PAD); the build's loop_fc then passes them through unlooped
    and trims to the exact segment. Past the narration's end each
    page simply holds its settled final state."""
    if idx in (1, 6):
        return N
    p = os.path.join(HERE, "audio-umbrella", f"beat{idx}.mp3")
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "csv=p=0", p],
                         capture_output=True, text=True)
    seg = float(out.stdout.strip()) / ATEMPO + TAIL_PAD.get(idx, 0.0)
    return int(seg * FPS) + 2


def render(idx, W, H, outdir):
    fd = os.path.join(FRAMES, f"{'port' if H > W else 'land'}-beat{idx}")
    if os.path.isdir(fd):  # no stale frames from a shorter earlier render
        for f in os.listdir(fd):
            os.remove(os.path.join(fd, f))
    os.makedirs(fd, exist_ok=True)
    for k in range(beat_frames(idx)):
        t = k / FPS
        im = Image.new("RGB", (W, H), BG)
        dr = ImageDraw.Draw(im)
        BEATS[idx - 1](dr, im, t, W, H)
        im.save(os.path.join(fd, f"{k:03d}.png"))
    out = os.path.join(outdir, f"beat{idx}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(fd, "%03d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("clip", out)


if __name__ == "__main__":
    for i in range(1, 7):
        render(i, 1280, 720, CLIPS)
    for i in range(1, 7):
        render(i, 720, 1280, os.path.join(CLIPS, "portrait"))
    print("all animated clips done")
