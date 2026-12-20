#!/usr/bin/env python3
"""Animated programmatic clips for Episode 35 — Optic and Lenses (beats 2-7).

Visual standards: the diagram itself animates (parameters changing, values
updating); NO Ken Burns; NO progressive reveal (standard 12, Nov 27,
2026) — every information page is COMPLETE from frame 1; the only
motion is the genuine demonstrations. (A narration highlight ring
used to follow the sentence windows — retired series-wide
Nov 28, 2026.) All text is PIL-rendered here
(localizable). Beat 1 is generated video (lens glass, see manifest) and
is NOT rendered by this script.
Frames: PIL at 1280x720, native 30 fps (standard 10), FULL segment
length per beat (segment = narration duration / 0.92, the build's own
formula, + 0.6 s pad), so the build never loops these clips.
  beat2 — luminance: rays from a surface patch converge into a solid
          angle toward an eye, light pulses travelling along them; the
          definition / direction / standardized lines are present from
          frame 1 (they faded in at 3.5 s / 6.5 s in the old 10 s loop).
  beat3 — candela: a candle with a flickering flame, rays spreading per
          solid angle with pulses travelling outward; heading, the
          ≈ 1 cd callout and the cd/m² = nit box present from frame 1
          (were gated at 2.5 s / 4.5 s / 7 s).
  beat4 — exposure balance: time x f-number x luminance -> exposure,
          values cycle live and the exposure bar follows — a genuine
          demonstration, unchanged in behaviour.
  beat5 — Dec 17, 2026 cinematic rework: the approved aperture
          plate (clips/plate-aperture.mp4 — a macro move into a real
          lens: coated glass, aperture blades closing to a small
          bright hexagon, then opening wide to a glowing circle)
          carries the beat, slowed so its close -> open arc plays
          once across the full segment; the f-number readout and the
          light-throughput bar follow the plate's own motion in
          stops (blades closing = stopping down toward f/16, opening
          wide = back toward f/1.4), and the formula, the f/N line
          and the closing three-things line ride over the plate,
          timed to their narration sentences. (Supersedes the drawn
          iris stepping f/1.4 -> f/16; STOPS now drives the readout
          and iris() is kept unused, as in the Ep28 precedent.)
  beat6 — exposure range: film 14-stop bar and digital-video 5.5-stop
          bar both present from frame 1 (DV bar was gated at t > 3 s);
          the exposure marker slides inside the range for the whole
          clip — the range itself stays (the demonstration).
  beat7 — white balance: generated still scene (stills/wb-scene.png)
          whose grade shifts warm -> neutral across the white-balance
          sentence and pushes cool across the mood sentence (the shift
          IS the animation); the "Goal: natural skin / mood" lines are
          present from frame 1 (were gated at t > 7 s).
Portrait versions are derived by make_portrait_clips.py (blurred-pad
composites of these landscape clips).
"""
import json, os, re, subprocess, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
FRAMES = os.path.join(HERE, "frames_noreveal")
STILLS = os.path.join(HERE, "stills")
os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (16, 16, 20); FG = (240, 240, 235); MUT = (175, 175, 170); ACC = (255, 128, 0); ACC_TXT = (255, 255, 255)
CYAN = (90, 200, 255); GOLD = (255, 200, 70); RED = (255, 90, 80); GREEN = (90, 230, 140)
FB = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf"))
FR = ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf"))
def F(p, s): return ImageFont.truetype(p, s)
def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
FPS = 30

# ---- segment lengths + narration-sentence windows (narration timing) ----
import panels  # noqa: E402  (NARR = the spoken text the timings derive from)
ATEMPO = 0.92
def _dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", path],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])
SEG_DUR = {b: _dur(os.path.join(HERE, "audio-umbrella", f"beat{b}.mp3")) / ATEMPO
           for b in range(1, 8)}
