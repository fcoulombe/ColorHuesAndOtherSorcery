"""Animated clips for Episode 19 — What is Dolby Vision? (1280x720).

Created Dec 4, 2026, from the owner-approved script draft of Dec 3,
2026 (with the two spoken-reference fixes; see manifest.md). Four
beats, rendered at FULL segment length (no looping in the build),
30 fps true unique frames, timed from the ASR sentence anchors in
timings.json. Visual notes follow the draft AS CORRECTED: the
PQ-curve block is Episode 17's material and is labelled
"ST 2084 — PQ" on screen — no episode numbers ever appear on
screen (series rule).

Cinematic redo (Dec 28, 2026, HDR section redo): every beat is
rebuilt on photographic plates with the phenomenon composited
into the scene and graded to match; diagrams survive only as
in-scene panels, and grade demos are honest re-grades of the
plate's own pixels (brightness / saturation / contrast passes
over the same frame). On-screen wording and capitalization are
identical to the previous build; narration, audio, subtitles,
timings and cards are untouched. Text discipline per
doc-review/text-fix-patterns-2026-12-27.md: M1 hdr_gate() on
beat-start top-zone headlines, M2/M5 single-owner bottom zone
(no band lines exist in this episode — the closing lines are
the only bottom-zone text and are mutually exclusive per
baseline), M3/M4 measured clearances, M6 shrink-to-fit inside
fixed boxes whose text is not sized by construction.

  Beat 1 — plate-cinema: a layer stack builds over the theater:
  the PQ curve block (ST 2084 — open standard) as the base layer
  with a 12-bit badge; an enhancement layer slab slides in on
  top (dual-layer heritage), then dissolves away, leaving the
  single PQ layer plus a slim metadata envelope clipped to its
  side. The plate's grade shifts as each layer lands.
  Beat 2 — plate-candles as the film: a film strip of candle
  scene crops under ONE static HDR10 card (ST 2086 / MaxCLL /
  MaxFALL) in a flatter grade while a television guesses its
  tone curve; the strip re-runs with a trim card clipped to
  EACH scene, authored at a colorist's desk (plate-suite
  inset); the television reads the card matching its own
  "1,000-nit class" badge, its curve redraws to follow, and
  the candle scenes re-grade scene by scene.
  Beat 3 — plate-tvroom: two parallel pipelines from one shared
  master (plate-canyon): the upper path carries a Dolby badge
  and a "licensed" stamp, the lower an HDR10+ badge and an
  "Open — royalty-free" stamp (SMPTE ST 2094-40); both run
  scene-by-scene metadata cards and arrive at two panels in
  the room showing near-identical canyon pictures. No winner
  is highlighted; both paths stay equally lit.
  Beat 4 — plate-cinema: a chain of five blocks (authoring
  tools, mastering display, encoder, decoder, display) with a
  certification stamp landing on each link and a licence tag
  hanging from the chain; the closing shot splits: the bare PQ
  curve alone over plate-night ("A standard — free to use") vs
  the same curve inside the full certified chain over
  plate-cinema ("a product").

PIL + numpy + stdlib only (the Mac build must run this). Plates
are read through the PlateReader below and ping-ponged so there
is no loop join.
"""
import io, json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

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
TAIL_PAD = {1: 0.16, 2: 0.38, 3: 0.30}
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
# Text-fix patterns (doc-review/text-fix-patterns-2026-12-27.md)
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """M1: 0 until the build's header pill has fully faded out
    (2.9 s), then an eased fade-in."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """M6 shrink-to-fit: step the font down until the text fits."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


# ------------------------------------------------------------------
# Cinematic plates: PlateReader idiom from hdr-color-data (ffmpeg
# rawvideo pipe, forward-only, tail cached; ping-pong, no loop join).
class PlateReader:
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
            # cache as JPEG bytes, not PIL images: six plates at
            # full frames would otherwise hold ~4 GB of RGB in
            # memory across a four-beat render (VM OOM, Dec 28)
            buf = io.BytesIO()
            img.save(buf, "JPEG", quality=92)
            self.cache[idx] = buf.getvalue()
        return img

    def frame(self, src_t):
        idx = max(0, min(self.n - 1, int(round(src_t * self.fps))))
        if idx in self.cache:
            img = Image.open(io.BytesIO(self.cache[idx]))
            img.load()
            return img.convert("RGB")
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


def _pingpong(t, rate):
    u = (t * rate) % 20.0
    return u if u <= 10.0 else 20.0 - u


