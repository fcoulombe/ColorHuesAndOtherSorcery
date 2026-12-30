"""Shared clip-render helpers (cloned from the Reflection episode's
make_clips.py pattern, Dec 20, 2026): full-segment-length animated
clips at 30 fps, timed from the ASR sentence anchors in timings.json.
PIL + numpy + stdlib only."""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (12, 12, 16); FG = (240, 240, 235); MUT = (172, 172, 168)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255); VIOLET = (178, 132, 255)
ORANGE = (255, 150, 60)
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
TAIL_PAD = {1: 0.5, 2: 0.5, 3: 0.5}
_SEG = {}
def seg_dur(idx):
    if idx not in _SEG:
        p = os.path.join(HERE, "audio-umbrella", f"beat{idx}.mp3")
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                              "format=duration", "-of", "json", p],
                             capture_output=True, text=True)
        _SEG[idx] = float(json.loads(out.stdout)["format"]["duration"]) / ATEMPO + TAIL_PAD.get(idx, 0.0)
    return _SEG[idx]
_ANCH = {}
def anchors(idx):
    if idx not in _ANCH:
        tj = json.load(open(os.path.join(HERE, "timings.json")))
        _ANCH[idx] = [s["start"] for s in tj["beats"][idx - 1]["sentences"]]
    return _ANCH[idx]
def frac(idx, t, s0, s1=None):
    """Progress 0..1 of time t between sentence anchors s0..s1 (1-based
    sentence numbers; s1 defaults to the next sentence / beat end)."""
    a = anchors(idx)
    start = a[s0 - 1]
    if s1 is not None:
        end = a[s1 - 1]
    elif s0 < len(a):
        end = a[s0]
    else:
        end = seg_dur(idx)
    return clamp((t - start) / max(0.01, end - start))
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
                    "-threads", "2",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out, f"({n} frames, {n / FPS:.2f}s)")
_scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
def tw(font, text): return _scratch.textlength(text, font=font)
def text_a(im, xy, text, font, fill, alpha=1.0, anchor=None):
    if alpha <= 0: return
    if alpha >= 0.999 and anchor is None:
        ImageDraw.Draw(im).text(xy, text, font=font, fill=fill); return
    bb = _scratch.textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0] + 4, bb[3] - bb[1] + 4
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-bb[0] + 2, -bb[1] + 2), text, font=font, fill=fill + (255,))
    tmp.putalpha(tmp.split()[3].point(lambda v: int(v * alpha)))
    x, y = xy
    if anchor == "mm": x, y = x - w / 2 + 2, y - h / 2 + 2
    elif anchor == "rm": x, y = x - w + 2, y - h / 2 + 2
    elif anchor == "lm": x, y = x + 2, y - h / 2 + 2
    im.alpha_composite(tmp, (int(x) - 2, int(y) - 2))
def band(im, y, s, alpha, size=27):
    sz = size
    while sz > 17 and tw(F(FB, sz), s) > 1170: sz -= 1
    text_a(im, (W / 2, y), s, F(FB, sz), FG, alpha, anchor="mm")
def chip(im, x, y, s, alpha, fill=GOLD, size=24):
    if alpha <= 0: return
    f = F(FB, size); w = tw(f, s)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    dr.rounded_rectangle([x, y, x + w + 36, y + 46], 12, fill=(14, 14, 20, int(200 * alpha)), outline=EDGE + (int(255 * alpha),), width=2)
    ov.putalpha(ov.split()[3].point(lambda v: int(v * 1.0)))
    im.alpha_composite(ov)
    text_a(im, (x + 18, y + 23), s, f, fill, alpha, anchor="lm")
def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)
def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da), p1[1] + head * math.sin(ang + da))], fill=fill, width=width)
def gradient_bg(top, bottom):
    arr = np.zeros((H, W, 4), dtype=np.uint8)
    for i in range(4):
        arr[:, :, i] = np.linspace(top[i], bottom[i], H, dtype=np.float32).astype(np.uint8)[:, None]
    return Image.fromarray(arr, "RGBA")
def spec_color(u):
    """u 0..1 violet->red spectrum colour."""
    stops = [(0.0, (148, 0, 211)), (0.2, (75, 0, 255)), (0.35, (0, 120, 255)),
             (0.5, (0, 200, 120)), (0.65, (255, 235, 0)), (0.82, (255, 127, 0)), (1.0, (255, 0, 0))]
    for (u0, c0), (u1, c1) in zip(stops, stops[1:]):
        if u <= u1:
            return mix(c0, c1, (u - u0) / max(1e-6, u1 - u0))
    return stops[-1][1]


# ------------------------------------------------------------------
# What is Absorption? (Ep41) — TRIM + REWORK Dec 26, 2026.
# Narration trimmed 803 -> 530 words (plan:
# files/doc-review/absorption-trim-plan-2026-12-26.md); visuals
# rebuilt as cinematic sequences on generated photographic plates
# and volumetric light: a beam losing its colors inside matter,
# a 3D energy-step atom, the spectrum fingerprint with its lines
# carving in, the photographic leaf and lemon running the keeping
# logic, Beer-Lambert cells with the beam halving per centimeter,
# starlight dimming through the air.
# ------------------------------------------------------------------
from PIL import ImageFilter
import random
random.seed(9)

_PL = {}
def plate(name):
    if name not in _PL:
        _PL[name] = Image.open(os.path.join(
            HERE, "plates", name + ".webp")).convert("RGB").resize(
            (W, H), Image.LANCZOS)
    return _PL[name]

def plate_f(name):
    return np.asarray(plate(name), dtype=np.float32) / 255.0

