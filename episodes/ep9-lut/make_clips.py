"""Animated programmatic clips for Episode 9 — What is a LUT? (1280x720).

Created Dec 3, 2026, from the owner-approved script draft of the same
day. Four beats, one animated diagram each, rendered at FULL segment
length (no looping in the build), 30 fps true unique frames, timed
from the ASR sentence anchors in timings.json:

  Beat 1 — a pixel stream enters a MATH block (matrix + curve visibly
  working per pixel, cost counter climbing), then a TABLE block whose
  grid is filled ahead of time ("computed once") and afterwards costs
  one read per pixel; the scene widens into the film DI chain (film
  strip -> scanner -> grading screen -> printer) with one .cube file
  travelling it, every machine's picture taking the same graded look
  as the file arrives.
  Beat 2 — the sRGB curve freezes into stored samples and three
  per-channel 1D table rows; a matrix's cross-channel arrows show why
  one list per channel is not enough; the rows extrude into a real
  animated 3D lattice (stages labelled 17^3 / 33^3 / 65^3) with an
  input colour glowing inside one cell; a magnified cell shows the
  TRILINEAR blend of its 8 corners happening, then the TETRAHEDRAL
  blend of 4; a flat log frame enters the cube and a graded frame
  exits into a display outline ("input: 10-bit log").
  Beat 3 — a two-column ledger, MATH vs TABLE, building in sync with
  the narration: exact smooth curve, a live gamma slider, a zero
  memory gauge | a transform chain collapsing into one cube and one
  read, a GPU sampling the cube as a 3D texture past 60 fps, a
  monitor's own controller cube, and three "no formula" feeders
  (measured data, film stock, a colourist's grade).
  Beat 4 — one .cube file travels: colourist panel -> film set
  (recorded feed stays log-flat, the monitor blooms into the show
  look) -> a grey-box game level whose mood lands at once -> a
  photographer's preset; then the limits in the same language: a
  frozen cube that will not adjust (a second cube bakes beside it),
  a table that cannot see the picture, a coarsening lattice breaking
  a gradient into bands, and a colour outside the cube stopping at
  its wall, unanswered.

PIL + numpy + stdlib only (the Mac build must run this).
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (12, 12, 16); FG = (240, 240, 235); MUT = (172, 172, 168)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.36, 2: 0.43, 3: 0.45}
_SEG_DUR_CACHE = {}

def seg_dur(idx):
    if idx in _SEG_DUR_CACHE:
        return _SEG_DUR_CACHE[idx]
    p = os.path.join(HERE, "audio-umbrella", f"beat{idx}.mp3")
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", p],
                         capture_output=True, text=True)
    d = float(json.loads(out.stdout)["format"]["duration"]) / ATEMPO \
        + TAIL_PAD.get(idx, 0.0)
    _SEG_DUR_CACHE[idx] = d
    return d

_ANCH = {}
def anchors(idx):
    """Sentence start times (fitted) for beat idx, from timings.json."""
    if idx not in _ANCH:
        tj = json.load(open(os.path.join(HERE, "timings.json")))
        _ANCH[idx] = [s["start"] for s in tj["beats"][idx - 1]["sentences"]]
    return _ANCH[idx]

def render(idx, fn):
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    fd = os.path.join(FRAMES, f"beat{idx}"); os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd):
        os.remove(os.path.join(fd, old))
    for k in range(n):
        fn(k / FPS).convert("RGB").save(os.path.join(fd, f"{k:04d}.png"))
        if k % 300 == 0:
            print(f"  beat{idx} frame {k}/{n}", flush=True)
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(fd, "%04d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out, f"({n} frames, {n / FPS:.2f}s)")

_scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))

def text_a(im, xy, text, font, fill, alpha=1.0, anchor=None):
    if alpha <= 0: return
    if alpha >= 0.999 and anchor is None:
        ImageDraw.Draw(im).text(xy, text, font=font, fill=fill); return
    bb = _scratch.textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0] + 4, bb[3] - bb[1] + 4
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-bb[0] + 2, -bb[1] + 2), text, font=font,
                             fill=fill + (255,))
    tmp.putalpha(tmp.split()[3].point(lambda v: int(v * alpha)))
    x, y = xy
    if anchor == "mm":
        x, y = x - w / 2 + 2, y - h / 2 + 2
    im.alpha_composite(tmp, (int(x) - 2, int(y) - 2))

def paste_alpha(im, layer, x, y, alpha):
    if alpha <= 0.01: return
    if alpha < 0.999:
        layer = layer.copy()
        layer.putalpha(layer.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(layer, (int(x), int(y)))

def tw(font, text):
    return _scratch.textlength(text, font=font)

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

# ------------------------------------------------------------------
# The grade used across the episode: a filmic S-curve + saturation.
# Lattice points store GRADED colours — the cube holds output values.
def grade(c):
    r, g, b = [v / 255.0 for v in c]
    def sc(x):
        s = x * x * (3 - 2 * x)
        return 0.55 * x + 0.45 * s
    r, g, b = sc(r), sc(g), sc(b)
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    r, g, b = [lum + (v - lum) * 1.28 for v in (r, g, b)]
    r += 0.05 * (1 - lum); b += 0.03 * lum  # warm highlights, cool shadows
    return tuple(int(round(255 * clamp(v))) for v in (r, g, b))

def grade_arr(a):
    """grade() over an (…,3) float array in 0..1."""
    s = a * a * (3 - 2 * a)
    a = 0.55 * a + 0.45 * s
    lum = (a @ np.array([0.2126, 0.7152, 0.0722]))[..., None]
    a = lum + (a - lum) * 1.28
    a[..., 0] += 0.05 * (1 - lum[..., 0]); a[..., 2] += 0.03 * lum[..., 0]
    return np.clip(a, 0, 1)

# A small synthetic "picture": sky gradient, sun, hills — as an array.
def make_picture(w=264, h=176, flat=False):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    sky = np.zeros((h, w, 3), np.float32)
    t = yy / h
    sky[..., 0] = 0.35 + 0.30 * (1 - t); sky[..., 1] = 0.55 + 0.18 * (1 - t)
    sky[..., 2] = 0.85 - 0.25 * t
    sun = (xx - w * 0.72) ** 2 + (yy - h * 0.30) ** 2 < (h * 0.13) ** 2
    sky[sun] = (1.0, 0.85, 0.45)
    hill = yy > h * (0.62 + 0.13 * np.sin(xx / w * 5.0))
    sky[hill] = (0.16, 0.35, 0.18)
    hill2 = yy > h * (0.78 + 0.08 * np.sin(xx / w * 3.0 + 1.7))
    sky[hill2] = (0.10, 0.24, 0.12)
    if flat:  # log-flat: compress toward mid grey, low contrast
        sky = 0.5 + (sky - 0.5) * 0.28
        sky = sky * 0.82 + 0.10
    return sky

def arr_to_img(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), "RGB")

PIC = make_picture()
PIC_FLAT = make_picture(flat=True)
PIC_GRADED = grade_arr(PIC.copy())

def pic_layer(w, h, kind):
    a = {"raw": PIC, "flat": PIC_FLAT, "graded": PIC_GRADED}[kind]
    return arr_to_img(a).resize((w, h), Image.BILINEAR).convert("RGBA")

# ------------------------------------------------------------------
# 3D lattice (oblique projection). pos = O + r*EX + g*EY + b*EZ.
EX = (190.0, 0.0); EY = (0.0, -190.0); EZ = (-110.0, -64.0)
def cube_pos(o, p):
    return (o[0] + p[0] * EX[0] + p[1] * EY[0] + p[2] * EZ[0],
            o[1] + p[0] * EX[1] + p[1] * EY[1] + p[2] * EZ[1])

CUBE_EDGES = [((0,0,0),(1,0,0)), ((0,0,0),(0,1,0)), ((0,0,0),(0,0,1)),
              ((1,0,0),(1,1,0)), ((1,0,0),(1,0,1)), ((0,1,0),(1,1,0)),
              ((0,1,0),(0,1,1)), ((0,0,1),(1,0,1)), ((0,0,1),(0,1,1)),
              ((1,1,0),(1,1,1)), ((1,0,1),(1,1,1)), ((0,1,1),(1,1,1))]

def draw_cube_wire(dr, o, edge=(120, 120, 135), width=2):
    for a, b in CUBE_EDGES:
        dr.line([cube_pos(o, a), cube_pos(o, b)], fill=edge, width=width)

def draw_lattice(dr, o, n, alpha=1.0, dot=5, cell=None, cell_col=GOLD):
    """Lattice dots coloured by their STORED (graded) values; sorted
    back-to-front for the oblique view. `cell` = (i,j,k) cell index to
    outline."""
    pts = []
    for i in range(n):
        for j in range(n):
            for k in range(n):
                p = (i / (n - 1), j / (n - 1), k / (n - 1))
                pts.append((k - j, p))
    pts.sort(key=lambda z: z[0])
    for _, p in pts:
        x, y = cube_pos(o, p)
        c = grade(tuple(int(round(v * 255)) for v in p))
        c = mix(c, BG, 1 - alpha)
        r = dot / 2
        dr.ellipse([x - r, y - r, x + r, y + r], fill=c)
    if cell is not None:
        i, j, k = cell
        d = 1.0 / (n - 1)
        lo = (i * d, j * d, k * d); hi = ((i + 1) * d, (j + 1) * d, (k + 1) * d)
        corners = [(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1])
                   for z in (lo[2], hi[2])]
        for a in corners:
            for b in corners:
                if sum(1 for u, v in zip(a, b) if u != v) == 1:
                    dr.line([cube_pos(o, a), cube_pos(o, b)], fill=cell_col, width=3)

# Pixel colours used by the streams (varied, saturated).
STREAM_COLS = [(226, 84, 60), (84, 170, 226), (110, 210, 120), (240, 200, 90),
               (190, 120, 240), (240, 130, 170), (120, 220, 210), (250, 160, 80)]

def stream_pixels(t, x0, x1, y, speed, size=26, gap=74, t0=0.0):
    """(x, colour, index) for pixels travelling x0->x1 at time t."""
    out = []
    span = x1 - x0
    period = gap / speed
    k = 0
    while True:
        lt = t - t0 - k * period
        if lt < -0.001:
            break
        u = lt * speed / span
        if u <= 1.0:
            out.append((x0 + u * span, STREAM_COLS[k % len(STREAM_COLS)], k))
        k += 1
        if k > 400: break
    return out

# ==================================================================
# BEAT 1 — Compute it once, look it up forever
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 34); f_cnt = F(FB, 30)

    # ---- Phase A: MATH block (sentences 1-2, until A[2]) ----
    # ---- Phase B: TABLE block (from A[2]); DI chain from A[6]. ----
    di = ease((t - A[6]) / 1.2) if t >= A[6] else 0.0
    main_a = 1.0 - di
    if main_a > 0.01:
        # MATH block left, TABLE block right; table slides in at A[2].
        tb_in = ease((t - A[2]) / 1.0) if t >= A[2] else 0.0
        math_x = 120 - 60 * tb_in
        # --- MATH ---
        mb = (math_x, 210, math_x + 430, 500)
        panel_box(dr, mb)
        text_a(im, (mb[0] + 24, mb[1] + 18), "MATH", f_lab, FG, main_a)
        text_a(im, (mb[0] + 24, mb[1] + 54), "per pixel, every frame", f_sm, MUT, main_a)
        # matrix grid inside
        gx, gy = mb[0] + 36, mb[1] + 108
        for r in range(3):
            for c in range(3):
                flash = 1.0 if (int(t * 9) + r * 3 + c) % 9 < 3 else 0.35
                col = mix(PANEL, CYAN, 0.25 * flash)
                dr.rounded_rectangle([gx + c * 56, gy + r * 44, gx + c * 56 + 46, gy + r * 44 + 36],
                                     6, fill=col, outline=EDGE)
        text_a(im, (gx, gy + 148), "matrix", f_sm, MUT, main_a)
        # curve inside
        cx0, cy0, cw, chh = mb[0] + 238, mb[1] + 108, 150, 128
        dr.line([cx0, cy0 + chh, cx0 + cw, cy0 + chh], fill=EDGE, width=2)
        dr.line([cx0, cy0 + chh, cx0, cy0], fill=EDGE, width=2)
        pts = [(cx0 + cw * u, cy0 + chh - chh * (u ** 2.2)) for u in
               [i / 24 for i in range(25)]]
        dr.line(pts, fill=GOLD, width=3)
        text_a(im, (cx0, gy + 148), "curve", f_sm, MUT, main_a)
        # cost counter
        n_ops = int(max(0.0, t - 0.4) * 3.2) * 27 if t < A[2] else int((A[2] - 0.4) * 3.2) * 27
        text_a(im, (mb[0] + 24, mb[3] + 16), f"operations: {n_ops:,}", f_cnt,
               RED if t < A[2] else MUT, main_a)
        # pixel stream through MATH (phase A only)
        if t < A[2]:
            for x, col, k in stream_pixels(t, 30, 1210, 580, 250):
                inside = mb[0] - 10 <= x <= mb[2] + 10
                cc = grade(col) if x > mb[2] else col
                dr.rounded_rectangle([x - 13, 580 - 13, x + 13, 580 + 13], 5,
                                     fill=cc, outline=EDGE)
        # --- TABLE ---
        if tb_in > 0.01:
            tx = int(700 + (1 - tb_in) * 260)
            tb = (tx, 210, tx + 460, 500)
            panel_box(dr, tb)
            text_a(im, (tb[0] + 24, tb[1] + 18), "TABLE", f_lab, FG, tb_in * main_a)
            text_a(im, (tb[0] + 24, tb[1] + 54), "answers written down", f_sm, MUT, tb_in * main_a)
            # grid fills during sentence 4 ("compute the transform once")
            fill_u = clamp((t - A[3]) / max(0.1, (A[4] - A[3]) * 0.95)) if t >= A[3] else 0.0
            cols, rows = 10, 5
            cw2, ch2 = 38, 30
            gx2, gy2 = tb[0] + 30, tb[1] + 104
            total = cols * rows
            lit = int(fill_u * total)
            for i in range(total):
                r, c = divmod(i, cols)
                x = gx2 + c * (cw2 + 4); y = gy2 + r * (ch2 + 4)
                if i < lit:
                    base = STREAM_COLS[i % len(STREAM_COLS)]
                    dr.rounded_rectangle([x, y, x + cw2, y + ch2], 5, fill=grade(base))
                else:
                    dr.rounded_rectangle([x, y, x + cw2, y + ch2], 5, outline=EDGE)
            if t >= A[3]:
                text_a(im, (tb[0] + 24, tb[3] + 16), "computed once", f_cnt, GREEN, main_a)
            if t >= A[4]:
                text_a(im, (tb[0] + 24, tb[3] + 58), "operations per pixel: 1 read", f_sm, GREEN, main_a)
            # pixel stream through TABLE (from sentence 5)
            if t >= A[4]:
                for x, col, k in stream_pixels(t - A[4], tx - 60, 1210, 580, 430, t0=0.0):
                    cc = grade(col) if x > tb[0] + 60 else col
                    dr.rounded_rectangle([x - 13, 580 - 13, x + 13, 580 + 13], 5,
                                         fill=cc, outline=EDGE)
                    if tb[0] + 40 <= x <= tb[2] - 40:
                        cell = int((x - (gx2)) // (cw2 + 4))
                        if 0 <= cell < cols:
                            dr.rounded_rectangle([gx2 + cell * (cw2 + 4) - 2, gy2 - 2,
                                                  gx2 + cell * (cw2 + 4) + cw2 + 2, gy2 + ch2 + 2],
                                                 6, outline=GOLD, width=2)
        # headline text (sentence 3)
        if A[2] <= t < A[6]:
            a = ease((t - A[2]) / 0.8)
            text_a(im, (W / 2, 96), "lookup table (LUT)", f_big, FG, a, anchor="mm")
            text_a(im, (W / 2, 140), "compute once  →  read per pixel", f_lab, CYAN, a, anchor="mm")
    # ---- Phase C: DI chain (sentences 7-9) ----
    if di > 0.01:
        stations = [("FILM", "flat"), ("SCANNER", "flat"), ("GRADING", "graded"),
                    ("PRINTER", "graded"), ("FILM OUT", "graded")]
        sx = [70, 310, 550, 790, 1030]
        # the file's position along the chain during sentence 8
        trav = clamp((t - A[7]) / max(0.1, (A[8] - A[7]) * 0.9)) if t >= A[7] else 0.0
        file_x = 70 + trav * (1030 - 70)
        for i, (name, _) in enumerate(stations):
            x = sx[i]
            arrived = file_x >= x - 6
            # each machine's picture takes the graded look as the file
            # arrives at it; the source film stays itself
            kind = "graded" if (i >= 1 and arrived) else "flat"
            panel_box(dr, (x - 10, 250, x + 190, 430))
            paste_alpha(im, pic_layer(170, 113, kind), x, 262, di)
            text_a(im, (x + 85, 396), name, f_lab, FG, di, anchor="mm")
            if i < 4:
                arrow(dr, (x + 192, 340), (sx[i + 1] - 16, 340), MUT, 3)
        # travelling .cube file
        fx = file_x
        dr.rounded_rectangle([fx + 8, 168, fx + 92, 224], 8, fill=(30, 30, 40),
                             outline=GOLD, width=2)
        text_a(im, (fx + 50, 196), ".cube", F(FB, 22), GOLD, di, anchor="mm")
        text_a(im, (W / 2, 96), "the digital intermediate chain", f_big, FG, di, anchor="mm")
        if t >= A[8]:
            a = ease((t - A[8]) / 0.8)
            text_a(im, (250, 540), "memory — spent once", f_lab, GREEN, a)
            text_a(im, (700, 540), "arithmetic — spent on every pixel", f_lab, RED, a)
    return im

# ==================================================================
# BEAT 2 — One dimension, then three
# ==================================================================
def srgb_curve(u):
    return u / 12.92 if u <= 0.04045 else ((u + 0.055) / 1.055) ** 2.4

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32)

    cube_stage = t >= A[4]
    # ---------- 1D phase (sentences 1-4) ----------
    if not cube_stage:
        a_out = 1.0
        # curve plot (left)
        px, py, pw, ph = 110, 190, 470, 360
        dr.line([px, py + ph, px + pw, py + ph], fill=EDGE, width=2)
        dr.line([px, py + ph, px, py], fill=EDGE, width=2)
        draw_u = clamp((t - A[0]) / max(0.1, A[1] - A[0]))
        n = max(2, int(49 * draw_u))
        pts = [(px + pw * (i / 48), py + ph - ph * srgb_curve(i / 48)) for i in range(n)]
        if len(pts) > 1: dr.line(pts, fill=GOLD, width=4)
        text_a(im, (px, py - 44), "one channel's curve", f_lab, FG, a_out)
        # samples freeze in (sentence 2)
        if t >= A[1]:
            fu = ease((t - A[1]) / 1.0)
            samp = [i / 16 for i in range(17)]
            for u in samp:
                x = px + pw * u; y = py + ph - ph * srgb_curve(u)
                dr.ellipse([x - 5, y - 5, x + 5, y + 5], fill=FG)
            # three rows (right)
            rows = [("R", (226, 84, 60)), ("G", (110, 210, 120)), ("B", (84, 150, 240))]
            ry = 216
            for ri, (name, cc) in enumerate(rows):
                y = ry + ri * 104
                text_a(im, (660, y + 8), name, f_lab, cc)
                for ci in range(17):
                    x = 706 + ci * 31
                    v = srgb_curve(ci / 16)
                    cellc = tuple(int(round(ch * (0.25 + 0.75 * v))) for ch in cc)
                    aa = fu if ci / 16 <= draw_u + 0.001 else 0.25
                    dr.rounded_rectangle([x, y, x + 26, y + 44], 4,
                                         fill=mix(PANEL, cellc, fu))
                text_a(im, (706, y + 52), "stored outputs", f_sm, MUT, fu) if ri == 0 else None
            # a channel value travels its row (sentence 3)
            if t >= A[2]:
                u = 0.62
                cyc = (t - A[2]) % 3.0
                for ri, (name, cc) in enumerate(rows):
                    y = ry + ri * 104
                    if cyc > ri * 0.9:
                        lx = px + pw * u; ly = py + ph - ph * u
                        dr.ellipse([lx - 7, ly - 7, lx + 7, ly + 7], outline=FG, width=2)
                        gx = 706 + int(u * 16) * 31
                        dr.rounded_rectangle([gx - 2, y - 2, gx + 28, y + 46], 5, outline=GOLD, width=3)
            text_a(im, (W / 2, 640), "1D LUT — one list of outputs per channel", f_lab, FG, fu, anchor="mm")
        # ---------- matrix failure (sentence 4) ----------
        if t >= A[3]:
            fu = ease((t - A[3]) / 0.7)
            mx, my = 660, 96
            panel_box(dr, (mx, my, mx + 330, my + 84))
            text_a(im, (mx + 165, my + 42), "MATRIX — channels mix", F(FB, 23), FG, fu, anchor="mm")
            for ri in range(3):
                for rj in range(3):
                    y2 = 216 + rj * 104 + 22
                    arrow(dr, (mx + 60 + ri * 40, my + 84), (770 + rj * 150, y2), mix(BG, RED, fu), 2, 7)
            xx = (706, 600)
            dr.line([xx[0] - 15, xx[1] - 15, xx[0] + 15, xx[1] + 15], fill=RED, width=6)
            dr.line([xx[0] - 15, xx[1] + 15, xx[0] + 15, xx[1] - 15], fill=RED, width=6)
            text_a(im, (xx[0] + 28, xx[1] - 13), "one list per channel is not enough", f_sm, FG, fu)
        return im

    # ---------- 3D phase (sentences 5-9) ----------
    o = (430.0, 470.0)
    # lattice density stages during sentence 7
    if t < A[6]:
        n, lab = 5, None
    elif t < A[6] + (A[7] - A[6]) * 0.33:
        n, lab = 5, "17³"
    elif t < A[6] + (A[7] - A[6]) * 0.66:
        n, lab = 8, "33³ — the working standard"
    elif t < A[7]:
        n, lab = 12, "65³"
    else:
        n, lab = 8, "33³"
    if t >= A[8]:
        lab = None
    draw_cube_wire(dr, o)
    cell = (2, 1, 2)
    pin = (0.58, 0.36, 0.71)
    if t >= A[7]:
        draw_lattice(dr, o, n, dot=6 if n <= 8 else 4)
    else:
        draw_lattice(dr, o, n, dot=7 if n <= 5 else (5 if n == 8 else 3),
                     cell=cell if (t >= A[5] and n == 5) else None)
    # axis labels
    text_a(im, cube_pos(o, (1.06, 0, 0)), "R", f_lab, (226, 84, 60))
    text_a(im, cube_pos(o, (0, 1.10, 0)), "G", f_lab, (110, 210, 120))
    text_a(im, cube_pos(o, (0, 0, 1.12)), "B", f_lab, (84, 150, 240))
    text_a(im, (86, 108), "3D LUT — a lattice of stored colours", f_big, FG)
    if lab:
        text_a(im, (86, 596), lab, f_lab, GOLD)
    # input colour point inside its cell (sentence 6)
    if t >= A[5]:
        px_, py_ = cube_pos(o, pin)
        pulse = 5 + 2 * math.sin(t * 4)
        dr.ellipse([px_ - pulse - 4, py_ - pulse - 4, px_ + pulse + 4, py_ + pulse + 4],
                   outline=FG, width=3)
        dr.ellipse([px_ - 4, py_ - 4, px_ + 4, py_ + 4], fill=FG)
        text_a(im, (px_ + 18, py_ - 34), "your colour", f_sm, FG)
    # ---------- magnified cell (sentence 8) ----------
    if A[7] <= t < A[8]:
        co = (880.0, 470.0)
        s = 1.15
        global EX, EY, EZ
        EXs, EYs, EZs = EX, EY, EZ
        EX = (190.0 * s, 0.0); EY = (0.0, -190.0 * s); EZ = (-110.0 * s, -64.0 * s)
        panel_box(dr, (700, 150, 1240, 640))
        fr = (0.55, 0.35, 0.68)
        corners = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
        tetra = t >= A[7] + (A[8] - A[7]) * 0.52
        # trilinear weights
        wts = {}
        for c in corners:
            w = ((fr[0] if c[0] else 1 - fr[0]) * (fr[1] if c[1] else 1 - fr[1])
                 * (fr[2] if c[2] else 1 - fr[2]))
            wts[c] = w
        if not tetra:
            blend = tuple(sum(wts[c] * grade(tuple(int(round(v * 255)) for v in c))[ch]
                              for c in corners) for ch in range(3))
            for c in corners:
                x, y = cube_pos(co, c)
                col = grade(tuple(int(round(v * 255)) for v in c))
                dr.ellipse([x - 10, y - 10, x + 10, y + 10], fill=col, outline=FG, width=2)
                pxx, pyy = cube_pos(co, fr)
                dr.line([(x, y), (pxx, pyy)], fill=mix(BG, GOLD, 0.35 + 0.6 * wts[c]), width=2)
            pxx, pyy = cube_pos(co, fr)
            dr.ellipse([pxx - 7, pyy - 7, pxx + 7, pyy + 7], fill=FG)
            dr.rounded_rectangle([1030, 540, 1130, 592], 8, fill=tuple(int(v) for v in blend), outline=FG, width=2)
            text_a(im, (1080, 522), "output", f_sm, MUT, anchor="mm")
            text_a(im, (880, 176), "the cell, magnified", f_lab, FG)
            text_a(im, (826, 628 - 40), "TRILINEAR — blend of the 8 corners", f_sm, GOLD, anchor="mm")
        else:
            # Kuhn tetrahedron for fr sorted descending: axes order x>=z>=y here
            order = sorted(range(3), key=lambda a: -fr[a])
            v = [(0, 0, 0)]
            cur = [0, 0, 0]
            for a in order:
                cur = list(cur); cur[a] = 1; v.append(tuple(cur))
            for c in v:
                x, y = cube_pos(co, c)
                col = grade(tuple(int(round(vv * 255)) for vv in c))
                dr.ellipse([x - 10, y - 10, x + 10, y + 10], fill=col, outline=FG, width=2)
            for i in range(4):
                for j in range(i + 1, 4):
                    dr.line([cube_pos(co, v[i]), cube_pos(co, v[j])], fill=GOLD, width=2)
            pxx, pyy = cube_pos(co, fr)
            dr.ellipse([pxx - 7, pyy - 7, pxx + 7, pyy + 7], fill=FG)
            fs_sorted = sorted(fr, reverse=True)
            tw_ = [1 - fs_sorted[0], fs_sorted[0] - fs_sorted[1],
                   fs_sorted[1] - fs_sorted[2], fs_sorted[2]]
            blend = tuple(sum(tw_[i] * grade(tuple(int(round(vv * 255)) for vv in v[i]))[ch]
                              for i in range(4)) for ch in range(3))
            dr.rounded_rectangle([1030, 540, 1130, 592], 8, fill=tuple(int(v) for v in blend), outline=FG, width=2)
            text_a(im, (1080, 522), "output", f_sm, MUT, anchor="mm")
            text_a(im, (880, 176), "the cell, magnified", f_lab, FG)
            text_a(im, (826, 628 - 40), "TETRAHEDRAL — blend of 4", f_sm, GOLD, anchor="mm")
        EX, EY, EZ = EXs, EYs, EZs
    # ---------- log in, display out (sentence 9) ----------
    if t >= A[8]:
        u = ease((t - A[8]) / 1.0)
        paste_alpha(im, pic_layer(200, 133, "flat"), 60, 250, u)
        text_a(im, (60, 396), "log image in", f_sm, MUT, u)
        arrow(dr, (268, 316), (330, 316), MUT, 3)
        arrow(dr, (700, 316), (772, 316), MUT, 3)
        paste_alpha(im, pic_layer(200, 133, "graded"), 790, 250, u)
        dr.rounded_rectangle([782, 242, 1006, 398], 8, outline=FG, width=3)
        text_a(im, (790, 396), "display buffer", f_sm, MUT, u)
        text_a(im, (86, 596), "input: 10-bit log", f_lab, CYAN, u)
    return im

def mini_lattice(dr, o, n, s, dot=5, alpha=1.0, cell=None):
    """draw_lattice at a custom scale (temporarily rescales the axes)."""
    global EX, EY, EZ
    keep = (EX, EY, EZ)
    EX = (190.0 * s, 0.0); EY = (0.0, -190.0 * s); EZ = (-110.0 * s, -64.0 * s)
    draw_cube_wire(dr, o, width=max(1, int(2 * s)))
    draw_lattice(dr, o, n, alpha=alpha, dot=dot, cell=cell)
    EX, EY, EZ = keep

# ==================================================================
# BEAT 3 — Table or math?
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 27); f_sm = F(FR, 21); f_big = F(FB, 32); f_ent = F(FR, 23)

    # headers + divider (sentence 1)
    ha = ease(t / 0.8)
    text_a(im, (80, 148), "MATH", f_big, CYAN, ha)
    text_a(im, (700, 148), "TABLE", f_big, GOLD, ha)
    dr.line([640, 150, 640, 692], fill=EDGE, width=2)
    if t < A[1]:
        text_a(im, (W / 2, 668), "why not LUT everything — or nothing?", f_lab, FG,
               ease(t / 0.8), anchor="mm")

    # ---------- MATH column ----------
    # curve panel (sentence 2 draws it; sentence 3 animates the gamma)
    px, py, pw, ph = 100, 236, 470, 168
    panel_box(dr, (70, 206, 600, 428))
    if t >= A[1]:
        gamma = 2.2
        if A[2] <= t < A[3]:
            gamma = 2.0 + 1.0 * math.sin((t - A[2]) * 1.6)
        elif t >= A[3]:
            gamma = 2.0 + 1.0 * math.sin((A[3] - A[2]) * 1.6)
        du = clamp((t - A[1]) / 1.2)
        n = max(2, int(49 * du))
        pts = [(px + pw * (i / 48), py + ph - ph * (i / 48) ** gamma) for i in range(n)]
        if len(pts) > 1: dr.line(pts, fill=CYAN, width=4)
        dr.line([px, py + ph, px + pw, py + ph], fill=EDGE, width=2)
        dr.line([px, py + ph, px, py], fill=EDGE, width=2)
        text_a(im, (70, 440), "exact — no interpolation, no banding", f_ent, FG,
               ease((t - A[1]) / 0.6))
        # slider (sentence 3)
        if t >= A[2]:
            sa = ease((t - A[2]) / 0.6)
            sy = 486
            dr.line([100, sy, 570, sy], fill=EDGE, width=4)
            ku = (gamma - 1.0) / 2.0
            kx = 100 + ku * 470
            dr.ellipse([kx - 13, sy - 13, kx + 13, sy + 13], fill=FG)
            text_a(im, (100, sy + 20), f"gamma γ = {gamma:.1f} — change one number", f_sm, MUT, sa)
            text_a(im, (70, 538), "parametric — updates live", f_ent, FG, sa)
    # memory gauge (sentence 4)
    if t >= A[3]:
        ga = ease((t - A[3]) / 0.6)
        dr.rounded_rectangle([70, 588, 600, 620], 6, outline=EDGE, width=2)
        text_a(im, (88, 593), "memory: 0", f_sm, FG, ga)
        text_a(im, (70, 632), "no memory", f_ent, FG, ga)

    # ---------- TABLE column ----------
    # speed burst (sentence 5): pixels race through a small table grid
    if A[4] <= t < A[6]:
        ga = ease((t - A[4]) / 0.6) * (1 - ease((t - A[5]) / 0.8) if t >= A[5] else 1.0)
        if ga > 0.02:
            gx, gy = 716, 216
            for r in range(3):
                for c in range(6):
                    col = grade(STREAM_COLS[(r * 6 + c) % len(STREAM_COLS)])
                    dr.rounded_rectangle([gx + c * 44, gy + r * 34, gx + c * 44 + 36, gy + r * 34 + 27],
                                         4, fill=mix(PANEL, col, ga))
            for x, col, k in stream_pixels(t - A[4], 690, 1210, 348, 620, size=20, gap=56):
                dr.rounded_rectangle([x - 10, 338, x + 10, 358], 4, fill=grade(col), outline=EDGE)
            text_a(im, (700, 372), "one read", f_lab, GREEN, ga)
    # chain collapse (sentence 6)
    if t >= A[5]:
        cu = clamp((t - A[5]) / max(0.1, (A[6] - A[5]) * 0.8))
        blocks = [("matrix", 706), ("curve", 852), ("tone map", 998)]
        for name, bx in blocks:
            shrink = ease(cu)
            cx = bx + 60 + (950 - (bx + 60)) * shrink
            wdt = 120 * (1 - shrink) + 8
            if wdt > 10:
                dr.rounded_rectangle([cx - wdt / 2, 396, cx + wdt / 2, 440],
                                     min(7, int(wdt // 2) - 1),
                                     fill=PANEL, outline=EDGE, width=2)
                if shrink < 0.5:
                    text_a(im, (cx, 418), name, f_sm, FG, 1 - shrink * 2, anchor="mm")
            if bx < 998 and shrink < 0.4:
                arrow(dr, (bx + 128, 418), (bx + 140, 418), MUT, 2, 6)
        if cu > 0.55:
            ca = ease((cu - 0.55) / 0.45)
            mini_lattice(dr, (905.0, 478.0), 4, 0.52, dot=5, alpha=ca)
            if t < A[6]:
                text_a(im, (700, 372), "the whole chain — one read", f_lab, GREEN, ca)
    # GPU + display controller (sentence 7)
    if t >= A[6]:
        ga = ease((t - A[6]) / 0.6)
        text_a(im, (700, 512 - 30), "interpolation free in hardware", f_ent, FG, ga)
        panel_box(dr, (700, 522, 1210, 600))
        dr.rounded_rectangle([724, 542, 844, 580], 6, fill=(36, 36, 46), outline=CYAN, width=2)
        text_a(im, (784, 561), "GPU", f_lab, FG, ga, anchor="mm")
        fps = min(96, 24 + int((t - A[6]) * 46))
        text_a(im, (876, 546), f"3D texture — {fps} fps", f_lab, GOLD, ga)
        # monitor with its own controller cube
        mx, my = 724, 622
        dr.rounded_rectangle([mx, my, mx + 108, my + 56], 5, outline=FG, width=2)
        mini_lattice(dr, (mx + 62.0, my + 44.0), 3, 0.13, dot=2, alpha=ga)
        dr.line([mx + 54, my + 56, mx + 54, my + 66], fill=FG, width=2)
        text_a(im, (mx + 124, my + 14), "display controller — its own LUT", f_sm, MUT, ga)
    # no-formula feeders (sentence 8)
    if t >= A[7]:
        fa = ease((t - A[7]) / 0.7)
        cube_c = (950, 452)
        # colour checker
        for r in range(3):
            for c in range(4):
                col = STREAM_COLS[(r * 4 + c) % len(STREAM_COLS)]
                dr.rectangle([706 + c * 26, 216 + r * 26, 706 + c * 26 + 22, 216 + r * 26 + 22],
                             fill=mix(BG, col, fa))
        text_a(im, (706, 300), "measured data", f_sm, FG, fa)
        # film strip
        fx = 880
        dr.rectangle([fx, 216, fx + 92, 292], fill=mix(BG, (70, 60, 50), fa), outline=EDGE)
        for i in range(4):
            dr.rectangle([fx + 8, 224 + i * 17, fx + 20, 224 + i * 17 + 10], fill=mix(BG, FG, fa))
            dr.rectangle([fx + 30, 224 + i * 17, fx + 84, 224 + i * 17 + 10],
                         fill=mix(BG, grade(STREAM_COLS[i]), fa))
        text_a(im, (fx, 300), "film stock", f_sm, FG, fa)
        # colourist wheels
        for i, cc in enumerate([(226, 120, 90), (110, 210, 120), (90, 150, 240)]):
            cx = 1042 + i * 52
            dr.ellipse([cx - 22, 232, cx + 22, 276], outline=mix(BG, cc, fa), width=5)
            dr.ellipse([cx - 4, 250, cx + 4, 258], fill=mix(BG, FG, fa))
        text_a(im, (1036, 300), "a colourist's grade", f_sm, FG, fa)
        for x0 in (758, 926, 1094):
            arrow(dr, (x0, 330), (cube_c[0], 396), mix(BG, GOLD, fa), 2, 8)
        text_a(im, (950, 340), "no formula", F(FB, 23), GOLD, fa, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — The look in a file
# ==================================================================
def _scene_layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def _file_icon(layer, cx, cy, s=1.0, alpha=1.0):
    dr = ImageDraw.Draw(layer)
    w, h = int(118 * s), int(72 * s)
    dr.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(9 * s),
                         fill=(30, 30, 40, 255), outline=GOLD + (255,), width=2)
    text_a(layer, (cx, cy), ".cube", F(FB, int(24 * s)), GOLD, alpha, anchor="mm")

def beat4(t):
    A = anchors(4)
    D = seg_dur(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32)

    def scene_alpha(start, end=None):
        a = ease((t - start) / 0.45)
        if end is not None:
            a *= 1 - ease((t - end) / 0.45)
        return clamp(a)

    # ---- S1-S2: colourist panel exports the look ----
    if t < A[2]:
        a = scene_alpha(A[0], A[2] - 0.2 if t > A[2] - 0.65 else None)
        layer = _scene_layer(); d2 = ImageDraw.Draw(layer)
        panel_box(d2, (80, 190, 540, 480))
        text_a(layer, (104, 214), "the colourist's panel", f_lab, FG, a)
        for i, cc in enumerate([(226, 120, 90), (110, 210, 120), (90, 150, 240)]):
            cx = 170 + i * 130
            d2.ellipse([cx - 46, 268, cx + 46, 360], outline=cc, width=7)
            d2.ellipse([cx - 8, 306, cx + 8, 322], fill=FG)
        for i in range(3):
            y = 392 + i * 26
            d2.line([120, y, 500, y], fill=EDGE, width=4)
            kx = 120 + (0.3 + 0.2 * i) * 380
            d2.ellipse([kx - 9, y - 9, kx + 9, y + 9], fill=FG)
        paste_alpha(im, layer, 0, 0, a)
        if t >= A[1]:
            fa = ease((t - A[1]) / 0.8)
            fx = 640 + ease((t - A[1]) / 1.6) * 160
            _file_icon(im, fx, 330, 1.15, fa)
            d2 = ImageDraw.Draw(im)
            d2.rounded_rectangle([fx + 84, 292, fx + 210, 368], 6, outline=MUT, width=2)
            d2.line([fx + 84, 292, fx + 147, 338], fill=MUT, width=2)
            d2.line([fx + 210, 292, fx + 147, 338], fill=MUT, width=2)
            text_a(im, (W / 2, 560), "the look itself — in a file you can email", f_lab, FG, fa, anchor="mm")
    # ---- S3: film emulation + show grade ----
    if A[2] <= t < A[3]:
        a = scene_alpha(A[2], A[3] - 0.2 if t > A[3] - 0.65 else None)
        for (x, lab, kind) in [(150, "film stock emulation", "graded"),
                               (760, "a show's signature grade", "graded")]:
            paste_alpha(im, pic_layer(380, 253, kind if t > A[2] + 0.7 else "flat"), x, 210, a)
            dr.rounded_rectangle([x - 4, 206, x + 384, 467], 8, outline=EDGE, width=2)
            text_a(im, (x + 190, 486), lab, f_lab, FG, a, anchor="mm")
            _file_icon(im, x + 190, 150, 0.8, a)
    # ---- S4: on set ----
    if A[3] <= t < A[4]:
        a = scene_alpha(A[3], A[4] - 0.2 if t > A[4] - 0.65 else None)
        layer = _scene_layer(); d2 = ImageDraw.Draw(layer)
        d2.rounded_rectangle([90, 300, 220, 390], 10, fill=PANEL, outline=EDGE, width=2)
        d2.polygon([(220, 318), (268, 336), (220, 354)], fill=EDGE)
        text_a(layer, (90, 262), "camera — shoots log", f_sm, MUT, a)
        paste_alpha(im, layer, 0, 0, a)
        paste_alpha(im, pic_layer(300, 200, "flat"), 320, 226, a)
        text_a(im, (320, 444), "recorded: the negative stays flexible", f_sm, MUT, a)
        dr.rounded_rectangle([742, 196, 1150, 468], 10, outline=FG, width=3)
        paste_alpha(im, pic_layer(392, 261, "graded"), 750, 204, a)
        text_a(im, (750, 486), "monitor — the show LUT applied", f_lab, FG, a)
        _file_icon(im, 690, 330, 0.85, a)
    # ---- S5: game level ----
    if A[4] <= t < A[5]:
        a = scene_alpha(A[4], A[5] - 0.2 if t > A[5] - 0.65 else None)
        boxes = [(150, 330, 240, 130), (330, 280, 200, 180), (500, 350, 280, 110),
                 (760, 300, 190, 160), (930, 340, 210, 120), (420, 210, 150, 90),
                 (640, 230, 170, 80)]
        hues = [(200, 90, 60), (80, 140, 200), (220, 180, 90), (110, 190, 130),
                (170, 110, 210), (230, 130, 90), (100, 200, 190)]
        drop = ease((t - (A[4] + 0.8)) / 0.9) if t > A[4] + 0.8 else 0.0
        for (x, y, w2, h2), hc in zip(boxes, hues):
            grey = (118, 118, 122)
            col = mix(grey, grade(hc), drop)
            top = tuple(min(255, int(v * 1.30)) for v in col)
            side = tuple(int(v * 0.62) for v in col)
            dr.polygon([(x, y), (x + 18, y - 18), (x + w2 + 18, y - 18), (x + w2, y)],
                       fill=mix(BG, top, a))
            dr.polygon([(x + w2, y), (x + w2 + 18, y - 18), (x + w2 + 18, y + h2 - 18),
                        (x + w2, y + h2)], fill=mix(BG, side, a))
            dr.rectangle([x, y, x + w2, y + h2], fill=mix(BG, col, a),
                         outline=mix(BG, EDGE, a), width=2)
        fy = 90 + drop * 130
        _file_icon(im, 640, fy, 1.0, a)
        text_a(im, (W / 2, 540), "one texture — the mood of a whole level", f_lab, FG, a * drop, anchor="mm")
    # ---- S6: preset ----
    if A[5] <= t < A[6]:
        a = scene_alpha(A[5], A[6] - 0.2 if t > A[6] - 0.65 else None)
        u = ease((t - A[5] - 0.5) / 1.2) if t > A[5] + 0.5 else 0.0
        paste_alpha(im, pic_layer(460, 307, "raw"), 410, 190, a)
        paste_alpha(im, pic_layer(460, 307, "graded"), 410, 190, a * u)
        dr.rounded_rectangle([406, 186, 874, 501], 8, outline=EDGE, width=2)
        _file_icon(im, 640, 130, 0.85, a)
        text_a(im, (W / 2, 540), "photographers call it a preset", f_lab, FG, a, anchor="mm")
    # ---- limits: the cube centre stage (S7..S12) ----
    if t >= A[6]:
        o = (545.0, 470.0)
        # S7 is the pivot sentence; the cube fades in across it
        ca = ease((t - A[6]) / 1.0)
        if t < A[9]:
            draw_cube_wire(dr, o, edge=mix(BG, (120, 120, 135), ca))
            draw_lattice(dr, o, 5, alpha=ca, dot=6)
        # S8: frozen — slider jiggles back; a second cube bakes in
        if A[7] <= t < A[8]:
            sa = ease((t - A[7]) / 0.6)
            sy = 640
            dr.line([380, sy, 720, sy], fill=EDGE, width=4)
            jig = math.sin((t - A[7]) * 10) * 14 * max(0.0, 1 - (t - A[7]) / 2.2)
            kx = 470 + jig
            dr.ellipse([kx - 13, sy - 13, kx + 13, sy + 13], fill=FG)
            text_a(im, (380, sy + 24), "adjust it? it stays frozen", f_sm, FG, sa)
            bu = clamp((t - A[7] - 1.2) / 2.0)
            if bu > 0:
                mini_lattice(dr, (985.0, 452.0), 5, 0.6, dot=5, alpha=bu * ca)
                text_a(im, (985, 560), "change the grade — bake a new one", f_sm, GOLD, bu, anchor="mm")
            text_a(im, (150, 120), "a snapshot, not the transform", f_lab, FG, sa)
        # S9: it cannot see the picture
        if A[8] <= t < A[9]:
            sa = ease((t - A[8]) / 0.6)
            text_a(im, (150, 120), "it cannot look at the picture", f_lab, FG, sa)
            paste_alpha(im, pic_layer(300, 200, "graded"), 830, 220, sa)
            for i, (pxx, pyy) in enumerate([(880, 270), (1010, 330), (920, 390)]):
                col = STREAM_COLS[i + 1]
                dr.ellipse([pxx - 9, pyy - 9, pxx + 9, pyy + 9], fill=col, outline=FG, width=2)
                arrow(dr, (pxx - 14, pyy), (660, 330 + i * 30), CYAN, 2, 7)
                dr.rounded_rectangle([560, 316 + i * 30, 596, 352 + i * 30], 5, fill=grade(col))
            text_a(im, (980, 444), "same colour in — same colour out", f_sm, MUT, sa, anchor="mm")
        # S10: banding
        if A[9] <= t < A[10]:
            sa = ease((t - A[9]) / 0.5)
            gx0, gx1, gy, gh = 130, 1150, 300, 110
            stage = (t - A[9]) / max(0.1, A[10] - A[9])
            bands = 48 if stage < 0.35 else (14 if stage < 0.7 else 6)
            arr = np.zeros((gh, gx1 - gx0, 3), np.float32)
            xs = np.linspace(0, 1, gx1 - gx0)
            q = np.floor(xs * bands) / max(1, bands - 1)
            arr[..., 0] = q * 0.9 + 0.05; arr[..., 1] = q * 0.75 + 0.08; arr[..., 2] = 1 - q * 0.55
            paste_alpha(im, arr_to_img(arr).convert("RGBA"), gx0, gy, sa)
            dr.rounded_rectangle([gx0 - 3, gy - 3, gx1 + 3, gy + gh + 3], 6, outline=EDGE, width=2)
            text_a(im, (130, 230), "make the lattice coarse…", f_lab, FG, sa)
            text_a(im, (130, 444), "…and the gaps show up as banding", f_lab, RED, sa)
        # S11: outside the cube
        if A[10] <= t < A[11]:
            sa = ease((t - A[10]) / 0.5)
            draw_cube_wire(dr, o, edge=mix(BG, (120, 120, 135), ca))
            draw_lattice(dr, o, 5, alpha=ca, dot=6)
            fly = clamp((t - A[10]) / 1.6)
            px_ = 90 + ease(fly) * 300
            py_ = 300 + math.sin(fly * 5) * 8
            if fly >= 1.0:
                px_ = 390 + math.sin(t * 6) * 3  # stopped at the wall, pulsing
            dr.ellipse([px_ - 11, py_ - 11, px_ + 11, py_ + 11], fill=(240, 60, 200), outline=FG, width=2)
            text_a(im, (90, 200), "a colour outside the cube's range", f_lab, FG, sa)
            text_a(im, (90, 560), "no answer waiting", f_lab, RED, sa)
        # S12: engineering and art
        if t >= A[11]:
            sa = ease((t - A[11]) / 0.8)
            _file_icon(im, 640, 320, 1.5, sa)
            text_a(im, (250, 320), "engineering", f_big, CYAN, sa, anchor="mm")
            text_a(im, (1030, 320), "art", f_big, GOLD, sa, anchor="mm")
            text_a(im, (W / 2, 470), "in the same small file", f_lab, FG, sa, anchor="mm")
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