def _grade(img, bright=1.0, color=1.0, contrast=1.0):
    """An honest re-grade of the plate's own pixels (PIL enhance
    passes over the same frame — nothing is painted in)."""
    if color != 1.0:
        img = ImageEnhance.Color(img).enhance(color)
    if bright != 1.0:
        img = ImageEnhance.Brightness(img).enhance(bright)
    if contrast != 1.0:
        img = ImageEnhance.Contrast(img).enhance(contrast)
    return img


def _mix3(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def plate_frame(name, t, grade=(1.0, 1.0, 1.0), rate=0.5):
    src = _plate(name, tail_from=0.0).frame(_pingpong(t, rate))
    return _grade(src.convert("RGB"), *grade).convert("RGBA")


def plate_crop(name, t, box, size, grade=(1.0, 1.0, 1.0), rate=0.5):
    src = _plate(name, tail_from=0.0).frame(_pingpong(t, rate))
    crop = src.convert("RGB").crop(box).resize(size)
    return _grade(crop, *grade).convert("RGBA")


def _band_profile(top=False):
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if top:
            if y < 70:
                a = 1.0
            elif y < 200:
                a = 1.0 - (y - 70) / 130.0
            else:
                a = 0.0
            prof[y] = a * 110.0
        else:
            if y < 515:
                a = 0.0
            elif y < 575:
                a = (y - 515) / 60.0
            elif y <= 640:
                a = 1.0
            elif y < 675:
                a = 1.0 - (y - 640) / 35.0
            else:
                a = 0.0
            prof[y] = a * 120.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")


TOPBAND = _band_profile(top=True)
BAND = _band_profile()


def _paste_band(im, a, top=False):
    if a <= 0:
        return
    band = TOPBAND if top else BAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))


def _backing(im, box, alpha, r=10):
    """A soft dark pill behind one text line, so the line stays
    legible where it crosses a bright part of a plate (the cinema
    screen, a candle flame, the TV's meadow)."""
    if alpha <= 0:
        return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle(box, r, fill=(8, 8, 12, 255))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * clamp(alpha))))
    im.alpha_composite(lay)


def _centre_backing(im, cx, cy, text, font, alpha):
    wdt = tw(font, text)
    _backing(im, (cx - wdt / 2 - 14, cy - 23, cx + wdt / 2 + 14, cy + 23),
             alpha * 0.72)


def _left_backing(im, x, y, text, font, alpha):
    wdt = tw(font, text)
    _backing(im, (x - 10, y - 5, x + wdt + 12, y + 33), alpha * 0.72)


# PQ EOTF (ST 2084) — the Episode 17 curve, reused as the base block.
M1 = 0.1593017578125; M2 = 78.84375
C1 = 0.8359375; C2 = 18.8515625; C3 = 18.6875

def pq_eotf(n):
    n = clamp(n)
    nm = n ** (1.0 / M2)
    num = max(nm - C1, 0.0)
    den = C2 - C3 * nm
    return 10000.0 * (num / den) ** (1.0 / M1) if num > 0 else 0.0

def pq_curve_pts(x0, y0, w, h, n=49):
    """Points of the PQ curve inside a box (log-luminance y axis)."""
    pts = []
    for i in range(n):
        c = i / (n - 1)
        lum = max(pq_eotf(c), 0.1)
        ly = (math.log10(lum) + 1.0) / 5.0  # 0.1 .. 10,000 nits
        pts.append((x0 + w * c, y0 + h - h * ly))
    return pts

def stamp(dr, cx, cy, text, font, col, alpha=1.0, angle_box=None):
    """A certification-style stamp: rounded outline + text."""
    wdt = tw(font, text) + 28
    box = [cx - wdt / 2, cy - 20, cx + wdt / 2, cy + 20]
    c = tuple(int(round(a + (b - a) * 0)) for a, b in zip(col, col))
    dr.rounded_rectangle(box, 8, outline=col, width=3)
    return box

# ==================================================================
# BEAT 1 — PQ, plus intent (plate-cinema)
# ==================================================================
# Plate grade timeline: flat SDR-ish grade -> full grade as the PQ
# base lands -> richer grade while the enhancement layer sits on
# top -> the authored grade once the single layer + metadata remain.
_G_FLAT = (0.94, 0.82, 0.90)
_G_FULL = (1.0, 1.0, 1.0)
_G_RICH = (1.04, 1.18, 1.05)
_G_AUTH = (1.02, 1.08, 1.03)


def _beat1_grade(t, A):
    if t < A[1]:
        return _G_FLAT
    if t < A[4]:
        u = ease_out(clamp((t - A[1]) / max(0.1, (A[3] - A[1]) * 0.8)))
        return _mix3(_G_FLAT, _G_FULL, u)
    if t < A[5]:
        u = ease_out(clamp((t - A[4]) / 1.2))
        return _mix3(_G_FULL, _G_RICH, u)
    u = ease(clamp((t - A[5]) / 1.6))
    return _mix3(_G_RICH, _G_AUTH, u)