def push(im, u, z1=1.06, cx=0.5, cy=0.46):
    if u <= 0:
        return im
    z = 1 + (z1 - 1) * ease(u)
    w2, h2 = int(W / z), int(H / z)
    x0 = int(min(max(cx * W - w2 / 2, 0), W - w2))
    y0 = int(min(max(cy * H - h2 / 2, 0), H - h2))
    return im.crop((x0, y0, x0 + w2, y0 + h2)).resize((W, H), Image.LANCZOS)

def to_im(arr):
    return Image.fromarray(
        (np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")

def win(u, a, b):
    return ease(clamp((u - a) / 0.07)) * (1 - ease(clamp((u - b) / 0.07)))

def xfade(a, b, u):
    return Image.blend(a.convert("RGB"), b.convert("RGB"), ease(u)).convert("RGBA")

# ---------------- spectrum tools ----------------
def spec_rgb(wl):
    """Wavelength (nm) -> (r, g, b) in 0..1 (standard approximation)."""
    if wl < 440:
        r, g, b = (440 - wl) / 60.0, 0.0, 1.0
    elif wl < 490:
        r, g, b = 0.0, (wl - 440) / 50.0, 1.0
    elif wl < 510:
        r, g, b = 0.0, 1.0, (510 - wl) / 20.0
    elif wl < 580:
        r, g, b = (wl - 510) / 70.0, 1.0, 0.0
    elif wl < 645:
        r, g, b = 1.0, (645 - wl) / 65.0, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    if wl < 420:
        f = 0.35 + 0.65 * (wl - 380) / 40.0
    elif wl > 660:
        f = 0.35 + 0.65 * (700 - wl) / 40.0
    else:
        f = 1.0
    return (r * f, g * f, b * f)

def _g(wl, c, w):
    return math.exp(-((wl - c) / w) ** 2)

def keep_chlorophyll(wl):
    return clamp(1 - 0.93 * _g(wl, 445, 42) - 0.90 * _g(wl, 662, 34)
                 - 0.10 * _g(wl, 550, 120))

def keep_lemon(wl):
    return clamp(1 - 0.97 * _g(wl, 452, 58))

def keep_substance(wl):
    return clamp(1 - 0.95 * _g(wl, 472, 10) - 0.90 * _g(wl, 545, 7)
                 - 0.92 * _g(wl, 668, 16) - 0.50 * _g(wl, 505, 6))

def keep_other(wl):
    return clamp(1 - 0.92 * _g(wl, 430, 14) - 0.88 * _g(wl, 585, 20)
                 - 0.60 * _g(wl, 520, 9))

def keep_full(wl):
    return 1.0

def mix_keep(k1, k2, u):
    return lambda wl: k1(wl) * (1 - u) + k2(wl) * u

def ribbon(x, y, w, h, keep, alpha=1.0, gain=1.0, reveal=1.0):
    """A luminous spectrum ribbon as a full-frame RGBA overlay:
    per-wavelength columns scaled by keep(wl), with a soft
    vertical light profile and a glow pass. Alpha follows the
    light itself, so absorbed bands go truly dark."""
    cols = 400
    arr = np.zeros((1, cols, 3), np.float32)
    for i in range(cols):
        wl = 380 + 320 * i / (cols - 1)
        arr[0, i] = np.array(spec_rgb(wl)) * keep(wl) * gain
    im = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8),
                         "RGB").resize((w, h), Image.BILINEAR)
    a2 = np.asarray(im, dtype=np.float32) / 255.0
    prof = (0.45 + 0.55 * np.sin(np.linspace(0, np.pi, h)))[:, None, None]
    a2 = np.clip(a2 * prof * 1.05, 0, 1)
    if reveal < 1.0:
        a2[:, int(w * reveal):] = 0
    lum = a2.max(axis=2)
    rgba = np.dstack([a2, np.clip(lum * 1.5, 0, 1) * alpha])
    im = Image.fromarray((rgba * 255).astype(np.uint8), "RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow = im.filter(ImageFilter.GaussianBlur(6))
    ov.alpha_composite(glow, (x, y))
    ov.alpha_composite(im, (x, y))
    return ov

def beam(ov, p0, p1, width, color, alpha):
    """A soft volumetric light shaft on an overlay."""
    dr = ImageDraw.Draw(ov)
    for wf, af in ((1.0, 0.16), (0.55, 0.30), (0.26, 0.55)):
        dr.line([p0, p1], fill=color + (int(255 * alpha * af),),
                width=max(2, int(width * wf)))

def stage_arr(top=(13, 16, 24), bot=(5, 6, 9)):
    arr = np.zeros((H, W, 3), np.float32)
    g = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    for i in range(3):
        arr[:, :, i] = top[i] / 255 * (1 - g) + bot[i] / 255 * g
    xs, ys = np.meshgrid(np.arange(W), np.arange(H))
    d2 = ((xs - 200) / 640) ** 2 + ((ys - 120) / 430) ** 2
    arr += np.exp(-d2)[..., None] * np.array([0.13, 0.09, 0.03], np.float32)
    return arr

# ---------------- Beat 1 — The Light That Stays ----------------
def _slab_scene(t, idx):
    arr = stage_arr()
    im = to_im(arr)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    # the glass block
    bx0, by0, bx1, by1 = 720, 205, 1085, 515
    dr.rounded_rectangle([bx0, by0, bx1, by1], 18,
                         fill=(64, 84, 110, 66), outline=(150, 180, 215, 160),
                         width=2)
    dr.line([(bx0 + 26, by0 + 14), (bx0 + 26, by1 - 14)],
            fill=(190, 215, 245, 90), width=5)
    im.alpha_composite(ov)
    # heat building inside the block (sentence 3)
    heat = ease(frac(idx, t, 3, 4))
    if heat > 0:
        hov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        hd = ImageDraw.Draw(hov)
        hd.ellipse([bx0 + 40, by0 + 60, bx1 - 40, by1 - 60],
                   fill=(255, 110, 30, int(120 * heat)))
        im.alpha_composite(hov.filter(ImageFilter.GaussianBlur(38)))
    # the beam: white in, amber and weaker inside, faint out
    a_in = ease(frac(idx, t, 1, 2))
    shift = ease(frac(idx, t, 2, 3))
    bov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    yb = 338
    beam(bov, (30, yb), (bx0, yb), 44, (255, 250, 238), 0.95 * a_in)
    incol = mix((255, 250, 238), (255, 176, 84),
                shift)
    beam(bov, (bx0, yb), (bx1, yb), 44, incol, (0.95 - 0.35 * shift) * a_in)
    beam(bov, (bx1, yb), (1252, yb), 44, incol, (0.55 - 0.25 * shift) * a_in)
    # photon packets travelling the beam
    pd = ImageDraw.Draw(bov)
    for k in range(7):
        s = (t * 0.14 + k / 7.0) % 1.0
        x = 40 + s * 1200
        inten = 1.0
        if bx0 < x < bx1:
            inten = 1.0 - 0.45 * shift
        elif x >= bx1:
            inten = 0.55 - 0.25 * shift
        r = 4.5
        pd.ellipse([x - r, yb - r, x + r, yb + r],
                   fill=(255, 246, 220, int(230 * inten * a_in)))
    im.alpha_composite(bov)
    if frac(idx, t, 3, 4) > 0:
        chip(im, 60, 628, "Kept as Heat",
             win(frac(idx, t, 3, 4), 0.30, 0.97)
             * (1 - ease(clamp(frac(idx, t, 4, 5) / 0.1))), fill=ORANGE)
    return im

def _atom_scene(t, idx):
    cx, cy = 640, 322
    arr = stage_arr((11, 13, 20), (4, 5, 8))
    xs, ys = np.meshgrid(np.arange(W, dtype=np.float32),
                         np.arange(H, dtype=np.float32))
    d = np.sqrt((xs - cx) ** 2 + (ys - cy) ** 2)
    arr += (np.exp(-(d / 52) ** 2) * 0.50)[..., None] * np.array(
        [1.0, 0.52, 0.20], np.float32)
    arr += (np.exp(-(d / 20) ** 2) * 0.85)[..., None] * np.array(
        [1.0, 0.72, 0.42], np.float32)
    im = to_im(arr)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    dr.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(255, 205, 130, 255))
    # two orbital rings in 3D tilt, slowly turning
    rot = t * 0.11
    rings = [(150, 54, (120, 170, 235)), (238, 88, (110, 140, 210))]
    jump = ease(frac(idx, t, 6, 7))
    for ri, (rx, ry, col) in enumerate(rings):
        pts = []
        for i in range(73):
            th = i / 72.0 * 2 * math.pi
            x = rx * math.cos(th)
            y = ry * math.sin(th)
            xr = x * math.cos(-0.32) - y * math.sin(-0.32)
            yr = x * math.sin(-0.32) + y * math.cos(-0.32)
            pts.append((cx + xr, cy + yr))
        glow = 1.0
        if ri == 1:
            glow = 0.55 + 0.45 * jump
        dr.line(pts, fill=col + (int(200 * glow),), width=3)
    # electrons riding the rings
    def epos(ri, th):
        rx, ry = rings[ri][0], rings[ri][1]
        x = rx * math.cos(th)
        y = ry * math.sin(th)
        xr = x * math.cos(-0.32) - y * math.sin(-0.32)
        yr = x * math.sin(-0.32) + y * math.cos(-0.32)
        return (cx + xr, cy + yr)
    th1 = rot * 1.7 + 0.8
    ex, ey = epos(0, th1)
    dr.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=(170, 220, 255, 255))
    if jump <= 0:
        th2 = rot + 2.6
        ex, ey = epos(1, th2)
        dr.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=(150, 190, 240, 200))
    else:
        # the electron spirals out to the higher ring on the match
        thm = rot * 1.7 + 0.8
        rr = 150 + (238 - 150) * jump
        ry2 = 54 + (88 - 54) * jump
        x = rr * math.cos(thm)
        y = ry2 * math.sin(thm)
        xr = x * math.cos(-0.32) - y * math.sin(-0.32)
        yr = x * math.sin(-0.32) + y * math.cos(-0.32)
        ex, ey = cx + xr, cy + yr
        dr.ellipse([ex - 8, ey - 8, ex + 8, ey + 8], fill=(190, 230, 255, 255))
    im.alpha_composite(ov)
    # photons: a wavepacket runs in from the left
    pov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pov)
    def photon(x_head, col, alpha):
        pts = []
        for i in range(29):
            x = x_head - 96 + i * 3.4
            y = cy - 96 + 11 * math.sin((x - t * 260) * 0.085)
            pts.append((x, y))
        pd.line(pts, fill=col + (int(235 * alpha),), width=5)
        pd.ellipse([x_head - 6, cy - 102, x_head + 6, cy - 90],
                   fill=(255, 255, 255, int(240 * alpha)))
    if frac(idx, t, 5, 6) > 0 and jump <= 0:
        u = frac(idx, t, 5, 6)
        xh = 60 + ease_out(u) * 400
        photon(xh, (140, 230, 150), 1.0)     # the matching color
    if jump > 0 and frac(idx, t, 6, 7) < 1:
        fl = 1 - frac(idx, t, 6, 7)
        for r, a in ((90, 60), (54, 110)):
            pd.ellipse([cx - r, cy - r, cx + r, cy + r],
                       outline=(255, 220, 160, int(a * fl)), width=4)
    if frac(idx, t, 7, 8) > 0:
        u = frac(idx, t, 7, 8)
        xh = 40 + u * 1240
        photon(xh, (255, 110, 90), 1.0)      # the wrong color: passes
    im.alpha_composite(pov)
    return im

