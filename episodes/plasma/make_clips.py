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

# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate(). (M1, Dec 27 patterns)
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w. (M6)"""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)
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
        # M1: the plate headline sits in the header pill's zone at beat
        # start — gate it until the pill is gone (hdr_gate).
        text_a(im, (110, 84), top_text, F(FB, 32), FG, hdr_gate(t))
    return True

# ================= Plasma (Ep28) =================
def _cells(dr, litfn, x0=240, y0=190, cols=15, rows=8, cell=52):
    for i in range(cols):
        for j in range(rows):
            c = (RED, GREEN, BLUE)[(i + j) % 3]
            on = litfn(i, j)
            dr.rectangle([x0 + i * cell, y0 + j * cell, x0 + i * cell + cell - 8, y0 + j * cell + cell - 8],
                         fill=mix(BG, c, .9 if on else .05), outline=EDGE)

def beat1(t):
    # TRIM Dec 29, 2026: sentences remapped (9, was 12) — plate phase
    # now ends at A[1]; chip anchor A[3]; bottom line A[5]; band A[7].
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    if t < A[1] and plate_bg(im, "plate-plasma.mp4", t, "Millions of tiny sealed cells of gas"):
        return im
    dr = ImageDraw.Draw(im)
    # M1: this headline can appear (~A[1]) while the header pill is
    # still fading — gate it with hdr_gate.
    text_a(im, (110, 84), "Each cell a miniature fluorescent lamp", F(FB, 32), FG, hdr_gate(t))
    flick = lambda i, j: ((i * 7 + j * 13 + int(t * 9)) % 5) != 0
    _cells(dr, flick)
    if t >= A[3]:
        # M3: chip moved off the headline line (was (120, 96, 560, 184),
        # sitting on the headline's glyphs) to below the headline's
        # band, right side, over the cells like the Kuro/burn-in chips.
        chip(im, dr, (720, 132, 1160, 220), "Gas breaks down into plasma", "Ultraviolet in — visible color out", ease((t - A[3]) / .6))
    if A[5] <= t < A[7]:
        # M2/M5 end-gate: this line owns y=650 only until the band
        # line takes the bottom zone at A[7].
        text_a(im, (640, 650), "No filament, no backlight, no shutter — emissive, pixel by pixel", F(FB, 22), GOLD, ease((t - A[5]) / .6), anchor="mm")
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / .6)); band_fit(im, 610, "A discharge is on or off — it cannot dim politely", ease((t - A[7]) / .6))
    return im

def beat2(t):
    # TRIM Dec 29, 2026: sentences remapped (8, was 11) — band anchor
    # A[9] -> A[7]; A[2]/A[3]/A[5] anchors unchanged.
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Gray built from time — sub-fields", F(FB, 32), FG, hdr_gate(t))
    weights = [1, 2, 4, 8, 16, 32, 64, 128]
    fired = {1, 4, 32}  # = 37
    x = 130
    for wgt in weights:
        on = wgt in fired
        wd = 30 + wgt * 6
        dr.rectangle([x, 300, x + wd, 380], fill=mix(BG, GOLD, .9 if on else .12), outline=EDGE, width=2)
        text_a(im, (x + wd / 2, 420), str(wgt), F(FB, 20), GOLD if on else MUT, 1.0, anchor="mm")
        x += wd + 14
    text_a(im, (640, 200), "One frame, sliced into weighted pulses", F(FB, 24), FG, ease((t - A[2]) / .6) if t >= A[2] else 0, anchor="mm")
    if t >= A[3]:
        chip(im, dr, (830, 96, 1180, 184), "1 + 4 + 32 = 37", "Thirty-seven parts of brightness", ease((t - A[3]) / .6))
    if t >= A[5]:
        text_a(im, (640, 500), "Eight sub-fields spell out 256 shades — your eye adds the flashes", F(FB, 22), MUT, ease((t - A[5]) / .6), anchor="mm")
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / .6)); band_fit(im, 610, "Move your eyes, and the trains land wrong — dynamic false contouring", ease((t - A[7]) / .6))
    return im

def beat3(t):
    # TRIM Dec 29, 2026: sentence count unchanged (8); anchors unchanged.
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Why it ruled the dark", F(FB, 32), FG, hdr_gate(t))
    _cells(dr, lambda i, j: (i + j) % 4 == 0, x0=190, y0=180, cols=17, rows=9, cell=52)
    if t < A[7]:
        # M2/M5 end-gate: the static bottom line owns y=660 only until
        # the band line takes the bottom zone at A[7] (the two stacked
        # and overlapped in the Dec 29 audit's beat-3 end frames).
        text_a(im, (640, 660), "Cells that stay off make almost no light — and the picture holds from wide angles", F(FB, 21), MUT, 1.0, anchor="mm")
    if t >= A[5]:
        # M6: chip widened (was (760, 96, 1160, 184)) so the sub-line
        # fits inside the box with shrink-to-fit instead of spilling
        # past both edges.
        chip(im, dr, (700, 96, 1200, 184), "Kuro", "Pioneer's high-water mark — the name means black", ease((t - A[5]) / .6))
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / .6)); band_fit(im, 610, "The emissive ideal made ordinary — a screen of little lamps", ease((t - A[7]) / .6))
    return im

def beat4(t):
    # TRIM Dec 29, 2026: sentences remapped (9, was 11) — the five
    # cause sentences compress to three, so the cause bars are now
    # three rows timed A[1]/A[2]/A[3]; Panasonic line A[4]; burn-in
    # chip A[5]; band A[8].
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Why it died", F(FB, 32), FG, hdr_gate(t))
    causes = [("Power and heat", RED), ("Brightness, shrink and 4K", GOLD), ("Rules and cheap LCDs", BLUE)]
    for i, (lab, c) in enumerate(causes):
        if t >= A[1 + i]:
            y = 190 + i * 82
            dr.rectangle([240, y, 240 + (760 - i * 90), y + 48], fill=mix(BG, c, .55), outline=EDGE)
            text_a(im, (260, y + 24), lab, F(FB, 22), FG, 1.0, anchor="lm")
    if t >= A[4]:
        # M5: moved up from y=640 (was stacked on the band line at
        # y=610 in the closing pair) to y=500, clear of the band zone;
        # the three cause rows now end at y=402.
        text_a(im, (640, 500), "Panasonic, the last champion, announced its exit in 2013", F(FB, 22), MUT, ease((t - A[4]) / .6), anchor="mm")
    if t >= A[5]:
        # M6: chip widened (was (700, 96, 1180, 184)) — its sub-line
        # ran to the right frame edge; now shrink-to-fit inside a
        # wider box.
        chip(im, dr, (660, 96, 1240, 184), "Not on the list: burn-in", "The record blames power, heat, brightness, size, cost and rules", ease((t - A[5]) / .6), title_col=CYAN)
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / .6)); band_fit(im, 610, "Next — the same emissive idea, rebuilt without the gas, in solid state", ease((t - A[8]) / .6))
    return im

if __name__ == "__main__":
    render(1, beat1); render(2, beat2); render(3, beat3); render(4, beat4)
    print("CLIPS DONE")
