#!/usr/bin/env python3
"""Polarization — beat clips (landscape 1280x720), 30 fps.

Dec 26, 2026 trim + visual pass (owner: cut ~2 min, focus on what
polarizers are FOR, nicer animation, no front-running the Screens
section). Narration is now 4 beats / 25 sentences / 540 words
(806 words before). Visual accounting:

Beat 1 REBUILT — swing + definition kept; the unpolarized star now
churns; the gate beat is a traveling-ray treatment (rays stream at
the gate, aligned ones pass and emerge cyan, the rest are absorbed —
"about half gets through" made visible); the Malus beat's second
gate now rotates to crossed and STOPS, and its beam is drawn at
cos^2 brightness (RGB mix — alpha over near-black read as a grey
disc), so crossed means drawn darkness, not a black disc.
Beat 2 REBUILT — the flat right-half x0.55 treatment is gone. The
gate is now luminance-keyed specular attenuation computed from the
plate itself: during the closing sentences the gate axis (drawn on
an indicator ring) sweeps from horizontal to vertical and the water
glare dies by Malus transmission while the scene passes at its usual
half-ish gain. The three caption bands no longer stack (the shipped
cut drew overlapping band lines for the beat's last 20 s).
Beat 3 REBUILT — same keyed attenuation, driven by the filter ring's
own angle: the ring turns, the glare dies by cos^2, the bay goes
transparent. Sky band and circular-polarizer chip kept (chip
re-anchored to the surviving sentence).
Beat 4 REBUILT — 59-word self-contained LCD coda (was a 196-word
Screens-section lecture). Phone plate, then the drawn crossed-gate
stack with re-spaced labels (the shipped stack overlapped
"Liquid crystal" and "Polarizer — crossed"), twist glyphs, lit
beam, untwist fade, and the closing line on screen.

Anchors are sentence onsets read from timings.json (ASR timings
of the Dec 26, 2026 re-records); chips fire on word onsets from
the same file.
"""
import json, math, os, subprocess, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

W, H, FPS = 1280, 720, 30
BG = (12, 12, 16)
INK = (240, 240, 235)
MUT = (172, 172, 168)
CYAN = (90, 200, 255)
GOLD = (255, 214, 90)
ATEMPO = 0.92
# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.19, 2: 0.14, 3: 0.21}

TIMINGS = json.load(open(os.path.join(HERE, "timings.json")))


def _font(name):
    """Bundled copy first (identical bytes on the VM and the
    Mac, so text renders the same on both), then the system
    DejaVu location."""
    for cand in (os.path.join(HERE, "fonts", name),
                 f"/usr/share/fonts/truetype/dejavu/{name}"):
        if os.path.exists(cand):
            return cand
    return f"/usr/share/fonts/truetype/dejavu/{name}"


FB = _font("DejaVuSans-Bold.ttf")
FR = _font("DejaVuSans.ttf")


def F(p, s):
    return ImageFont.truetype(p, s)


_ANCH = {}


def anchors(beat):
    """Sentence onsets (fitted seconds) of beat (1-based)."""
    if beat not in _ANCH:
        _ANCH[beat] = [s["start"] for s in TIMINGS["beats"][beat - 1]["sentences"]]
    return _ANCH[beat]


def word_start(beat, sent, word):
    """Fitted-audio onset (s) of word `word` of sentence `sent`
    (0-based) of `beat` (1-based), from timings.json."""
    return TIMINGS["beats"][beat - 1]["sentences"][sent]["word_starts"][word]


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def fade(t, t0, d=0.8):
    return ease((t - t0) / d)


def text_c(d, cx, y, s, font, fill):
    w = d.textlength(s, font=font)
    d.text((cx - w / 2, y), s, font=font, fill=fill)


def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))


def blend_paste(base, layer):
    base.paste(Image.alpha_composite(base.convert("RGBA"), layer).convert("RGB"), (0, 0))


def chip(d, box, title, sub):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=14, fill=(16, 22, 34))
    d.rounded_rectangle(box, radius=14, outline=GOLD, width=2)
    d.rectangle([x0, y0 + 10, x0 + 5, y1 - 10], fill=GOLD)
    d.text((x0 + 24, y0 + 14), title, font=F(FB, 27), fill=INK)
    d.text((x0 + 24, y0 + 54), sub, font=F(FR, 21), fill=MUT)