def _spectrum_scene(t, idx):
    im = to_im(stage_arr((10, 12, 19), (4, 5, 8)))
    u9 = frac(idx, t, 9, 10)
    u10 = frac(idx, t, 10, 11)
    carve = ease(u9)
    lineup = win(u9, 0.52, 0.98) * (1 - ease(clamp(u10 / 0.45)))
    if lineup > 0.01:
        # three candidate fingerprints; the third matches
        im.alpha_composite(ribbon(90, 128, 1100, 92, keep_substance,
                                  alpha=0.95))
        ys = 300
        for i, k in enumerate((keep_other, keep_full, keep_substance)):
            x = 90 + i * 380
            im.alpha_composite(ribbon(x, ys, 340, 64, k,
                                      alpha=0.95 * lineup))
        if u9 > 0.62:
            dr = ImageDraw.Draw(im, "RGBA")
            dr.rounded_rectangle([850, ys - 10, 1190 + 10, ys + 74], 12,
                                 outline=(255, 214, 90, int(255 * lineup)),
                                 width=4)
        chip(im, 60, 628, "Name the Substance",
             win(u9, 0.60, 0.98) * (1 - ease(clamp(u10 / 0.3))), fill=GOLD)
        return im
    keep = mix_keep(keep_full, keep_substance, carve)
    gain = 1.0 + 0.18 * ease(u10)
    im.alpha_composite(ribbon(90, 268, 1100, 150, keep, gain=gain))
    if frac(idx, t, 8, 9) > 0:
        chip(im, 60, 628, "Its Absorption Spectrum",
             win(frac(idx, t, 8, 9), 0.25, 0.97)
             * (1 - ease(clamp(u9 / 0.2))), fill=CYAN)
    if frac(idx, t, 11) > 0:
        band(im, 664, "You See the Ones It Refused",
             win(frac(idx, t, 11), 0.10, 1.05), size=27)
    return im

