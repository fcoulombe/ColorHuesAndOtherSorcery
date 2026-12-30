"""Animated clips — PIL + numpy + stdlib only (Mac build safe). Full-length
30 fps renders timed from panels.sentence_windows (ASR-anchored via
timings.json when present). Cinematic plates (clips/plate-*.mp4, generated)
carry scene phases; programmatic overlays/diagrams carry the information."""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import panels as _panels

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (12, 12, 16); FG = (240, 240, 235); MUT = (172, 172, 168)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255); WHITE = (245, 245, 240)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u): return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30

# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate(). (M1, text-fix-patterns)
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w. (M6)"""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)

ATEMPO = 0.92
TAIL_PAD = dict(_panels.TAIL_PAD)

def seg_dur(idx):
    p = os.path.join(HERE, "audio-umbrella", f"beat{idx}.mp3")
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", p],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"]) / ATEMPO + TAIL_PAD.get(idx, 0.0)

def anchors(idx):
    """Sentence start times (fitted) for beat idx (1-based)."""
    speech = seg_dur(idx) - TAIL_PAD.get(idx, 0.0)
    return [w[0] for w in _panels.sentence_windows(idx - 1, speech)]

def render(idx, fn):
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    fd = os.path.join(FRAMES, f"beat{idx}"); os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd): os.remove(os.path.join(fd, old))
    for k in range(n):
        fn(k / FPS).convert("RGB").save(os.path.join(fd, f"{k:04d}.png"))
        if k % 600 == 0: print(f"  beat{idx} frame {k}/{n}", flush=True)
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

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da), p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

def _band_profile(top=False):
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        yy = (H - 1 - y) if top else y
        if yy < 515: a = 0.0
        elif yy < 575: a = (yy - 515) / 60.0
        elif yy <= 640: a = 1.0
        elif yy < 675: a = 1.0 - (yy - 640) / 35.0
        else: a = 0.0
        prof[y] = a * 120.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")
BAND = _band_profile(); TOPBAND = _band_profile(top=True)
def _paste_band(im, a, top=False):
    if a <= 0: return
    band = TOPBAND if top else BAND
    if a < 0.999:
        band = band.copy(); band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))

def band_fit(im, y, s, alpha, size=26):
    sz = size
    while sz > 16 and tw(F(FB, sz), s) > 1170: sz -= 1
    text_a(im, (W / 2, y), s, F(FB, sz), FG, alpha, anchor="mm")

def chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title, _fit_font(FB, 30, title, max_w), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w), title_col, alpha, anchor="mm")

class PlateReader:
    def __init__(self, path, tail_from=None):
        self.path = path
        out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                              "-show_entries", "stream=avg_frame_rate,width,height",
                              "-show_entries", "format=duration", "-of", "json", path],
                             capture_output=True, text=True)
        info = json.loads(out.stdout); st = info["streams"][0]
        self.w, self.h = int(st["width"]), int(st["height"])
        try: num, den = st["avg_frame_rate"].split("/"); self.fps = float(num) / float(den)
        except Exception: self.fps = 24.0
        if not (1.0 < self.fps < 120.0): self.fps = 24.0
        self.n = max(1, int(round(float(info["format"]["duration"]) * self.fps)))
        self.tail_idx = None if tail_from is None else int(round(tail_from * self.fps))
        self.cache = {}; self.proc = None; self.next_idx = 0; self.cur_idx = -1; self.cur_img = None
    def _start(self):
        if self.proc is not None:
            try: self.proc.kill()
            except Exception: pass
        self.proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", self.path, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.next_idx = 0; self.cur_idx = -1; self.cur_img = None
    def _read_next(self):
        raw = self.proc.stdout.read(self.w * self.h * 3)
        if len(raw) < self.w * self.h * 3: return None
        img = Image.frombytes("RGB", (self.w, self.h), raw)
        idx = self.next_idx; self.next_idx += 1; self.cur_idx, self.cur_img = idx, img
        if self.tail_idx is not None and idx >= self.tail_idx: self.cache[idx] = img
        return img
    def frame(self, src_t):
        idx = max(0, min(self.n - 1, int(round(src_t * self.fps))))
        if idx in self.cache: return self.cache[idx]
        if idx == self.cur_idx: return self.cur_img
        if self.proc is None or idx < self.next_idx: self._start()
        while self.next_idx <= idx:
            if self._read_next() is None: break
        return self.cur_img

_PLATES = {}
def plate(name):
    if name not in _PLATES:
        p = os.path.join(CLIPS, name)
        _PLATES[name] = PlateReader(p, tail_from=0.0) if os.path.exists(p) else None
    return _PLATES[name]

def pingpong(t, rate=0.45):
    u = (t * rate) % 20.0
    return u if u <= 10.0 else 20.0 - u

def plate_bg(im, name, t, top_text=None):
    pr = plate(name)
    if pr is None: return False
    im.paste(pr.frame(pingpong(t)).convert("RGBA"), (0, 0))
    _paste_band(im, ease(t / 0.8), top=True)
    if top_text:
        text_a(im, (110, 84), top_text, F(FB, 32), FG, hdr_gate(t))
    return True

# ================= QLED (Ep26) =================
def _dot(dr, cx, cy, r, col, glow=0.35):
    # Halo capped at 1.5x radius (was 3x): at 3x the large red dot's
    # halo (r=64 -> 192 px) covered the beat-1 headline (y 84..116).
    for f, a in ((1.5, glow / 3), (1.25, glow / 2)):
        dr.ellipse([cx - r * f, cy - r * f, cx + r * f, cy + r * f], fill=mix(BG, col, a))
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)

def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    if t < A[1] and plate_bg(im, "plate-qled.mp4", t, "A crystal whose size is its color"):
        return im
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Quantum dots — size chooses the color", F(FB, 32), FG, hdr_gate(t))
    rows = [(RED, 64, "Larger — red"), (GREEN, 44, "Smaller — green"), (BLUE, 28, "Smaller still — blue")]
    for i, (c, r, lab) in enumerate(rows):
        cy = 230 + i * 150
        _dot(dr, 330, cy, r, c, .5)
        # box the dot sits in (the physics picture)
        dr.rectangle([330 - r - 26, cy - r - 26, 330 + r + 26, cy + r + 26], outline=EDGE, width=2)
        text_a(im, (520, cy), lab, F(FB, 26), c, ease((t - A[5 + i]) / .6) if t >= A[5] else 0, anchor="lm")
        # wave that fits the box
        # wave starts at x=850, right of the row labels (which end
        # ~x=820): at x=560 the curve struck through its own label
        pts = [(850 + k * 6, cy + int((r * 0.55) * math.sin(k / (3.2 + i * 1.6)))) for k in range(45)]
        dr.line(pts, fill=mix(BG, c, .8), width=3)
    if t >= A[11]:
        _paste_band(im, ease((t - A[11]) / .6)); band_fit(im, 610, "Tuned by how big it grows — like bells cast in different sizes", ease((t - A[11]) / .6))
    return im

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "The film inside today's QLED", F(FB, 32), FG, hdr_gate(t))
    # path: blue backlight -> dot film -> panel
    dr.rectangle([110, 300, 200, 420], fill=mix(BG, BLUE, .8), outline=EDGE)
    text_a(im, (155, 460), "Blue LED backlight", F(FR, 18), BLUE, 1.0, anchor="mm")
    dr.rectangle([430, 240, 470, 480], fill=mix(BG, (60, 60, 70), 1), outline=EDGE)
    for k in range(9):
        _dot(dr, 450, 265 + k * 26, 7, RED if k % 2 else GREEN, .8)
    text_a(im, (450, 520), "Quantum dot film", F(FR, 18), MUT, 1.0, anchor="mm")
    dr.rectangle([760, 240, 800, 480], outline=EDGE, width=2)
    text_a(im, (780, 520), "LCD panel", F(FR, 18), MUT, 1.0, anchor="mm")
    for y, c in ((300, BLUE), (360, RED), (420, GREEN)):
        dr.line([200, 360, 430, y], fill=mix(BG, BLUE, .8), width=4)
        dr.line([470, y, 760, y], fill=mix(BG, c, .9), width=4)
        dr.line([800, y, 1120, y], fill=mix(BG, c, .9), width=5)
    if t >= A[8]:
        chip(im, dr, (120, 140, 520, 228), "Wide gamut", "Past DCI-P3, toward Rec. 2020", ease((t - A[8]) / .6))
    if t >= A[10]:
        chip(im, dr, (760, 140, 1160, 228), "Color volume", "Saturated color that holds at brightness", ease((t - A[10]) / .6), title_col=CYAN)
    if t >= A[12]:
        _paste_band(im, ease((t - A[12]) / .6)); band_fit(im, 610, "The panel has not changed its nature. It has been handed better light", ease((t - A[12]) / .6))
    return im

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "A name that arrived after the technology", F(FB, 32), FG, hdr_gate(t))
    tl = [(2013, "Sony — Triluminos", CYAN), (2017, "Samsung — QLED at CES", GOLD), (2017.4, "The QLED Alliance", GREEN)]
    dr.line([140, 400, 1140, 400], fill=MUT, width=3)
    for j, (yr, lab, c) in enumerate(tl):
        x = 140 + (yr - 2012) / 7 * 1000
        dr.ellipse([x - 8, 392, x + 8, 408], fill=c)
        # M4 stagger: the two 2017 points are 57 px apart, so centred
        # year/name labels collide; the Alliance pair rides a
        # different baseline (year 300, label 505) than Samsung's
        # (350 / 450) — >=46 px of clear air between glyph bands.
        yr_y, lab_y = (300, 505) if j == 2 else (350, 450)
        text_a(im, (x, yr_y), str(int(yr)), F(FB, 24), c, 1.0, anchor="mm")
        text_a(im, (x, lab_y), lab, F(FR, 19), FG, 1.0, anchor="mm")
    if t >= A[3]:
        chip(im, dr, (330, 150, 950, 238), "A marketing term", "Not a panel technology of its own", ease((t - A[3]) / .6))
    if t >= A[5]:
        text_a(im, (640, 560), "QLED — one letter from OLED", F(FB, 28), GOLD, ease((t - A[5]) / .6), anchor="mm")
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / .6)); band_fit(im, 610, "Read the label as a claim about color, not as a kind of screen", ease((t - A[6]) / .6))
    return im

def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "The QLED that is not on sale", F(FB, 32), FG, hdr_gate(t))
    # left: promised QD-EL (dots driven directly); right: QD-OLED
    # (diagram shifted down 60 px from the original 170..500 layout so
    # the A[4] chip can sit at y 128..216, clear of the headline)
    panel_box(dr, [90, 230, 600, 560])
    text_a(im, (345, 260), "Electroluminescent dots — QDEL / NanoLED", F(FB, 20), GOLD, 1.0, anchor="mm")
    for i in range(5):
        for j in range(3):
            _dot(dr, 170 + i * 90, 350 + j * 70, 16, (RED, GREEN, BLUE)[(i + j) % 3], .6)
    text_a(im, (345, 600), "Current drives the dots directly — a laboratory display", F(FR, 19), MUT, 1.0, anchor="mm")
    panel_box(dr, [680, 230, 1190, 560])
    text_a(im, (935, 260), "QD-OLED — a different design", F(FB, 20), CYAN, 1.0, anchor="mm")
    for i in range(5):
        for j in range(3):
            dr.rectangle([760 + i * 70, 320 + j * 70, 800 + i * 70, 360 + j * 70], fill=mix(BG, BLUE, .85))
            _dot(dr, 780 + i * 70, 340 + j * 70, 8, (RED, GREEN, BLUE)[(i + j) % 3], .9)
    text_a(im, (935, 600), "Blue OLED light, converted by dots — next episode", F(FR, 19), MUT, 1.0, anchor="mm")
    if t >= A[4]:
        chip(im, dr, (330, 128, 950, 216), "Not a television you can buy", "Every QLED on sale is the film kind", ease((t - A[4]) / .6))
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / .6)); band_fit(im, 640, "Purer light, brighter light — the same LCD heart", ease((t - A[9]) / .6))
    return im

if __name__ == "__main__":
    render(1, beat1); render(2, beat2); render(3, beat3); render(4, beat4)
    print("CLIPS DONE")
