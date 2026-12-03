#!/usr/bin/env python3
"""Animated diagram renderer for Episode 4 — v2 visual standard.

The diagram itself animates: curves trace, markers travel, values update.
No Ken Burns / zoompan anywhere. All on-screen text is programmatic here
(localizable). Used by make_clips.py (1280x720) and make_portrait_clips.py
(720x1280 native). Beats 2 and 6 are generated clips — their overlays are
drawn by make_clips.py / make_portrait_clips.py onto the real frames.
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import diagrams as D

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BG = (16, 16, 20)
FG = (240, 240, 235)
MUT = (175, 175, 170)
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)
LCOL, MCOL, SCOL = (255, 90, 70), (80, 220, 120), (90, 140, 255)


def F(p, s):
    return ImageFont.truetype(p, s)


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


# ---------------------------------------------------------------- cones
LAM = np.linspace(380, 700, 641)


def _gauss(c, s):
    return np.exp(-0.5 * ((LAM - c) / s) ** 2)


CURVES = [(_gauss(565, 55), LCOL, "L", 565), (_gauss(535, 46), MCOL, "M", 535),
          (_gauss(445, 34), SCOL, "S", 445)]


def resp_at(lam_v):
    return [float(np.exp(-0.5 * ((lam_v - c) / s) ** 2)) for _, _, _, c in
            [(0, 0, 0, 565), (0, 0, 0, 535), (0, 0, 0, 445)]] if False else [
        float(np.exp(-0.5 * ((lam_v - 565) / 55) ** 2)),
        float(np.exp(-0.5 * ((lam_v - 535) / 46) ** 2)),
        float(np.exp(-0.5 * ((lam_v - 445) / 34) ** 2))]


def draw_b1(W, H, t, trace_dur=3.0, sweep_start=3.2, sweep_period=6.0):
    im = Image.new("RGB", (W, H), BG)
    land = W > H
    mx = 56 if land else 36
    plot_w = (W - 2 * mx - 300) if land else (W - 2 * mx)
    plot_h = int(H * 0.52) if land else int(H * 0.34)
    x_lo, y_base = mx, (150 if land else 190) + plot_h
    y_top = y_base - plot_h

    def px(l):
        return x_lo + (l - 380) / 320 * plot_w

    def py(v):
        return y_base - v * (y_base - y_top)

    strip = D.chromaticity_strip(int(plot_w), 14)
    im.paste(strip, (int(x_lo), int(y_base + 10)))
    dr = ImageDraw.Draw(im)
    dr.line([x_lo, y_base, x_lo + plot_w, y_base], fill=(120, 120, 128), width=2)
    # curves trace progressively over the first trace_dur seconds
    prog = ease(t / trace_dur)
    n = max(2, int(641 * prog))
    for resp, col, name, peak in CURVES:
        pts = [(px(l), py(v)) for l, v in zip(LAM[:n], resp[:n])]
        if len(pts) > 1:
            dr.line(pts, fill=col, width=5)
        if prog >= 1:
            dr.text((px(peak) - 11, py(1.0) - 44), name, font=F(FB, 34), fill=col)
    for lv in (400, 500, 600, 700):
        dr.text((px(lv) - 16, y_base + 32), str(lv), font=F(FR, 20), fill=MUT)
    dr.text((x_lo + plot_w - 60, y_base + 32), "nm", font=F(FR, 20), fill=MUT)
    # travelling wavelength marker + live L/M/S bars (after the trace)
    if t > sweep_start:
        u = ((t - sweep_start) % sweep_period) / sweep_period
        lam_v = 380 + 320 * (u if u < 0.5 else 1 - (u - 0.5) * 2) if False else \
            380 + 320 * (0.5 - 0.5 * math.cos(u * 2 * math.pi))
        dr.line([px(lam_v), y_top - 6, px(lam_v), y_base], fill=(255, 255, 255), width=2)
        dr.ellipse([px(lam_v) - 7, y_top - 13, px(lam_v) + 7, y_top + 1],
                   fill=(255, 210, 60))
        vals = resp_at(lam_v)
        bx = (x_lo + plot_w + 44) if land else mx
        by = (y_top + 10) if land else (y_base + 84)
        dr.text((bx, by), f"{lam_v:.0f} nm", font=F(FB, 40), fill=ACC_TXT)
        for i, (v, col, name) in enumerate(zip(vals, (LCOL, MCOL, SCOL), "LMS")):
            yy = by + 64 + i * (54 if land else 58)
            dr.text((bx, yy), name, font=F(FB, 30), fill=col)
            bw = 170 if land else 380
            dr.rectangle([bx + 44, yy + 4, bx + 44 + bw, yy + 30],
                         outline=(90, 90, 98), width=2)
            dr.rectangle([bx + 44, yy + 4, bx + 44 + max(3, bw * v), yy + 30], fill=col)
            dr.text((bx + 52 + bw, yy), f"{v:.2f}", font=F(FR, 26), fill=FG)
    if land:
        dr.text((mx, H - 56), "Any color = three numbers: how hard each cone type is firing",
                font=F(FR, 25), fill=MUT)
    else:
        # raised above the burned-in caption zone (QA grab, Nov 26)
        dr.text((mx, H - 320), "Any color = three numbers:", font=F(FB, 30), fill=FG)
        dr.text((mx, H - 276), "how hard each cone type is firing", font=F(FR, 28), fill=MUT)
    return im


# ------------------------------------------------------------- eye scene
# Beam phases for the eye scene: (wavelength nm or None for white, colour).
_BEAMS = [(610, (255, 100, 40)), (530, (80, 255, 120)),
          (450, (90, 140, 255)), (None, (255, 244, 214))]


def draw_b1_eye(W, H, t, dur):
    """Beat 1 scene A (Nov 28, 2026 rework): light entering a cross-section
    eye, bending through the lens and firing the cone cells on the retina.
    The beam tint cycles long / medium / short wavelength, then white;
    each cone's flare is its Gaussian response to that wavelength
    (resp_at) times a focal falloff, so the firing pattern previews the
    sweep diagram that follows. Labels are programmatic (localizable)."""
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im, "RGBA")
    land = W > H
    if land:
        cx, cy, R = 618, 392, 232
        lab_f = F(FR, 23)
    else:
        cx, cy, R = 360, 552, 208
        lab_f = F(FR, 26)
    intro = ease(t / 1.2)

    def A(a):
        return int(255 * a * intro)

    # beam phase + envelope
    P0, P = 1.5, 2.7
    if t < P0:
        beam_lam, beam_col, env, u_trav = None, None, 0.0, 0.0
    else:
        k = int((t - P0) / P)
        lt = (t - P0) - k * P
        beam_lam, beam_col = _BEAMS[k % len(_BEAMS)]
        u_trav = ease(lt / 0.85)
        if lt < 0.8:
            env = 0.0
        else:
            env = min(1.0, (lt - 0.8) / 0.25)
            if lt > 2.1:
                env *= max(0.25, 1.0 - (lt - 2.1) / 0.6 * 0.75)
    if env == 0.0:
        resp = [0.0, 0.0, 0.0]
    elif beam_lam is None:  # white beam fires all three types together
        resp = [0.8, 0.8, 0.8]
    else:
        resp = resp_at(beam_lam)

    # ---- light rays (behind the eye structure's front elements)
    Fx, Fy = cx + (R - 14), cy
    lens_x = cx - R + R * 0.38
    corn_x = cx - R * 1.08
    if beam_col is not None:
        for dy in (-R * 0.34, 0.0, R * 0.34):
            pts = [(16, cy + dy), (corn_x, cy + dy),
                   (lens_x, cy + dy * 0.52), (Fx, Fy)]
            lens_seg = []
            acc = 0.0
            for i in range(len(pts) - 1):
                seg = math.hypot(pts[i + 1][0] - pts[i][0],
                                 pts[i + 1][1] - pts[i][1])
                lens_seg.append(seg)
                acc += seg
            base_a = 46 if env <= 0 else 120
            dr.line(pts, fill=beam_col + (A(base_a / 255.0),), width=3)
            # travelling pulse along the path
            s = u_trav * acc
            done = 0.0
            for i, seg in enumerate(lens_seg):
                if done + seg >= s:
                    f = 0.0 if seg == 0 else (s - done) / seg
                    px_ = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f
                    py_ = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
                    dr.ellipse([px_ - 11, py_ - 11, px_ + 11, py_ + 11],
                               fill=beam_col + (A(0.30),))
                    dr.ellipse([px_ - 5, py_ - 5, px_ + 5, py_ + 5],
                               fill=(255, 255, 255, A(0.95)))
                    break
                done += seg
        if env > 0:  # focal glow where the rays land
            gr = R * 0.17
            dr.ellipse([Fx - gr, Fy - gr, Fx + gr, Fy + gr],
                       fill=beam_col + (A(0.20 * env),))

    # ---- eyeball + retina (optic nerve first, so the retina arc covers
    # its root; it exits below the cone row)
    na = math.radians(43)
    n0 = (cx + (R - 10) * math.cos(na), cy + (R - 10) * math.sin(na))
    n1 = (cx + (R + 52) * math.cos(na), cy + (R + 52) * math.sin(na))
    dr.line([n0, n1], fill=(130, 74, 62, A(0.8)), width=max(8, int(R * 0.09)))
    dr.ellipse([cx - R, cy - R, cx + R, cy + R],
               outline=(205, 205, 215, A(0.9)), width=3)
    inset = 7
    dr.arc([cx - R + inset, cy - R + inset, cx + R - inset, cy + R - inset],
           start=-58, end=58, fill=(150, 64, 56, A(0.85)),
           width=max(8, int(R * 0.07)))

    # ---- cone cells on the retina (types repeat L, M, S top to bottom)
    cone_cols = (LCOL, MCOL, SCOL)
    for i in range(9):
        a_deg = -36 + i * 9
        a = math.radians(a_deg)
        typ = i % 3
        fall = math.exp(-0.5 * (a_deg / 24.0) ** 2)
        fire = resp[typ] * fall * env
        bx_, by_ = cx + (R - 6) * math.cos(a), cy + (R - 6) * math.sin(a)
        tx_, ty_ = cx + (R - 6 - R * 0.11) * math.cos(a), \
            cy + (R - 6 - R * 0.11) * math.sin(a)
        # tangential half-width direction
        gx, gy = -math.sin(a), math.cos(a)
        hw = R * 0.042
        if fire > 0.03:  # halo first, under the cell
            mx_, my_ = (bx_ + tx_) / 2, (by_ + ty_) / 2
            hr = R * 0.11
            dr.ellipse([mx_ - hr, my_ - hr, mx_ + hr, my_ + hr],
                       fill=cone_cols[typ] + (A(0.42 * fire),))
        dim = 0.38 + 0.62 * fire
        col = tuple(int(c * dim) for c in cone_cols[typ])
        dr.polygon([(bx_ - gx * hw, by_ - gy * hw),
                    (bx_ + gx * hw, by_ + gy * hw), (tx_, ty_)],
                   fill=col + (A(1.0),))

    # ---- cornea (offset-circle arc bulging past the eyeball's front)
    ccx, crad = cx - R * 0.30, R * 0.78
    dr.arc([ccx - crad, cy - crad, ccx + crad, cy + crad], start=128, end=232,
           fill=(170, 200, 255, A(0.85)), width=3)
    # ---- iris + pupil + lens
    iris_x = cx - R + R * 0.22
    dr.ellipse([iris_x - R * 0.05, cy - R * 0.31, iris_x + R * 0.05,
                cy + R * 0.31], fill=(150, 100, 45, A(0.95)))
    dr.ellipse([iris_x - R * 0.022, cy - R * 0.15, iris_x + R * 0.022,
                cy + R * 0.15], fill=(5, 5, 8, A(1.0)))
    dr.ellipse([lens_x - R * 0.15, cy - R * 0.39, lens_x + R * 0.15,
                cy + R * 0.39], fill=(160, 200, 255, A(0.20)),
               outline=(180, 210, 255, A(0.85)), width=2)

    # ---- labels with leader lines (sentence case, standard 11)
    if land:
        labs = [("Cornea", (228, 218), (corn_x + 4, cy - 46)),
                ("Lens", (lens_x - 30, cy + R + 16),
                 (lens_x, cy + R * 0.39)),
                ("Retina", (cx + R + 16, cy - R * 0.62),
                 (cx + (R - 8) * math.cos(math.radians(-40)),
                  cy + (R - 8) * math.sin(math.radians(-40))))]
        cones_at = (cx + R - 210, cy + R + 16)
    else:
        labs = [("Cornea", (36, 262), (corn_x + 4, cy - 46)),
                ("Lens", (170, cy + R + 34), (lens_x, cy + R * 0.39)),
                ("Retina", (492, 318),
                 (cx + (R - 8) * math.cos(math.radians(-40)),
                  cy + (R - 8) * math.sin(math.radians(-40))))]
        cones_at = (424, cy + R + 78)
    for txt, (lx, ly), (pxl, pyl) in labs:
        dr.line([(lx + 6, ly + 26), (pxl, pyl)], fill=(150, 150, 158, A(0.8)),
                width=2)
        dr.text((lx, ly), txt, font=lab_f, fill=(232, 232, 228, A(1.0)))
    # "Cones — L M S" with the letters in their cone colours
    lx, ly = cones_at
    ca = math.radians(32)
    cpt = (cx + (R - 16) * math.cos(ca), cy + (R - 16) * math.sin(ca))
    dr.line([(lx + 6, ly + 4), cpt], fill=(150, 150, 158, A(0.8)), width=2)
    dr.text((lx, ly), "Cones — ", font=lab_f, fill=(232, 232, 228, A(1.0)))
    xoff = lx + dr.textlength("Cones — ", font=lab_f)
    for ch, cc in zip("LMS", cone_cols):
        dr.text((xoff, ly), ch, font=lab_f, fill=cc + (A(1.0),))
        xoff += dr.textlength(ch + " ", font=lab_f)
    return im


def draw_b1_v2(W, H, t, switch):
    """Beat 1 full-length (Nov 28, 2026 rework): the eye scene first (the
    narration opens on the eye itself), a 0.8 s crossfade, then the
    wavelength sweep — short 1.6 s trace, 4.4 s sweep period, so the
    marker makes 3 full passes inside the beat instead of the old 10 s
    clip looping ~3x. The sweep's readouts and highlighting are
    draw_b1's, unchanged."""
    xf = 0.4
    if t < switch - xf:
        return draw_b1_eye(W, H, t, switch)
    swp = draw_b1(W, H, t - (switch - xf), trace_dur=1.6, sweep_start=1.8,
                  sweep_period=4.4)
    if t > switch + xf:
        return swp
    eye = draw_b1_eye(W, H, t, switch)
    return Image.blend(eye, swp, ease((t - (switch - xf)) / 0.8))


