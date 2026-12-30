#!/usr/bin/env python3
"""Cinematic visual redo for Episode 15 — What is HDR? (Dec 28, 2026).

MASTER-DERIVED build — read this before running anything else here.

The folder's script/timings/audio (make_clips.py, build.py,
build_umbrella.py) build a 250.200 s ALTERNATE cut that was never
published. The published cut is 238.433 s and survives only as the
masters in out/ (landscape md5 e7706b8bbac7d475990c7c2270574d58,
portrait 9631d467cacdd5b1cd58d8784cac6544). This renderer therefore
takes NOTHING from the folder's narration timings: the beat
boundaries and every sentence anchor below were derived from the
published master's own embedded EN subtitle cues, grouped by
panels.py's six beats and pinned against header-pill frames in the
master (see hidden_files/hdr-cinematic-backup-2026-12-28/manifest.md).

Detected beat boundaries (global seconds in the published master):
  intro 0.000-10.000 | B1 10.000 | B2 43.043 | B3 86.921 |
  B4 126.454 | B5 159.324 | B6 195.591 | body end 232.433 |
  outro dissolve 232.433-233.233, outro card to 238.433.
Frame-aligned beat starts (30 fps): 300, 1291, 2608, 3794, 4780,
5868; body end frame 6973 (relative to master frame 0). Segment
frame counts: 991, 1317, 1186, 986, 1088, 1105 (sum 6673).

This file renders ONLY the six body segments (landscape 1280x720
and portrait 720x1280), as silent video, into clips/cinematic/.
build_cinematic.py extracts the master's intro/outro, applies the
header pills (panels.title_fc semantics), burns the portrait
captions from the master's own cues, joins, and muxes the master's
copied audio + 7 subtitle streams. Do NOT run build.py /
build_umbrella.py in this folder — they rebuild the alternate cut.

Plates (clips/): plate-window, plate-canyon, plate-neon (wet neon
street — generation capped on Dec 28, 2026 and plate-night was
substituted for B3/B6 under the coordinator's fallback ruling; the
owner ordered a retry the same evening, the neon plate landed, and
B3/B6 were re-plated with it), plate-stadium, plate-cinema,
plate-candles, plate-fireworks. plate-night still appears in B5's
film strip as one scene frame among several.

Text discipline (doc-review/text-fix-patterns-2026-12-27.md):
M1 hdr_gate() on top-zone text, M2 end-gated band lines (single
owner of the y=610 landscape baseline), M3 measured chip/headline
clearance, M4 sub-line gaps, M5 bottom zone y 585-640 single owner,
M6 shrink-to-fit chips. Portrait: captions own the bottom zone;
overlays stay above y 880; the header pill is persistent (join).

Usage: python3 make_clips_cinematic.py <beat 1-6|all> <land|port|both>
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
WORK = os.path.join(CLIPS, "cinematic")
os.makedirs(WORK, exist_ok=True)
FPS = 30

# ------------------------------------------------------------------
# Published-master structure (derived Dec 28, 2026 — see docstring)
BEAT_START_FRAMES = [300, 1291, 2608, 3794, 4780, 5868]
BODY_END_FRAME = 6973
SEG_FRAMES = [991, 1317, 1186, 986, 1088, 1105]

# Embedded EN cues of the published master (start, end, text), global.
CUES = [
    (10.000, 11.416, "What is HDR?"),
    (11.416, 15.192, "High dynamic range video is not one trick."),
    (15.192, 17.081, "It is a package."),
    (17.081, 19.913, "New transfer functions, PQ or HLG,"),
    (19.913, 22.273, "replace the old gamma curve."),
    (22.273, 26.994, "The color gamut widens, all the way up to Rec.2020."),
    (26.994, 31.714, "And the bit depth grows to ten or twelve bits,"),
    (31.714, 36.434, "so the bigger range does not fall apart into bands."),
    (36.434, 39.739, "That whole package is what Rec.2100 standardizes,"),
    (39.739, 43.043, "and Episode Ten takes that standard apart."),
    (43.043, 44.775, "Start with color."),
    (44.775, 50.548, "Measure a gamut against every color a human can see,"),
    (50.548, 55.745, "the CIE 1931 diagram, and the gaps are stark."),
    (55.745, 60.363, "Rec.2020 covers 75.8 percent of all visible colors."),
    (60.363, 62.673, "DCI-P3 covers 53.6 percent."),
    (62.673, 67.869, "Rec.709, the old SDR standard, covers just 35.9 percent."),
    (67.869, 73.065, "A wider gamut stretches the same bits further apart,"),
    (73.065, 77.684, "so sixteen bits are recommended for wide-gamut work,"),
    (77.684, 79.993, "to keep gradients smooth."),
    (79.993, 83.457, "And ACES, the Academy's encoding system,"),
    (83.457, 86.921, "was built for exactly this job."),
    (86.921, 88.948, "Now the transfer function."),
    (88.948, 93.510, "PQ, the Perceptual Quantizer, published as SMPTE ST 2084,"),
    (93.510, 95.030, "replaces gamma completely."),
    (95.030, 98.071, "Its values, from zero to one,"),
    (98.071, 103.140, "map onto zero to ten thousand candelas per square meter:"),
    (103.140, 104.660, "ten thousand nits."),
    (104.660, 109.222, "It is built around how we actually perceive banding."),
    (109.222, 114.290, "Twelve bits of PQ show no visible banding at all,"),
    (114.290, 119.359, "where a simple power curve stretched to the same range"),
    (119.359, 121.386, "would need fifteen bits."),
    (121.386, 126.454, "PQ is the engine inside HDR10, HDR10+, and Dolby Vision."),
    (126.454, 129.443, "HLG, Hybrid Log-Gamma, takes a different road."),
    (129.443, 133.284, "It was developed jointly by the BBC and NHK."),
    (133.284, 137.553, "In the shadows it behaves like the familiar gamma curve."),
    (137.553, 141.395, "In the highlights it switches to a logarithmic curve,"),
    (141.395, 144.810, "which is where the hybrid name comes from."),
    (144.810, 147.372, "Because the shadow half matches SDR,"),
    (147.372, 149.079, "HLG is backward compatible:"),
    (149.079, 152.921, "an SDR display can still show a watchable picture."),
    (152.921, 156.763, "The HLG format itself pairs BT.2020 primaries with ten-bit"),
    (156.763, 159.324, "depth."),
    (159.324, 162.072, "Brightness that extreme needs instructions."),
    (162.072, 164.270, "HDR10 carries static metadata:"),
    (164.270, 167.567, "one description for the whole film."),
    (167.567, 171.963, "ST 2086 records the mastering display's color volume,"),
    (171.963, 175.359, "while MaxCLL and MaxFALL record the brightest pixel"),
    (175.359, 179.106, "and the brightest average frame."),
    (179.106, 180.755, "Useful, but fixed."),
    (180.755, 183.502, "HDR10+ makes that metadata dynamic:"),
    (183.502, 188.997, "it updates scene by scene, or even frame by frame,"),
    (188.997, 193.393, "so every display tone-maps with the full picture,"),
    (193.393, 195.591, "not one average guess."),
    (195.591, 197.316, "Dolby Vision came first."),
    (197.316, 201.630, "Launched in 2014, it was the first HDR format available."),
    (201.630, 203.786, "It also uses dynamic metadata,"),
    (203.786, 207.237, "adjusting the picture per shot or per frame,"),
    (207.237, 210.687, "to match what your display can actually do."),
    (210.687, 214.138, "Some profiles deliver two layers: a base layer,"),
    (214.138, 215.863, "plus an enhancement layer"),
    (215.863, 218.883, "that rebuilds the full-quality image on top."),
    (218.883, 223.627, "And its mastering displays must cover at least 99 percent of"),
    (223.627, 226.646, "DCI-P3."),
    (226.646, 230.528, "HDR, in the end, is range, color, and instructions,"),
    (230.528, 231.391, "working together."),
]
# Cues per beat (indices into CUES), and beat-local anchors A[beat][i]
BEAT_CUES = [(0, 10), (10, 21), (21, 32), (32, 42), (42, 54), (54, 65)]


def anchors(beat):
    """Beat-local start time of each published cue in this beat."""
    s0 = BEAT_START_FRAMES[beat - 1] / FPS
    a, b = BEAT_CUES[beat - 1]
    return [CUES[i][0] - s0 for i in range(a, b)]


def seg_dur(beat):
    return SEG_FRAMES[beat - 1] / FPS


# ------------------------------------------------------------------
# Shared helpers (series idioms, mirrored from hdr-color-data)
_FD_CANDS = ["/usr/share/fonts/truetype/dejavu",
             os.path.expanduser("~/Library/Fonts"),
             "/System/Library/Fonts/Supplemental",
             "/Library/Fonts"]
FD = next((d for d in _FD_CANDS
           if os.path.exists(os.path.join(d, "DejaVuSans-Bold.ttf"))),
          _FD_CANDS[0])
FB = os.path.join(FD, "DejaVuSans-Bold.ttf")
FR = os.path.join(FD, "DejaVuSans.ttf")
BG = (12, 12, 16); FG = (240, 240, 235); MUT = (172, 172, 168)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255); ORANGE = (255, 128, 0)


def F(p, s):
    return ImageFont.truetype(p, s)


def clamp(u):
    return min(1.0, max(0.0, u))


def ease(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))


_scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))


def tw(font, text):
    return _scratch.textlength(text, font=font)


def text_a(im, xy, text, font, fill, alpha=1.0, anchor=None):
    if alpha <= 0:
        return
    if alpha >= 0.999 and anchor is None:
        ImageDraw.Draw(im).text(xy, text, font=font, fill=fill)
        return
    bb = _scratch.textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0] + 4, bb[3] - bb[1] + 4
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-bb[0] + 2, -bb[1] + 2), text, font=font,
                             fill=fill + (255,))
    tmp.putalpha(tmp.split()[3].point(lambda v: int(v * alpha)))
    x, y = xy
    if anchor == "mm":
        x, y = x - w / 2 + 2, y - h / 2 + 2
    elif anchor == "rm":
        x, y = x - w + 2, y - h / 2 + 2
    im.alpha_composite(tmp, (int(x) - 2, int(y) - 2))


def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)


def glass_box(dr, box, alpha=0.82, r=14):
    """Feathered dark glass panel (series suite_base idiom): a solid
    rounded panel at the given opacity over the plate."""
    fill = (14, 14, 20, int(255 * alpha))
    dr.rounded_rectangle(box, r, fill=fill,
                         outline=(110, 110, 128,
                                  int(255 * min(1, alpha + 0.1))),
                         width=2)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit (M6): step down until the text fits max_w."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    if alpha <= 0:
        return
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    max_w = (box[2] - box[0]) - 24
    if sub:
        # relative placement (Dec 28, 2026 fix): the old absolute
        # +34/+68 assumed a ~100 px box; the 72 px B5 per-scene
        # cards clipped the sub line's lower half on the border.
        hh = box[3] - box[1]
        text_a(im, (cx, box[1] + hh * 0.36), title,
               _fit_font(FB, 30, title, max_w), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + hh * 0.70), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")


# M1: the join overlays the beat's header pill for the first ~2.9 s
# (beat 3: 3.6 s). Top-zone in-scene text stays at alpha 0 until the
# pill is gone.
HDR_CLEAR = 3.0


def hdr_gate(t, fade=0.8, clear=HDR_CLEAR):
    return ease((t - clear) / fade)


def _bottom_band(W, H):
    prof = np.zeros(H, dtype=np.float32)
    y0, y1, y2, y3 = H * 515 / 720, H * 575 / 720, H * 640 / 720, H * 675 / 720
    for y in range(H):
        if y < y0:
            a = 0.0
        elif y < y1:
            a = (y - y0) / (y1 - y0)
        elif y <= y2:
            a = 1.0
        elif y < y3:
            a = 1.0 - (y - y2) / (y3 - y2)
        else:
            a = 0.0
        prof[y] = a * 120.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")


_BANDS = {}


def _paste_band(im, a):
    if a <= 0:
        return
    key = im.size
    if key not in _BANDS:
        _BANDS[key] = _bottom_band(*key)
    band = _BANDS[key]
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))


def _band_fit(im, y, text, font, fill, alpha):
    """Band line, shrink-to-fit to the frame (series _band_fit)."""
    f = _fit_font(FB, font.size, text, im.width - 110)
    text_a(im, (im.width / 2, y), text, f, fill, alpha, anchor="mm")


def band_line(im, t, windows, font):
    """M2 end-gated band lines: `windows` is a list of
    (start, end_or_None, text); exactly one owns the baseline."""
    W, H = im.size
    y = H * 610 / 720 if H == 720 else None
    if y is None:
        return  # portrait: burned captions own the bottom zone
    for (s, e, text) in windows:
        if s <= t and (e is None or t < e):
            _paste_band(im, ease((t - s) / 0.6))
            _band_fit(im, y, text, font, FG, ease((t - s) / 0.6))
            return


# ------------------------------------------------------------------
# PlateReader (verbatim idiom from hdr-color-data/make_clips.py)
class PlateReader:
    """Sequential frame source for one plate clip (forward-only pipe
    with a cached tail for ping-pong jumps)."""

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

    def close(self):
        if self.proc is not None:
            try:
                self.proc.kill()
            except Exception:
                pass
            self.proc = None


_PLATES = {}


def _plate(name):
    if name not in _PLATES:
        _PLATES[name] = PlateReader(os.path.join(CLIPS, name),
                                    tail_from=0.0)
    return _PLATES[name]


def pingpong(t, dur):
    """Plate source time: forward over the first half of the beat,
    back over the second half — no loop join (series idiom)."""
    u = (t / max(dur, 0.01)) * 2.0
    tri = u if u <= 1.0 else 2.0 - u
    return tri * 9.92


def cover(img, W, H):
    """Cover-fit a plate frame to the canvas (center crop)."""
    if img.size == (W, H):
        return img
    sc = max(W / img.width, H / img.height)
    im = img.resize((round(img.width * sc), round(img.height * sc)))
    x = (im.width - W) // 2
    y = (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))


# ------------------------------------------------------------------
# Grades — computed from the plate's own pixels (HDR honesty rule)
def grade_sdr(arr):
    """SDR grade: hard clip at 0.62, shadows crushed — the window
    panes go genuinely flat white and shadow detail is lost, as
    the narration describes (directive: real clipping where
    clipping is the subject)."""
    a = arr.astype(np.float32) / 255.0
    a = np.clip(a * 1.06, 0.0, 0.62) / 0.62
    a = np.power(a, 1.5) * 0.92
    return (np.clip(a, 0, 1) * 255).astype(np.uint8)


def grade_hdr(arr):
    """HDR grade — PUNCHY (owner art direction, Dec 28, 2026: "HDR
    is about deep contrast and shiny graphics"): deep blacks,
    brilliant specular highlights, glossy saturation. Saturation
    first, then a black-deepening power, then a highlight-opening
    shoulder. Measured on plate-window: window region 0.80 -> 0.85
    mean, room region deepens, plate's own shadow detail (already
    near-black) is not crushed further."""
    a = arr.astype(np.float32) / 255.0
    lum = (a @ np.array([0.2126, 0.7152, 0.0722],
                        dtype=np.float32))[..., None]
    a = np.clip(lum + (a - lum) * 1.15, 0, 1)   # glossy saturation
    a = np.power(a, 1.10)                        # deepen blacks
    a = 1 - (1 - a) ** 1.30                      # open highlights
    return (np.clip(a * 1.05, 0, 1) * 255).astype(np.uint8)


def grade_punch(arr):
    """Mild punch for plates shown 'as HDR' without a comparison
    grade (B3 night street, B4 stadium): keeps the wet speculars
    and floodlight glow glossy, blacks deep."""
    a = arr.astype(np.float32) / 255.0
    lum = (a @ np.array([0.2126, 0.7152, 0.0722],
                        dtype=np.float32))[..., None]
    a = np.clip(lum + (a - lum) * 1.12, 0, 1)
    a = np.power(a, 1.08)
    return (np.clip(a * 1.04, 0, 1) * 255).astype(np.uint8)


def grade_sdr_read(arr):
    """An SDR set reading an HLG signal: gamma-shaped, watchable,
    highlights compressed (B4 compat demo)."""
    a = arr.astype(np.float32) / 255.0
    a = np.power(a, 0.62)
    a = a / (a + 0.18) * 1.05
    return (np.clip(a, 0, 1) * 255).astype(np.uint8)


def blend(a, b, u):
    if u <= 0:
        return a
    if u >= 1:
        return b
    return (a.astype(np.float32) * (1 - u)
            + b.astype(np.float32) * u).astype(np.uint8)


def plate_img(name, t, dur, W, H, grade=None):
    fr = _plate(name).frame(pingpong(t, dur))
    im = cover(fr, W, H)
    if grade is None:
        return im.convert("RGBA")
    out = grade(np.asarray(im.convert("RGB")))
    return Image.fromarray(out, "RGB").convert("RGBA")


def darken(im, u):
    a = np.asarray(im.convert("RGB")).astype(np.float32) * u
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8),
                           "RGB").convert("RGBA")


# ==================================================================
# BEAT 1 — The package (plate-window: SDR grade -> HDR grade)
# ==================================================================
def beat1(t, W, H):
    A = anchors(1)
    dur = seg_dur(1)
    raw = _plate("plate-window.mp4").frame(pingpong(t, dur))
    base_rgb = np.asarray(cover(raw, W, H).convert("RGB"))
    u = ease((t - A[3]) / (A[5] - A[3]))  # grade crossfade over the
    # "New transfer functions... replace the old gamma curve" sentences
    arr = blend(grade_sdr(base_rgb), grade_hdr(base_rgb), u)
    im = Image.fromarray(arr, "RGB").convert("RGBA")
    dr = ImageDraw.Draw(im)
    land = W > H
    f_lab = F(FB, 26 if land else 24)
    f_sm = F(FR, 20 if land else 19)
    # grade labels (top zone is the pill's until 3.0 s — these sit at
    # y>=150 and are additionally hdr_gate()d, M1)
    g = hdr_gate(t)
    # ---- brightness range bar (the published cut's own B1 demo,
    # preserved per the Dec 28 re-skin directive): log scale,
    # SDR up to 100 nits, HDR up to 10,000 ----
    if t >= A[1]:
        ba = g * ease((t - A[1]) / 0.8)
        if ba > 0:
            # dark backing: the bar group sits over the blown window
            if land:
                back = Image.new("RGBA", (W, 92), (6, 6, 10,
                                                   int(150 * ba)))
                im.alpha_composite(back, (0, 124))
            else:
                back = Image.new("RGBA", (W, 92), (6, 6, 10,
                                                   int(150 * ba)))
                im.alpha_composite(back, (0, 312))
            dr = ImageDraw.Draw(im)
            if land:
                bx0, bx1, by = 70, 1210, 168
                text_a(im, (bx0, by - 34),
                       "Brightness range (log scale)", f_lab, FG, ba)
            else:
                bx0, bx1, by = 36, 684, 356
                text_a(im, (bx0, by - 34),
                       "Brightness range (log scale)", f_lab, FG, ba)
            mid = bx0 + (bx1 - bx0) * (2.0 / 4.0)  # 100 nits on log
            dr.rectangle([bx0, by, mid, by + 34],
                         fill=mix(BG, (105, 105, 115), ba))
            dr.rectangle([mid, by, bx1, by + 34],
                         fill=mix(BG, (232, 184, 96), ba))
            dr.rectangle([bx0, by, bx1, by + 34],
                         outline=mix(BG, EDGE, ba), width=2)
            text_a(im, (bx0 + 14, by + 7), "SDR — up to 100 nits",
                   f_sm, FG, ba)
            text_a(im, (mid + 14, by + 7), "HDR — up to 10,000 nits",
                   f_sm, (20, 16, 8), ba)
            dr = ImageDraw.Draw(im)
    # grade label rides its own glass chip: white text over the blown
    # window plate is illegible without the backing (proof, Dec 28)
    if land:
        gbox = (56, 226, 716, 294)
    else:
        gbox = (36, 196, 684, 264)
    lab = "SDR grade — window clipped, shadows crushed" if t < A[3] \
        else "HDR grade — detail at both ends"
    la = g if t < A[3] else g * ease((t - A[3]) / 1.2)
    _chip(im, dr, gbox, lab, None, la, title_col=FG)
    dr = ImageDraw.Draw(im)
    # pillar chips
    chips = [
        ("Transfer", "PQ / HLG — new curves, not gamma", A[3], ORANGE),
        ("Color gamut", "Up to Rec.2020 — far more colors", A[5], CYAN),
        ("Bit depth", "10 / 12-bit — no visible banding", A[6], GREEN),
    ]
    if land:
        boxes = [(70, 452, 443, 540), (453, 452, 826, 540),
                 (836, 452, 1210, 540)]
    else:
        boxes = [(36, 560, 684, 648), (36, 664, 684, 752),
                 (36, 768, 684, 856)]
    for (title, sub, a0, col), box in zip(chips, boxes):
        al = ease((t - a0) / 0.6)
        _chip(im, dr, box, title, sub, al, title_col=col)
        if land:
            dr = ImageDraw.Draw(im)
    # Rec.2100 bracket closes the beat
    if t >= A[8]:
        al = ease((t - A[8]) / 0.7)
        if land:
            y = 566
            dr.line([(70, y), (70, y + 14)], fill=mix(BG, ORANGE, al), width=3)
            dr.line([(70, y + 14), (1210, y + 14)], fill=mix(BG, ORANGE, al), width=3)
            dr.line([(1210, y), (1210, y + 14)], fill=mix(BG, ORANGE, al), width=3)
        # label rides the band baseline's predecessor slot: use the
        # band line itself (single owner, M2/M5)
    band_line(im, t, [
        (A[1], A[3], "High dynamic range — not one trick, a package"),
        (A[3], A[8], "The same window: SDR grade gives up, HDR grade keeps it"),
        (A[8], None, "Standardized as Rec.2100 — the whole package"),
    ], F(FB, 27))
    return im


# ==================================================================
# BEAT 2 — Gamut (plate-canyon + CIE 1931 glass panel)
# ==================================================================
LOCUS = [(0.1741, 0.0050), (0.1738, 0.0049), (0.1733, 0.0048),
         (0.1724, 0.0048), (0.1714, 0.0051), (0.1689, 0.0069),
         (0.1644, 0.0109), (0.1566, 0.0177), (0.1440, 0.0297),
         (0.1241, 0.0578), (0.0913, 0.1327), (0.0454, 0.2950),
         (0.0082, 0.5384), (0.0139, 0.7502), (0.0743, 0.8338),
         (0.1547, 0.8059), (0.2296, 0.7543), (0.3016, 0.6923),
         (0.3731, 0.6245), (0.4441, 0.5547), (0.5125, 0.4866),
         (0.5752, 0.4242), (0.6270, 0.3725), (0.6658, 0.3340),
         (0.6915, 0.3083), (0.7079, 0.2920), (0.7190, 0.2809),
         (0.7260, 0.2740), (0.7300, 0.2700), (0.7334, 0.2666),
         (0.7347, 0.2653)]
TRI = {
    "709": (((0.64, 0.33), (0.30, 0.60), (0.15, 0.06)), (190, 190, 200)),
    "P3": (((0.680, 0.320), (0.265, 0.690), (0.150, 0.060)), CYAN),
    "2020": (((0.708, 0.292), (0.170, 0.797), (0.131, 0.046)), ORANGE),
}


def _cie_panel(im, dr, box, t, A):
    glass_box(dr, box, alpha=0.85)
    x0, y0, x1, y1 = box
    px0, py0, px1, py1 = x0 + 46, y0 + 30, x1 - 26, y1 - 46

    def M(pt):
        return (px0 + (pt[0] / 0.78) * (px1 - px0),
                py1 - (pt[1] / 0.88) * (py1 - py0))
    # grid
    for gx in (0.2, 0.4, 0.6):
        dr.line([M((gx, 0)), M((gx, 0.88))], fill=(52, 52, 64), width=1)
    for gy in (0.2, 0.4, 0.6, 0.8):
        dr.line([M((0, gy)), M((0.78, gy))], fill=(52, 52, 64), width=1)
    pts = [M(p) for p in LOCUS]
    dr.line(pts + [pts[0]], fill=(200, 210, 220), width=2, joint="curve")
    poly = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(poly).polygon(pts, fill=(70, 130, 140, 46))
    im.alpha_composite(poly)
    dr = ImageDraw.Draw(im)
    f_ax = F(FR, 17)
    text_a(im, (px0, py1 + 24), "CIE 1931 — every visible color = 100%",
           f_ax, MUT, 1.0)
    # triangles in narration order: 2020, P3, 709
    order = [("2020", A[3]), ("P3", A[4]), ("709", A[5])]
    for name, a0 in order:
        al = ease((t - a0) / 0.7)
        if al <= 0:
            continue
        tri, col = TRI[name]
        tp = [M(p) for p in tri]
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(ov).polygon(
            tp, fill=col + (int(52 * al),),
            outline=col + (int(255 * al),), width=3)
        im.alpha_composite(ov)
        dr = ImageDraw.Draw(im)
    return dr


def beat2(t, W, H):
    A = anchors(2)
    dur = seg_dur(2)
    im = plate_img("plate-canyon.mp4", t, dur, W, H)
    im = darken(im, 0.97)
    dr = ImageDraw.Draw(im)
    land = W > H
    f_lab = F(FB, 25 if land else 23)
    f_sm = F(FR, 20 if land else 19)
    if land:
        box = (70, 148, 720, 566)
    else:
        box = (36, 250, 684, 700)
    if t >= A[1]:
        al = ease((t - A[1]) / 0.8)
        if al < 0.999:
            pass  # panel draws opaque; fade handled by coverage labels
        dr = _cie_panel(im, dr, box, t, A)
    # coverage list (right of panel / below in portrait)
    covs = [("Rec.2020", "75.8%", A[3], ORANGE),
            ("DCI-P3", "53.6%", A[4], CYAN),
            ("Rec.709 (SDR)", "35.9%", A[5], (190, 190, 200))]
    if land:
        lx, ly = 770, 210
    else:
        lx, ly = 60, 742
    for name, pct, a0, col in covs:
        al = ease((t - a0) / 0.6)
        if al <= 0:
            continue
        text_a(im, (lx, ly), name, f_lab, col, al)
        text_a(im, (lx + (250 if land else 300), ly), pct, f_lab, FG, al)
        # bar
        bw = (330 if land else 560) * float(pct.rstrip('%')) / 100.0
        dr.rounded_rectangle([lx, ly + 34, lx + (330 if land else 560),
                              ly + 52], 5, outline=mix(BG, EDGE, al), width=2)
        if bw > 6:
            dr.rounded_rectangle([lx, ly + 34, lx + bw, ly + 52], 5,
                                 fill=mix(BG, col, al))
        ly += 84 if land else 78
    # 16-bit phase: gradient strip sampled from the canyon plate
    # (end-gated at A[9]: the ACES chip takes this slot, M2 idiom)
    if A[6] <= t < A[9]:
        al = ease((t - A[6]) / 0.7)
        sx = 770 if land else 60
        sy = 478 if land else 990
        sw = 440 if land else 600
        src = _plate("plate-canyon.mp4").frame(pingpong(t, dur))
        strip = src.crop((0, 430, 1280, 502)).resize((sw, 44))
        if al < 0.999:
            strip = strip.point(lambda v: int(v * al))
        im.paste(strip.convert("RGBA"), (sx, sy))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([sx - 2, sy - 2, sx + sw + 2, sy + 46], 6,
                             outline=mix(BG, EDGE, al), width=2)
        text_a(im, (sx, sy + 66),
               "Wider gamut stretches the same bits further apart",
               f_sm, FG, al)
        text_a(im, (sx, sy + 94),
               "Work in 16-bit — gradients stay smooth",
               f_sm, GOLD, al)
    if t >= A[9]:
        al = ease((t - A[9]) / 0.6)
        if land:
            _chip(im, dr, (770, 452, 1210, 540), "ACES",
                  "16-bit half-float — built for this job", al,
                  title_col=GOLD)
        else:
            _chip(im, dr, (60, 990, 660, 1078), "ACES",
                  "16-bit half-float — built for this job", al,
                  title_col=GOLD)
    band_line(im, t, [
        (A[0], A[3], "Start with color — measured against all visible color"),
        (A[3], A[6], "The gaps are stark: 75.8 / 53.6 / 35.9 percent"),
        (A[6], A[9], "A wider gamut stretches the same bits further apart"),
        (A[9], None, "ACES stores the picture as 16-bit half-floats"),
    ], F(FB, 27))
    return im


# ==================================================================
# BEAT 3 — PQ (plate-neon)
# ==================================================================
def pq_nits(c):
    """ST 2084 EOTF: code value 0..1 -> nits (exact constants)."""
    m1 = 2610 / 16384
    m2 = 2523 / 4096 * 128
    c1 = 3424 / 4096
    c2 = 2413 / 4096 * 32
    c3 = 2392 / 4096 * 32
    cp = c ** (1 / m2)
    num = max(cp - c1, 0.0)
    den = c2 - c3 * cp
    return 10000.0 * (num / den) ** (1 / m1) if den > 0 else 0.0


def beat3(t, W, H):
    A = anchors(3)
    dur = seg_dur(3)
    im = plate_img("plate-neon.mp4", t, dur, W, H, grade=grade_punch)
    dr = ImageDraw.Draw(im)
    land = W > H
    f_lab = F(FB, 24 if land else 22)
    f_sm = F(FR, 20 if land else 19)
    # ---- curve panel (glass, in-scene) ----
    if land:
        box = (620, 140, 1218, 520)
    else:
        box = (36, 240, 684, 640)
    if t >= A[1]:
        glass_box(dr, box, alpha=0.86)
        x0, y0, x1, y1 = box
        gx0, gy0, gx1, gy1 = x0 + 58, y0 + 34, x1 - 30, y1 - 78
        # axes + log gridlines (10 / 100 / 1000 / 10000 nits)
        dr.line([(gx0, gy0), (gx0, gy1), (gx1, gy1)], fill=EDGE, width=2)
        for nits in (10, 100, 1000, 10000):
            yy = gy1 - (math.log10(nits + 1) / 4.0) * (gy1 - gy0)
            dr.line([(gx0, yy), (gx1, yy)], fill=(52, 52, 64), width=1)
            text_a(im, (gx0 - 8, yy), f"{nits:,}", F(FR, 16), MUT, 1.0,
                   anchor="rm")
        # gamma (faint) and PQ (orange) curves
        gam, pq = [], []
        for i in range(101):
            c = i / 100
            xx = gx0 + c * (gx1 - gx0)
            yg = gy1 - (c ** 2.2) * (gy1 - gy0)
            gam.append((xx, yg))
            yp = gy1 - (math.log10(pq_nits(c) + 1) / 4.0) * (gy1 - gy0)
            pq.append((xx, yp))
        dr.line(gam, fill=(150, 150, 158), width=2)
        dr.line(pq, fill=ORANGE, width=4)
        text_a(im, (gx1 - 4, gy0 + 16), "PQ — ST 2084", f_lab, ORANGE, 1.0,
               anchor="rm")
        text_a(im, (gx1 - 4, gy1 - 66), "Gamma / power curve", f_sm,
               (150, 150, 158), 1.0, anchor="rm")
        text_a(im, (gx0, gy1 + 26), "Code value →", f_sm, MUT, 1.0)
        text_a(im, (gx0 - 46, gy0 - 24), "Light out (nits, log)", f_sm,
               MUT, 1.0)
        # ---- marker sweep: code -> nits over sentences 4-6 ----
        if A[3] <= t:
            u = ease((t - A[3]) / (A[6] - A[3]))
            c = u
            xx = gx0 + c * (gx1 - gx0)
            yy = gy1 - (math.log10(pq_nits(c) + 1) / 4.0) * (gy1 - gy0)
            dr.ellipse([xx - 9, yy - 9, xx + 9, yy + 9], fill=GOLD,
                       outline=FG, width=2)
            nits = pq_nits(c)
            lab = f"code {c:.2f} → {nits:,.0f} nits"
            lx = min(max(xx, gx0 + 90), gx1 - 90)
            # M6 shrink-to-fit against the graph area (Dec 28, 2026
            # fix): the old fixed 300 px fit let the end-state label
            # ("code 1.00 → 10,000 nits") spill past the panel's
            # right edge in portrait.
            room = 2 * min(lx - gx0, gx1 - lx)
            text_a(im, (lx, gy1 + 52), lab,
                   _fit_font(FB, 24, lab, max(room, 60)), GOLD, 1.0,
                   anchor="mm")
    # ---- banding strips computed from the plate (sentences 8-10) ----
    if t >= A[7]:
        al = ease((t - A[7]) / 0.7)
        src = np.asarray(_plate("plate-neon.mp4")
                         .frame(pingpong(t, dur)).convert("RGB"),
                         dtype=np.float32)
        # horizontal luminance profile of the plate's glow, smoothed
        lum = src[300:420, :, :].mean(axis=(0, 2))
        xs = np.linspace(0, 1279, 520 if land else 600).astype(int)
        prof = lum[xs]
        prof = np.convolve(prof, np.ones(31) / 31, mode="same")
        prof = (prof - prof.min()) / max(prof.max() - prof.min(), 1e-6)
        if land:
            sx, sy, sw = 70, 440, 520
        else:
            sx, sy, sw = 60, 690, 600
        for row, (steps, lab, col) in enumerate([
                (4096, "PQ at 12 bits: no visible banding", GREEN),
                (12, "Power curve: visible steps — needs 15 bits", RED)]):
            yy = sy + row * 74
            q = np.floor(prof * (steps - 1)) / max(steps - 1, 1)
            strip = np.zeros((30, sw, 3), np.float32)
            v = 30 + 225 * q
            strip[..., 0] = v * 0.92
            strip[..., 1] = v * 0.96
            strip[..., 2] = v
            simg = Image.fromarray(
                (np.clip(strip, 0, 255) * al).astype(np.uint8), "RGB")
            im.paste(simg.convert("RGBA"), (sx, yy))
            dr = ImageDraw.Draw(im)
            dr.rounded_rectangle([sx - 2, yy - 2, sx + sw + 2, yy + 32],
                                 5, outline=mix(BG, EDGE, al), width=2)
            text_a(im, (sx, yy + 44), lab, f_sm, col, al)
    # ---- engine chips (final sentence) ----
    if t >= A[10]:
        al = ease((t - A[10]) / 0.6)
        names = ["HDR10", "HDR10+", "Dolby Vision"]
        if land:
            boxes = [(70, 170, 300, 242), (316, 170, 546, 242),
                     (70, 256, 546, 328)]
        else:
            boxes = [(60, 1020, 350, 1092), (370, 1020, 660, 1092),
                     (60, 1106, 660, 1178)]
        for nm, bx in zip(names, boxes):
            _chip(im, dr, bx, nm, None, al, title_col=CYAN)
    band_line(im, t, [
        (A[0], A[3], "Now the transfer function — PQ replaces gamma"),
        (A[3], A[7], "Code values map onto 0 to 10,000 nits"),
        (A[7], A[10], "Built around how we actually perceive banding"),
        (A[10], None, "PQ is the engine inside HDR10, HDR10+ and Dolby Vision"),
    ], F(FB, 27))
    return im


# ==================================================================
# BEAT 4 — HLG (plate-stadium)
# ==================================================================
def beat4(t, W, H):
    A = anchors(4)
    dur = seg_dur(4)
    im = plate_img("plate-stadium.mp4", t, dur, W, H,
                   grade=grade_punch)
    dr = ImageDraw.Draw(im)
    land = W > H
    f_lab = F(FB, 24 if land else 22)
    f_sm = F(FR, 20 if land else 19)
    # ---- HLG curve panel ----
    if land:
        box = (64, 148, 660, 548)
    else:
        box = (36, 240, 684, 660)
    if t >= A[2]:
        glass_box(dr, box, alpha=0.86)
        x0, y0, x1, y1 = box
        gx0, gy0, gx1, gy1 = x0 + 52, y0 + 30, x1 - 30, y1 - 74
        dr.line([(gx0, gy0), (gx0, gy1), (gx1, gy1)], fill=EDGE, width=2)
        for gx in (0.25, 0.5, 0.75):
            dr.line([(gx0 + gx * (gx1 - gx0), gy0),
                     (gx0 + gx * (gx1 - gx0), gy1)], fill=(52, 52, 64),
                    width=1)
        # hybrid curve: gamma branch to the half-signal knee, log above
        pts_g, pts_l = [], []
        for i in range(101):
            x = i / 100
            xx = gx0 + x * (gx1 - gx0)
            if x <= 0.5:
                y = 0.5 * (x / 0.5) ** (1 / 2.2)
                pts_g.append((xx, gy1 - y * (gy1 - gy0)))
            else:
                y = 0.5 + 0.5 * math.log(1 + (math.e - 1) * (2 * x - 1))
                pts_l.append((xx, gy1 - y * (gy1 - gy0)))
        knee = (gx0 + 0.5 * (gx1 - gx0),
                gy1 - 0.5 * (gy1 - gy0))
        ag = ease((t - A[2]) / 1.0)
        al_ = ease((t - A[3]) / 1.0)
        if ag > 0:
            n = max(2, int(len(pts_g) * ag))
            dr.line(pts_g[:n], fill=mix(BG, ORANGE, ag), width=4)
        if al_ > 0:
            n = max(2, int(len(pts_l) * al_))
            dr.line([knee] + pts_l[:n], fill=mix(BG, CYAN, al_), width=4)
        dr.ellipse([knee[0] - 6, knee[1] - 6, knee[0] + 6, knee[1] + 6],
                   fill=FG)
        text_a(im, (gx0 + 6, gy1 + 26), "Shadows — gamma curve", f_sm,
               ORANGE, ease((t - A[2]) / 0.6))
        text_a(im, (gx1 - 6, gy1 + 26), "Highlights — log curve", f_sm,
               CYAN, ease((t - A[3]) / 0.6), anchor="rm")
        if t >= A[8]:
            # the published cut's own side text, preserved
            text_a(im, (gx0 + 6, gy1 + 52),
                   "HLG format: BT.2020 primaries · 10-bit", f_sm, MUT,
                   ease((t - A[8]) / 0.6))
        text_a(im, (gx1 - 6, gy0 - 2), "Scene light →", f_sm, MUT, 1.0,
               anchor="rm")
    # BBC + NHK chip
    if t >= A[1]:
        al = ease((t - A[1]) / 0.6)
        if land:
            _chip(im, dr, (950, 160, 1218, 248), "BBC + NHK",
                  "Developed jointly", al, title_col=CYAN)
        else:
            _chip(im, dr, (370, 700, 684, 788), "BBC + NHK",
                  "Developed jointly", al, title_col=CYAN)
    # ---- SDR-compat demo: the same plate, read as SDR ----
    if t >= A[5]:
        al = ease((t - A[5]) / 0.8)
        if land:
            ix, iy, iw, ih = 716, 268, 502, 240
        else:
            ix, iy, iw, ih = 60, 810, 600, 300
        raw = _plate("plate-stadium.mp4").frame(pingpong(t, dur))
        sub = cover(raw, iw, ih)
        sub = Image.fromarray(grade_sdr_read(np.asarray(
            sub.convert("RGB"))), "RGB").convert("RGBA")
        if al < 0.999:
            sub.putalpha(sub.split()[3].point(lambda v: int(v * al)))
        im.alpha_composite(sub, (ix, iy))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([ix - 2, iy - 2, ix + iw + 2, iy + ih + 2],
                             8, outline=mix(BG, GREEN, al), width=3)
        # label inside the inset's top on a dark strip: over the
        # floodlights it was illegible (proof, Dec 28)
        strip = Image.new("RGBA", (iw, 34), (8, 8, 12, int(200 * al)))
        im.alpha_composite(strip, (ix, iy))
        dr = ImageDraw.Draw(im)
        text_a(im, (ix + iw / 2, iy + 17),
               "The same signal on an SDR display — watchable",
               _fit_font(FR, 20, "The same signal on an SDR display "
                         "— watchable", iw - 24), GREEN, al, anchor="mm")
        if t >= A[6]:
            _chip(im, dr,
                  (716, 528, 1218, 600) if land else (60, 1130, 660, 1202),
                  "Backward compatible", None,
                  ease((t - A[6]) / 0.6), title_col=GREEN)
    # (No BT.2020 chip: in landscape it would sit on the curve panel,
    # in portrait on the caption zone — the band line / caption
    # carries the sentence instead.)
    band_line(im, t, [
        (A[0], A[2], "HLG — Hybrid Log-Gamma takes a different road"),
        (A[2], A[5], "Gamma in the shadows, log in the highlights"),
        (A[5], A[8], "Backward compatible: SDR sets still show a picture"),
        (A[8], None, "BT.2020 primaries with ten-bit depth"),
    ], F(FB, 27))
    return im


# ==================================================================
# BEAT 5 — Metadata (plate-cinema + film strip of section plates)
# ==================================================================
_STRIP_PLATES = ["plate-candles.mp4", "plate-fireworks.mp4",
                 "plate-canyon.mp4", "plate-night.mp4"]
_STRIP_NAMES = ["Candles", "Fireworks", "Canyon", "Night street"]
_STRIP_STATS = None
_GRABS = {}


def grab_frame(name, t=4.0):
    """One-off still of a plate (cached as an image, not through a
    PlateReader — the film strip reuses the same still all beat)."""
    key = (name, t)
    if key not in _GRABS:
        path = os.path.join(CLIPS, name)
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-ss", str(t), "-i", path,
             "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24",
             "-"], capture_output=True).stdout
        _GRABS[key] = Image.frombytes("RGB", (1280, 720), raw)
    return _GRABS[key]


def strip_stats():
    """Brightest values measured off the strip frames themselves:
    per-scene MaxCLL (peak luminance) and the static MaxFALL
    (brightest frame average), on a 0-1000 nit mastering scale."""
    global _STRIP_STATS
    if _STRIP_STATS is not None:
        return _STRIP_STATS
    peaks, means, peak1 = [], [], []
    for name in _STRIP_PLATES:
        fr = grab_frame(name).convert("RGB")
        a = np.asarray(fr, dtype=np.float32) / 255.0
        lum = a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
        peaks.append(float(lum.max()))
        means.append(float(lum.mean()))
        flat = np.sort(lum, axis=None)
        peak1.append(float(flat[int(0.99 * flat.size):].mean()))
    _STRIP_STATS = {
        "maxcll": [int(round(p * 1000)) for p in peaks],
        "peak1": [int(round(p * 1000)) for p in peak1],
        "maxfall": int(round(max(means) * 1000)),
        "film_maxcll": int(round(max(peaks) * 1000)),
    }
    return _STRIP_STATS


def beat5(t, W, H):
    A = anchors(5)
    dur = seg_dur(5)
    st = strip_stats()
    im = plate_img("plate-cinema.mp4", t, dur, W, H)
    im = darken(im, 0.88)
    dr = ImageDraw.Draw(im)
    land = W > H
    f_lab = F(FB, 24 if land else 22)
    f_sm = F(FR, 20 if land else 19)
    f_card = F(FB, 22 if land else 20)
    # ---- film strip ----
    if land:
        sx, sy, sw, sh = 90, 268, 1100, 168
    else:
        sx, sy, sw, sh = 40, 380, 640, 150
    fw = sw // 4
    # sprocket bands
    dr.rectangle([sx - 14, sy - 26, sx + sw + 14, sy + sh + 26],
                 fill=(8, 8, 12, 235))
    for i in range(24):
        hx = sx - 6 + i * (sw + 12) / 24
        for yy in (sy - 20, sy + sh + 8):
            dr.rounded_rectangle([hx, yy, hx + 16, yy + 12], 3,
                                 fill=(70, 70, 84))
    thumbs = []
    for i, name in enumerate(_STRIP_PLATES):
        fr = grab_frame(name)
        th = cover(fr, fw - 10, sh)
        thumbs.append(th)
        im.paste(th.convert("RGBA"), (sx + i * fw + 5, sy))
    dr = ImageDraw.Draw(im)
    for i in range(5):
        dr.line([(sx + i * fw, sy), (sx + i * fw, sy + sh)],
                fill=(10, 10, 14), width=4)
    # playhead sweeps the strip across the whole beat
    px = sx + (t / dur) * sw
    dr.line([(px, sy - 30), (px, sy + sh + 30)], fill=GOLD, width=3)
    dr.polygon([(px - 8, sy - 34), (px + 8, sy - 34), (px, sy - 22)],
               fill=GOLD)
    # ---- static card (one description for the whole film) ----
    if A[1] <= t:
        al = ease((t - A[1]) / 0.7)
        dim = 1.0 - 0.55 * ease((t - A[6]) / 0.8) if t >= A[6] else 1.0
        if land:
            card = (190, 108, 1090, 242)
        else:
            card = (40, 168, 680, 320)
        glass_box(dr, card, alpha=0.88 * al * dim)
        cx = (card[0] + card[2]) / 2
        text_a(im, (cx, card[1] + 28),
               "HDR10 — static metadata, set once for the whole film",
               _fit_font(FB, 25, "HDR10 — static metadata, set once "
                         "for the whole film", card[2] - card[0] - 36),
               FG, al * dim, anchor="mm")
        if t >= A[3]:
            if land:
                # paired labels on one baseline, spans measured (M4):
                # ST line ends ~x596, MaxCLL line starts ~x734
                text_a(im, (card[0] + 26, card[1] + 60),
                       "ST 2086 — mastering color volume",
                       f_sm, MUT, ease((t - A[3]) / 0.6) * dim)
            else:
                text_a(im, (card[0] + 26, card[1] + 58),
                       "ST 2086 — mastering display color volume",
                       f_sm, MUT, ease((t - A[3]) / 0.6) * dim)
        if t >= A[4]:
            mtxt = f"MaxCLL {st['film_maxcll']} nits · " \
                   f"MaxFALL {st['maxfall']} nits"
            if land:
                text_a(im, (card[2] - 26, card[1] + 60), mtxt,
                       f_sm, GOLD, ease((t - A[4]) / 0.6) * dim,
                       anchor="rm")
            else:
                text_a(im, (card[0] + 26, card[1] + 84), mtxt,
                       f_sm, GOLD, ease((t - A[4]) / 0.6) * dim)
        if t >= A[6]:
            # M4 gap: centre >= prev line bottom + size/2 + 10
            fy = card[1] + 104 if land else card[1] + 128
            text_a(im, (cx, fy), "Useful — but fixed",
                   f_lab, RED, ease((t - A[6]) / 0.6), anchor="mm")
    # ---- per-scene cards (dynamic phase) ----
    if t >= A[7]:
        # playhead crosses scene i at strip fraction (i+0.5)/4
        for i in range(4):
            cross = dur * (i + 0.5) / 4
            al = ease((t - max(A[7], cross)) / 0.5) if t >= cross else 0.0
            if al <= 0:
                continue
            if land:
                bx = (sx + i * fw + 5, sy + sh + 44,
                      sx + (i + 1) * fw - 5, sy + sh + 116)
            else:
                bx = (sx + (i % 2) * (sw // 2) + 4,
                      sy + sh + 44 + (i // 2) * 84,
                      sx + ((i % 2) + 1) * (sw // 2) - 4,
                      sy + sh + 44 + (i // 2) * 84 + 72)
            _chip(im, dr, bx, f"Scene {i + 1} — {_STRIP_NAMES[i]}",
                  f"Peak {st['peak1'][i]} nits — its own metadata", al,
                  title_col=CYAN)
            dr = ImageDraw.Draw(im)
    band_line(im, t, [
        (A[0], A[1], "Brightness that extreme needs instructions"),
        (A[1], A[7], "HDR10: one static description for the whole film"),
        (A[7], None, "HDR10+: new instructions at every scene"),
    ], F(FB, 27))
    return im


# ==================================================================
# BEAT 6 — Dolby Vision (plate-neon: dual-layer composite)
# ==================================================================
def beat6(t, W, H):
    A = anchors(6)
    dur = seg_dur(6)
    raw = _plate("plate-neon.mp4").frame(pingpong(t, dur))
    base_rgb = np.asarray(cover(raw, W, H).convert("RGB"))
    sdr = grade_sdr(base_rgb)
    hdr = grade_hdr(base_rgb)
    land = W > H
    f_lab = F(FB, 25 if land else 23)
    f_sm = F(FR, 20 if land else 19)
    # layer stack: full grade until the two-layer sentences; then the
    # base layer alone (SDR grade), then the enhancement glow stacks
    # back to the full grade
    if t < A[5]:
        arr = hdr
    elif t < A[6]:
        u = ease((t - A[5]) / (A[6] - A[5]))
        arr = blend(hdr, sdr, u)
    elif t < A[7]:
        arr = sdr
    elif t < A[8]:
        # enhancement layer: the residual glow, screen-stacked live
        u = ease((t - A[7]) / (A[8] - A[7]))
        resid = np.clip(hdr.astype(np.float32)
                        - sdr.astype(np.float32), 0, 255)
        glow = 255 - (255 - sdr.astype(np.float32)) \
            * (255 - resid * u) / 255.0
        arr = np.clip(glow, 0, 255).astype(np.uint8)
    else:
        arr = hdr
    im = Image.fromarray(arr, "RGB").convert("RGBA")
    dr = ImageDraw.Draw(im)
    if t >= A[1]:
        al = ease((t - A[1]) / 0.6)
        if land:
            _chip(im, dr, (64, 150, 470, 238), "2014",
                  "The first HDR format available", al, title_col=GOLD)
        else:
            _chip(im, dr, (36, 190, 470, 278), "2014",
                  "The first HDR format available", al, title_col=GOLD)
    if t >= A[2]:
        al = ease((t - A[2]) / 0.6)
        if land:
            _chip(im, dr, (810, 150, 1218, 238), "Dynamic metadata",
                  "Per shot, per frame — tuned to your display", al,
                  title_col=CYAN)
        else:
            _chip(im, dr, (36, 292, 684, 380), "Dynamic metadata",
                  "Per shot, per frame — tuned to your display", al,
                  title_col=CYAN)
    # layer labels during the stack
    if A[5] <= t < A[7]:
        al = ease((t - A[5]) / 0.5)
        bx = (64, 268, 560, 340) if land else (36, 560, 620, 632)
        _chip(im, dr, bx, "Base layer", "A complete picture", al,
              title_col=FG)
    if t >= A[7]:
        al = ease((t - A[7]) / 0.5) * (1 - ease((t - A[8] - 1.5) / 1.0)
                                       if t > A[8] + 1.5 else 1)
        bx = (64, 268, 560, 340) if land else (36, 560, 620, 632)
        _chip(im, dr, bx, "Enhancement layer", "Restores full quality",
              clamp(al), title_col=GOLD)
    # ---- 99% DCI-P3 coverage bar ----
    if t >= A[8]:
        al = ease((t - A[8]) / 0.7)
        u = ease((t - A[8]) / (A[10] - A[8]))
        if land:
            bx, by, bw = 190, 500, 900
        else:
            bx, by, bw = 60, 760, 600
        text_a(im, (bx, by - 26), "Mastering gamut — DCI-P3 coverage",
               f_lab, FG, al)
        dr.rounded_rectangle([bx, by, bx + bw, by + 30], 8,
                             outline=mix(BG, EDGE, al), width=2)
        fillw = bw * 0.99 * u
        if fillw > 18:
            dr.rounded_rectangle([bx, by, bx + fillw, by + 30], 8,
                                 fill=mix(BG, CYAN, al))
        if u > 0.9:
            text_a(im, (bx + bw - 12, by + 15), "99%", f_lab, CYAN,
                   ease((u - 0.9) / 0.1), anchor="rm")
        text_a(im, (bx, by + 58),
               "At least 99% of DCI-P3 — required for Dolby Vision "
               "mastering", f_sm, MUT, al * u)
    band_line(im, t, [
        (A[0], A[2], "Dolby Vision came first — 2014"),
        (A[2], A[5], "Dynamic metadata, tuned to your display"),
        (A[5], A[8], "Two layers: base, plus enhancement on top"),
        (A[8], A[10], "Mastering displays cover at least 99% of DCI-P3"),
        (A[10], None, "Range, color, and instructions — working together"),
    ], F(FB, 27))
    return im


BEATS = {1: beat1, 2: beat2, 3: beat3, 4: beat4, 5: beat5, 6: beat6}


# ==================================================================
# Render driver — frames stream straight into ffmpeg (no PNG IO)
# ==================================================================
def render_segment(beat, orient):
    W, H = (1280, 720) if orient == "land" else (720, 1280)
    n = SEG_FRAMES[beat - 1]
    out = os.path.join(WORK, f"beat{beat}-{orient}.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
           "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-an", "-c:v", "libx264", "-preset", "medium",
           "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    fn = BEATS[beat]
    for k in range(n):
        frame = fn(k / FPS, W, H).convert("RGB")
        proc.stdin.write(frame.tobytes())
        if k % 150 == 0:
            print(f"  beat{beat}-{orient} frame {k}/{n}", flush=True)
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise SystemExit(f"ffmpeg failed for beat{beat}-{orient}")
    for pr in _PLATES.values():
        pr.close()
    _PLATES.clear()
    print("segment done", out, f"({n} frames, {n / FPS:.3f}s)",
          flush=True)


def main():
    args = sys.argv[1:]
    beats = range(1, 7) if not args or args[0] == "all" \
        else [int(args[0])]
    orient = args[1] if len(args) > 1 else "both"
    orients = ["land", "port"] if orient == "both" else [orient]
    for b in beats:
        for o in orients:
            render_segment(b, o)
    return 0


if __name__ == "__main__":
    sys.exit(main())
