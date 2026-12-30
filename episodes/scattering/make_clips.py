"""Shared clip-render helpers (cloned from the Reflection episode's
make_clips.py pattern, Dec 20, 2026): full-segment-length animated
clips at 30 fps, timed from the ASR sentence anchors in timings.json.
PIL + numpy + stdlib only."""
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
GREEN = (110, 220, 130); BLUE = (110, 150, 255); VIOLET = (178, 132, 255)
ORANGE = (255, 150, 60)
def _font(name):
    """Bundled copy first (identical bytes on the VM and the
    Mac, so text renders the same on both), then the system
    DejaVu location."""
    for cand in (os.path.join(HERE, "fonts", name),
                 f"/usr/share/fonts/truetype/dejavu/{name}"):
        if os.path.exists(cand):
            return cand
    return f"/usr/share/fonts/truetype/dejavu/{name}"


FR = _font("DejaVuSans.ttf")
FB = _font("DejaVuSans-Bold.ttf")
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
# What is Scattering? (Ep41) — animated light throughout: beams,
# particles and deflected rays ARE the subject (draft design).
# ------------------------------------------------------------------
import random
random.seed(41)

def _bg_sky(top=(16, 26, 52), bot=(8, 10, 18)):
    return gradient_bg(top + (255,), bot + (255,))

# ------------------------------------------------------------------
# Beat 1 — volumetric scattering simulation (owner rework, Dec 26,
# 2026): a computed dust field + photon simulation replaces the
# flat beam/bar/dot diagram. Photons stream down a volumetric
# beam; when one reaches a grain it leaves in a new direction
# with EXACTLY the colour it arrived with — the episode's point.
# Deterministic (fixed seeds, analytic particle drift) so the VM
# and the Mac render the same frames. PIL + numpy + stdlib only.
# ------------------------------------------------------------------
_B1_WARM = (1.0, 0.93, 0.78)
_B1_TINT = (0.62, 0.72, 0.88)
_B1_SPRITES = {}

def _b1_sprite(r):
    if r not in _B1_SPRITES:
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
        d2 = (xx * xx + yy * yy) / float(r * r)
        _B1_SPRITES[r] = (np.exp(-2.2 * d2)
                          * np.clip(1 - d2, 0, None) ** 2).astype(np.float32)
    return _B1_SPRITES[r]

def _b1_stamp(glow, x, y, r, col, gain):
    if gain <= 0.001:
        return
    spr = _b1_sprite(r)
    h, w = glow.shape[:2]
    x0, y0 = int(round(x)) - r, int(round(y)) - r
    x1, y1 = x0 + 2 * r + 1, y0 + 2 * r + 1
    sx0, sy0 = max(0, -x0), max(0, -y0)
    sx1, sy1 = 2 * r + 1 - max(0, x1 - w), 2 * r + 1 - max(0, y1 - h)
    if x1 <= 0 or y1 <= 0 or x0 >= w or y0 >= h or sx1 <= sx0 or sy1 <= sy0:
        return
    glow[y0 + sy0:y0 + sy1, x0 + sx0:x0 + sx1] += \
        spr[sy0:sy1, sx0:sx1, None] * (np.asarray(col, np.float32) * np.float32(gain))

def _ss(t, t0, t1):
    """Smooth 0..1 ramp of t between t0 and t1 (beat-1 phase helper)."""
    return ease(clamp((t - t0) / max(0.01, t1 - t0)))

def _b1_scat(t):
    """Scattering strength 0..1: on through sentences 3-4, full by
    sentence 5, removed again at sentence 8 ('take the scattering
    away')."""
    on = 0.45 * _ss(t, 13.2, 17.5) + 0.55 * _ss(t, 17.5, 20.5)
    return on * (1 - _ss(t, 42.61, 44.2))

_b1_frng = random.Random(4101)
_B1_MOTES = []
for _ in range(240):
    _B1_MOTES.append((_b1_frng.uniform(0, W), _b1_frng.uniform(30, H - 30),
                      _b1_frng.uniform(0.25, 1.0), _b1_frng.uniform(0, 6.28),
                      _b1_frng.uniform(0, 6.28)))
_B1_COLS = []
for _ in range(46):
    if _b1_frng.random() < 0.62:
        _cy = 340 + _b1_frng.gauss(0, 85)
    else:
        _cy = _b1_frng.uniform(90, 630)
    _B1_COLS.append((_b1_frng.uniform(170, 1210), min(650.0, max(60.0, _cy)),
                     _b1_frng.uniform(9, 17), _b1_frng.uniform(0, 6.28),
                     _b1_frng.uniform(0, 6.28)))