# ------------------------------------------------------- chromaticity
_base_cache = {}


def chroma_base(W, H):
    """Clean schematic chromaticity fill (max-channel normalised — no
    gamut-clip crease lines), locus outline drawn by callers."""
    key = (W, H)
    if key in _base_cache:
        return _base_cache[key].copy()
    from matplotlib.path import Path
    land = W > H
    if land:
        OX, OY, SC = 90, 665, 660
    else:
        OX, OY, SC = 26, 600, 740
    # low-res render upscaled + blurred = smooth schematic fill, no
    # gamut-clip crease lines (owner-noted defect of the old static fill)
    from PIL import ImageFilter as _IF
    sc4 = 4
    sw, sh = W // sc4, H // sc4
    sOX, sOY, sSC = OX / sc4, OY / sc4, SC / sc4
    arr = np.zeros((sh, sw, 3), dtype=np.uint8)
    arr[:] = BG
    path = Path(D.LOCUS)
    xs = np.arange(sw)
    gx = (xs - sOX) / sSC
    for j in range(sh):
        yy = (sOY - j) / sSC
        pts = np.column_stack([gx.astype(float), np.full(sw, yy)])
        inside = path.contains_points(pts)
        for i in np.where(inside)[0]:
            x, y = gx[i], yy
            if y < 1e-6:
                continue
            X, Yv, Z = x / y, 1.0, (1 - x - y) / y
            r = 3.2406 * X - 1.5372 * Yv - 0.4986 * Z
            g = -0.9689 * X + 1.8758 * Yv + 0.0415 * Z
            b = 0.0557 * X - 0.2040 * Yv + 1.0570 * Z
            m = max(r, g, b, 1e-6)
            arr[j, i] = tuple(int(255 * max(0.0, c / m) ** (1 / 2.2)) for c in (r, g, b))
    small = Image.fromarray(arr).resize((W, H), Image.BICUBIC).filter(_IF.GaussianBlur(5))
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.polygon([(OX + x * SC, OY - y * SC) for x, y in D.LOCUS], fill=255)
    im = Image.new("RGB", (W, H), BG)
    im.paste(small, (0, 0), mask)
    _base_cache[key] = im
    return im.copy()