def _sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
def windows(beat):
    """(start, end) per narration sentence, word-share of the segment —
    the same timing basis as the burned-in captions."""
    ss = _sentences(panels.NARR[beat - 1])
    total = sum(len(s.split()) for s in ss)
    out, t = [], 0.0
    for s in ss:
        d = SEG_DUR[beat] * len(s.split()) / total
        out.append((t, t + d)); t += d
    return out
WIN = {b: windows(b) for b in range(1, 8)}
def render_long(idx, draw_fn, seconds, base_img):
    """Native 30 fps render at full segment length — no looping.
    draw_fn receives (im, dr, t, T) and draws the dynamic elements over
    a copy of base_img. Frames already on disk are skipped (deterministic
    frames — safe resume); the encode only runs once every frame is
    present and non-empty (a killed render can leave a zero-byte frame
    that would silently truncate the encode)."""
    fd = os.path.join(FRAMES, f"beat{idx}"); os.makedirs(fd, exist_ok=True)
    n = int(seconds * FPS)
    for k in range(n):
        fp = os.path.join(fd, f"{k:04d}.png")
        if os.path.exists(fp) and os.path.getsize(fp) > 0:
            continue
        t = k / FPS
        im = base_img.copy()
        dr = ImageDraw.Draw(im)
        draw_fn(im, dr, t, seconds)
        im.save(fp)
    for k in range(n):
        fp = os.path.join(fd, f"{k:04d}.png")
        if not (os.path.exists(fp) and os.path.getsize(fp) > 0):
            raise RuntimeError(f"missing/empty frame {fp} — rerun to resume")
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(fd, "%04d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("clip", out, f"{seconds:.2f}s")

def clip_dur(beat):
    """Clip length for a beat: its segment length + 0.6 s pad, so the
    clip never runs short under the narration."""
    return SEG_DUR[beat] + 0.6

# ------------------------------------------------------------------
# Approved cinematic plate for beat 5 (Dec 17, 2026 rework): a 10 s,
# 24 fps clip in clips/ (macro into a real lens — coated glass,
# aperture blades closing to a small bright hexagon, then opening
# wide to a glowing circle) carries the beat, read through a
# PlateReader (ffmpeg rawvideo pipe — PIL + numpy + stdlib only, so
# the Mac build runs this unchanged; mirrors Ep20/Ep21).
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
        _PLATES[name] = PlateReader(os.path.join(CLIPS, name), tail_from)
    return _PLATES[name]


def _bottom_band():
    """Soft black gradient band across the lower frame: transparent
    above y=490, ramping to alpha 130 by y=610, holding to the bottom
    edge. Keeps the readout stack legible over the plate's bright
    centre (the glowing aperture fills the middle of the frame)."""
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 490:
            a = 0.0
        elif y < 610:
            a = (y - 490) / 120.0
        else:
            a = 1.0
        prof[y] = a * 130.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")


BAND = _bottom_band()

# ---- beat 2: luminance ----
def base2():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    dr.rectangle([90, 260, 250, 460], fill=(70, 80, 95), outline=FG, width=3)
    dr.text((90, 480), "Surface area  A", font=F(FB, 28), fill=FG)
    ex, ey = 1080, 360
    for dy in np.linspace(-85, 85, 5):
        y0 = 360 + dy * 0.7
        dr.line([250, y0, ex, ey + dy * 0.45], fill=GOLD, width=4)
    dr.ellipse([ex - 55, ey - 38, ex + 55, ey + 38], outline=FG, width=4)
    dr.ellipse([ex - 16, ey - 16, ex + 16, ey + 16], fill=CYAN)
    dr.text((990, 430), "Your eye", font=F(FR, 26), fill=MUT)
    dr.text((90, 120), "LUMINANCE  =  luminous intensity  /  unit area", font=F(FB, 36), fill=ACC_TXT)
    dr.text((90, 175), "Light in a given direction  ·  per solid angle", font=F(FR, 28), fill=FG)
    dr.text((90, 580), "Passes through · emitted · reflected", font=F(FR, 28), fill=MUT)
    dr.text((760, 580), "Standardized: CIE · ISO", font=F(FB, 28), fill=GREEN)
    return im
def b2(im, dr, t, T):
    # light pulses travel along the (fully drawn) rays, patch -> eye
    for i, dy in enumerate(np.linspace(-85, 85, 5)):
        y0 = 360 + dy * 0.7
        y1 = 360 + dy * 0.45
        p = (t / 2.2 + i * 0.19) % 1.0
        x = 250 + (1080 - 250) * p
        y = y0 + (y1 - y0) * p
        dr.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 242, 205))

