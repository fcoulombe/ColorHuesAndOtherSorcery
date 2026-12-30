#!/usr/bin/env python3
"""Animated clips for What is Demosaicing? (Ep53, Cameras).

Every demonstration is COMPUTED in numpy/PIL from the episode's
real photographic plates (plates/foliage.jpg, plates/facade.jpg —
reused from mitchell-filtering, see the plates/*.reuse-note.md
sidecars). Nothing is image-generated and no result is faked:

  * bayer_sample()      — true RGGB sampling of the plate.
  * bilinear_demosaic() — per-channel bilinear interpolation of
                          the sampled channels (the textbook
                          baseline the narration describes).
  * edge_directed()     — gradient-corrected green (Hamilton-Adams
                          style direction choice) + color-difference
                          interpolation for red/blue.

  beat 1  the computed mosaic of the foliage plate fills the
          frame; zoom to a patch — one red site with its measured
          value, its missing cells marked "?", its green and blue
          neighbours identified; a 3x3 neighbourhood diagram.
  beat 2  bilinear reconstruction computed step by step on the
          patch (the four green neighbours averaging into the red
          site, then the four diagonal blues), then full-frame
          original vs bilinear, then a sharpness comparison crop:
          green channel reconstruction vs red channel.
  beat 3  a hard-edge crop from the facade plate: the bilinear
          render's REAL false-color fringing, magnified, beside
          the edge-directed render; a generated fine diagonal
          stripe pattern pushed through Bayer + bilinear so real
          moire appears, then repeated with a slight pre-blur
          (the optical low-pass filter, simulated).
  beat 4  the same raw mosaic rendered by both algorithms at a
          200% crop of detailed foliage, then the full finished
          photograph for the close.

Renders 1280x720 landscape and 720x1280 portrait at 30 fps, one
clip per beat and orientation, durations from the fitted Umbrella
takes (ffprobe / 0.92 + TAIL_PAD). Sentence anchors come from
timings.json (ASR-measured). Text is white (channel colors are
data colors, exempt); headlines are Title Case; chips are timed
to the spoken sentence.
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


# ---------- palette ------------------------------------------------------
BG = (13, 16, 24)
FG = (255, 255, 255)
MUT = (170, 178, 190)
PANEL = (16, 19, 27)
RCOL = (238, 92, 82)
GCOL = (96, 205, 110)
BCOL = (96, 150, 245)


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


# ---------- Bayer machinery (all computed) --------------------------------
def bayer_masks(h, w):
    """RGGB masks: (0,0)=R, (0,1)=G, (1,0)=G, (1,1)=B."""
    yy, xx = np.mgrid[0:h, 0:w]
    r = (yy % 2 == 0) & (xx % 2 == 0)
    b = (yy % 2 == 1) & (xx % 2 == 1)
    g = ~(r | b)
    return r, g, b


def bayer_sample(img):
    """img float (h,w,3) -> (mosaic single-channel, mosaic RGB view)."""
    h, w = img.shape[:2]
    rm, gm, bm = bayer_masks(h, w)
    mos = np.zeros((h, w), dtype=np.float64)
    mos[rm] = img[..., 0][rm]
    mos[gm] = img[..., 1][gm]
    mos[bm] = img[..., 2][bm]
    view = np.zeros_like(img)
    for c, m in enumerate((rm, gm, bm)):
        view[..., c][m] = mos[m]
    return mos, view


def _conv3(a, k):
    p = np.pad(a, 1, mode="edge")
    out = np.zeros_like(a)
    for i in range(3):
        for j in range(3):
            out += k[i, j] * p[i:i + a.shape[0], j:j + a.shape[1]]
    return out


_K = np.array([[1., 2., 1.], [2., 4., 2.], [1., 2., 1.]])


def _bilinear_channel(sampled, mask):
    num = _conv3(sampled, _K)
    den = _conv3(mask.astype(np.float64), _K)
    return np.where(den > 0, num / np.maximum(den, 1e-9), 0.0)


def bilinear_demosaic(mos):
    h, w = mos.shape
    rm, gm, bm = bayer_masks(h, w)
    out = np.zeros((h, w, 3))
    for c, m in enumerate((rm, gm, bm)):
        out[..., c] = _bilinear_channel(np.where(m, mos, 0.0), m)
    return out


def _shift(a, dy, dx):
    p = np.pad(a, 2, mode="edge")
    return p[2 + dy:2 + dy + a.shape[0], 2 + dx:2 + dx + a.shape[1]]


def edge_directed(mos):
    """Gradient-corrected green, then color-difference red/blue."""
    h, w = mos.shape
    rm, gm, bm = bayer_masks(h, w)
    g_samp = np.where(gm, mos, 0.0)
    # green estimates at R/B sites, both directions, with the
    # Hamilton-Adams second-order correction from the centre channel
    g_h = (g_samp, None)
    gl, gr = _shift(g_samp, 0, -1), _shift(g_samp, 0, 1)
    gu, gd = _shift(g_samp, -1, 0), _shift(g_samp, 1, 0)
    ml, mr = _shift(mos, 0, -2), _shift(mos, 0, 2)
    mu, md = _shift(mos, -2, 0), _shift(mos, 2, 0)
    est_h = (gl + gr) / 2.0 + (2 * mos - ml - mr) / 4.0
    est_v = (gu + gd) / 2.0 + (2 * mos - mu - md) / 4.0
    grad_h = np.abs(gl - gr) + np.abs(2 * mos - ml - mr)
    grad_v = np.abs(gu - gd) + np.abs(2 * mos - mu - md)
    g_est = np.where(grad_h < grad_v, est_h,
                     np.where(grad_v < grad_h, est_v, (est_h + est_v) / 2.0))
    green = np.where(gm, mos, g_est)
    out = np.zeros((h, w, 3))
    out[..., 1] = green
    for c, m in enumerate((rm, bm)):
        samp = np.where(m, mos, 0.0)
        diff = np.where(m, samp - green, 0.0)
        out[..., 0 if c == 0 else 2] = green + _bilinear_channel(diff, m)
    return np.clip(out, 0, 255)


# ---------- plates / precomputed renders ----------------------------------
_PLATES = {}


def plate(name):
    if name not in _PLATES:
        _PLATES[name] = np.asarray(
            Image.open(os.path.join(HERE, "plates", name)).convert("RGB"),
            dtype=np.float64)
    return _PLATES[name]


def cover(img, W, H):
    """Cover-crop float array img to (H, W)."""
    h, w = img.shape[:2]
    s = max(W / w, H / h)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    im = im.resize((int(w * s + 0.5), int(h * s + 0.5)), Image.LANCZOS)
    x = (im.width - W) // 2
    y = (im.height - H) // 2
    return np.asarray(im.crop((x, y, x + W, y + H)), dtype=np.float64)


_CACHE = {}


def renders(name, W, H):
    """(orig, mosaic_view, bilinear, edge) float arrays for a plate
    cover-cropped to the frame, all computed from the Bayer sample."""
    key = (name, W, H)
    if key not in _CACHE:
        orig = cover(plate(name), W, H)
        mos, view = bayer_sample(orig)
        _CACHE[key] = (orig, view, bilinear_demosaic(mos),
                       edge_directed(mos), mos)
    return _CACHE[key]


def seg_dur(i):
    p = os.path.join(HERE, "audio-umbrella", f"beat{i}.mp3")
    d = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
    return d / ATEMPO + TAIL_PAD.get(i, 0.0)


_T = json.load(open(os.path.join(HERE, "timings.json")))
BEATS = _T["beats"]


def sent_win(beat, idx):
    s = BEATS[beat - 1]["sentences"][idx]
    return s["start"], s["end"]


def in_win(t, beat, idx, gate=0.0):
    a, b = sent_win(beat, idx)
    return max(a, gate) <= t < b


# ---------- drawing helpers ------------------------------------------------
def chip(dr, x, y, text, size=24, color=FG, fill=(10, 12, 18), anchor="la"):
    f = FB(size)
    tw = dr.textlength(text, font=f)
    th = size * 1.35
    if anchor == "ma":
        x0, x1 = x - tw / 2 - 16, x + tw / 2 + 16
    else:
        x0, x1 = x - 16, x + tw + 16
    dr.rounded_rectangle([x0, y - 8, x1, y + th], 10, fill=fill + (235,)
                         if len(fill) == 3 else fill)
    dr.text((x - tw / 2 if anchor == "ma" else x, y), text, font=f,
            fill=color, anchor="la" if anchor == "ma" else "la")
    return x1


def headline(dr, cx, y, text, size=34):
    f = FB(size)
    tw = dr.textlength(text, font=f)
    while tw > 1120 and size > 20:
        size -= 2
        f = FB(size)
        tw = dr.textlength(text, font=f)
    dr.text((cx - tw / 2 + 2, y + 2), text, font=f, fill=(0, 0, 0))
    dr.text((cx - tw / 2, y), text, font=f, fill=FG)


def to_img(arr):
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def paste_cover(base, arr, box):
    x0, y0, x1, y1 = box
    im = to_img(arr).resize((x1 - x0, y1 - y0), Image.LANCZOS)
    base.paste(im, (x0, y0))
    return base


def frame_base(W, H):
    return Image.new("RGB", (W, H), BG)


def content_box(W, H):
    if W > H:
        return (36, 148, W - 36, H - 24)
    return (30, 196, W - 30, H - 30)


def gate(W):
    """Landscape: the build's header pill owns the top until ~2.9 s."""
    return 3.0 if W > 720 else 0.0