def chroma_geom(W, H):
    if W > H:
        return 90, 665, 660
    return 26, 600, 740


def _P(W, H, x, y):
    OX, OY, SC = chroma_geom(W, H)
    return (OX + x * SC, OY - y * SC)


def _locus_pts(W, H, frac=1.0):
    n = max(2, int(len(D.LOCUS) * frac))
    return [ _P(W, H, x, y) for x, y in D.LOCUS[:n] ]


def draw_b3(W, H, t):
    im = chroma_base(W, H)
    dr = ImageDraw.Draw(im)
    land = W > H
    frac = ease(t / 4.5)
    pts = _locus_pts(W, H, frac)
    if len(pts) > 1:
        dr.line(pts, fill=(255, 255, 255), width=6, joint="curve")
    if frac >= 1:
        dr.line([pts[-1], pts[0]], fill=(200, 120, 255), width=5)
    idx = min(len(D.LOCUS) - 1, int(frac * (len(D.LOCUS) - 1)))
    wl = [380, 400, 420, 440, 450, 460, 470, 480, 490, 500, 510, 520, 530,
          540, 550, 560, 570, 580, 590, 600, 610, 620, 630, 650, 700][idx]
    hx, hy = pts[-1]
    dr.ellipse([hx - 10, hy - 10, hx + 10, hy + 10], fill=(255, 210, 60),
               outline=(0, 0, 0), width=3)
    rx = 800 if land else 40
    ry = 150 if land else 660
    dr.text((rx, ry - 58), "EST. 1931", font=F(FB, 34), fill=(255, 210, 60))
    cxv, cyv = D.LOCUS[idx]
    dr.text((rx, ry), f"{wl} nm", font=F(FB, 54), fill=ACC_TXT)
    dr.text((rx, ry + 150), f"x = {cxv:.3f}   y = {cyv:.3f}", font=F(FB, 28), fill=FG)
    dr.text((rx, ry + 72), "Spectral locus,", font=F(FR, 29), fill=FG)
    dr.text((rx, ry + 110), "traced one wavelength at a time", font=F(FR, 26), fill=FG)
    if t > 5.2:
        wx, wy = _P(W, H, 0.3127, 0.3290)
        dr.ellipse([wx - 9, wy - 9, wx + 9, wy + 9], fill=(255, 255, 255),
                   outline=(0, 0, 0), width=3)
        dr.text((rx, ry + 180), "White point (D65)", font=F(FR, 27), fill=MUT)
        dr.text((rx, ry + 224), "Y = brightness", font=F(FB, 29), fill=FG)
        dr.text((rx, ry + 266), "X, Z = color", font=F(FB, 29), fill=FG)
    if t > 7.6:
        dr.text((rx, ry + 330), "Every visible color", font=F(FB, 29), fill=ACC_TXT)
        dr.text((rx, ry + 368), "= three numbers", font=F(FB, 29), fill=ACC_TXT)
    dr.text((40 if not land else 56, (H - 44) if land else 1090),
            "CIE 1931 chromaticity — x →, y ↑", font=F(FR, 22), fill=MUT)
    return im