_B1_HERO = (668.0, 300.0)
_nz = np.random.default_rng(4102).random((90, 160)).astype(np.float32)
_B1_NOISE = (np.asarray(Image.fromarray((_nz * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32) / 255.0)
_B1_BG = None

def _b1_col_pos(c, t):
    return (c[0] + 5 * math.sin(0.13 * t + c[3]),
            c[1] + 4 * math.cos(0.10 * t + c[4]))

class _B1Sim:
    """Photon simulation, stepped at a fixed 1/30 s. Photon state:
    [x, y, vx, vy, alive, scatters, immune collider, immune timer].
    A scatter preserves speed (and colour) exactly — only the
    direction changes."""
    def __init__(self):
        self.t = 0.0
        self.rng = random.Random(977)
        self.photons = []
        self.flashes = []   # [x, y, t0, gain]
        self.discs = []     # viewer-bound scatters [x, y, t0]
        self.spawn_acc = 0.0
        self.hero = None
        self.hero_hit = False

    def step(self, dt):
        t = self.t + dt
        self.t = t
        scat = _b1_scat(t)
        rate = (30 + 8 * _ss(t, 33.11, 35.0) * (1 - _ss(t, 42.61, 44.0))) \
            * (1 - _ss(t, 47.4, 48.11))
        self.spawn_acc += rate * dt
        while self.spawn_acc >= 1.0:
            self.spawn_acc -= 1.0
            self.photons.append([46.0, 340 + self.rng.gauss(0, 15),
                                 300 * (0.92 + 0.16 * self.rng.random()),
                                 self.rng.gauss(0, 7), 1, 0, -1, 0.0])
        # scripted hero photon: sentence 3's knock off the path
        if self.hero is None and t >= 14.55:
            self.hero = [46.0, _B1_HERO[1], 215.0, 0.0]
        if self.hero is not None:
            if not self.hero_hit:
                self.hero[0] += self.hero[2] * dt
                if self.hero[0] >= _B1_HERO[0]:
                    self.hero_hit = True
                    self.flashes.append([_B1_HERO[0], _B1_HERO[1], t, 1.7])
                    ang = math.radians(-52)
                    self.hero = [_B1_HERO[0], _B1_HERO[1],
                                 215 * math.cos(ang), 215 * math.sin(ang)]
            else:
                self.hero[0] += self.hero[2] * dt
                self.hero[1] += self.hero[3] * dt
        cols = [_b1_col_pos(c, t) for c in _B1_COLS]
        keep = []
        for p in self.photons:
            p[0] += p[2] * dt
            p[1] += p[3] * dt
            p[7] -= dt
            if scat > 0.02:
                for ci in range(len(cols)):
                    cx, cy = cols[ci]
                    if abs(cx - p[0]) > 30 or abs(cy - p[1]) > 30:
                        continue
                    if ci == p[6] and p[7] > 0:
                        continue
                    dx, dy = p[0] - cx, p[1] - cy
                    R = _B1_COLS[ci][2] + 6
                    if dx * dx + dy * dy <= R * R:
                        if self.rng.random() < 0.85 * scat:
                            self.flashes.append([cx, cy, t, 1.0])
                            if 33.11 < t < 42.61 and self.rng.random() < 0.16:
                                # scattered toward your eyes (sentence 7)
                                self.discs.append([p[0], p[1], t])
                                p[4] = 0
                            else:
                                sp = math.hypot(p[2], p[3])
                                if self.rng.random() < 0.55:
                                    na = self.rng.uniform(0, 2 * math.pi)
                                else:
                                    na = math.atan2(p[3], p[2]) + self.rng.gauss(0, 0.7)
                                p[2], p[3] = sp * math.cos(na), sp * math.sin(na)
                                p[5] += 1
                                p[6] = ci
                                p[7] = 0.3
                        break
            if p[4] <= 0:
                continue
            if p[0] < -40 or p[0] > W + 40 or p[1] < -40 or p[1] > H + 40:
                continue
            if p[5] > 7:
                continue
            keep.append(p)
        self.photons = keep
        self.flashes = [f for f in self.flashes if t - f[2] < 1.4]
        self.discs = [d for d in self.discs if t - d[2] < 1.6]

_B1 = None

def _b1_sim_to(t):
    global _B1
    if _B1 is None or t < _B1.t - 1e-9:
        _B1 = _B1Sim()
    while _B1.t < t - 1e-9:
        _B1.step(1.0 / 30.0)
    return _B1

def _b1_wave(glow, ldr, t, wf):
    """Sentences 9-11: a travelling wave meets three scatterers —
    far smaller than the wavelength, about its size, far larger —
    then (sentence 11) each shows what its size does."""
    wy = 400.0
    lam = 120.0
    phase = (t - 48.11) * 260.0
    spec_a = _ss(t, 58.35, 60.5) * (1 - _ss(t, 66.0, 67.5))
    pts = [(x, wy + 46 * math.sin(2 * math.pi * (x - phase) / lam))
           for x in range(60, 1221, 6)]
    for i in range(len(pts) - 1):
        u = i / float(len(pts) - 2)
        base = (255, 244, 214)
        if spec_a > 0.01:
            sc = spec_color(u)
            base = tuple(int(round(a + (b - a) * spec_a)) for a, b in zip(base, sc))
        f = wf * 0.9
        ldr.line([pts[i], pts[i + 1]],
                 fill=tuple(int(c * f) for c in base), width=3)
    for i in range(0, len(pts), 5):
        _b1_stamp(glow, pts[i][0], pts[i][1], 10, _B1_WARM, 0.10 * wf)
    # the three scatterers on the wave's path
    _b1_stamp(glow, 300, wy, 7, _B1_TINT, 0.7 * wf)
    _b1_stamp(glow, 300, wy, 2, (0.95, 0.97, 1.0), 0.8 * wf)
    _b1_stamp(glow, 640, wy, 30, _B1_TINT, 0.50 * wf)
    _b1_stamp(glow, 633, wy - 7, 13, (0.9, 0.94, 1.0), 0.35 * wf)
    _b1_stamp(glow, 985, wy, 72, _B1_TINT, 0.48 * wf)
    _b1_stamp(glow, 967, wy - 18, 30, (0.9, 0.94, 1.0), 0.30 * wf)
    # sentence 11: size decides strength and direction
    d1 = _ss(t, 67.2, 68.2) * (1 - _ss(t, 69.9, 70.6))
    if d1 > 0.003:
        for k in range(10):
            ang = k * math.pi * 2 / 10 + 0.3
            ex, ey = 300 + 38 * math.cos(ang), wy + 38 * math.sin(ang)
            ldr.line([(300, wy), (ex, ey)],
                     fill=(int(150 * 0.4 * d1), int(190 * 0.4 * d1), int(255 * 0.4 * d1)), width=2)
        _b1_stamp(glow, 300, wy, 12, (0.55, 0.7, 1.0), 0.30 * d1)
    d2 = _ss(t, 70.6, 71.6) * (1 - _ss(t, 73.5, 74.2))
    if d2 > 0.003:
        for k in range(12):
            ang = k * math.pi * 2 / 12 + 0.15
            ex, ey = 640 + 95 * math.cos(ang), wy + 95 * math.sin(ang)
            ldr.line([(640, wy), (ex, ey)],
                     fill=(int(255 * 0.55 * d2), int(244 * 0.55 * d2), int(214 * 0.55 * d2)), width=2)
        _b1_stamp(glow, 640, wy, 20, _B1_WARM, 0.35 * d2)
    d3 = _ss(t, 74.2, 75.2) * (1 - _ss(t, 77.9, 78.6))
    if d3 > 0.003:
        xs = np.arange(W, dtype=np.float32)[None, :]
        yy = np.arange(H, dtype=np.float32)[:, None]
        half = 24 + np.maximum(xs - 1049, 0) * 0.34
        cone = np.where(xs > 1049, np.exp(-(((yy - wy) / half) ** 2)), 0.0)
        glow += cone[:, :, None] * np.asarray(_B1_WARM, np.float32) * np.float32(0.30 * d3)
        for k in range(4):
            ang = math.pi + (k - 1.5) * 0.35
            ex, ey = 920 + 46 * math.cos(ang), wy + 46 * math.sin(ang)
            ldr.line([(920, wy), (ex, ey)],
                     fill=(int(255 * 0.25 * d3), int(244 * 0.25 * d3), int(214 * 0.25 * d3)), width=2)
        _b1_stamp(glow, 1085, wy, 26, _B1_WARM, 0.30 * d3)

def beat1(t):
    idx = 1
    sim = _b1_sim_to(t)
    global _B1_BG
    if _B1_BG is None:
        _B1_BG = np.asarray(gradient_bg((10, 10, 16, 255), (5, 5, 9, 255)).convert("RGB"),
                             np.float32) / 255.0
    glow = np.zeros((H, W, 3), np.float32)
    lines = Image.new("RGB", (W, H), (0, 0, 0))
    ldr = ImageDraw.Draw(lines)
    # --- volumetric beam (sentences 1-8) ---
    beam_a = _ss(t, 0.0, 1.5) * (1 - 0.95 * _ss(t, 42.61, 44.3)) \
        * (1 - _ss(t, 48.11, 50.0))
    if beam_a > 0.003:
        L = 4500 - 3500 * _ss(t, 13.0, 20.0) + 5200 * _ss(t, 42.61, 44.3)
        xs = np.arange(W, dtype=np.float32)
        atten = np.exp(-xs / np.float32(L))
        yy = np.arange(H, dtype=np.float32)[:, None]
        sigma = (15 + xs * 0.030)[None, :]
        prof = np.exp(-(((yy - 340.0) / sigma) ** 2)) * atten[None, :]
        nz = np.roll(_B1_NOISE, int(t * 12), axis=1)
        glow += (prof * (0.80 + 0.40 * nz))[:, :, None] \
            * np.asarray(_B1_WARM, np.float32) * np.float32(0.55 * beam_a)
        halo_a = 0.16 * _ss(t, 33.11, 35.5) * (1 - _ss(t, 42.0, 44.0))
        if halo_a > 0.003:
            prof2 = np.exp(-(((yy - 340.0) / (sigma * 2.6)) ** 2)) * atten[None, :]
            glow += prof2[:, :, None] * np.asarray(_B1_WARM, np.float32) \
                * np.float32(halo_a * beam_a * 0.9)
        spot = (0.12 + 1.25 * _ss(t, 42.61, 44.5)) * (1 - _ss(t, 48.11, 50.0)) \
            * _ss(t, 0.0, 1.5)
        _b1_stamp(glow, 30, 340, 46, _B1_WARM, 1.5 * beam_a)
        _b1_stamp(glow, 30, 340, 12, _B1_WARM, 2.2 * beam_a)
        _b1_stamp(glow, 1246, 340, 54, _B1_WARM, 0.85 * spot)
        _b1_stamp(glow, 1246, 340, 18, _B1_WARM, 1.2 * spot)
    # --- particle field ---
    fa = min(1.0, 0.3 * _ss(t, 5.91, 11.83) + 0.7 * _ss(t, 11.83, 14.5)) \
        * (1 - 0.94 * _ss(t, 42.61, 44.2))
    if fa > 0.003:
        for (mx, my, z, p1, p2) in _B1_MOTES:
            x = mx + 7 * z * math.sin(0.10 * t + p1)
            y = my + 6 * z * math.cos(0.08 * t + p2)
            _b1_stamp(glow, x, y, 2 if z < 0.6 else 3, _B1_TINT, 0.16 * z * fa)
        for c in _B1_COLS:
            cx, cy = _b1_col_pos(c, t)
            _b1_stamp(glow, cx, cy, 5, _B1_TINT, 0.30 * fa)
        _b1_stamp(glow, _B1_HERO[0], _B1_HERO[1], 15, _B1_TINT, 0.5 * fa)
        _b1_stamp(glow, _B1_HERO[0] - 4, _B1_HERO[1] - 4, 6, (0.9, 0.95, 1.0), 0.5 * fa)
    # --- scatter flashes ---
    for (fx, fy, t0, g) in sim.flashes:
        age = t - t0
        if 0 <= age < 1.4:
            dec = g * math.exp(-3.0 * age)
            _b1_stamp(glow, fx, fy, 17, _B1_WARM, 0.50 * dec)
            _b1_stamp(glow, fx, fy, 7, _B1_WARM, 0.75 * dec)
    # --- photons ---
    palpha = _ss(t, 0.4, 2.0) * (1 - 0.85 * _ss(t, 42.61, 44.3)) \
        * (1 - _ss(t, 48.11, 49.6))
    if palpha > 0.003:
        tc = (int(255 * 0.75 * palpha), int(238 * 0.75 * palpha), int(200 * 0.75 * palpha))
        for p in sim.photons:
            ldr.line([(p[0] - p[2] * 0.05, p[1] - p[3] * 0.05), (p[0], p[1])],
                     fill=tc, width=2)
            _b1_stamp(glow, p[0], p[1], 6, _B1_WARM, 0.5 * palpha)
        if sim.hero is not None:
            hx, hy, hvx, hvy = sim.hero
            if -40 < hx < W + 40 and -40 < hy < H + 40:
                ldr.line([(hx - hvx * 0.06, hy - hvy * 0.06), (hx, hy)],
                         fill=(255, 244, 214), width=3)
                _b1_stamp(glow, hx, hy, 9, _B1_WARM, 0.9)
    # --- light scattered toward your eyes (sentence 7) ---
    for (dx, dy, t0) in sim.discs:
        age = t - t0
        if 0 <= age < 1.6:
            r = 8 + 105 * age
            a = int(78 * math.exp(-2.6 * age))
            ldr.ellipse([dx - r, dy - r, dx + r, dy + r],
                        fill=(a, int(a * 0.93), int(a * 0.78)))
    # --- wave / size comparison (sentences 9-11) ---
    wf = _ss(t, 48.11, 50.0)
    if wf > 0.003:
        _b1_wave(glow, ldr, t, wf)
    # --- composite ---
    glow += np.asarray(lines, np.float32) / 255.0
    glow_img = Image.fromarray(np.clip(glow * 255, 0, 255).astype(np.uint8)) \
        .filter(ImageFilter.GaussianBlur(1.4))
    glow = np.asarray(glow_img, np.float32) / 255.0
    out = 255.0 * (1.0 - np.exp(-(_B1_BG * 0.55 + glow * 1.15)))
    im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    dr = ImageDraw.Draw(im, "RGBA")
    if palpha > 0.003:
        for p in sim.photons:
            dr.ellipse([p[0] - 2.5, p[1] - 2.5, p[0] + 2.5, p[1] + 2.5],
                       fill=(255, 244, 214, int(230 * palpha)))
    if wf > 0.003:
        for (cx, pt) in ((300, 51.5), (640, 53.5), (985, 55.5)):
            age = t - pt
            if 0 <= age < 1.2:
                r = 12 + 34 * age
                dr.ellipse([cx - r, 400 - r, cx + r, 400 + r],
                           outline=(170, 200, 235, int(140 * (1 - age / 1.2) * wf)), width=2)
        text_a(im, (110, 312), "Wavelength of Light", F(FB, 24), FG,
               wf * _ss(t, 49.5, 51.5))
        for (lx, lab, lt) in ((300, "Far Smaller", 50.5), (640, "About the Size", 52.0),
                              (985, "Far Larger", 53.5)):
            text_a(im, (lx, 556), lab, F(FR, 20), MUT,
                   wf * _ss(t, lt, lt + 1.5), anchor="mm")
    if frac(idx, t, 4, 5) > 0:
        chip(im, 70, 60, "Scattering: Light Redirected", ease(frac(idx, t, 4, 6)))
    if frac(idx, t, 6, 7) > 0:
        chip(im, 70, 610, "Same Color, New Direction", ease(frac(idx, t, 6, 8)), fill=CYAN)
    if frac(idx, t, 10, 11) > 0:
        chip(im, 800, 60, "Visible Light: 400–700 nm", ease(frac(idx, t, 10, 11)), fill=GOLD)
    return im

def beat2(t):
    idx = 2
    im = _bg_sky((24, 52, 110), (10, 16, 34)).copy()
    dr = ImageDraw.Draw(im, "RGBA")
    # sun glow top-left
    for r in range(120, 0, -20):
        dr.ellipse([60 - r, 60 - r, 60 + r, 60 + r], fill=(255, 220, 140, 14))
    dr.ellipse([28, 28, 92, 92], fill=(255, 226, 150, 255))
    # molecules
    for i in range(46):
        x = 140 + (i * 173) % 1080; y = 130 + (i * 97) % 480
        dr.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(190, 215, 255, 200))
    # blue scattered spokes from several points (grow with sentences 6-8)
    sa = ease(frac(idx, t, 6, 8))
    if sa > 0:
        for (x, y) in [(420, 250), (700, 330), (950, 220), (580, 450)]:
            for k in range(10):
                ang = k * math.pi * 2 / 10 + 0.3
                L = 120 * sa * (0.7 + 0.3 * math.sin(t * 1.5 + k))
                dr.line([(x, y), (x + L * math.cos(ang), y + L * math.sin(ang))], fill=(110, 165, 255, 170), width=3)
    # red ray passing low, mostly straight
    dr.line([(90, 560), (1190, 500)], fill=(255, 90, 70, 210), width=4)
    text_a(im, (1190, 470), "Red Passes Through", F(FR, 21), (255, 150, 130), 0.9, anchor="rm")
    if frac(idx, t, 3, 4) > 0:
        chip(im, 70, 130, "Rayleigh Scattering", ease(frac(idx, t, 3, 5)))
    # fourth-power graph, sentences 4-5
    if frac(idx, t, 4, 6) > 0:
        a = ease(frac(idx, t, 4, 5))
        panel_box(dr, [760, 380, 1210, 660], fill=(14, 16, 26, int(240 * a)))
        gx, gy, gw, gh = 810, 430, 350, 170
        dr.line([(gx, gy + gh), (gx + gw, gy + gh)], fill=(200, 200, 200, int(255 * a)), width=2)
        dr.line([(gx, gy), (gx, gy + gh)], fill=(200, 200, 200, int(255 * a)), width=2)
        pts = []
        for i in range(71):
            lam = 700 - i * (300 / 70.0)
            v = (700.0 / lam) ** 4
            pts.append((gx + i * gw / 70.0, gy + gh - (v / 16.0) * gh))
        dr.line(pts, fill=(120, 190, 255, int(255 * a)), width=3)
        text_a(im, (gx, gy - 28), "Scatter Strength vs Wavelength", F(FB, 21), FG, a)
        band(im, 350, "Half the Wavelength, Sixteen Times the Scatter", a, size=26)
    if frac(idx, t, 7, 8) > 0:
        chip(im, 70, 610, "Blue Scattered Several Times More Than Red", ease(frac(idx, t, 7, 9)), fill=CYAN)
    if frac(idx, t, 8, 9) > 0:
        # M5/M4 (text-fix 2026-12-27): band ink at cy 665 was
        # 650.5-679.5, under the bottom chip box (610-656) and the
        # graph panel box (bottom 660). cy 690 puts ink at
        # 675.5-704.5: 15.5 px clear of the panel, 19.5 px clear
        # of the chip, bottom inside the frame.
        band(im, 690, "Why the Sky Is Blue", ease(frac(idx, t, 8, 10)), size=30)
    return im

# ------------------------------------------------------------------
# Beats 3-4 — true 3D rework (owner direction, Dec 26, 2026):
# a small numpy ray tracer / ray marcher. Beat 3: real sphere
# geometry in a volumetric beam, Henyey-Greenstein phase function
# (the Mie forward lobe is computed, not drawn). Beat 4: a
# three-channel Rayleigh atmosphere — sigma ~ lambda^-4 per
# channel, single scattering integrated along each ray, so the
# sun reddens and the sky blues by themselves. Rendered at half
# resolution in HDR, tone-mapped, upscaled; text/chips are drawn
# at full resolution afterwards. Deterministic (seeded fields,
# analytic motion) — VM and Mac render identical frames.
# ------------------------------------------------------------------
RW, RH = 640, 360

def _hg(mu, g):
    """Henyey-Greenstein phase (relative, 4pi-normalisation dropped)."""
    return (1.0 - g * g) / np.power(1.0 + g * g - 2.0 * g * mu, 1.5)

class _Cam:
    def __init__(self, pos, look, fov=50.0):
        self.pos = np.asarray(pos, np.float32)
        fwd = np.asarray(look, np.float32) - self.pos
        fwd = fwd / np.linalg.norm(fwd)
        right = np.cross(fwd, np.array([0, 1, 0], np.float32))
        right = right / np.linalg.norm(right)
        up = np.cross(right, fwd)
        self.fwd, self.right, self.up = fwd, right, up
        self.tanf = math.tan(math.radians(fov) / 2.0)

    def rays(self):
        xs = ((np.arange(RW) + 0.5) / RW * 2 - 1) * self.tanf * (RW / RH)
        ys = ((np.arange(RH) + 0.5) / RH * 2 - 1) * self.tanf
        d = (self.fwd[None, None, :]
             + xs[None, :, None] * self.right[None, None, :]
             - ys[:, None, None] * self.up[None, None, :])
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        return d.astype(np.float32)

    def project(self, P):
        """World point -> full-res (x, y, depth); None if behind."""
        v = np.asarray(P, np.float32) - self.pos
        z = float(v @ self.fwd)
        if z <= 0.05:
            return None
        xn = float(v @ self.right) / (z * self.tanf * (RW / RH))
        yn = float(v @ self.up) / (z * self.tanf)
        return ((xn * 0.5 + 0.5) * W, (0.5 - yn * 0.5) * H, z)

def _cam_lerp(a, b, u):
    u = ease(clamp(u))
    pos = tuple(float(x + (y - x) * u) for x, y in zip(a[0], b[0]))
    look = tuple(float(x + (y - x) * u) for x, y in zip(a[1], b[1]))
    return _Cam(pos, look, a[2] + (b[2] - a[2]) * u)

def _r3_spheres(org, d, spheres):
    depth = np.full((RH, RW), 1e9, np.float32)
    norm = np.zeros((RH, RW, 3), np.float32)
    idxm = np.full((RH, RW), -1, np.int32)
    for i, sph in enumerate(spheres):
        c = np.asarray(sph["c"], np.float32); r = float(sph["r"])
        oc = org - c
        b = np.einsum('ijk,k->ij', d, oc)
        cc = float(oc @ oc) - r * r
        disc = b * b - cc
        t = -b - np.sqrt(np.maximum(disc, 0))
        m = (disc > 0) & (t > 0.05) & (t < depth)
        if not m.any():
            continue
        depth = np.where(m, t, depth)
        p = org[None, None, :] + d * t[..., None]
        n = (p - c[None, None, :]) / r
        norm = np.where(m[..., None], n, norm)
        idxm = np.where(m, i, idxm)
    return depth, norm, idxm

def _r3_plane_y(org, d, y):
    t = (y - org[1]) / np.where(np.abs(d[..., 1]) < 1e-6, 1e-6, d[..., 1])
    return np.where((d[..., 1] < -1e-5) & (t > 0.05), t, 1e9).astype(np.float32)

def _r3_march(org, d, surf_depth, density_fn, source_fn, far=30.0, steps=22,
              power=1.35):
    """Single-scattering volume integration. density_fn(P)->sigma
    (H,W) or (H,W,3); source_fn(P, d, sigma)->(H,W,3) in-scatter
    source per unit length. Returns (radiance, transmittance).
    Sample distances are FIXED over [0.08, far] for every ray and
    masked at surf_depth, so the beam integral never depends on
    what a ray happens to hit (no bright bands behind spheres)."""
    end = np.minimum(surf_depth, np.float32(far))
    L = np.zeros((RH, RW, 3), np.float32)
    T = np.ones((RH, RW, 3), np.float32)
    edges = np.power(np.linspace(0, 1, steps + 1), power)
    for i in range(steps):
        s0, s1 = float(edges[i]), float(edges[i + 1])
        dist = np.float32(0.08 + (s0 + s1) / 2 * (far - 0.08))
        dt = np.float32((s1 - s0) * (far - 0.08))
        P = org[None, None, :] + d * dist
        sig = density_fn(P)
        src = source_fn(P, d, sig)
        if sig.ndim == 2:
            sig3 = sig[..., None]
        else:
            sig3 = sig
        att = np.exp(-sig3 * dt)
        # partial-step weight: the fraction of this step's interval
        # lying in front of the surface — makes L and T continuous
        # in surf_depth (no contour steps at sample planes)
        w = np.clip((end - (dist - dt / 2)) / dt, 0.0, 1.0)
        act = (w > 0)[..., None]
        wf = w[..., None]
        L += np.where(act, T * src * (dt * wf), 0.0)
        T *= np.where(act, np.exp(-sig3 * (dt * wf)), 1.0)
    return L, T

def _lobe(hdr, cx, cy, ux, uy, length, w0, col, gain):
    """Anisotropic forward-scatter lobe stamped into the HDR buffer
    (render-res coords). (ux, uy) is the screen-space beam axis."""
    x0 = max(0, int(cx - length * 0.15 - w0 * 3)); x1 = min(RW, int(cx + length + w0 * 3))
    y0 = max(0, int(cy - length * 0.6)); y1 = min(RH, int(cy + length * 0.6))
    if x1 <= x0 or y1 <= y0 or gain <= 0.001:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1]
    rx = xx - cx; ry = yy - cy
    u = rx * ux + ry * uy
    v = -rx * uy + ry * ux
    wdt = w0 * (0.30 + 1.05 * np.clip(u / max(length, 1), 0, 1))
    inten = gain * np.exp(-2.1 * np.clip(u, 0, None) / max(length, 1)) \
        * np.exp(-((v / np.maximum(wdt, 1.0)) ** 2)) * (u >= 0)
    hdr[y0:y1, x0:x1] += inten[..., None] * np.asarray(col, np.float32)[None, None, :]