def beat1(t):
    idx = 1
    a = anchors(idx)
    if t < a[3]:
        return _slab_scene(t, idx)
    if t < a[4]:
        car = push(plate("carroof").convert("RGBA"),
                   clamp((t - a[3]) / 6.0), z1=1.05, cx=0.45, cy=0.42)
        # heat shimmer over the roof
        arr = np.asarray(car.convert("RGB"), dtype=np.float32)
        amp = 2.2 * ease(frac(idx, t, 4, 5))
        if amp > 0.1:
            for yy in range(120, 560, 3):
                off = int(round(amp * math.sin(yy * 0.11 + t * 2.6)))
                if off:
                    arr[yy:yy + 3] = np.roll(arr[yy:yy + 3], off, axis=1)
            car = to_im(arr / 255.0)
        u = clamp((t - a[3]) / 0.9)
        return xfade(_slab_scene(t, idx), car, u) if u < 1 else car
    if t < a[7]:
        atom = _atom_scene(t, idx)
        u = clamp((t - a[4]) / 1.1)
        if u < 1:
            car = plate("carroof").convert("RGBA")
            return xfade(car, atom, u)
        return atom
    spec = _spectrum_scene(t, idx)
    u = clamp((t - a[7]) / 1.0)
    return xfade(_atom_scene(t, idx), spec, u) if u < 1 else spec

# ---------------- Beat 2 — Why Things Have Color ----------------
def _leaf_scene(t, idx):
    im = push(plate("leaf").convert("RGBA"), clamp(t / 20.0),
              z1=1.05, cx=0.52, cy=0.45)
    u2 = frac(idx, t, 2, 3)
    # a wash of full-spectrum light sweeps the leaf, then settles
    if 0 < u2 < 0.4:
        sw = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sw)
        x = -300 + (u2 / 0.4) * 1500
        for i in range(28):
            col = spec_color(i / 27.0)
            sd.line([(x + i * 7, -40), (x + i * 7 - 260, 660)],
                    fill=col + (26,), width=7)
        im.alpha_composite(sw.filter(ImageFilter.GaussianBlur(6)))
    # shafts: blue and red sink in, green escapes toward the viewer
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sink = ease(clamp((u2 - 0.30) / 0.45))
    esc = ease(clamp((u2 - 0.55) / 0.45))
    esc = max(esc, ease(frac(idx, t, 3, 4)))
    if sink > 0:
        sd.polygon([(300, 30), (430, 30), (560, 330), (470, 330)],
                   fill=(70, 110, 255, int(84 * sink)))
        sd.polygon([(760, 30), (890, 30), (830, 330), (740, 330)],
                   fill=(255, 80, 60, int(84 * sink)))
    if esc > 0:
        sd.polygon([(600, 330), (760, 330), (1010, 690), (880, 690)],
                   fill=(90, 255, 130, int(88 * esc)))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    keep = mix_keep(keep_full, keep_chlorophyll,
                    ease(clamp((u2 - 0.25) / 0.5)))
    im.alpha_composite(ribbon(140, 552, 1000, 54, keep, alpha=0.96))
    if frac(idx, t, 2, 3) > 0:
        chip(im, 60, 628, "Chlorophyll",
             win(u2, 0.05, 0.45) * (1 - ease(clamp(frac(idx, t, 3, 4) / 0.1))),
             fill=GREEN)
    if frac(idx, t, 5, 6) > 0:
        band(im, 668, "Green Is What It Keeps Least",
             win(frac(idx, t, 5, 6), 0.10, 0.97), size=26)
    return im