# ------------------------------------------------- beat 4 flaw: ruler
# The flaw page (Nov 28, 2026 ruler rebuild; the owner could not read the
# old page — six swatches + five unaligned, invented-length bars). A
# straight line through XYZ space sampled at EQUAL XYZ steps, then the
# same colours re-plotted by how big each step looks (CIELAB Delta E).
# Endpoints run blue -> green, where MacAdam ellipses shrink ~3x, and
# every point sits inside the sRGB gamut before the uniform display
# scale (brightest linear channel -> 1.0). All numbers below are
# computed, none invented: step = (+0.042, +0.092, -0.028) per step,
# Delta E = 71.7 / 40.2 / 29.7 / 24.5 / 21.5 (ratio 3.3x).
B4_P0 = np.array([0.110, 0.050, 0.380])
B4_P5 = np.array([0.320, 0.510, 0.240])


def _xyz2lab(XYZ):
    t = np.asarray(XYZ, float) / np.array([0.95047, 1.0, 1.08883])
    f = np.where(t > (6 / 29) ** 3, np.cbrt(np.maximum(t, 0.0)),
                 (1 / 3) * (29 / 6) ** 2 * t + 4 / 29)
    return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]),
                     200 * (f[1] - f[2])])


def _xyz2rgb(XYZ):
    X, Y, Z = XYZ
    r = 3.2406 * X - 1.5372 * Y - 0.4986 * Z
    g = -0.9689 * X + 1.8758 * Y + 0.0415 * Z
    b = 0.0557 * X - 0.2040 * Y + 1.0570 * Z
    return tuple(int(round(255 * max(0.0, c) ** (1 / 2.2)))
                 for c in (r, g, b))


def _b4_lin(XYZ):
    X, Y, Z = XYZ
    return (3.2406 * X - 1.5372 * Y - 0.4986 * Z,
            -0.9689 * X + 1.8758 * Y + 0.0415 * Z,
            0.0557 * X - 0.2040 * Y + 1.0570 * Z)


def _b4_table():
    raw = [B4_P0 + (B4_P5 - B4_P0) * i / 5 for i in range(6)]
    scale = 1.0 / max(max(_b4_lin(p)) for p in raw)
    pts = [tuple(p * scale) for p in raw]
    labs = [_xyz2lab(p) for p in pts]
    de = [float(np.linalg.norm(labs[i + 1] - labs[i])) for i in range(5)]
    cum = np.concatenate([[0.0], np.cumsum(de)])
    frac = [float(c / cum[-1]) for c in cum]
    return pts, [_xyz2rgb(p) for p in pts], de, frac


B4_XYZ, B4_RGB, B4_DE, B4_FRAC = _b4_table()


