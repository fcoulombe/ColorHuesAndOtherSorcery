#!/usr/bin/env python3
"""Episode 18 portrait clips (720x1280) — native portrait renders of
the four beats. Clips are rendered at the FULL segment length
(fitted speech + TAIL_PAD) so the portrait build never loops a
clip. Output: clips/portrait/beatN.mp4 (30 fps).

CINEMATIC RE-SKIN (Dec 28, 2026, owner order — HDR section redo,
portrait follow-up): this file now mirrors the NEW landscape
make_clips.py beat by beat — same photographic plates, same
demonstrations in substance, same MEASURED values — re-laid for
the tall frame (main content y 190..840, closing text
y 1010..1160, clear of the caption band; the portrait header is
persistent, so no in-scene text ever enters the header zone
y < 190 — the portrait build's existing convention, preserved).

  Beat 1 — plate-cinema as the stage; the recipe assembles
  around a REAL film frame (plate-canyon): timeline, PQ
  mini-plot glass panel, Rec. 2020 glass panel, ten-step bit
  ramp, metadata block docking, badge lock; the view widens to
  screens + a disc case carrying the canyon frame.
  Beat 2 — plate-window as "the film", full-bleed and
  cover-cropped. ST 2086 panel + MaxCLL / MaxFALL MEASURED off
  the plate's own pixels (MaxCLL 4,000 / MaxFALL 572 — the
  landscape measurement; this file's old illustrative 2,800 /
  420 are gone); the tone curve is drawn from the metadata
  endpoints and the plate is RE-GRADED through it live;
  metadata-off passes: hard clip, uniform squash, then the
  planned curve returns.
  Beat 3 — film strip of REAL plates (candles / night /
  fireworks / window segments, measured MaxFALL 248 / 40 /
  224 / 410 / 567 / 242) under ONE static curve pinned by
  MaxCLL 4,000; per-scene metadata blocks drop, the curve
  re-draws at each cut and each scene's output strip re-grades
  through its own scene curve.
  Beat 4 — plate-tvroom with two composited TV panels playing
  the same cycling stream (window 572 / candles 249 /
  fireworks 412): the HDR10 set plays under one fixed curve,
  the HDR10+ set re-plans (mini-curve + re-grade) at every cut.

Narration, audio, subtitles, timings and cards are untouched;
only this file changed in the portrait follow-up.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
import sys
sys.path.insert(0, HERE)
import panels

CLIPS = os.path.join(HERE, "clips")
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

_scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))

def text_a(im, xy, s, font, fill, a=1.0, anchor=None):
    if a <= 0.01 or not s:
        return
    if a >= 0.999 and anchor is None:
        ImageDraw.Draw(im).text(xy, s, font=font, fill=fill)
        return
    bb = _scratch.textbbox((0, 0), s, font=font)
    w, h = bb[2] - bb[0] + 4, bb[3] - bb[1] + 4
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-bb[0] + 2, -bb[1] + 2), s, font=font,
                             fill=tuple(fill) + (255,))
    tmp.putalpha(tmp.split()[3].point(lambda v: int(v * clamp(a))))
    x, y = xy
    if anchor == "mm":
        x, y = x - w / 2 + 2, y - h / 2 + 2
    im.alpha_composite(tmp, (int(x) - 2, int(y) - 2))

def tw(font, s):
    return _scratch.textlength(s, font=font)

def panel_box(dr, box, fill=PANEL, edge=EDGE, width=2):
    dr.rounded_rectangle(box, 10, fill=fill, outline=edge, width=width)

def glass_panel(im, box, alpha=215, edge=EDGE, r=12, width=2):
    """A semi-transparent dark panel composited over a plate (the
    landscape build's in-scene glass-panel idiom)."""
    x0, y0, x1, y1 = [int(v) for v in box]
    lay = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
    dr = ImageDraw.Draw(lay)
    dr.rounded_rectangle([0, 0, x1 - x0 - 1, y1 - y0 - 1], r,
                         fill=(16, 16, 22, alpha),
                         outline=tuple(edge) + (255,), width=width)
    im.alpha_composite(lay, (x0, y0))
    return ImageDraw.Draw(im)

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

# ------------------------------------------------------------------
# Cinematic plates (in clips/, 1280x720, 24 fps, 10 s) — the same
# PlateReader / plate_frames machinery as the landscape file.
class PlateReader:
    """Sequential frame source for one plate clip: the render
    loop asks for frames in increasing source-time order
    (slow-play), so frames stream from an ffmpeg rawvideo pipe
    and are only ever read forward."""

    def __init__(self, path):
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
        return img

    def frame(self, src_t):
        idx = max(0, min(self.n - 1, int(round(src_t * self.fps))))
        if idx == self.cur_idx:
            return self.cur_img
        if self.proc is None or idx < self.next_idx:
            self._start()
        while self.next_idx <= idx:
            if self._read_next() is None:
                break
        return self.cur_img


_PLATES = {}

def _plate(name):
    if name not in _PLATES:
        _PLATES[name] = PlateReader(os.path.join(CLIPS, name))
    return _PLATES[name]

def plate_slow(name, t, span):
    """The plate played once, slowed to span the whole beat
    (native 1280x720 frame)."""
    return _plate(name).frame(min(t * 10.0 / span, 9.99)).convert("RGBA")

def cover_portrait(img):
    """Cover-crop a 1280x720 plate frame to the 720x1280 portrait
    frame: scale to height 1280 (width 2276) and centre-crop."""
    r = img.convert("RGB").resize((2276, 1280), Image.BILINEAR)
    return r.crop((778, 0, 1498, 1280)).convert("RGBA")

def bg_plate(name, t, span, lut=None):
    """Full-bleed portrait backdrop: the plate slow-played,
    optionally passed through a per-channel LUT (grading / punch
    dims) at native resolution, then cover-cropped."""
    fr = plate_slow(name, t, span).convert("RGB")
    if lut is not None:
        fr = Image.fromarray(lut[np.asarray(fr)], "RGB")
    return cover_portrait(fr)

_FRAMES_CACHE = {}

def plate_frames(name, size):
    """All frames of a plate pre-decoded at `size` with
    cover-crop (no distortion) for small-cell / screen use where
    access is random (ping-pong, cycling). Cached per
    (name, size); the cache is dropped after every beat render."""
    key = (name, size)
    if key in _FRAMES_CACHE:
        return _FRAMES_CACHE[key]
    w, h = size
    proc = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", os.path.join(CLIPS, name),
         "-vf", f"scale={w}:{h}:force_original_aspect_ratio=increase,"
                f"crop={w}:{h}",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True)
    raw = proc.stdout
    n = len(raw) // (w * h * 3)
    frames = [Image.frombytes("RGB", (w, h),
                              raw[i * w * h * 3:(i + 1) * w * h * 3])
              for i in range(n)]
    _FRAMES_CACHE[key] = frames
    return frames

