#!/usr/bin/env python3
"""Programmatic diagrams for Episode 4 — drawn, never generated.

Shared by make_clips.py (1280x720 beat stills) and panels.py (portrait
panels). The chromaticity shoehorn uses the real CIE 1931 spectral-locus
xy coordinates given in the episode brief; fill colors are computed from
xy -> XYZ -> linear sRGB -> gamma, so the diagram is the genuine shape
in approximately its genuine colors.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FD = "/usr/share/fonts/truetype/dejavu"
FB = f"{FD}/DejaVuSans-Bold.ttf"
FR = f"{FD}/DejaVuSans.ttf"
DARK = (16, 16, 20)

# CIE 1931 spectral locus (x, y), 380nm -> 700nm (from the episode brief)
LOCUS = [
    (0.174, 0.005), (0.173, 0.005), (0.171, 0.005), (0.164, 0.011),
    (0.157, 0.018), (0.144, 0.030), (0.124, 0.058), (0.091, 0.133),
    (0.045, 0.295), (0.008, 0.538), (0.014, 0.750), (0.074, 0.834),
    (0.155, 0.806), (0.230, 0.754), (0.302, 0.692), (0.373, 0.625),
    (0.444, 0.555), (0.513, 0.487), (0.575, 0.424), (0.627, 0.373),
    (0.665, 0.335), (0.691, 0.308), (0.707, 0.293), (0.726, 0.274),
    (0.735, 0.265),
]


def _xy_to_rgb(x, y, lum=0.85):
    """xy + luminance -> gamma sRGB array (values clipped 0..1)."""
    y_safe = np.maximum(y, 1e-4)
    X = x / y_safe * lum
    Y = np.full_like(x, lum)
    Z = (1.0 - x - y) / y_safe * lum
    r = 3.2406 * X - 1.5372 * Y - 0.4986 * Z
    g = -0.9689 * X + 1.8758 * Y + 0.0415 * Z
    b = 0.0557 * X - 0.2040 * Y + 1.0570 * Z
    rgb = np.stack([r, g, b], axis=-1)
    rgb = np.clip(rgb, 0, None)
    rgb = np.where(rgb <= 0.0031308, 12.92 * rgb,
                   1.055 * np.power(np.maximum(rgb, 0), 1 / 2.4) - 0.055)
    return np.clip(rgb, 0, 1)


def chromaticity(w, h, mixing=False, labels=False):
    """CIE 1931 chromaticity diagram as an RGB image of size (w, h)."""
    im = Image.new("RGB", (w, h), DARK)
    # plot box: x in [-0.06, 0.86], y in [-0.06, 0.96]
    x0, x1, y0, y1 = -0.06, 0.86, -0.06, 0.96
    pw, ph = w, h

    def px(x):
        return (x - x0) / (x1 - x0) * pw

    def py(y):
        return ph - (y - y0) / (y1 - y0) * ph

    xs = (np.arange(pw) / pw) * (x1 - x0) + x0
    ys = (1 - np.arange(ph) / ph) * (y1 - y0) + y0
    gx, gy = np.meshgrid(xs, ys)
    mask_im = Image.new("L", (pw, ph), 0)
    md = ImageDraw.Draw(mask_im)
    poly = [(px(x), py(y)) for x, y in LOCUS]
    md.polygon(poly, fill=255)
    mask = np.asarray(mask_im) > 0
    rgb = _xy_to_rgb(gx, gy)
    col = (rgb * 255).astype(np.uint8)
    arr = np.asarray(im).copy()
    arr[mask] = col[mask]
    im = Image.fromarray(arr)
    dr = ImageDraw.Draw(im)
    dr.line(poly + [poly[0]], fill=(245, 245, 245), width=max(2, w // 320))
    if mixing:
        # two endpoint colors + the straight mixing line between them
        a = (0.10, 0.55)   # green-cyan region
        b = (0.62, 0.33)   # orange-red region
        pa, pb = (px(a[0]), py(a[1])), (px(b[0]), py(b[1]))
        dr.line([pa, pb], fill=(255, 255, 255), width=max(3, w // 200))
        r = max(9, w // 60)
        for p, xy in ((pa, a), (pb, b)):
            c = tuple(int(v * 255) for v in _xy_to_rgb(
                np.array([xy[0]]), np.array([xy[1]]))[0])
            dr.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r],
                       fill=c, outline=(255, 255, 255), width=3)
        mid = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2)
        dr.ellipse([mid[0] - r * 0.7, mid[1] - r * 0.7,
                    mid[0] + r * 0.7, mid[1] + r * 0.7],
                   fill=(255, 240, 200), outline=(255, 255, 255), width=2)
    if labels:
        f = ImageFont.truetype(FB, max(16, w // 34))
        dr.text((px(0.30), py(0.60)), "x", font=f, fill=(255, 255, 255))
        dr.text((px(0.02), py(0.90)), "y", font=f, fill=(255, 255, 255))
    return im


def cone_curves(w, h, labels=True):
    """L/M/S cone sensitivity curves as an RGB image of size (w, h)."""
    im = Image.new("RGB", (w, h), DARK)
    dr = ImageDraw.Draw(im)
    lam = np.linspace(380, 700, 641)

    def gauss(c, s):
        return np.exp(-0.5 * ((lam - c) / s) ** 2)

    curves = [
        (gauss(445, 34), (90, 140, 255), "S"),
        (gauss(535, 46), (80, 220, 120), "M"),
        (gauss(565, 55), (255, 90, 70), "L"),
    ]
    x_lo, x_hi = 40, w - 20
    y_base, y_top = h - 46, 96

    def px(l):
        return x_lo + (l - 380) / 320 * (x_hi - x_lo)

    def py(v):
        return y_base - v * (y_base - y_top)

    # spectrum strip under the axis
    strip = chromaticity_strip(x_hi - x_lo, 14)
    im.paste(strip, (x_lo, y_base + 8))
    dr = ImageDraw.Draw(im)
    dr.line([x_lo, y_base, x_hi, y_base], fill=(120, 120, 128), width=2)
    for resp, col, name in curves:
        pts = [(px(l), py(v)) for l, v in zip(lam, resp)]
        fill_im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        fd = ImageDraw.Draw(fill_im)
        fd.polygon(pts + [(px(700), y_base), (px(380), y_base)],
                   fill=col + (70,))
        im.paste(Image.alpha_composite(im.convert("RGBA"), fill_im).convert("RGB"), (0, 0))
        dr = ImageDraw.Draw(im)
        dr.line(pts, fill=col, width=max(3, w // 260))
        if labels:
            peak_l = lam[int(np.argmax(resp))]
            f = ImageFont.truetype(FB, max(20, w // 30))
            dr.text((px(peak_l) - 10, py(1.0) - f.size - 8),
                    name, font=f, fill=col)
    return im


def chromaticity_strip(w, h):
    """A horizontal visible-spectrum gradient strip."""
    lam = np.linspace(380, 700, w)
    # wavelength -> approximate xy via locus interpolation
    wl = np.array([380, 400, 420, 440, 450, 460, 470, 480, 490, 500, 510,
                   520, 530, 540, 550, 560, 570, 580, 590, 600, 610, 620,
                   630, 650, 700])
    lx = np.array([p[0] for p in LOCUS])
    ly = np.array([p[1] for p in LOCUS])
    x = np.interp(lam, wl, lx)
    y = np.interp(lam, wl, ly)
    rgb = _xy_to_rgb(x, y, lum=0.9)
    row = (rgb * 255).astype(np.uint8)
    arr = np.tile(row[np.newaxis, :, :], (h, 1, 1))
    return Image.fromarray(arr)


SWATCH_COLORS = [
    (200, 30, 45), (235, 110, 30), (245, 180, 30), (120, 190, 60),
    (30, 170, 120), (30, 140, 200), (60, 80, 190), (130, 60, 180),
    (200, 60, 140), (150, 100, 70), (90, 90, 100), (230, 225, 215),
]


def swatch_fan(w, h):
    """A fan of color swatch cards rotating around a bottom pivot (no text).

    Each card is drawn on a square canvas with the card's bottom-center at
    the canvas center, so PIL's center rotation is a true fan pivot."""
    im = Image.new("RGB", (w, h), DARK)
    cw, ch = int(w * 0.20), int(h * 0.88)
    S = 2 * ch + 80  # card reaches ch above the center pivot; canvas must fit it
    pivot = (w // 2, int(h * 0.98))
    n = 9
    for i in range(n):
        ang = -62 + i * (124 / (n - 1))
        canvas = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        cd = ImageDraw.Draw(canvas)
        cx, cy = S // 2, S // 2
        col = SWATCH_COLORS[i % len(SWATCH_COLORS)]
        cd.rounded_rectangle([cx - cw // 2, cy - ch, cx + cw // 2, cy], 18,
                             fill=col + (255,), outline=(240, 240, 240), width=6)
        cd.rectangle([cx - cw // 2, cy - int(ch * 0.26), cx + cw // 2, cy],
                     fill=(245, 245, 245, 255))
        rot = canvas.rotate(ang, resample=Image.BICUBIC)
        im.paste(rot, (pivot[0] - S // 2, pivot[1] - S // 2), rot)
    # pivot bolt
    dr = ImageDraw.Draw(im)
    dr.ellipse([pivot[0] - 16, pivot[1] - 16, pivot[0] + 16, pivot[1] + 16],
               fill=(200, 200, 205), outline=(90, 90, 96), width=3)
    return im


def swatch_grid(dr, x, y, cols=6, rows=2, cw=96, ch=118, gap=14):
    """Panel swatch grid: color chips with a small blank label tab
    (numbers suggested by pure rectangles, no text)."""
    for r in range(rows):
        for c in range(cols):
            i = r * cols + c
            col = SWATCH_COLORS[i % len(SWATCH_COLORS)]
            xx, yy = x + c * (cw + gap), y + r * (ch + gap)
            dr.rounded_rectangle([xx, yy, xx + cw, yy + ch], 8,
                                 fill=col, outline=(90, 90, 96), width=2)
            dr.rectangle([xx, yy + ch - 30, xx + cw, yy + ch],
                         fill=(245, 245, 245))
            dr.rectangle([xx + 14, yy + ch - 20, xx + cw - 30, yy + ch - 12],
                         fill=(150, 150, 155))