def draw_b4_flaw(W, H, t, switch, t_eye, t_fixlabel, t_fix, fix_dur=2.6):
    """Beat 4 page 2 — the labelled ruler. All times share the caller's
    clock: the numeric ruler draws in after `switch` (the page turn),
    the perceived row slides out at `t_eye` ("do not look like equal
    steps to your eye"), the fix line appears at `t_fixlabel` ("So
    later models, CIELUV and CIELAB...") and the perceived row
    straightens into equal spacing at `t_fix` ("stretching the space
    until distances matched perception"). Clean dark background — the
    ghost in the owner's screenshot was the build's loop-join crossfade
    bleeding the mixing page through this one; the full-length render
    (draw_b4_v2) never loops, so it cannot recur."""
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im, "RGBA")
    land = W > H
    mx = 56 if land else 36
    RED = (255, 90, 80)
    if land:
        head_y, lab1_y = 104, 158
        sw, sw_top, track_y, num_y, xy_y = 124, 216, 364, 388, 414
        plab_y, ptrack_y, chip, de_y, fix_y = 486, 580, 68, 626, 664
        x0, x1 = 156, 1156
        f_head, f_lab, f_plab = F(FB, 32), F(FB, 26), F(FB, 30)
        f_num, f_xy, f_de, f_fix = F(FR, 22), F(FR, 16), F(FR, 22), F(FB, 24)
        fix2 = None
    else:
        head_y, lab1_y = 196, 256
        sw, sw_top, track_y, num_y, xy_y = 100, 340, 456, 480, 508
        plab_y, ptrack_y, chip, de_y, fix_y = 584, 688, 60, 730, 800
        x0, x1 = 60, 660
        f_head, f_lab, f_plab = F(FB, 27), F(FB, 27), F(FB, 26)
        f_num, f_xy, f_de, f_fix = F(FR, 20), F(FR, 15), F(FR, 19), F(FB, 25)
        fix2 = 836
    txs = [x0 + (x1 - x0) * i / 5 for i in range(6)]
    pxs = [x0 + (x1 - x0) * f for f in B4_FRAC]

    def A(a):
        return int(255 * min(1.0, max(0.0, a)))

    def txt(x, y, s, font, col, a=1.0, anchor="la", stroke=0):
        kw = dict(font=font, fill=col + (255,), anchor=anchor)
        if stroke:
            kw.update(stroke_width=stroke, stroke_fill=BG + (255,))
        if a >= 0.999:
            dr.text((x, y), s, **kw)
            return
        if a <= 0.001:
            return
        # PIL text ignores the fill's alpha byte on an RGB base (shapes
        # blend, text does not — measured Nov 28, 2026), so a fading
        # text is drawn on a transparent layer and composited with its
        # alpha scaled.
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(layer).text((x, y), s, **kw)
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * a)))
        im.paste(Image.alpha_composite(im.convert("RGBA"), layer)
                 .convert("RGB"), (0, 0))

    # ---- headline + numeric row (draws in just after the page turn)
    txt(mx, head_y, "THE FLAW — NOT PERCEPTUALLY UNIFORM", f_head, RED)
    txt(mx, lab1_y,
        "Equal steps in XYZ numbers — X +0.042 · Y +0.092 · Z −0.028 each step"
        if land else "Equal steps in XYZ numbers",
        f_lab, FG)
    if not land:
        txt(mx, lab1_y + 38, "every step: X +0.042 · Y +0.092 · Z −0.028",
            F(FR, 19), MUT)
    u_r = ease((t - (switch + 0.2)) / 1.2)
    dr.line([x0, track_y, x0 + (x1 - x0) * u_r, track_y],
            fill=(200, 200, 206, A(0.9)), width=3)
    for i, tx in enumerate(txs):
        a_i = ease((t - (switch + 0.35) - i * 0.16) / 0.45)
        if a_i <= 0:
            continue
        dr.line([tx, sw_top + sw, tx, track_y + 12],
                fill=(200, 200, 206, A(0.9 * a_i)), width=3)
        dr.rounded_rectangle([tx - sw / 2, sw_top, tx + sw / 2, sw_top + sw],
                             10, fill=B4_RGB[i] + (A(a_i),),
                             outline=(230, 230, 235, A(a_i)), width=3)
        txt(tx, num_y, str(i), f_num, MUT, a_i, anchor="ma")
        p = B4_XYZ[i]
        s = p[0] + p[1] + p[2]
        txt(tx, xy_y, f"({p[0] / s:.2f}, {p[1] / s:.2f})", f_xy, MUT, a_i,
            anchor="ma")

    # ---- perceived row (slides out at t_eye, straightens at t_fix)
    a_lab = ease((t - t_eye) / 0.5)
    u_f = ease((t - t_fix) / fix_dur)
    if a_lab > 0:
        # connectors + Delta E labels share one envelope: in after the
        # slide, out as the straightening begins
        a_con = ease((t - t_eye - 0.75) / 0.6) * (1 - ease((t - t_fix) / 0.8))
        chip_x = []
        for i, tx in enumerate(txs):
            u_i = ease((t - t_eye - i * 0.09) / 0.85)
            bx = tx + (pxs[i] - tx) * u_i
            chip_x.append(bx + (tx - bx) * u_f)
        if a_con > 0:
            for i, tx in enumerate(txs):
                dr.line([tx, track_y + 16, chip_x[i], ptrack_y - chip / 2],
                        fill=(150, 150, 158, A(0.55 * a_con)), width=2)
        dr.line([x0, ptrack_y, x1, ptrack_y],
                fill=(130, 130, 138, A(0.9 * a_lab)), width=2)
        for i, cx in enumerate(chip_x):
            u_i = ease((t - t_eye - i * 0.09) / 0.85)
            if u_i <= 0:
                continue
            dr.line([cx, ptrack_y - 10, cx, ptrack_y + 10],
                    fill=(200, 200, 206, A(0.9 * a_lab)), width=3)
            dr.rounded_rectangle(
                [cx - chip / 2, ptrack_y - chip / 2, cx + chip / 2,
                 ptrack_y + chip / 2], 8, fill=B4_RGB[i] + (A(a_lab),),
                outline=(230, 230, 235, A(a_lab)), width=2)
        if a_con > 0:
            for i in range(5):
                gx = (chip_x[i] + chip_x[i + 1]) / 2
                txt(gx, de_y, f"ΔE {int(B4_DE[i] + 0.5)}", f_de, FG,
                    a_con, anchor="ma")
        # row label: the eye's ruler, then the fix's claim — a
        # sequential fade (out, then in), not a crossfade: two different
        # left-aligned strings dissolved through each other read as
        # mush in stills (measured Nov 28, 2026)
        a_old = a_lab * (1 - ease((t - t_fix) / (0.35 * fix_dur)))
        a_new = a_lab * ease((t - t_fix - 0.45 * fix_dur) / (0.35 * fix_dur))
        if a_old > 0:
            txt(mx, plab_y, "How big those steps look to the eye", f_plab,
                ACC_TXT, a_old, stroke=4)
        if a_new > 0:
            txt(mx, plab_y,
                "CIELAB / CIELUV — stretched until the steps match" if land
                else "CIELAB / CIELUV — steps now match",
                f_plab, ACC_TXT, a_new, stroke=4)

    # ---- fix line (appears as the narration names CIELUV / CIELAB)
    a_fix = ease((t - t_fixlabel) / 0.6)
    if a_fix > 0:
        if land:
            txt(mx, fix_y,
                "Fix: CIELUV / CIELAB stretch XYZ until distances match "
                "perception", f_fix, FG, a_fix)
        else:
            txt(mx, fix_y, "Fix: CIELUV / CIELAB stretch XYZ", f_fix, FG,
                a_fix)
            txt(mx, fix2, "until distances match perception", F(FR, 23),
                MUT, a_fix)
    return im