def _lemon_scene(t, idx):
    im = push(plate("lemon").convert("RGBA"), clamp(frac(idx, t, 6, 7)),
              z1=1.04, cx=0.47, cy=0.44)
    u = frac(idx, t, 6, 7)
    # white light falls on the fruit from upper left
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    fall = ease(clamp(u / 0.25))
    if fall > 0:
        sd.polygon([(90, 20), (330, 20), (560, 300), (330, 300)],
                   fill=(255, 250, 235, int(46 * fall)))
    esc = ease(clamp((u - 0.55) / 0.30))
    if esc > 0:
        sd.polygon([(700, 330), (830, 330), (1120, 640), (1010, 640)],
                   fill=(255, 214, 60, int(60 * esc)))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(15)))
    keep = mix_keep(keep_full, keep_lemon, ease(clamp((u - 0.30) / 0.30)))
    im.alpha_composite(ribbon(420, 596, 730, 50, keep, alpha=0.96))
    if u > 0:
        chip(im, 60, 640, "Red + Green = Yellow",
             win(u, 0.70, 0.99), fill=GOLD)
    return im

def beat2(t):
    idx = 2
    a = anchors(idx)
    if t < a[5]:
        return _leaf_scene(t, idx)
    if t < a[6]:
        lem = _lemon_scene(t, idx)
        u = clamp((t - a[5]) / 1.1)
        return xfade(_leaf_scene(t, idx), lem, u) if u < 1 else lem
    if t < a[7]:
        sg = plate("sunglasses").convert("RGBA")
        u = clamp((t - a[6]) / 0.9)
        lem = _lemon_scene(t, idx)
        if u < 1:
            return xfade(lem, sg, u)
        dim = 1 - 0.22 * math.sin(math.pi * clamp(frac(idx, t, 7, 8)))
        arr = np.clip(plate_f("sunglasses") * dim, 0, 1)
        return to_im(arr)
    # closer: leaf and lemon side by side, each with its list
    half_l = plate("leaf").crop((320, 0, 960, 720)).resize((640, 720),
                                                           Image.LANCZOS)
    half_r = plate("lemon").crop((300, 0, 940, 720)).resize((640, 720),
                                                            Image.LANCZOS)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    im.alpha_composite(half_l.convert("RGBA"), (0, 0))
    im.alpha_composite(half_r.convert("RGBA"), (640, 0))
    arr = np.asarray(im.convert("RGB"), dtype=np.float32) / 255.0
    arr *= 0.82
    im = to_im(arr)
    im.alpha_composite(ribbon(40, 548, 560, 48, keep_chlorophyll, alpha=0.95))
    im.alpha_composite(ribbon(680, 548, 560, 48, keep_lemon, alpha=0.95))
    if frac(idx, t, 8) > 0:
        band(im, 664, "The Color Starts Here, with the Keeping",
             win(frac(idx, t, 8), 0.12, 1.05), size=26)
    return im

# ---------------- Beat 3 — Thicker, Stronger, Exponential ----------------
SURV = (0.50, 0.92, 0.95)   # per-centimeter survival: red, green, blue

def _cell(dr, cx, top, wdt, hgt, liq_col, liq_top, alpha=1.0):
    x0, x1 = cx - wdt / 2, cx + wdt / 2
    bot = top + hgt
    hi = mix(liq_col, (255, 255, 255), 0.20)
    lo = mix(liq_col, (0, 0, 0), 0.32)
    steps = 18
    for i in range(steps):
        col = mix(hi, lo, i / (steps - 1))
        y_a = liq_top + (bot - 6 - liq_top) * i / steps
        y_b = liq_top + (bot - 6 - liq_top) * (i + 1) / steps + 1
        dr.rectangle([x0 + 3, y_a, x1 - 3, y_b],
                     fill=col + (int(150 * alpha),))
    dr.rounded_rectangle([x0, top, x1, bot], 10,
                         outline=(165, 195, 225, int(190 * alpha)), width=3)
    dr.line([(x0 + 14, top + 16), (x0 + 14, bot - 18)],
            fill=(200, 225, 250, int(80 * alpha)), width=6)
    dr.line([(x0 + 8, liq_top + 4), (x1 - 8, liq_top + 4)],
            fill=(210, 240, 250, int(120 * alpha)), width=3)

def _beam_through(im, t, idx):
    """The beam crossing the cells; its leading edge grows cell by
    cell and its color steps down at each cell exit."""
    bov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    yb = 336
    edges = [30, 400, 740, 1080, 1252]
    cols = [(255, 250, 238)]
    r, g, b = 1.0, 1.0, 1.0
    for k in range(3):
        r *= SURV[0]; g *= SURV[1]; b *= SURV[2]
        cols.append((int(255 * r), int(255 * g), int(255 * b)))
    L = 200 + 200 * ease(frac(idx, t, 1, 2))
    L = max(L, 400 + 340 * ease(clamp(frac(idx, t, 2, 3) / 0.7)))
    L = max(L, 740 + 340 * ease(clamp(frac(idx, t, 3, 4) / 0.7)))
    L = max(L, 1080 + 172 * ease(clamp(frac(idx, t, 4, 5) / 0.7)))
    brights = [1.0, 0.78, 0.60, 0.46]
    for k in range(4):
        xe = min(edges[k + 1], L)
        if xe > edges[k] + 4:
            beam(bov, (edges[k], yb), (xe, yb), 40, cols[k],
                 0.95 * brights[k])
    pd = ImageDraw.Draw(bov)
    for k in range(6):
        s = (t * 0.12 + k / 6.0) % 1.0
        x = 40 + s * 1200
        if x > L - 6:
            continue
        seg = 0 if x < 400 else 1 if x < 740 else 2 if x < 1080 else 3
        pd.ellipse([x - 4, yb - 4, x + 4, yb + 4],
                   fill=cols[seg] + (int(200 * brights[seg]),))
    im.alpha_composite(bov)