# ---- beat 3: candela ----
def base3():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im, "RGBA")
    cx, cy = 340, 400
    dr.rectangle([cx - 26, cy, cx + 26, cy + 150], fill=(235, 230, 215))
    for ang in np.linspace(-1.1, 1.1, 7):
        x1, y1 = cx + 300 * math.cos(ang - 0.5), cy - 30 + 300 * math.sin(ang - 0.5)
        dr.line([cx, cy - 30, x1, y1], fill=GOLD, width=3)
    dr.polygon([(cx, cy - 30), (cx + 300, cy - 220), (cx + 300, cy + 30)], fill=(255, 200, 70, 45))
    dr.text((90, 110), "CANDELA  (cd)  —  SI unit of luminous intensity", font=F(FB, 36), fill=ACC_TXT)
    dr.text((90, 165), "Luminous power  per solid angle  in a direction", font=F(FR, 28), fill=FG)
    dr.text((700, 300), "One wax candle", font=F(FB, 34), fill=FG)
    dr.text((700, 350), "≈  1 cd", font=F(FB, 52), fill=GOLD)
    dr.rectangle([700, 470, 1205, 560], outline=FG, width=3)
    dr.text((720, 496), "Luminance: cd/m² = nit", font=F(FB, 30), fill=CYAN)
    dr.text((724, 600), "Nit — from Latin nitēre, “to shine”", font=F(FR, 26), fill=MUT)
    return im
def b3(im, dr, t, T):
    cx, cy = 340, 400
    # flickering flame (the candle is alive; nothing is withheld)
    fl = 14 + 5 * math.sin(t * 7)
    dr.ellipse([cx - 13, cy - 42 - fl * 0.3, cx + 13, cy + 4], fill=(255, 170, 40))
    dr.ellipse([cx - 6, cy - 24, cx + 6, cy + 2], fill=(255, 230, 150))
    # pulses travel outward along the rays — power per solid angle
    for i, ang in enumerate(np.linspace(-1.1, 1.1, 7)):
        p = (t / 2.6 + i * 0.15) % 1.0
        x = cx + 300 * p * math.cos(ang - 0.5)
        y = cy - 30 + 300 * p * math.sin(ang - 0.5)
        dr.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, 242, 205))

# ---- beat 4: exposure ----
def base4():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    dr.text((90, 100), "EXPOSURE  =  time  ×  aperture  ×  scene luminance", font=F(FB, 36), fill=ACC_TXT)
    boxes = [("TIME", CYAN), ("f-NUMBER", GOLD), ("LUMINANCE", GREEN)]
    for i, (lab, col) in enumerate(boxes):
        x = 90 + i * 380
        dr.rounded_rectangle([x, 220, x + 320, 380], 14, outline=col, width=4)
        dr.text((x + 24, 245), lab, font=F(FB, 28), fill=MUT)
        if i < 2:
            dr.text((x + 332, 275), "×", font=F(FB, 44), fill=FG)
    dr.text((560, 435), "=", font=F(FB, 44), fill=FG)
    dr.rectangle([90, 500, 990, 556], outline=FG, width=3)
    return im