def draw_b4_v2(W, H, t, switch, t_eye, t_fixlabel, t_fix):
    """Beat 4 full-length (Nov 28, 2026 ruler rebuild): the mixing page
    for the beat's first stretch, a 0.8 s crossfade centred on the ASR
    onset of "But" (switch), then the ruler flaw page with its reveals
    on the narration's own words. Rendered at full segment length by
    make_clips.render_beat4, so the build no longer loops a 10 s clip
    ~3.4x over the beat — which also removes the loop-join crossfades
    that ghosted the chromaticity diagram through the old flaw page."""
    xf = 0.4
    if t < switch - xf:
        return draw_b4(W, H, t, flaw_at=math.inf)
    flaw = draw_b4_flaw(W, H, t, switch, t_eye, t_fixlabel, t_fix)
    if t > switch + xf:
        return flaw
    mix = draw_b4(W, H, t, flaw_at=math.inf)
    return Image.blend(mix, flaw, ease((t - (switch - xf)) / 0.8))


A_XY, B_XY = (0.10, 0.55), (0.62, 0.33)


def _xy_rgb(xy):
    x, y = xy
    X, Yv, Z = x / y, 1.0, (1 - x - y) / y
    r = 3.2406 * X - 1.5372 * Yv - 0.4986 * Z
    g = -0.9689 * X + 1.8758 * Yv + 0.0415 * Z
    b = 0.0557 * X - 0.2040 * Yv + 1.0570 * Z
    m = max(r, g, b, 1e-6)
    return tuple(int(255 * max(0.0, c / m) ** (1 / 2.2)) for c in (r, g, b))


def draw_b4(W, H, t, flaw_at=5.2):
    land = W > H
    rx = 800 if land else 40
    if t < flaw_at:
        im = chroma_base(W, H)
        dr = ImageDraw.Draw(im)
        pa, pb = _P(W, H, *A_XY), _P(W, H, *B_XY)
        frac = ease((t - 0.4) / 1.6)
        ex = pa[0] + (pb[0] - pa[0]) * frac
        ey = pa[1] + (pb[1] - pa[1]) * frac
        if frac > 0:
            dr.line([pa, (ex, ey)], fill=(255, 255, 255), width=6)
        for p, xy in ((pa, A_XY), (pb, B_XY)):
            dr.ellipse([p[0] - 13, p[1] - 13, p[0] + 13, p[1] + 13],
                       fill=_xy_rgb(xy), outline=(255, 255, 255), width=3)
        if t > 2.2:
            u = 0.5 + 0.5 * math.sin((t - 2.2) * 1.5)
            mxp = pa[0] + (pb[0] - pa[0]) * u
            myp = pa[1] + (pb[1] - pa[1]) * u
            mxy = (A_XY[0] + (B_XY[0] - A_XY[0]) * u, A_XY[1] + (B_XY[1] - A_XY[1]) * u)
            dr.ellipse([mxp - 12, myp - 12, mxp + 12, myp + 12],
                       fill=_xy_rgb(mxy), outline=(255, 210, 60), width=4)
            ry = 170 if land else 680
            pa_pct = int(round((1 - u) * 100))
            dr.text((rx, ry), "Mixing = geometry", font=F(FB, 34), fill=FG)
            dr.text((rx, ry + 58), f"A {pa_pct}%  ·  B {100 - pa_pct}%", font=F(FB, 40), fill=ACC_TXT)
            dr.text((rx, ry + 122), "The mixture slides", font=F(FR, 28), fill=MUT)
            dr.text((rx, ry + 160), "along the straight line", font=F(FR, 28), fill=MUT)
        return im
    # flaw page: the labelled ruler (Nov 28, 2026 rebuild — see
    # draw_b4_flaw). These loop-local times keep the legacy 10 s render
    # path sensible; production uses draw_b4_v2 at full segment length.
    return draw_b4_flaw(W, H, t, 5.2, 6.7, 7.9, 8.7, fix_dur=1.2)


# Beat 5 swatches (Nov 28, 2026 card redesign — owner: the grid "could
# be much better and actually look like pantone cards"): each card is a
# Pantone-style chip — a large colour field over a clean white label
# band carrying "PANTONE" + a real-format code whose real-world hue
# family matches the card's colour. 24 DISTINCT colours: the landscape
# grid shows the first 18 (6x3), the portrait grid all 24 (4x6) — a
# library grid never repeats (the old grid repeated its 12 colours,
# rows 1 and 3 identical).
B5_PANTONE = [
    ((200, 30, 45), "185 C"),            # red
    ((235, 110, 30), "151 C"),           # orange
    ((245, 180, 30), "1235 C"),          # amber
    ((120, 190, 60), "376 C"),           # yellow-green
    ((30, 170, 120), "339 C"),           # emerald
    ((30, 140, 200), "2925 C"),          # azure
    ((60, 80, 190), "2728 C"),           # royal blue
    ((130, 60, 180), "527 C"),           # violet
    ((200, 60, 140), "239 C"),           # magenta
    ((150, 100, 70), "4635 C"),          # tan brown
    ((90, 90, 100), "Cool Gray 10 C"),   # grey
    ((230, 225, 215), "Warm Gray 1 C"),  # warm off-white
    ((140, 25, 55), "202 C"),            # burgundy
    ((240, 110, 90), "171 C"),           # coral
    ((175, 205, 40), "382 C"),           # lime
    ((0, 175, 215), "Process Cyan C"),   # cyan
    ((0, 105, 120), "315 C"),            # deep teal
    ((95, 45, 95), "511 C"),             # plum
    ((250, 215, 90), "1215 C"),          # pale yellow
    ((245, 150, 170), "203 C"),          # pink
    ((110, 200, 210), "310 C"),          # aqua
    ((60, 60, 65), "Cool Gray 11 C"),    # charcoal
    ((190, 150, 45), "7555 C"),          # ochre
    ((105, 160, 90), "360 C"),           # leaf green
]