def beat3(t):
    idx = 3
    a = anchors(idx)
    if t >= a[7]:
        # starlight dimming through the atmosphere (sentence 8)
        arr = np.zeros((H, W, 3), np.float32)
        arr[:] = np.array([0.012, 0.016, 0.030], np.float32)
        xs, ys = np.meshgrid(np.arange(W, dtype=np.float32),
                             np.arange(H, dtype=np.float32))
        sx, sy = 318.0, 118.0
        d = np.sqrt((xs - sx) ** 2 + (ys - sy) ** 2)
        arr += (np.exp(-(d / 34) ** 2) * 0.95)[..., None] * np.array(
            [1.0, 0.84, 0.58], np.float32)
        arr += (np.exp(-(d / 105) ** 2) * 0.38)[..., None] * np.array(
            [0.85, 0.58, 0.30], np.float32)
        col_a = ease(frac(idx, t, 8))
        if col_a > 0:
            px, py = sx, sy + 12
            qx, qy = sx + 66, sy + 400
            vx, vy = qx - px, qy - py
            s = np.clip(((xs - px) * vx + (ys - py) * vy)
                        / (vx * vx + vy * vy), 0, 1)
            dx = xs - (px + s * vx)
            dy = ys - (py + s * vy)
            dist = np.sqrt(dx * dx + dy * dy)
            inten = (np.exp(-(dist / 17) ** 2) * np.exp(-2.1 * s)
                     * col_a * 0.6)
            arr += inten[..., None] * np.array([1.0, 0.88, 0.62],
                                               np.float32)
        im = to_im(arr)
        rng = random.Random(4)
        stars = [(rng.uniform(0, W), rng.uniform(0, 430),
                  rng.uniform(0.4, 1.6), rng.uniform(0, 6.28))
                 for _ in range(420)]
        sim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sim)
        for stx, sty, sb, ph in stars:
            tw = 0.75 + 0.25 * math.sin(t * 1.3 + ph)
            sd.ellipse([stx - sb, sty - sb, stx + sb, sty + sb],
                       fill=(235, 240, 255, int(200 * tw)))
        sd.ellipse([sx - 5, sy - 5, sx + 5, sy + 5],
                   fill=(255, 250, 230, 255))
        im.alpha_composite(sim)
        # atmosphere band + ground
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        for i in range(30):
            u = i / 29.0
            od.line([(0, 300 + i * 6), (W, 300 + i * 6)],
                    fill=(120, 160, 210, int(7 + 26 * u)))
        od.rectangle([0, 560, W, H], fill=(4, 5, 8, 235))
        od.ellipse([-200, 520, 500, 640], fill=(4, 5, 8, 235))
        od.ellipse([700, 530, 1500, 660], fill=(4, 5, 8, 235))
        im.alpha_composite(ov)
        chip(im, 60, 628, "The Beer-Lambert Law",
             win(frac(idx, t, 8), 0.20, 1.02), fill=GOLD)
        return im
    im = to_im(stage_arr((12, 15, 22), (5, 6, 9)))
    dr = ImageDraw.Draw(im, "RGBA")
    dr.line([(30, 522), (1250, 522)], fill=(120, 130, 150, 120), width=2)
    if t < a[5]:
        # three cells; the beam crosses one more per sentence
        on = 0
        on += 1 if t >= a[1] else 0
        on += 1 if t >= a[2] else 0
        on += 1 if t >= a[3] else 0
        fill = ease(frac(idx, t, 1, 2))
        for k, cx in enumerate((300, 640, 980)):
            liq_top = 500 - (500 - 252) * min(1.0, fill + (0.25 if k < on else 0))
            _cell(dr, cx, 196, 200, 326, (24, 150, 140), liq_top)
        _beam_through(im, t, idx)
        dr = ImageDraw.Draw(im, "RGBA")
        if frac(idx, t, 2, 3) > 0:
            chip(im, 238, 540, "1/2", win(frac(idx, t, 2, 3), 0.5, 0.98),
                 fill=GOLD)
        if frac(idx, t, 3, 4) > 0:
            chip(im, 578, 540, "1/4", win(frac(idx, t, 3, 4), 0.5, 0.98),
                 fill=GOLD)
        if frac(idx, t, 4, 5) > 0:
            chip(im, 918, 540, "1/8", win(frac(idx, t, 4, 5), 0.25, 0.98),
                 fill=GOLD)
        if frac(idx, t, 5, 6) > 0:
            # the exponential, drawn through the survival points
            u = ease(frac(idx, t, 5, 6))
            pts = []
            for i in range(61):
                s = i / 60.0 * u
                x = 90 + s * 1100
                y = 168 - 96 * math.exp(-2.08 * s * 3 / 3.0 * 1.0) * 1.0
                y = 168 - 96 * (0.5 ** (s * 3))
                pts.append((x, y))
            dr.line(pts, fill=(255, 190, 90, 235), width=4)
            for k, xx in enumerate((90, 457, 823, 1190)):
                if u < k / 3.0 - 0.02:
                    continue
                yy = 168 - 96 * (0.5 ** k)
                dr.ellipse([xx - 5, yy - 5, xx + 5, yy + 5],
                           fill=(255, 214, 120, 255))
            band(im, 664, "The Same Fraction, Never the Same Amount",
                 win(frac(idx, t, 5, 6), 0.25, 0.97), size=25)
        return im
    if t < a[6]:
        # one cell, two knobs (sentence 6)
        u = frac(idx, t, 6, 7)
        thick = ease(clamp(u / 0.48))
        conc = ease(clamp((u - 0.52) / 0.48))
        wdt = 400 + 190 * thick - 190 * conc
        liq = mix((24, 150, 140), (8, 84, 96), conc)
        _cell(dr, 640, 196, wdt, 326, liq, 252)
        bov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        beam(bov, (30, 336), (640 - wdt / 2, 336), 40, (255, 250, 238), 0.95)
        mid = mix((255, 250, 238), (128, 235, 242), max(thick, conc))
        beam(bov, (640 - wdt / 2, 336), (640 + wdt / 2, 336), 40, mid, 0.8)
        beam(bov, (640 + wdt / 2, 336), (1252, 336), 40, mid,
             0.8 - 0.34 * max(thick, conc))
        im.alpha_composite(bov)
        chip(im, 60, 628, "Thickness", win(u, 0.04, 0.44), fill=CYAN)
        chip(im, 60, 628, "Concentration", win(u, 0.56, 0.97), fill=GOLD)
        return im
    # the trade-off (sentence 7): two rows, same exit light
    u = ease(frac(idx, t, 7, 8))
    _cell(dr, 330, 150, 470, 150, (24, 150, 140), 178)
    _cell(dr, 330, 400, 235, 150, (8, 84, 96), 428)
    bov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    beam(bov, (30, 225), (95, 225), 34, (255, 250, 238), 0.95)
    beam(bov, (565, 225), (900, 225), 34, (128, 235, 242), 0.46 * u + 0.3)
    beam(bov, (30, 475), (212, 475), 34, (255, 250, 238), 0.95)
    beam(bov, (447, 475), (900, 475), 34, (128, 235, 242), 0.46 * u + 0.3)
    im.alpha_composite(bov)
    dr = ImageDraw.Draw(im, "RGBA")
    for yy in (225, 475):
        dr.rounded_rectangle([930, yy - 26, 1050, yy + 26], 8,
                             fill=(128, 235, 242, int(200 * u)))
    text_a(im, (205, 128), "Double the Thickness", F(FR, 20), MUT,
           u, anchor="lm")
    text_a(im, (205, 378), "Double the Concentration", F(FR, 20), MUT,
           u, anchor="lm")
    chip(im, 520, 628, "The Same Effect", win(frac(idx, t, 7, 8), 0.3, 0.97),
         fill=GOLD)
    return im