# ---------- shared scenes ---------------------------------------------------
def red_site_near(mos, fx, fy):
    """A red site whose neighbourhood is bright and varied, searched
    deterministically in a window around the (fx, fy) anchor."""
    h, w = mos.shape
    ax, ay = int(fx * w), int(fy * h)
    best, bs = (ax - ax % 2, ay - ay % 2), -1.0
    y0s = max(8, ay - 130)
    y0s -= y0s % 2
    x0s = max(8, ax - 170)
    x0s -= x0s % 2
    for cy in range(y0s, min(h - 9, ay + 130), 2):
        for cx in range(x0s, min(w - 9, ax + 170), 2):
            patch = mos[cy - 5:cy + 6, cx - 6:cx + 7]
            score = float(patch.mean() + patch.std() + mos[cy, cx])
            if score > bs:
                bs, best = score, (cx, cy)
    return best


def draw_grid(base, view, mos, cx, cy, nx, ny, x0, y0, cs, highlight=None,
              outline_sets=()):
    """Draw an nx-by-ny patch of mosaic cells centred near (cx, cy).
    outline_sets: list of (set-of-(dx,dy), color, width)."""
    dr = ImageDraw.Draw(base)
    ox, oy = cx - nx // 2, cy - ny // 2
    for j in range(ny):
        for i in range(nx):
            px, py = ox + i, oy + j
            col = tuple(int(v) for v in view[py, px])
            # darken empty channels are already 0 in the mosaic view;
            # floor the cell brightness so the grid reads on screen
            col = tuple(max(18, c) if c > 0 else 12 for c in col)
            X, Y = x0 + i * cs, y0 + j * cs
            dr.rectangle([X, Y, X + cs - 2, Y + cs - 2], fill=col)
    for cells, color, wd in outline_sets:
        for (dx, dy) in cells:
            i, j = dx + nx // 2, dy + ny // 2
            X, Y = x0 + i * cs, y0 + j * cs
            dr.rectangle([X, Y, X + cs - 2, Y + cs - 2], outline=color,
                         width=wd)
    if highlight is not None:
        dx, dy = highlight
        i, j = dx + nx // 2, dy + ny // 2
        X, Y = x0 + i * cs, y0 + j * cs
        dr.rectangle([X - 3, Y - 3, X + cs + 1, Y + cs + 1], outline=FG,
                     width=4)
    return dr