def beat1(t):
    A = anchors(1)
    im = plate_frame("plate-cinema.mp4", t, grade=_beat1_grade(t, A))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 34); f_tick = F(FR, 19)
    _paste_band(im, ease(t / 0.8), top=True)

    # headline (sentences 1-2) — M1: gated until the build's topic
    # header pill has fully left the top band (2.9 s)
    ha = hdr_gate(t)
    text_a(im, (W / 2, 92), "Dolby Vision — the first HDR format · 2014",
           f_big, FG, ha, anchor="mm")
    text_a(im, (W / 2, 132), "It reached the market before HDR10 existed",
           f_sm, MUT, ease((t - A[1]) / 0.7) if t >= A[1] else 0.0, anchor="mm")

    # ---- base layer slab (the PQ block) ----
    bx0, bx1 = 240, 1040
    base_y0, base_y1 = 400, 560
    bu = ease_out(clamp((t - A[1]) / max(0.1, (A[3] - A[1]) * 0.8))) if t >= A[1] else 0.0
    if bu > 0:
        wdt = (bx1 - bx0) * bu
        panel_box(dr, (bx0, base_y0, bx0 + wdt, base_y1), fill=PANEL, edge=CYAN)
        if bu > 0.85:
            # the PQ curve inside the slab
            pts = pq_curve_pts(bx0 + 36, base_y0 + 26, 300, 108)
            dr.line(pts, fill=CYAN, width=3)
            text_a(im, (bx0 + 370, base_y0 + 30), "ST 2084 — PQ", f_lab, FG)
            text_a(im, (bx0 + 370, base_y0 + 68), "Base layer — the same curve",
                   f_sm, MUT)
            text_a(im, (bx0 + 370, base_y0 + 100), "Open Standard", f_sm, GREEN)
    # 12-bit badge (sentence 4)
    if t >= A[3]:
        ba = ease((t - A[3]) / 0.5)
        dr.rounded_rectangle([bx1 - 150, base_y0 - 52, bx1 - 20, base_y0 - 8], 10,
                             fill=mix(BG, (44, 36, 10), ba),
                             outline=mix(BG, GOLD, ba), width=2)
        text_a(im, (bx1 - 85, base_y0 - 30), "12-bit", f_lab, GOLD, ba, anchor="mm")

    # ---- enhancement layer (sentence 5): slides in, then dissolves ----
    if t >= A[4]:
        slide = ease_out(clamp((t - A[4]) / 1.2))
        diss = ease(clamp((t - A[5]) / 1.6)) if t >= A[5] else 0.0
        ex1 = bx0 + (bx1 - bx0) * slide
        ey0, ey1 = 268, 384
        if diss < 1.0:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            ld.rounded_rectangle([bx0, ey0, ex1, ey1], 14,
                                 fill=PANEL + (255,), outline=GOLD + (255,), width=2)
            lay.putalpha(lay.split()[3].point(lambda v: int(v * (1 - diss))))
            im.alpha_composite(lay)
            dr = ImageDraw.Draw(im)
            if slide > 0.9:
                text_a(im, (bx0 + 36, ey0 + 24), "Enhancement Layer", f_lab, FG,
                       1 - diss)
                text_a(im, (bx0 + 36, ey0 + 62),
                       "Dual-layer profiles (heritage) — rebuilds the full-quality picture",
                       f_sm, MUT, 1 - diss)
        if diss > 0.4:
            da2 = ease((diss - 0.4) / 0.6)
            _centre_backing(im, W / 2, 300,
                            "Most delivery today: a single layer of PQ",
                            f_lab, da2)
            text_a(im, (W / 2, 300), "Most delivery today: a single layer of PQ",
                   f_lab, FG, da2, anchor="mm")

    # ---- metadata envelope (sentence 6) ----
    if t >= A[5]:
        ma = ease((t - A[5]) / 0.8)
        ex0, ex1b = bx1 + 24, bx1 + 196
        ey0, ey1 = base_y0, base_y1
        panel_box(dr, (ex0, ey0, ex0 + (ex1b - ex0) * ma, ey1),
                  fill=(26, 22, 34), edge=GOLD)
        if ma > 0.8:
            text_a(im, (ex0 + 14, ey0 + 18), "metadata", f_lab, GOLD)
            text_a(im, (ex0 + 14, ey0 + 58), "authored", f_sm, FG)
            text_a(im, (ex0 + 14, ey0 + 86), "Shot by Shot", f_sm, FG)
            dr.line([ex0 + 60, ey0, ex0 + 60, ey0 - 26], fill=GOLD, width=2)
            text_a(im, (ex0 + 60, ey0 - 52), "The Intent", f_sm, GOLD, anchor="mm")

    # ---- closing (sentences 7-8) ----
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        text_a(im, (330, 648), "The curve is open.", f_lab, FG,
               ease((t - A[6]) / 0.6), anchor="mm")
    if t >= A[7]:
        text_a(im, (950, 648), "The intent is the product.", f_lab, GOLD,
               ease((t - A[7]) / 0.6), anchor="mm")
    return im

