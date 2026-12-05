#!/usr/bin/env python3
"""Animated programmatic clips for Episode 11 — What is YCbCr?

(Split Dec 4, 2026: the combined Y'CbCr episode's beats 3–6 moved to
Episode 12, ep12-ycbcr-matrix; this folder keeps beat 1, a NEW origins
beat 2 (b_orig — the analog-TV roots, a staged broadcast diagram
phased to the narration), and the old beat 2 as beat 3.)
Restructure (Dec 4, 2026): the old beat 2 (weighted sum) LEFT this
episode — its "why the weights" folded into Episode 12's matrix beat
opening — and beat 3 is now b_save, the NEW remap-saving close. The
old b2/b3–b6 functions remain below as dead code from the combined
episode; BEATS wires only b1, b_orig, b_save.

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
LINE = (120, 120, 128)
WHITE = (255, 255, 255)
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
    if port:
        # Portrait re-pack (owner, Dec 3, 2026): the old stack started
        # at y=109 (top plane running under the persistent banner)
        # and ended at ~1051 (last plane inside the caption box).
        # Narrower planes on a tighter cascade keep the whole stack
        # inside the clear band, 182..779.
        pw = 400
        ph = int(pw * PHOTO.height / PHOTO.width)
        x0 = (W - pw) // 2
        y0, dys = 182, 110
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
    # The formats line is drawn on EVERY frame (owner fix, Dec 5, 2026).
    # This clip is a 10 s staged loop (build loop period ≈9.2 s after
    # the join crossfades), and the narration's format list — "...in
    # JPEG, MPEG, DVB, and Blu-ray", segment ≈11.3–15.6 s — falls in
    # the SECOND loop pass, at clip times ≈1.3–6.8 s. The old t > 5.5
    # gate therefore hid the line for exactly the seconds the names
    # are spoken (audited hole: final-cut ≈19.8–24.9 s). No clip-time
    # window can cover the list in loop 2 without also covering the
    # whole loop, so — like the line directly beneath it — the
    # formats line is simply always on screen. Position, font and
    # colour unchanged; nothing else in the beat moves.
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
    wts_y = int(H * 0.648)
    if port:
        # Portrait re-pack (owner, Dec 3, 2026): the Y′ row sat at
        # 877..979 — inside the burned-caption box, which covered it.
        # Tighter pitch puts the channel rows at 189/357/525 and the
        # Y′ bar at 736..832, clear of the caption zone; the weights
        # line moves up to 700 with them.
        top, pitch, rh = 189, 168, 96
        sub_h = int(rh * 0.44)
        yprime_y, wts_y = 736, 700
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
        dr.text((x0, wts_y),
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


# ------------------------------------------------- remap-beat assets
# Beat 3, "the remap is the saving" (NEW, Dec 4, 2026): the photo's
# three channels as three near-identical brightness pictures (the
# redundancy), the remap into full-detail Y′ + coarse Cb/Cr, an honest
# round trip (chroma subsampled 2x2, then inverted back to RGB) whose
# amplified difference lives on the colour edges, and the bit tally.
CH_R = Image.fromarray((_pa[:, :, 0] * 255).astype(np.uint8)).convert("RGB")
CH_G = Image.fromarray((_pa[:, :, 1] * 255).astype(np.uint8)).convert("RGB")
CH_B = Image.fromarray((_pa[:, :, 2] * 255).astype(np.uint8)).convert("RGB")
_MATF = np.array([[0.299, 0.587, 0.114],
                  [-0.1687, -0.3313, 0.5],
                  [0.5, -0.4187, -0.0813]])
_MINV = np.linalg.inv(_MATF)


def _sub2(a):
    h, w = a.shape
    a = a[:h // 2 * 2, :w // 2 * 2]
    return a.reshape(h // 2, 2, w // 2, 2).mean((1, 3)) \
             .repeat(2, axis=0).repeat(2, axis=1)


_cb_s, _cr_s = _sub2(_cbn), _sub2(_crn)
_hh, _ww = _cb_s.shape
_vec = np.stack([_yp[:_hh, :_ww], _cb_s - 0.5, _cr_s - 0.5], -1) \
         .reshape(-1, 3)
_rt = np.clip((_MINV @ _vec.T).T.reshape(_hh, _ww, 3), 0, 1)
RT_IMG = Image.fromarray((_rt * 255).astype(np.uint8))
DIFF_IMG = Image.fromarray(
    (np.clip(np.abs(_pa[:_hh, :_ww] - _rt) * 4, 0, 1) * 255)
    .astype(np.uint8))

# Sentence onsets for beat 3 (segment seconds, word-share over the
# recorded take — this folder's timing method): S1 question, S2 the
# correlated channels, S3 the redundancy, S4 the uneven spend, S5
# brightness concentrated, S6 where the savings hide, S7 what the eye
# cannot separate, S8 the round trip, S9 the tally, S10 the handoff.
SAVE_T = dict(s2=3.06, s3=12.24, s4=17.05, s5=19.67, s6=30.60,
              s7=33.66, s8=41.96, s9=51.14)


def _coarse(img, block, size):
    if block <= 1:
        return img.resize(size)
    sm = img.resize((max(1, size[0] // block), max(1, size[1] // block)),
                    Image.NEAREST)
    return sm.resize(size, Image.NEAREST)


def _paste_fade(im, tile, x, y, a):
    if a <= 0:
        return
    if a >= 1:
        im.paste(tile, (x, y))
    else:
        im.paste(Image.blend(Image.new("RGB", tile.size, BG), tile, a),
                 (x, y))


def _save_p1(dr, im, t, W, H):
    """Three channels, three near-identical brightness pictures."""
    port = H > W
    S = SAVE_T
    if port:
        # Portrait content starts below the persistent header banner
        # (~160 px): first label at y=186, last tile ends at 930,
        # clear of the MarginV 330 caption zone.
        tw, th = 280, 200
        xs = [(W - tw) // 2] * 3
        ys = [220, 475, 730]
        lab_dy, line_y = -34, 975
    else:
        tw, th = 352, 264
        xs = [64, 464, 864]
        ys = [200] * 3
        lab_dy, line_y = -40, 545
    for i, (tile, lab, col) in enumerate(
            [(CH_R, "R′", RED), (CH_G, "G′", GRN), (CH_B, "B′", BLU)]):
        a = _hl(t, S["s2"] + i * 1.2, fade=0.7)
        if a <= 0:
            continue
        y = ys[i] + int((1 - ease(min(1.0, a))) * 26)
        _paste_fade(im, tile.resize((tw, th)), xs[i], y, a)
        dr.text((xs[i] + 4, y + lab_dy), lab, font=F(FB, W * 0.026),
                fill=_mix(BG, col, a))
        dr.text((xs[i] + 52 if not port else xs[i] + 44, y + lab_dy + 4),
                "brightness", font=F(FR, W * 0.019),
                fill=_mix(BG, MUT, a))
    a = _hl(t, S["s3"], fade=0.6)
    if a > 0:
        txt = "the same brightness, stored three times — the redundancy"
        fnt = F(FB, W * (0.020 if port else 0.023))
        twd = dr.textlength(txt, font=fnt)
        dr.text(((W - twd) / 2, line_y), txt, font=fnt,
                fill=_mix(BG, FG, a))


def _save_p2(dr, im, t, W, H):
    """The remap: Y′ full-detail, Cb/Cr coarse; then where losses hide."""
    port = H > W
    S = SAVE_T
    block = 1 + int(9 * ease((t - S["s5"]) / 6.0))
    if port:
        # Label at y=178: below the persistent header banner (~160 px).
        yw, yh, yx, yy = 400, 300, (720 - 400) // 2, 215
        cw2, ch2 = 240, 180
        cxs, cy = [70, 410], 590
        lab_y, line1_y, line2_y = 178, 820, 878
    else:
        yw, yh, yx, yy = 440, 330, 64, 185
        cw2, ch2 = 272, 204
        cxs, cy = [640, 640], [150, 400]
        lab_y, line1_y, line2_y = 148, 560, 618
    a = _hl(t, S["s4"], fade=0.5)
    _paste_fade(im, PHOTO_Y.resize((yw, yh)), yx, yy, a)
    dr.text((yx + 4, lab_y), "Y′ — full precision", font=F(FB, W * 0.023),
            fill=_mix(BG, FG, a))
    for i, (src, lab) in enumerate([(PHOTO_CB, "Cb"), (PHOTO_CR, "Cr")]):
        cx = cxs[i]
        cyy = cy if port else cy[i]
        _paste_fade(im, _coarse(src, block, (cw2, ch2)), cx, cyy, a)
        dr.text((cx + 4, cyy - 34), lab + " — colour difference only",
                font=F(FB, W * 0.019), fill=_mix(BG, FG, a))
    a1 = _hl(t, S["s6"], fade=0.6)
    if a1 > 0:
        txt = "brightness once — the colour channels carry only differences"
        fnt = F(FR, W * (0.019 if port else 0.021))
        twd = dr.textlength(txt, font=fnt)
        dr.text(((W - twd) / 2, line1_y), txt, font=fnt,
                fill=_mix(BG, MUT, a1))
    a2 = _hl(t, S["s7"], fade=0.6)
    if a2 > 0:
        txt = "the losses hide in fine colour detail — and the saturated corners"
        fnt = F(FB, W * (0.019 if port else 0.021))
        twd = dr.textlength(txt, font=fnt)
        dr.text(((W - twd) / 2, line2_y), txt, font=fnt,
                fill=_mix(BG, ACC_TXT, a2))


def _save_p3(dr, im, t, W, H):
    """Round trip: original vs rebuilt, and the amplified difference."""
    port = H > W
    if port:
        tw, th = 320, 240
        pos = [(20, 200), (380, 200), ((720 - tw) // 2, 520)]
        line_y = 830
    else:
        tw, th = 352, 264
        pos = [(64, 200), (464, 200), (864, 200)]
        line_y = 545
    for (tile, lab), (x, y) in zip(
            [(PHOTO, "the photo"), (RT_IMG, "back to RGB"),
             (DIFF_IMG, "the difference ×4")], pos):
        im.paste(tile.resize((tw, th)), (x, y))
        dr.text((x + 4, y - 38), lab, font=F(FB, W * 0.021), fill=FG)
    txt = "the difference lives only on the colour edges"
    fnt = F(FB, W * (0.020 if port else 0.023))
    twd = dr.textlength(txt, font=fnt)
    dr.text(((W - twd) / 2, line_y), txt, font=fnt, fill=FG)


def _save_p4(dr, im, t, W, H):
    """The tally: two bit-budget bars, 24 → about 12."""
    port = H > W
    S = SAVE_T
    x0 = 60 if port else 140
    bw = W - 2 * x0
    bh = 56 if port else 64
    y1 = 300 if port else 235
    y2 = 480 if port else 405
    u = ease((t - S["s9"]) / 1.4)
    dr.text((x0, y1 - 52), "RGB — 24 bits per pixel",
            font=F(FB, W * 0.023), fill=FG)
    dr.rectangle([x0, y1, x0 + bw, y1 + bh], fill=(90, 90, 100))
    dr.text((x0, y2 - 52), "Y′CbCr — about 12 bits per pixel",
            font=F(FB, W * 0.023), fill=FG)
    w2 = int(bw * (1.0 - 0.5 * u))
    dr.rectangle([x0, y2, x0 + w2, y2 + bh], fill=ACC)
    if u > 0.85:
        dr.text((x0 + w2 + 18, y2 + bh * 0.22), "≈ 12",
                font=F(FB, W * 0.026), fill=ACC_TXT)


def b_save(dr, im, t, W, H):
    """Beat 3 (NEW, Dec 4, 2026): why the remap saves. Four pages
    cross-fading through the background at the sentence boundaries
    (the folder's page-change idiom): the three channels as three
    brightness pictures -> the remap (Y′ full, chroma coarse) -> the
    round trip and its difference -> the bit tally. No Ken Burns;
    every stage is the diagram itself changing."""
    S = SAVE_T
    for (t0, before, after) in ((S["s4"], _save_p1, _save_p2),
                                (S["s8"], _save_p2, _save_p3),
                                (S["s9"], _save_p3, _save_p4)):
        if t < t0 - 0.25:
            before(dr, im, t, W, H)
            return
        if t < t0 + 0.25:
            before(dr, im, t, W, H)
            k = (t - (t0 - 0.25)) / 0.5
            im.paste(Image.blend(im, Image.new("RGB", (W, H), BG), k),
                     (0, 0))
            return
    _save_p4(dr, im, t, W, H)


# ---------------------------------------------------------------- beat 3
MAT = [[0.299, 0.587, 0.114], [-0.169, -0.331, 0.500], [0.500, -0.419, -0.081]]
INP = [0.80, 0.50, 0.20]
OUTV = [sum(MAT[r][c] * INP[c] for c in range(3)) for r in range(3)]

# Phase 4 of beat 3 (owner, Dec 3, 2026): the coefficients' origin,
# drawn as a derivation. The Rec. 709 primaries and D65 are plotted on
# the chromaticity diagram, their coordinate numbers fly off the
# diagram and resolve into the luma weights Kr/Kg/Kb, and those
# weights generate the BT.709 matrix beside this beat's BT.601 one —
# landing on the closing line: decode with the wrong standard's
# matrix and every colour shifts (shown on one real pixel, decoded
# both ways with the true matrix inverses).
KR709, KG709, KB709 = 0.2126, 0.7152, 0.0722
_SCB = 0.5 / (1.0 - KB709)   # Cb scale factor for 709
_SCR = 0.5 / (1.0 - KR709)   # Cr scale factor for 709
MAT709 = [[KR709, KG709, KB709],
          [_SCB * -KR709, _SCB * -KG709, _SCB * (1.0 - KB709)],
          [_SCR * (1.0 - KR709), _SCR * -KG709, _SCR * -KB709]]
PRIM709 = [("R", 0.64, 0.33, RED), ("G", 0.30, 0.60, GRN),
           ("B", 0.15, 0.06, BLU)]
D65XY = (0.3127, 0.3290)
GHOST601 = [(0.64, 0.33), (0.29, 0.60), (0.15, 0.06)]
GHOST2020 = [(0.708, 0.292), (0.170, 0.797), (0.131, 0.046)]
# One demo pixel, encoded with the 709 matrix and decoded with both
# inverses (computed numerically below — no hand-typed results).
DEMO_PX = np.array([0.30, 0.85, 0.25])
_DEMO_ENC = np.array(MAT709) @ DEMO_PX
DEMO_OK = np.linalg.inv(np.array(MAT709)) @ _DEMO_ENC
DEMO_BAD = np.linalg.inv(np.array(MAT)) @ _DEMO_ENC

# CIE 1931 spectral locus, 380–700 nm in 10 nm steps (CIE 15).
_LOCUS_XY = [(0.1741, 0.0050), (0.1740, 0.0050), (0.1738, 0.0049),
             (0.1730, 0.0049), (0.1714, 0.0051), (0.1689, 0.0069),
             (0.1649, 0.0109), (0.1566, 0.0177), (0.1440, 0.0297),
             (0.1241, 0.0578), (0.0913, 0.1327), (0.0454, 0.2950),
             (0.0082, 0.5384), (0.0139, 0.7502), (0.0743, 0.8338),
             (0.1547, 0.8059), (0.2296, 0.7543), (0.3016, 0.6923),
             (0.3731, 0.6245), (0.4441, 0.5547), (0.5125, 0.4866),
             (0.5752, 0.4242), (0.6270, 0.3725), (0.6658, 0.3340),
             (0.6915, 0.3083), (0.7079, 0.2920), (0.7190, 0.2809),
             (0.7260, 0.2740), (0.7300, 0.2700), (0.7327, 0.2673),
             (0.7334, 0.2666), (0.7340, 0.2660), (0.7347, 0.2653)]
_locus_cache = {}


def _locus_img(pw, ph):
    """The filled chromaticity diagram (plot area only): spectral
    locus horseshoe in the standard xyY -> sRGB colours, purple line
    closing the bottom. Cached per plot size."""
    key = (pw, ph)
    if key in _locus_cache:
        return _locus_cache[key]
    mask = Image.new("L", (pw, ph), 0)
    md = ImageDraw.Draw(mask)
    pts = [(x / 0.8 * pw, (0.9 - y) / 0.9 * ph) for x, y in _LOCUS_XY]
    md.polygon(pts, fill=255)
    xs = np.linspace(0, 0.8, pw)[None, :].repeat(ph, 0)
    ys = (0.9 - np.linspace(0, 0.9, ph))[:, None].repeat(pw, 1)
    yy = np.maximum(ys, 1e-6)
    X, Yv = xs / yy * 0.6, np.full_like(xs, 0.6)
    Z = (1 - xs - ys) / yy * 0.6
    r = 3.2406 * X - 1.5372 * Yv - 0.4986 * Z
    g = -0.9689 * X + 1.8758 * Yv + 0.0415 * Z
    b = 0.0557 * X - 0.2040 * Yv + 1.0570 * Z
    mx = np.maximum(np.maximum(r, g), b)
    sc = np.where(mx > 1, 1.0 / np.maximum(mx, 1e-6), 1.0)
    rgb = np.stack([r * sc, g * sc, b * sc], -1)
    rgb = np.clip(rgb, 0, 1) ** (1 / 2.2)
    img = Image.fromarray((rgb * 255).astype(np.uint8))
    out = Image.new("RGB", (pw, ph), BG)
    out.paste(img, (0, 0), mask)
    _locus_cache[key] = out
    return out


def b3(dr, im, t, W, H):
    # Page change at the last sentence (owner, Dec 3, 2026): the
    # matrix page fades through the background into the derivation
    # page (primaries -> weights -> the 709 matrix -> the cost of
    # decoding with the wrong one).
    if t < 29.17:
        _b3_page(dr, im, t, W, H)
        if t > 28.67:
            k = (t - 28.67) / 0.5
            im.paste(Image.blend(im, Image.new("RGB", (W, H), BG), k),
                     (0, 0))
        return
    _b3_deriv(dr, im, t, W, H)


def _b3_page(dr, im, t, W, H):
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


def _b3_deriv(dr, im, t, W, H):
    """Beat 3, phase 4: where the coefficients come from. Sub-timings
    after the last ASR onset (28.67 s, 'the coefficients come from
    the primaries') are word-share estimates at ~0.40 s/word: 'six oh
    one' ~32.7, 'seven oh nine' ~33.9, 'twenty twenty' ~35.5, the
    wrong-decode sentence ~36.3-39.9."""
    port = H > W
    # ---- chromaticity diagram (left in landscape, top in portrait)
    if port:
        ox, oy, ph = 214, 185, 330
    else:
        ox, oy, ph = 64, 150, 440
    pw = int(ph / 0.9 * 0.8)

    def _xy(x, y):
        return (ox + x / 0.8 * pw, oy + (0.9 - y) / 0.9 * ph)

    u_dia = ease((t - 29.17) / 0.8)
    if u_dia > 0:
        loc = _locus_img(pw, ph)
        im.paste(Image.blend(Image.new("RGB", (pw, ph), BG), loc,
                             u_dia), (ox, oy))
        oc = _mix(WHITE, BG, 1 - u_dia)
        lp = [_xy(x, y) for x, y in _LOCUS_XY]
        dr.line(lp + [lp[0]], fill=oc, width=2)
        dr.line([(ox, oy), (ox, oy + ph), (ox + pw, oy + ph)],
                fill=_mix(MUT, BG, 1 - u_dia), width=1)
        fs_ax = F(FR, int(W * (0.020 if port else 0.014)))
        dr.text((ox - 8, oy - 4), "y", font=fs_ax, fill=oc, anchor="ra")
        dr.text((ox + pw + 6, oy + ph), "x", font=fs_ax, fill=oc,
                anchor="la")
    fs_lab = F(FB, int(W * (0.021 if port else 0.016)))
    ink = (22, 22, 26)      # diagram labels sit on the bright fill
    # ---- ghost triangles: 601 named ~32.7, 2020 named ~35.5
    for ghost, t0, lab, loff in ((GHOST601, 32.7, "601", (-12, -8)),
                                 (GHOST2020, 35.4, "2020", (12, -6))):
        a = _hl(t, t0, fade=0.6) * 0.6
        if a <= 0:
            continue
        gc = _mix((70, 70, 76), BG, 1 - a)
        gp = [_xy(x, y) for x, y in ghost]
        dr.line(gp + [gp[0]], fill=gc, width=2)
        gx, gy = _xy(*ghost[1])
        dr.text((gx + loff[0], gy + loff[1]), lab, font=fs_lab,
                fill=gc, anchor="ra" if loff[0] < 0 else "la")
    # ---- Rec. 709 triangle, edges drawing themselves 32.3-33.3,
    #      with a bright pulse when 709 is named (~33.9)
    tri = [_xy(x, y) for _, x, y, _ in PRIM709]
    u_tri = (t - 32.3) / 1.0
    if u_tri > 0:
        pulse = _hl(t, 33.9, 34.7, fade=0.25)
        tc = _mix(_mix(WHITE, BG, 0.15), WHITE, 0.35 * pulse)
        for i in range(3):
            p1, p2 = tri[i], tri[(i + 1) % 3]
            ue = min(1.0, max(0.0, u_tri * 3 - i))
            if ue <= 0:
                continue
            mid = (p1[0] + (p2[0] - p1[0]) * ue,
                   p1[1] + (p2[1] - p1[1]) * ue)
            dr.line([p1, mid], fill=tc, width=2 + int(2 * pulse))
    # ---- primaries + D65 plot and label, staggered in
    lab_pos = {}
    offs = {"R": (12, -12, "la"), "G": (12, -12, "la"),
            "B": (12, 4, "la"), "W": (0, 18, "ma")}
    if port:
        # the portrait plot is narrow: R's label would run off the
        # fill onto the dark page (dark ink, unreadable) — mirror it
        # inside; B's label lifts above its point, clear of the axis
        offs["R"] = (-12, -12, "ra")
        offs["B"] = (12, -28, "la")
    items = [(lab, x, y, col) for lab, x, y, col in PRIM709]
    items.append(("W", D65XY[0], D65XY[1], FG))
    for i, (lab, x, y, col) in enumerate(items):
        a = _hl(t, 29.9 + 0.7 * i, fade=0.4)
        if a <= 0:
            continue
        px, py = _xy(x, y)
        c = _mix(col, BG, 1 - a)
        dr.ellipse([px - 7, py - 7, px + 7, py + 7], fill=c,
                   outline=BG, width=2)
        dx, dy, anc = offs[lab]
        name = "D65" if lab == "W" else lab
        s = "%s (%.2f, %.2f)" % (name, x, y)
        dr.text((px + dx, py + dy), s, font=fs_lab,
                fill=_mix(ink, BG, 1 - a), anchor=anc)
        full = dr.textlength(s, font=fs_lab)
        left = px + dx - (full if anc == "ra" else
                          full / 2 if anc == "ma" else 0)
        lab_pos[lab] = (left + dr.textlength(name + " ", font=fs_lab),
                        py + dy)
    if _hl(t, 32.3, fade=0.5) > 0:
        cap = "Rec. 709 primaries"
        cc = _mix(MUT, BG, 1 - _hl(t, 32.3, fade=0.5))
        dr.text((ox + pw / 2, oy + ph + (22 if port else 30)), cap,
                font=F(FR, int(W * (0.020 if port else 0.015))),
                fill=cc, anchor="ma")
    # ---- destinations: weight chips (+ caption), then the matrix
    if port:
        chip_y, chip_w, chip_h = 570, 196, 42
        chip_x = [46, 262, 478]
        cap_xy = (46, 628)
        d65_end = (430, 628)
        gx, gy, cell = 120, 688, 52
        mlab_xy = (gx, gy - 30)
        demo_lab_xy, demo_xy = (420, 668), (420, 694)
    else:
        chip_y, chip_w, chip_h = 168, 196, 48
        chip_x = [540, 752, 964]
        cap_xy = (540, 234)
        d65_end = (672, 260)
        gx, gy, cell = 600, 318, 76
        mlab_xy = (gx - 60, gy - 34)
        demo_lab_xy, demo_xy = (540, 552), (540, 580)
    weights = [("Kr", KR709, RED), ("Kg", KG709, GRN), ("Kb", KB709, BLU)]
    # ---- the flight: coordinate strings leave the diagram and land
    #      on the chips; D65's pair lands in the caption line
    fs_fly = F(FB, int(W * (0.020 if port else 0.0155)))
    for i, (lab, x, y, col) in enumerate(items):
        t0 = 34.6 + 0.22 * i
        u = ease((t - t0) / 1.0)
        if lab in lab_pos and 0 < u < 1:
            sx, sy = lab_pos[lab]
            if lab == "W":
                ex, ey = d65_end
            else:
                ex, ey = chip_x[i] + 14, chip_y + (10 if port else 13)
            fx, fy = sx + (ex - sx) * u, sy + (ey - sy) * u
            bright = 0.35 + 0.65 * math.sin(math.pi * u)
            dr.text((fx, fy), "(%.2f, %.2f)" % (x, y), font=fs_fly,
                    fill=_mix(FG, BG, 1 - bright), anchor="la")
    # chips appear as their flight lands
    fs_chip = F(FB, int(W * (0.023 if port else 0.0165)))
    for i, (kn, kv, col) in enumerate(weights):
        a = _hl(t, 35.6 + 0.22 * i, fade=0.3)
        if a <= 0:
            continue
        x0 = chip_x[i]
        dr.rounded_rectangle([x0, chip_y, x0 + chip_w, chip_y + chip_h],
                             radius=8, outline=_mix(col, BG, 1 - a),
                             width=2)
        dr.text((x0 + chip_w / 2, chip_y + chip_h / 2),
                "%s = %.4f" % (kn, kv), font=fs_chip,
                fill=_mix(FG, BG, 1 - a), anchor="mm")
    a_cap = _hl(t, 36.55, fade=0.4)
    if a_cap > 0:
        cc = _mix(MUT, BG, 1 - a_cap)
        s = ("the shares of luminance — primaries + D65"
             if port else "each primary's share of luminance")
        dr.text(cap_xy, s, font=F(FR, int(W * (0.020 if port
                                               else 0.0145))),
                fill=cc, anchor="la")
    if t >= 36.3:
        # the D65 flyer at rest: in the caption line in portrait, on
        # its own line (with its label) in landscape
        if not port:
            dr.text((d65_end[0] - 8, d65_end[1]), "D65 white",
                    font=fs_fly, fill=MUT, anchor="ra")
        dr.text(d65_end, "(%.2f, %.2f)" % D65XY, font=fs_fly, fill=FG,
                anchor="la")
    # ---- the BT.709 matrix generates from the weights
    a_mlab = _hl(t, 36.7, fade=0.3)
    if a_mlab > 0:
        dr.text(mlab_xy, "BT.709 matrix",
                font=F(FB, int(W * (0.022 if port else 0.015))),
                fill=_mix(MUT, BG, 1 - a_mlab), anchor="la")
    row_lab = [("Y'", FG), ("Cb", BLU), ("Cr", RED)]
    scale_cap = {1: "× 0.5 / (1 − Kb)", 2: "× 0.5 / (1 − Kr)"}
    fs_cell = F(FR, int(W * (0.0153 if port else 0.0125)))
    fs_rowl = F(FB, int(W * (0.026 if port else 0.019)))
    for r in range(3):
        a = _hl(t, 36.7 + 0.45 * r, fade=0.35)
        if a <= 0:
            continue
        ry = gy + r * cell
        dr.text((gx - 14, ry + cell / 2), row_lab[r][0], font=fs_rowl,
                fill=_mix(row_lab[r][1], BG, 1 - a), anchor="rm")
        for cix in range(3):
            x0 = gx + cix * cell
            dr.rectangle([x0, ry, x0 + cell - 4, ry + cell - 4],
                         outline=_mix(LINE, BG, 1 - a))
            dr.text((x0 + (cell - 4) / 2, ry + (cell - 4) / 2),
                    "%+.4f" % MAT709[r][cix] if MAT709[r][cix] < 0
                    else "%.4f" % MAT709[r][cix],
                    font=fs_cell, fill=_mix(FG, BG, 1 - a), anchor="mm")
        if r in scale_cap:
            dr.text((gx + 3 * cell + 14, ry + cell / 2), scale_cap[r],
                    font=F(FR, int(W * (0.019 if port else 0.014))),
                    fill=_mix(MUT, BG, 1 - a), anchor="lm")
    # ---- BT.601 mini matrix (landscape; portrait showed it full
    #      size in this beat's first page)
    if not port:
        a = _hl(t, 30.2, fade=0.8)
        if a > 0:
            mx2, my2, mc = 1052, gy, 52
            dr.text((mx2 + 1.5 * mc, my2 - 30), "BT.601 matrix",
                    font=F(FB, int(W * 0.014)),
                    fill=_mix(MUT, BG, 1 - a), anchor="ma")
            for r in range(3):
                for cix in range(3):
                    x0, y0 = mx2 + cix * mc, my2 + r * mc
                    dr.rectangle([x0, y0, x0 + mc - 3, y0 + mc - 3],
                                 outline=_mix(LINE, BG, 1 - 0.7 * a))
                    dr.text((x0 + (mc - 3) / 2, y0 + (mc - 3) / 2),
                            "%.3f" % MAT[r][cix],
                            font=F(FR, int(W * 0.011)),
                            fill=_mix(FG, BG, 1 - 0.55 * a), anchor="mm")
    # ---- closer: one pixel, decoded both ways (38.15+)
    a = _hl(t, 38.15, fade=0.45)
    if a <= 0:
        return
    ok_c = tuple(int(round(v * 255)) for v in np.clip(DEMO_OK, 0, 1))
    bad_c = tuple(int(round(v * 255)) for v in np.clip(DEMO_BAD, 0, 1))
    fmt = lambda v: "(%.2f, %.2f, %.2f)" % tuple(v)
    fs_dl = F(FB, int(W * (0.020 if port else 0.015)))
    fs_dv = F(FR, int(W * (0.018 if port else 0.014)))
    if port:
        # one patch; at 'the wrong one' (~39.0 est.) it crossfades
        # to the 601 decode — the colour shifts in place
        u = ease((t - 39.0) / 0.5)
        col = tuple(int(round(ok_c[i] + (bad_c[i] - ok_c[i]) * u))
                    for i in range(3))
        lab = "decoded with 601" if u >= 0.5 else "decoded with 709"
        val = fmt(DEMO_BAD if u >= 0.5 else DEMO_OK)
        dr.text(demo_lab_xy, lab, font=fs_dl,
                fill=_mix(FG, BG, 1 - a), anchor="la")
        dr.rectangle([demo_xy[0], demo_xy[1], demo_xy[0] + 240,
                      demo_xy[1] + 118], fill=col, outline=LINE)
        dr.text((demo_xy[0], demo_xy[1] + 126), val, font=fs_dv,
                fill=_mix(MUT, BG, 1 - a), anchor="la")
    else:
        for (pxx, lab, col, val) in (
                (demo_xy[0], "decoded with 709", ok_c, fmt(DEMO_OK)),
                (demo_xy[0] + 350, "decoded with 601", bad_c,
                 fmt(DEMO_BAD))):
            dr.text((pxx, demo_xy[1] - 28), lab, font=fs_dl,
                    fill=_mix(FG, BG, 1 - a), anchor="la")
            dr.rectangle([pxx, demo_xy[1], pxx + 300, demo_xy[1] + 92],
                         fill=col, outline=LINE)
            dr.text((pxx, demo_xy[1] + 100), val, font=fs_dv,
                    fill=_mix(MUT, BG, 1 - a), anchor="la")


# ---------------------------------------------------------------- beat 4
def b4(dr, im, t, W, H):
    """Range rulers. Label layout fixed Nov 26, 2026 (owner screenshot):
    each row carries ONLY its own endpoint ticks (luma 0/16/235/255,
    chroma 0/16/240/255, full 0/255) so 235 and 240 can never collide,
    and the footroom/headroom line gets its own clear band between the
    luma ticks and the chroma label."""
    x0, x1 = int(W * 0.07), int(W * 0.93)
    bh = int(H * 0.09)
    port = H > W
    y1, y2, y3 = int(H * 0.19), int(H * 0.52), int(H * 0.765)
    lab_off, foot_y = int(H * 0.068), int(H * 0.385)
    if port:
        # Portrait re-pack (owner, Dec 3, 2026): at the landscape
        # fractions the LIMITED label (y~156) sat under the persistent
        # banner and the FULL ruler (y~979) inside the burned-caption
        # box. Portrait now packs all three sections into the clear
        # band: labels at 192/452/672, last tick numbers end ~834,
        # above the caption zone. Landscape geometry untouched.
        y1, y2, y3, bh, lab_off, foot_y = 232, 492, 712, 84, 40, 400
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
        dr.text((x0, y - lab_off), label, font=F(FB, W * 0.023),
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
    ruler(y1, 16, 235, "LIMITED  (“TV”)  —  luma 16–235", ACC,
          (0, 16, 235, 255), e_lim, lab_col=ACC_TXT)
    dr.text((x0, foot_y),
            "Footroom 0–15  ·  headroom 236–255  —  room for overshoot",
            font=F(FR, W * 0.020), fill=_mix(MUT, FG, e_foot))
    ruler(y2, 16, 240, "Chroma 16–240", CYAN,
          (0, 16, 240, 255), e_chr)
    ruler(y3, 0, 255, "FULL  —  0–255, everything", GRN,
          (0, 255), e_full)
    dr.text((x0, int(H * 0.93)),
            "Read it wrong → washed out, or shadows crushed to black",
            font=F(FB, W * 0.022), fill=_mix(RED, (255, 150, 140), e_warn))


# ---------------------------------------------------------------- beat 5
# Chroma subsampling as a live demonstration (owner, Dec 3, 2026 —
# replaces the three static sample-grid panels): a detailed test
# chart (hard colour edges, red text on a white card, 2 px red/teal
# stripes) is converted with this episode's own BT.601 matrix, its
# chroma is block-averaged 1x1 -> 2x1 -> 2x2 while the luma is never
# touched, and the reconstruction is shown beside a chroma-only view
# (brightness flattened) and a magnified patch carrying the sample
# grid. The viewer watches colour detail being thrown away while
# brightness detail survives. Timed to the ASR onsets (segment
# time): 17.76 "4:4:4" · 21.26 "4:2:2" · 25.37 "4:2:0" · 52.52 "The
# edges stay sharp"; the 8.2 s notation phase is a word-share
# estimate. The J:a:b labels and the sample counts stay, subordinate
# to the demonstration. Portrait keeps every view inside the clear
# band (main 214..538, side views end 826).
#
# Chroma-offset passage (owner-approved addition, Dec 4, 2026): the
# ratio never said WHERE the kept sample sits, so after 4:2:0 lands
# the side panel becomes a siting schematic — one 2x2 block, the
# kept sample over the left column halfway down for video (34.17),
# dead centre for a JPEG still (38.89), the two half a sample apart
# (42.35) — then the main view rebuilds with the wrong position
# (44.39): the stored chroma slides half a sample sideways and the
# colour fringes off its edges until the closer restores the
# correct reconstruction (52.52). Onsets in _B5_T below.

def _b5_chart():
    """The 384x216 test chart: gradient sky + sun, saturated blocks
    with hard edges, a white card with red/black text, 2 px red/teal
    stripes (the worst case for chroma), a magenta/green diagonal."""
    img = np.zeros((216, 384, 3), float)
    for yy in range(96):
        img[yy, :, :] = (70 + yy * 0.3, 140 - yy * 0.4, 220 - yy * 0.6)
    img[96:, :, :] = (38, 42, 50)
    yy, xx = np.mgrid[0:216, 0:384]
    img[(xx - 316) ** 2 + (yy - 38) ** 2 < 22 ** 2] = (250, 205, 60)
    stripes = (xx >= 192) & (xx < 320) & (yy >= 148) & (yy < 210)
    img[stripes & ((xx - 192) % 4 < 2)] = (225, 35, 35)
    img[stripes & ((xx - 192) % 4 >= 2)] = (25, 180, 180)
    pil = Image.fromarray(img.astype(np.uint8))
    d = ImageDraw.Draw(pil)
    blocks = [(230, 40, 30), (40, 200, 60), (40, 80, 230),
              (240, 210, 30), (220, 40, 200), (30, 210, 210)]
    for i, col in enumerate(blocks):
        x = 8 + i * 62
        d.rectangle([x, 104, x + 56, 144], fill=col)
    d.rectangle([8, 148, 180, 210], fill=(238, 238, 235))
    d.text((16, 152), "RED", font=F(FB, 30), fill=(215, 30, 25))
    d.text((16, 184), "TEXT", font=F(FB, 20), fill=(15, 15, 18))
    d.rectangle([328, 148, 378, 210], fill=(40, 185, 70))
    d.polygon([(328, 210), (378, 148), (378, 210)], fill=(215, 45, 195))
    return np.asarray(pil).astype(float) / 255.0


_B5_ENC = _b5_chart() @ np.array(MAT).T + np.array([0.0, 0.5, 0.5])
_B5_INV = np.linalg.inv(np.array(MAT))


def _b5_sub(plane, mode):
    """Block-average one chroma plane (mode 1: 2x1, mode 2: 2x2) and
    upsample back nearest — the stored-then-read chroma."""
    if mode == 0:
        return plane
    if mode == 1:
        return plane.reshape(216, 192, 2).mean(2).repeat(2, axis=1)
    return plane.reshape(108, 2, 192, 2).mean((1, 3)) \
        .repeat(2, axis=0).repeat(2, axis=1)


_B5_CB = {m: _b5_sub(_B5_ENC[:, :, 1], m) for m in (0, 1, 2)}
_B5_CR = {m: _b5_sub(_B5_ENC[:, :, 2], m) for m in (0, 1, 2)}


def _b5_recon(cb, cr, flat_y=None):
    yy = _B5_ENC[:, :, 0] if flat_y is None \
        else np.full((216, 384), flat_y)
    enc = np.stack([yy, cb, cr], -1) - np.array([0.0, 0.5, 0.5])
    return np.clip(enc @ _B5_INV.T, 0, 1)


_B5_REC_IMG = {m: Image.fromarray(
    (_b5_recon(_B5_CB[m], _B5_CR[m]) * 255).astype(np.uint8))
    for m in (0, 1, 2)}
_B5_CHR_IMG = {m: Image.fromarray(
    (_b5_recon(_B5_CB[m], _B5_CR[m], flat_y=0.5) * 255)
    .astype(np.uint8)) for m in (0, 1, 2)}
_B5_Y = _B5_ENC[:, :, 0]
_B5_EDGE = (np.abs(np.diff(_B5_Y, axis=0, prepend=_B5_Y[:1])) > 0.22) | \
           (np.abs(np.diff(_B5_Y, axis=1, prepend=_B5_Y[:, :1])) > 0.22)
_B5_MODES = {0: ("4:4:4", "full colour at every pixel", 32),
             1: ("4:2:2", "half the horizontal colour resolution", 16),
             2: ("4:2:0", "a quarter of the colour samples", 8)}


def _b5_sampled(mode, r, c):
    return mode == 0 or (c % 2 == 0 and (mode == 1 or r % 2 == 0))


# Beat-5 phase onsets (fitted/segment seconds, faster-whisper small
# on the Dec 4, 2026 take): 17.76 "Four four four" - 21.26 "Four two
# two" - 25.37 "Four two zero" - 29.20 "But the ratio does not say"
# - 34.17 "In video, it sits" - 38.89 "In a jay-peg still" - 42.35
# "Half a sample apart" - 44.39 "Rebuild the picture" - 50.33 "That
# is color fringing" - 52.52 "The edges stay sharp".
_B5_T = dict(m422=21.26, m420=25.37, off=29.20, video=34.17,
             jpeg=38.89, half=42.35, fringe=44.39, name=50.33,
             close=52.52)


def _b5_shift(plane, delta):
    """One stored chroma plane read back as if its samples sat
    `delta` luma samples to the right of where they do - linear
    interpolation between neighbouring samples."""
    if delta <= 0:
        return plane
    out = (1.0 - delta) * plane + delta * np.roll(plane, 1, axis=1)
    out[:, 0] = plane[:, 0]
    return out


_B5_FRINGE_IMG = Image.fromarray(
    (_b5_recon(_b5_shift(_B5_CB[2], 0.5), _b5_shift(_B5_CR[2], 0.5))
     * 255).astype(np.uint8))


def _b5_marker(dr, cx, cy, r, a):
    """One kept chroma sample: a disc split Cb blue / Cr red (the
    episode's flat chip colours), white outline, faded by a."""
    if a <= 0.01:
        return
    dr.pieslice([cx - r, cy - r, cx + r, cy + r], 90, 270,
                fill=_mix(BLU, BG, 1 - a))
    dr.pieslice([cx - r, cy - r, cx + r, cy + r], 270, 450,
                fill=_mix(RED, BG, 1 - a))
    dr.ellipse([cx - r, cy - r, cx + r, cy + r],
               outline=_mix(WHITE, BG, 1 - a), width=2)


def _b5_siting(dr, t, xy, sz, W, port, a):
    """The chroma-offset schematic, drawn in the side panel: one
    2x2 luma block (a white dot at each pixel centre) and the kept
    chroma sample placed two ways - video siting (over the left
    column, halfway down) as its sentence lands, JPEG siting (dead
    centre) as its sentence lands, the first marker dimming as the
    second arrives - with the half-sample gap between them
    dimensioned under the markers. White text only."""
    T = _B5_T
    gx, gy = xy
    pw, ph = sz
    if port:
        S = 116
        fs_n, fs_d = F(FB, 15), F(FR, 13)
        r = 9
    else:
        S = 148
        fs_n, fs_d = F(FB, 18), F(FR, 15)
        r = 12
    bx, by = gx + (8 if port else 14), gy + (ph - S) // 2
    lx = bx + S + (12 if port else 16)
    cell = (52, 52, 60)
    dr.rectangle([bx, by, bx + S, by + S], fill=_mix(cell, BG, 1 - a),
                 outline=_mix(LINE, BG, 1 - a), width=1)
    dr.line([bx + S / 2, by, bx + S / 2, by + S],
            fill=_mix(LINE, BG, 1 - a))
    dr.line([bx, by + S / 2, bx + S, by + S / 2],
            fill=_mix(LINE, BG, 1 - a))
    rd = max(3.0, S * 0.035)
    for cxr in (0.25, 0.75):
        for cyr in (0.25, 0.75):
            cx, cy = bx + S * cxr, by + S * cyr
            dr.ellipse([cx - rd, cy - rd, cx + rd, cy + rd],
                       fill=_mix(WHITE, BG, 1 - a))
    vx, vy = bx + S * 0.25, by + S * 0.5
    jx = bx + S * 0.5
    a_vid = _hl(t, T["video"], fade=0.4) * \
        (1 - 0.55 * _hl(t, T["jpeg"], fade=0.4))
    a_jpg = _hl(t, T["jpeg"], fade=0.4)
    a_dim = _hl(t, T["half"], fade=0.4)
    _b5_marker(dr, vx, vy, r, a * a_vid)
    _b5_marker(dr, jx, vy, r, a * a_jpg)
    if a_dim > 0.01:
        ly = vy + r + 7
        dc = _mix(WHITE, BG, 1 - a * a_dim)
        dr.line([vx, vy + r + 2, vx, ly], fill=dc)
        dr.line([jx, vy + r + 2, jx, ly], fill=dc)
        dr.line([vx, ly, jx, ly], fill=dc, width=2)
        for x0, sgn in ((vx, 1), (jx, -1)):
            dr.line([x0, ly, x0 + sgn * 6, ly - 3], fill=dc, width=2)
            dr.line([x0, ly, x0 + sgn * 6, ly + 3], fill=dc, width=2)
    if port:
        rows = [(12, "video", fs_n, a_vid), (31, "left edge,", fs_d, a_vid),
                (48, "halfway down", fs_d, a_vid),
                (72, "JPEG", fs_n, a_jpg), (91, "dead centre", fs_d, a_jpg),
                (114, "½ sample apart", F(FB, 13), a_dim)]
    else:
        rows = [(34, "video", fs_n, a_vid),
                (60, "left edge, halfway down", fs_d, a_vid),
                (98, "JPEG", fs_n, a_jpg),
                (124, "dead centre", fs_d, a_jpg),
                (156, "½ sample apart", F(FB, 16), a_dim)]
    for dy, txt, fnt, al in rows:
        if al > 0.01:
            dr.text((lx, gy + dy), txt, font=fnt,
                    fill=_mix(FG, BG, 1 - a * al))


def b5(dr, im, t, W, H):
    port = H > W
    T = _B5_T
    if t < T["m422"]:
        ma, mb, u = 0, 0, 0.0
    elif t < T["m422"] + 0.9:
        ma, mb, u = 0, 1, ease((t - T["m422"]) / 0.9)
    elif t < T["m420"]:
        ma, mb, u = 1, 1, 0.0
    elif t < T["m420"] + 0.9:
        ma, mb, u = 1, 2, ease((t - T["m420"]) / 0.9)
    else:
        ma, mb, u = 2, 2, 0.0
    cur = mb if u >= 0.5 else ma
    # ---- the reconstruction itself
    if t >= T["close"]:
        # the closer: the luma edge map pulses over the CORRECT
        # 4:2:0 reconstruction - the edges stayed sharp because they
        # were never in the chroma to begin with
        arr = _b5_recon(_B5_CB[2], _B5_CR[2]).copy()
        pulse = 0.55 + 0.45 * math.sin((t - T["close"]) * 2 * math.pi / 2.4)
        arr[_B5_EDGE] = arr[_B5_EDGE] + \
            (1 - arr[_B5_EDGE]) * 0.8 * pulse
        main = Image.fromarray((np.clip(arr, 0, 1) * 255)
                               .astype(np.uint8))
    elif t >= T["fringe"]:
        # the wrong-position rebuild: the stored 4:2:0 chroma slides
        # half a luma sample sideways over 0.9 s, then holds - the
        # colour sits off the edges it belongs to (fringing)
        du = ease((t - T["fringe"]) / 0.9)
        if du >= 1.0:
            main = _B5_FRINGE_IMG
        elif du <= 0.0:
            main = _B5_REC_IMG[2]
        else:
            main = Image.fromarray(
                (_b5_recon(_b5_shift(_B5_CB[2], 0.5 * du),
                           _b5_shift(_B5_CR[2], 0.5 * du)) * 255)
                .astype(np.uint8))
    elif u > 0:
        cb = _B5_CB[ma] * (1 - u) + _B5_CB[mb] * u
        cr = _B5_CR[ma] * (1 - u) + _B5_CR[mb] * u
        main = Image.fromarray((_b5_recon(cb, cr) * 255)
                               .astype(np.uint8))
    else:
        main = _B5_REC_IMG[cur]
    if port:
        main_xy, main_sz = (72, 214), (576, 324)
        chr_xy, chr_sz = (36, 664), (288, 162)
        grd_xy, grd_sz = (396, 664), (288, 144)
        lab_main, lab_chr, lab_grd = (36, 184), (36, 638), (396, 638)
        mode_xy, desc_xy = (36, 552), (36, 602)
        block_cap_xy = (396, 818)
        eyes_xy = (36, 1010)
    else:
        main_xy, main_sz = (36, 128), (768, 432)
        chr_xy, chr_sz = (856, 128), (384, 216)
        grd_xy, grd_sz = (856, 404), (384, 192)
        lab_main, lab_chr, lab_grd = (36, 96), (856, 96), (856, 372)
        mode_xy, desc_xy = (36, 578), (36, 634)
        block_cap_xy = (856, 606)
        eyes_xy = (36, 668)
    fs_lab = F(FB, W * (0.020 if port else 0.016))
    dr.text(lab_main, "What you see", font=fs_lab, fill=MUT)
    im.paste(main.resize(main_sz, Image.NEAREST), main_xy)
    dr.rectangle([main_xy, (main_xy[0] + main_sz[0],
                            main_xy[1] + main_sz[1])], outline=LINE)
    # ---- chroma-only view (fades in as the setup lands, ~3 s)
    a_chr = _hl(t, 3.0, fade=0.6)
    if a_chr > 0:
        dr.text(lab_chr, "Colour only — brightness flattened",
                font=fs_lab, fill=_mix(MUT, BG, 1 - a_chr))
        chr_img = _B5_CHR_IMG[cur] if u == 0 else Image.blend(
            _B5_CHR_IMG[ma], _B5_CHR_IMG[mb], u)
        im.paste(Image.blend(Image.new("RGB", chr_sz, BG),
                             chr_img.resize(chr_sz, Image.NEAREST),
                             a_chr), chr_xy)
        dr.rectangle([chr_xy, (chr_xy[0] + chr_sz[0],
                               chr_xy[1] + chr_sz[1])],
                     outline=_mix(LINE, BG, 1 - a_chr))
    # ---- the side panel (in at ~5.5 s): the magnified sample
    # patch, then the siting schematic for the offset passage, then
    # the patch again for the wrong-position rebuild
    a_grd = _hl(t, 5.5, fade=0.6)
    if a_grd > 0:
        if T["off"] <= t < T["fringe"]:
            dr.text(lab_grd, "Where the kept sample sits",
                    font=fs_lab, fill=_mix(MUT, BG, 1 - a_grd))
            dr.rectangle([grd_xy, (grd_xy[0] + grd_sz[0],
                                   grd_xy[1] + grd_sz[1])],
                         outline=_mix(LINE, BG, 1 - a_grd))
            _b5_siting(dr, t, grd_xy, grd_sz, W, port, a_grd)
        else:
            dr.text(lab_grd, "One patch, magnified — the samples",
                    font=fs_lab, fill=_mix(MUT, BG, 1 - a_grd))
            zoom = main.crop((224, 156, 240, 164)).resize(grd_sz,
                                                           Image.NEAREST)
            im.paste(Image.blend(Image.new("RGB", grd_sz, BG), zoom,
                                 a_grd), grd_xy)
            dr.rectangle([grd_xy, (grd_xy[0] + grd_sz[0],
                                   grd_xy[1] + grd_sz[1])],
                         outline=_mix(LINE, BG, 1 - a_grd))
            cw_, ch_ = grd_sz[0] / 16, grd_sz[1] / 8
            r_max = cw_ * 0.17
            for r in range(8):
                for c in range(16):
                    cx = grd_xy[0] + (c + 0.5) * cw_
                    cy = grd_xy[1] + (r + 0.5) * ch_
                    lx, ly = cx - cw_ * 0.20, cy - ch_ * 0.20
                    lr = cw_ * 0.10
                    dr.ellipse([lx - lr, ly - lr, lx + lr, ly + lr],
                               fill=_mix((245, 245, 245), BG, 1 - a_grd))
                    in_a, in_b = _b5_sampled(ma, r, c), _b5_sampled(mb, r, c)
                    rad = r_max if (in_a and in_b) else \
                        r_max * u if in_b else r_max * (1 - u) if in_a else 0
                    if rad > 0.6:
                        ox_, oy_ = cx + cw_ * 0.16, cy + ch_ * 0.16
                        dr.ellipse([ox_ - rad, oy_ - rad, ox_ + rad,
                                    oy_ + rad],
                                   fill=_mix(ACC, BG, 1 - a_grd),
                                   outline=(0, 0, 0), width=1)
            # the notation phase: the 4x2 block the J:a:b counts
            if t < T["off"]:
                a_blk = _hl(t, 8.2, 17.76, fade=0.5)
                if a_blk > 0:
                    pulse = 0.65 + 0.35 * math.sin(t * 2 * math.pi / 1.6)
                    bc = _mix(ACC, BG, 1 - a_blk * pulse)
                    dr.rectangle([grd_xy[0], grd_xy[1], grd_xy[0] + 4 * cw_,
                                  grd_xy[1] + 2 * ch_], outline=bc, width=3)
                    dr.text(block_cap_xy, "the 4 × 2 block the notation counts",
                            font=F(FR, W * (0.018 if port else 0.012)),
                            fill=_mix(MUT, BG, 1 - a_blk))
    # ---- the mode line: J:a:b + what it means + the sample count
    lab, desc, cnt = _B5_MODES[cur]
    if t >= T["close"]:
        dtxt = "the edges stay sharp — they live in the luma"
        dcol = MUT
    elif t >= T["name"]:
        dtxt = "colour fringing — colour off the edges it belongs to"
        dcol = FG
    else:
        dtxt = "%s · %d chroma samples per 32 pixels" % (desc, cnt)
        dcol = MUT
    dr.text(mode_xy, lab, font=F(FB, W * (0.050 if port else 0.034)),
            fill=ACC_TXT)
    dr.text(desc_xy, dtxt,
            font=F(FR, W * (0.020 if port else 0.015)), fill=dcol)
    # ---- the thesis line, present from the setup on
    a_eye = _hl(t, 1.2, fade=0.6)
    if a_eye > 0:
        dr.text(eyes_xy,
                "Eyes resolve brightness detail far better than "
                "colour detail",
                font=F(FB, W * (0.021 if port else 0.0165)),
                fill=_mix(FG, BG, 1 - a_eye))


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
    beat. No flights, no waves, no time dependence at all.
    Chip colours (owner, Dec 3, 2026 — replaces the same day's legend
    idea): component chips carry FIXED channel colours — Cb flat
    blue, Cr flat red, Y′ greys (brightness = the luma value, which
    reads naturally). The old per-sample false-colour tints
    (_cb_vis/_cr_vis) made a Cb chip read as yellow, grey or olive
    with no on-screen explanation, so they are gone from the chips;
    the Y′/Cb/Cr text labels stay."""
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
        # Portrait re-pack (owner, Dec 3, 2026): the strip label sat
        # at y~77 under the persistent banner and the closing line at
        # y~896 inside the caption box. Everything now lives in the
        # clear band (strip label 181, rows end 808); the closing
        # lines drop below the caption box like other beats'.
        sw, sh = int(W * 0.115), 72
        strip_y = 232
        pack_lab_y, pack_y = 340, 376
        cw, chh = int(W * 0.062), 52
        plan_lab_y = 472
        row_y = [540, 648, 756]
        close_y = (1010, 1064)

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
                 ("Cb", BLU),
                 ("Y′", _gray(b[1])),
                 ("Cr", RED)]
    dr.text((x0, pack_lab_y), "Packed — one array, components interleaved",
            font=F(FB, W * 0.023), fill=FG)
    for i, (lab, col) in enumerate(PACK):
        cell(x0 + i * (cw + gap), pack_y, cw, chh, col, lab)

    # ---- planar: one array per component (complete)
    dr.text((x0, plan_lab_y), "Planar — one array per component",
            font=F(FB, W * 0.023), fill=FG)
    rows = [("Y′ plane", [_gray(v) for v in PLAN_Y], "Y′"),
            ("Cb plane", [BLU] * len(PLAN_CB), "Cb"),
            ("Cr plane", [RED] * len(PLAN_CR), "Cr")]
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


# ---------------------------------------------------------------- beat 2 (NEW)
# Origins beat, added in the Dec 4, 2026 split (this episode's new
# beat 2): the analog-TV roots of the split. A staged broadcast
# diagram whose phases land on the narration's sentence onsets
# (word-share over the fitted take, the episode's own timing method):
# S3 homes 8.52 / S4 split 16.20 / S5 airwaves 28.55 / S6 PAL 37.51 /
# S7 NTSC 41.34 / S8 digital 45.18 / S9 close 49.02.
_NOISE = np.random.default_rng(7).integers(0, 255, (240, 360, 3),
                                           dtype=np.uint8)
NOISE_IMG = Image.fromarray(_NOISE).convert("RGB")
SCENE_DIM = Image.eval(SCENE, lambda v: int(v * 0.5))
_colour_strip = ((np.asarray(CBIMG).astype(int)
                  + np.asarray(CRIMG).astype(int)) // 2).astype(np.uint8)
COLOUR_STRIP = Image.fromarray(_colour_strip)


def _pix(img, t, t0, t1, kmax=13):
    """Pixelate `img` progressively between t0 and t1 (the digitise
    phase): nearest-neighbour down/up-sample with a growing block."""
    k = 1 + int(ease((t - t0) / (t1 - t0)) * kmax)
    if k <= 1:
        return img
    w, h = img.size
    return img.resize((max(1, w // k), max(1, h // k)),
                      Image.NEAREST).resize((w, h), Image.NEAREST)


def b_orig(dr, im, t, W, H):
    port = H > W
    if not port:
        sx, sy, sw, sh = 50, 235, 300, 200           # source scene
        lx0, lx1 = 400, 845                           # lanes span
        by, bh = 250, 58                              # brightness lane
        cy, ch = 352, 32                              # colour lane
        tx, tw, tsh = 885, 345, 150                   # TVs (right column)
        ty1, ty2 = 190, 445                           # colour / B&W TV tops
        zx0, zx1 = 50, 850                            # bottom zone span
        zy, zb = 640, 664                             # airwaves bar
        zc = 672                                      # chips / closing line
        lab_s = W * 0.020
    else:
        sx, sy, sw, sh = 232, 195, 255, 170
        lx0, lx1 = 60, 660
        by, bh = 420, 48
        cy, ch = 505, 28
        tx, tw, tsh = 45, 305, 105
        ty1 = ty2 = 585                               # TVs side by side
        zx0, zx1 = 60, 660
        zy, zb = 790, 810
        zc = 786
        lab_s = W * 0.026
    fnt = F(FB, lab_s)
    split = ease((t - 16.20) / 2.8)                   # the split grows
    digi = ease((t - 45.18) / 3.3)                    # digitise amount

    # ---- source: the broadcast picture
    im.paste((SCENE if split < 0.98 else SCENE_DIM).resize((sw, sh)),
             (sx, sy))
    dr.rectangle([sx, sy, sx + sw, sy + sh], outline=(200, 200, 205),
                 width=3)
    lab = "the broadcast picture"
    tw_ = dr.textlength(lab, font=fnt)
    dr.rectangle([sx + 6, sy + sh - fnt.size - 16, sx + tw_ + 16,
                  sy + sh - 6], fill=(8, 8, 10))
    dr.text((sx + 11, sy + sh - fnt.size - 11), lab, font=fnt, fill=FG)

    # ---- TVs
    def tv(x, y, screen, label, sub):
        hh = tsh + 34
        dr.rectangle([x, y, x + tw, y + hh], outline=LINE, width=3)
        im.paste(screen.resize((tw - 16, tsh)), (x + 8, y + 8))
        dr.text((x + 2, y + hh + 6), label, font=fnt, fill=FG)
        if sub:
            dr.text((x + 2, y + hh + 6 + fnt.size + 8), sub,
                    font=F(FR, lab_s * 0.85), fill=MUT)

    bw_screen = YIMG if split > 0.55 else NOISE_IMG
    bw_sub = None if port else (
        "already in millions of homes" if t > 8.52 else "")
    if port:
        tv(tx, ty1, SCENE, "colour set", None)
        tv(370, ty2, bw_screen, "black-and-white set", None)
    else:
        tv(tx, ty1, SCENE, "colour set", "new — few homes")
        tv(tx, ty2, bw_screen, "black-and-white set", bw_sub)

    # ---- before the split: direct broadcast links
    if split < 0.95:
        a = 1.0 - ease((t - 16.20) / 1.6)
        if a > 0.02:
            col = _mix(BG, MUT, a)
            if not port:
                dr.line([sx + sw + 8, sy + 60, tx - 10, ty1 + 70],
                        fill=col, width=4)
                dr.line([sx + sw + 8, sy + 150, tx - 10, ty2 + 70],
                        fill=col, width=4)
            else:
                for xx in (197, 522):
                    yy = sy + sh + 6
                    while yy < ty1 - 10:
                        dr.line([xx, yy, xx, yy + 12], fill=col, width=3)
                        yy += 24

    # ---- the split: two lanes (grow with `split`)
    if split > 0.02:
        grow = lx0 + (lx1 - lx0) * split
        lw = max(2, int(grow - lx0))
        strip = _pix(YIMG, t, 45.18, 48.5) if digi > 0 else YIMG
        im.paste(strip.resize((lw, bh)), (lx0, by))
        dr.rectangle([lx0, by, grow, by + bh], outline=(200, 200, 205),
                     width=2)
        blab = ("Y′ — brightness alone" if digi > 0.5
                else "brightness — one signal")
        dr.text((lx0, by - fnt.size - 12), blab, font=fnt, fill=FG)
        cstrip = (_pix(COLOUR_STRIP, t, 45.18, 48.5) if digi > 0
                  else COLOUR_STRIP)
        im.paste(cstrip.resize((lw, ch)), (lx0, cy))
        dr.rectangle([lx0, cy, grow, cy + ch], outline=(200, 200, 205),
                     width=2)
        clab = ("Cb · Cr — colour" if digi > 0.5
                else "colour — a narrower signal")
        dr.text((lx0, cy + ch + 8), clab, font=fnt, fill=FG)
        for yy in (by + bh // 2, cy + ch // 2):       # flowing dashes
            off = int(t * 110) % 52
            x = lx0 + 6 - off
            while x < grow - 14:
                if x > lx0 + 2:
                    dr.line([x, yy, x + 22, yy], fill=(235, 235, 240),
                            width=3)
                x += 52
        if split > 0.6:                                # lane -> TV links
            lk = _mix(BG, MUT, (split - 0.6) / 0.4)
            if not port:
                dr.line([lx1 + 4, by + bh // 2, tx - 8, ty1 + 60],
                        fill=lk, width=3)
                dr.line([lx1 + 4, by + bh // 2, tx - 8, ty2 + 60],
                        fill=lk, width=3)
                dr.line([lx1 + 4, cy + ch // 2, tx - 8, ty1 + 120],
                        fill=lk, width=3)
            else:
                for xx in (197, 522):
                    dr.line([xx, cy + ch + 34, xx, ty1 - 6], fill=lk,
                            width=3)

    # ---- bottom zone: airwaves bar (S5), naming chips (S6/S7),
    # closing line (S9)
    if 28.55 < t < 38.3:
        u = ease((t - 28.55) / 1.6) * (1.0 - ease((t - 37.51) / 0.8))
        if u > 0.02:
            dr.text((zx0, zy - fnt.size - 12),
                    "one television channel" if port else
                    "one television channel — colour gets the scraps",
                    font=fnt, fill=_mix(BG, FG, u))
            bw_ = int((zx1 - zx0) * 0.78)
            dr.rectangle([zx0, zy, zx0 + bw_, zb],
                         fill=_mix(BG, (120, 120, 128), u))
            dr.rectangle([zx0 + bw_, zy, zx1, zb],
                         fill=_mix(BG, (235, 235, 240),
                                   u * (0.45 + 0.55 * _hl(t, 31.5))))
            dr.text((zx0 + 8, zy + 3), "brightness",
                    font=F(FB, lab_s * 0.85),
                    fill=_mix(BG, (10, 10, 12), u))
            dr.text((zx0 + bw_ + 8, zy + 3), "colour",
                    font=F(FB, lab_s * 0.85),
                    fill=_mix(BG, (10, 10, 12), u))
    if t >= 37.51:
        u = 1.0 - ease((t - 45.18) / 0.8)
        if u > 0.02:
            cx_ = zx0
            for txt, ton in (("PAL — YUV", 37.51), ("NTSC — YIQ", 41.34)):
                if t < ton:
                    continue
                cu = ease((t - ton) / 0.7) * u
                cw_ = dr.textlength(txt, font=fnt) + 28
                dr.rounded_rectangle(
                    [cx_, zc, cx_ + cw_, zc + fnt.size + 18], 10,
                    outline=_mix(BG, LINE, cu), width=2)
                dr.text((cx_ + 14, zc + 8), txt, font=fnt,
                        fill=_mix(BG, FG, cu))
                cx_ += cw_ + 22
    if t > 49.02:
        u = ease((t - 49.02) / 0.8)
        txt = "the same split, digitised — that is Y′CbCr"
        tw2 = dr.textlength(txt, font=F(FB, lab_s * 1.1))
        dr.text(((W - tw2) / 2, zc + 4), txt, font=F(FB, lab_s * 1.1),
                fill=_mix(BG, FG, u))


BEATS = [b1, b_orig, b_save]
ATEMPO = 0.92  # must match build_umbrella.py


# build_umbrella.py TAIL_PAD, mirrored: those beats' segments run
# this much longer than the fitted narration (join tail room). The
# clip must cover the PADDED segment length, or loop_fc takes its
# xfade loop path and the page crossfades back to its first frame
# during the tail — for beat 2 that is the empty start page.
TAIL_PAD = {2: 0.500, 3: 0.700}


def beat_frames(idx):
    """Frame count for one beat's clip. Beat 1 keeps its 10 s staged
    loop (its motion is the demonstration); the build loops it. Beats
    2–3 follow their whole narration (the origins diagram is phased
    to its sentences; beat 3 is the animated luma derivation), so
    they render at full padded segment length (narration duration /
    ATEMPO + TAIL_PAD); the build's loop_fc then passes them through
    unlooped and trims to the exact segment. Past the narration's end
    each page simply holds its settled final state."""
    if idx == 1:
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
    for i in range(1, 4):
        render(i, 1280, 720, CLIPS)
    for i in range(1, 4):
        render(i, 720, 1280, os.path.join(CLIPS, "portrait"))
    print("all animated clips done")
