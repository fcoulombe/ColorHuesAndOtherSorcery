#!/usr/bin/env python3
"""Animated clip for Episode 5, Beat 1 — Model vs space, REBUILT
(Nov 28, 2026, owner direction via the main chat): the old beat-1 page
(make_clips.py b1: two device swatches whose colours drifted toward
each other, the 10 s clip looped ~3x across the segment) read as
flickering colours and "sucks". The beat now OPENS on the episode's
own hero visual — a colour space grabbing its section of the
chromaticity diagram — and the definition content follows. Narration
is UNTOUCHED and its order unchanged: beats 2 (gamut triangle) and
3 (the chromaticity diagram) now land as the explanation of what
this opening showed.

Programmatic PIL frames -> ffmpeg, 30 fps, rendered at the FULL
segment length (narration / atempo + 0.5 s headroom) so
build_umbrella.py never loops it. Both orientations: landscape
1280x720 (clips/beat1.mp4, the build's input) and a native portrait
720x1280 restage (clips/portrait/beat1.mp4) with the locus fit to the
portrait width, staged between the banner zone and the caption zone.
Geometry (LOCUS / WL / SRGB / D65 / xy2rgb) is the episode's own,
copied from make_clips.py so the opening previews beats 2-3 exactly.

Story, timed to the narration (ASR word onsets, faster-whisper
small.en on audio-umbrella/beat1.mp3; segment time = raw / 0.92):
  A (0.0-11.8)  THE FIELD. The diagram's curved edge — the spectral
      locus — traces in wavelength by wavelength (edge in spectral
      colours, wavelength readout on the rail), the interior blooms
      in behind the pen, the line of purples closes the shape. Under
      "a tuple of numbers" (tuple
      onset raw 3.74 -> seg 4.07) the tuple "( 0.80 , 0.20 , 0.10 )"
      fades in on the rail: numbers only — which color is it?
  B (11.8-22.7) THE GRAB. On "A color space pins that model down"
      (raw 10.90 -> seg 11.85) the sRGB triangle draws onto the diagram;
      its corners land as the R/G/B primaries ("primaries" raw 14.70
      -> seg 15.98), the D65 white point appears on "the exact white"
      (raw 16.12 -> seg 17.52), and on "so the same numbers mean the
      same color" (raw 16.80 -> seg 18.26) the field outside the
      triangle dims toward grey while the inside stays vivid — the
      space claiming its section. On "on a real device" (raw 18.88
      -> seg 20.52) a second, smaller triangle grabs a smaller
      section of its own. Hold.
  C (23.4-end)  DEFINITIONS. 0.8 s crossfade to the beat's definition
      page (the old page's content, static — no colour drift): color
      model vs color space side by side; on "A book of printed
      swatches" (raw 23.72 -> seg 25.78) a strip of printed swatch
      cards, each with a name and a number, draws in along the
      bottom. Hold to the end.
All motion is tracing, drawing, landing, dimming — smooth parameter
animation only, no flicker. Header follows the episode convention
(topic title only, first ~3.2 s)."""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from matplotlib.path import Path

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
FRAMES = os.path.join(HERE, "frames_anim")
BG = (16, 16, 20); FG = (240, 240, 235); MUT = (175, 175, 170); ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)  # in-episode text is white (owner, Nov 29, 2026: orange text removed); ACC stays for shapes only
GOLD = (255, 210, 60); GREEN_OK = (90, 255, 140); PURPLE_LINE = (200, 120, 255)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)

ATEMPO = 0.92
FPS = 30