def b4(im, dr, t, T):
    # live values cycle (the demonstration): time doubles then halves,
    # f-number steps, luminance steady; the exposure result follows.
    cyc = (t % 8) / 8
    time_v = [0.5, 1, 2, 1][min(3, int(cyc * 4))]
    fn = [8, 5.6, 4, 5.6][min(3, int(cyc * 4))]
    lum = 100
    expo = time_v * (64 / fn ** 2) * lum / 100
    vals = [(f"{time_v:g} s", CYAN), (f"f/{fn:g}", GOLD), (f"{lum} cd/m²", GREEN)]
    for i, (val, col) in enumerate(vals):
        x = 90 + i * 380
        dr.text((x + 24, 295), val, font=F(FB, 44), fill=col)
    bw = int(min(1.0, expo / 2.2) * 900)
    dr.rectangle([93, 503, 93 + bw, 553], fill=ACC)
    dr.text((90, 580), f"EXPOSURE  {expo:.1f}  lx·s      from EV + scene luminance", font=F(FB, 30), fill=FG)

# ---- beat 5: f-number / aperture iris ----
STOPS = [(1.4, 1.0), (2.0, 0.5), (2.8, 0.25), (4.0, 0.125), (5.6, 0.0625), (8.0, 0.03125), (11.0, 0.0156), (16.0, 0.0078)]
def iris(dr, cx, cy, r_out, r_in):
    dr.ellipse([cx - r_out, cy - r_out, cx + r_out, cy + r_out], fill=(38, 40, 48), outline=(150, 150, 158), width=5)
    n = 9
    for i in range(n):
        a0 = 2 * math.pi * i / n
        x0, y0 = cx + r_in * math.cos(a0), cy + r_in * math.sin(a0)
        x1, y1 = cx + r_out * math.cos(a0 + 0.9), cy + r_out * math.sin(a0 + 0.9)
        dr.line([x0, y0, x1, y1], fill=(170, 170, 180), width=5)
    dr.ellipse([cx - r_in, cy - r_in, cx + r_in, cy + r_in], fill=(12, 14, 22), outline=GOLD, width=3)
def base5():
    # The plate carries the frame (see b5); the old drawn page's
    # formula, readout and lines ride over it as overlays in b5.
    return Image.new("RGB", (W, H), BG)
# The plate aperture's diameter as a fraction of its widest, sampled
# from the plate frames themselves (Dec 17, 2026): wide glass at 0 s,
# the blades' bright polygon shrinking through 2-4 s to the smallest
# hexagon at ~4.6 s, then opening — slowly at first, fast after
# 7 s — to the full glowing circle by ~9 s. The arc is NOT linear in
# time, so the readout follows this profile, not the clock.
PLATE_APERTURE = [(0.0, 1.00), (0.5, 0.95), (1.0, 0.80), (1.5, 0.70),
                  (2.0, 0.55), (2.5, 0.40), (3.0, 0.28), (3.5, 0.20),
                  (4.0, 0.13), (4.6, 0.10), (5.0, 0.12), (5.5, 0.18),
                  (6.0, 0.25), (6.5, 0.38), (7.0, 0.55), (7.5, 0.75),
                  (8.0, 0.90), (8.5, 0.97), (9.0, 1.00), (10.0, 1.00)]
def _plate_stop(src_t, plate_dur):
    """The stop the plate's own aperture is passing, as (f-number,
    light throughput) from STOPS: the aperture's area share
    (diameter², from PLATE_APERTURE) is converted to stops below
    full — one stop per halving — and snapped to the nearest stop,
    so the readout tracks what the blades are actually doing
    (closing = stopping down toward f/16, opening = back toward
    f/1.4)."""
    prof = PLATE_APERTURE
    if src_t <= prof[0][0]:
        dia = prof[0][1]
    elif src_t >= prof[-1][0]:
        dia = prof[-1][1]
    else:
        dia = prof[-1][1]
        for (t0, d0), (t1, d1) in zip(prof, prof[1:]):
            if t0 <= src_t <= t1:
                dia = d0 + (d1 - d0) * (src_t - t0) / (t1 - t0)
                break
    idx = int(round(-math.log2(max(dia, 0.01) ** 2)))
    return STOPS[min(len(STOPS) - 1, max(0, idx))]