def band_draw(img, t, t0, s):
    """One bottom caption line, fading in at t0. Callers draw at
    most ONE band per frame (the Dec 20 cut stacked them).
    Dec 27, 2026: shrink-to-fit — a line wider than the frame was
    CLIPPED at both edges (beat 3's sky line, owner-flagged); the
    font now steps down until the line fits with margins."""
    a = fade(t, t0, 0.7)
    if a <= 0:
        return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.rectangle([0, 596, W, 664], fill=(5, 8, 14, int(165 * a)))
    size = 26
    fnt = F(FB, size)
    while od.textlength(s, font=fnt) > W - 90 and size > 18:
        size -= 1
        fnt = F(FB, size)
    w = od.textlength(s, font=fnt)
    od.text(((W - w) / 2, 616 + (26 - size) // 2), s, font=fnt,
            fill=(232, 238, 248, int(255 * a)))
    img.paste(Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB"), (0, 0))


def top_band(img):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.rectangle([0, 0, W, 84], fill=(5, 8, 14, 150))
    img.paste(Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB"), (0, 0))


# ------------------------------------------------------------- plates
# Generated cinematic plates live in clips/ (plate-glare.mp4,
# plate-lcd.mp4; 1280x720, 24 fps, 10 s) and are read through the
# sequential PlateReader; beats sample them ping-ponged so there
# is no loop join. (Machinery carried over from the Dec 20, 2026
# make_clips.py unchanged.)
class PlateReader:
    """Sequential frame source for one plate clip.

    The render loop asks for frames in increasing source-time order,
    so frames are streamed from an ffmpeg rawvideo pipe and only ever
    read forward. From `tail_from` seconds on, every frame read is
    also cached in memory: looped / ping-ponged tails jump back
    inside that window, and the cache serves those jumps (a pipe
    cannot rewind). Asking for a time before the stream head, outside
    the cache, restarts the pipe.
    """

    def __init__(self, path, tail_from=None):
        self.path = path
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=avg_frame_rate,width,height",
             "-show_entries", "format=duration", "-of", "json", path],
            capture_output=True, text=True)
        info = json.loads(out.stdout)
        st = info["streams"][0]
        self.w, self.h = int(st["width"]), int(st["height"])
        try:
            num, den = st["avg_frame_rate"].split("/")
            self.fps = float(num) / float(den)
        except Exception:
            self.fps = 24.0
        if not (1.0 < self.fps < 120.0):
            self.fps = 24.0
        self.n = max(1, int(round(float(info["format"]["duration"])
                                  * self.fps)))
        self.tail_idx = None if tail_from is None \
            else int(round(tail_from * self.fps))
        self.cache = {}
        self.proc = None
        self.next_idx = 0
        self.cur_idx = -1
        self.cur_img = None

    def _start(self):
        if self.proc is not None:
            try:
                self.proc.kill()
            except Exception:
                pass
        self.proc = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-i", self.path, "-f", "rawvideo",
             "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.next_idx = 0
        self.cur_idx = -1
        self.cur_img = None

    def _read_next(self):
        raw = self.proc.stdout.read(self.w * self.h * 3)
        if len(raw) < self.w * self.h * 3:
            return None
        img = Image.frombytes("RGB", (self.w, self.h), raw)
        idx = self.next_idx
        self.next_idx += 1
        self.cur_idx, self.cur_img = idx, img
        if self.tail_idx is not None and idx >= self.tail_idx:
            self.cache[idx] = img
        return img

    def frame(self, src_t):
        idx = max(0, min(self.n - 1, int(round(src_t * self.fps))))
        if idx in self.cache:
            return self.cache[idx]
        if idx == self.cur_idx:
            return self.cur_img
        if self.proc is None or idx < self.next_idx:
            self._start()
        while self.next_idx <= idx:
            if self._read_next() is None:
                break
        return self.cur_img


_PLATES = {}


def _plate(name, tail_from=None):
    if name not in _PLATES:
        _PLATES[name] = PlateReader(os.path.join(HERE, "clips", name),
                                    tail_from)
    return _PLATES[name]


def _pingpong(t, rate):
    u = (t * rate) % 20.0
    return u if u <= 10.0 else 20.0 - u


def _plate_frame(name, t):
    return _plate(name, tail_from=0.0).frame(_pingpong(t, 0.45)).copy()


# ------------------------------------------- computed glare treatment
def _ss(u):
    u = np.clip(u, 0.0, 1.0)
    return u * u * (3.0 - 2.0 * u)


def _spec_key(arr):
    """Specular key of a plate frame (float 0..1): bright,
    low-saturation pixels below the horizon — the water glitter.
    Sky and clouds sit above the falloff and are never keyed."""
    lum = arr @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    mx = arr.max(axis=2)
    mn = arr.min(axis=2)
    sat = (mx - mn) / np.maximum(mx, 1e-4)
    key = _ss((lum - 0.55) / 0.35) * _ss((0.55 - sat) / 0.35)
    prof = _ss((np.arange(H, dtype=np.float32) - 330.0) / 100.0)
    return (key * prof[:, None]).astype(np.float32)


def _gate_treatment(base_img, trans, scene_gain=0.88):
    """Malus made visible. The plate is split into a diffuse body
    (heavy blur — the water under the sparkle) and a specular
    excess (what rises above it — the glare). The gate scales the
    specular excess by its Malus transmission for horizontally
    polarized light (8% residual when crossed: 'blocked almost
    entirely'), so the glitter collapses back into the water body
    instead of leaving black holes where the glints were. The
    rest of the scene passes at scene_gain throughout."""
    img = base_img.convert("RGB")
    arr = np.asarray(img).astype(np.float32) / 255.0
    key = _spec_key(arr)
    diffuse = np.asarray(
        img.filter(ImageFilter.GaussianBlur(40))).astype(np.float32) / 255.0
    spec = np.clip(arr - diffuse, 0.0, None)
    treated = diffuse * (0.38 + 0.62 * trans) + spec * (0.08 + 0.92 * trans)
    out = arr * (1.0 - key[..., None]) + treated * key[..., None]
    out = np.clip(out * scene_gain, 0.0, 1.0)
    return Image.fromarray((out * 255.0).astype(np.uint8), "RGB")


def _axis_ring(d, cx, cy, r, axis_deg, alpha=1.0):
    """Gate-axis indicator: dashed horizontal = the glare's swing
    direction (fixed); gold line = the gate axis."""
    a = max(0.0, min(1.0, alpha))
    col_ring = tuple(int(c * a) for c in (200, 210, 225))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col_ring, width=3)
    for k in range(9):  # dashed horizontal reference
        x = cx - r + 6 + k * (2 * r - 12) / 9.0
        d.line([x, cy, x + (2 * r - 12) / 18.0, cy],
               fill=tuple(int(c * a) for c in (140, 150, 165)), width=2)
    th = math.radians(axis_deg)
    dx, dy = math.cos(th) * (r - 8), -math.sin(th) * (r - 8)
    gold = tuple(int(c * a) for c in GOLD)
    d.line([cx - dx, cy - dy, cx + dx, cy + dy], fill=gold, width=5)