LOCUS = [(0.174, 0.005), (0.173, 0.005), (0.171, 0.005), (0.164, 0.011), (0.157, 0.018), (0.144, 0.030), (0.124, 0.058), (0.091, 0.133), (0.045, 0.295), (0.008, 0.538), (0.014, 0.750), (0.074, 0.834), (0.155, 0.806), (0.230, 0.754), (0.302, 0.692), (0.373, 0.625), (0.444, 0.555), (0.513, 0.487), (0.575, 0.424), (0.627, 0.373), (0.665, 0.335), (0.691, 0.308), (0.707, 0.293), (0.726, 0.274), (0.735, 0.265)]
WL = [380, 400, 420, 440, 450, 460, 470, 480, 490, 500, 510, 520, 530, 540, 550, 560, 570, 580, 590, 600, 610, 620, 630, 650, 700]
SRGB = [(0.640, 0.330), (0.300, 0.600), (0.150, 0.060)]
# a smaller device gamut in the cyan-green, mostly outside sRGB
TRI2 = [(0.200, 0.700), (0.110, 0.500), (0.250, 0.470)]
D65 = (0.3127, 0.3290)
DOT_COLS = [(255, 70, 60), (80, 255, 120), (90, 140, 255)]

def xy2rgb(x, y):
    if y < 1e-6: return (0, 0, 0)
    X = x / y; Y = 1.0; Z = (1 - x - y) / y
    r = 3.2406 * X - 1.5372 * Y - 0.4986 * Z
    g = -0.9689 * X + 1.8758 * Y + 0.0415 * Z
    b = 0.0557 * X - 0.2040 * Y + 1.0570 * Z
    m = max(r, g, b, 1e-6); r, g, b = r / m, g / m, b / m
    return tuple(int(255 * max(0.0, c) ** (1 / 2.2)) for c in (r, g, b))

def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)

def fade(t, t0, t1):
    return ease((t - t0) / (t1 - t0)) if t1 > t0 else (1.0 if t >= t0 else 0.0)

# ---- timeline (segment seconds; ASR-derived, see docstring) ----
TRACE_T0, TRACE_T1 = 0.4, 6.8        # locus edge traces in
FILL_LAG, FILL_SOFT = 2.6, 4.0       # interior blooms behind the pen
PURP_T0, PURP_T1 = 7.6, 8.6          # line of purples closes the shape
TUPLE_IN, TUPLE_OUT = (4.0, 4.7), (11.4, 12.1)
TRI_T0, TRI_T1 = 11.85, 14.45        # sRGB perimeter draws
RGB_LAB = (15.9, 16.5)               # R/G/B labels on "primaries"
WHITE_IN = (17.5, 18.1)              # white point on "the exact white"
DIM_T0, DIM_T1 = 18.3, 20.1          # the grab: outside dims
SRGB_LAB = (19.6, 20.3)              # "sRGB" rail label with the dim
TRI2_T0, TRI2_T1 = 20.5, 21.6        # smaller triangle draws
GRAB2_T0, GRAB2_T1 = 21.2, 22.2      # its interior restores to vivid
TRI2_LAB = (21.8, 22.4)
XF_C0, XF_C1 = 23.4, 24.2            # crossfade to the definition page
SWATCH_T0, SWATCH_STAG = 25.6, 0.22  # swatch cards draw in