# ==================================================================
# BEAT 2 — Trims (plate-candles, plate-suite inset)
# ==================================================================
# Six scene crops out of the candle plate: (crop box, per-scene
# trim grade) — the trims differ per scene, as authored trims do.
_SCENE_CROPS = [
    ((120, 130, 456, 370), (0.94, 0.92, 0.96)),
    ((330, 60, 666, 300), (1.04, 1.10, 1.04)),
    ((520, 240, 856, 480), (0.98, 1.00, 1.00)),
    ((700, 90, 1036, 330), (1.06, 1.16, 1.06)),
    ((180, 300, 516, 540), (0.92, 0.95, 0.94)),
    ((820, 280, 1156, 520), (1.01, 1.05, 1.02)),
]
_G_CANDLE_FLAT = (1.03, 0.70, 0.80)   # the static pass: flatter grade
_G_CANDLE_FULL = (1.0, 1.12, 1.06)    # the trimmed pass


def _film_strip(im, dr, t, x0, y, w, h, dynamic, cards=None, f_sm=None):
    n = 6
    cw = (w - (n - 1) * 10) / n
    for i in range(n):
        x = x0 + i * (cw + 10)
        box, trim = _SCENE_CROPS[i]
        g = trim if (dynamic and cards and i in cards) else _G_CANDLE_FLAT
        cell = plate_crop("plate-candles.mp4", t + i * 1.3, box,
                          (int(cw), h), grade=g)
        im.alpha_composite(cell, (int(x), y))
        dr.rounded_rectangle([x, y, x + cw, y + h], 8, outline=EDGE, width=2)
        # sprocket holes
        for k in range(3):
            dr.rectangle([x + 8 + k * (cw - 16) / 2, y + 6, x + 16 + k * (cw - 16) / 2, y + 13],
                         fill=BG)
        if cards and i in cards:
            cy = y - 64
            dr.rounded_rectangle([x, cy, x + cw, cy + 52], 8,
                                 fill=(26, 22, 34), outline=GOLD, width=2)
            dr.text((x + cw / 2, cy + 26), "trim", font=f_sm, fill=GOLD,
                    anchor="mm")

def _tv_block(dr, im, t, x, y, w, h, mode, f_lab, f_sm):
    """A television panel over the candles: its screen carries a
    candle-plate crop re-graded by the curve it is using — flat
    and guessed in 'guess' mode, full and authored in 'follow'.
    mode 'guess' wobbles a dashed curve; mode 'follow' draws the
    solid curve the trim card dictates."""
    panel_box(dr, (x, y, x + w, y + h))
    g = _G_CANDLE_FULL if mode == "follow" else _G_CANDLE_FLAT
    thumb = plate_crop("plate-candles.mp4", t, (430, 180, 1014, 480),
                       (148, 76), grade=g)
    im.alpha_composite(thumb, (x + w - 158, y + 58))
    dr.rounded_rectangle([x + w - 158, y + 58, x + w - 10, y + 134], 6,
                         outline=EDGE, width=2)
    gx0, gy0, gw, gh = x + 30, y + h - 36, w - 190, h - 80
    dr.line([gx0, gy0, gx0 + gw, gy0], fill=EDGE, width=2)
    dr.line([gx0, gy0, gx0, gy0 - gh], fill=EDGE, width=2)
    if mode == "guess":
        wob = 0.10 * math.sin(t * 2.2)
        pts = []
        for i in range(33):
            u = i / 32
            pts.append((gx0 + gw * u, gy0 - gh * ((u + wob * u * (1 - u)) ** 1.6)))
        # dashed guess curve
        for i in range(0, len(pts) - 1, 2):
            dr.line([pts[i], pts[i + 1]], fill=RED, width=3)
        text_a(im, (x + 30, y + 16), "The television guesses", f_sm, RED)
    else:
        pts = [(gx0 + gw * (i / 32), gy0 - gh * ((i / 32) ** 2.0))
               for i in range(33)]
        dr.line(pts, fill=GREEN, width=3)
        text_a(im, (x + 30, y + 16), "The television follows the trims", f_sm, GREEN)
    # display-class badge (M6: shrink-to-fit inside the badge box)
    dr.rounded_rectangle([x + w - 172, y + 14, x + w - 14, y + 50], 8,
                         outline=CYAN, width=2)
    dr.text((x + w - 93, y + 32), "1,000-nit class",
            font=_fit_font(FR, 15, "1,000-nit class", 158 - 24), fill=CYAN,
            anchor="mm")