def channel_slots(dr, x, y, cs, rval, gfill, bfill):
    """The three channel slots of one pixel: R measured, G/B given as
    fill values or None for '?'."""
    labels = [("R", RCOL, rval), ("G", GCOL, gfill),
              ("B", BCOL, bfill)]
    for k, (lab, col, val) in enumerate(labels):
        X = x + k * (cs + 14)
        dr.rounded_rectangle([X, y, X + cs, y + cs], 10,
                             fill=(col[0] // 3, col[1] // 3, col[2] // 3))
        dr.text((X + 9, y + 6), lab, font=FB(20), fill=col)
        txt = "?" if val is None else f"{val:.0f}"
        f = FB(32)
        tw = dr.textlength(txt, font=f)
        dr.text((X + (cs - tw) / 2, y + cs - 44), txt, font=f, fill=FG)
    return x + 3 * cs + 28


# ---------- beat 1 -----------------------------------------------------------
def beat1(t, W, H):
    orig, view, bil, edg, mos = renders("foliage.jpg", W, H)
    im = frame_base(W, H)
    dr = ImageDraw.Draw(im)
    bx = content_box(W, H)
    g = gate(W)
    cx, cy = red_site_near(mos, 0.44, 0.46)
    rval = mos[cy, cx]
    if in_win(t, 1, 0):
        paste_cover(im, view, (0, 0, W, H))
        dr = ImageDraw.Draw(im)
        if t >= max(sent_win(1, 0)[0], g):
            chip(dr, W // 2, H - 110 if W > H else H - 150,
                 "The Raw Mosaic — One Color per Photosite",
                 size=27 if W > H else 24, anchor="ma")
    elif in_win(t, 1, 1) or in_win(t, 1, 2):
        s3 = in_win(t, 1, 2)
        nx, ny, cs = (11, 8, 46) if W > H else (9, 11, 62)
        gx = bx[0] + (30 if W > H else (W - nx * cs) // 2 - bx[0])
        gy = bx[1] + 30
        greens = {(0, -1), (0, 1), (-1, 0), (1, 0)}
        blues = {(-1, -1), (1, -1), (-1, 1), (1, 1)}
        sets = [({(0, 0)}, FG, 4)]
        if s3:
            sets += [(greens, GCOL, 4), (blues, BCOL, 4)]
        dr = draw_grid(im, view, mos, cx, cy, nx, ny, gx, gy, cs,
                       outline_sets=sets)
        sx = gx + nx * cs + 50 if W > H else gx
        sy = gy + 10 if W > H else gy + ny * cs + 36
        f = FB(28 if W > H else 26)
        dr.text((sx, sy), "One Red Photosite", font=f, fill=FG)
        dr.text((sx, sy + 44), f"Measured: R = {rval:.0f}",
                font=FR(26 if W > H else 24), fill=MUT)
        channel_slots(dr, sx, sy + 104, 74, rval,
                      None if s3 else -1 if False else None,
                      None)
        if s3:
            dr.text((sx, sy + 210),
                    "Green neighbors on four sides",
                    font=FR(25 if W > H else 23), fill=GCOL)
            dr.text((sx, sy + 248),
                    "Blue neighbors on the diagonals",
                    font=FR(25 if W > H else 23), fill=BCOL)
        else:
            chip(dr, sx, sy + 210, "A Finished Pixel Needs All Three",
                 size=25 if W > H else 23)
    else:
        # 3x3 neighbourhood diagram
        cs = 108 if W > H else 96
        gx = (W - 3 * cs) // 2
        gy = bx[1] + (70 if W > H else 120)
        cells = {(0, 0): RCOL, (0, -1): GCOL, (0, 1): GCOL,
                 (-1, 0): GCOL, (1, 0): GCOL, (-1, -1): BCOL,
                 (1, -1): BCOL, (-1, 1): BCOL, (1, 1): BCOL}
        vals = {(dx, dy): mos[cy + dy, cx + dx] for (dx, dy) in cells}
        for (dx, dy), col in cells.items():
            X, Y = gx + (dx + 1) * cs, gy + (dy + 1) * cs
            v = vals[(dx, dy)]
            fillc = tuple(max(16, int(v * c / 255)) if c else 14
                          for c in col)
            dr.rectangle([X + 2, Y + 2, X + cs - 2, Y + cs - 2],
                         fill=fillc)
            lab = "R" if col == RCOL else ("G" if col == GCOL else "B")
            dr.text((X + 12, Y + 10), lab, font=FB(26), fill=col)
            dr.text((X + 12, Y + cs - 42), f"{v:.0f}", font=FR(24),
                    fill=FG)
        headline(dr, W // 2, gy + 3 * cs + 34,
                 "Demosaicing — Reconstructing the Two Missing Colors",
                 size=30 if W > H else 26)
    return im


# ---------- beat 2 -----------------------------------------------------------
def beat2(t, W, H):
    orig, view, bil, edg, mos = renders("foliage.jpg", W, H)
    im = frame_base(W, H)
    dr = ImageDraw.Draw(im)
    bx = content_box(W, H)
    g = gate(W)
    cx, cy = red_site_near(mos, 0.44, 0.46)
    gv = [mos[cy - 1, cx], mos[cy + 1, cx], mos[cy, cx - 1], mos[cy, cx + 1]]
    bv = [mos[cy - 1, cx - 1], mos[cy - 1, cx + 1],
          mos[cy + 1, cx - 1], mos[cy + 1, cx + 1]]
    gmean, bmean = float(np.mean(gv)), float(np.mean(bv))
    if in_win(t, 2, 0) or in_win(t, 2, 1):
        s2 = in_win(t, 2, 1)
        nx = ny = 5
        cs = 74 if W > H else 66
        gx = bx[0] + 26
        gy = bx[1] + 46
        if W <= H:
            gx = (W - nx * cs) // 2
        greens = {(0, -1), (0, 1), (-1, 0), (1, 0)}
        blues = {(-1, -1), (1, -1), (-1, 1), (1, 1)}
        a2, b2 = sent_win(2, 1)
        half = (a2 + b2) / 2
        sets = [({(0, 0)}, FG, 4)]
        if s2 and t < half:
            sets.append((greens, GCOL, 5))
        elif s2:
            sets.append((blues, BCOL, 5))
        dr = draw_grid(im, view, mos, cx, cy, nx, ny, gx, gy, cs,
                       outline_sets=sets)
        sx = gx + nx * cs + 44 if W > H else gx
        sy = gy + 6 if W > H else gy + ny * cs + 30
        sz = 26 if W > H else 23
        if not s2:
            chip(dr, sx, sy, "The Simplest Estimate Is an Average",
                 size=sz)
            dr.text((sx, sy + 58), "Each missing color is borrowed",
                    font=FR(sz), fill=MUT)
            dr.text((sx, sy + 94), "from the neighbors that have it.",
                    font=FR(sz), fill=MUT)
        elif t < half:
            dr.text((sx, sy), "Green at the Red Site", font=FB(sz + 2),
                    fill=FG)
            dr.text((sx, sy + 52),
                    "G = (" + " + ".join(f"{v:.0f}" for v in gv) + ") / 4",
                    font=FR(sz), fill=GCOL)
            dr.text((sx, sy + 92), f"G = {gmean:.0f}", font=FB(sz + 4),
                    fill=FG)
        else:
            dr.text((sx, sy), "Blue at the Red Site", font=FB(sz + 2),
                    fill=FG)
            dr.text((sx, sy + 52),
                    "B = (" + " + ".join(f"{v:.0f}" for v in bv) + ") / 4",
                    font=FR(sz), fill=BCOL)
            dr.text((sx, sy + 92), f"B = {bmean:.0f}", font=FB(sz + 4),
                    fill=FG)
            recon = (mos[cy, cx], gmean, bmean)
            dr.text((sx, sy + 150), "The pixel, reconstructed:",
                    font=FR(sz), fill=MUT)
            channel_slots(dr, sx, sy + 196, 70, recon[0], recon[1],
                          recon[2])
    elif in_win(t, 2, 2):
        hw = (W - 70) // 2 if W > H else W - 60
        hh = 380 if W > H else 430
        y0 = bx[1] + 20
        if W > H:
            paste_cover(im, orig, (bx[0], y0, bx[0] + hw, y0 + hh))
            paste_cover(im, bil, (bx[0] + hw + 14, y0, bx[2], y0 + hh))
            dr = ImageDraw.Draw(im)
            chip(dr, bx[0] + hw // 2, y0 + hh + 18, "The Original",
                 size=25, anchor="ma")
            chip(dr, bx[0] + hw + 14 + hw // 2, y0 + hh + 18,
                 "Bilinear Demosaicing", size=25, anchor="ma")
        else:
            paste_cover(im, orig, (bx[0], y0, bx[2], y0 + hh))
            paste_cover(im, bil, (bx[0], y0 + hh + 64, bx[2],
                                  y0 + 2 * hh + 64))
            dr = ImageDraw.Draw(im)
            chip(dr, W // 2, y0 + hh + 12, "The Original", size=24,
                 anchor="ma")
            chip(dr, W // 2, y0 + 2 * hh + 76, "Bilinear Demosaicing",
                 size=24, anchor="ma")
    elif in_win(t, 2, 3):
        # sharpness comparison: reconstructed green vs red channel
        cw, chh = 300, 220
        x0c, y0c = int(0.52 * W), int(0.30 * H)
        gcrop = bil[y0c:y0c + chh, x0c:x0c + cw, 1]
        rcrop = bil[y0c:y0c + chh, x0c:x0c + cw, 0]
        # the honest sharpness measure: how much of each channel's
        # fine detail (high-pass) the reconstruction keeps, scored
        # against the original channel on this very crop — green,
        # sampled at twice the density, keeps far more
        def hp(a):
            return (-4 * a[1:-1, 1:-1] + a[:-2, 1:-1] + a[2:, 1:-1]
                    + a[1:-1, :-2] + a[1:-1, 2:]).ravel()
        oc = orig[y0c:y0c + chh, x0c:x0c + cw]
        gerr = float(np.corrcoef(hp(bil[y0c:y0c + chh, x0c:x0c + cw, 1]),
                                 hp(oc[..., 1]))[0, 1])
        rerr = float(np.corrcoef(hp(bil[y0c:y0c + chh, x0c:x0c + cw, 0]),
                                 hp(oc[..., 0]))[0, 1])
        pw = (W - 84) // 2 if W > H else W - 72
        ph = 330 if W > H else 400
        y0 = bx[1] + 16
        gimg = to_img(np.stack([gcrop] * 3, -1))
        rimg = to_img(np.stack([rcrop] * 3, -1))
        if W > H:
            im.paste(gimg.resize((pw, ph), Image.LANCZOS), (bx[0], y0))
            im.paste(rimg.resize((pw, ph), Image.LANCZOS),
                     (bx[0] + pw + 12, y0))
            dr = ImageDraw.Draw(im)
            chip(dr, bx[0] + pw // 2, y0 + ph + 16,
                 "Green Channel — Reconstructed", size=23, anchor="ma")
            chip(dr, bx[0] + pw + 12 + pw // 2, y0 + ph + 16,
                 "Red Channel — Reconstructed", size=23, anchor="ma")
            headline(dr, W // 2, y0 + ph + 78,
                     f"Fine Detail Kept vs the Original — "
                     f"Green {gerr:.2f}, Red {rerr:.2f}", size=27)
        else:
            im.paste(gimg.resize((pw, ph), Image.LANCZOS), (bx[0], y0))
            im.paste(rimg.resize((pw, ph), Image.LANCZOS),
                     (bx[0], y0 + ph + 70))
            dr = ImageDraw.Draw(im)
            chip(dr, W // 2, y0 + ph + 12,
                 "Green Channel — Reconstructed", size=22, anchor="ma")
            chip(dr, W // 2, y0 + 2 * ph + 82,
                 "Red Channel — Reconstructed", size=22, anchor="ma")
            headline(dr, W // 2, y0 + 2 * ph + 140,
                     f"Detail Kept — Green {gerr:.2f}, Red {rerr:.2f}",
                     size=25)
    else:
        paste_cover(im, bil, (0, 0, W, H))
        dr = ImageDraw.Draw(im)
        chip(dr, W // 2, H - 110 if W > H else H - 150,
             "Red and Blue Come Back Softer", size=27 if W > H else 24,
             anchor="ma")
    return im


# ---------- beat 3 -----------------------------------------------------------
_FACADE_CROP = {}


def facade_crop(W, H):
    """The 150x110 facade crop where bilinear's false color (its
    chroma error against the original) is strongest — computed."""
    if (W, H) not in _FACADE_CROP:
        orig, view, bil, edg, mos = renders("facade.jpg", W, H)
        d = bil - orig
        err = (np.abs(d[..., 0] - d[..., 1]) + np.abs(d[..., 1] - d[..., 2])
               + np.abs(d[..., 0] - d[..., 2])) / 3.0
        cw, chh = 150, 110
        best, bs = (0, 0), -1
        for yy in range(0, H - chh, 30):
            for xx in range(0, W - cw, 30):
                s = float(err[yy:yy + chh, xx:xx + cw].mean())
                if s > bs:
                    bs, best = s, (xx, yy)
        _FACADE_CROP[(W, H)] = best
    return _FACADE_CROP[(W, H)]


def stripe_pattern(w, h):
    yy, xx = np.mgrid[0:h, 0:w]
    ph = 2 * np.pi * (xx * 0.83 + yy * 0.55) / 2.9
    v = 128 + 105 * np.sign(np.sin(ph))
    return np.stack([v, v, v], axis=-1).astype(np.float64)


def moire_pair(w, h):
    pat = stripe_pattern(w, h)
    mos, _ = bayer_sample(pat)
    plain = bilinear_demosaic(mos)
    blurred = np.asarray(Image.fromarray(pat.astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(1.1)), dtype=np.float64)
    mos2, _ = bayer_sample(blurred)
    olpf = bilinear_demosaic(mos2)
    return plain, olpf


_MOIRE = {}


def beat3(t, W, H):
    orig, view, bil, edg, mos = renders("facade.jpg", W, H)
    im = frame_base(W, H)
    dr = ImageDraw.Draw(im)
    bx = content_box(W, H)
    g = gate(W)
    ex, ey = facade_crop(W, H)
    cw, chh = 150, 110
    bcrop = bil[ey:ey + chh, ex:ex + cw]
    ecrop = edg[ey:ey + chh, ex:ex + cw]
    if in_win(t, 3, 0):
        paste_cover(im, orig, (0, 0, W, H))
        dr = ImageDraw.Draw(im)
        if t >= max(sent_win(3, 0)[0], g):
            chip(dr, W // 2, H - 110 if W > H else H - 150,
                 "Edges — Where Averaging Fails",
                 size=27 if W > H else 24, anchor="ma")
    elif in_win(t, 3, 1):
        pw = W - 2 * bx[0]
        ph = pw * chh // cw
        if ph > bx[3] - bx[1] - 90:
            ph = bx[3] - bx[1] - 90
            pw = ph * cw // chh
        x0 = (W - pw) // 2
        y0 = bx[1] + 10
        im.paste(to_img(bcrop).resize((pw, ph), Image.NEAREST), (x0, y0))
        dr = ImageDraw.Draw(im)
        chip(dr, W // 2, y0 + ph + 20,
             "Bilinear at a Hard Edge — False Color Fringes (Magnified)",
             size=25 if W > H else 21, anchor="ma")
    elif in_win(t, 3, 2) or in_win(t, 3, 3):
        pw = 560
        ph = pw * chh // cw
        y0 = bx[1] + 16
        if W > H:
            x0 = (W - 2 * pw - 12) // 2
            im.paste(to_img(bcrop).resize((pw, ph), Image.NEAREST),
                     (x0, y0))
            im.paste(to_img(ecrop).resize((pw, ph), Image.NEAREST),
                     (x0 + pw + 12, y0))
            dr = ImageDraw.Draw(im)
            chip(dr, x0 + pw // 2, y0 + ph + 16,
                 "Averaging Across the Edge", size=23, anchor="ma")
            chip(dr, x0 + pw + 12 + pw // 2, y0 + ph + 16,
                 "Interpolating Along the Edge", size=23, anchor="ma")
        else:
            x0 = (W - pw) // 2
            im.paste(to_img(bcrop).resize((pw, ph), Image.NEAREST),
                     (x0, y0))
            im.paste(to_img(ecrop).resize((pw, ph), Image.NEAREST),
                     (x0, y0 + ph + 70))
            dr = ImageDraw.Draw(im)
            chip(dr, W // 2, y0 + ph + 12, "Averaging Across the Edge",
                 size=22, anchor="ma")
            chip(dr, W // 2, y0 + 2 * ph + 82,
                 "Interpolating Along the Edge", size=22, anchor="ma")
        if in_win(t, 3, 3):
            headline(dr, W // 2, 648 if W > H else 1196,
                     "Along the Edge, Never Across It",
                     size=28 if W > H else 25)
    elif in_win(t, 3, 4):
        pw = W - 2 * bx[0] if W > H else W - 72
        ph = 400 if W > H else 520
        if (pw, ph) not in _MOIRE:
            _MOIRE[(pw, ph)] = moire_pair(pw, ph)
        plain, olpf = _MOIRE[(pw, ph)]
        y0 = bx[1] + 10
        im.paste(to_img(plain), ((W - pw) // 2, y0))
        dr = ImageDraw.Draw(im)
        chip(dr, W // 2, y0 + ph + 20,
             "Fine Diagonal Stripes Through Bayer + Bilinear — Moire",
             size=25 if W > H else 21, anchor="ma")
    else:
        pw = (W - 84) // 2 if W > H else W - 72
        ph = 400 if W > H else 430
        key = (pw * 2 + 12, ph) if W > H else (pw, ph)
        # recompute the pair at the single-panel size used above
        pw1 = W - 2 * bx[0] if W > H else W - 72
        if (pw1, ph) not in _MOIRE:
            _MOIRE[(pw1, ph)] = moire_pair(pw1, ph)
        plain, olpf = _MOIRE[(pw1, ph)]
        y0 = bx[1] + 10
        if W > H:
            hw = (W - 84) // 2
            hh = hw * ph // pw1
            im.paste(to_img(plain).resize((hw, hh), Image.LANCZOS),
                     (bx[0], y0))
            im.paste(to_img(olpf).resize((hw, hh), Image.LANCZOS),
                     (bx[0] + hw + 12, y0))
            dr = ImageDraw.Draw(im)
            chip(dr, bx[0] + hw // 2, y0 + hh + 16,
                 "No Low-Pass Filter", size=23, anchor="ma")
            chip(dr, bx[0] + hw + 12 + hw // 2, y0 + hh + 16,
                 "Optical Low-Pass Filter (Simulated Blur)",
                 size=23, anchor="ma")
        else:
            im.paste(to_img(plain).resize((pw, ph), Image.LANCZOS),
                     (bx[0], y0))
            im.paste(to_img(olpf).resize((pw, ph), Image.LANCZOS),
                     (bx[0], y0 + ph + 70))
            dr = ImageDraw.Draw(im)
            chip(dr, W // 2, y0 + ph + 12, "No Low-Pass Filter",
                 size=22, anchor="ma")
            chip(dr, W // 2, y0 + 2 * ph + 82,
                 "Optical Low-Pass Filter (Simulated Blur)", size=22,
                 anchor="ma")
    return im


# ---------- beat 4 -----------------------------------------------------------
def beat4(t, W, H):
    orig, view, bil, edg, mos = renders("foliage.jpg", W, H)
    im = frame_base(W, H)
    dr = ImageDraw.Draw(im)
    bx = content_box(W, H)
    g = gate(W)
    if in_win(t, 4, 0) or in_win(t, 4, 1):
        paste_cover(im, orig, (0, 0, W, H))
        dr = ImageDraw.Draw(im)
        if t >= max(sent_win(4, 0)[0], g):
            chip(dr, W // 2, H - 110 if W > H else H - 150,
                 "The Finished Photograph", size=27 if W > H else 24,
                 anchor="ma")
    elif in_win(t, 4, 2) or in_win(t, 4, 3):
        cw, chh = 280, 200
        x0c, y0c = int(0.30 * W), int(0.34 * H)
        bcrop = bil[y0c:y0c + chh, x0c:x0c + cw]
        ecrop = edg[y0c:y0c + chh, x0c:x0c + cw]
        pw = (W - 84) // 2 if W > H else 560
        ph = pw * chh // cw
        y0 = bx[1] + 16
        s4 = in_win(t, 4, 3)
        htext = ("The Sensor Proposes; Demosaicing Disposes" if s4 else
                 "Same Raw Mosaic, Two Estimates — 200% Crop")
        if W > H:
            im.paste(to_img(bcrop).resize((pw, ph), Image.LANCZOS),
                     (bx[0], y0))
            im.paste(to_img(ecrop).resize((pw, ph), Image.LANCZOS),
                     (bx[0] + pw + 12, y0))
            dr = ImageDraw.Draw(im)
            chip(dr, bx[0] + pw // 2, y0 + ph + 16,
                 "Converter A — Bilinear", size=23, anchor="ma")
            chip(dr, bx[0] + pw + 12 + pw // 2, y0 + ph + 16,
                 "Converter B — Edge-Directed", size=23, anchor="ma")
            headline(dr, W // 2, y0 + ph + 78, htext, size=27)
        else:
            x0 = (W - pw) // 2
            im.paste(to_img(bcrop).resize((pw, ph), Image.LANCZOS),
                     (x0, y0))
            im.paste(to_img(ecrop).resize((pw, ph), Image.LANCZOS),
                     (x0, y0 + ph + 70))
            dr = ImageDraw.Draw(im)
            chip(dr, W // 2, y0 + ph + 12, "Converter A — Bilinear",
                 size=22, anchor="ma")
            chip(dr, W // 2, y0 + 2 * ph + 82,
                 "Converter B — Edge-Directed", size=22, anchor="ma")
            headline(dr, W // 2, y0 + 2 * ph + 140,
                     "The Sensor Proposes; Demosaicing Disposes"
                     if s4 else "Same Raw Mosaic, Two Estimates",
                     size=25)
    elif in_win(t, 4, 4):
        paste_cover(im, view, (0, 0, W, H))
        dr = ImageDraw.Draw(im)
        chip(dr, W // 2, H - 110 if W > H else H - 150,
             "The Proposal Itself, Untouched", size=27 if W > H else 24,
             anchor="ma")
    else:
        paste_cover(im, view, (0, 0, W, H))
        dr = ImageDraw.Draw(im)
        chip(dr, W // 2, H - 110 if W > H else H - 150,
             "Next: Camera RAW — the File That Keeps the Mosaic",
             size=26 if W > H else 22, anchor="ma")
    return im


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