def _b5_card(cw, ch, col, code, land):
    """One Pantone-style chip on its own RGBA tile: colour field over a
    white label band with the PANTONE wordmark + code, corners rounded
    by a mask so the band's bottom corners stay rounded too."""
    band = 38 if land else 36
    ink = (28, 28, 32)
    tile = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.rounded_rectangle([0, 0, cw - 1, ch - 1], 9, fill=col + (255,))
    td.rectangle([0, ch - band, cw - 1, ch - 1], fill=(248, 248, 246, 255))

    def fit(text, path, size):
        fnt = F(path, size)
        while td.textlength(text, font=fnt) > cw - 14 and size > 7:
            size -= 1
            fnt = F(path, size)
        return fnt

    fw = fit("PANTONE", FB, 13)
    fc = fit(code, FR, 12)
    td.text((7, ch - band + 3), "PANTONE", font=fw, fill=ink)
    td.text((7, ch - band + 5 + fw.size), code, font=fc, fill=ink)
    mask = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, cw - 1, ch - 1], 9,
                                           fill=255)
    tile.putalpha(mask)
    ImageDraw.Draw(tile).rounded_rectangle([0, 0, cw - 1, ch - 1], 9,
                                           outline=(0, 0, 0, 70), width=1)
    return tile


# Beat 5 fan guide (Nov 28, 2026 booklet redesign — owner, on the
# chip grid: "this pantone animation sequence is just not cool
# enough. we want to see the classic pantone booklet"): the visual
# is now the iconic Pantone fan guide itself, drawn programmatically
# so every code stays crisp (no generated video — AI text garbles).
# A deck of long paper pages bound by a metal rivet: the closed deck
# shows a clean cover page, then the pages fan open one after
# another, each page a hue family carrying its chips from B5_PANTONE
# (colour field + white label band with the code, fan-guide style) —
# red -> orange -> yellow -> green -> cyan -> blue -> violet ->
# magenta -> neutrals — until the deck sits in the full rainbow
# spread while the counter climbs to 2,390 on the same ease as the
# grid version. _b5_card above is retired with the grid; the
# colour/code table is unchanged.
B5_PAGES = [
    [0, 12, 13],        # reds: 185 C, 202 C, 171 C
    [1, 22, 9],         # oranges & browns: 151 C, 7555 C, 4635 C
    [2, 18],            # yellows: 1235 C, 1215 C
    [14, 3],            # yellow-greens: 382 C, 376 C
    [4, 23],            # greens: 339 C, 360 C
    [15, 20, 16],       # cyans / teals: Process Cyan, 310 C, 315 C
    [5, 6],             # blues: 2925 C, 2728 C
    [7, 17],            # violets: 527 C, 511 C
    [8, 19],            # magentas / pinks: 239 C, 203 C
    [10, 21, 11],       # greys: Cool Gray 10, Cool Gray 11, Warm Gray 1
]

_B5_PAPER = (236, 234, 229)
_B5_COVER = (250, 250, 247)
_B5_INK = (38, 38, 44)
_b5_layer_cache = {}
_b5_rot_cache = {}


def _b5_geom(W, H):
    if W > H:
        return dict(px=296, py=674, L=600, pw=92, closed=-74.0,
                    step=7.3, cover_f=40)
    return dict(px=150, py=1000, L=580, pw=84, closed=-95.0,
                step=7.4, cover_f=36)


def _b5_strip_base(W, H, g):
    """Transparent full-frame layer carrying one page's soft drop
    shadow (a blurred silhouette offset down-right); the page itself
    is drawn by the caller so cover and colour pages share it."""
    from PIL import ImageFilter
    px, py, L, pw = g["px"], g["py"], g["L"], g["pw"]
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle(
        [px - 16 + 7, py - pw / 2 + 10, px + L + 7, py + pw / 2 + 10],
        12, fill=(0, 0, 0, 105))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)))
    return layer


def _b5_page_paper(dr, g, fill):
    px, py, L, pw = g["px"], g["py"], g["L"], g["pw"]
    dr.rounded_rectangle([px - 16, py - pw / 2, px + L, py + pw / 2],
                         12, fill=fill + (255,),
                         outline=(0, 0, 0, 55), width=1)
    # page thickness: a light edge line along the bottom inside edge
    dr.line([px - 8, py + pw / 2 - 3, px + L - 8, py + pw / 2 - 3],
            fill=(199, 199, 205, 255), width=3)