def b5(im, dr, t, T):
    # ---- Cinematic plate (Dec 17, 2026 rework) ----
    # The aperture plate carries the beat, slowed so its close ->
    # open arc plays ONCE across the full segment (source = t x
    # plate duration / segment duration) instead of looping against
    # the narration's direction: the blades finish closing over the
    # entrance-pupil sentence and open wide across the closing
    # sentences. Programmatic overlays carry the information, timed
    # to the narration sentences (WIN[5], word-share windows):
    # the readout stack fades in on the light-gathering sentence,
    # the formula on the ratio sentence, the f/N line on the
    # "Written as f/N" sentence, and the three-things line on the
    # closing sentence; the readout and throughput bar follow the
    # plate's own motion in stops throughout.
    pr = _plate("plate-aperture.mp4")
    plate_dur = pr.n / pr.fps
    src_t = t * (plate_dur / T)
    im.paste(pr.frame(src_t), (0, 0))
    fn, thr = _plate_stop(src_t, plate_dur)
    a_read = ease((t - WIN[5][1][0]) / 0.6) if t >= WIN[5][1][0] else 0.0
    a_form = ease((t - WIN[5][2][0]) / 0.6) if t >= WIN[5][2][0] else 0.0
    a_fn = ease((t - WIN[5][3][0]) / 0.6) if t >= WIN[5][3][0] else 0.0
    a_close = ease((t - WIN[5][4][0]) / 0.6) if t >= WIN[5][4][0] else 0.0
    if a_read > 0:
        band = BAND.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a_read)))
        im.paste(band, (0, 0), band)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    def txt(xy, s, font, fill, a):
        if a > 0:
            ld.text(xy, s, font=font, fill=fill + (int(255 * a),),
                    anchor="mm")
    txt((640, 66), "f-number = focal length ÷ entrance-pupil diameter",
        F(FB, 30), FG, a_form)
    txt((640, 110), "Written as f/N — dimensionless", F(FR, 24), MUT, a_fn)
    txt((640, 536), "Depth of field · diffraction · exposure",
        F(FB, 25), GREEN, a_close)
    txt((640, 592), f"f/{fn:g}", F(FB, 52), FG, a_read)
    txt((640, 638),
        f"Light through: {thr * 100:.1f}% · one stop = half the light",
        F(FR, 25), FG, a_read)
    if a_read > 0:
        ld.rectangle([340, 662, 940, 682], outline=FG + (int(255 * a_read),),
                     width=3)
        ld.rectangle([343, 665, 343 + int(594 * thr), 679],
                     fill=GOLD + (int(255 * a_read),))
    im.paste(lay, (0, 0), lay)

# ---- beat 6: exposure range ----
def base6():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    dr.text((90, 100), "EXPOSURE RANGE  —  stops  =  log₂ (contrast ratio)", font=F(FB, 36), fill=ACC_TXT)
    x0, x1, y = 90, 1190, 260
    total = 14
    seg = (x1 - x0) / total
    for i in range(total):
        g = int(30 + 200 * i / (total - 1))
        dr.rectangle([x0 + i * seg + 1, y, x0 + (i + 1) * seg - 1, y + 80], fill=(g, g, int(g * 0.9)))
    dr.text((90, 200), "FILM  —  ≈ 14 stops", font=F(FB, 30), fill=FG)
    dr.rectangle([x0, y + 150, x0 + seg * 5.5, y + 230], fill=CYAN)
    dr.text((90, y + 245), "DIGITAL VIDEO  —  ≈ 5.5 stops", font=F(FB, 30), fill=CYAN)
    dr.text((90, 620), "Changing exposure moves you INSIDE the range — the range itself stays", font=F(FB, 28), fill=FG)
    return im