class Stage:
    """One orientation's geometry + precomputed colour/mask arrays."""
    def __init__(self, W, H, OX, OY, SC):
        self.W, self.H, self.OX, self.OY, self.SC = W, H, OX, OY, SC
        xs = (np.arange(W) - OX) / SC
        ys = (OY - np.arange(H)) / SC
        X, Y = np.meshgrid(xs, ys)
        pts = np.column_stack([X.ravel(), Y.ravel()])
        self.inside = Path(LOCUS).contains_points(pts).reshape(H, W)
        self.in_tri1 = Path(SRGB).contains_points(pts).reshape(H, W)
        self.in_tri2 = Path(TRI2).contains_points(pts).reshape(H, W)
        # vivid field (xy2rgb inside the locus, BG outside)
        r = np.zeros_like(X); g = np.zeros_like(X); b = np.zeros_like(X)
        ok = self.inside & (Y > 1e-6)
        Xv = np.where(ok, X / np.where(Y == 0, 1, Y), 0); Yv = np.ones_like(X)
        Zv = np.where(ok, (1 - X - Y) / np.where(Y == 0, 1, Y), 0)
        rr = 3.2406 * Xv - 1.5372 * Yv - 0.4986 * Zv
        gg = -0.9689 * Xv + 1.8758 * Yv + 0.0415 * Zv
        bb = 0.0557 * Xv - 0.2040 * Yv + 1.0570 * Zv
        m = np.maximum(np.maximum(np.maximum(rr, gg), bb), 1e-6)
        rgb = np.stack([np.clip(rr / m, 0, None), np.clip(gg / m, 0, None),
                        np.clip(bb / m, 0, None)], -1) ** (1 / 2.2) * 255
        vivid = np.zeros((H, W, 3), np.float32); vivid[:] = BG
        vivid[ok] = rgb[ok]
        self.vivid = vivid
        # dimmed field: luminance collapsed toward a dark grey
        luma = (0.299 * vivid[..., 0] + 0.587 * vivid[..., 1] + 0.114 * vivid[..., 2])
        grey = (40 + 0.45 * luma)[..., None].repeat(3, -1).astype(np.float32)
        grey[~self.inside] = BG
        self.grey = grey
        # per-pixel nearest locus vertex (the fill blooms behind the pen)
        vx = np.array([p[0] for p in LOCUS]); vy = np.array([p[1] for p in LOCUS])
        d2 = (X[..., None] - vx) ** 2 + (Y[..., None] - vy) ** 2
        self.near_idx = np.argmin(d2, -1).astype(np.float32)
        # locus polyline cumulative lengths (pixel space)
        lp = [self.P(x, y) for x, y in LOCUS]
        self.locus_px = lp
        self.seg_len = [math.hypot(lp[i + 1][0] - lp[i][0], lp[i + 1][1] - lp[i][1])
                        for i in range(len(lp) - 1)]
        self.total_len = sum(self.seg_len)
        # spectral edge colours per vertex, brightened
        self.vert_col = [tuple(min(255, int(c * 1.15)) for c in xy2rgb(x, y))
                         for x, y in LOCUS]
        # working bbox around the locus (for the numpy blends)
        ys_i, xs_i = np.where(self.inside)
        self.bb = (ys_i.min(), ys_i.max() + 1, xs_i.min(), xs_i.max() + 1)

    def P(self, x, y):
        return (self.OX + x * self.SC, self.OY - y * self.SC)

    def trace_state(self, t):
        """(pen index-float, pen pixel point) at time t."""
        u = ease((t - TRACE_T0) / (TRACE_T1 - TRACE_T0))
        target = u * self.total_len
        acc = 0.0
        for i, L in enumerate(self.seg_len):
            if acc + L >= target:
                f = (target - acc) / L if L else 0.0
                a, b = self.locus_px[i], self.locus_px[i + 1]
                return i + f, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
            acc += L
        return float(len(LOCUS) - 1), self.locus_px[-1]

    def field(self, t):
        """The chromaticity field as an RGB image at time t (phases A/B)."""
        y0, y1, x0, x1 = self.bb
        idx_f, _ = self.trace_state(t)
        # fill alpha: blooms behind the pen, soft front ~FILL_SOFT vertices;
        # a master fade gates the start, and a top-up lifts the last corner
        # to full by the time the line of purples closes (PURP_T1)
        a = np.clip((idx_f + FILL_LAG - self.near_idx[y0:y1, x0:x1]) / FILL_SOFT, 0, 1)
        a = a * a * (3 - 2 * a) * fade(t, TRACE_T0, TRACE_T0 + 0.6)
        a = np.maximum(a, fade(t, TRACE_T1, PURP_T1))
        # dim: outside the grabbed triangles, inside the locus
        dim = fade(t, DIM_T0, DIM_T1)
        g2 = fade(t, GRAB2_T0, GRAB2_T1)
        deff = dim * np.where(self.in_tri1[y0:y1, x0:x1], 0.0,
                              np.where(self.in_tri2[y0:y1, x0:x1], 1.0 - g2, 1.0))
        v = self.vivid[y0:y1, x0:x1]; g = self.grey[y0:y1, x0:x1]
        blend = v + (g - v) * deff[..., None]
        crop = np.array(self.vivid[y0:y1, x0:x1])
        ins = self.inside[y0:y1, x0:x1]
        crop[ins] = (np.array(BG, np.float32) * (1 - a[ins][:, None])
                     + blend[ins] * a[ins][:, None])
        out = np.array(self.vivid)  # BG outside the bbox
        out[:] = BG
        out[y0:y1, x0:x1] = crop
        return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

    def draw_trace(self, dr, t):
        idx_f, pen = self.trace_state(t)
        n = int(math.floor(idx_f))
        for i in range(min(n, len(LOCUS) - 1)):
            dr.line([self.locus_px[i], self.locus_px[i + 1]],
                    fill=self.vert_col[i], width=7)
        if n < len(LOCUS) - 1:
            dr.line([self.locus_px[n], pen], fill=self.vert_col[n], width=7)
            if TRACE_T0 <= t < TRACE_T1:
                px, py = pen
                dr.ellipse([px - 13, py - 13, px + 13, py + 13], fill=self.vert_col[n])
                dr.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(255, 255, 255))
        # line of purples closes the shape
        pu = fade(t, PURP_T0, PURP_T1)
        if pu > 0:
            a, b = self.locus_px[-1], self.locus_px[0]
            e = (a[0] + (b[0] - a[0]) * pu, a[1] + (b[1] - a[1]) * pu)
            dr.line([a, e], fill=PURPLE_LINE, width=7)

    def draw_tri(self, dr, tri, col, frac, width=6, dots=True, dot_r=11):
        pts = [self.P(x, y) for x, y in tri]; pts = pts + [pts[0]]
        segs = []; total = 0
        for a, b in zip(pts, pts[1:]):
            L = math.hypot(b[0] - a[0], b[1] - a[1]); segs.append((a, b, L)); total += L
        target = total * frac; done = 0
        for a, b, L in segs:
            if done >= target: break
            f = min(1.0, (target - done) / L)
            e = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
            dr.line([a, e], fill=col, width=width); done += L
        if dots and frac >= 1.0:
            for (px, py), c in zip([self.P(x, y) for x, y in tri], DOT_COLS):
                dr.ellipse([px - dot_r, py - dot_r, px + dot_r, py + dot_r],
                           fill=c, outline=(255, 255, 255), width=3)

    def wl_text(self, t):
        idx_f, _ = self.trace_state(t)
        i = min(int(idx_f), len(WL) - 2); f = idx_f - i
        return int(round(WL[i] + (WL[i + 1] - WL[i]) * f))

