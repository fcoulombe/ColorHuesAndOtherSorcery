"""Animated clips for Episode 18 — What is HDR10 and HDR10+?
(1280x720 landscape).

Created Dec 6, 2026, from the owner-approved script draft of the
same day. Four beats rendered at FULL segment length (no looping
in the build), 30 fps true unique frames, timed from the ASR
sentence anchors in timings.json.

CINEMATIC REDO (Dec 28, 2026, owner order — HDR section redo):
every beat is re-based on photographic plates with the phenomenon
composited into the scene; diagrams survive only as glass panels
over the plates. On-screen wording/capitalization is IDENTICAL to
the Dec 6 build (numbers that the design requires to be measured
are measured — see beat 2); narration, audio, subtitles, timings
and cards are untouched. Only this file changed.

  Beat 1 — plate-cinema (theater) as the stage; the recipe
  assembles around a film frame showing plate-canyon: timeline,
  PQ mini-plot panel, Rec. 2020 panel, ten-step bit ramp,
  metadata block docking, badge lock; the view widens to a row of
  screens + a disc case carrying the badge (composited panels).
  Beat 2 — plate-window as "the film". ST 2086 panel + MaxCLL /
  MaxFALL MEASURED off the plate's own pixels (method below);
  the tone curve is drawn from the metadata endpoints and the
  plate is RE-GRADED through the curve live (per-channel LUT
  computed from the plate's linear light through the drawn
  curve). Metadata-off passes: hard clip (window blows flat),
  uniform squash (plate dims), then the planned curve returns.
  Beat 3 — film strip of REAL plates (candles / night / fireworks
  / window segments) squeezed under ONE static curve pinned by
  the fireworks scene's measured MaxCLL (4,000 nits); per-scene
  cards drop (each scene's measured MaxFALL), the curve re-draws
  at each cut and each scene's output cell re-grades through its
  own scene curve — the candle cells at their own cut included.
  Beat 4 — plate-tvroom with two composited TV panels playing the
  same cycling stream (plate-window / plate-candles /
  plate-fireworks frames): the HDR10 set plays under one fixed
  curve, the HDR10+ set re-plans (mini-curve + re-grade) at
  every cut.

MEASUREMENT (beat 2, plate-window, full resolution, all 240
frames): pixels decoded to linear light (sRGB EOTF), luminance
Y = 0.2126R + 0.7152G + 0.0722B, scaled so the ST 2086 mastering
peak (4,000 nits) is 1.0. MaxCLL = brightest single pixel =
1.0000 -> 4,000 nits (the sun flare saturates the master).
MaxFALL = brightest frame average = 0.1429 -> 572 nits.
Beat 3/4 per-scene planning numbers are the same measurement per
scene segment (MaxFALL): candles 248 / 242 / 224, night 40,
fireworks 410, window 567 (segment values); whole-plate MaxFALL
for beat 4: window 572, candles 249, fireworks 412.

GRADE (owner art direction, Dec 28, 2026): HDR is deep contrast
and shine, so the plates were chosen for genuine in-frame range
(a specular source and a near-black region in the same shot:
blown window vs black room, candle flames, fireworks over black
water, a glowing TV in a dark room, wet night street) and are
shown punchy — deep blacks with shadow detail, brilliant
speculars. Backdrop dims use power-curve LUTs that hold the
highlights (never flat multiplies). The planned grades keep the
plates' contrast; the metadata-off squash is deliberately the
opposite — a uniform 4:1 linear squash that reads as a GRADE
failure (dim and flat) against the planned curve, and the clip
pass genuinely blows the window plate's window to flat white.

Text discipline (doc-review/text-fix-patterns-2026-12-27.md):
M1 hdr_gate() on beat-start top-zone text, M2 end-gated band
lines, M3 chip/headline clearance, M4 sub-line gaps, M5 bottom
zone y 585-640 single owner, M6 shrink-to-fit chips.

Standard-name chips fire at the ASR word onsets of the spoken
designations: ST 2084 and CTA-861.3 (shown only) in beat 1;
ST 2086, MaxCLL, MaxFALL in beat 2; ST 2094-40 in beat 3.

PIL + numpy + stdlib only (the Mac build must run this). Plates
are read through the PlateReader below (slow-played forward, no
loop join) or pre-decoded at display size for small cells.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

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
TAIL_PAD = {1: 0.16, 2: 0.40, 3: 0.10}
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

_TJ = None
def _timings():
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ

def anchors(idx):
    """Sentence start times (fitted) for beat idx, from timings.json."""
    return [s["start"] for s in _timings()["beats"][idx - 1]["sentences"]]

def word_onset(idx, sent, word):
    """Fitted onset of DISPLAY word `word` (0-based) of sentence
    `sent` (0-based) in beat idx — the chip timing basis."""
    return _timings()["beats"][idx - 1]["sentences"][sent]["word_starts"][word]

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
    # free plate readers / pre-decoded frames before the next beat
    _PLATES.clear(); _FRAMES_CACHE.clear()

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

def tw(font, text):
    return _scratch.textlength(text, font=font)

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def glass_panel(im, box, alpha=215, edge=EDGE, r=14, width=2):
    """A semi-transparent dark panel composited over a plate (the
    in-scene glass-panel idiom): the plate stays faintly visible
    around/behind it while panel content stays fully legible."""
    x0, y0, x1, y1 = [int(v) for v in box]
    lay = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
    dr = ImageDraw.Draw(lay)
    dr.rounded_rectangle([0, 0, x1 - x0 - 1, y1 - y0 - 1], r,
                         fill=(16, 16, 22, alpha),
                         outline=edge + (255,), width=width)
    im.alpha_composite(lay, (x0, y0))
    return ImageDraw.Draw(im)

def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

def name_chip(im, x, y, name, sub, edge, a):
    """Timed name plate for a spoken standard designation (Dec 5,
    2026 standing rule): dark (26,26,34) rounded chip — designation
    in bold white 30 px, muted 18 px caption under it, 3 px outline
    in a standard color — fading in over 0.35 s with a 10 px rise.
    The width fits the wider of the two text lines (auto-sized, so
    M6 overflow is impossible by construction)."""
    if a <= 0:
        return
    f_n, f_s = F(FB, 30), F(FR, 18)
    w = int(max(tw(f_n, name), tw(f_s, sub))) + 48
    lay = Image.new("RGBA", (w + 4, 88), (0, 0, 0, 0))
    dr = ImageDraw.Draw(lay)
    dr.rounded_rectangle([2, 2, w + 2, 86], 10, fill=(26, 26, 34, 255),
                         outline=edge + (255,), width=3)
    dr.text((26, 13), name, font=f_n, fill=FG + (255,))
    dr.text((26, 53), sub, font=f_s, fill=MUT + (255,))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(lay, (int(x), int(y + (1 - ease(a)) * 10)))

def chip_env(t, onset, out_at=None, hold=3.2):
    """Chip envelope: fade+rising in from `onset` (0.35 s), hold,
    fade out over 0.6 s ending at out_at (default onset+hold)."""
    if t < onset:
        return 0.0
    a = ease((t - onset) / 0.35)
    end = out_at if out_at is not None else onset + hold
    if t > end - 0.6:
        a = min(a, 1 - ease((t - (end - 0.6)) / 0.6))
    return a

# ------------------------------------------------------------------
# Text-fix patterns (Dec 27, 2026): M1 header gate + shared bands.
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the build's header pill has fully faded out (2.9 s),
    then an eased fade-in. Multiply into the alpha of every
    beat-start top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def _band_profile(top, full_from, full_to, bottom, peak):
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < top:
            a = 0.0
        elif y < full_from:
            a = (y - top) / max(1, full_from - top)
        elif y <= full_to:
            a = 1.0
        elif y < bottom:
            a = 1.0 - (y - full_to) / max(1, bottom - full_to)
        else:
            a = 0.0
        prof[y] = a * peak
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")


# Soft black band over the lower frame (band-line legibility over
# bright plate footage) and over the top (header/title zone).
BAND = _band_profile(515, 575, 640, 675, 120)
TOPBAND = _band_profile(0, 0, 70, 200, 110)
# _band_profile's ramp logic is top-down; TOPBAND needs the mirror:
def _top_band():
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 70:
            a = 1.0
        elif y < 200:
            a = 1.0 - (y - 70) / 130.0
        else:
            a = 0.0
        prof[y] = a * 110.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")


TOPBAND = _top_band()


def _paste_band(im, a, band=BAND):
    if a <= 0:
        return
    b = band
    if a < 0.999:
        b = band.copy()
        b.putalpha(b.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(b, (0, 0))


# ------------------------------------------------------------------
# Cinematic plates (generated, 1280x720, 24 fps, 10 s, in clips/).
# Full-frame plates are SLOW-PLAYED once across the beat through
# the PlateReader (forward-only streaming — no loop join, no
# cache); small cells use frames pre-decoded at display size.
class PlateReader:
    """Sequential frame source for one plate clip (the
    hdr-color-data idiom). The render loop asks for frames in
    increasing source-time order (slow-play), so frames stream
    from an ffmpeg rawvideo pipe and are only ever read forward.
    """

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
    """The plate played once, slowed to span the whole beat."""
    return _plate(name).frame(min(t * 10.0 / span, 9.99)).convert("RGBA")


_FRAMES_CACHE = {}


def plate_frames(name, size):
    """All frames of a plate pre-decoded at `size` (one ffmpeg
    pass) for small-cell / screen use where access is random
    (ping-pong, cycling). Cached per (name, size); the cache is
    dropped after every beat render."""
    key = (name, size)
    if key in _FRAMES_CACHE:
        return _FRAMES_CACHE[key]
    w, h = size
    proc = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", os.path.join(CLIPS, name),
         "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt",
         "rgb24", "-"], capture_output=True)
    raw = proc.stdout
    n = len(raw) // (w * h * 3)
    frames = [Image.frombytes("RGB", (w, h),
                              raw[i * w * h * 3:(i + 1) * w * h * 3])
              for i in range(n)]
    _FRAMES_CACHE[key] = frames
    return frames


def _pingpong_idx(t, rate, n):
    """Ping-pong frame index over a list of n frames (no loop
    join): forward then backward at `rate` source-frames per
    output second."""
    u = (t * rate) % (2 * (n - 1))
    return int(u) if u < n else int(2 * (n - 1) - u)


# ------------------------------------------------------------------
# The PQ EOTF (SMPTE ST 2084) — beat 1's mini curve draws from the
# real function (constants on screen only, never spoken).
M1 = 0.1593017578125; M2 = 78.84375
C1 = 0.8359375; C2 = 18.8515625; C3 = 18.6875

def pq_eotf(n):
    n = clamp(n)
    nm = n ** (1.0 / M2)
    num = max(nm - C1, 0.0)
    den = C2 - C3 * nm
    return 10000.0 * (num / den) ** (1.0 / M1) if num > 0 else 0.0

# CIE 1931 spectral locus (bt-standards table) + Rec. 2020.
LOCUS = [(0.174, 0.005), (0.173, 0.005), (0.171, 0.005), (0.164, 0.011),
         (0.157, 0.018), (0.144, 0.030), (0.124, 0.058), (0.091, 0.133),
         (0.045, 0.295), (0.008, 0.538), (0.014, 0.750), (0.074, 0.834),
         (0.155, 0.806), (0.230, 0.754), (0.302, 0.692), (0.373, 0.625),
         (0.444, 0.555), (0.513, 0.487), (0.575, 0.424), (0.627, 0.373),
         (0.665, 0.335), (0.691, 0.308), (0.707, 0.293), (0.726, 0.274),
         (0.735, 0.265)]
REC2020 = [(0.708, 0.292), (0.170, 0.797), (0.131, 0.046)]

# ------------------------------------------------------------------
# Honest re-grading. A plate frame's pixels are decoded to linear
# light (sRGB EOTF); linear 1.0 is the mastering peak (4,000
# nits). A tone curve maps scene nits -> display nits (TV peak
# 1,000); the result is re-encoded for display. The mapping is a
# pure per-channel scalar function, so each curve is baked into a
# 256-entry LUT once and applied to the plate's own pixels —
# the grade demos are re-grades of the actual plate, never a
# synthetic substitute.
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
    """Apply a tone-curve LUT to a plate frame (RGB or RGBA PIL
    image); returns an RGB image."""
    arr = np.asarray(img.convert("RGB"))
    return Image.fromarray(lut[arr], "RGB")


def gradient_strip(im, box, curve=None, peak=1.0, dim=1.0):
    """A horizontal luminance gradient (the picture values), mapped
    through `curve` (input 0..1 -> output 0..1) when given, scaled
    by `peak` (share of the output range the scene occupies) and
    `dim` (an overall squash factor)."""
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



# ==================================================================
# BEAT 1 — The open baseline (over plate-cinema; the film frame is
# plate-canyon)
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = plate_slow("plate-cinema.mp4", t, seg_dur(1))
    _paste_band(im, 1.0, TOPBAND)

    if t >= A[9]:
        u = ease((t - A[9]) / 0.9)
        if u < 1.0:
            _beat1_stage_a(im, t, A)
            top = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            _beat1_stage_b(top, t, A)
            top.putalpha(top.split()[3].point(lambda v: int(v * u)))
            im.alpha_composite(top)
        else:
            _beat1_stage_b(im, t, A)
        return im
    _beat1_stage_a(im, t, A)
    return im


def _canyon_frame(t):
    """The film frame: plate-canyon at the recipe frame's size,
    ping-ponged."""
    frames = plate_frames("plate-canyon.mp4", (500, 280))
    return frames[_pingpong_idx(t, 12.0, len(frames))].convert("RGBA")


def _beat1_stage_a(im, t, A):
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_tag = F(FB, 28)

    def a_in(start, dur=0.7):
        return ease((t - start) / dur)

    # ---- timeline (top zone: gated until the header pill is gone,
    # M1) ----
    ty = 86
    dr.line([110, ty, 1170, ty], fill=EDGE, width=3)
    for yr, x, lit_at in (("2014", 330, None), ("2015", 610, A[3])):
        lit = 1.0 if lit_at is None else a_in(lit_at, 0.5)
        col = mix(MUT, GOLD, lit) if lit_at is not None else (110, 110, 116)
        dr.line([x, ty - 12, x, ty + 12], fill=col, width=3)
        text_a(im, (x, ty - 46), yr, f_lab, col, hdr_gate(t), anchor="mm")
    if t >= A[3]:
        text_a(im, (610, ty + 22), "Consumer Technology Association",
               f_sm, FG, a_in(A[3]), anchor="mm")
    # ---- the two name tags ----
    if t < A[1]:
        text_a(im, (W / 2, 122), "Two names — one beat in the HDR episode",
               f_sm, MUT, a_in(0.0) * hdr_gate(t), anchor="mm")
    dim = a_in(A[1], 0.8) if t >= A[1] else 0.0
    for lab, box, is_plus in (("HDR10", (450, 140, 640, 196), False),
                              ("HDR10+", (660, 140, 850, 196), True)):
        d = dim if is_plus else 0.0
        edge = mix(EDGE, GOLD, (a_in(A[2], 0.6) if not is_plus else 0.0))
        panel_box(dr, box, fill=mix(PANEL, (14, 14, 18), d), edge=edge, width=3)
        text_a(im, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2),
               lab, f_tag, mix(FG, (120, 120, 126), d), anchor="mm")
    # ---- the picture frame: plate-canyon on the theater stage ----
    frame = (390, 235, 890, 515)
    im.alpha_composite(_canyon_frame(t), (frame[0], frame[1]))
    dr.rectangle(frame, outline=FG, width=3)
    # ---- PQ mini-plot (sentence 5) — glass panel over the plate --
    if t >= A[4]:
        pa = a_in(A[4], 0.6)
        dr = glass_panel(im, (105, 235, 350, 410),
                         alpha=int(232 * pa), edge=mix(BG, EDGE, pa))
        px, py, pw, ph = 128, 262, 199, 116
        def X(c): return px + pw * c
        def Y(lum):
            lum = max(lum, 0.1)
            return py + ph - ph * (math.log10(lum) + 1) / 5
        dr.line([px, py + ph, px + pw, py + ph], fill=mix(BG, EDGE, pa), width=2)
        dr.line([px, py, px, py + ph], fill=mix(BG, EDGE, pa), width=2)
        du = clamp((t - A[4]) / max(0.1, (A[5] - A[4]) * 0.95))
        n = max(2, int(49 * ease_out(du)))
        pts = [(X(i / 48), Y(pq_eotf(i / 48))) for i in range(n)]
        if len(pts) > 1:
            dr.line(pts, fill=mix(BG, CYAN, pa), width=3)
        text_a(im, (227, 424), "PQ curve", f_sm, FG, pa, anchor="mm")
    # ---- chromaticity + Rec. 2020 (sentence 6) — glass panel -----
    if t >= A[5]:
        ca = a_in(A[5], 0.6)
        dr = glass_panel(im, (930, 235, 1175, 410),
                         alpha=int(232 * ca), edge=mix(BG, EDGE, ca))
        def CX(x): return 948 + x * 280
        def CY(y): return 398 - y * 178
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
        text_a(im, (1052, 424), "Rec. 2020 color", f_sm, FG, ca, anchor="mm")
    # ---- ten-bit ramp (sentence 7) ----
    if t >= A[6]:
        ra = a_in(A[6], 0.5)
        rx0, ry0, rw = 390, 545, 500
        nfill = int(10 * clamp((t - A[6]) / max(0.1, (A[7] - A[6]) * 0.9)) + 0.0001)
        for i in range(10):
            v = 30 + int(215 * (i + 1) / 10)
            col = (v, v, v) if i < nfill else (24, 24, 30)
            dr.rectangle([rx0 + i * (rw // 10), ry0,
                          rx0 + (i + 1) * (rw // 10) - 2, ry0 + 45],
                         fill=mix(BG, col, ra), outline=mix(BG, EDGE, ra))
        text_a(im, (905, 556), "10-bit", f_lab, FG, ra)
    # ---- metadata block docks (sentence 8) ----
    if t >= A[7]:
        ma = a_in(A[7], 0.7)
        mx = 950 - 135 * ease_out(ma)
        box = (mx, 290, mx + 135, 380)
        panel_box(dr, box, fill=(26, 26, 34), edge=GOLD, width=2)
        for i in range(3):
            yy = 312 + i * 22
            dr.line([mx + 16, yy, mx + 119, yy], fill=MUT, width=4)
        text_a(im, (mx + 67, 388), "metadata", f_sm, FG, ma, anchor="mm")
    # ---- the recipe locks into a badge (sentence 9) ----
    if t >= A[8]:
        ba = a_in(A[8], 0.7)
        _paste_band(im, ba)
        text_a(im, (W / 2, 636),
               "HDR10 = PQ + Rec. 2020 + 10-bit + static metadata",
               F(FB, 27), GOLD, ba, anchor="mm")
        text_a(im, (W / 2, 676), "Open — free for anyone to build to",
               f_sm, MUT, ba, anchor="mm")
    # ---- chips ----
    cta_on = word_onset(1, 3, 4)
    st_on = word_onset(1, 4, 3)
    name_chip(im, 105, 470, "CTA-861.3", "HDR static metadata extensions",
              GOLD, chip_env(t, cta_on, out_at=st_on))
    name_chip(im, 105, 470, "ST 2084", "The PQ Transfer Function",
              CYAN, chip_env(t, st_on, hold=3.4))


def _beat1_stage_b(im, t, A):
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21)
    def a_in(start, dur=0.7):
        return ease((t - start) / dur)
    # soft scrim behind the headlines: the cinema screen is white
    # where the lines cross it (M3 — text must clear the plate)
    su = a_in(A[9] + 0.3)
    if su > 0:
        scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(scrim).rounded_rectangle(
            [270, 158, 1010, 262], 14, fill=(8, 8, 12, int(120 * su)))
        im.alpha_composite(scrim)
        dr = ImageDraw.Draw(im)
    text_a(im, (W / 2, 196), "The baseline format on every Ultra HD Blu-ray",
           f_lab, FG, a_in(A[9] + 0.3), anchor="mm")
    text_a(im, (W / 2, 232), "The one HDR format every HDR display is expected to play",
           f_sm, MUT, a_in(A[9] + 0.5), anchor="mm")
    canyon = _canyon_frame(t)
    for i, x in enumerate((90, 480, 870)):
        sa = a_in(A[9] + 0.15 + i * 0.18, 0.6)
        box = (x, 270, x + 320, 470)
        panel_box(dr, box, fill=mix(BG, PANEL, sa), edge=mix(BG, EDGE, sa))
        sc = canyon.resize((292, 120))
        if sa < 0.999:
            sc.putalpha(sc.split()[3].point(lambda v: int(v * sa)))
        im.alpha_composite(sc.convert("RGBA"), (x + 14, 284))
        dr = ImageDraw.Draw(im)
        dr.rectangle((x + 14, 284, x + 306, 404),
                     outline=mix(BG, EDGE, sa), width=2)
        text_a(im, (x + 160, 436), "HDR10", F(FB, 22), mix(BG, GOLD, sa),
               anchor="mm")
    # disc case
    da = a_in(A[9] + 0.7, 0.6)
    panel_box(dr, (565, 500, 695, 630), fill=mix(BG, PANEL, da),
              edge=mix(BG, GOLD, da), width=2)
    sc = canyon.resize((102, 60))
    if da < 0.999:
        sc.putalpha(sc.split()[3].point(lambda v: int(v * da)))
    im.alpha_composite(sc.convert("RGBA"), (579, 514))
    dr = ImageDraw.Draw(im)
    text_a(im, (630, 600), "HDR10", F(FB, 16), mix(BG, FG, da), anchor="mm")
    text_a(im, (712, 552), "Ultra HD Blu-ray", f_sm, FG, da)
    if t >= A[10]:
        _paste_band(im, a_in(A[10], 0.8))
        text_a(im, (W / 2, 676), "Whatever else a screen supports, it supports this.",
               f_lab, FG, a_in(A[10], 0.8), anchor="mm")



# ==================================================================
# BEAT 2 — Metadata steers the curve (over plate-window, the film)
# ==================================================================
MASTER_PEAK = 4000.0     # mastering display (ST 2086 max luminance)
# MEASURED off plate-window's own pixels (method in the module
# docstring): the brightest single pixel saturates the master;
# the brightest frame average is 0.1429 of the mastering peak.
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
    """The one static curve of beat 3: planned around the film's
    measured MaxCLL (the fireworks burst, 4,000 nits)."""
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

LUT_PLANNED = _grade_lut(lambda x: _planned(x))
LUT_CLIP = _grade_lut(_clip_c)
LUT_SQUASH = _grade_lut(_squash)
LUT_STATIC = _grade_lut(_static_curve)


def _dim_lut(gamma):
    """Backdrop dim that grades FOR PUNCH (owner art direction,
    Dec 28, 2026 — HDR is deep contrast and shine): a power
    curve, never a flat multiply. Blacks go deeper, mids fall
    away, and specular highlights are held, so a dimmed backdrop
    keeps the footage's own contrast instead of flattening it."""
    v = np.arange(256, dtype=np.float32) / 255.0
    return np.clip(np.round((v ** gamma) * 255.0), 0, 255).astype(np.uint8)