def _b5_colour_layer(W, H, g, chips):
    layer = _b5_strip_base(W, H, g)
    dr = ImageDraw.Draw(layer)
    _b5_page_paper(dr, g, _B5_PAPER)
    px, py, L, pw = g["px"], g["py"], g["L"], g["pw"]
    land = W > H
    # chips live in the page's outer stretch and hug its lower edge:
    # in the open fan each page is covered by the steeper pages above
    # it, so the band that stays visible is the outer, lower rim —
    # exactly where a real fan guide shows its colours
    x_lo, x_hi = px + int(L * 0.45), px + L - 18
    n = len(chips)
    slot = (x_hi - x_lo) / n
    chip_w = min(118, slot - 16)
    chip_h = 42 if land else 38
    band = 15
    for j, idx in enumerate(chips):
        col, code = B5_PANTONE[idx]
        cx = x_lo + slot * j + (slot - chip_w) / 2
        cy = py + pw / 2 - 6 - chip_h
        dr.rounded_rectangle([cx, cy, cx + chip_w, cy + chip_h], 4,
                             fill=col + (255,), outline=(0, 0, 0, 45),
                             width=1)
        # the chip's white label band carrying its code
        dr.rectangle([cx, cy + chip_h - band, cx + chip_w, cy + chip_h],
                     fill=(252, 252, 250, 255))
        fnt = F(FR, 12)
        while dr.textlength(code, font=fnt) > chip_w - 8 and fnt.size > 8:
            fnt = F(FR, fnt.size - 1)
        dr.text((cx + chip_w / 2, cy + chip_h - band + 2), code,
                font=fnt, fill=_B5_INK + (255,), anchor="ma")
    return layer


def _b5_cover_layer(W, H, g):
    layer = _b5_strip_base(W, H, g)
    dr = ImageDraw.Draw(layer)
    px, py, L, pw = g["px"], g["py"], g["L"], g["pw"]
    land = W > H
    # the page block under the cover — the deck's thickness showing
    # at the bound end
    dr.rounded_rectangle([px - 11, py - pw / 2 + 6, px + L + 5,
                          py + pw / 2 + 6], 12, fill=(198, 198, 204, 255))
    _b5_page_paper(dr, g, _B5_COVER)
    ink = (24, 24, 28)
    tx = px + L - 24
    top = py - pw / 2
    cf = g["cover_f"]
    dr.text((tx, top + 3), "PANTONE", font=F(FB, cf), fill=ink + (255,),
            anchor="ra")
    sub_f = F(FR, 18)
    sub_y = top + 3 + cf + 1
    dr.text((tx, sub_y), "FORMULA GUIDE", font=sub_f, fill=ink + (255,),
            anchor="ra")
    rule_y = sub_y + sub_f.size + 6
    dr.line([tx - 150, rule_y, tx, rule_y], fill=(150, 150, 156, 255),
            width=2)
    dr.text((tx, rule_y + 5), "Solid Coated",
            font=F(FR, 15), fill=(110, 110, 116, 255),
            anchor="ra")
    # a mini colour bar near the bound end, like the guide's own
    for k, idx in enumerate((0, 1, 2, 4, 15, 5, 7)):
        c = B5_PANTONE[idx][0]
        dr.rectangle([px + 34 + k * 22, py - 10, px + 52 + k * 22,
                      py + 10], fill=c + (255,))
    return layer


def _b5_layers(W, H):
    key = (W, H)
    if key not in _b5_layer_cache:
        from PIL import ImageFilter
        g = _b5_geom(W, H)
        layers = [_b5_cover_layer(W, H, g)]
        layers += [_b5_colour_layer(W, H, g, chips) for chips in B5_PAGES]
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse(
            [g["px"] - 240, g["py"] + 2, g["px"] + 260, g["py"] + 52],
            fill=(0, 0, 0, 120))
        ground = sh.filter(ImageFilter.GaussianBlur(14))
        _b5_layer_cache[key] = (g, layers, ground)
    return _b5_layer_cache[key]


def draw_b5(W, H, t):
    land = W > H
    g, layers, ground = _b5_layers(W, H)
    px, py = g["px"], g["py"]
    base = Image.new("RGBA", (W, H), BG + (255,))
    base.alpha_composite(ground)
    deck = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    closed = g["closed"]
    # draw the most-fanned page first, the cover last (on top): each
    # page peels off the stack and slides out under its neighbour
    for i in range(len(layers) - 1, -1, -1):
        if i == 0:
            ang, state = closed, "closed"
        else:
            u = ease((t - (1.05 + (i - 1) * 0.58)) / 1.5)
            ang = closed + i * g["step"] * u
            state = "closed" if u <= 0 else ("final" if u >= 1 else None)
        rkey = (W, H, i, state)
        if state is not None and rkey in _b5_rot_cache:
            rot = _b5_rot_cache[rkey]
        else:
            rot = layers[i].rotate(-ang, resample=Image.BICUBIC,
                                   center=(px, py),
                                   fillcolor=(0, 0, 0, 0))
            if state is not None:
                _b5_rot_cache[rkey] = rot
        deck.alpha_composite(rot)
    # the metal rivet at the pivot, on top of every page
    dr = ImageDraw.Draw(deck)
    dr.ellipse([px - 17, py - 17, px + 17, py + 17],
               fill=(118, 118, 126, 255), outline=(70, 70, 78, 255),
               width=2)
    dr.ellipse([px - 12, py - 12, px + 12, py + 12],
               fill=(208, 208, 216, 255))
    dr.ellipse([px - 6, py - 6, px + 6, py + 6],
               fill=(148, 148, 156, 255))
    dr.ellipse([px - 8, py - 9, px - 2, py - 3],
               fill=(238, 238, 244, 255))
    # the deck fades in and settles a few px into place
    a = ease(t / 0.7)
    if a < 1.0:
        deck.putalpha(deck.getchannel("A").point(lambda v: int(v * a)))
    dy = int((1.0 - ease(t / 0.9)) * 12)
    base.alpha_composite(deck, (0, dy))
    im = base.convert("RGB")
    dr = ImageDraw.Draw(im)
    cnt = int(2390 * ease(min(1.0, t / 8.5)))
    if land:
        dr.text((952, 440), f"{cnt:,}", font=F(FB, 76), fill=ACC_TXT)
        dr.text((952, 532), "Colors in the library", font=F(FR, 26),
                fill=FG)
        dr.text((952, 570), "one ink formula each", font=F(FR, 25),
                fill=MUT)
    else:
        dr.text((36, 1130), f"{cnt:,} colors", font=F(FB, 44), fill=ACC_TXT)
        dr.text((36, 1188), "one ink formula each", font=F(FR, 28),
                fill=MUT)
    return im