def header(text, t, W, H):
    if t < 3.2:
        a = 1.0 if t < 2.6 else max(0.0, (3.2 - t) / 0.6)
        box = Image.new("RGBA", (W, 92), (0, 0, 0, int(200 * a)))
        tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp.paste(box, (0, 24))
        td = ImageDraw.Draw(tmp)
        td.text((36, 44), text, font=F(FB, 44), fill=ACC_TXT + (int(255 * a),))
        return tmp
    return None

def txt(dr, xy, s, font, col, alpha=1.0):
    if alpha <= 0: return
    dr.text(xy, s, font=font, fill=col + (int(255 * alpha),))

def ctxt(dr, cx, y, s, font, col, alpha=1.0):
    if alpha <= 0: return
    dr.text((cx - dr.textlength(s, font=font) / 2, y), s, font=font,
            fill=col + (int(255 * alpha),))

def paste_fade(base, tile, xy, a):
    if a <= 0: return
    if a < 1:
        al = tile.split()[3].point(lambda v: int(v * a))
        tile = tile.copy(); tile.putalpha(al)
    base.alpha_composite(tile, xy)

SWATCHES = [((200, 30, 30), "Scarlet", "No. 185"), ((240, 140, 30), "Marigold", "No. 123"),
            ((240, 210, 40), "Daffodil", "No. 109"), ((40, 180, 80), "Leaf", "No. 376"),
            ((40, 120, 220), "Cobalt", "No. 293"), ((130, 60, 200), "Violet", "No. 258")]