DIM_LUT_BACK = _dim_lut(1.8)   # beat 3 candle backdrop
DIM_LUT_ROOM = _dim_lut(1.3)   # beat 4 TV-room backdrop
_SCENE_LUTS = {}

def scene_lut(peak):
    if peak not in _SCENE_LUTS:
        _SCENE_LUTS[peak] = _grade_lut(lambda x: _scene_curve(x, peak))
    return _SCENE_LUTS[peak]

# Beat-2 panel B: five frames of the film (plate-window itself) and
# their frame averages, measured live from the plate's pixels at
# render time (linear luminance mean of each shown frame).
_B2_THUMBS = None

def _b2_thumbs():
    global _B2_THUMBS
    if _B2_THUMBS is not None:
        return _B2_THUMBS
    frames = plate_frames("plate-window.mp4", (64, 64))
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

def beat2(t):
    A = anchors(2)
    D = seg_dur(2)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_head = F(FB, 24); f_tick = F(FR, 17)

    def a_in(start, dur=0.7):
        return ease((t - start) / dur)

    s3_len = (A[3] - A[2]) if len(A) > 3 else 10.0
    s4_len = (A[4] - A[3]) if len(A) > 4 else 10.0
    half9 = A[9] + 0.5 * ((A[10] - A[9]) if len(A) > 10 else 8.0)

    # ---- the film itself: plate-window, re-graded live through
    # whichever curve is on stage (from sentence 8 on) ----
    raw = plate_slow("plate-window.mp4", t, D)
    if t < A[7]:
        base = raw
    elif t < A[8]:
        base = raw                       # plot appears; picture still raw
    elif t < A[9]:
        u = ease((t - A[8]) / max(0.1, (A[9] - A[8]) * 0.9))
        base = Image.blend(raw.convert("RGB"),
                           grade(raw, LUT_PLANNED), u).convert("RGBA")
    elif t < half9:
        base = grade(raw, LUT_CLIP).convert("RGBA")
    elif t < A[10]:
        base = grade(raw, LUT_SQUASH).convert("RGBA")
    else:
        u = ease((t - A[10]) / 0.6)
        base = Image.blend(grade(raw, LUT_SQUASH).convert("RGB"),
                           grade(raw, LUT_PLANNED), u).convert("RGBA")
    im = base
    dr = ImageDraw.Draw(im)

    meta_dim = 0.0
    if t >= A[9]:
        meta_dim = 0.55 * ease((t - A[9]) / 0.6)
    if t >= A[10]:
        meta_dim = 0.55 * (1 - ease((t - A[10]) / 0.6))
    panel_a = 1.0 - meta_dim

    # ================= left: the two parts of the metadata ========
    if t >= A[1]:
        pa = a_in(A[1], 0.7) * panel_a
        # --- panel A: the mastering display (ST 2086). The glass
        # fill keeps its full alpha (only the CONTENT dims with
        # panel_a): thinning the fill over a bright plate would
        # wash the panel white instead of receding it. ---
        dr = glass_panel(im, (80, 140, 470, 362),
                         alpha=int(225 * a_in(A[1], 0.7)),
                         edge=mix(BG, EDGE, pa))
        text_a(im, (100, 156), "Mastering display", f_head, mix(BG, FG, pa))
        text_a(im, (100, 192), "The screen the film was finished on",
               f_tick, mix(BG, MUT, pa))
        if t >= A[2]:
            fa = a_in(A[2] + 0.10 * s3_len, 0.6) * panel_a
            tri = [(118, 262), (196, 218), (238, 262)]
            dr.line(tri + [tri[0]], fill=mix(BG, MUT, fa), width=2)
            for (cx, cy), col in zip(tri, [(255, 92, 80), (110, 220, 130),
                                           (110, 150, 255)]):
                dr.ellipse([cx - 6, cy - 6, cx + 6, cy + 6],
                           fill=mix(BG, col, fa))
            text_a(im, (262, 234), "primaries", f_sm, mix(BG, FG, fa))
            fa = a_in(A[2] + 0.42 * s3_len, 0.6) * panel_a
            dr.ellipse([112, 288, 124, 300], fill=mix(BG, FG, fa))
            text_a(im, (262, 280), "White Point", f_sm, mix(BG, FG, fa))
            fa = a_in(A[2] + 0.68 * s3_len, 0.6) * panel_a
            text_a(im, (100, 316), "Brightest it could show — 4,000 nits",
                   f_tick, mix(BG, FG, fa))
            text_a(im, (100, 340), "Darkest — 0.0005 nits",
                   f_tick, mix(BG, FG, fa))
        # --- panel B: the film itself (frames of the plate) ---
        dr = glass_panel(im, (80, 382, 470, 632),
                         alpha=int(225 * a_in(A[1], 0.7)),
                         edge=mix(BG, EDGE, pa))
        text_a(im, (100, 398), "The film itself", f_head, mix(BG, FG, pa))
        if t >= A[3]:
            fa = a_in(A[3], 0.6) * panel_a
            thumbs = _b2_thumbs()
            amax = max(th[1] for th in thumbs) or 1.0
            for i, (fr, avg, (bx, by)) in enumerate(thumbs):
                fx = 100 + i * 72
                th = fr.resize((64, 64)).convert("RGBA")
                if fa < 0.999:
                    th.putalpha(th.split()[3].point(lambda v: int(v * fa)))
                im.alpha_composite(th, (fx, 436))
                dr = ImageDraw.Draw(im)
                dr.rectangle([fx, 436, fx + 64, 500],
                             outline=mix(BG, EDGE, fa), width=2)
                bh = 4 + int(20 * avg / amax)
                glow = (i == 2 and t >= A[3] + 0.62 * s4_len)
                dr.rectangle([fx + 4, 530 - bh, fx + 60, 530],
                             fill=mix(BG, BLUE if glow else (90, 90, 100), fa))
            # scan sweep across the strip
            if t < A[3] + 0.45 * s4_len:
                sx = 100 + 356 * clamp((t - A[3]) / (0.45 * s4_len))
                dr.line([sx, 430, sx, 536], fill=mix(BG, CYAN, fa), width=2)
            # the brightest single pixel flashes in the middle frame
            # (position measured as that frame's own argmax)
            if t >= A[3] + 0.35 * s4_len:
                fl = 0.55 + 0.45 * math.sin(t * 7.0)
                bx, by = thumbs[2][2]
                px_ = 100 + 2 * 72 + int(bx * 64 / 64)
                py_ = 436 + int(by * 64 / 64)
                dr.rectangle([px_ - 5, py_ - 5, px_ + 5, py_ + 5],
                             fill=mix(BG, (255, 255, 255),
                                      fa * (0.6 + 0.4 * fl)))
                text_a(im, (100, 548),
                       "MaxCLL — brightest single pixel · 4,000 nits",
                       f_tick, mix(BG, CYAN, fa))
            if t >= A[3] + 0.62 * s4_len:
                fa2 = a_in(A[3] + 0.62 * s4_len, 0.6) * panel_a
                text_a(im, (100, 578),
                       "MaxFALL — brightest frame average · 572 nits",
                       f_tick, mix(BG, BLUE, fa2))
    # ================= right: the stage ===========================
    # S1-S4: the metadata block, whole, until the pixels take over
    if t < A[4]:
        ba = 1.0
        if t >= A[1]:
            ba = 0.55          # recedes once its two parts are on stage
        if t >= A[4] - 0.4:
            ba = 0.55 * (1.0 - ease((t - (A[4] - 0.4)) / 0.4))
        panel_box(dr, (755, 250, 955, 350), fill=mix(BG, (26, 26, 34), ba),
                  edge=mix(BG, GOLD, ba), width=2)
        for i in range(3):
            yy = 278 + i * 26
            dr.line([781, yy, 929, yy], fill=mix(BG, MUT, ba), width=5)
        text_a(im, (855, 368), "metadata", f_lab, mix(BG, FG, ba), anchor="mm")
    # S2: arrows from the block to the two panels
    if A[1] <= t < A[2] + 0.5:
        aa = a_in(A[1], 0.6)
        arrow(dr, (740, 280), (486, 250), fill=mix(BG, MUT, aa), width=3)
        arrow(dr, (740, 330), (486, 500), fill=mix(BG, MUT, aa), width=3)
    # ---- upper stage: pixels, absolute bar, television bar -------
    upper_a = 1.0
    if t >= A[7]:
        upper_a = 1.0 - ease((t - A[7]) / 0.7)
    if upper_a > 0 and t >= A[4]:
        dr = glass_panel(im, (540, 150, 1210, 560),
                         alpha=int(210 * upper_a * a_in(A[4], 0.6)),
                         edge=mix(BG, EDGE, upper_a))
        # S5: the pixel row — untouched
        pa = a_in(A[4], 0.6) * upper_a
        vals = [0.08, 0.21, 0.35, 0.47, 0.58, 0.72, 0.86, 0.97]
        for i, v in enumerate(vals):
            x = 560 + i * 78
            g = int(40 + 205 * v)
            dr.rectangle([x, 176, x + 58, 234],
                         fill=mix(BG, (g, g, g), pa),
                         outline=mix(BG, EDGE, pa), width=2)
            text_a(im, (x + 29, 242), f"{v:.2f}", f_tick,
                   mix(BG, MUT, pa), anchor="mm")
        # a small lock: the values do not change
        dr.rounded_rectangle([560, 268, 588, 300], 5,
                             outline=mix(BG, GOLD, pa), width=3)
        dr.arc([566, 254, 582, 278], 180, 360, fill=mix(BG, GOLD, pa), width=3)
        text_a(im, (600, 272), "The pixels — unchanged", f_sm,
               mix(BG, FG, pa))
        # S6: the absolute bar (log scale 0.1 .. 10,000 nits)
        if t >= A[5]:
            ba = a_in(A[5], 0.7) * upper_a
            bx0, bx1, by = 560, 1190, 336
            def LX(lum):
                return bx0 + (bx1 - bx0) * (math.log10(max(lum, 0.1)) + 1) / 5
            gradient_strip(im, (bx0, by, bx1, by + 34),
                           curve=lambda u: u ** 0.55)
            dr = ImageDraw.Draw(im)
            for lum, lab in ((1, "1"), (100, "100"), (10000, "10,000")):
                dr.line([LX(lum), by + 38, LX(lum), by + 46],
                        fill=mix(BG, MUT, ba), width=2)
                text_a(im, (LX(lum), by + 50), lab, f_tick,
                       mix(BG, MUT, ba), anchor="mm")
            dr.line([LX(4000), by - 12, LX(4000), by + 34],
                    fill=mix(BG, GOLD, ba), width=3)
            _ml = "Mastering Display — 4,000 nits"
            text_a(im, (LX(4000) - tw(f_tick, _ml) / 2, by - 42), _ml,
                   f_tick, mix(BG, GOLD, ba), anchor="mm")
            text_a(im, (bx0, by + 74),
                   "PQ — absolute: every value is a real brightness",
                   f_sm, mix(BG, FG, ba))
            # S7: the television's own, smaller bar
            if t >= A[6]:
                ta = a_in(A[6], 0.7) * upper_a
                gradient_strip(im, (bx0, 452, LX(1000), 486),
                               curve=lambda u: u ** 0.55)
                dr = ImageDraw.Draw(im)
                text_a(im, (bx0, 496), "Your television — 1,000 nits",
                       f_sm, mix(BG, FG, ta))
                text_a(im, (bx0, 528),
                       "It re-plans the picture for its own, smaller range",
                       f_sm, mix(BG, MUT, ta))
    # ---- the tone-curve plot (from sentence 8) --------------------
    if t >= A[7]:
        ca = a_in(A[7], 0.7)
        dr = glass_panel(im, (560, 96, 1210, 520),
                         alpha=int(225 * ca), edge=mix(BG, EDGE, ca))
        px, py, pw, ph = 590, 180, 580, 290   # plot area; y down = 470
        def X(v): return px + pw * v / MASTER_PEAK
        def Y(v): return (py + ph) - ph * v / 1200.0
        for gv in (0, 1000, 2000, 3000, 4000):
            dr.line([X(gv), py, X(gv), py + ph], fill=(30, 30, 38), width=1)
            text_a(im, (X(gv), py + ph + 10), f"{gv:,}", f_tick, MUT,
                   ca, anchor="mm")
        text_a(im, (px + pw / 2, py + ph + 38), "Input — the film (nits)",
               f_tick, MUT, ca, anchor="mm")
        dr.line([px, py + ph, px + pw, py + ph], fill=mix(BG, EDGE, ca), width=2)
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
        text_a(im, (px + 6, Y(TV_PEAK) - 28), "Television Peak — 1,000",
               f_tick, mix(BG, GOLD, ca))
        if t < A[9] or t >= A[10]:
            text_a(im, (590, 108), "Tone mapping — the metadata is its input",
                   f_sm, FG, ca)
        # which curve is on stage: planned, then the two bad
        # metadata-off passes, then the planned curve returns
        phase = "planned"
        if A[9] <= t < A[10]:
            phase = "clip" if t < half9 else "squash"
            text_a(im, (590, 108), "Without the metadata, it would be guessing",
                   f_sm, RED, a_in(A[9], 0.5))
        curve = {"planned": _planned, "clip": _clip_c,
                 "squash": _squash}[phase]
        col = {"planned": CYAN, "clip": RED, "squash": RED}[phase]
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
            # a value travels the curve
            u = ((t - A[8]) * 0.55) % 1.0
            vx = u * FILM_MAXCLL
            dr.ellipse([X(vx) - 6, Y(curve(vx)) - 6, X(vx) + 6,
                        Y(curve(vx)) + 6], fill=FG)
        # gradient strips: in / out
        def out_curve(u):
            return (curve(u * FILM_MAXCLL) / TV_PEAK) ** 0.6
        gradient_strip(im, (560, 566, 1200, 598),
                       curve=lambda u: u ** 0.6)
        gradient_strip(im, (560, 618, 1200, 650), curve=out_curve)
        dr = ImageDraw.Draw(im)
        text_a(im, (512, 570), "in", f_tick, MUT, ca)
        text_a(im, (512, 622), "out", f_tick, MUT, ca)
        if phase == "clip":
            text_a(im, (880, 536), "Clipping — highlights flatten to white",
                   f_sm, RED, ca, anchor="mm")
        if phase == "squash":
            text_a(im, (880, 536), "Squashing — the whole picture dims",
                   f_sm, RED, ca, anchor="mm")
        # closing lines
        if t >= A[10]:
            _paste_band(im, a_in(A[10], 0.8))
            text_a(im, (W / 2, 682),
                   "The metadata changes no pixel. It steers the "
                   "calculation every pixel passes through.",
                   F(FB, 24), FG, a_in(A[10], 0.8), anchor="mm")
    # ---- chips ----
    name_chip(im, 860, 576, "ST 2086", "Mastering Display Color Volume",
              GOLD, chip_env(t, word_onset(2, 2, 4), hold=3.4))
    name_chip(im, 860, 576, "MaxCLL", "Maximum Content Light Level",
              CYAN, chip_env(t, word_onset(2, 3, 7),
                             out_at=word_onset(2, 3, 16)))
    name_chip(im, 860, 576, "MaxFALL", "Maximum Frame-Average Light Level",
              BLUE, chip_env(t, word_onset(2, 3, 16), hold=3.4))
    return im



