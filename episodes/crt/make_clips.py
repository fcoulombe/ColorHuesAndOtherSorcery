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

# M1 (text-fix-patterns-2026-12-27): the build overlays the beat's header
# pill over the clip's first ~2.9 s (pill y 26..130, centred). Any in-scene
# text in the top zone must stay at alpha 0 until the pill is gone.
HDR_CLEAR = 3.0


def hdr_gate(t, fade=0.8):
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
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
        text_a(im, (110, 84), top_text, F(FB, 32), FG, ease(t / 0.8))
    return True

# ================= CRT (Ep24) =================
def _tube(dr, t, sweep=True):
    # tube outline: screen face right, neck left
    dr.polygon([(150, 200), (430, 290), (430, 430), (150, 520), (110, 470), (110, 250)], outline=EDGE, width=6)
    dr.rectangle([430, 290, 470, 430], outline=EDGE, width=3)  # neck
    dr.rectangle([880, 170, 920, 550], outline=FG, width=5)    # screen face (side view simplified)
    dr.rectangle([470, 300, 880, 420], outline=EDGE, width=2)
    text_a_current = None

def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    if t < A[2] and plate_bg(im, "plate-crt.mp4", t):
        text_a(im, (110, 84), "A gun, a beam, a phosphor screen", F(FB, 32), FG, hdr_gate(t))
        return im
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Inside the tube", f_big, FG, ease(t / 0.8))
    # side-view tube: neck left, screen right
    dr.polygon([(120, 250), (430, 300), (430, 420), (120, 470)], outline=EDGE, width=6)
    dr.rectangle([60, 320, 120, 400], outline=EDGE, width=5)
    dr.rectangle([900, 150, 940, 570], outline=FG, width=5)
    dr.line([430, 300, 900, 190], fill=EDGE, width=3); dr.line([430, 420, 900, 530], fill=EDGE, width=3)
    if t >= A[3]:
        text_a(im, (90, 290), "Heated cathode", f_sm, GOLD, ease((t - A[3]) / .6))
        dr.ellipse([86, 348, 106, 372], fill=GOLD)
        text_a(im, (300, 250), "Electron beam", f_sm, CYAN, ease((t - A[3]) / .6))
    if t >= A[4]:
        text_a(im, (470, 250), "Deflection yoke", f_sm, MUT, ease((t - A[4]) / .6))
        dr.rectangle([440, 330, 480, 390], outline=GOLD, width=3)
    # beam sweeps raster on the screen face: spot races line by line
    lines = 24; face = (906, 160, 934, 560)
    cyc = (t * 1.6) % 1.0
    li = int(cyc * lines); frac = cyc * lines - li
    for i in range(lines):
        y = 170 + i * 16
        a = 0.25 if i != li else 0.0
        dr.line([908, y, 932, y], fill=mix(BG, (120, 120, 130), 0.5), width=2)
    y = 170 + li * 16
    dr.line([908, y, 908 + 24 * frac, y], fill=CYAN, width=3)
    dr.ellipse([906 + 24 * frac - 4, y - 4, 906 + 24 * frac + 4, y + 4], fill=WHITE)
    if A[5] <= t < A[8]:
        chip(im, dr, (120, 560, 470, 648), "One spot at a time", "The beam lights exactly one point", ease((t - A[5]) / .6))
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / .6)); band_fit(im, 610, "Nothing inside the tube holds a frame — there is no frame to hold", ease((t - A[8]) / .6))
    return im

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Interlace — half a picture at a time", f_big, FG, hdr_gate(t))
    x0, x1, y0 = 240, 1040, 200; NL = 16; dy = 22
    phase = int(t * 2) % 2  # fields alternate
    for i in range(NL):
        y = y0 + i * dy
        field = i % 2
        on = (field == phase)
        col = GOLD if field == 0 else CYAN
        dr.line([x0, y, x1, y], fill=mix(BG, col, 0.95 if on else 0.25), width=6 if on else 3)
    text_a(im, (x0, y0 - 44), "Odd lines", f_lab, GOLD, ease((t - A[2]) / .6) if t >= A[2] else 0)
    text_a(im, (x1, y0 - 44), "Even lines", f_lab, CYAN, ease((t - A[2]) / .6) if t >= A[2] else 0, anchor="rm")
    if t >= A[2]:
        chip(im, dr, (830, 96, 1180, 184), "Two fields", "One frame, woven from halves", ease((t - A[2]) / .6))
    if A[4] <= t < A[7]:
        _paste_band(im, ease((t - A[4]) / .6)); band_fit(im, 610, "The Kell factor — detail between the lines is shared, blurred or lost", ease((t - A[4]) / .6))
    if t >= A[7]:
        # progressive: all lines every pass
        for i in range(NL):
            y = y0 + i * dy
            dr.line([x0, y, x1, y], fill=GREEN, width=5)
        chip(im, dr, (120, 560, 520, 648), "Progressive scan", "Every line, every pass — past 85 sweeps a second", ease((t - A[7]) / .6), title_col=GREEN)
    return im

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Keeping three beams honest", f_big, FG, hdr_gate(t))
    if t < A[6]:
        # shadow mask: beams converge through holes to RGB dots
        mx = 700
        for gy in range(210, 530, 40):
            for gx in range(760, 1120, 60):
                dr.ellipse([gx - 5, gy - 5, gx + 5, gy + 5], fill=BG, outline=MUT)
        dr.rectangle([748, 190, 1140, 550], outline=EDGE, width=2)
        guns = [(180, 260, RED), (180, 360, GREEN), (180, 460, BLUE)]
        hy = 330
        for gx, gy, c in guns:
            dr.line([gx, gy, mx, hy], fill=mix(BG, c, .8), width=3)
            dr.ellipse([gx - 10, gy - 10, gx + 10, gy + 10], fill=c)
        dr.line([mx - 14, 190, mx - 14, 550], fill=MUT, width=4)
        dots = [(820, hy - 26, RED), (820, hy, GREEN), (820, hy + 26, BLUE)]
        for dx, dy, c in dots: dr.ellipse([dx - 11, dy - 11, dx + 11, dy + 11], fill=c)
        text_a(im, (mx - 20, 160), "Shadow mask", f_lab, FG, ease((t - A[1]) / .6), anchor="rm")
        text_a(im, (830, 160), "Phosphor dots", f_lab, FG, ease((t - A[2]) / .6))
        if t >= A[3]:
            chip(im, dr, (120, 560, 560, 648), "About a fifth gets through", "The rest hits the mask as heat", ease((t - A[3]) / .6))
        if t >= A[5]:
            text_a(im, (120, 500), "Good masks are Invar — an alloy that barely expands", f_sm, GOLD, ease((t - A[5]) / .6))
        return im
    # aperture grille
    for gx in range(760, 1120, 24):
        dr.line([gx, 190, gx, 550], fill=MUT, width=2)
    for gy in range(210, 530, 40):
        for gx in range(772, 1120, 72):
            c = [RED, GREEN, BLUE][(gx // 24) % 3]
            dr.line([gx, gy - 12, gx, gy + 12], fill=c, width=7)
    dr.rectangle([748, 190, 1140, 550], outline=EDGE, width=2)
    dr.line([748, 330, 1140, 330], fill=(200, 200, 200), width=1)
    dr.line([748, 430, 1140, 430], fill=(200, 200, 200), width=1)
    text_a(im, (760, 160), "Aperture grille — vertical wires", f_lab, FG, ease((t - A[6]) / .6))
    text_a(im, (120, 240), "Trinitron, 1968", F(FB, 30), GOLD, ease((t - A[6]) / .6))
    text_a(im, (120, 290), "Brighter — more of the beam passes", f_sm, FG, ease((t - A[7]) / .6))
    if t >= A[8]:
        text_a(im, (120, 340), "Damper wires cross the grille — faint lines on bright pictures", f_sm, MUT, ease((t - A[8]) / .6))
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / .6)); band_fit(im, 610, "Dot pitch, about a quarter of a millimeter, caps the picture's fineness", ease((t - A[9]) / .6))
    return im