def swatch_card(w, h, col, name, number, one_line):
    tile = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    band = 38 if one_line else 42
    td.rounded_rectangle([0, 0, w - 1, h - 1], 8, fill=(245, 245, 242, 255))
    td.rounded_rectangle([0, 0, w - 1, h - band + 6], 8, fill=col + (255,))
    td.rectangle([0, h - band - 6, w - 1, h - band + 6], fill=col + (255,))
    if one_line:
        td.text((10, h - band + 9), f"{name} · {number}", font=F(FB, 15), fill=(20, 20, 20, 255))
    else:
        td.text((7, h - band + 3), name, font=F(FB, 13), fill=(20, 20, 20, 255))
        td.text((7, h - band + 20), number, font=F(FR, 12), fill=(90, 90, 90, 255))
    return tile

# ---------------- landscape ----------------
LAND = dict(W=1280, H=720, OX=300, OY=640, SC=640)

def phase_ab_land(st, t):
    im = st.field(t).convert("RGBA")
    dr = ImageDraw.Draw(im, "RGBA")
    st.draw_trace(dr, t)
    # sRGB triangle + smaller device triangle
    u1 = min(1.0, max(0.0, (t - TRI_T0) / (TRI_T1 - TRI_T0)))
    if u1 > 0: st.draw_tri(dr, SRGB, (255, 255, 255), u1, width=6)
    u2 = min(1.0, max(0.0, (t - TRI2_T0) / (TRI2_T1 - TRI2_T0)))
    if u2 > 0: st.draw_tri(dr, TRI2, GOLD, u2, width=5, dot_r=9)
    # R/G/B corner labels on "primaries"
    la = fade(t, *RGB_LAB)
    for (x, y), lab in zip(SRGB, ["R", "G", "B"]):
        px, py = st.P(x, y)
        txt(dr, (px + 16, py - 14), lab, F(FB, 26), FG, la)
    # white point on "the exact white"
    wa = fade(t, *WHITE_IN)
    if wa > 0:
        px, py = st.P(*D65)
        dr.ellipse([px - 13, py - 13, px + 13, py + 13], fill=(245, 245, 245, int(255 * wa)),
                   outline=(0, 0, 0, int(255 * wa)), width=3)
        tw = dr.textlength("White = D65", font=F(FR, 26))
        dr.rounded_rectangle([px + 22, py - 20, px + 34 + tw, py + 22], 8,
                             fill=(0, 0, 0, int(150 * wa)))
        txt(dr, (px + 28, py - 13), "White = D65", F(FR, 26), FG, wa)
    # right rail: phase A readouts
    rail_a = 1 - fade(t, *TUPLE_OUT)
    if rail_a > 0:
        if t < PURP_T1:
            txt(dr, (760, 170), f"{st.wl_text(t)} nm", F(FB, 52), ACC_TXT, rail_a)
            txt(dr, (760, 240), "Pure spectral light,", F(FR, 28), FG, rail_a)
            txt(dr, (760, 280), "one wavelength at a time", F(FR, 28), FG, rail_a)
        else:
            txt(dr, (760, 170), "380–700 nm", F(FB, 52), ACC_TXT, rail_a)
            txt(dr, (760, 240), "All the colors a human eye", F(FR, 28), FG, rail_a)
            txt(dr, (760, 280), "can see, in one field", F(FR, 28), FG, rail_a)
    ta = fade(t, *TUPLE_IN) * (1 - fade(t, *TUPLE_OUT))
    txt(dr, (790, 415), "( 0.80 , 0.20 , 0.10 )", F(FB, 38), ACC_TXT, ta)
    txt(dr, (790, 472), "Numbers only — which color is it?", F(FR, 26), MUT, ta)
    # right rail: phase B labels
    sa = fade(t, *SRGB_LAB)
    txt(dr, (760, 170), "sRGB", F(FB, 44), ACC_TXT, sa)
    txt(dr, (760, 240), "One space — its section", F(FR, 27), FG, sa)
    txt(dr, (760, 280), "of the whole field", F(FR, 27), FG, sa)
    t2a = fade(t, *TRI2_LAB)
    txt(dr, (760, 360), "A smaller device —", F(FR, 26), MUT, t2a)
    txt(dr, (760, 398), "a smaller section", F(FR, 26), MUT, t2a)
    txt(dr, (60, 660), "CIE 1931 chromaticity — x →, y ↑", F(FR, 22), MUT)
    return im