def b6(im, dr, t, T):
    # the exposure marker slides inside the range for the whole clip;
    # the range itself never moves (the demonstration)
    x0, x1, y = 90, 1190, 260
    mx = x0 + (0.5 + 0.35 * math.sin(t * 0.9)) * (x1 - x0)
    dr.polygon([(mx, y - 28), (mx - 14, y - 56), (mx + 14, y - 56)], fill=RED)

# ---- beat 7: white balance ----
WB_BASE = None
def load_wb():
    global WB_BASE
    if WB_BASE is None:
        src = Image.open(os.path.join(STILLS, "wb-scene.png")).convert("RGB")
        src = src.resize((1000, 667))
        WB_BASE = src.crop((50, 50, 950, 610)).resize((900, 560))
    return WB_BASE
def grade(img, warm):
    a = np.asarray(img).astype(np.float32)
    a[..., 0] = np.clip(a[..., 0] * (1 + 0.28 * warm), 0, 255)
    a[..., 1] = np.clip(a[..., 1] * (1 + 0.05 * warm), 0, 255)
    a[..., 2] = np.clip(a[..., 2] * (1 - 0.30 * warm), 0, 255)
    return Image.fromarray(a.astype(np.uint8))
def base7():
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    dr.text((60, 55), "WHITE BALANCE  —  interpreting the light", font=F(FB, 34), fill=ACC_TXT)
    dr.text((1000, 320), "White", font=F(FB, 28), fill=FG)
    dr.line([1000, 430, 1210, 430], fill=MUT, width=5)
    dr.text((1000, 460), "Warm", font=F(FR, 24), fill=GOLD)
    dr.text((1095, 460), "Neutral", font=F(FR, 24), fill=FG)
    dr.text((1000, 580), "Goal: natural skin —", font=F(FR, 24), fill=MUT)
    dr.text((1000, 612), "or a mood / style", font=F(FR, 24), fill=MUT)
    return im
def wb_warm(t):
    """Grade choreography, synced to the narration: warm while the
    light itself is discussed (sentences 1-3), correcting across the
    white-balance sentence (4), neutral for the natural-skin goal (5),
    a cool mood push across the creative sentence (6)."""
    a4, b4 = WIN[7][3]
    a6, b6 = WIN[7][5]
    if t < a4: return 1.0
    if t < b4: return 1.0 - ease((t - a4) / (b4 - a4))
    if t < a6: return 0.0
    return -0.25 * ease((t - a6) / (b6 - a6))
def b7(im, dr, t, T):
    warm = wb_warm(t)
    panel = grade(load_wb(), warm if warm >= 0 else warm * 0.8)
    im.paste(panel, (60, 110))
    dr.rectangle([60, 110, 960, 670], outline=FG, width=3)
    if warm >= 0:
        sw = (int(255 - 10 * warm), int(235 - 35 * warm), int(200 - 90 * warm))
        lab = "As shot: warm cast" if warm > 0.15 else "Balanced: neutral"
    else:
        sw = (225, 235, 255); lab = "Mood push: cool"
    dr.rectangle([1000, 160, 1210, 300], fill=sw, outline=FG, width=3)
    sx = 1000 + int(190 * (1 - min(1, max(0, warm))))
    dr.ellipse([sx - 12, 418, sx + 12, 442], fill=ACC)
    dr.text((1000, 520), lab, font=F(FB, 25), fill=GREEN)

def main():
    only = [int(a) for a in sys.argv[1:]]
    jobs = {2: (b2, base2), 3: (b3, base3), 4: (b4, base4),
            5: (b5, base5), 6: (b6, base6), 7: (b7, base7)}
    for idx in sorted(jobs):
        if only and idx not in only:
            continue
        fn, bf = jobs[idx]
        render_long(idx, fn, clip_dur(idx), bf())
    print("all clips done")

if __name__ == "__main__":
    main()