# ------------------------------------------------------------------
def seg_dur(beat):
    a = os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", a], capture_output=True, text=True).stdout
    return float(out.strip()) / ATEMPO + TAIL_PAD.get(beat, 0.0)


def wave(d, cx, cy, length, ang_deg, amp, color, width=5, phase=0.0, cycles=2.2):
    pts = []
    th = math.radians(ang_deg)
    ux, uy = math.cos(th), math.sin(th)
    px, py = -uy, ux
    for i in range(41):
        u = i / 40.0
        off = math.sin(u * cycles * 2 * math.pi + phase) * amp
        pts.append((cx + (u - 0.5) * length * ux + off * px,
                    cy + (u - 0.5) * length * uy + off * py))
    d.line(pts, fill=color, width=width, joint="curve")


# --------------------------------------- Dec 27, 2026: 3D opening
# Owner: "Polarizing episode needs opening 3d animation." Beat 1's
# first window (S0–S1, t < A[2]) is now ONE continuous 3D shot,
# built like the scattering engine (numpy field, pinhole camera,
# HDR glow buffer + tonemap): a real beam whose electric field
# oscillates in EVERY transverse plane — each station's vector
# churns — travels into a physical wire-grille polarizer slab;
# inside the slab the off-axis (Z) component is absorbed and the
# surviving vertical projection settles into one clean cyan
# plane wave (amplitude 0.74 — about half the light).
# Title/chapter text as scripted; the title now fades out before
# the Polarization chip fades in (the flat cut overlapped them,
# owner-flagged), and the bottom caption is gated to the window's
# second half, where the emerging swing does stand vertical.
_OX = np.arange(-6.0, 6.21, 0.09)          # beam stations (world x)
_rng = np.random.default_rng(20261227)
_OTH = np.cumsum(_rng.normal(0.0, 0.30, len(_OX)))
_OTH = np.convolve(_OTH, np.ones(9) / 9.0, mode="same")
_O_SLAB0, _O_SLAB1 = 1.32, 1.88            # polarizer slab x-range
_O_K, _O_OM, _O_AMP = 4.65, 10.2, 0.88
# Static pieces, built once (the per-frame full-res blurs of the
# first draft cost ~5 s/frame): the background gradient and a
# radial halo sprite pasted behind the slab.
_yy = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
_O_BG = np.repeat(
    (np.array([11, 11, 17], np.float32) * (1 - _yy)
     + np.array([5, 5, 9], np.float32) * _yy)[:, None, :], W, axis=1)
_hy, _hx = np.mgrid[-300:300, -330:330]
_hr = np.clip(1.0 - np.sqrt((_hx / 330.0) ** 2 + (_hy / 300.0) ** 2),
              0.0, 1.0) ** 2
_O_HALO = np.zeros((600, 660, 4), np.uint8)
_O_HALO[..., 0], _O_HALO[..., 1], _O_HALO[..., 2] = 52, 72, 116
_O_HALO[..., 3] = (_hr * 255).astype(np.uint8)
_O_HALO = Image.fromarray(_O_HALO, "RGBA")