# ==================================================================
# BEAT 3 — Scene by scene (film strip of real plates)
# ==================================================================
# (plate, segment start frame, measured MaxFALL of that segment —
# the scene's planning number; the film's MaxCLL, measured off the
# fireworks burst, is 4,000 nits and pins the static curve.)
SCENES3 = [("plate-candles.mp4", 0, 248), ("plate-night.mp4", 60, 40),
           ("plate-candles.mp4", 120, 224), ("plate-fireworks.mp4", 0, 410),
           ("plate-window.mp4", 180, 567), ("plate-candles.mp4", 60, 242)]
CELL_W, CELL_H = 170, 108

def _scene_frame(si, t, size=(CELL_W, CELL_H)):
    """The current frame of scene si: its plate segment, ping-
    ponged inside the segment (no loop join)."""
    name, start, _peak = SCENES3[si]
    frames = plate_frames(name, size)
    u = (t * 12.0) % 118.0
    off = int(u) if u < 60 else int(118.0 - u)
    return frames[min(start + off, len(frames) - 1)]

def beat3(t):
    A = anchors(3)
    # backdrop: the candle plate behind the panels, dimmed with
    # the punch power-LUT (blacks deepen, flame speculars hold)
    bg = plate_slow("plate-candles.mp4", t, seg_dur(3))
    im = Image.fromarray(DIM_LUT_BACK[np.asarray(bg.convert("RGB"))],
                         "RGB").convert("RGBA")
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_tick = F(FR, 17); f_head = F(FB, 24)

    def a_in(start, dur=0.7):
        return ease((t - start) / dur)

    dynamic = t >= A[7]
    # ---- which scene the playhead is on (dynamic phase) ----------
    active = None
    if t >= A[9]:
        s10_len = (A[10] - A[9]) if len(A) > 10 else 8.0
        active = min(5, int((t - A[9]) / (s10_len / 6.0)))
    if t >= A[10]:
        active = 0
    if t >= A[11]:
        active = 3
    # ---- the curve plot (glass panel over the plate) -------------
    dr = glass_panel(im, (110, 130, 1170, 345), alpha=200)
    px, py, pw, ph = 140, 160, 1000, 150   # y down: plot bottom = 310
    def Y(v): return (py + ph) - ph * v / 1200.0
    dr.line([px, py + ph, px + pw, py + ph], fill=EDGE, width=2)
    dr.line([px, py, px, py + ph], fill=EDGE, width=2)
    if not dynamic:
        def X(v): return px + pw * v / MASTER_PEAK
        for gv in (0, 1000, 2000, 3000, 4000):
            dr.line([X(gv), py, X(gv), py + ph], fill=(30, 30, 38), width=1)
            text_a(im, (X(gv), py + ph + 8), f"{gv:,}", f_tick, MUT, anchor="mm")
        text_a(im, (px, py - 34), "One curve for the whole film", f_head, FG,
               a_in(A[2], 0.6))
        if t >= A[2]:
            du = clamp((t - A[2]) / max(0.1, (A[3] - A[2]) * 0.9))
            n = max(2, int(97 * ease_out(du)))
            pts = [(X(4000.0 * i / 96), Y(_static_curve(4000.0 * i / 96)))
                   for i in range(n)]
            if len(pts) > 1:
                dr.line(pts, fill=CYAN, width=4)
            lab = "Planned around the explosion — 4,000 nits"
            text_a(im, (px + pw - tw(f_tick, lab), py - 30), lab, f_tick,
                   GOLD, a_in(A[2] + 0.4))
    else:
        # the plot keeps the film's 0..4,000 domain in both phases;
        # before the playhead starts, the static curve is still on
        # stage; at each cut it re-draws as the active scene's own
        # anchored curve.
        peak = SCENES3[active][2] if active is not None else None
        def X(v): return px + pw * v / MASTER_PEAK
        for gv in (0, 1000, 2000, 3000, 4000):
            dr.line([X(gv), py, X(gv), py + ph], fill=(30, 30, 38), width=1)
            text_a(im, (X(gv), py + ph + 8), f"{gv:,}", f_tick, MUT, anchor="mm")
        text_a(im, (px, py - 34), "A curve for the scene being shown",
               f_head, FG, a_in(A[7], 0.6))
        lab = f"Scene Peak — {peak:,} nits" if peak is not None \
            else "Scene Peak — 4,000 nits"
        text_a(im, (px + pw - tw(f_tick, lab), py - 30), lab, f_tick, GOLD,
               a_in(A[7], 0.6))
        n = 97
        if peak is None:
            pts = [(X(4000.0 * i / 96), Y(_static_curve(4000.0 * i / 96)))
                   for i in range(n)]
        else:
            pts = [(X(4000.0 * i / 96),
                    Y(_scene_curve(4000.0 * i / 96, peak)))
                   for i in range(n)]
        dr.line(pts, fill=GREEN, width=4)
    # ---- per-scene metadata blocks (from sentence 9) -------------
    if t >= A[8]:
        for i, (name, start, peak) in enumerate(SCENES3):
            st = A[8] + i * ((A[9] - A[8]) / 6.0)
            if t >= st:
                ma = ease((t - st) / 0.45)
                cx = 110 + i * 183
                by = 372 - (1 - ease_out(ma)) * 26
                panel_box(dr, (cx + 6, by, cx + 122, by + 30),
                          fill=mix(BG, (26, 26, 34), ma),
                          edge=mix(BG, CYAN, ma), width=2)
                text_a(im, (cx + 64, by + 15), f"peak {peak:,}", f_tick,
                       mix(BG, FG, ma), anchor="mm")
    # ---- the film strip: real plate scenes -----------------------
    for i, (name, start, peak) in enumerate(SCENES3):
        cx = 110 + i * 183
        sa = a_in(0.1 + i * 0.07, 0.5)
        fr = _scene_frame(i, t)
        if sa < 0.999:
            fr = fr.convert("RGBA")
            fr.putalpha(fr.split()[3].point(lambda v: int(v * sa)))
        im.alpha_composite(fr.convert("RGBA"), (cx, 412))
        dr = ImageDraw.Draw(im)
        edge = EDGE
        if dynamic and active == i:
            edge = GREEN
        dr.rectangle([cx, 412, cx + CELL_W, 412 + CELL_H], outline=edge,
                     width=3 if (dynamic and active == i) else 2)
        text_a(im, (cx + CELL_W // 2, 528), f"{peak:,} nits", f_tick, MUT,
               sa, anchor="mm")
    # ---- the output row: the scenes as shown (the same plate
    # frames re-graded through the curve on stage) -----------------
    for i, (name, start, peak) in enumerate(SCENES3):
        cx = 110 + i * 183
        fr = _scene_frame(i, t).crop((0, 31, CELL_W, 77))
        lut = scene_lut(peak) if dynamic else LUT_STATIC
        out = grade(fr, lut)
        im.alpha_composite(out.convert("RGBA"), (cx, 560))
        dr = ImageDraw.Draw(im)
        dr.rectangle([cx, 560, cx + CELL_W, 606], outline=EDGE, width=2)
    if not dynamic and A[3] <= t < A[6]:
        _paste_band(im, a_in(A[3], 0.7))
        text_a(im, (110, 622),
               "Candlelight squeezed into the bottom of the range",
               f_sm, RED, a_in(A[3], 0.7))
    # ---- sentences 5-6: the description is true (end-gated, M2) --
    if A[4] <= t < A[5]:
        _paste_band(im, a_in(A[4], 0.6))
        text_a(im, (W / 2, 664), "The description is true.", f_lab, FG,
               a_in(A[4], 0.6), anchor="mm")
    if A[5] <= t < A[6]:
        _paste_band(im, a_in(A[5], 0.6))
        text_a(im, (W / 2, 664), "It is just true about the wrong scene.",
               f_lab, FG, a_in(A[5], 0.6), anchor="mm")
    # ---- sentence 7: the alliance ---------------------------------
    if A[6] <= t < A[8]:
        ba = a_in(A[6], 0.7)
        _paste_band(im, ba)
        text_a(im, (110, 640), "2017", F(FB, 30), GOLD, ba)
        text_a(im, (205, 646), "Samsung · Panasonic · Twentieth Century Fox",
               f_sm, FG, ba)
        text_a(im, (1190 - tw(f_lab, "HDR10+ — dynamic metadata"), 640),
               "HDR10+ — dynamic metadata", f_lab, CYAN, ba)
    # ---- closing lines (end-gated, M2) -----------------------------
    if A[10] <= t < A[11]:
        _paste_band(im, a_in(A[10], 0.7))
        text_a(im, (W / 2, 664),
               "The candlelit scene is planned as a candlelit scene.",
               f_lab, FG, a_in(A[10], 0.7), anchor="mm")
    if t >= A[11]:
        _paste_band(im, a_in(A[11], 0.7))
        text_a(im, (W / 2, 664), "The explosion is planned as an explosion.",
               f_lab, FG, a_in(A[11], 0.7), anchor="mm")
    # ---- chip -------------------------------------------------------
    name_chip(im, 150, 226, "ST 2094-40", "HDR10+ dynamic metadata",
              GREEN, chip_env(t, word_onset(3, 6, 21), hold=3.6))
    return im

# ==================================================================
# BEAT 4 — An extra layer (over plate-tvroom, two TV panels)
# ==================================================================
# The stream cycle: real plates, in sync on both sets. Peaks are
# the whole-plate measured MaxFALL values (module docstring).
STREAM4 = [("plate-window.mp4", 572), ("plate-candles.mp4", 249),
           ("plate-fireworks.mp4", 412)]

def _envelope(im, box, edge, a):
    """An envelope bar over a plate: drawn on its own layer and
    composited at alpha `a` (mixing the fill toward BG would leave
    an opaque black box over the plate as it fades)."""
    if a <= 0.01:
        return
    x0, y0, x1, y1 = [int(v) for v in box]
    lay = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
    dr = ImageDraw.Draw(lay)
    dr.rounded_rectangle([0, 0, x1 - x0 - 1, y1 - y0 - 1], 14,
                         fill=(26, 26, 34, 255), outline=edge + (255,),
                         width=2)
    if a < 0.999:
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(lay, (x0, y0))

def beat4(t):
    A = anchors(4)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_tick = F(FR, 17)

    def a_in(start, dur=0.7):
        return ease((t - start) / dur)

    # ================= the room: plate-tvroom (punch-dimmed) ====
    bg = plate_slow("plate-tvroom.mp4", t, seg_dur(4))
    im = Image.fromarray(DIM_LUT_ROOM[np.asarray(bg.convert("RGB"))],
                         "RGB").convert("RGBA")
    dr = ImageDraw.Draw(im)

    # ================= phase 1: one stream, two envelopes =========
    if t < A[2]:
        u_out = ease((t - (A[2] - 0.45)) / 0.45) if t >= A[2] - 0.45 else 0.0
        base_a = 1.0 - u_out
        _envelope(im, (340, 150, 940, 198), GOLD, base_a)
        text_a(im, (372, 162),
               "Static Metadata — ST 2086 · MaxCLL · MaxFALL", f_sm,
               mix(BG, FG, base_a))
        card = (340, 215, 940, 475)
        frames = plate_frames("plate-window.mp4", (600, 260))
        fr = frames[_pingpong_idx(t, 12.0, len(frames))]
        if base_a < 0.999:
            fr = fr.convert("RGBA")
            fr.putalpha(fr.split()[3].point(lambda v: int(v * base_a)))
        im.alpha_composite(fr.convert("RGBA"), (card[0], card[1]))
        dr = ImageDraw.Draw(im)
        dr.rectangle(card, outline=mix(BG, FG, base_a), width=3)
        _envelope(im, (340, 492, 940, 532), CYAN, base_a)
        text_a(im, (372, 502), "Dynamic metadata — a fresh description "
               "at every cut", f_sm, mix(BG, FG, base_a))
        if t >= A[1]:
            text_a(im, (W / 2, 580),
                   "The same PQ picture — plus a layer", f_sm,
                   mix(BG, MUT, base_a), anchor="mm")
        return im
    # ================= phase 2: two televisions ===================
    def env_icon(box, label, edge, a):
        _envelope(im, box, edge, a)
        if a > 0.01:
            text_a(im, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2),
                   label, f_tick, FG, a, anchor="mm")
    # labels — on dark pills: the room's own television is bright
    # behind the HDR10+ label and would wash white text out (M3)
    for cx in (340, 940):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle(
            [cx - 88, 94, cx + 88, 142], 12, fill=(10, 10, 14, 205))
        im.alpha_composite(lay)
    dr = ImageDraw.Draw(im)
    text_a(im, (340, 118), "HDR10", f_lab, FG, anchor="mm")
    text_a(im, (940, 118), "HDR10+", f_lab, FG, anchor="mm")
    # envelope icons
    env_icon((80, 140, 300, 174), "Static Metadata", GOLD, 1.0)
    drop = ease((t - A[2]) / 0.9) if t >= A[2] else 0.0
    env_icon((310, 140 + int(34 * drop), 530, 174 + int(34 * drop)),
             "Dynamic Layer", CYAN, 1.0 - drop)
    r_a = a_in(A[4], 0.6)
    env_icon((680, 140, 900, 174), "Static Metadata", GOLD, 1.0)
    env_icon((910, 140, 1130, 174), "Dynamic Metadata", CYAN, r_a)
    # televisions: the same stream frame on both, in sync — the
    # HDR10 set graded through the one fixed curve, the HDR10+ set
    # re-graded through the current scene's own curve.
    cyc = int((t - A[2]) / 3.4) % 3
    sname, speak = STREAM4[cyc]
    frames = plate_frames(sname, (492, 242))
    raw_fr = frames[_pingpong_idx(t, 12.0, len(frames))]
    for x0, is_plus in ((80, False), (680, True)):
        box = (x0, 200, x0 + 520, 470)
        panel_box(dr, box, fill=PANEL, edge=EDGE, width=2)
        scr = (x0 + 14, 214, x0 + 506, 456)
        lut = scene_lut(speak) if is_plus else LUT_STATIC
        im.alpha_composite(grade(raw_fr, lut).convert("RGBA"),
                           (scr[0], scr[1]))
        dr = ImageDraw.Draw(im)
        dr.rectangle(scr, outline=EDGE, width=2)
        # mini curve plot inside the screen, top-left
        mp = (x0 + 26, 226, x0 + 216, 306)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle(
            [mp[0] - 6, mp[1] - 6, mp[2] + 6, mp[3] + 38], 6,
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
                text_a(im, (mp[0], mp[3] + 14), "One Fixed Curve", f_tick,
                       MUT, a_in(A[3], 0.6))
        else:
            if t >= A[4]:
                # redraw progress after each cut
                cut_t = A[2] + (int((t - A[2]) / 3.4)) * 3.4
                du = clamp((t - max(cut_t, A[4])) / 0.9)
                n = max(2, int(49 * ease_out(du)))
                pts = [(MX(4000.0 * i / 48, MASTER_PEAK),
                        MY(_scene_curve(4000.0 * i / 48, speak)))
                       for i in range(n)]
                if len(pts) > 1:
                    dr.line(pts, fill=GREEN, width=3)
                text_a(im, (mp[0], mp[3] + 14),
                       f"Re-drawn per scene — peak {speak:,}", f_tick,
                       MUT, r_a)
    # under-TV notes and closing text (successive lines end-gated)
    if A[2] <= t < A[5]:
        text_a(im, (340, 492), "Ignores the dynamic layer — static fallback",
               f_tick, MUT, a_in(A[2], 0.7), anchor="mm")
    if A[4] <= t < A[5]:
        text_a(im, (940, 492), "Reads the layer too — re-plans at every scene",
               f_tick, MUT, r_a, anchor="mm")
    if t >= A[5] and t < A[6]:
        text_a(im, (W / 2, 560), "The same picture — two readings",
               f_lab, FG, a_in(A[5], 0.7), anchor="mm")
    if t >= A[6] and t < A[7]:
        text_a(im, (W / 2, 560),
               "One description for the whole film — or a fresh one "
               "at every cut", f_lab, FG, a_in(A[6], 0.7), anchor="mm")
    if t >= A[7]:
        dim = Image.new("RGBA", (W, H), (0, 0, 0, int(150 * a_in(A[7], 0.9))))
        im.alpha_composite(dim)
        text_a(im, (W / 2, 300),
               "One dynamic-metadata system remains —", f_lab, FG,
               a_in(A[7], 0.7), anchor="mm")
        text_a(im, (W / 2, 342),
               "the one that came before all of this, "
               "and the one that is not open.", f_lab, FG,
               a_in(A[7] + 0.3, 0.7), anchor="mm")
    if t >= A[8]:
        text_a(im, (W / 2, 420), "That is the next episode.", f_lab,
               GOLD, a_in(A[8], 0.8), anchor="mm")
    return im

if __name__ == "__main__":
    assert abs(pq_eotf(0.5) - 92.6) < 2.0, pq_eotf(0.5)
    assert abs(_planned(FILM_MAXCLL) - TV_PEAK) < 2.0, _planned(FILM_MAXCLL)
    assert abs(_static_curve(MASTER_PEAK) - TV_PEAK) < 2.0, _static_curve(MASTER_PEAK)
    assert abs(_scene_curve(4000, 249) - TV_PEAK) < 2.0
    assert abs(_scene_curve(249, 249) - 500.0) < 2.0
    print("curve anchors OK")
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