def _pingpong_idx(t, rate, n):
    u = (t * rate) % (2 * (n - 1))
    return int(u) if u < n else int(2 * (n - 1) - u)

# ------------------------------------------------------------------
# Honest re-grading — identical machinery and numbers to the
# landscape file. A plate frame's pixels are decoded to linear
# light (sRGB EOTF); linear 1.0 is the mastering peak (4,000
# nits). A tone curve maps scene nits -> display nits (TV peak
# 1,000); each curve is baked into a 256-entry LUT once.
MASTER_PEAK = 4000.0     # mastering display (ST 2086 max luminance)
FILM_MAXCLL = 4000.0     # the film's brightest pixel (measured)
FILM_MAXFALL = 572.0     # the film's brightest frame average (measured)
TV_PEAK = 1000.0         # the television's own peak

def _planned(x, peak=FILM_MAXCLL):
    return np.where(x <= 600.0, x,
                    600.0 + 400.0 * (1 - np.exp(-(x - 600.0) / 620.0))
                    / (1 - math.exp(-(peak - 600.0) / 620.0)))

def _clip_c(x):
    return np.minimum(x, TV_PEAK)

def _squash(x):
    return x * (TV_PEAK / MASTER_PEAK)

def _static_curve(x):
    return np.where(x <= 600.0, x,
                    600.0 + 400.0 * (1 - np.exp(-(x - 600.0) / 1250.0))
                    / (1 - math.exp(-3400.0 / 1250.0)))

def _scene_curve(x, peak):
    """A curve planned for one scene alone, anchored on the
    scene's measured MaxFALL (`peak`): the scene's average range
    is opened out to half the display peak, and highlights roll
    off smoothly from there to the film's measured MaxCLL
    (4,000 nits -> the 1,000-nit display peak)."""
    peak = float(peak)
    knee = 500.0 + 500.0 * (1 - np.exp(-np.maximum(x - peak, 0.0) / 800.0)) \
        / (1 - math.exp(-(4000.0 - peak) / 800.0))
    return np.where(x <= peak, x * (500.0 / peak), knee)

_CODES = np.arange(256, dtype=np.float32) / 255.0
_SR2LIN = np.where(_CODES <= 0.04045, _CODES / 12.92,
                   ((_CODES + 0.055) / 1.055) ** 2.4).astype(np.float32)

def _grade_lut(curve, in_peak=4000.0, out_peak=1000.0):
    nits = _SR2LIN * in_peak
    out = np.clip(curve(nits) / out_peak, 0.0, 1.0)
    srgb = np.where(out <= 0.0031308, out * 12.92,
                    1.055 * np.power(np.maximum(out, 1e-9),
                                     1.0 / 2.4) - 0.055)
    return np.clip(np.round(srgb * 255.0), 0, 255).astype(np.uint8)

def grade(img, lut):
    arr = np.asarray(img.convert("RGB"))
    return Image.fromarray(lut[arr], "RGB")

LUT_PLANNED = _grade_lut(lambda x: _planned(x))
LUT_CLIP = _grade_lut(_clip_c)
LUT_SQUASH = _grade_lut(_squash)
LUT_STATIC = _grade_lut(_static_curve)

def _dim_lut(gamma):
    """Backdrop dim that grades FOR PUNCH (owner art direction,
    Dec 28, 2026): a power curve, never a flat multiply."""
    v = np.arange(256, dtype=np.float32) / 255.0
    return np.clip(np.round((v ** gamma) * 255.0), 0, 255).astype(np.uint8)

DIM_LUT_BACK = _dim_lut(1.8)   # beat 3 candle backdrop
DIM_LUT_ROOM = _dim_lut(1.3)   # beat 4 TV-room backdrop
_SCENE_LUTS = {}

