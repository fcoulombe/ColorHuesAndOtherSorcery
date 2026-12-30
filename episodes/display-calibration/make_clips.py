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

def _fit_font(path, size, text, max_w):
    """Shrink-to-fit (text-fix pattern M6): step the font down until
    the text fits max_w, so a line never spills past its box."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate() (pattern M1).
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    # shrink-to-fit (M6): title/sub never wider than the box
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

# ================= Display Calibration (Ep30) =================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    if t < A[5] and plate_bg(im, "plate-cal.mp4", t, "No two units come off the line alike"):
        return im
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Calibration changes the display; a profile describes it", F(FB, 30), FG, hdr_gate(t))
    for i, (lab, tint) in enumerate((("Unit one — white leans warm", (255, 214, 170)), ("Unit two — white leans cool", (190, 215, 255)))):
        x = 140 + i * 520
        panel_box(dr, [x, 190, x + 480, 470])
        dr.rectangle([x + 60, 240, x + 420, 380], fill=tint)
        text_a(im, (x + 240, 425), lab, F(FR, 20), MUT, 1.0, anchor="mm")
    if t >= A[7]:
        chip(im, dr, (120, 520, 560, 608), "Calibration", "Adjust the display to a target — then prove it", ease((t - A[7]) / .6))
    if t >= A[8]:
        chip(im, dr, (720, 520, 1160, 608), "Profiling", "Measure the behavior and write it down — an ICC profile", ease((t - A[8]) / .6), title_col=CYAN)
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / .6)); band_fit(im, 650, "A perfect description of a display never set right is the commonest failure", ease((t - A[9]) / .6))
    return im

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Pick the target before you touch anything", F(FB, 32), FG, hdr_gate(t))
    cards = [("White point", "D65", CYAN), ("Tone curve — EOTF", "sRGB curve · BT.1886 · PQ", GOLD), ("Gamut", "sRGB · Rec. 709 · DCI-P3", GREEN), ("Brightness", "About 100 cd/m² in a dim room", RED)]
    for i, (lab, val, c) in enumerate(cards):
        y = 170 + i * 118
        if t >= A[i] if i < 3 else t >= A[6]:
            panel_box(dr, [240, y, 1040, y + 96])
            text_a(im, (280, y + 48), lab, F(FB, 24), c, 1.0, anchor="lm")
            text_a(im, (1000, y + 48), val, F(FB, 22), FG, 1.0, anchor="rm")
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / .6)); band_fit(im, 640, "First pass costs nothing: the display's own controls, set close by hand", ease((t - A[8]) / .6))
    return im

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Two ways to measure light", F(FB, 32), FG, hdr_gate(t))
    panel_box(dr, [90, 180, 600, 520])
    text_a(im, (345, 215), "Colorimeter", F(FB, 26), CYAN, 1.0, anchor="mm")
    text_a(im, (345, 265), "Three filters imitate the eye's three responses", _fit_font(FR, 20, "Three filters imitate the eye's three responses", 486), FG, 1.0, anchor="mm")
    for i, c in enumerate((RED, GREEN, BLUE)):
        dr.polygon([(180 + i * 130, 330), (240 + i * 130, 330), (210 + i * 130, 420)], fill=mix(BG, c, .6), outline=EDGE)
    # Card body lines are shrink-to-fit to the card width (510 - 24):
    # the two footer lines previously ran full-width and collided
    # between the cards (screens-prep 2026-12-29 §3, Ep73 FAIL).
    text_a(im, (345, 475), "Fast, cheap, strong in near darkness — three sums, never the spectrum", _fit_font(FR, 18, "Fast, cheap, strong in near darkness — three sums, never the spectrum", 486), MUT, 1.0, anchor="mm")
    panel_box(dr, [680, 180, 1190, 520])
    text_a(im, (935, 215), "Spectrophotometer", F(FB, 26), GOLD, 1.0, anchor="mm")
    text_a(im, (935, 265), "Splits light into thin wavelength slices", _fit_font(FR, 20, "Splits light into thin wavelength slices", 486), FG, 1.0, anchor="mm")
    for i in range(28):
        x = 730 + i * 15
        hgt = 60 + 70 * math.exp(-((i - 8) ** 2) / 8) + 90 * math.exp(-((i - 19) ** 2) / 5)
        c = (RED, GREEN, BLUE)[0 if i < 10 else (1 if i < 18 else 2)]
        dr.rectangle([x, 430 - hgt, x + 10, 430], fill=mix(BG, c, .85))
    text_a(im, (935, 475), "Slower, pricier — and the reference the first kind is corrected against", _fit_font(FR, 18, "Slower, pricier — and the reference the first kind is corrected against", 486), MUT, 1.0, anchor="mm")
    if t >= A[10]:
        _paste_band(im, ease((t - A[10]) / .6)); band_fit(im, 610, "Both kinds age — the meter gets checked, or its readings become the error", ease((t - A[10]) / .6))
    return im

def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Measure, correct, measure again", F(FB, 32), FG, hdr_gate(t))
    # patch grid being measured one by one; measured patch converges to target
    cols, rows, cell = 10, 5, 62
    step = int((t - A[0]) * 2.2) if t >= A[0] else 0
    for i in range(cols):
        for j in range(rows):
            idx = j * cols + i
            base = [(200, 90, 80), (90, 190, 100), (90, 110, 210), (210, 190, 90), (170, 90, 190)][idx % 5]
            off = ((idx * 37) % 41) - 20
            conv = clamp((step - idx) / 6)
            col = tuple(max(0, min(255, int(v + off * (1 - conv)))) for v in base)
            dr.rectangle([190 + i * cell, 190 + j * cell, 190 + i * cell + cell - 8, 190 + j * cell + cell - 8], fill=col, outline=EDGE)
            if idx == step:
                dr.rectangle([190 + i * cell - 4, 190 + j * cell - 4, 190 + i * cell + cell - 4, 190 + j * cell + cell - 4], outline=GOLD, width=3)
    text_a(im, (640, 560), "Hundreds of patches — show, measure, nudge, repeat, until the error is small", F(FB, 21), MUT, 1.0, anchor="mm")
    # Anchors remapped for the Dec 29, 2026 trim: beat 4 lost its old
    # sentence 3 (the LUT callback), so verification is now A[2],
    # delta E is A[4] and the close is A[10].
    if t >= A[2]:
        chip(im, dr, (800, 96, 1180, 184), "Then verify", "Fresh patches, a fresh measurement", ease((t - A[2]) / .6))
    if A[4] <= t < A[10]:
        # end-gated (pattern M2/M5): the delta E line owns y=610 only
        # until the closing band line takes the bottom zone at A[10]
        text_a(im, (640, 610), "The error, as a number: delta E", F(FB, 24), GOLD, ease((t - A[4]) / .6), anchor="mm")
    if t >= A[10]:
        _paste_band(im, ease((t - A[10]) / .6)); band_fit(im, 650, "Calibration is not a ceremony. It is maintenance", ease((t - A[10]) / .6))
    return im

if __name__ == "__main__":
    render(1, beat1); render(2, beat2); render(3, beat3); render(4, beat4)
    print("CLIPS DONE")