def beat2(t):
    A = anchors(2)
    # The film itself is the candle plate, full frame behind the
    # strip / card / TV panels: flat grade on the static pass,
    # re-graded to the authored grade once the TV follows trims.
    if t < A[4]:
        bg_grade = _G_CANDLE_FLAT
    elif t < A[5]:
        bg_grade = _G_CANDLE_FLAT
    else:
        bg_grade = _mix3(_G_CANDLE_FLAT, _G_CANDLE_FULL,
                         ease((t - A[5]) / 2.0))
    im = plate_frame("plate-candles.mp4", t, grade=bg_grade)
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)
    _paste_band(im, ease(t / 0.8), top=True)

    sx0, sy, sw, sh = 110, 300, 1060, 120
    if t < A[4]:
        # ---- static phase: ONE card over the whole strip ----
        ca = ease((t - A[0]) / 0.7)
        panel_box(dr, (330, 140, 950, 246), fill=(24, 24, 30),
                  edge=mix(BG, EDGE, ca))
        if ca > 0.7:
            text_a(im, (640, 162), "HDR10 — static metadata",
                   f_lab, FG, anchor="mm")
            text_a(im, (640, 198), "ST 2086 · MaxCLL · MaxFALL", f_lab, CYAN, anchor="mm")
            text_a(im, (640, 228), "One description for the whole film", f_tick, MUT, anchor="mm")
        _film_strip(im, dr, t, sx0, sy, sw, sh, dynamic=False, f_sm=f_sm)
        if t >= A[1]:
            _left_backing(im, sx0, sy + sh + 16, "Every scene, the same numbers",
                          f_sm, ease((t - A[1]) / 0.7))
        text_a(im, (sx0, sy + sh + 16), "Every scene, the same numbers", f_sm, MUT,
               ease((t - A[1]) / 0.7) if t >= A[1] else 0.0)
        # analysis callouts (sentence 4)
        if t >= A[3]:
            aa = ease((t - A[3]) / 0.7)
            _paste_band(im, aa)
            _left_backing(im, sx0, 470, "Analysis: every scene measured — brightest pixel · averages · color volume",
                          f_sm, aa)
            text_a(im, (sx0, 470), "Analysis: every scene measured — brightest pixel · averages · color volume",
                   f_sm, FG, aa)
        _tv_block(dr, im, t, 340, 520, 600, 170, "guess", f_lab, f_sm)
        return im

    # ---- dynamic phase: a trim card on EACH scene ----
    text_a(im, (W / 2, 92), "Dolby Vision — trims, authored scene by scene",
           f_big, FG, ease((t - A[5]) / 0.7), anchor="mm")
    # colorist desk block (sentence 5 tail): the grading-suite
    # plate as an inset, darkened under its two lines
    da = ease((t - A[4]) / 0.8) if t >= A[4] else 0.0
    if da > 0:
        inset = plate_crop("plate-suite.mp4", t, (140, 260, 1140, 477),
                           (360, 78), grade=(0.62, 0.85, 0.95))
        inset.putalpha(inset.split()[3].point(lambda v: int(v * da)))
        im.alpha_composite(inset, (110, 124))
        dr = ImageDraw.Draw(im)
        shade = Image.new("RGBA", (360, 78), (8, 8, 12, 150))
        shade.putalpha(shade.split()[3].point(lambda v: int(v * da)))
        im.alpha_composite(shade, (110, 124))
        dr = ImageDraw.Draw(im)
    panel_box(dr, (110, 124, 470, 202), fill=None, edge=mix(BG, GOLD, da))
    if da > 0.6:
        # M6: both desk lines shrink-to-fit the 360 px box
        text_a(im, (128, 140), "Colorist's desk — trims authored",
               _fit_font(FR, 21, "Colorist's desk — trims authored", 324), FG)
        text_a(im, (128, 170), "Checked against real target displays",
               _fit_font(FR, 19, "Checked against real target displays", 324), MUT)
    cards = {}
    prog = clamp((t - A[4] - 1.0) / max(0.1, (A[6] - A[4]) * 0.85))
    for i in range(6):
        if prog * 6 >= i + 0.5:
            cards[i] = True
    _film_strip(im, dr, t, sx0, sy, sw, sh, dynamic=True, cards=cards, f_sm=f_sm)
    _left_backing(im, sx0, sy + sh + 16,
                  "Shot by shot — in the fullest form, frame by frame",
                  f_sm, ease((t - A[4]) / 0.7))
    text_a(im, (sx0, sy + sh + 16),
           "Shot by shot — in the fullest form, frame by frame", f_sm, MUT,
           ease((t - A[4]) / 0.7))
    _tv_block(dr, im, t, 340, 520, 600, 170,
              "follow" if t >= A[5] else "guess", f_lab, f_sm)
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        ca = ease((t - A[7]) / 0.6)
        _centre_backing(im, 320, 668, "Static metadata describes the film.",
                        f_sm, ca)
        text_a(im, (320, 668), "Static metadata describes the film.", f_sm, FG, ca,
               anchor="mm")
    if t >= A[8]:
        _centre_backing(im, 960, 668, "Dynamic trims direct it.", f_sm,
                        ease((t - A[8]) / 0.6))
        text_a(im, (960, 668), "Dynamic trims direct it.", f_sm, GOLD,
               ease((t - A[8]) / 0.6), anchor="mm")
    return im