def phase_c_land(st, t):
    im = Image.new("RGBA", (1280, 720), BG + (255,))
    dr = ImageDraw.Draw(im, "RGBA")
    dr.text((60, 140), "Color model", font=F(FB, 34), fill=FG + (255,))
    dr.text((60, 195), "( 0.80 , 0.20 , 0.10 )", font=F(FB, 40), fill=ACC_TXT + (255,))
    dr.text((60, 255), "Numbers only — which color is it?", font=F(FR, 26), fill=MUT + (255,))
    dr.text((700, 140), "Color space", font=F(FB, 34), fill=ACC_TXT + (255,))
    dr.text((700, 200), "Model + primaries + white point", font=F(FR, 27), fill=FG + (255,))
    for i, (lab, c) in enumerate([("R", (255, 70, 60)), ("G", (80, 255, 120)), ("B", (90, 140, 255))]):
        x = 700 + i * 130
        dr.ellipse([x, 270, x + 54, 324], fill=c + (255,))
        dr.text((x + 16, 335), lab, font=F(FB, 26), fill=FG + (255,))
    dr.ellipse([700, 420, 754, 474], fill=(245, 245, 245, 255))
    dr.text((770, 435), "White = D65", font=F(FR, 26), fill=FG + (255,))
    dr.text((700, 480), "Now both devices agree ✓", font=F(FB, 28), fill=GREEN_OK + (255,))
    dr.text((60, 522), "Some spaces are physical — a book of printed swatches",
            font=F(FR, 26), fill=MUT + (255,))
    for i, (c, name, num) in enumerate(SWATCHES):
        a = fade(t, SWATCH_T0 + i * SWATCH_STAG, SWATCH_T0 + i * SWATCH_STAG + 0.45)
        paste_fade(im, swatch_card(172, 118, c, name, num, True), (60 + i * 193, 556), a)
    return im

# ---------------- portrait ----------------
PORT = dict(W=720, H=1280, OX=122, OY=800, SC=640)

def phase_ab_port(st, t):
    im = st.field(t).convert("RGBA")
    dr = ImageDraw.Draw(im, "RGBA")
    st.draw_trace(dr, t)
    u1 = min(1.0, max(0.0, (t - TRI_T0) / (TRI_T1 - TRI_T0)))
    if u1 > 0: st.draw_tri(dr, SRGB, (255, 255, 255), u1, width=6)
    u2 = min(1.0, max(0.0, (t - TRI2_T0) / (TRI2_T1 - TRI2_T0)))
    if u2 > 0: st.draw_tri(dr, TRI2, GOLD, u2, width=5, dot_r=9)
    la = fade(t, *RGB_LAB)
    for (x, y), lab in zip(SRGB, ["R", "G", "B"]):
        px, py = st.P(x, y)
        txt(dr, (px + 14, py - 12), lab, F(FB, 22), FG, la)
    wa = fade(t, *WHITE_IN)
    if wa > 0:
        px, py = st.P(*D65)
        dr.ellipse([px - 11, py - 11, px + 11, py + 11], fill=(245, 245, 245, int(255 * wa)),
                   outline=(0, 0, 0, int(255 * wa)), width=3)
        tw = dr.textlength("White = D65", font=F(FR, 21))
        dr.rounded_rectangle([px + 20, py - 17, px + 30 + tw, py + 19], 7,
                             fill=(0, 0, 0, int(150 * wa)))
        txt(dr, (px + 25, py - 11), "White = D65", F(FR, 21), FG, wa)
    rail_a = 1 - fade(t, *TUPLE_OUT)
    if rail_a > 0:
        if t < PURP_T1:
            ctxt(dr, 360, 185, f"{st.wl_text(t)} nm", F(FB, 40), ACC_TXT, rail_a)
            ctxt(dr, 360, 240, "Pure spectral light, one wavelength at a time", F(FR, 21), FG, rail_a)
        else:
            ctxt(dr, 360, 185, "380–700 nm", F(FB, 40), ACC_TXT, rail_a)
            ctxt(dr, 360, 240, "All the colors a human eye can see", F(FR, 21), FG, rail_a)
    sa = fade(t, *SRGB_LAB)
    ctxt(dr, 360, 185, "sRGB", F(FB, 40), ACC_TXT, sa)
    ctxt(dr, 360, 240, "One space — its section of the whole field", F(FR, 21), FG, sa)
    t2a = fade(t, *TRI2_LAB)
    ctxt(dr, 360, 812, "A smaller device grabs a smaller section", F(FR, 20), MUT, t2a)
    return im