def _o_cam(t, t_end):
    u = ease(t / max(t_end, 1e-6))
    az = math.radians(-33.0 + 16.0 * u)
    el = math.radians(15.0 - 5.5 * u)
    dist = 13.0 - 1.4 * u
    tgt = np.array([0.0, 0.0, 0.0])
    pos = tgt + dist * np.array([math.cos(el) * math.sin(az),
                                 math.sin(el),
                                 math.cos(el) * math.cos(az)])
    fwd = tgt - pos
    fwd = fwd / np.linalg.norm(fwd)
    right = np.cross(fwd, np.array([0.0, 1.0, 0.0]))
    right = right / np.linalg.norm(right)
    up = np.cross(right, fwd)
    foc = (H / 2.0) / math.tan(math.radians(22.5))

    def proj(P):
        P = np.atleast_2d(np.asarray(P, dtype=np.float64))
        v = P - pos
        zc = v @ fwd
        zc = np.maximum(zc, 0.1)
        sx = W / 2.0 + foc * (v @ right) / zc
        sy = H / 2.0 - foc * (v @ up) / zc
        return sx, sy, zc

    return proj


def _o_fade_paste(img, layer, alpha):
    if alpha <= 0:
        return
    if alpha < 1.0:
        a = layer.split()[3].point(lambda v: int(v * alpha))
        layer.putalpha(a)
    img.paste(Image.alpha_composite(img.convert("RGBA"), layer)
              .convert("RGB"), (0, 0))


def _o_quad(d, proj, pts, fill):
    sx, sy, _ = proj(np.array(pts, dtype=np.float64))
    d.polygon(list(zip(sx.tolist(), sy.tolist())), fill=fill)