def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t >= A[10] and plate_bg(im, "plate-crt.mp4", t, None):
        _paste_band(im, ease((t - A[10]) / .6)); band_fit(im, 610, "Next — the flat panels that replaced it, starting with the liquid crystal display", ease((t - A[10]) / .6))
        return im
    text_a(im, (110, 84), "Why it died — and why it lingers", f_big, FG, hdr_gate(t))
    if t < A[6]:
        # depth comparison
        dr.polygon([(150, 220), (430, 300), (430, 430), (150, 510)], outline=EDGE, width=6)
        dr.rectangle([430, 300, 760, 430], outline=EDGE, width=4)
        dr.rectangle([900, 180, 930, 550], outline=FG, width=5)
        text_a(im, (150, 560), "A bigger screen means a deeper tube", f_lab, FG, ease((t - A[2]) / .6))
        if t >= A[3]:
            chip(im, dr, (830, 96, 1180, 184), "40 to 45 inches", "The practical ceiling", ease((t - A[3]) / .6))
        if t >= A[4]:
            text_a(im, (150, 610), "Thick glass against the atmosphere — brutally heavy", f_sm, GOLD, ease((t - A[4]) / .6))
        if t >= A[5]:
            chip(im, dr, (120, 120, 470, 208), "Flat panels won", "Thinner, lighter, bigger, cheaper", ease((t - A[5]) / .6), title_col=CYAN)
        return im
    # impulse vs sample-and-hold
    y = 300
    dr.line([140, y, 1140, y], fill=MUT, width=2)
    ph = (t * 1.2) % 1.0
    x = 140 + ph * 1000
    dr.ellipse([x - 8, y - 60, x + 8, y - 20], fill=GOLD)  # moving object
    text_a(im, (140, y - 120), "CRT — a sliver of light, then fade: the eye tracks cleanly", f_lab, GOLD, ease((t - A[7]) / .6))
    y2 = 520
    dr.line([140, y2, 1140, y2], fill=MUT, width=2)
    dr.rectangle([x - 90, y2 - 60, x + 8, y2 - 20], fill=mix(BG, CYAN, .45))
    dr.ellipse([x - 8, y2 - 60, x + 8, y2 - 20], fill=CYAN)
    text_a(im, (140, y2 + 40), "Sample-and-hold — the held frame smears across the moving eye", f_lab, CYAN, ease((t - A[8]) / .6))
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / .6)); band_fit(im, 610, "No native resolution — the beam paints whatever timing it is fed", ease((t - A[9]) / .6))
    return im

if __name__ == "__main__":
    render(1, beat1); render(2, beat2); render(3, beat3); render(4, beat4)
    print("CLIPS DONE")
