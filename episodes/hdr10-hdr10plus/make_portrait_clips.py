#!/usr/bin/env python3
"""Episode 18 portrait clips (720x1280) — native portrait renders of
the four beats (the same diagrams, re-laid for the tall frame; main
content y 190..840, closing text y 1010..1160, clear of the caption
band). Clips are rendered at the FULL segment length (fitted speech
+ TAIL_PAD) so the portrait build never loops a clip.
Output: clips/portrait/beatN.mp4 (30 fps)."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
import sys
sys.path.insert(0, HERE)
import panels

W, H, FPS = 720, 1280, 30
BG = (12, 12, 16)
FG = (238, 238, 242)
MUT = (158, 158, 168)
PANEL = (22, 22, 28)
EDGE = (64, 64, 76)
CYAN = (90, 200, 255)
GOLD = (255, 214, 90)
RED = (255, 110, 110)
GREEN = (120, 230, 150)
BLUE = (120, 160, 255)
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
FB = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
FR = os.path.join(FONT_DIR, "DejaVuSans.ttf")

def F(path, size):
    return ImageFont.truetype(path, size)

def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))

def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)

def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3

def mix(a, b, u):
    u = clamp(u)
    return tuple(int(round(a[i] + (b[i] - a[i]) * u)) for i in range(3))

_FIT = {1: 73.500, 2: 96.957, 3: 85.609, 4: 64.435}
def seg_dur(beat):
    return _FIT[beat] + panels.TAIL_PAD.get(beat, 0.0)

_TIMINGS = None
def _timings():
    global _TIMINGS
    if _TIMINGS is None:
        with open(os.path.join(HERE, "timings.json")) as f:
            _TIMINGS = json.load(f)
    return _TIMINGS

def anchors(idx):
    """Sentence start times (fitted) for beat idx, from timings.json."""
    return [s["start"] for s in _timings()["beats"][idx - 1]["sentences"]]

def word_onset(idx, sent, word):
    """Fitted onset of DISPLAY word `word` (0-based) of sentence
    `sent` (0-based) in beat idx — the chip timing basis."""
    return _timings()["beats"][idx - 1]["sentences"][sent]["word_starts"][word]

def text_a(im, xy, s, font, fill, a=1.0, anchor=None):
    if a <= 0.01 or not s:
        return
    fill = tuple(fill) + (int(255 * clamp(a)),)
    ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor=anchor)

def tw(font, s):
    return ImageDraw.Draw(Image.new("RGB", (8, 8))).textlength(s, font=font)

def panel_box(dr, box, fill=PANEL, edge=EDGE, width=2):
    dr.rounded_rectangle(box, 10, fill=fill, outline=edge, width=width)

def name_chip(im, x, y, name, sub, edge, a):
    if a <= 0.01:
        return
    f_name, f_sub = F(FB, 26), F(FR, 16)
    wpx = int(max(tw(f_name, name), tw(f_sub, sub))) + 44
    hpx = 78
    y = y - int(8 * a)
    lay = Image.new("RGBA", (wpx + 8, hpx + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([3, 3, wpx + 3, hpx + 3], 12,
                        fill=(26, 26, 34, int(242 * a)),
                        outline=tuple(edge) + (int(255 * a),), width=3)
    d.text((24, 12), name, font=f_name, fill=(255, 255, 255, int(255 * a)))
    d.text((24, 48), sub, font=f_sub,
           fill=(178, 178, 188, int(255 * a)))
    im.alpha_composite(lay, (int(x), int(y)))

def chip_env(t, onset, out_at=None, hold=3.2):
    if t < onset:
        return 0.0
    a = ease((t - onset) / 0.35)
    end = out_at if out_at is not None else onset + hold
    if t > end - 0.6:
        a = min(a, ease((end - t) / 0.6))
    return a

# ---- PQ EOTF (ST 2084), shared constants with the landscape file --
M1, M2 = 0.1593017578125, 78.84375
C1, C2, C3 = 0.8359375, 18.8515625, 18.6875
def pq_eotf(n):
    n = clamp(n)
    nm = n ** (1.0 / M2)
    num = max(nm - C1, 0.0)
    den = C2 - C3 * nm
    return 10000.0 * (num / den) ** (1.0 / M1) if num > 0 else 0.0

LOCUS = [(0.174, 0.005), (0.173, 0.005), (0.171, 0.005), (0.164, 0.011),
         (0.157, 0.018), (0.144, 0.030), (0.124, 0.058), (0.091, 0.133),
         (0.045, 0.295), (0.008, 0.538), (0.014, 0.750), (0.074, 0.834),
         (0.155, 0.806), (0.230, 0.754), (0.302, 0.692), (0.373, 0.625),
         (0.444, 0.555), (0.513, 0.487), (0.575, 0.424), (0.627, 0.373),
         (0.665, 0.335), (0.691, 0.308), (0.707, 0.293), (0.726, 0.274),
         (0.735, 0.265)]
REC2020 = [(0.708, 0.292), (0.170, 0.797), (0.131, 0.046)]

_SCENE_CACHE = {}
def scene_image(w, h, kind):
    key = (w, h, kind)
    if key in _SCENE_CACHE:
        return _SCENE_CACHE[key].copy()
    xs = np.linspace(0, 1, w)[None, :]
    ys = np.linspace(0, 1, h)[:, None]
    if kind == "day":
        sky = np.stack([0.25 + 0.45 * xs + 0.1 * ys,
                        0.45 + 0.25 * xs - 0.15 * ys,
                        0.85 - 0.35 * ys + 0.0 * xs], -1)
        ground = np.stack([0.16 + 0.1 * xs, 0.30 + 0.12 * xs,
                           0.14 + 0.05 * xs], -1)
        img = np.where((ys < 0.62)[..., None], sky, ground)
        cx, cy = 0.72 * w, 0.30 * h
        r2 = ((np.arange(w)[None, :] - cx) ** 2
              + (np.arange(h)[:, None] - cy) ** 2)
        img = np.where((r2 < (0.10 * w) ** 2)[..., None],
                       np.array([1.0, 0.92, 0.62]), img)
    elif kind == "candle":
        base = np.stack([0.16 + 0.05 * xs, 0.10 + 0.03 * xs,
                         0.06 + 0.0 * xs], -1)
        img = base * np.ones((h, w, 1))
        cx, cy = 0.5 * w, 0.68 * h
        r2 = ((np.arange(w)[None, :] - cx) ** 2
              + (np.arange(h)[:, None] - cy) ** 2) / (0.16 * w) ** 2
        glow = np.clip(1.2 - r2, 0, 1) ** 2
        img = img + glow[..., None] * np.array([1.0, 0.62, 0.18])
    elif kind == "room":
        img = np.stack([0.30 + 0.25 * xs - 0.1 * ys,
                        0.34 + 0.18 * xs - 0.08 * ys,
                        0.38 + 0.1 * ys + 0.0 * xs], -1)
    elif kind == "explosion":
        cx, cy = 0.5 * w, 0.5 * h
        r = np.sqrt(((np.arange(w)[None, :] - cx) / (0.55 * w)) ** 2
                    + ((np.arange(h)[:, None] - cy) / (0.55 * h)) ** 2)
        core = np.clip(1.3 - r, 0, 1)
        img = np.stack([0.12 + 1.0 * core ** 1.5,
                        0.08 + 0.78 * core ** 2,
                        0.08 + 0.30 * core ** 3], -1)
    img = (np.clip(img, 0, 1) * 255).astype(np.uint8)
    out = Image.fromarray(img, "RGB").convert("RGBA")
    _SCENE_CACHE[key] = out
    return out.copy()

def paste_scene(im, box, kind, alpha=1.0):
    x0, y0, x1, y1 = [int(v) for v in box]
    sc = scene_image(x1 - x0, y1 - y0, kind)
    if alpha < 0.999:
        sc.putalpha(sc.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(sc, (x0, y0))

def gradient_strip(im, box, curve=None, peak=1.0, dim=1.0):
    x0, y0, x1, y1 = [int(v) for v in box]
    n = max(2, x1 - x0)
    vals = np.linspace(0, 1, n)
    if curve is not None:
        b = np.array([curve(float(v)) for v in vals])
    else:
        b = vals
    b = np.clip(b * peak * dim, 0, 1)
    g = (40 + 215 * b).astype(np.uint8)
    strip = np.repeat(g[None, :, None], y1 - y0, axis=0)
    strip = np.concatenate([strip, strip, strip], axis=2)
    im.alpha_composite(Image.fromarray(strip, "RGB").convert("RGBA"),
                       (x0, y0))
    ImageDraw.Draw(im).rounded_rectangle([x0, y0, x1, y1], 4,
                                         outline=EDGE, width=2)

# ---- tone curves (same numbers as the landscape file) -------------
MASTER_PEAK = 4000.0
FILM_MAXCLL = 2800.0
TV_PEAK = 1000.0

def _planned(x):
    import numpy as _np
    return _np.where(x <= 600.0, x,
                     600.0 + 400.0 * (1 - _np.exp(-(x - 600.0) / 620.0))
                     / (1 - math.exp(-2200.0 / 620.0)))

def _static3(x):
    import numpy as _np
    return _np.where(x <= 600.0, x,
                     600.0 + 400.0 * (1 - _np.exp(-(x - 600.0) / 1250.0))
                     / (1 - math.exp(-3400.0 / 1250.0)))

def _scene_curve(x, peak):
    return TV_PEAK * (1 - math.exp(-2.6 * x / peak)) / (1 - math.exp(-2.6))

SCENES3 = [("candle", 120), ("candle", 150), ("room", 300),
           ("candle", 100), ("explosion", 4000), ("candle", 130),
           ("room", 260), ("candle", 110)]

def render(beat, fn):
    dur = seg_dur(beat)
    n = int(round(dur * FPS))
    out = os.path.join(HERE, "clips", "portrait", f"beat{beat}.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    import subprocess
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
           "-pix_fmt", "yuv420p", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(n):
        frame = fn(i / FPS).convert("RGB")
        p.stdin.write(frame.tobytes())
    p.stdin.close()
    p.wait()
    print(f"portrait beat {beat}: {n} frames {dur:.2f}s -> {out}")


# ==================================================================
# PORTRAIT BEAT 1 — The open baseline
# ==================================================================
def pbeat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    if t >= A[9]:
        u = ease((t - A[9]) / 0.9)
        if u < 1.0:
            _pb1_a(im, t, A)
            top = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            _pb1_b(top, t, A)
            top.putalpha(top.split()[3].point(lambda v: int(v * u)))
            im.alpha_composite(top)
        else:
            _pb1_b(im, t, A)
        return im
    _pb1_a(im, t, A)
    return im

def _pb1_a(im, t, A):
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 22); f_sm = F(FR, 18); f_tag = F(FB, 24)

    def a_in(start, dur=0.7):
        return ease((t - start) / dur)
    # timeline
    ty = 208
    dr.line([60, ty, 660, ty], fill=EDGE, width=3)
    for yr, x, lit_at in (("2014", 230, None), ("2015", 400, A[3])):
        lit = 1.0 if lit_at is None else a_in(lit_at, 0.5)
        col = mix(MUT, GOLD, lit) if lit_at is not None else (110, 110, 116)
        dr.line([x, ty - 10, x, ty + 10], fill=col, width=3)
        text_a(im, (x, ty - 32), yr, f_lab, col, anchor="mm")
    if t >= A[3]:
        text_a(im, (400, 240), "Consumer Technology Association", f_sm,
               FG, a_in(A[3]), anchor="mm")
    if t < A[1]:
        text_a(im, (W / 2, 240), "Two names — one beat in the HDR episode",
               f_sm, MUT, a_in(0.0), anchor="mm")
    dim = a_in(A[1], 0.8) if t >= A[1] else 0.0
    for lab, box, is_plus in (("HDR10", (150, 268, 340, 318), False),
                              ("HDR10+", (380, 268, 570, 318), True)):
        d = dim if is_plus else 0.0
        edge = mix(EDGE, GOLD, (a_in(A[2], 0.6) if not is_plus else 0.0))
        panel_box(dr, box, fill=mix(PANEL, (14, 14, 18), d), edge=edge,
                  width=3)
        text_a(im, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), lab,
               f_tag, mix(FG, (120, 120, 126), d), anchor="mm")
    # picture frame
    frame = (85, 340, 635, 620)
    paste_scene(im, frame, "day")
    dr.rectangle(frame, outline=FG, width=3)
    # metadata dock
    if t >= A[7]:
        ma = a_in(A[7], 0.7)
        mx = 660 - 140 * ease_out(ma)
        panel_box(dr, (mx, 385, mx + 130, 465), fill=(26, 26, 34),
                  edge=GOLD, width=2)
        for i in range(3):
            yy = 405 + i * 20
            dr.line([mx + 14, yy, mx + 116, yy], fill=MUT, width=4)
        text_a(im, (mx + 65, 472), "metadata", f_sm, FG, ma, anchor="mm")
    # ten-bit ramp
    if t >= A[6]:
        ra = a_in(A[6], 0.5)
        rx0, ry0, rw = 85, 640, 550
        nfill = int(10 * clamp((t - A[6]) / max(0.1, (A[7] - A[6]) * 0.9))
                    + 0.0001)
        for i in range(10):
            v = 30 + int(215 * (i + 1) / 10)
            col = (v, v, v) if i < nfill else (24, 24, 30)
            dr.rectangle([rx0 + i * (rw // 10), ry0,
                          rx0 + (i + 1) * (rw // 10) - 2, ry0 + 44],
                         fill=mix(BG, col, ra), outline=mix(BG, EDGE, ra))
        text_a(im, (635 - tw(f_lab, "10-bit"), 692), "10-bit", f_lab,
               FG, ra)
    # PQ mini-plot + chromaticity boxes
    if t >= A[4]:
        pa = a_in(A[4], 0.6)
        panel_box(dr, (48, 724, 348, 848), fill=mix(BG, PANEL, pa),
                  edge=mix(BG, EDGE, pa))
        text_a(im, (62, 734), "PQ curve", f_sm, mix(BG, FG, pa))
        px, py, pw, ph = 70, 772, 250, 58
        def X(c): return px + pw * c
        def Y(lum):
            lum = max(lum, 0.1)
            return py + ph - ph * (math.log10(lum) + 1) / 5
        dr.line([px, py + ph, px + pw, py + ph], fill=mix(BG, EDGE, pa),
                width=2)
        dr.line([px, py, px, py + ph], fill=mix(BG, EDGE, pa), width=2)
        du = clamp((t - A[4]) / max(0.1, (A[5] - A[4]) * 0.95))
        n = max(2, int(49 * ease_out(du)))
        pts = [(X(i / 48), Y(pq_eotf(i / 48))) for i in range(n)]
        if len(pts) > 1:
            dr.line(pts, fill=mix(BG, CYAN, pa), width=3)
    if t >= A[5]:
        ca = a_in(A[5], 0.6)
        panel_box(dr, (372, 724, 672, 848), fill=mix(BG, PANEL, ca),
                  edge=mix(BG, EDGE, ca))
        text_a(im, (386, 734), "Rec. 2020 colour", f_sm, mix(BG, FG, ca))
        def CX(x): return 398 + x * 330
        def CY(y): return 840 - y * 82
        loc = [(CX(x), CY(y)) for x, y in LOCUS]
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).polygon(loc, fill=(90, 200, 255, int(46 * ca)))
        im.alpha_composite(lay)
        dr = ImageDraw.Draw(im)
        dr.line(loc + [loc[0]], fill=mix(BG, MUT, ca), width=2)
        tri = [(CX(x), CY(y)) for x, y in REC2020]
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).polygon(tri, fill=(255, 214, 90, int(52 * ca)))
        im.alpha_composite(lay)
        dr = ImageDraw.Draw(im)
        dr.line(tri + [tri[0]], fill=mix(BG, GOLD, ca), width=2)
        wx, wy = CX(0.3127), CY(0.3290)
        dr.ellipse([wx - 3, wy - 3, wx + 3, wy + 3], fill=mix(BG, FG, ca))
    # badge line
    if t >= A[8]:
        ba = a_in(A[8], 0.7)
        text_a(im, (W / 2, 1010),
               "HDR10 = PQ + Rec. 2020 + 10-bit + static metadata",
               F(FB, 20), GOLD, ba, anchor="mm")
        text_a(im, (W / 2, 1046), "Open — free for anyone to build to",
               f_sm, MUT, ba, anchor="mm")
    # chips
    cta_on = word_onset(1, 3, 4)
    st_on = word_onset(1, 4, 3)
    name_chip(im, 48, 1000, "CTA-861.3", "HDR static metadata extensions",
              GOLD, chip_env(t, cta_on, out_at=st_on))
    name_chip(im, 48, 1000, "ST 2084", "The PQ Transfer Function",
              CYAN, chip_env(t, st_on, hold=3.4))

def _pb1_b(im, t, A):
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 22); f_sm = F(FR, 18)

    def a_in(start, dur=0.7):
        return ease((t - start) / dur)
    text_a(im, (W / 2, 290), "The baseline format on every Ultra HD Blu-ray",
           f_lab, FG, a_in(A[9] + 0.3), anchor="mm")
    text_a(im, (W / 2, 326),
           "The one HDR format every HDR display is expected to play",
           f_sm, MUT, a_in(A[9] + 0.5), anchor="mm")
    cells = [(48, 370), (372, 370), (48, 570), (372, 570)]
    for i, (x, y) in enumerate(cells):
        sa = a_in(A[9] + 0.15 + i * 0.18, 0.6)
        box = (x, y, x + 300, y + 180)
        if i == 3:
            # the disc case
            panel_box(dr, (x + 55, y + 8, x + 245, y + 172),
                      fill=mix(BG, PANEL, sa), edge=mix(BG, GOLD, sa),
                      width=2)
            paste_scene(im, (x + 69, y + 22, x + 231, y + 100), "day",
                        alpha=sa)
            text_a(im, (x + 150, y + 128), "HDR10", F(FB, 16),
                   mix(BG, FG, sa), anchor="mm")
            text_a(im, (x + 150, y + 152), "Ultra HD Blu-ray", f_sm,
                   mix(BG, MUT, sa), anchor="mm")
            continue
        panel_box(dr, box, fill=mix(BG, PANEL, sa), edge=mix(BG, EDGE, sa))
        sc = (x + 12, y + 12, x + 288, y + 128)
        paste_scene(im, sc, "day", alpha=sa)
        dr.rectangle(sc, outline=mix(BG, EDGE, sa), width=2)
        text_a(im, (x + 150, y + 152), "HDR10", F(FB, 18),
               mix(BG, GOLD, sa), anchor="mm")
    if t >= A[10]:
        text_a(im, (W / 2, 1080),
               "Whatever else a screen supports, it supports this.",
               f_lab, FG, a_in(A[10], 0.8), anchor="mm")


# ==================================================================
# PORTRAIT BEAT 2 — Metadata steers the curve
# ==================================================================
def pbeat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 22); f_sm = F(FR, 18); f_head = F(FB, 21)
    f_tick = F(FR, 15)

    def a_in(start, dur=0.7):
        return ease((t - start) / dur)
    s3_len = (A[3] - A[2]) if len(A) > 3 else 10.0
    s4_len = (A[4] - A[3]) if len(A) > 4 else 10.0
    meta_dim = 0.0
    if t >= A[9]:
        meta_dim = 0.55 * ease((t - A[9]) / 0.6)
    if t >= A[10]:
        meta_dim = 0.55 * (1 - ease((t - A[10]) / 0.6))
    panel_a = 1.0 - meta_dim
    # panels live in phase 1 only (sentences 1-4); the tall frame has
    # no room for them beside the bars and the curve plot, so they
    # fade out as the pixel row takes the stage and stay out.
    panels_on = 1.0
    if t >= A[4]:
        panels_on = 0.0
    elif t >= A[4] - 0.4:
        panels_on = 1.0 - ease((t - (A[4] - 0.4)) / 0.4)
    pa_all = panel_a * panels_on

    if pa_all > 0.01 and t >= A[1]:
        pa = a_in(A[1], 0.7) * pa_all
        panel_box(dr, (48, 190, 672, 430), fill=mix(BG, PANEL, pa),
                  edge=mix(BG, EDGE, pa))
        text_a(im, (68, 206), "Mastering display", f_head, mix(BG, FG, pa))
        text_a(im, (68, 236), "The screen the film was finished on",
               f_tick, mix(BG, MUT, pa))
        if t >= A[2]:
            fa = a_in(A[2] + 0.10 * s3_len, 0.6) * pa_all
            tri = [(104, 316), (160, 272), (198, 316)]
            dr.line(tri + [tri[0]], fill=mix(BG, MUT, fa), width=2)
            for (cx, cy), col in zip(tri, [(255, 92, 80), (110, 220, 130),
                                           (110, 150, 255)]):
                dr.ellipse([cx - 5, cy - 5, cx + 5, cy + 5],
                           fill=mix(BG, col, fa))
            text_a(im, (232, 284), "primaries", f_sm, mix(BG, FG, fa))
            fa = a_in(A[2] + 0.42 * s3_len, 0.6) * pa_all
            dr.ellipse([98, 344, 110, 356], fill=mix(BG, FG, fa))
            text_a(im, (232, 334), "White Point", f_sm, mix(BG, FG, fa))
            fa = a_in(A[2] + 0.68 * s3_len, 0.6) * pa_all
            text_a(im, (68, 382), "Brightest it could show — 4,000 nits",
                   f_tick, mix(BG, FG, fa))
            text_a(im, (68, 404), "Darkest — 0.0005 nits",
                   f_tick, mix(BG, FG, fa))
        panel_box(dr, (48, 450, 672, 700), fill=mix(BG, PANEL, pa),
                  edge=mix(BG, EDGE, pa))
        text_a(im, (68, 466), "The film itself", f_head, mix(BG, FG, pa))
        if t >= A[3]:
            fa = a_in(A[3], 0.6) * pa_all
            avgs = [90, 210, 420, 150, 260]
            for i in range(5):
                fx = 68 + i * 120
                paste_scene(im, (fx, 510, fx + 104, 590),
                            "room" if i % 2 else "candle", alpha=fa)
                dr.rectangle([fx, 510, fx + 104, 590],
                             outline=mix(BG, EDGE, fa), width=2)
                bh = 3 + int(17 * avgs[i] / 420.0)
                glow = (i == 2 and t >= A[3] + 0.62 * s4_len)
                dr.rectangle([fx + 4, 622 - bh, fx + 100, 622],
                             fill=mix(BG, BLUE if glow else (90, 90, 100),
                                      fa))
            if t < A[3] + 0.45 * s4_len:
                sx = 68 + 596 * clamp((t - A[3]) / (0.45 * s4_len))
                dr.line([sx, 504, sx, 628], fill=mix(BG, CYAN, fa), width=2)
            if t >= A[3] + 0.35 * s4_len:
                px_, py_ = 68 + 2 * 120 + 78, 545
                dr.rectangle([px_ - 4, py_ - 4, px_ + 4, py_ + 4],
                             fill=mix(BG, (255, 255, 255), fa))
                text_a(im, (68, 640),
                       "MaxCLL — brightest single pixel · 2,800 nits",
                       f_tick, mix(BG, CYAN, fa))
            if t >= A[3] + 0.62 * s4_len:
                fa2 = a_in(A[3] + 0.62 * s4_len, 0.6) * pa_all
                text_a(im, (68, 666),
                       "MaxFALL — brightest frame average · 420 nits",
                       f_tick, mix(BG, BLUE, fa2))
    # S1-S2: the metadata block under the panels
    if t < A[4] and t >= A[0]:
        ba = 1.0 if t < A[1] else 0.55
        if t >= A[4] - 0.4:
            ba *= 1.0 - ease((t - (A[4] - 0.4)) / 0.4)
        panel_box(dr, (235, 725, 485, 800), fill=mix(BG, (26, 26, 34), ba),
                  edge=mix(BG, GOLD, ba), width=2)
        for i in range(3):
            yy = 748 + i * 22
            dr.line([259, yy, 461, yy], fill=mix(BG, MUT, ba), width=4)
        text_a(im, (360, 812), "metadata", f_lab, mix(BG, FG, ba),
               anchor="mm")
    # ---- phase 2: pixels + bars (sentences 5-7) -------------------
    if A[4] <= t < A[7]:
        pa = a_in(A[4], 0.6)
        vals = [0.08, 0.21, 0.35, 0.47, 0.58, 0.72, 0.86, 0.97]
        for i, v in enumerate(vals):
            x = 48 + i * 78
            g = int(40 + 205 * v)
            dr.rectangle([x, 250, x + 64, 314],
                         fill=mix(BG, (g, g, g), pa),
                         outline=mix(BG, EDGE, pa), width=2)
            text_a(im, (x + 32, 322), f"{v:.2f}", f_tick,
                   mix(BG, MUT, pa), anchor="mm")
        dr.rounded_rectangle([48, 352, 74, 382], 5,
                             outline=mix(BG, GOLD, pa), width=3)
        dr.arc([53, 340, 69, 362], 180, 360, fill=mix(BG, GOLD, pa),
               width=3)
        text_a(im, (86, 356), "The pixels — unchanged", f_sm,
               mix(BG, FG, pa))
        if t >= A[5]:
            ba = a_in(A[5], 0.7)
            bx0, bx1, by = 48, 672, 440
            def LX(lum):
                return bx0 + (bx1 - bx0) * (math.log10(max(lum, 0.1)) + 1) / 5
            gradient_strip(im, (bx0, by, bx1, by + 32),
                           curve=lambda u: u ** 0.55)
            dr = ImageDraw.Draw(im)
            for lum, lab in ((1, "1"), (100, "100"), (10000, "10,000")):
                dr.line([LX(lum), by + 36, LX(lum), by + 43],
                        fill=mix(BG, MUT, ba), width=2)
                text_a(im, (LX(lum), by + 47), lab, f_tick,
                       mix(BG, MUT, ba), anchor="mm")
            dr.line([LX(4000), by - 10, LX(4000), by + 32],
                    fill=mix(BG, GOLD, ba), width=3)
            text_a(im, (LX(4000) - tw(f_tick, "Mastering — 4,000"),
                        by - 36), "Mastering — 4,000", f_tick,
                   mix(BG, GOLD, ba))
            text_a(im, (bx0, by + 72),
                   "PQ — absolute: every value is a real brightness",
                   f_sm, mix(BG, FG, ba))
            if t >= A[6]:
                ta = a_in(A[6], 0.7)
                gradient_strip(im, (bx0, 580, LX(1000), 612),
                               curve=lambda u: u ** 0.55)
                dr = ImageDraw.Draw(im)
                text_a(im, (bx0, 624), "Your television — 1,000 nits",
                       f_sm, mix(BG, FG, ta))
                text_a(im, (bx0, 654),
                       "It re-plans the picture for its own, smaller range",
                       f_sm, mix(BG, MUT, ta))
    # ---- phase 3: the tone-curve plot (sentence 8 on) -------------
    if t >= A[7]:
        ca = a_in(A[7], 0.7)
        px, py, pw, ph = 78, 250, 560, 280   # bottom = 530
        def X(v): return px + pw * v / MASTER_PEAK
        def Y(v): return (py + ph) - ph * v / 1200.0
        if t < A[9]:
            text_a(im, (48, 200), "Tone mapping — the metadata is its input",
                   f_sm, FG, ca)
        for gv in (0, 1000, 2000, 3000, 4000):
            dr.line([X(gv), py, X(gv), py + ph], fill=(30, 30, 38), width=1)
            text_a(im, (X(gv), py + ph + 8), f"{gv:,}", f_tick, MUT,
                   ca, anchor="mm")
        dr.line([px, py + ph, px + pw, py + ph], fill=mix(BG, EDGE, ca),
                width=2)
        dr.line([px, py, px, py + ph], fill=mix(BG, EDGE, ca), width=2)
        dr.line([X(FILM_MAXCLL), py, X(FILM_MAXCLL), py + ph],
                fill=mix(BG, CYAN, ca), width=2)
        text_a(im, (X(FILM_MAXCLL) - 12 - tw(f_tick, "MaxCLL 2,800"),
                    py + 8), "MaxCLL 2,800", f_tick, mix(BG, CYAN, ca))
        dr.line([px, Y(TV_PEAK), px + pw, Y(TV_PEAK)],
                fill=mix(BG, GOLD, ca), width=2)
        text_a(im, (px + 6, Y(TV_PEAK) - 26), "Television Peak — 1,000",
               f_tick, mix(BG, GOLD, ca))
        phase = "planned"
        if t >= A[9]:
            half = A[9] + 0.5 * ((A[10] - A[9]) if len(A) > 10 else 8.0)
            phase = "clip" if t < half else "squash"
            text_a(im, (48, 200), "Without the metadata — guessing",
                   f_sm, RED, a_in(A[9], 0.5))
        curve = {"planned": _planned, "clip": lambda x: min(x, TV_PEAK),
                 "squash": lambda x: x * (TV_PEAK / MASTER_PEAK)}[phase]
        col = CYAN if phase == "planned" else RED
        if phase == "planned":
            du = clamp((t - A[8]) / max(0.1, (A[9] - A[8]) * 0.9)) \
                if t >= A[8] else 0.0
        else:
            st = A[9] if phase == "clip" else \
                A[9] + 0.5 * ((A[10] - A[9]) if len(A) > 10 else 8.0)
            du = clamp((t - st) / 1.2)
        n = max(2, int(97 * ease_out(du)))
        pts = [(X(4000.0 * i / 96), Y(curve(4000.0 * i / 96)))
               for i in range(n)]
        if len(pts) > 1:
            dr.line(pts, fill=mix(BG, col, ca), width=4)
        def out_curve(u):
            return (curve(u * FILM_MAXCLL) / TV_PEAK) ** 0.6
        gradient_strip(im, (48, 590, 672, 620), curve=lambda u: u ** 0.6)
        gradient_strip(im, (48, 645, 672, 675), curve=out_curve)
        dr = ImageDraw.Draw(im)
        text_a(im, (48, 566), "In — the film", f_tick, MUT, ca)
        text_a(im, (48, 682), "Out — as shown", f_tick, MUT, ca)
        if phase == "clip":
            text_a(im, (W / 2, 716), "Clipping — highlights flatten to white",
                   f_sm, RED, ca, anchor="mm")
        if phase == "squash":
            text_a(im, (W / 2, 716), "Squashing — the whole picture dims",
                   f_sm, RED, ca, anchor="mm")
        if t >= A[10]:
            text_a(im, (W / 2, 1020), "The metadata changes no pixel.",
                   f_lab, FG, a_in(A[10], 0.8), anchor="mm")
            text_a(im, (W / 2, 1058),
                   "It steers the calculation every pixel passes through.",
                   F(FR, 19), FG, a_in(A[10], 0.8), anchor="mm")
    # chips
    name_chip(im, 48, 1010, "ST 2086", "Mastering Display Colour Volume",
              GOLD, chip_env(t, word_onset(2, 2, 4), hold=3.4))
    name_chip(im, 48, 1010, "MaxCLL", "Maximum Content Light Level",
              CYAN, chip_env(t, word_onset(2, 3, 7),
                             out_at=word_onset(2, 3, 16)))
    name_chip(im, 48, 1010, "MaxFALL", "Maximum Frame-Average Light Level",
              BLUE, chip_env(t, word_onset(2, 3, 16), hold=3.4))
    return im

# ==================================================================
# PORTRAIT BEAT 3 — Scene by scene
# ==================================================================
def pbeat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 22); f_sm = F(FR, 18); f_tick = F(FR, 14)
    f_head = F(FB, 20)

    def a_in(start, dur=0.7):
        return ease((t - start) / dur)
    dynamic = t >= A[7]
    active = None
    if t >= A[9]:
        s10_len = (A[10] - A[9]) if len(A) > 10 else 8.0
        active = min(7, int((t - A[9]) / (s10_len / 8.0)))
    if t >= A[10]:
        active = 0
    if t >= A[11]:
        active = 4
    # plot
    px, py, pw, ph = 78, 245, 560, 195   # bottom = 440
    def Y(v): return (py + ph) - ph * v / 1200.0
    dr.line([px, py + ph, px + pw, py + ph], fill=EDGE, width=2)
    dr.line([px, py, px, py + ph], fill=EDGE, width=2)
    if not dynamic:
        def X(v): return px + pw * v / MASTER_PEAK
        for gv in (0, 1000, 2000, 3000, 4000):
            dr.line([X(gv), py, X(gv), py + ph], fill=(30, 30, 38), width=1)
            text_a(im, (X(gv), py + ph + 6), f"{gv:,}", f_tick, MUT,
                   anchor="mm")
        text_a(im, (48, 200), "One curve for the whole film", f_head, FG,
               a_in(A[2], 0.6))
        if t >= A[2]:
            du = clamp((t - A[2]) / max(0.1, (A[3] - A[2]) * 0.9))
            n = max(2, int(97 * ease_out(du)))
            pts = [(X(4000.0 * i / 96), Y(_static3(4000.0 * i / 96)))
                   for i in range(n)]
            if len(pts) > 1:
                dr.line(pts, fill=CYAN, width=4)
            lab = "Planned around the explosion — 4,000"
            text_a(im, (672 - tw(f_tick, lab), 206), lab, f_tick, GOLD,
                   a_in(A[2] + 0.4))
    else:
        peak = SCENES3[active][1] if active is not None else MASTER_PEAK
        def X(v): return px + pw * v / peak
        for gv in (0, 0.5, 1.0):
            xx = px + pw * gv
            dr.line([xx, py, xx, py + ph], fill=(30, 30, 38), width=1)
            text_a(im, (xx, py + ph + 6), f"{int(peak * gv):,}", f_tick,
                   MUT, anchor="mm")
        text_a(im, (48, 200), "A curve for the scene being shown", f_head,
               FG, a_in(A[7], 0.6))
        lab = f"Scene Peak — {peak:,}"
        text_a(im, (672 - tw(f_tick, lab), 206), lab, f_tick, GOLD,
               a_in(A[7], 0.6))
        pts = [(X(peak * i / 96), Y(_scene_curve(peak * i / 96, peak)))
               for i in range(97)]
        dr.line(pts, fill=GREEN, width=4)
    # metadata blocks over the grid
    if t >= A[8]:
        for i, (kind, peak) in enumerate(SCENES3):
            st = A[8] + i * ((A[9] - A[8]) / 8.0)
            if t >= st:
                ma = ease((t - st) / 0.45)
                cx = 48 + (i % 4) * 156
                cy = 500 + (i // 4) * 150
                by = cy - 34 - (1 - ease_out(ma)) * 22
                panel_box(dr, (cx + 10, by, cx + 138, by + 26),
                          fill=mix(BG, (26, 26, 34), ma),
                          edge=mix(BG, CYAN, ma), width=2)
                text_a(im, (cx + 74, by + 13), f"peak {peak:,}", f_tick,
                       mix(BG, FG, ma), anchor="mm")
    # scene grid 4x2
    for i, (kind, peak) in enumerate(SCENES3):
        cx = 48 + (i % 4) * 156
        cy = 500 + (i // 4) * 150
        sa = a_in(0.1 + i * 0.07, 0.5)
        paste_scene(im, (cx, cy, cx + 148, cy + 105), kind, alpha=sa)
        edge = GREEN if (dynamic and active == i) else EDGE
        dr.rectangle([cx, cy, cx + 148, cy + 105], outline=edge,
                     width=3 if (dynamic and active == i) else 2)
        text_a(im, (cx + 74, cy + 112), f"{peak:,}", f_tick, MUT,
               sa, anchor="mm")
    # output row
    for i, (kind, peak) in enumerate(SCENES3):
        cx = 48 + i * 78
        if dynamic:
            bright = (_scene_curve(peak, peak) / TV_PEAK) ** 0.6
        else:
            bright = (_static3(peak) / TV_PEAK) ** 0.6
        gradient_strip(im, (cx, 772, cx + 74, 812),
                       curve=lambda u: 0.04 + 0.96 * u, peak=bright)
        dr = ImageDraw.Draw(im)
    if not dynamic and A[3] <= t < A[6]:
        text_a(im, (48, 826),
               "Candlelight squeezed into the bottom of the range",
               f_sm, RED, a_in(A[3], 0.7))
    if A[4] <= t < A[5]:
        text_a(im, (W / 2, 1040), "The description is true.", f_lab, FG,
               a_in(A[4], 0.6), anchor="mm")
    if A[5] <= t < A[6]:
        text_a(im, (W / 2, 1040), "It is just true about the wrong scene.",
               f_lab, FG, a_in(A[5], 0.6), anchor="mm")
    if A[6] <= t < A[8]:
        ba = a_in(A[6], 0.7)
        text_a(im, (48, 1000), "2017", F(FB, 26), GOLD, ba)
        text_a(im, (140, 1008),
               "Samsung · Panasonic · Twentieth Century Fox", f_sm, FG, ba)
        text_a(im, (48, 1044), "HDR10+ — dynamic metadata", f_lab, CYAN, ba)
    if A[10] <= t < A[11]:
        text_a(im, (W / 2, 1040),
               "The candlelit scene is planned as a candlelit scene.",
               F(FB, 20), FG, a_in(A[10], 0.7), anchor="mm")
    if t >= A[11]:
        text_a(im, (W / 2, 1040), "The explosion is planned as an explosion.",
               F(FB, 20), FG, a_in(A[11], 0.7), anchor="mm")
    name_chip(im, 48, 1095, "ST 2094-40", "HDR10+ dynamic metadata",
              GREEN, chip_env(t, word_onset(3, 6, 21), hold=3.6))
    return im

# ==================================================================
# PORTRAIT BEAT 4 — An extra layer
# ==================================================================
def pbeat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 22); f_sm = F(FR, 18); f_tick = F(FR, 14)

    def a_in(start, dur=0.7):
        return ease((t - start) / dur)
    if t < A[2]:
        u_out = ease((t - (A[2] - 0.45)) / 0.45) if t >= A[2] - 0.45 else 0.0
        base_a = 1.0 - u_out
        panel_box(dr, (60, 170, 660, 214), fill=mix(BG, (26, 26, 34), base_a),
                  edge=mix(BG, GOLD, base_a), width=2)
        text_a(im, (84, 182),
               "Static Metadata — ST 2086 · MaxCLL · MaxFALL", f_sm,
               mix(BG, FG, base_a))
        card = (60, 230, 660, 480)
        paste_scene(im, card, "day", alpha=base_a)
        dr.rectangle(card, outline=mix(BG, FG, base_a), width=3)
        panel_box(dr, (60, 496, 660, 536), fill=mix(BG, (26, 26, 34), base_a),
                  edge=mix(BG, CYAN, base_a), width=2)
        text_a(im, (84, 507), "Dynamic metadata — per scene", f_sm,
               mix(BG, FG, base_a))
        if t >= A[1]:
            text_a(im, (W / 2, 580), "The same PQ picture — plus a layer",
                   f_sm, mix(BG, MUT, base_a), anchor="mm")
        return im
    # phase 2
    def env_icon(box, label, edge, a):
        panel_box(dr, box, fill=mix(BG, (26, 26, 34), a),
                  edge=mix(BG, edge, a), width=2)
        text_a(im, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), label,
               f_tick, mix(BG, FG, a), anchor="mm")
    text_a(im, (198, 168), "HDR10", f_lab, FG, anchor="mm")
    text_a(im, (522, 168), "HDR10+", f_lab, FG, anchor="mm")
    env_icon((48, 196, 190, 228), "static", GOLD, 1.0)
    drop = ease((t - A[2]) / 0.9) if t >= A[2] else 0.0
    env_icon((200, 196 + int(30 * drop), 342, 228 + int(30 * drop)),
             "Dynamic Layer", CYAN, 1.0 - drop)
    r_a = a_in(A[4], 0.6)
    env_icon((372, 196, 514, 228), "static", GOLD, 1.0)
    env_icon((524, 196, 666, 228), "dynamic", CYAN, r_a)
    kinds = ["candle", "room", "explosion"]
    peaks = [120, 300, 4000]
    cyc = int((t - A[2]) / 3.4) % 3
    kind, speak = kinds[cyc], peaks[cyc]
    for x0, is_plus in ((48, False), (372, True)):
        box = (x0, 250, x0 + 300, 470)
        panel_box(dr, box, fill=PANEL, edge=EDGE, width=2)
        scr = (x0 + 10, 260, x0 + 290, 460)
        paste_scene(im, scr, kind)
        dr.rectangle(scr, outline=EDGE, width=2)
        mp = (x0 + 20, 270, x0 + 140, 330)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle(
            [mp[0] - 5, mp[1] - 5, mp[2] + 5, mp[3] + 8], 6,
            fill=(10, 10, 14, 170))
        im.alpha_composite(lay)
        dr = ImageDraw.Draw(im)
        def MX(v, top): return mp[0] + (mp[2] - mp[0]) * v / top
        def MY(v): return mp[3] - (mp[3] - mp[1]) * v / 1200.0
        dr.line([mp[0], mp[3], mp[2], mp[3]], fill=MUT, width=1)
        if not is_plus:
            if t >= A[3]:
                du = clamp((t - A[3]) / 1.4)
                n = max(2, int(49 * ease_out(du)))
                pts = [(MX(4000.0 * i / 48, MASTER_PEAK),
                        MY(_static3(4000.0 * i / 48))) for i in range(n)]
                if len(pts) > 1:
                    dr.line(pts, fill=CYAN, width=3)
        else:
            if t >= A[4]:
                cut_t = A[2] + (int((t - A[2]) / 3.4)) * 3.4
                du = clamp((t - max(cut_t, A[4])) / 0.9)
                n = max(2, int(49 * ease_out(du)))
                pts = [(MX(speak * i / 48, speak),
                        MY(_scene_curve(speak * i / 48, speak)))
                       for i in range(n)]
                if len(pts) > 1:
                    dr.line(pts, fill=GREEN, width=3)
    if A[2] <= t < A[5]:
        na = a_in(A[2], 0.7)
        text_a(im, (198, 492), "Ignores the dynamic layer", f_tick, MUT,
               na, anchor="mm")
        text_a(im, (198, 514), "Static Fallback", f_tick, MUT, na,
               anchor="mm")
    if A[4] <= t < A[5]:
        text_a(im, (522, 492), "Reads the layer too", f_tick, MUT, r_a,
               anchor="mm")
        text_a(im, (522, 514), "Re-plans at every scene", f_tick, MUT,
               r_a, anchor="mm")
    if t >= A[5] and t < A[6]:
        text_a(im, (W / 2, 1040), "The same picture — two readings",
               f_lab, FG, a_in(A[5], 0.7), anchor="mm")
    if t >= A[6] and t < A[7]:
        text_a(im, (W / 2, 1020), "One description for the whole film —",
               f_lab, FG, a_in(A[6], 0.7), anchor="mm")
        text_a(im, (W / 2, 1058), "or a fresh one at every cut",
               f_lab, FG, a_in(A[6], 0.7), anchor="mm")
    if t >= A[7]:
        dim = Image.new("RGBA", (W, H), (0, 0, 0, int(150 * a_in(A[7], 0.9))))
        im.alpha_composite(dim)
        text_a(im, (W / 2, 1000), "One dynamic-metadata system remains —",
               f_lab, FG, a_in(A[7], 0.7), anchor="mm")
        text_a(im, (W / 2, 1042), "the one that came before all of this,",
               f_lab, FG, a_in(A[7] + 0.3, 0.7), anchor="mm")
        text_a(im, (W / 2, 1084), "and the one that is not open.",
               f_lab, FG, a_in(A[7] + 0.3, 0.7), anchor="mm")
    if t >= A[8]:
        text_a(im, (W / 2, 1150), "That is the next episode.", f_lab,
               GOLD, a_in(A[8], 0.8), anchor="mm")
    return im

if __name__ == "__main__":
    only = os.environ.get("ONLY_BEATS")
    beats = [int(x) for x in only.split(",")] if only else [1, 2, 3, 4]
    for b in beats:
        render(b, {1: pbeat1, 2: pbeat2, 3: pbeat3, 4: pbeat4}[b])
    print("PORTRAIT CLIPS DONE")
