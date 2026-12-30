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

HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element (text-fix pattern M1)."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w (M6)."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


def chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(FB, 30, title, max_w), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")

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

# ================= OLED (Ep27) =================
def _pixels(dr, x0, y0, cols, rows, lit, cols_rgb=None, cell=34):
    for i in range(cols):
        for j in range(rows):
            c = (cols_rgb or (RED, GREEN, BLUE))[(i + j) % 3] if cols_rgb != "white" else WHITE
            on = lit(i, j)
            dr.rectangle([x0 + i * cell, y0 + j * cell, x0 + i * cell + cell - 6, y0 + j * cell + cell - 6],
                         fill=mix(BG, c, .9 if on else .06), outline=EDGE)

def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    if t < A[1] and plate_bg(im, "plate-oled.mp4", t, "Every subpixel its own light"):
        return im
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "No backlight. No shutter. Each subpixel shines", F(FB, 32), FG, hdr_gate(t))
    star = (7, 2)
    _pixels(dr, 300, 200, 12, 7, lambda i, j: (i, j) == star or (abs(i - 7) + abs(j - 2)) == 3)
    if t >= A[6]:
        chip(im, dr, (760, 200, 1160, 288), "Off is truly off", "Perfect black, pixel by pixel", ease((t - A[6]) / .6))
    if t >= A[8]:
        chip(im, dr, (120, 560, 560, 648), "Microseconds", "Nothing twists or untwists", ease((t - A[8]) / .6), title_col=CYAN)
    if t >= A[9]:
        text_a(im, (900, 610), "The gift — and the bill", F(FB, 24), GOLD, ease((t - A[9]) / .6), anchor="mm")
    return im

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "WRGB — brightness borrowed from white", F(FB, 32), FG, hdr_gate(t))
    # four subpixels: R G B filtered + W unfiltered
    labs = [("Red filter", RED), ("Green filter", GREEN), ("Blue filter", BLUE), ("White — no filter", WHITE)]
    share = clamp((t - A[5]) / max(1.0, (A[9] - A[5]))) if t >= A[5] else 0.0
    for i, (lab, c) in enumerate(labs):
        x = 150 + i * 260
        hgt = 300 if i == 3 else 300 - 140 * share
        dr.rectangle([x, 520 - hgt, x + 170, 520], fill=mix(BG, c, .85), outline=EDGE, width=2)
        text_a(im, (x + 85, 556), lab, F(FR, 19), c, 1.0, anchor="mm")
        if i < 3 and t >= A[7]:
            dr.line([x + 10, 520 - hgt, x + 160, 520 - hgt - 30], fill=mix(BG, (255, 180, 190), share), width=2)
    text_a(im, (640, 160), "As brightness climbs, the white share grows — and color dilutes", F(FB, 22), MUT, ease((t - A[7]) / .6) if t >= A[7] else 0, anchor="mm")
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / .6)); band_fit(im, 610, "Brightness bought with white is brightness color cannot spend", ease((t - A[9]) / .6))
    return im

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "QD-OLED — converted, not filtered", F(FB, 32), FG, hdr_gate(t))
    for i, (lab, c) in enumerate((("Blue, as it is", BLUE), ("Blue → red dots", RED), ("Blue → green dots", GREEN))):
        x = 150 + i * 350
        panel_box(dr, [x, 200, x + 300, 470])
        dr.rectangle([x + 30, 400, x + 270, 440], fill=mix(BG, BLUE, .9))
        text_a(im, (x + 150, 505), "Blue OLED layer", F(FR, 18), BLUE, 1.0, anchor="mm")
        if i == 0:
            dr.ellipse([x + 120, 260, x + 180, 320], fill=BLUE)
        else:
            for k in range(5):
                dr.ellipse([x + 60 + k * 38, 275, x + 82 + k * 38, 297], fill=c)
        text_a(im, (x + 150, 235), lab, F(FB, 20), c, 1.0, anchor="mm")
    if t >= A[4]:
        chip(im, dr, (330, 132, 950, 192), "Nothing is filtered away", "", ease((t - A[4]) / .6))
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / .6)); band_fit(im, 610, "Color volume holds open at the top, where WRGB narrows", ease((t - A[6]) / .6))
    return im

def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "The shared budget — and the wear", F(FB, 32), FG, hdr_gate(t))
    if t < A[5]:
        # ABL: bright share grows, overall level dims
        share = clamp(0.15 + 0.75 * clamp((t - A[1]) / max(1.0, A[3] - A[1]))) if t >= A[1] else 0.15
        level = 1.0 - 0.45 * share
        _pixels(dr, 240, 190, 16, 9, lambda i, j: (i / 16 + j / 9) / 2 < share, cell=44)
        for i in range(16):
            for j in range(9):
                pass
        text_a(im, (640, 640), f"ABL — the bright share grows, the panel dims everything to fit the budget", F(FB, 22), GOLD, ease((t - A[2]) / .6) if t >= A[2] else 0, anchor="mm")
        # dim overlay to suggest ABL level
        ov = Image.new("RGBA", (W, H), (0, 0, 0, int(90 * (1 - level))))
        im.alpha_composite(ov, (0, 0))
        return im
    # burn-in: a fixed bright logo shape ages its pixels
    _pixels(dr, 240, 190, 16, 9, lambda i, j: True, cell=44)
    for i in range(16):
        for j in range(9):
            if 6 <= i <= 9 and 3 <= j <= 5:
                dr.rectangle([240 + i * 44, 190 + j * 44, 240 + i * 44 + 38, 190 + j * 44 + 38], fill=mix(BG, (90, 90, 95), .8))
    text_a(im, (640, 640), "A held shape ages its pixels faster — the ghost stays", F(FB, 22), RED, ease((t - A[7]) / .6) if A[7] <= t < A[11] else 0, anchor="mm")
    if t >= A[8]:
        chip(im, dr, (760, 96, 1160, 184), "Blue ages fastest", "Defenses: pixel shift, logo dimming, compensation cycles", ease((t - A[8]) / .6))
    if t >= A[11]:
        _paste_band(im, ease((t - A[11]) / .6)); band_fit(im, 610, "Next — two technologies promising the same trick without the organic wear", ease((t - A[11]) / .6))
    return im

if __name__ == "__main__":
    render(1, beat1); render(2, beat2); render(3, beat3); render(4, beat4)
    print("CLIPS DONE")