def scene_lut(peak):
    if peak not in _SCENE_LUTS:
        _SCENE_LUTS[peak] = _grade_lut(lambda x: _scene_curve(x, peak))
    return _SCENE_LUTS[peak]

def gradient_strip(im, box, curve=None, peak=1.0, dim=1.0):
    """A horizontal luminance gradient (the picture values),
    mapped through `curve` (input 0..1 -> output 0..1) when
    given, scaled by `peak` and `dim` — the landscape version."""
    x0, y0, x1, y1 = [int(v) for v in box]
    w = x1 - x0
    xs = np.linspace(0, 1, w)
    v = curve(xs) if curve is not None else xs
    v = np.clip(v * peak * dim, 0, 1)
    arr = np.stack([v, v * 0.94, v * 0.82], -1)
    strip = Image.fromarray(
        (np.repeat(arr[None, :, :], y1 - y0, axis=0) * 255
         ).astype(np.uint8), "RGB").convert("RGBA")
    im.alpha_composite(strip, (x0, y0))
    ImageDraw.Draw(im).rounded_rectangle(box, 4, outline=EDGE, width=2)

def render(beat, fn):
    dur = seg_dur(beat)
    n = int(round(dur * FPS))
    out = os.path.join(HERE, "clips", "portrait", f"beat{beat}.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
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
    _PLATES.clear(); _FRAMES_CACHE.clear()
    print(f"portrait beat {beat}: {n} frames {dur:.2f}s -> {out}")


# ==================================================================
# PORTRAIT BEAT 1 — The open baseline (over plate-cinema; the film
# frame is plate-canyon)
# ==================================================================
def _canyon_frame(t, size=(550, 280)):
    frames = plate_frames("plate-canyon.mp4", size)
    return frames[_pingpong_idx(t, 12.0, len(frames))].convert("RGBA")

def pbeat1(t):
    A = anchors(1)
    im = bg_plate("plate-cinema.mp4", t, seg_dur(1))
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
    # timeline (below the persistent portrait header zone)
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
    # the picture frame: plate-canyon on the theater stage
    frame = (85, 340, 635, 620)
    im.alpha_composite(_canyon_frame(t), (frame[0], frame[1]))
    dr = ImageDraw.Draw(im)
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
    # PQ mini-plot + chromaticity boxes — glass panels over the plate
    if t >= A[4]:
        pa = a_in(A[4], 0.6)
        dr = glass_panel(im, (48, 724, 348, 848),
                         alpha=int(232 * pa), edge=mix(BG, EDGE, pa))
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
        dr = glass_panel(im, (372, 724, 672, 848),
                         alpha=int(232 * ca), edge=mix(BG, EDGE, ca))
        text_a(im, (386, 734), "Rec. 2020 color", f_sm, mix(BG, FG, ca))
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
    # soft scrim behind the headlines: the cinema screen is white
    # where the lines cross it (M3, as in the landscape build)
    su = a_in(A[9] + 0.3)
    if su > 0:
        scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(scrim).rounded_rectangle(
            [36, 262, 684, 352], 14, fill=(8, 8, 12, int(120 * su)))
        im.alpha_composite(scrim)
        dr = ImageDraw.Draw(im)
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
            sc = _canyon_frame(t, (162, 78))
            if sa < 0.999:
                sc.putalpha(sc.split()[3].point(lambda v: int(v * sa)))
            im.alpha_composite(sc, (x + 69, y + 22))
            dr = ImageDraw.Draw(im)
            text_a(im, (x + 150, y + 128), "HDR10", F(FB, 16),
                   mix(BG, FG, sa), anchor="mm")
            text_a(im, (x + 150, y + 152), "Ultra HD Blu-ray", f_sm,
                   mix(BG, MUT, sa), anchor="mm")
            continue
        panel_box(dr, box, fill=mix(BG, PANEL, sa), edge=mix(BG, EDGE, sa))
        sc = _canyon_frame(t, (276, 116))
        if sa < 0.999:
            sc.putalpha(sc.split()[3].point(lambda v: int(v * sa)))
        im.alpha_composite(sc, (x + 12, y + 12))
        dr = ImageDraw.Draw(im)
        dr.rectangle((x + 12, y + 12, x + 288, y + 128),
                     outline=mix(BG, EDGE, sa), width=2)
        text_a(im, (x + 150, y + 152), "HDR10", F(FB, 18),
               mix(BG, GOLD, sa), anchor="mm")
    if t >= A[10]:
        text_a(im, (W / 2, 1080),
               "Whatever else a screen supports, it supports this.",
               f_lab, FG, a_in(A[10], 0.8), anchor="mm")


# ==================================================================
# PORTRAIT BEAT 2 — Metadata steers the curve (over plate-window,
# the film — re-graded live through the curve on stage)
# ==================================================================
_B2_THUMBS = None

def _b2_thumbs():
    """Five frames of the film (plate-window itself) and their
    frame averages, measured live from the plate's pixels at
    render time (linear luminance mean of each shown frame) —
    the landscape build's measurement, at the portrait panel's
    thumbnail size."""
    global _B2_THUMBS
    if _B2_THUMBS is not None:
        return _B2_THUMBS
    frames = plate_frames("plate-window.mp4", (104, 80))
    idxs = [12, 60, 108, 156, 204]
    out = []
    for i in idxs:
        fr = frames[i]
        arr = np.asarray(fr.convert("RGB")).astype(np.float32) / 255.0
        lin = np.where(arr <= 0.04045, arr / 12.92,
                       ((arr + 0.055) / 1.055) ** 2.4)
        lum = lin @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
        avg = float(lum.mean())
        by, bx = np.unravel_index(int(np.argmax(lum)), lum.shape)
        out.append((fr, avg, (bx, by)))
    _B2_THUMBS = out
    return out

def _window_bg(t, A):
    """plate-window slow-played at native resolution, re-graded
    through whichever curve is on stage (from sentence 8 on),
    then cover-cropped to the portrait frame."""
    D = seg_dur(2)
    raw = plate_slow("plate-window.mp4", t, D).convert("RGB")
    half9 = A[9] + 0.5 * ((A[10] - A[9]) if len(A) > 10 else 8.0)
    if t < A[8]:
        base = raw
    elif t < A[9]:
        u = ease((t - A[8]) / max(0.1, (A[9] - A[8]) * 0.9))
        base = Image.blend(raw, grade(raw, LUT_PLANNED), u)
    elif t < half9:
        base = grade(raw, LUT_CLIP)
    elif t < A[10]:
        base = grade(raw, LUT_SQUASH)
    else:
        u = ease((t - A[10]) / 0.6)
        base = Image.blend(grade(raw, LUT_SQUASH),
                           grade(raw, LUT_PLANNED), u)
    return cover_portrait(base)

def pbeat2(t):
    A = anchors(2)
    im = _window_bg(t, A)
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 22); f_sm = F(FR, 18); f_head = F(FB, 21)
    f_tick = F(FR, 15)

    def a_in(start, dur=0.7):
        return ease((t - start) / dur)
    s3_len = (A[3] - A[2]) if len(A) > 3 else 10.0
    s4_len = (A[4] - A[3]) if len(A) > 4 else 10.0
    half9 = A[9] + 0.5 * ((A[10] - A[9]) if len(A) > 10 else 8.0)
    # panels live in phase 1 only (sentences 1-4); the tall frame
    # has no room for them beside the bars and the curve plot, so
    # they fade out as the pixel row takes the stage and stay out.
    panels_on = 1.0
    if t >= A[4]:
        panels_on = 0.0
    elif t >= A[4] - 0.4:
        panels_on = 1.0 - ease((t - (A[4] - 0.4)) / 0.4)

    if panels_on > 0.01 and t >= A[1]:
        pa = a_in(A[1], 0.7) * panels_on
        # --- panel A: the mastering display (ST 2086), glass over
        # the plate ---
        dr = glass_panel(im, (48, 190, 672, 430),
                         alpha=int(225 * a_in(A[1], 0.7) * panels_on),
                         edge=mix(BG, EDGE, pa))
        text_a(im, (68, 206), "Mastering display", f_head, mix(BG, FG, pa))
        text_a(im, (68, 236), "The screen the film was finished on",
               f_tick, mix(BG, MUT, pa))
        if t >= A[2]:
            fa = a_in(A[2] + 0.10 * s3_len, 0.6) * panels_on
            tri = [(104, 316), (160, 272), (198, 316)]
            dr.line(tri + [tri[0]], fill=mix(BG, MUT, fa), width=2)
            for (cx, cy), col in zip(tri, [(255, 92, 80), (110, 220, 130),
                                           (110, 150, 255)]):
                dr.ellipse([cx - 5, cy - 5, cx + 5, cy + 5],
                           fill=mix(BG, col, fa))
            text_a(im, (232, 284), "primaries", f_sm, mix(BG, FG, fa))
            fa = a_in(A[2] + 0.42 * s3_len, 0.6) * panels_on
            dr.ellipse([98, 344, 110, 356], fill=mix(BG, FG, fa))
            text_a(im, (232, 334), "White Point", f_sm, mix(BG, FG, fa))
            fa = a_in(A[2] + 0.68 * s3_len, 0.6) * panels_on
            text_a(im, (68, 382), "Brightest it could show — 4,000 nits",
                   f_tick, mix(BG, FG, fa))
            text_a(im, (68, 404), "Darkest — 0.0005 nits",
                   f_tick, mix(BG, FG, fa))
        # --- panel B: the film itself (frames of the plate,
        # measured live) ---
        dr = glass_panel(im, (48, 450, 672, 700),
                         alpha=int(225 * a_in(A[1], 0.7) * panels_on),
                         edge=mix(BG, EDGE, pa))
        text_a(im, (68, 466), "The film itself", f_head, mix(BG, FG, pa))
        if t >= A[3]:
            fa = a_in(A[3], 0.6) * panels_on
            thumbs = _b2_thumbs()
            amax = max(th[1] for th in thumbs) or 1.0
            for i, (fr, avg, (bx, by)) in enumerate(thumbs):
                fx = 68 + i * 120
                th = fr.convert("RGBA")
                if fa < 0.999:
                    th.putalpha(th.split()[3].point(lambda v: int(v * fa)))
                im.alpha_composite(th, (fx, 510))
                dr = ImageDraw.Draw(im)
                dr.rectangle([fx, 510, fx + 104, 590],
                             outline=mix(BG, EDGE, fa), width=2)
                bh = 4 + int(20 * avg / amax)
                glow = (i == 2 and t >= A[3] + 0.62 * s4_len)
                dr.rectangle([fx + 4, 622 - bh, fx + 100, 622],
                             fill=mix(BG, BLUE if glow else (90, 90, 100),
                                      fa))
            if t < A[3] + 0.45 * s4_len:
                sx = 68 + 596 * clamp((t - A[3]) / (0.45 * s4_len))
                dr.line([sx, 504, sx, 628], fill=mix(BG, CYAN, fa), width=2)
            if t >= A[3] + 0.35 * s4_len:
                fl = 0.55 + 0.45 * math.sin(t * 7.0)
                bx, by = thumbs[2][2]
                px_ = 68 + 2 * 120 + bx
                py_ = 510 + by
                dr.rectangle([px_ - 4, py_ - 4, px_ + 4, py_ + 4],
                             fill=mix(BG, (255, 255, 255),
                                      fa * (0.6 + 0.4 * fl)))
                text_a(im, (68, 640),
                       "MaxCLL — brightest single pixel · 4,000 nits",
                       f_tick, mix(BG, CYAN, fa))
            if t >= A[3] + 0.62 * s4_len:
                fa2 = a_in(A[3] + 0.62 * s4_len, 0.6) * panels_on
                text_a(im, (68, 666),
                       "MaxFALL — brightest frame average · 572 nits",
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
    # ---- phase 2: pixels + bars (sentences 5-7), glass over the
    # plate ----
    if A[4] <= t < A[7]:
        pa = a_in(A[4], 0.6)
        dr = glass_panel(im, (36, 226, 684, 696),
                         alpha=int(200 * pa), edge=mix(BG, EDGE, pa))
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
    # ---- phase 3: the tone-curve plot (sentence 8 on), glass
    # over the plate — and the plate itself re-grades through
    # the curve on stage (see _window_bg) ----
    if t >= A[7]:
        ca = a_in(A[7], 0.7)
        dr = glass_panel(im, (36, 186, 684, 736),
                         alpha=int(205 * ca), edge=mix(BG, EDGE, ca))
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
        text_a(im, (px + pw / 2, py + ph + 38), "Input — the film (nits)",
               f_tick, MUT, ca, anchor="mm")
        dr.line([px, py + ph, px + pw, py + ph], fill=mix(BG, EDGE, ca),
                width=2)
        dr.line([px, py, px, py + ph], fill=mix(BG, EDGE, ca), width=2)
        # endpoints, lit by the metadata: the film's measured peak
        # IS the mastering peak (the flare saturates the master),
        # so one endpoint line carries both labels.
        dr.line([X(FILM_MAXCLL), py, X(FILM_MAXCLL), py + ph],
                fill=mix(BG, GOLD, ca), width=3)
        _cl = "The film tops out — MaxCLL 4,000"
        text_a(im, (X(FILM_MAXCLL) - 12 - tw(f_tick, _cl), py + ph - 24),
               _cl, f_tick, mix(BG, CYAN, ca))
        text_a(im, (X(MASTER_PEAK) - tw(f_tick, "Mastering — 4,000"),
                    py - 32), "Mastering — 4,000", f_tick,
               mix(BG, GOLD, ca))
        dr.line([px, Y(TV_PEAK), px + pw, Y(TV_PEAK)],
                fill=mix(BG, GOLD, ca), width=2)
        text_a(im, (px + 6, Y(TV_PEAK) - 26), "Television Peak — 1,000",
               f_tick, mix(BG, GOLD, ca))
        phase = "planned"
        if A[9] <= t < A[10]:
            phase = "clip" if t < half9 else "squash"
            text_a(im, (48, 200), "Without the metadata, it would be guessing",
                   f_sm, RED, a_in(A[9], 0.5))
        curve = {"planned": _planned, "clip": _clip_c,
                 "squash": _squash}[phase]
        col = CYAN if phase == "planned" else RED
        if phase == "planned":
            if t >= A[10]:
                du = clamp((t - A[10]) / 1.2)
            elif t >= A[8]:
                du = clamp((t - A[8]) / max(0.1, (A[9] - A[8]) * 0.9))
            else:
                du = 0.0
        else:
            du = clamp((t - (A[9] if phase == "clip" else half9)) / 1.2)
        n = max(2, int(97 * ease_out(du)))
        pts = [(X(4000.0 * i / 96), Y(curve(4000.0 * i / 96)))
               for i in range(n)]
        if len(pts) > 1:
            dr.line(pts, fill=mix(BG, col, ca), width=4)
        if phase == "planned" and t >= A[8] and du >= 0.98:
            u = ((t - A[8]) * 0.55) % 1.0
            vx = u * FILM_MAXCLL
            dr.ellipse([X(vx) - 5, Y(curve(vx)) - 5, X(vx) + 5,
                        Y(curve(vx)) + 5], fill=FG)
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
    name_chip(im, 48, 1010, "ST 2086", "Mastering Display Color Volume",
              GOLD, chip_env(t, word_onset(2, 2, 4), hold=3.4))
    name_chip(im, 48, 1010, "MaxCLL", "Maximum Content Light Level",
              CYAN, chip_env(t, word_onset(2, 3, 7),
                             out_at=word_onset(2, 3, 16)))
    name_chip(im, 48, 1010, "MaxFALL", "Maximum Frame-Average Light Level",
              BLUE, chip_env(t, word_onset(2, 3, 16), hold=3.4))
    return im


# ==================================================================
# PORTRAIT BEAT 3 — Scene by scene (film strip of real plates)
# ==================================================================
# (plate, segment start frame, measured MaxFALL of that segment —
# the scene's planning number; the film's MaxCLL, measured off the
# fireworks burst, is 4,000 nits and pins the static curve.)
SCENES3 = [("plate-candles.mp4", 0, 248), ("plate-night.mp4", 60, 40),
           ("plate-candles.mp4", 120, 224), ("plate-fireworks.mp4", 0, 410),
           ("plate-window.mp4", 180, 567), ("plate-candles.mp4", 60, 242)]
CELL_W, CELL_H = 200, 96

def _scene_frame(si, t, size=(CELL_W, CELL_H)):
    """The current frame of scene si: its plate segment, ping-
    ponged inside the segment (no loop join)."""
    name, start, _peak = SCENES3[si]
    frames = plate_frames(name, size)
    u = (t * 12.0) % 118.0
    off = int(u) if u < 60 else int(118.0 - u)
    return frames[min(start + off, len(frames) - 1)]

def _cell_xy(i):
    return 48 + (i % 3) * 212, 496 + (i // 3) * 168

def pbeat3(t):
    A = anchors(3)
    # backdrop: the candle plate behind the panels, dimmed with
    # the punch power-LUT (blacks deepen, flame speculars hold)
    im = bg_plate("plate-candles.mp4", t, seg_dur(3), lut=DIM_LUT_BACK)
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 22); f_sm = F(FR, 18); f_tick = F(FR, 14)
    f_head = F(FB, 20)

    def a_in(start, dur=0.7):
        return ease((t - start) / dur)
    dynamic = t >= A[7]
    active = None
    if t >= A[9]:
        s10_len = (A[10] - A[9]) if len(A) > 10 else 8.0
        active = min(5, int((t - A[9]) / (s10_len / 6.0)))
    if t >= A[10]:
        active = 0
    if t >= A[11]:
        active = 3
    # ---- the curve plot (glass panel over the plate) -------------
    dr = glass_panel(im, (36, 186, 684, 476), alpha=200)
    px, py, pw, ph = 78, 250, 560, 180   # bottom = 430
    def X(v): return px + pw * v / MASTER_PEAK
    def Y(v): return (py + ph) - ph * v / 1200.0
    dr.line([px, py + ph, px + pw, py + ph], fill=EDGE, width=2)
    dr.line([px, py, px, py + ph], fill=EDGE, width=2)
    for gv in (0, 1000, 2000, 3000, 4000):
        dr.line([X(gv), py, X(gv), py + ph], fill=(30, 30, 38), width=1)
        text_a(im, (X(gv), py + ph + 8), f"{gv:,}", f_tick, MUT, anchor="mm")
    if not dynamic:
        text_a(im, (60, 204), "One curve for the whole film", f_head, FG,
               a_in(A[2], 0.6))
        if t >= A[2]:
            du = clamp((t - A[2]) / max(0.1, (A[3] - A[2]) * 0.9))
            n = max(2, int(97 * ease_out(du)))
            pts = [(X(4000.0 * i / 96), Y(_static_curve(4000.0 * i / 96)))
                   for i in range(n)]
            if len(pts) > 1:
                dr.line(pts, fill=CYAN, width=4)
            lab = "Planned around the explosion — 4,000 nits"
            text_a(im, (660 - tw(f_tick, lab), 228), lab, f_tick, GOLD,
                   a_in(A[2] + 0.4))
    else:
        peak = SCENES3[active][2] if active is not None else None
        text_a(im, (60, 204), "A curve for the scene being shown",
               f_head, FG, a_in(A[7], 0.6))
        lab = f"Scene Peak — {peak:,} nits" if peak is not None \
            else "Scene Peak — 4,000 nits"
        text_a(im, (660 - tw(f_tick, lab), 228), lab, f_tick, GOLD,
               a_in(A[7], 0.6))
        if peak is None:
            pts = [(X(4000.0 * i / 96), Y(_static_curve(4000.0 * i / 96)))
                   for i in range(97)]
        else:
            pts = [(X(4000.0 * i / 96),
                    Y(_scene_curve(4000.0 * i / 96, peak)))
                   for i in range(97)]
        dr.line(pts, fill=GREEN, width=4)
    # ---- per-scene metadata blocks (from sentence 9) -------------
    if t >= A[8]:
        for i, (name, start, peak) in enumerate(SCENES3):
            st = A[8] + i * ((A[9] - A[8]) / 6.0)
            if t >= st:
                ma = ease((t - st) / 0.45)
                cx, cy = _cell_xy(i)
                # the block docks onto the cell's top edge: the
                # tall frame's row pitch has no free row above
                # row 2 (row 1's output band ends 24 px above it)
                by = cy - 13 - (1 - ease_out(ma)) * 22
                panel_box(dr, (cx + 36, by, cx + 164, by + 26),
                          fill=mix(BG, (26, 26, 34), ma),
                          edge=mix(BG, CYAN, ma), width=2)
                text_a(im, (cx + 100, by + 13), f"peak {peak:,}", f_tick,
                       mix(BG, FG, ma), anchor="mm")
    # ---- the film strip: real plate scenes, each with its
    # graded output band under it (the scene as shown through
    # the curve on stage) ----
    for i, (name, start, peak) in enumerate(SCENES3):
        cx, cy = _cell_xy(i)
        sa = a_in(0.1 + i * 0.07, 0.5)
        fr = _scene_frame(i, t)
        if sa < 0.999:
            fr = fr.convert("RGBA")
            fr.putalpha(fr.split()[3].point(lambda v: int(v * sa)))
        im.alpha_composite(fr.convert("RGBA"), (cx, cy))
        dr = ImageDraw.Draw(im)
        edge = GREEN if (dynamic and active == i) else EDGE
        dr.rectangle([cx, cy, cx + CELL_W, cy + CELL_H], outline=edge,
                     width=3 if (dynamic and active == i) else 2)
        # the output band: the same frame, re-graded
        band = _scene_frame(i, t).crop((0, 27, CELL_W, 69)).resize(
            (CELL_W, 42))
        lut = scene_lut(peak) if dynamic else LUT_STATIC
        out = grade(band, lut)
        if sa < 0.999:
            out = out.convert("RGBA")
            out.putalpha(out.split()[3].point(lambda v: int(v * sa)))
        im.alpha_composite(out.convert("RGBA"), (cx, cy + CELL_H + 6))
        dr = ImageDraw.Draw(im)
        dr.rectangle([cx, cy + CELL_H + 6, cx + CELL_W,
                      cy + CELL_H + 48], outline=EDGE, width=2)
        # the scene's measured MaxFALL, on a dark pill inside the
        # frame's foot (the landscape build labels under the strip;
        # the tall frame's row pitch has no room for a label line)
        lab = f"{peak:,} nits"
        lw = tw(f_tick, lab)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle(
            [cx + 4, cy + CELL_H - 26, cx + 16 + lw, cy + CELL_H - 4], 6,
            fill=(10, 10, 14, int(190 * sa)))
        im.alpha_composite(lay)
        dr = ImageDraw.Draw(im)
        text_a(im, (cx + 10, cy + CELL_H - 22), lab, f_tick, MUT, sa)
    # ---- bottom-zone lines (successive lines end-gated, M2) -----
    if not dynamic and A[3] <= t < A[6]:
        text_a(im, (W / 2, 1006),
               "Candlelight squeezed into the bottom of the range",
               f_sm, RED, a_in(A[3], 0.7), anchor="mm")
    if A[4] <= t < A[5]:
        text_a(im, (W / 2, 1052), "The description is true.", f_lab, FG,
               a_in(A[4], 0.6), anchor="mm")
    if A[5] <= t < A[6]:
        text_a(im, (W / 2, 1052), "It is just true about the wrong scene.",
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
# PORTRAIT BEAT 4 — An extra layer (over plate-tvroom, two TV
# panels)
# ==================================================================
# The stream cycle: real plates, in sync on both sets. Peaks are
# the whole-plate measured MaxFALL values.
STREAM4 = [("plate-window.mp4", 572), ("plate-candles.mp4", 249),
           ("plate-fireworks.mp4", 412)]

def _envelope(im, box, edge, a):
    """An envelope bar over a plate: drawn on its own layer and
    composited at alpha `a`."""
    if a <= 0.01:
        return
    x0, y0, x1, y1 = [int(v) for v in box]
    lay = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
    dr = ImageDraw.Draw(lay)
    dr.rounded_rectangle([0, 0, x1 - x0 - 1, y1 - y0 - 1], 10,
                         fill=(26, 26, 34, 255), outline=tuple(edge) + (255,),
                         width=2)
    if a < 0.999:
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(lay, (x0, y0))

def pbeat4(t):
    A = anchors(4)
    # the room: plate-tvroom, punch-dimmed
    im = bg_plate("plate-tvroom.mp4", t, seg_dur(4), lut=DIM_LUT_ROOM)
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 22); f_sm = F(FR, 18); f_tick = F(FR, 14)

    def a_in(start, dur=0.7):
        return ease((t - start) / dur)
    # ================= phase 1: one stream, two envelopes =========
    if t < A[2]:
        u_out = ease((t - (A[2] - 0.45)) / 0.45) if t >= A[2] - 0.45 else 0.0
        base_a = 1.0 - u_out
        _envelope(im, (60, 170, 660, 214), GOLD, base_a)
        text_a(im, (84, 182),
               "Static Metadata — ST 2086 · MaxCLL · MaxFALL", f_sm,
               mix(BG, FG, base_a))
        card = (60, 230, 660, 480)
        frames = plate_frames("plate-window.mp4", (600, 250))
        fr = frames[_pingpong_idx(t, 12.0, len(frames))]
        if base_a < 0.999:
            fr = fr.convert("RGBA")
            fr.putalpha(fr.split()[3].point(lambda v: int(v * base_a)))
        im.alpha_composite(fr.convert("RGBA"), (card[0], card[1]))
        dr = ImageDraw.Draw(im)
        dr.rectangle(card, outline=mix(BG, FG, base_a), width=3)
        _envelope(im, (60, 496, 660, 536), CYAN, base_a)
        text_a(im, (84, 507), "Dynamic metadata — a fresh description "
               "at every cut", f_sm, mix(BG, FG, base_a))
        if t >= A[1]:
            # scrim behind the line: in the tall cover-crop the
            # room's own TV picture is bright green behind it (M3)
            la = a_in(A[1], 0.7) * base_a
            if la > 0.01:
                lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(lay).rounded_rectangle(
                    [118, 556, 602, 604], 12, fill=(8, 8, 12, int(150 * la)))
                im.alpha_composite(lay)
                dr = ImageDraw.Draw(im)
            text_a(im, (W / 2, 580), "The same PQ picture — plus a layer",
                   f_sm, mix(BG, MUT, base_a), anchor="mm")
        return im
    # ================= phase 2: two televisions ===================
    def env_icon(box, label, edge, a):
        _envelope(im, box, edge, a)
        if a > 0.01:
            text_a(im, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2),
                   label, f_tick, FG, a, anchor="mm")
    # labels — on dark pills: the room's own television is bright
    # behind the text and would wash white text out (M3)
    for cx in (198, 522):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle(
            [cx - 88, 160, cx + 88, 204], 12, fill=(10, 10, 14, 205))
        im.alpha_composite(lay)
    dr = ImageDraw.Draw(im)
    text_a(im, (198, 182), "HDR10", f_lab, FG, anchor="mm")
    text_a(im, (522, 182), "HDR10+", f_lab, FG, anchor="mm")
    env_icon((48, 210, 190, 242), "Static Metadata", GOLD, 1.0)
    drop = ease((t - A[2]) / 0.9) if t >= A[2] else 0.0
    env_icon((200, 210 + int(30 * drop), 342, 242 + int(30 * drop)),
             "Dynamic Layer", CYAN, 1.0 - drop)
    r_a = a_in(A[4], 0.6)
    env_icon((372, 210, 514, 242), "Static Metadata", GOLD, 1.0)
    env_icon((524, 210, 666, 242), "Dynamic Metadata", CYAN, r_a)
    # televisions: the same stream frame on both, in sync — the
    # HDR10 set graded through the one fixed curve, the HDR10+ set
    # re-graded through the current scene's own curve.
    cyc = int((t - A[2]) / 3.4) % 3
    sname, speak = STREAM4[cyc]
    frames = plate_frames(sname, (280, 200))
    raw_fr = frames[_pingpong_idx(t, 12.0, len(frames))]
    for x0, is_plus in ((48, False), (372, True)):
        box = (x0, 250, x0 + 300, 470)
        panel_box(dr, box, fill=PANEL, edge=EDGE, width=2)
        scr = (x0 + 10, 260, x0 + 290, 460)
        lut = scene_lut(speak) if is_plus else LUT_STATIC
        im.alpha_composite(grade(raw_fr, lut).convert("RGBA"),
                           (scr[0], scr[1]))
        dr = ImageDraw.Draw(im)
        dr.rectangle(scr, outline=EDGE, width=2)
        # mini curve plot inside the screen, top-left
        mp = (x0 + 20, 270, x0 + 180, 340)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle(
            [mp[0] - 5, mp[1] - 5, mp[2] + 5, mp[3] + 38], 6,
            fill=(10, 10, 14, 220))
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
                        MY(_static_curve(4000.0 * i / 48))) for i in range(n)]
                if len(pts) > 1:
                    dr.line(pts, fill=CYAN, width=3)
                text_a(im, (mp[0], mp[3] + 14), "One Fixed Curve",
                       F(FR, 12), MUT, a_in(A[3], 0.6))
        else:
            if t >= A[4]:
                cut_t = A[2] + (int((t - A[2]) / 3.4)) * 3.4
                du = clamp((t - max(cut_t, A[4])) / 0.9)
                n = max(2, int(49 * ease_out(du)))
                pts = [(MX(4000.0 * i / 48, MASTER_PEAK),
                        MY(_scene_curve(4000.0 * i / 48, speak)))
                       for i in range(n)]
                if len(pts) > 1:
                    dr.line(pts, fill=GREEN, width=3)
                text_a(im, (mp[0], mp[3] + 14),
                       f"Re-drawn — peak {speak:,}", F(FR, 12), MUT, r_a)
    if A[2] <= t < A[5]:
        na = a_in(A[2], 0.7)
        # dark pills behind the notes: in the tall cover-crop the
        # room's TV picture is bright behind them (M3)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle(
            [48, 478, 348, 530], 10, fill=(8, 8, 12, int(165 * na)))
        im.alpha_composite(lay)
        dr = ImageDraw.Draw(im)
        text_a(im, (198, 492), "Ignores the dynamic layer", f_tick, MUT,
               na, anchor="mm")
        text_a(im, (198, 514), "Static Fallback", f_tick, MUT, na,
               anchor="mm")
    if A[4] <= t < A[5]:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle(
            [372, 478, 672, 530], 10, fill=(8, 8, 12, int(165 * r_a)))
        im.alpha_composite(lay)
        dr = ImageDraw.Draw(im)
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
    assert abs(pq_eotf(0.5) - 92.6) < 2.0, pq_eotf(0.5)
    assert abs(_planned(FILM_MAXCLL) - TV_PEAK) < 2.0, _planned(FILM_MAXCLL)
    assert abs(_static_curve(MASTER_PEAK) - TV_PEAK) < 2.0, \
        _static_curve(MASTER_PEAK)
    assert abs(_scene_curve(4000, 249) - TV_PEAK) < 2.0
    assert abs(_scene_curve(249, 249) - 500.0) < 2.0
    print("curve anchors OK")
    only = os.environ.get("ONLY_BEATS")
    beats = [int(x) for x in only.split(",")] if only else [1, 2, 3, 4]
    for b in beats:
        render(b, {1: pbeat1, 2: pbeat2, 3: pbeat3, 4: pbeat4}[b])
    print("PORTRAIT CLIPS DONE")