# ==================================================================
# BEAT 3 — The open rival (plate-tvroom, master = plate-canyon)
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = plate_frame("plate-tvroom.mp4", t, grade=(0.88, 0.96, 0.97))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)
    _paste_band(im, ease(t / 0.8), top=True)
    # the bottom band goes down BEFORE everything it backs, so it
    # never darkens the stamps / panels drawn over it later
    if t >= A[2]:
        _paste_band(im, ease((t - A[2]) / 0.7))

    # shared master (left): the canyon plate itself, in a panel
    ma = ease(t / 0.8)
    panel_box(dr, (60, 260, 300, 460), fill=mix(BG, PANEL, ma), edge=mix(BG, GOLD, ma))
    if ma > 0.05:
        thumb = plate_crop("plate-canyon.mp4", t, (180, 120, 1100, 500),
                           (212, 80), grade=(1.0, 1.0, 1.0))
        thumb.putalpha(thumb.split()[3].point(lambda v: int(v * ma)))
        im.alpha_composite(thumb, (74, 274))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([74, 274, 286, 354], 6, outline=mix(BG, EDGE, ma), width=2)
    if ma > 0.7:
        text_a(im, (180, 388), "One Master", f_lab, FG, anchor="mm")
        text_a(im, (180, 418), "The Same PQ Base", f_sm, MUT, anchor="mm")
        text_a(im, (180, 442), "Fed to both systems", f_sm, MUT, anchor="mm")

    # two pipelines
    paths = [
        (110, "Dolby Vision", GOLD, "licensed", None),
        (430, "HDR10+", CYAN, "Open — royalty-free", "SMPTE ST 2094-40"),
    ]
    for pi, (py, name, col, stamp_txt, std_txt) in enumerate(paths):
        st = A[1] + pi * 0.4
        pa = ease((t - st) / 0.8) if t >= st else 0.0
        if pa <= 0:
            continue
        # pipe line
        dr.line([300, py + 40, 880, py + 40], fill=mix(BG, col, pa), width=4)
        arrow(dr, (860, py + 40), (884, py + 40), mix(BG, col, pa), 4)
        # badge
        dr.rounded_rectangle([330, py, 560, py + 80], 12,
                             fill=mix(BG, PANEL, pa), outline=mix(BG, col, pa), width=2)
        text_a(im, (445, py + 40), name, f_lab, FG, pa, anchor="mm")
        # scene-by-scene metadata cards travelling the pipe
        if t >= A[1]:
            for k in range(3):
                u = ((t * 0.14 + k / 3.0 + pi * 0.13) % 1.0)
                cx = 580 + u * 280
                dr.rounded_rectangle([cx, py + 22, cx + 44, py + 58], 6,
                                     fill=(26, 22, 34), outline=col, width=2)
            _centre_backing(im, 730, py + 96, "Dynamic metadata — scene by scene",
                            f_tick, pa)
            text_a(im, (730, py + 96), "Dynamic metadata — scene by scene",
                   f_tick, MUT, pa, anchor="mm")
        # stamp
        if t >= (A[4] if pi == 1 else A[3]):
            sa = ease((t - (A[4] if pi == 1 else A[3])) / 0.6)
            scol = mix(BG, col, sa)
            dr.rounded_rectangle([596, py + 118, 596 + tw(f_sm, stamp_txt) + 28, py + 158],
                                 8, outline=scol, width=3)
            text_a(im, (610, py + 128), stamp_txt, f_sm, col, sa)
            if std_txt:
                text_a(im, (610, py + 166), std_txt, f_tick, MUT, sa)
        # television panel at the end of the path: the SAME canyon
        # master, re-graded per path — near-identical pictures
        g = (1.0, 1.05, 1.02) if pi == 0 else (1.0, 1.04, 1.02)
        chip = plate_crop("plate-canyon.mp4", t, (180, 120, 1100, 500),
                          (150, 100), grade=g)
        chip.putalpha(chip.split()[3].point(lambda v: int(v * pa)))
        im.alpha_composite(chip, (920, py - 10))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([916, py - 14, 1074, py + 94], 8, outline=mix(BG, EDGE, pa), width=2)
    if t >= A[1]:
        text_a(im, (997, 72), "Same Master", f_sm, GOLD,
               ease((t - A[6]) / 0.7) if t >= A[6] else 0.35, anchor="mm")
    # ownership lines (sentences 3-5)
    if t >= A[2]:
        text_a(im, (70, 628), "The difference is not the idea. It is the ownership.",
               f_lab, FG, ease((t - A[2]) / 0.7))
    # badges on the box (sentence 9)
    if t >= A[8]:
        ba = ease((t - A[8]) / 0.7)
        labels = ["Dolby Vision only", "HDR10+ only", "both"]
        for i, lab in enumerate(labels):
            x = 330 + i * 200
            dr.rounded_rectangle([x, 316, x + 184, 364], 10,
                                 fill=mix(BG, (16, 16, 22), ba),
                                 outline=mix(BG, EDGE, ba), width=2)
            text_a(im, (x + 92, 340), lab, f_tick, FG, ba, anchor="mm")
        _left_backing(im, 330, 380, "A licensing decision by the manufacturer — not a technical limit",
                      f_tick, ba)
        text_a(im, (330, 380), "A licensing decision by the manufacturer — not a technical limit",
               f_tick, MUT, ba)
    if t >= A[9]:
        text_a(im, (70, 676), "Explaining, not advertising", f_sm, GOLD,
               ease((t - A[9]) / 0.7))
    return im