def opening3d(t, A):
    t_end = A[2]
    proj = _o_cam(t, t_end)
    # ---- background: dark gradient + a cool halo behind the slab
    img = Image.fromarray(_O_BG.astype(np.uint8), "RGB")
    sx, sy, _ = proj(np.array([[1.6, 0.0, 0.0]]))
    halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    halo.paste(_O_HALO, (int(sx[0]) - 330, int(sy[0]) - 300))
    _o_fade_paste(img, halo, 0.38)

    # ---- the field: per-station E vector, churning planes
    ph = _O_K * _OX - _O_OM * t
    amp = np.cos(ph)
    theta = _OTH + 0.45 * np.sin(0.9 * t + 0.9 * _OX) \
        + 0.28 * np.sin(2.3 * t - 0.5 * _OX)
    ey = amp * np.cos(theta)
    ez = amp * np.sin(theta)
    s = np.clip((_OX - _O_SLAB0) / (_O_SLAB1 - _O_SLAB0), 0.0, 1.0)
    s = s * s * (3 - 2 * s)
    inside = _OX > _O_SLAB0
    ez = np.where(inside, ez * (1 - 0.96 * s), ez)
    # Inside the grille the surviving projection settles into the
    # clean single-plane wave the episode draws from here on:
    # same phase, amplitude 0.74 (intensity ~0.55 — "about half
    # gets through").
    ey = np.where(inside, ey * (1 - 0.16 * s) * (1 - s)
                  + 0.74 * amp * s, ey)
    env = np.clip((_OX + 6.0) / 0.9, 0.0, 1.0) \
        * np.clip((6.35 - _OX) / 0.7, 0.0, 1.0)
    ey, ez = ey * env, ez * env
    fadein = ease(t / 0.7)

    d = ImageDraw.Draw(img)
    # ---- slab body: translucent entrance/exit faces + frame rails
    A4 = 1.28
    _o_quad(d, proj, [[_O_SLAB0, -A4, -A4], [_O_SLAB0, A4, -A4],
                      [_O_SLAB0, A4, A4], [_O_SLAB0, -A4, A4]],
            (26, 34, 52))
    _o_quad(d, proj, [[_O_SLAB1, -A4, -A4], [_O_SLAB1, A4, -A4],
                      [_O_SLAB1, A4, A4], [_O_SLAB1, -A4, A4]],
            (18, 24, 40))
    rail = (96, 108, 130)
    for sgn in (-1, 1):
        _o_quad(d, proj, [[_O_SLAB0, sgn * 1.36, -1.42],
                          [_O_SLAB1, sgn * 1.36, -1.42],
                          [_O_SLAB1, sgn * 1.36, 1.42],
                          [_O_SLAB0, sgn * 1.36, 1.42]], rail)
        _o_quad(d, proj, [[_O_SLAB0, -1.42, sgn * 1.36],
                          [_O_SLAB1, -1.42, sgn * 1.36],
                          [_O_SLAB1, 1.42, sgn * 1.36],
                          [_O_SLAB0, 1.42, sgn * 1.36]], rail)

    # ---- glow layer: beam core, tip trace, field vectors
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    warm = np.array([255, 205, 120], np.float32)
    cool = np.array([165, 224, 255], np.float32)

    def seg_col(x):
        u = np.clip((x - 0.9) / 1.8, 0.0, 1.0)
        return tuple(int(c) for c in (warm * (1 - u) + cool * u))

    tip = np.stack([_OX, ey * _O_AMP, ez * _O_AMP], axis=1)
    sx, sy, zc = proj(tip)
    dep = np.clip(11.0 / zc, 0.55, 1.15)
    # beam core along the axis
    axs, asy, azc = proj(np.stack([_OX, np.zeros_like(_OX),
                                   np.zeros_like(_OX)], axis=1))
    for i in range(len(_OX) - 1):
        gd.line([axs[i], asy[i], axs[i + 1], asy[i + 1]],
                fill=tuple(int(c * 0.20 * dep[i]) for c in seg_col(_OX[i])),
                width=9)
    # field vectors every 5th station
    base = np.stack([_OX, np.zeros_like(_OX), np.zeros_like(_OX)], axis=1)
    bsx, bsy, _ = proj(base)
    for i in range(0, len(_OX), 5):
        g = abs(amp[i]) * dep[i] * fadein
        if g < 0.05:
            continue
        gd.line([bsx[i], bsy[i], sx[i], sy[i]],
                fill=tuple(int(c * g) for c in seg_col(_OX[i])), width=3)
    # the tip trace — the wave itself
    for i in range(len(_OX) - 1):
        g = (0.35 + 0.65 * max(abs(amp[i]), abs(amp[i + 1]))) \
            * dep[i] * fadein
        gd.line([sx[i], sy[i], sx[i + 1], sy[i + 1]],
                fill=tuple(int(c * g) for c in seg_col(_OX[i])), width=4)
    # source aperture at the left
    px, py, pz = proj(np.array([[-6.15, 0.0, 0.0]]))
    r = int(20 * 11.0 / pz[0])
    gd.ellipse([px[0] - r * 1.7, py[0] - r * 1.7,
                px[0] + r * 1.7, py[0] + r * 1.7],
               fill=(70, 58, 30))
    gd.ellipse([px[0] - r, py[0] - r, px[0] + r, py[0] + r],
               fill=(255, 226, 160))
    # Composite at half resolution (the full-res float adds cost
    # ~1 s/frame on this machine); the crisp pass, bars and text
    # are drawn afterwards at full resolution.
    base_h = np.asarray(img.resize((W // 2, H // 2), Image.BILINEAR)) \
        .astype(np.float32)
    glow_h = np.asarray(glow.resize((W // 2, H // 2), Image.BILINEAR)) \
        .astype(np.float32)
    glow_b = np.asarray(glow.resize((W // 2, H // 2), Image.BILINEAR)
                        .filter(ImageFilter.GaussianBlur(5))) \
        .astype(np.float32)
    glow_s = np.asarray(glow.resize((W // 2, H // 2), Image.BILINEAR)
                        .filter(ImageFilter.GaussianBlur(14))) \
        .astype(np.float32)
    arr = base_h + glow_h * 0.85 + glow_b * 0.55 + glow_s * 0.30
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB") \
        .resize((W, H), Image.BILINEAR)
    d = ImageDraw.Draw(img)
    # crisp core pass over the bloom
    for i in range(len(_OX) - 1):
        g = (0.45 + 0.55 * max(abs(amp[i]), abs(amp[i + 1]))) \
            * dep[i] * fadein
        d.line([sx[i], sy[i], sx[i + 1], sy[i + 1]],
               fill=tuple(int(c * g) for c in seg_col(_OX[i])), width=2)

    # ---- grille bars OVER the glow: thin vertical wires, z-spaced
    for zb in np.arange(-1.10, 1.11, 0.22):
        _o_quad(d, proj, [[_O_SLAB0, -1.18, zb - 0.028],
                          [_O_SLAB1, -1.18, zb - 0.028],
                          [_O_SLAB1, 1.18, zb - 0.028],
                          [_O_SLAB0, 1.18, zb - 0.028]], (52, 62, 80))
        _o_quad(d, proj, [[_O_SLAB0, -1.18, zb + 0.028],
                          [_O_SLAB1, -1.18, zb + 0.028],
                          [_O_SLAB1, 1.18, zb + 0.028],
                          [_O_SLAB0, 1.18, zb + 0.028]], (112, 124, 148))
        _o_quad(d, proj, [[_O_SLAB1, -1.18, zb - 0.028],
                          [_O_SLAB1, 1.18, zb - 0.028],
                          [_O_SLAB1, 1.18, zb + 0.028],
                          [_O_SLAB1, -1.18, zb + 0.028]], (158, 172, 194))
        _o_quad(d, proj, [[_O_SLAB0, 1.18, zb - 0.028],
                          [_O_SLAB1, 1.18, zb - 0.028],
                          [_O_SLAB1, 1.18, zb + 0.028],
                          [_O_SLAB0, 1.18, zb + 0.028]], (96, 108, 130))

    # ---- scripted text: title (out before the chip), caption, chip
    a_title = fade(t, 0.8, 0.8) * (1.0 - fade(t, 11.0, 0.8))
    if a_title > 0.01:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        text_c(ld, 640, 92, "A light wave swings as it travels",
               F(FB, 34), INK + (255,))
        _o_fade_paste(img, lay, a_title)
        d = ImageDraw.Draw(img)
    a_cap = fade(t, 9.2, 0.8)
    if a_cap > 0.01:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        text_c(ld, 640, 620, "The swing stands vertical in this drawing",
               F(FR, 22), MUT + (255,))
        _o_fade_paste(img, lay, a_cap)
        d = ImageDraw.Draw(img)
    if t >= word_start(1, 1, 7):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        chip(ld, (840, 120, 1210, 208), "Polarization",
             "Which way the wave swings")
        _o_fade_paste(img, lay, fade(t, word_start(1, 1, 7), 0.5))
    return img


# ------------------------------------------------------------------
def beat1(t, A):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    f_t = F(FB, 34)
    f_lab = F(FB, 25)
    f_sm = F(FR, 22)
    ph = t * 2.2
    if t < A[2]:
        # S0–S1: the Dec 27, 2026 3D opening (see opening3d).
        return opening3d(t, A)
    elif t < A[3]:
        # S2: unpolarized light — every direction at once, and
        # the directions churn from instant to instant.
        text_c(d, 640, 92, "Ordinary light swings every way at once", f_t, INK)
        cx, cy = 640, 350
        for k in range(12):
            ang = k * 30 + 16 * math.sin(t * 1.7 + k * 1.3)
            th = math.radians(ang)
            dx, dy = math.sin(th) * 150, math.cos(th) * 150
            d.line([cx - dx, cy - dy, cx + dx, cy + dy],
                   fill=(150, 168, 196), width=4)
        for gx, gy, seed in ((180, 180, 0.7), (1100, 180, 2.1),
                             (180, 540, 4.0), (1100, 540, 5.3)):
            for k in range(6):
                ang = k * 60 + seed * 40 + 22 * math.sin(t * 2.3 + seed + k)
                th = math.radians(ang)
                dx, dy = math.sin(th) * 26, math.cos(th) * 26
                d.line([gx - dx, gy - dy, gx + dx, gy + dy],
                       fill=(110, 128, 152), width=4)
        text_c(d, 640, 620,
               "Sunlight, lamplight — no direction preferred", f_sm, MUT)
    elif t < A[6]:
        # S3–S5: the gate — a stream of swings travels at the
        # bars; aligned swings pass and emerge vertical (cyan),
        # the rest fade into the bars. About half gets through.
        text_c(d, 640, 92, "The polarizer — a gate for swings", f_t, INK)
        for i in range(7):
            x = 590 + i * 18
            d.line([x, 190, x, 530], fill=(170, 182, 200), width=7)
        angles = [0, 55, 0, -30, 0, 70, 0, -45, 0, 20]
        lanes = [300, 360, 420, 330, 390, 270]
        spawn0, dt_spawn, speed = A[3] + 0.1, 0.62, 150.0
        k = 0
        while spawn0 + k * dt_spawn < t:
            age = t - (spawn0 + k * dt_spawn)
            x = 110 + age * speed
            phi = angles[k % len(angles)]
            y = lanes[k % len(lanes)]
            aligned = abs(phi) <= 10
            wob = 5 * math.sin(t * 3.0 + k * 1.7)
            if x < 582:
                a = 1.0
                if not aligned and x > 522:
                    a = max(0.0, (582 - x) / 60.0)
                th = math.radians(phi + wob)
                dx, dy = math.sin(th) * 24, math.cos(th) * 24
                col = tuple(int(c * a + BG[i] * (1 - a))
                            for i, c in enumerate(GOLD))
                d.line([x - dx, y - dy, x + dx, y + dy], fill=col, width=6)
            elif aligned and x < 1160:
                d.line([x, y - 24, x, y + 24], fill=CYAN, width=6)
            k += 1
        text_c(d, 330, 560, "Ordinary light", f_lab, MUT)
        text_c(d, 950, 560, "Polarized", f_lab, CYAN)
        band_draw(img, t, A[5],
                  "About half gets through — the half whose swings line up")
    else:
        # S6–S7: two gates; the second rotates to crossed and
        # stops; the beam after it is drawn at cos^2 brightness
        # (RGB mix, not alpha — alpha over near-black reads as a
        # grey disc), and below 4% it is not drawn at all:
        # crossed means darkness.
        text_c(d, 640, 92, "Stack a second gate — and turn it", f_t, INK)
        ang = (math.pi / 2) * ease((t - A[6]) / 9.0)
        inten = math.cos(min(ang, math.pi / 2)) ** 2
        warm = (255, 240, 200)
        d.ellipse([150, 305, 250, 405], fill=mix(BG, warm, 0.92))
        d.line([250, 355, 420, 355], fill=mix(BG, warm, 0.72), width=22)
        d.line([250, 355, 420, 355], fill=mix(BG, (255, 246, 220), 0.9), width=7)
        d.line([540, 355, 668, 355], fill=mix(BG, warm, 0.42), width=22)
        d.line([540, 355, 668, 355], fill=mix(BG, (255, 246, 220), 0.52), width=7)
        if inten > 0.04:
            d.line([932, 355, 1120, 355],
                   fill=mix(BG, warm, 0.2 + 0.72 * inten), width=22)
            d.line([932, 355, 1120, 355],
                   fill=mix(BG, (255, 246, 220), 0.25 + 0.7 * inten), width=7)
            d.ellipse([990, 309, 1082, 401],
                      fill=mix(BG, warm, 0.15 + 0.7 * inten))
        for i in range(7):
            x = 420 + i * 18
            d.line([x, 235, x, 475], fill=(170, 182, 200), width=7)
        cxg, cyg = 800, 355
        for i in range(7):
            off = (i - 3) * 18
            ox, oy = off * math.cos(ang), off * math.sin(ang)
            bx, by = -math.sin(ang) * 120, math.cos(ang) * 120
            d.line([cxg + ox - bx, cyg + oy - by, cxg + ox + bx, cyg + oy + by],
                   fill=(170, 182, 200), width=7)
        if t >= word_start(1, 6, 22):
            chip(d, (90, 470, 560, 558), "Malus's law",
                 "Falls with the square of the cosine")
        band_draw(img, t, A[7],
                  "Two clear sheets of plastic — and between them, darkness on demand")
    return img


def beat2(t, A):
    base = _plate_frame("plate-glare.mp4", t)
    axis = None
    if t >= A[7]:
        axis = 90.0 * ease((t - A[7]) / 3.5)
        base = _gate_treatment(base, math.cos(math.radians(axis)) ** 2)
    img = base
    top_band(img)
    d = ImageDraw.Draw(img)
    text_c(d, 640, 22,
           "Nature polarizes light first" if t < A[4]
           else "The hidden structure of glare", F(FB, 34), INK)
    if A[1] <= t < A[4]:
        d.rounded_rectangle([850, 420, 1210, 620], radius=14,
                            fill=(10, 16, 26), outline=(90, 108, 134), width=2)
        for k in range(7):
            ang = k * (180 / 6)
            th = math.radians(ang)
            dx, dy = math.sin(th) * 44, math.cos(th) * 44
            d.line([925 - dx, 478 - dy, 925 + dx, 478 + dy],
                   fill=(150, 168, 196), width=4)
        d.line([1052, 434, 1052, 522], fill=GOLD, width=7)
        d.line([1078, 434, 1078, 522], fill=GOLD, width=7)
        d.line([1104, 434, 1104, 522], fill=GOLD, width=7)
        d.text((876, 540), "In the surface — reflects more",
               font=F(FR, 21), fill=MUT)
        # Dec 27, 2026: the two labels shared the y=548 line and
        # overlapped mid-panel (owner-flagged garble); the second
        # label now sits on its own line below the first.
        d.text((1030, 578), "Against it — less", font=F(FR, 21), fill=MUT)
    if t >= word_start(2, 3, 8):
        chip(d, (90, 470, 560, 558), "Brewster's angle",
             "Where the weak reflection vanishes")
    if axis is not None:
        _axis_ring(d, 1130, 140, 46, axis, fade(t, A[7], 0.6))
        text_c(d, 1130, 196, "Gate axis", F(FR, 19), MUT)
    # exactly one band line at a time
    if t >= A[8]:
        band_draw(img, t, A[8],
                  "Not dark glass — a gate set against the one direction glare prefers")
    elif t >= A[7]:
        band_draw(img, t, A[7],
                  "A vertical gate passes the scene — and refuses the horizontal glare")
    elif t >= A[5]:
        band_draw(img, t, A[5],
                  "Glare is organized light — its swings lying flat")
    return img


def beat3(t, A):
    if t < A[2]:
        axis = 15.0
    elif t < A[2] + 9.0:
        axis = 15.0 + 75.0 * ease((t - A[2]) / 9.0)
    else:
        axis = 90.0
    img = _gate_treatment(_plate_frame("plate-glare.mp4", t),
                          math.cos(math.radians(axis)) ** 2)
    top_band(img)
    d = ImageDraw.Draw(img)
    text_c(d, 640, 22, "The one filter software cannot fake", F(FB, 34), INK)
    _axis_ring(d, 1080, 190, 74, axis)
    text_c(d, 1080, 282, "Polarizing filter", F(FR, 21), INK)
    if t >= A[2]:
        # Dec 27, 2026: the labels now fade OUT as the bottom band
        # fades in at A[3] — the shipped cut left them on the same
        # line under the band for the beat's last 33 s, garbling
        # both (owner-flagged overlap).
        a = fade(t, A[2]) * (1.0 - fade(t, A[3], 0.7))
        if a > 0.01:
            d.text((180, 612), "Glare, veiling the scene",
                   font=F(FB, 24), fill=tuple(int(c * a) for c in MUT))
            s2 = "The surface goes transparent"
            w2 = d.textlength(s2, font=F(FB, 24))
            d.text((1100 - w2, 612), s2, font=F(FB, 24),
                   fill=tuple(int(c * a) for c in INK))
    if t >= word_start(3, 4, 6):
        chip(d, (90, 470, 520, 558), "Circular polarizer",
             "A second layer sets the light rotating")
    band_draw(img, t, A[3],
              "Sky light ninety degrees from the sun is strongly polarized — the filter darkens that whole region")
    return img


def beat4(t, A):
    w_liq = word_start(4, 0, 16)
    if t < w_liq:
        img = _plate_frame("plate-lcd.mp4", t)
        top_band(img)
        d = ImageDraw.Draw(img)
        text_c(d, 640, 22, "One more gate — in your pocket", F(FB, 34), INK)
        return img
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    text_c(d, 640, 92, "Two crossed gates — and a crystal between them",
           F(FB, 34), INK)
    if t < A[1]:
        twist = 1.0
    elif t < A[2]:
        twist = 1.0 - ease((t - A[1]) / 3.0)
    else:
        twist = 0.0
    xs = [250, 440, 640, 850]
    cols = [(120, 132, 150), (170, 182, 200), (90, 200, 255), (170, 182, 200)]
    for x, c in zip(xs, cols):
        for i in range(3):
            d.line([x + i * 13, 250, x + i * 13, 490], fill=c, width=7)
    labels = [("Backlight", None), ("Polarizer", None),
              ("Liquid crystal", None), ("Polarizer", "(crossed)")]
    for x, (s1, s2) in zip(xs, labels):
        text_c(d, x + 13, 512, s1, F(FR, 22), MUT)
        if s2:
            text_c(d, x + 13, 540, s2, F(FR, 22), MUT)
    for yy in (300, 345, 390, 435):
        d.line([292, yy, 330, yy], fill=GOLD, width=5)
    for j in range(9):
        u = 0.06 + j * 0.11
        gx = 486 + u * 330
        a = u * (math.pi / 2) * twist
        dx, dy = math.sin(a) * 40, math.cos(a) * 40
        d.line([gx - dx, 370 - dy, gx + dx, 370 + dy], fill=CYAN, width=5)
    if twist > 0.04:
        warm = (255, 240, 200)
        d.line([892, 370, 1090, 370],
               fill=mix(BG, warm, 0.2 + 0.72 * twist), width=20)
        d.line([892, 370, 1090, 370],
               fill=mix(BG, (255, 246, 220), 0.25 + 0.7 * twist), width=6)
        d.ellipse([1052, 336, 1120, 404],
                  fill=mix(BG, warm, 0.15 + 0.7 * twist))
    if t < A[1]:
        if t >= w_liq + 0.8:
            text_c(d, 1000, 578, "The pixel is lit", F(FB, 24), INK)
    else:
        text_c(d, 1000, 578, "The pixel dims toward black",
               F(FB, 24), (255, 120, 110))
    if t >= A[2]:
        text_c(d, 640, 622,
               "Brightness there is a polarization angle set by a voltage",
               F(FB, 25), GOLD)
    return img


BUILDERS = {1: beat1, 2: beat2, 3: beat3, 4: beat4}


def render(beat):
    dur = seg_dur(beat)
    A = anchors(beat)
    outdir = os.path.join(HERE, "frames_anim", f"beat{beat}")
    os.makedirs(outdir, exist_ok=True)
    for f in os.listdir(outdir):
        os.remove(os.path.join(outdir, f))
    n = int(dur * FPS)
    for i in range(n):
        t = i / FPS
        img = BUILDERS[beat](t, A)
        img.save(os.path.join(outdir, f"f{i:05d}.png"))
    out = os.path.join(HERE, "clips", f"beat{beat}.mp4")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-framerate", "30",
         "-i", os.path.join(outdir, "f%05d.png"),
         "-c:v", "libx264", "-preset", "medium", "-crf", "17",
         "-pix_fmt", "yuv420p", out], check=True)
    print(f"beat{beat}: {n} frames -> {out}")


if __name__ == "__main__":
    for b in [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4]:
        render(b)