# ---------------- Beat 4 — The Keeping, at Work ----------------
def _sphere(cx, cy, R, tint):
    xs, ys = np.meshgrid(np.arange(cx - R, cx + R), np.arange(cy - R, cy + R))
    u = (xs - cx) / R
    v = (cy - ys) / R
    r2 = u * u + v * v
    inside = r2 < 1
    z = np.sqrt(np.clip(1 - r2, 0, None))
    L = np.array([-0.45, 0.55, 0.70])
    L = L / np.linalg.norm(L)
    diff = np.clip(u * L[0] + v * L[1] + z * L[2], 0, 1)
    spec = np.clip(z, 0, 1) ** 26 * 0.75
    rim = (1 - z) ** 3 * 0.30
    img = np.zeros(u.shape + (4,), np.float32)
    for ci in range(3):
        img[..., ci] = np.where(
            inside, tint[ci] * (0.22 + 0.85 * diff) + spec + rim, 0)
    img[..., 3] = np.where(inside, np.clip((1 - r2) * R * 0.5, 0, 1), 0)
    return Image.fromarray(
        (np.clip(img, 0, 1) * 255).astype(np.uint8), "RGBA")

def _remainder_rgb(keep):
    num = np.zeros(3)
    den = 0.0
    for i in range(65):
        wl = 380 + 320 * i / 64.0
        c = np.array(spec_rgb(wl)) * keep(wl)
        num += c
        den += keep(wl)
    rgb = num / max(den, 1e-6)
    return tuple(float(x) for x in rgb / max(rgb.max(), 1e-6))