# ==================================================================
# BEAT 4 — A product, not just a format (plate-cinema; closing
# split over plate-night / plate-cinema)
# ==================================================================
def beat4(t):
    A = anchors(4)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)

    if t < A[6]:
        im = plate_frame("plate-cinema.mp4", t, grade=(0.96, 1.0, 1.0))
        dr = ImageDraw.Draw(im)
        _paste_band(im, ease(t / 0.8), top=True)
        text_a(im, (W / 2, 96), "A licensed, certified ecosystem — end to end",
               f_big, FG, hdr_gate(t), anchor="mm")
        # chain of five blocks
        blocks = ["Authoring Tools", "Mastering Display", "encoder",
                  "decoder", "display"]
        bx0, bw, gap, by, bh = 60, 216, 20, 250, 120
        # stamp schedule: tools (A2), mastering (A3), decoder+display (A4)
        stamp_at = [A[2], A[3], A[4], A[4], A[4]]
        for i, lab in enumerate(blocks):
            x = bx0 + i * (bw + gap)
            st = A[1] + i * max(0.1, (A[2] - A[1])) / 5.0
            ba = ease((t - st) / 0.5) if t >= st else 0.0
            if ba <= 0:
                continue
            panel_box(dr, (x, by, x + bw, by + bh), fill=mix(BG, PANEL, ba),
                      edge=mix(BG, EDGE, ba))
            words = lab.split()
            if len(words) == 2:
                text_a(im, (x + bw / 2, by + 44), words[0], f_sm, FG, ba, anchor="mm")
                text_a(im, (x + bw / 2, by + 72), words[1], f_sm, FG, ba, anchor="mm")
            else:
                text_a(im, (x + bw / 2, by + 58), lab, f_sm, FG, ba, anchor="mm")
            if i < 4:
                arrow(dr, (x + bw + 2, by + bh / 2), (x + bw + gap - 2, by + bh / 2),
                      mix(BG, MUT, ba), 3)
            # certification stamp lands in turn
            if t >= stamp_at[i]:
                sa = ease((t - stamp_at[i]) / 0.45)
                scol = mix(BG, GREEN, sa)
                dr.rounded_rectangle([x + 34, by + bh + 22, x + bw - 34, by + bh + 62],
                                     8, fill=mix(BG, (16, 16, 22), sa), outline=scol, width=3)
                text_a(im, (x + bw / 2, by + bh + 42), "certified", f_sm, GREEN, sa,
                       anchor="mm")
                # check mark
                cx, cy = x + bw / 2, by + bh - 26
                dr.line([cx - 14, cy, cx - 4, cy + 10], fill=mix(BG, GREEN, sa), width=4)
                dr.line([cx - 4, cy + 10, cx + 16, cy - 12], fill=mix(BG, GREEN, sa), width=4)
        # licence tag hanging from the chain
        if t >= A[4]:
            la = ease((t - A[4]) / 0.7)
            cx = bx0 + 2 * (bw + gap) + bw / 2
            dr.line([cx, by + bh + 62, cx, by + bh + 96], fill=mix(BG, GOLD, la), width=2)
            dr.rounded_rectangle([cx - 70, by + bh + 96, cx + 70, by + bh + 140], 10,
                                 fill=mix(BG, (44, 36, 10), la),
                                 outline=mix(BG, GOLD, la), width=2)
            text_a(im, (cx, by + bh + 118), "licence", f_sm, GOLD, la, anchor="mm")
        if t >= A[5]:
            _paste_band(im, ease((t - A[5]) / 0.7))
            text_a(im, (W / 2, 640),
                   "The same trims, the same behaviour, on every certified screen",
                   f_lab, FG, ease((t - A[5]) / 0.7), anchor="mm")
        return im

    # ---- closing split (sentences 7-10): bare PQ over the night
    # plate (left) vs the full certified chain over the cinema
    # plate (right) ----
    sa = ease((t - A[6]) / 0.8)
    left = plate_crop("plate-night.mp4", t, (320, 0, 960, 720), (640, 720),
                      grade=(0.96, 1.0, 1.0))
    right = plate_crop("plate-cinema.mp4", t, (320, 0, 960, 720), (640, 720),
                       grade=(0.96, 1.0, 1.0))
    im = Image.new("RGBA", (W, H), BG + (255,))
    im.alpha_composite(left, (0, 0))
    im.alpha_composite(right, (640, 0))
    dr = ImageDraw.Draw(im)
    dr.line([640, 0, 640, 720], fill=EDGE, width=3)
    # left: the bare curve
    panel_box(dr, (80, 150, 580, 520), fill=mix(BG, PANEL, sa), edge=mix(BG, EDGE, sa))
    pts = pq_curve_pts(130, 210, 400, 240)
    dr.line(pts, fill=mix(BG, CYAN, sa), width=4)
    if sa > 0.7:
        text_a(im, (330, 180), "PQ — a curve", f_lab, FG, anchor="mm")
        text_a(im, (330, 478), "A standard — free to use", f_sm, CYAN, anchor="mm")
    # right: the curve inside the certified chain
    panel_box(dr, (700, 150, 1200, 520), fill=mix(BG, PANEL, sa), edge=mix(BG, GOLD, sa))
    pts = pq_curve_pts(740, 220, 190, 130)
    dr.line(pts, fill=mix(BG, CYAN, sa), width=3)
    if sa > 0.7:
        text_a(im, (950, 180), "Dolby Vision", f_lab, FG, anchor="mm")
        mini = ["tools", "master", "encode", "decode", "display"]
        for i, lab in enumerate(mini):
            x = 736 + i * 90
            dr.rounded_rectangle([x, 396, x + 82, 436], 8, outline=GOLD, width=2)
            text_a(im, (x + 41, 416), lab, F(FR, 14), FG, anchor="mm")
            dr.line([x + 24, 380, x + 34, 390], fill=GREEN, width=3)
            dr.line([x + 34, 390, x + 50, 372], fill=GREEN, width=3)
        text_a(im, (950, 478), "Curve + authored intent + certified delivery",
               f_sm, GOLD, anchor="mm")
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.7))
        text_a(im, (W / 2, 600), "Dolby Vision is that curve, plus authored intent,",
               f_lab, FG, ease((t - A[8]) / 0.7), anchor="mm")
    if t >= A[9]:
        text_a(im, (W / 2, 644), "Plus an industry arranged to deliver it intact.",
               f_lab, FG, ease((t - A[9]) / 0.7), anchor="mm")
        text_a(im, (W / 2, 690), "A product, built on top of a function.", f_lab, GOLD,
               ease((t - A[9] - 0.4) / 0.7) if t > A[9] + 0.4 else 0.0, anchor="mm")
    return im

if __name__ == "__main__":
    assert abs(pq_eotf(0.5) - 92.6) < 2.0, pq_eotf(0.5)
    assert abs(pq_eotf(1.0) - 10000) < 1.0, pq_eotf(1.0)
    print("PQ anchors OK:", round(pq_eotf(0.5), 1), round(pq_eotf(1.0), 1))
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