def phase_c_port(st, t):
    im = Image.new("RGBA", (720, 1280), BG + (255,))
    dr = ImageDraw.Draw(im, "RGBA")
    dr.text((48, 185), "Color model", font=F(FB, 30), fill=FG + (255,))
    dr.text((48, 232), "( 0.80 , 0.20 , 0.10 )", font=F(FB, 32), fill=ACC_TXT + (255,))
    dr.text((48, 282), "Numbers only — which color is it?", font=F(FR, 23), fill=MUT + (255,))
    dr.text((48, 360), "Color space", font=F(FB, 30), fill=ACC_TXT + (255,))
    dr.text((48, 407), "Model + primaries + white point", font=F(FR, 24), fill=FG + (255,))
    for i, (lab, c) in enumerate([("R", (255, 70, 60)), ("G", (80, 255, 120)), ("B", (90, 140, 255))]):
        x = 48 + i * 104
        dr.ellipse([x, 452, x + 44, 496], fill=c + (255,))
        dr.text((x + 13, 502), lab, font=F(FB, 22), fill=FG + (255,))
    dr.ellipse([48, 548, 92, 592], fill=(245, 245, 245, 255))
    dr.text((108, 560), "White = D65", font=F(FR, 24), fill=FG + (255,))
    dr.text((48, 625), "Now both devices agree ✓", font=F(FB, 25), fill=GREEN_OK + (255,))
    dr.text((48, 690), "Some spaces are physical — a book of swatches",
            font=F(FR, 22), fill=MUT + (255,))
    for i, (c, name, num) in enumerate(SWATCHES):
        a = fade(t, SWATCH_T0 + i * SWATCH_STAG, SWATCH_T0 + i * SWATCH_STAG + 0.45)
        paste_fade(im, swatch_card(104, 118, c, name, num, False), (18 + i * 116, 725), a)
    return im

def frame(st, port, t):
    if port:
        ab, c = phase_ab_port(st, t), None
        if t >= XF_C0:
            c = phase_c_port(st, t)
    else:
        ab, c = phase_ab_land(st, t), None
        if t >= XF_C0:
            c = phase_c_land(st, t)
    if c is not None:
        u = ease((t - XF_C0) / (XF_C1 - XF_C0))
        im = Image.blend(ab.convert("RGB"), c.convert("RGB"), u).convert("RGBA")
    else:
        im = ab
    ov = header("What Is a Color Space?", t, st.W, st.H)
    if ov: im = Image.alpha_composite(im, ov)
    return im.convert("RGB")

def render(st, port, total, tag, outp):
    fd = os.path.join(FRAMES, tag)
    os.makedirs(fd, exist_ok=True)
    n = int(round(total * FPS))
    for k in range(n):
        frame(st, port, k / FPS).save(os.path.join(fd, f"{k:04d}.png"))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i",
                    os.path.join(fd, "%04d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", outp], check=True)
    print("grab clip", outp, f"({n} frames, {n / FPS:.2f}s)")

def main():
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "json", os.path.join(HERE, "audio-umbrella", "beat1.mp3")],
                         capture_output=True, text=True)
    raw = float(json.loads(out.stdout)["format"]["duration"])
    total = raw / ATEMPO + 0.5
    print(f"narration {raw:.3f}s -> segment {raw / ATEMPO:.3f}s -> clip {total:.3f}s")
    render(Stage(**LAND), False, total, "beat1grab",
           os.path.join(CLIPS, "beat1.mp4"))
    render(Stage(**PORT), True, total, "beat1grab-port",
           os.path.join(CLIPS, "portrait", "beat1.mp4"))

if __name__ == "__main__":
    main()