def beat4(t):
    idx = 4
    a = anchors(idx)
    if t < a[1]:
        return push(plate("paint").convert("RGBA"), clamp(t / 4.0),
                    z1=1.05, cx=0.5, cy=0.42)
    if t < a[2]:
        im = plate("paint").convert("RGBA")
        arr = np.asarray(im.convert("RGB"), dtype=np.float32) / 255.0
        im = to_im(arr * 0.72)
        u = frac(idx, t, 2, 3)
        kA = lambda wl: clamp(1 - 0.90 * _g(wl, 640, 70))
        kB = lambda wl: clamp(1 - 0.95 * _g(wl, 460, 55))
        kP = lambda wl: kA(wl) * kB(wl)
        xa = int(-900 + 990 * ease(clamp(u / 0.28)))
        xb = int(1280 - 990 * ease(clamp((u - 0.30) / 0.28)))
        im.alpha_composite(ribbon(xa, 196, 900, 56, kA,
                                  alpha=0.97 * clamp(u / 0.1)))
        im.alpha_composite(ribbon(xb, 292, 900, 56, kB,
                                  alpha=0.97 * clamp((u - 0.3) / 0.1)))
        im.alpha_composite(ribbon(190, 388, 900, 56, kP,
                                  alpha=0.97 * ease(clamp((u - 0.56) / 0.25))))
        dr = ImageDraw.Draw(im, "RGBA")
        text_a(im, (190, 178), "Pigment One", F(FR, 20), (210, 225, 240),
               clamp(u / 0.1), anchor="lm")
        text_a(im, (190, 274), "Pigment Two", F(FR, 20), (210, 225, 240),
               clamp((u - 0.3) / 0.1), anchor="lm")
        text_a(im, (190, 370), "What Comes Back", F(FR, 20), (210, 225, 240),
               ease(clamp((u - 0.56) / 0.25)), anchor="lm")
        if u > 0.8:
            band(im, 664, "Mixed Paints Darken", win(u, 0.80, 1.02), size=26)
        return im
    if t < a[4]:
        # the renderer keeps the same books (sentences 3-4)
        im = to_im(stage_arr((12, 14, 21), (5, 6, 9)))
        shw = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(shw).ellipse([376, 472, 624, 508],
                                    fill=(0, 0, 0, 120))
        im.alpha_composite(shw.filter(ImageFilter.GaussianBlur(9)))
        u = ease(frac(idx, t, 4, 5)) if t >= a[3] else 0.0
        rem = _remainder_rgb(keep_chlorophyll)
        tint = tuple(0.92 * (1 - u) + c * u for c in rem)
        sph = _sphere(500, 330, 132, tint)
        im.alpha_composite(sph, (500 - 132, 330 - 132))
        if t >= a[3]:
            im.alpha_composite(ribbon(712, 238, 480, 62, keep_chlorophyll,
                                      alpha=0.97, reveal=u))
            bov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            beam(bov, (596, 300), (760, 420), 26,
                 tuple(int(255 * c) for c in rem), 0.8 * ease(clamp((u - 0.4) / 0.6)))
            im.alpha_composite(bov)
            text_a(im, (712, 214), "The Reflected Remainder", F(FR, 20),
                   (210, 225, 240), ease(clamp((u - 0.4) / 0.6)), anchor="lm")
        return im
    if t < a[5]:
        # scattering redirects, absorption retires (sentence 5)
        im = to_im(stage_arr((12, 14, 21), (5, 6, 9)))
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dr = ImageDraw.Draw(ov)
        u = ease(frac(idx, t, 5, 6))
        # left: a fog volume scatters the beam away
        for r, al in ((120, 26), (84, 44), (50, 70)):
            dr.ellipse([330 - r, 330 - r, 330 + r, 330 + r],
                       fill=(170, 200, 235, al))
        beam(ov, (40, 330), (300, 330), 36, (255, 250, 238), 0.9)
        beam(ov, (360, 300), (620, 130), 30, (200, 220, 250), 0.55 * u)
        # right: a slab keeps the beam, and warms
        dr.rounded_rectangle([830, 215, 1060, 445], 14,
                             fill=(64, 84, 110, 70),
                             outline=(150, 180, 215, 150), width=2)
        beam(ov, (700, 330), (830, 330), 36, (255, 250, 238), 0.9)
        beam(ov, (830, 330), (1060, 330), 36, (255, 176, 84), 0.55)
        im.alpha_composite(ov)
        hov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        hd = ImageDraw.Draw(hov)
        hd.ellipse([860, 250, 1030, 410], fill=(255, 110, 30, int(110 * u)))
        im.alpha_composite(hov.filter(ImageFilter.GaussianBlur(30)))
        band(im, 664, "Scattering Redirects, Absorption Retires",
             win(frac(idx, t, 5, 6), 0.20, 0.97), size=26)
        return im
    # the rainbow, next (sentences 6-7): the valley, and the bow
    arr = plate_f("valley").copy()
    u6 = clamp((t - a[5]) / 1.2)
    if u6 < 1:
        prev = beat4(a[5] - 0.01)
        return xfade(prev, to_im(arr), u6)
    form = ease(frac(idx, t, 7))
    if form > 0:
        cx, cy, f = 665.0, 580.0, 560.0
        xs, ys = np.meshgrid(np.arange(W, dtype=np.float32),
                             np.arange(H, dtype=np.float32))
        th = np.degrees(np.arctan(np.sqrt(((xs - cx) / f) ** 2
                                          + ((ys - cy) / f) ** 2)))
        lum = arr.mean(axis=2)
        rain = np.clip(0.30 + lum * 0.9, 0, 1)
        vfall = np.clip((560 - np.arange(H, dtype=np.float32)) / 170.0,
                        0.05, 1.0)[:, None]
        rain = rain * vfall
        light = np.zeros((H, W, 3), np.float32)
        for ci, ang in enumerate((42.32, 41.78, 41.35)):
            prof = (np.exp(-((th - ang) / 1.12) ** 2)
                    + 0.20 * np.exp(-((th - ang) / 2.8) ** 2))
            light[..., ci] = prof * 0.85
        m = light.mean(axis=2, keepdims=True)
        light = np.clip(m + (light - m) * 1.45, 0, None)
        arr = np.clip(arr + light * rain[..., None] * form, 0, 1)
    im = to_im(arr)
    if frac(idx, t, 6, 7) > 0:
        band(im, 664, "Sunlight, Rain, and Geometry",
             win(frac(idx, t, 6, 7), 0.10, 0.97)
             * (1 - ease(clamp(frac(idx, t, 7) / 0.15))), size=27)
    return im

if __name__ == "__main__":
    for i, fn in [(1, beat1), (2, beat2), (3, beat3), (4, beat4)]:
        render(i, fn)
    print("ABSORPTION CLIPS DONE")