_DITHER = None

def _r3_finish(hdr, exposure=1.12):
    """Tonemap in float, upscale in float (no intermediate 8-bit
    quantisation), then quantise once with a fixed dither pattern
    so smooth gradients never band."""
    global _DITHER
    img = 1.0 - np.exp(-np.maximum(hdr, 0) * exposure)
    chans = []
    for c in range(3):
        f = Image.fromarray(img[..., c].astype(np.float32)) \
            .resize((W, H), Image.BICUBIC)
        chans.append(np.asarray(f, np.float32))
    arr = np.stack(chans, axis=2)
    # separable [1 2 1]/4 blur x2 (~Gaussian 0.7) to soften silhouettes
    for _ in range(2):
        p = np.pad(arr, ((0, 0), (1, 1), (0, 0)), mode="edge")
        arr = (p[:, :-2] + 2 * p[:, 1:-1] + p[:, 2:]) * 0.25
        p = np.pad(arr, ((1, 1), (0, 0), (0, 0)), mode="edge")
        arr = (p[:-2] + 2 * p[1:-1] + p[2:]) * 0.25
    if _DITHER is None:
        rng = np.random.RandomState(777)
        _DITHER = (rng.rand(H, W, 1).astype(np.float32) - 0.5) * (1.5 / 255.0)
    out = np.clip((arr + _DITHER) * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGB").convert("RGBA")

# ------------------------------------------------------------------
# Beat 3 — The Large End: Mie (true 3D: droplets in a beam volume)
# ------------------------------------------------------------------
_B3_BEAMCOL = (1.0, 0.93, 0.78)
_b3_frng = random.Random(4103)
_B3_FIELD = []
for _ in range(24):
    _B3_FIELD.append({
        "c": (_b3_frng.uniform(-6.5, 6.5), _b3_frng.uniform(-2.3, 2.3),
              _b3_frng.uniform(-2.6, 1.6)),
        "r": _b3_frng.uniform(0.25, 0.8),
        "tint": (0.82, 0.88, 0.97),
        "ph": _b3_frng.uniform(0, 6.28), "ph2": _b3_frng.uniform(0, 6.28)})
_B3_GLOB = []
for _ in range(120):
    _B3_GLOB.append({
        "c": (_b3_frng.uniform(-5.5, 5.5), _b3_frng.uniform(-2.6, 2.6),
              _b3_frng.uniform(-3.5, 2.5)),
        "r": _b3_frng.uniform(0.10, 0.40),
        "tint": (1.0, 0.99, 0.96),
        "ph": _b3_frng.uniform(0, 6.28), "ph2": _b3_frng.uniform(0, 6.28)})
_B3_ROWS = []
for _row, _yb in enumerate((1.05, 0.0, -1.05)):
    for _j, _x in enumerate((-2.8, 0.4, 3.4)):
        _B3_ROWS.append({"c": (_x + 0.3 * _row, _yb, -0.2 * _j),
                         "r": 0.55 + 0.09 * _j, "tint": (0.85, 0.90, 0.98),
                         "ph": 0.0, "ph2": 0.0})
_B3_TRIO = [( -3.4, 0.34), (0.0, 0.62), (3.4, 1.02)]

def _b3_beam_prof(P, b):
    prof = np.exp(-(((P[..., 1] - b["y"]) ** 2 + (P[..., 2] - b["z"]) ** 2)
                    / (b["r"] ** 2)))
    win = np.clip((P[..., 0] + 13.5) / 2.0, 0, 1) * np.clip((13.5 - P[..., 0]) / 2.0, 0, 1)
    att = np.exp(-b.get("att", 0.045) * np.clip(P[..., 0] + 13.0, 0, None))
    return prof * win * att

def _b3_volume(org, d, surf_depth, beams, fog_s, amb, g, points=(),
               far=30.0, steps=22):
    def density(P):
        s = np.full(P.shape[:2], fog_s, np.float32)
        for b in beams:
            s = s + b["sig"] * np.power(_b3_beam_prof(P, b), 0.7)
        return s
    def source(P, dd, sig):
        view = -dd
        out = np.zeros(P.shape[:2] + (3,), np.float32)
        out += (np.asarray(amb, np.float32) * fog_s)[None, None, :] \
            * np.ones(P.shape[:2], np.float32)[..., None]
        mu = view[..., 0]
        ph = _hg(mu, g)
        for b in beams:
            prof = _b3_beam_prof(P, b)
            out += (b["sig"] * b["I"] * np.power(prof, 1.5) * ph)[..., None] \
                * np.asarray(b["col"], np.float32)[None, None, :]
        for (lp, lcol, li, lg) in points:
            Lv = P - np.asarray(lp, np.float32)[None, None, :]
            dist = np.sqrt(np.sum(Lv * Lv, axis=2)) + 1e-4
            mu2 = np.sum(Lv / dist[..., None] * view, axis=2)
            src = sig * _hg(mu2, lg) * li / (dist * dist + 1.0) \
                * np.exp(-fog_s * dist * 0.45)
            out += src[..., None] * np.asarray(lcol, np.float32)[None, None, :]
        return out
    return _r3_march(org, d, surf_depth, density, source, far=far, steps=steps)

def _b3_shade(org, d, spheres, beams, amb_lvl, rim_gain=1.0, key=0.0):
    """Shade the droplet spheres: beam-side wrap diffuse, bright
    forward exit crescent, Fresnel rim, beam glint. `key` is a
    soft beam-independent top light so droplets away from the
    beam still read as modelled spheres, never black discs."""
    depth, norm, idxm = _r3_spheres(org, d, spheres)
    col = np.zeros((RH, RW, 3), np.float32)
    V = -d
    Hv = np.array([-0.80, 0.34, 0.49], np.float32)
    Hv = Hv / np.linalg.norm(Hv)
    Kv = np.array([-0.35, 0.75, 0.55], np.float32)
    Kv = Kv / np.linalg.norm(Kv)
    for i, sph in enumerate(spheres):
        m = idxm == i
        if not m.any():
            continue
        N = norm[m]; Vv = V[m]
        bi = 0.0
        for b in beams:
            dy = sph["c"][1] - b["y"]; dz = sph["c"][2] - b["z"]
            bi += b["I"] * 0.38 * math.exp(-(dy * dy + dz * dz) / (b["r"] * b["r"] * 2.2))
        diff = np.clip((N[:, 0] * -1.0 + 0.55) / 1.55, 0, 1)
        fwd = np.power(np.clip(N[:, 0], 0, 1), 2.5)
        rim = np.power(1.0 - np.abs(np.einsum('ij,ij->i', N, Vv)), 3.0)
        spec = np.power(np.clip(N @ Hv, 0, 1), 42)
        kd = np.clip(N @ Kv, 0, 1)
        tint = np.asarray(sph["tint"], np.float32)
        a = sph.get("alpha", 1.0)
        c = tint[None, :] * (amb_lvl + key * kd + bi * (0.80 * diff + 0.95 * fwd))[:, None] \
            + np.asarray((0.38, 0.48, 0.68), np.float32)[None, :] \
            * (rim * rim_gain * (0.20 + 0.65 * bi))[:, None] \
            + (spec * bi * 1.6)[:, None] * np.asarray((1.0, 0.97, 0.9), np.float32)[None, :]
        col[m] = c * a
    return depth, col

def _b3_ground(org, d, y, points, base=(0.010, 0.012, 0.018)):
    depth = _r3_plane_y(org, d, y)
    col = np.zeros((RH, RW, 3), np.float32)
    m = depth < 1e8
    if m.any():
        P = org[None, None, :] + d * depth[..., None]
        c = np.ones((RH, RW, 3), np.float32) * np.asarray(base, np.float32)[None, None, :]
        V = -d
        for (lp, lcol, li, _lg) in points:
            Lv = np.asarray(lp, np.float32)[None, None, :] - P
            dist = np.sqrt(np.sum(Lv * Lv, axis=2)) + 1e-4
            Ld = Lv / dist[..., None]
            diff = np.clip(Ld[..., 1], 0, 1) * li / (dist * dist)
            refl = 2 * Ld[..., 1][..., None] * np.array([0, 1, 0], np.float32)[None, None, :] - Ld
            spec = np.power(np.clip(np.sum(refl * V, axis=2), 0, 1), 26) * li / (dist * dist)
            c += (diff * 0.55 + spec * 0.8)[..., None] \
                * np.asarray(lcol, np.float32)[None, None, :]
        col = np.where(m[..., None], c, col)
    return depth, col

def _b3_bg():
    arr = np.zeros((RH, RW, 3), np.float32)
    grad = np.linspace(1.25, 0.55, RH, dtype=np.float32)[:, None]
    arr[:] = np.asarray((0.010, 0.012, 0.020), np.float32)[None, None, :] * grad[:, :, None]
    return arr

def _b3_compose(org, d, surf_depth, surf_col, beams, fog_s, amb, g,
                points=(), far=30.0, steps=22):
    L, T = _b3_volume(org, d, surf_depth, beams, fog_s, amb, g, points, far, steps)
    bg = _b3_bg()
    base = np.where((surf_depth < 1e8)[..., None], surf_col, bg)
    return L + T * base

def _b3_drift(sph, t, ax=0.05, ay=0.04):
    c = sph["c"]
    return {"c": (c[0] + ax * math.sin(0.11 * t + sph.get("ph", 0)),
                  c[1] + ay * math.cos(0.09 * t + sph.get("ph2", 0)),
                  c[2]),
            "r": sph["r"], "tint": sph["tint"],
            "alpha": sph.get("alpha", 1.0)}

_B3_CAM_A = ((0.2, 0.55, 7.4), (0.2, 0.02, 0), 50.0)
_B3_CAM_B = ((0.2, 0.9, 11.6), (0.2, 0.0, 0), 50.0)

def _b3_shotA(t):
    """Sentences 1-3: one scatterer grows through the wavelength;
    the phase function opens from near-isotropic to forward."""
    u = _ss(t, 0.0, 2.22)
    u2 = _ss(t, 2.22, 10.24)
    u3 = _ss(t, 10.24, 15.0)
    r = 0.06 + 0.30 * u + 0.62 * u2 + 0.14 * u3
    g = 0.05 + 0.63 * u2 + 0.06 * u3
    cam = _Cam((0.2, 0.55, 7.5 - 0.7 * u3), (0.2, 0.02, 0), 50.0)
    d = cam.rays()
    hero = {"c": (0.3, 0.0, 0.0), "r": r, "tint": (0.84, 0.89, 0.98)}
    beams = [{"y": 0.0, "z": 0.0, "r": 0.52, "col": _B3_BEAMCOL, "I": 2.7, "sig": 0.55}]
    depth, col = _b3_shade(cam.pos, d, [hero], beams, 0.05, key=0.12)
    hdr = _b3_compose(cam.pos, d, depth, col, beams, 0.012, (0.05, 0.07, 0.11), g,
                      far=26.0, steps=48)
    # forward lobe grows out of the droplet as g opens up
    p0 = cam.project(hero["c"]); p1 = cam.project((hero["c"][0] + 1.0, 0, 0))
    if p0 and p1:
        ax = np.array([p1[0] - p0[0], p1[1] - p0[1]], np.float32)
        n = np.linalg.norm(ax) + 1e-6; ax = ax / n
        rp = max(6.0, r * n / 2.0)
        _lobe(hdr, p0[0] / 2, p0[1] / 2, ax[0], ax[1],
              rp * (1.1 + 3.4 * u2), rp * 0.42, _B3_BEAMCOL,
              0.85 * u2 * (0.75 + 0.25 * u3))
        # wave ribbon stamps (the drawn wavelength, inside the beam)
        wamp = _ss(t, 0.5, 1.6) * (1 - _ss(t, 8.6, 10.3))
        if wamp > 0.01:
            for k in range(41):
                xw = -6.2 + k * (6.3 - r) / 40.0
                if xw > 0.3 - r - 0.2:
                    break
                yw = 0.34 * math.sin(2 * math.pi * (xw - 0.9 * t) / 1.5)
                pp = cam.project((xw, yw, 0))
                if pp:
                    _b1_stamp(hdr, pp[0] / 2, pp[1] / 2, 5, _B3_BEAMCOL, 0.30 * wamp)
    return hdr, cam

def _b3_shotB(t):
    """Sentences 4-5: pull back into the droplet field; the scale
    of a cloud droplet against the wavelength; wavelength-blind."""
    u = _ss(t, 19.22, 23.5)
    cam = _cam_lerp(_B3_CAM_A, _B3_CAM_B, u)
    d = cam.rays()
    beams = [{"y": 0.0, "z": 0.0, "r": 0.55, "col": _B3_BEAMCOL, "I": 2.5, "sig": 0.52}]
    hero = {"c": (0.3, 0.0, 0.0), "r": 1.12, "tint": (0.84, 0.89, 0.98)}
    field = []
    fa = _ss(t, 20.0, 24.5)
    for sph in _B3_FIELD:
        s2 = _b3_drift(sph, t)
        s2["alpha"] = fa
        field.append(s2)
    depth, col = _b3_shade(cam.pos, d, [hero] + field, beams, 0.05, key=0.40)
    hdr = _b3_compose(cam.pos, d, depth, col, beams, 0.030, (0.05, 0.07, 0.11), 0.70,
                      far=26.0, steps=48)
    p0 = cam.project(hero["c"]); p1 = cam.project((hero["c"][0] + 1.0, 0, 0))
    if p0 and p1:
        ax = np.array([p1[0] - p0[0], p1[1] - p0[1]], np.float32)
        n = np.linalg.norm(ax) + 1e-6; ax = ax / n
        rp = max(6.0, 1.12 * n / 2.0)
        _lobe(hdr, p0[0] / 2, p0[1] / 2, ax[0], ax[1], rp * 3.6, rp * 0.45,
              _B3_BEAMCOL, 0.8)
    return hdr, cam

def _b3_shotC(t):
    """Sentence 6: red, green and blue beams meet the same droplets
    — identical phase function, identical throw, three colours."""
    cam = _Cam((0, 0.4, 10.6), (0, 0, 0), 50.0)
    d = cam.rays()
    cols = [(1.0, 0.16, 0.10), (0.25, 1.0, 0.35), (0.30, 0.50, 1.0)]
    beams = [{"y": yb, "z": 0.0, "r": 0.34, "col": c, "I": 2.9, "sig": 0.52}
             for yb, c in zip((1.05, 0.0, -1.05), cols)]
    drops = [_b3_drift(s, t, 0.03, 0.03) for s in _B3_ROWS]
    depth, col = _b3_shade(cam.pos, d, drops, beams, 0.04, key=0.18)
    hdr = _b3_compose(cam.pos, d, depth, col, beams, 0.020, (0.04, 0.05, 0.09), 0.70,
                      far=24.0, steps=48)
    for s, c in zip(drops, [cols[0], cols[0], cols[0], cols[1], cols[1], cols[1],
                            cols[2], cols[2], cols[2]]):
        p0 = cam.project(s["c"]); p1 = cam.project((s["c"][0] + 1.0, s["c"][1], s["c"][2]))
        if p0 and p1:
            ax = np.array([p1[0] - p0[0], p1[1] - p0[1]], np.float32)
            n = np.linalg.norm(ax) + 1e-6; ax = ax / n
            rp = max(5.0, s["r"] * n / 2.0)
            _lobe(hdr, p0[0] / 2, p0[1] / 2, ax[0], ax[1], rp * 3.4, rp * 0.44,
                  c, 0.75)
    return hdr, cam

def _b3_shotD(t):
    """Sentence 7: fog at ground level — a lit window and a street
    lamp wash out to grey-white as the fog thickens."""
    u = _ss(t, 43.5, 51.5)
    fog = 0.045 + 0.125 * u
    cam = _Cam((-5.5, -0.55, 6.8), (2.8, -0.2, -4.0), 50.0)
    d = cam.rays()
    lamp_pos = (3.1, 1.55, -3.4)
    lamp = (lamp_pos, (1.0, 0.76, 0.45), 15.0, 0.55)
    gdepth, gcol = _b3_ground(cam.pos, d, -2.0, [lamp])
    # lamp head (emissive sphere) + pole (dark quad facing camera)
    head = {"c": lamp_pos, "r": 0.15, "tint": (1.0, 0.76, 0.45)}
    sdepth, _sn, _si = _r3_spheres(cam.pos, d, [head])
    scol = np.zeros((RH, RW, 3), np.float32)
    scol = np.where((sdepth < 1e8)[..., None],
                    np.asarray((7.0, 4.6, 2.2), np.float32)[None, None, :], scol)
    depth = np.minimum(gdepth, sdepth)
    col = np.where((sdepth < gdepth)[..., None], scol, gcol)
    # window quad on a dark building face (z = -8)
    for (qx, qy, qw, qh, qcol) in ((5.4, 0.45, 1.7, 1.15, (3.4, 2.2, 1.0)),
                                   (0.4, 0.15, 1.3, 0.95, (2.6, 1.7, 0.8))):
        tq = ( -8.0 - cam.pos[2]) / np.where(np.abs(d[..., 2]) < 1e-6, 1e-6, d[..., 2])
        xq = cam.pos[0] + d[..., 0] * tq; yq = cam.pos[1] + d[..., 1] * tq
        lu = (xq - (qx - qw / 2)) / qw; lv = (yq - (qy - qh / 2)) / qh
        mq = (tq > 0.05) & (tq < depth) & (lu > 0) & (lu < 1) & (lv > 0) & (lv < 1)
        if mq.any():
            mull = ((np.abs(lu - 0.5) < 0.035) | (np.abs(lv - 0.5) < 0.045))
            qc = np.asarray(qcol, np.float32)[None, None, :] \
                * np.where(mull, 0.25, 1.0)[..., None]
            depth = np.where(mq, tq, depth)
            col = np.where(mq[..., None], qc, col)
    _a = 0.035 + 0.075 * u
    amb = (_a * 0.85, _a * 0.92, _a * 1.05)
    hdr = _b3_compose(cam.pos, d, depth, col, [], fog, amb, 0.4,
                      points=[lamp], far=34.0, steps=22)
    return hdr, cam

def _b3_shotE(t):
    """Sentence 8: three sizes of droplet on one beam — the forward
    lobe lengthens with the particle, the back-scatter stays weak."""
    cam = _Cam((0, 0.5, 10.2), (0, 0, 0), 50.0)
    d = cam.rays()
    beams = [{"y": 0.0, "z": 0.0, "r": 0.55, "col": _B3_BEAMCOL, "I": 2.5, "sig": 0.52}]
    drops = [{"c": (x, 0.0, 0.0), "r": r, "tint": (0.84, 0.89, 0.98)}
             for (x, r) in _B3_TRIO]
    depth, col = _b3_shade(cam.pos, d, drops, beams, 0.05, key=0.12)
    hdr = _b3_compose(cam.pos, d, depth, col, beams, 0.024, (0.05, 0.07, 0.11), 0.62,
                      far=26.0, steps=40)
    seq = _ss(t, 55.5, 57.5), _ss(t, 57.5, 59.5), _ss(t, 59.0, 61.0)
    for s, sq in zip(drops, seq):
        p0 = cam.project(s["c"]); p1 = cam.project((s["c"][0] + 1.0, 0, 0))
        if p0 and p1:
            ax = np.array([p1[0] - p0[0], p1[1] - p0[1]], np.float32)
            n = np.linalg.norm(ax) + 1e-6; ax = ax / n
            rp = max(5.0, s["r"] * n / 2.0)
            _lobe(hdr, p0[0] / 2, p0[1] / 2, ax[0], ax[1],
                  rp * (1.6 + 3.6 * s["r"]) * (0.55 + 0.45 * sq), rp * 0.46,
                  _B3_BEAMCOL, 0.55 + 0.5 * sq)
            # the weak backward throw, same for all three
            _lobe(hdr, p0[0] / 2, p0[1] / 2, -ax[0], -ax[1],
                  rp * 0.85, rp * 0.4, _B3_BEAMCOL, 0.20)
    return hdr, cam

def _b3_shotF(t):
    """Sentence 9: oncoming headlights in fog — two point sources
    whose light is thrown forward into the camera, blooming."""
    u = _ss(t, 61.91, 69.0)
    zh = -6.6 + 1.3 * u
    inten = 9.0 + 7.0 * u
    cam = _Cam((0, -0.35, 4.6), (0, -0.55, -6.0), 50.0)
    d = cam.rays()
    lights = [((-1.15, -0.72, zh), (1.0, 0.94, 0.82), inten, 0.78),
              ((1.15, -0.72, zh), (1.0, 0.94, 0.82), inten, 0.78)]
    gdepth, gcol = _b3_ground(cam.pos, d, -1.9, lights,
                              base=(0.006, 0.007, 0.011))
    heads = [{"c": lp, "r": 0.10, "tint": (1, 1, 1)} for (lp, _c, _i, _g) in lights]
    sdepth, _sn, _si = _r3_spheres(cam.pos, d, heads)
    scol = np.zeros((RH, RW, 3), np.float32)
    scol = np.where((sdepth < 1e8)[..., None],
                    np.asarray((46.0, 42.0, 34.0), np.float32)[None, None, :], scol)
    depth = np.minimum(gdepth, sdepth)
    col = np.where((sdepth < gdepth)[..., None], scol, gcol)
    hdr = _b3_compose(cam.pos, d, depth, col, [], 0.135, (0.030, 0.036, 0.052),
                      0.5, points=lights, far=30.0, steps=22)
    for (lp, _c, _i, _g) in lights:
        pp = cam.project(lp)
        if pp:
            _b1_stamp(hdr, pp[0] / 2, pp[1] / 2, 64, (1.0, 0.94, 0.82), 1.5 + 1.3 * u)
            _b1_stamp(hdr, pp[0] / 2, pp[1] / 2, 26, (1.0, 0.97, 0.9), 2.6 + 1.6 * u)
    return hdr, cam

def _b3_shotG(t):
    """Sentence 10: milk — a dense field of wavelength-size fat
    globules, every colour scattered alike, soft white throughout."""
    cam = _Cam((0, 0.3, 8.2), (0, 0.1, 0), 50.0)
    d = cam.rays()
    drops = [_b3_drift(s, t, 0.10, 0.08) for s in _B3_GLOB]
    depth, col = _b3_shade(cam.pos, d, drops,
                           [{"y": 0.3, "z": 0.0, "r": 3.2, "col": (1.0, 0.99, 0.96),
                             "I": 0.85, "sig": 0.0}], 0.42, rim_gain=0.5, key=0.15)
    hdr = _b3_compose(cam.pos, d, depth, col, [], 0.050,
                      (0.30, 0.29, 0.27), 0.3, far=26.0, steps=18)
    return hdr, cam

_B3_SHOTS = [(0.0, _b3_shotA), (19.22, _b3_shotB), (32.59, _b3_shotC),
             (42.56, _b3_shotD), (52.72, _b3_shotE), (61.91, _b3_shotF),
             (69.89, _b3_shotG)]

def _b3_render(t):
    starts = [s for (s, _f) in _B3_SHOTS]
    i = 0
    for k, s in enumerate(starts):
        if t >= s:
            i = k
    trans = 0.8 if i < 5 else 1.2
    if i + 1 < len(_B3_SHOTS) and t > starts[i + 1] - trans:
        u = clamp((t - (starts[i + 1] - trans)) / trans)
        h1, _c1 = _B3_SHOTS[i][1](t)
        h2, c2 = _B3_SHOTS[i + 1][1](t)
        return h1 * (1 - u) + h2 * u, c2
    return _B3_SHOTS[i][1](t)

def beat3(t):
    idx = 3
    hdr, cam = _b3_render(t)
    im = _r3_finish(hdr, exposure=1.12)
    dr = ImageDraw.Draw(im, "RGBA")
    # --- shot A overlays: the drawn wavelength + its bracket ---
    if t < 11.0:
        wa = _ss(t, 0.5, 1.6) * (1 - _ss(t, 8.6, 10.3))
        if wa > 0.01:
            r_now = 0.06 + 0.30 * _ss(t, 0.0, 2.22) + 0.62 * _ss(t, 2.22, 10.24) \
                + 0.14 * _ss(t, 10.24, 15.0)
            pts = []
            for k in range(60):
                xw = -6.2 + k * (0.3 - r_now - 0.2 + 6.2) / 59.0
                yw = 0.34 * math.sin(2 * math.pi * (xw - 0.9 * t) / 1.5)
                pp = cam.project((xw, yw, 0))
                if pp:
                    pts.append((pp[0], pp[1]))
            if len(pts) > 2:
                dr.line(pts, fill=(255, 240, 205, int(215 * wa)), width=3)
        ba = _ss(t, 3.0, 4.2) * (1 - _ss(t, 8.8, 10.0))
        if ba > 0.01:
            p1 = cam.project((0.3 - 0.75, -1.52, 0)); p2 = cam.project((0.3 + 0.75, -1.52, 0))
            p3 = cam.project((0.3, -1.86, 0))
            if p1 and p2 and p3:
                a = int(230 * ba)
                dr.line([(p1[0], p1[1]), (p2[0], p2[1])], fill=(172, 172, 168, a), width=2)
                for px in (p1, p2):
                    dr.line([(px[0], px[1] - 9), (px[0], px[1] + 9)],
                            fill=(172, 172, 168, a), width=2)
                text_a(im, (p3[0], p3[1]), "One Wavelength", F(FR, 20),
                       MUT, ba, anchor="mm")
    # --- shot B overlays: measured scale, droplet vs wavelength ---
    if 19.22 < t < 32.59:
        sa = _ss(t, 20.0, 21.4) * (1 - _ss(t, 26.2, 27.4))
        if sa > 0.01:
            r = 1.12
            yb = -(r + 0.45)
            p1 = cam.project((0.3 - r, yb, 0)); p2 = cam.project((0.3 + r, yb, 0))
            pl = cam.project((0.3, yb - 0.52, 0))
            if p1 and p2 and pl:
                a = int(235 * sa)
                dr.line([(p1[0], p1[1]), (p2[0], p2[1])], fill=(240, 240, 235, a), width=2)
                for px in (p1, p2):
                    dr.line([(px[0], px[1] - 9), (px[0], px[1] + 9)],
                            fill=(240, 240, 235, a), width=2)
                text_a(im, (pl[0], pl[1]), "Cloud Droplet — About 10 µm Across",
                       F(FB, 22), FG, sa, anchor="mm")
            yb2 = yb - 1.05
            lw = 2 * r * (0.5 / 10.0)
            q1 = cam.project((0.3 - lw / 2 - 0.55, yb2, 0))
            q2 = cam.project((0.3 + lw / 2 - 0.55, yb2, 0))
            q3 = cam.project((0.3 + lw / 2 - 0.30, yb2, 0))
            if q1 and q2 and q3:
                a = int(235 * sa)
                dr.line([(q1[0], q1[1]), (q2[0], q2[1])], fill=(172, 172, 168, a), width=2)
                for px in (q1, q2):
                    dr.line([(px[0], px[1] - 7), (px[0], px[1] + 7)],
                            fill=(172, 172, 168, a), width=2)
                dr.line([(q2[0], q2[1]), (q3[0] + 6, q3[1])],
                        fill=(172, 172, 168, a), width=1)
                text_a(im, (q3[0] + 12, q3[1]), "Visible Light — About 0.5 µm",
                       F(FR, 20), MUT, sa, anchor="lm")
    if frac(idx, t, 3, 4) > 0:
        chip(im, 70, 60, "Mie Scattering — 1908", ease(frac(idx, t, 3, 5)))
    if frac(idx, t, 6, 7) > 0:
        chip(im, 70, 610, "Every Color Scattered Alike: Clouds Are White", ease(frac(idx, t, 6, 8)), fill=(240, 240, 240))
    if frac(idx, t, 8, 9) > 0:
        chip(im, 760, 610, "More Light Thrown Forward", ease(frac(idx, t, 8, 10)), fill=GOLD)
    return im

# ------------------------------------------------------------------
# Beat 4 — The Sunset (true 3D: single-scattering Rayleigh
# atmosphere, three wavelength channels, terrain, lit clouds)
# ------------------------------------------------------------------
_B4_SIG = np.array([0.0048, 0.0094, 0.0209], np.float32)  # (r, g, b) ~ lambda^-4
_B4_H = 8.0
_B4_NOISE1D = None

def _b4_n1(x):
    """Smooth deterministic 1D noise in [0, 1] for the ridge line."""
    global _B4_NOISE1D
    if _B4_NOISE1D is None:
        rng = np.random.default_rng(4104)
        base = rng.random(97)
        base = np.convolve(np.concatenate([base[-4:], base, base[:4]]),
                           np.ones(5) / 5, mode="same")[4:-4]
        _B4_NOISE1D = base / base.max()
    return np.interp(np.mod(x, 96.0), np.arange(97), _B4_NOISE1D)

def _b4_terr(x, z):
    dz = -z
    # a saddle dips around the sun's azimuth so the disc can set
    # into it while the flanking ridges crest above the eye line
    ang = np.arctan2(x, np.maximum(dz, 0.001))
    valley = 0.32 + 0.68 * np.clip((np.abs(ang + 0.2716) - 0.12) / 0.45, 0, 1)
    rough = 0.82 + 0.36 * _b4_n1(x * 0.33 + 7.0)
    r1 = np.clip((dz - 14) / 32.0, 0, 1) ** 1.5 * 2.90 * (0.70 + 0.45 * _b4_n1(x * 0.045 + 3.7)) * valley * rough
    r2 = np.clip((dz - 7) / 17.0, 0, 1) ** 1.5 * 0.85 * (0.60 + 0.50 * _b4_n1(x * 0.09 + 11.0))
    r3 = np.clip((dz - 20) / 26.0, 0, 1) ** 1.5 * 0.80 * _b4_n1(x * 0.16 + 4.4) * (0.35 + 0.65 * valley)
    return r1 + r2 + r3

def _b4_elev(t):
    keys = [(0.0, 6.8), (4.13, 5.6), (13.52, 4.1), (17.5, 2.7),
            (21.8, 1.95), (26.0, 1.45), (31.61, 1.25), (39.7, 1.10)]
    if t <= keys[0][0]:
        return math.radians(keys[0][1])
    for (t0, e0), (t1, e1) in zip(keys, keys[1:]):
        if t <= t1:
            u = ease(clamp((t - t0) / (t1 - t0)))
            return math.radians(e0 + (e1 - e0) * u)
    return math.radians(keys[-1][1])

_B4_CLOUDS = [(-28.0, 10.5, -95.0, 46.0, 7.0, 0.13),
              (6.0, 13.0, -110.0, 60.0, 9.0, 0.40),
              (-52.0, 8.0, -85.0, 38.0, 6.0, 0.66),
              (24.0, 9.5, -90.0, 30.0, 5.5, 0.83)]
_B4_CTEX = None

def _b4_ctex(seed_u):
    """Soft billowy alpha texture for one cloud billboard."""
    global _B4_CTEX
    if _B4_CTEX is None:
        _B4_CTEX = {}
    if seed_u not in _B4_CTEX:
        nz = np.random.default_rng(int(seed_u * 1000) + 7).random((45, 150)).astype(np.float32)
        im = Image.fromarray((nz * 255).astype(np.uint8)).resize((300, 90), Image.BILINEAR) \
            .filter(ImageFilter.GaussianBlur(7))
        a = np.asarray(im, np.float32) / 255.0
        a = np.clip((a - 0.34) * 2.4, 0, 1)
        vv = np.clip(np.sin(np.linspace(0, np.pi, 90, dtype=np.float32)), 0, None)[:, None] ** 0.9
        uu = np.clip(np.sin(np.linspace(0, np.pi, 300, dtype=np.float32)), 0, None)[None, :] ** 0.5
        _B4_CTEX[seed_u] = (a * vv * uu).astype(np.float32)
    return _B4_CTEX[seed_u]

def _b4_frame(t):
    el = _b4_elev(t)
    az = math.radians(-19.0)
    S = np.array([math.sin(az) * math.cos(el), math.sin(el),
                  -math.cos(az) * math.cos(el)], np.float32)
    cam = _Cam((0, 1.7, 0), (S[0] * 10, 2.11, S[2] * 10), 55.0)
    org = cam.pos
    d = cam.rays()
    pf = min(1.0 / max(float(S[1]), 0.03), 30.0)
    pf_sun = 1.0 + (pf - 1.0) * 0.55  # Chapman-softened slant for sun paths
    pulse = _ss(t, 31.61, 33.4) * (1 - _ss(t, 34.2, 35.9))
    sun_gain = 1.7 * (1 + 0.22 * pulse)
    sig0 = _B4_SIG
    # --- terrain depth + shading (coarse pre-march on the ray) ---
    gdepth = np.full((RH, RW), 1e9, np.float32)
    steps_g = 30
    prev_t = np.zeros((RH, RW), np.float32)
    prev_c = np.full((RH, RW), 1e9, np.float32)
    for i in range(1, steps_g + 1):
        tt = float(1.5 + (i / steps_g) ** 1.35 * 110.0)
        P = org[None, None, :] + d * tt
        clr = (P[..., 1] - _b4_terr(P[..., 0], P[..., 2])).astype(np.float32)
        first = (clr < 0) & (gdepth > 1e8) & (prev_c < 1e8)
        if first.any():
            f = prev_c / np.maximum(prev_c - clr, 1e-6)
            gdepth = np.where(first, prev_t + f * (tt - prev_t), gdepth)
        prev_t = np.full((RH, RW), tt, np.float32)
        prev_c = clr
    # bisection refinement on the hit columns for a smooth crest
    hit = gdepth < 1e8
    if hit.any():
        lo = np.maximum(gdepth - 9.0, np.float32(0.5))
        hi = gdepth.copy()
        for _ in range(5):
            mid = (lo + hi) / 2
            P = org[None, None, :] + d * mid[..., None]
            cc2 = (P[..., 1] - _b4_terr(P[..., 0], P[..., 2])).astype(np.float32)
            below = cc2 < 0
            hi = np.where(hit & below, mid, hi)
            lo = np.where(hit & ~below, mid, lo)
        gdepth = np.where(hit, (lo + hi) / 2, gdepth)
    # ground radiance: twilight ambient + warm wash toward the sun,
    # broken up by a slow ground-tone variation so it reads as land
    azd = np.arctan2(d[..., 0], -d[..., 2])
    prox = np.exp(-(((azd - az) / 0.55) ** 2))
    gdepth_c = np.where(gdepth > 1e8, 60.0, gdepth)
    gx = org[0] + d[..., 0] * gdepth_c; gz = org[2] + d[..., 2] * gdepth_c
    gvar = (0.55 + 0.55 * _b4_n1(gx * 0.31 + gz * 0.17 + 2.0)) \
        * (0.70 + 0.45 * _b4_n1(gx * 0.05 - gz * 0.43 + 9.0))
    gcol = (np.asarray((0.016, 0.022, 0.042), np.float32)[None, None, :]
            + np.asarray((0.075, 0.028, 0.006), np.float32)[None, None, :]
            * prox[..., None] * (0.35 + 0.65 * np.exp(-gdepth_c / 45.0))[..., None]) \
        * gvar[..., None]
    gcol = gcol.astype(np.float32)
    # --- sun disc: its colour is the FULL slant-path extinction
    # exp(-sigma * column), evaluated directly; it sits just in
    # front of the camera in depth so the march only adds the
    # near aureole in front of it ---
    mu = d @ S
    disc_m = (mu > math.cos(0.020)) & (gdepth > 1e8)
    pf_raw = 1.0 / max(float(S[1]), 0.012)
    pf_disc = 1.0 + (pf_raw - 1.0) * 0.55
    tau_disc = sig0 * np.float32(6.47 * pf_disc * 1.5)
    disc_col = (7.0 * (1 + 0.15 * pulse)) * np.exp(-tau_disc)
    surf_depth = np.where(disc_m, np.float32(6.0), gdepth)
    surf_col = np.where(disc_m[..., None],
                        disc_col[None, None, :].astype(np.float32), gcol)
    # --- atmosphere march ---
    def density(P):
        rho = np.exp(-np.clip(P[..., 1], 0, None) / _B4_H)
        return rho[..., None] * sig0[None, None, :]
    def source(P, dd, sig):
        mu2 = dd @ S
        # Rayleigh phase + a mild aerosol forward lobe (sunset dust)
        ph = 0.75 * (1.0 + mu2 * mu2) * (1.0 + 1.15 * np.clip(mu2, 0, 1) ** 8)
        tau_sun = sig * np.float32(_B4_H * pf_sun)
        t_sun = np.exp(-tau_sun)
        return sig * ph[..., None] * t_sun * sun_gain
    L, T = _r3_march(org, d, surf_depth, density, source, far=170.0, steps=64,
                     power=2.1)
    hdr = L + T * surf_col
    # --- clouds: lit billboards composited in HDR, screen-space ---
    rho_c = math.exp(-5.8 / _B4_H)
    for (cx, cy, cz, cw, chh, seed_u) in sorted(_B4_CLOUDS, key=lambda c: c[2]):
        dist_c = abs(cz - org[2])
        tau_view = sig0 * rho_c * dist_c
        t_view = np.exp(-tau_view)
        tau_sun_c = sig0 * (math.exp(-cy / _B4_H) * _B4_H * pf_sun)
        lit = np.exp(-tau_sun_c) * 1.6 + np.asarray((0.10, 0.12, 0.20), np.float32)
        pc = cam.project((cx, cy, cz))
        pr = cam.project((cx + cw / 2, cy, cz))
        pt = cam.project((cx, cy + chh / 2, cz))
        if pc is None or pr is None or pt is None:
            continue
        hx = abs(pr[0] - pc[0]) / 2; hy = abs(pt[1] - pc[1]) / 2
        bw, bh = max(4, int(2 * hx)), max(4, int(2 * hy))
        tex = _b4_ctex(seed_u)
        texr = np.asarray(Image.fromarray((tex * 255).astype(np.uint8))
                          .resize((bw, bh), Image.BILINEAR), np.float32) / 255.0
        x0 = int(pc[0] / 2 - bw / 2); y0 = int(pc[1] / 2 - bh / 2)
        xs0, ys0 = max(0, x0), max(0, y0)
        xs1, ys1 = min(RW, x0 + bw), min(RH, y0 + bh)
        if xs1 <= xs0 or ys1 <= ys0:
            continue
        a = (texr[ys0 - y0:ys1 - y0, xs0 - x0:xs1 - x0] * 0.66)[..., None]
        hdr[ys0:ys1, xs0:xs1] = hdr[ys0:ys1, xs0:xs1] * (1 - a) \
            + (lit * t_view)[None, None, :] * a
    # halation around the disc, in the disc's own extinguished
    # colour, occluded by the terrain silhouette
    sp = cam.project(org + S * 100.0)
    if sp is not None:
        gc = tuple(float(c) for c in disc_col)
        mask = (gdepth > 1e8).astype(np.float32)
        mask = np.asarray(Image.fromarray((mask * 255).astype(np.uint8))
                          .filter(ImageFilter.GaussianBlur(3)), np.float32) / 255.0
        glow = np.zeros((RH, RW, 3), np.float32)
        _b1_stamp(glow, sp[0] / 2, sp[1] / 2, 95, gc, 0.13)
        _b1_stamp(glow, sp[0] / 2, sp[1] / 2, 38, gc, 0.28)
        hdr += glow * mask[..., None]
    return hdr

def beat4(t):
    idx = 4
    hdr = _b4_frame(t)
    im = _r3_finish(hdr, exposure=0.92)
    if frac(idx, t, 3, 4) > 0:
        chip(im, 70, 60, "The Direct Beam, Filtered by Subtraction", ease(frac(idx, t, 3, 4)), fill=ORANGE)
    if frac(idx, t, 4, 5) > 0:
        # M3/M4 (text-fix 2026-12-27): the in-clip chip above
        # (box y 60-106, drawn from sentence 3, persists the whole
        # beat — not the 2.9 s build pill) sat on this line's ink
        # at cy 120 (106.5-133.5). cy 150 puts ink at
        # 136.5-163.5: 30.5 px clear of the chip box.
        band(im, 150, "One Beam, Two Fates — Both of Them Scattering", ease(frac(idx, t, 4, 5)), size=27)
    if frac(idx, t, 5, 6) > 0:
        band(im, 665, "Scattering Does Not Destroy Light — It Moves It", ease(frac(idx, t, 5, 6)), size=28)
    return im

if __name__ == "__main__":
    import sys
    want = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4]
    for i, fn in [(1, beat1), (2, beat2), (3, beat3), (4, beat4)]:
        if i in want:
            render(i, fn)
    print("SCATTERING CLIPS DONE")
