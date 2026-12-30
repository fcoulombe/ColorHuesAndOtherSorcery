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
    """Shrink-to-fit (Dec 27 pattern M6): step the font down until the
    text fits max_w."""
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


# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone: gate it with
# hdr_gate() (Dec 27 pattern M1).
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def end_gate(t, t_end, fade=0.6):
    """1 until `fade` seconds before t_end, then an eased fade-out to
    0 at t_end (Dec 27 patterns M2/M5: one owner per baseline — an
    element leaves before its successor arrives)."""
    return 1.0 - ease((t - (t_end - fade)) / fade)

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

# ================= LCD and Mini LED (Ep25) =================
def _stack(dr, im, t, twist):
    # light path stack, left to right
    layers = [("Backlight", (250, 240, 200)), ("Polarizer", MUT), ("Liquid crystal", CYAN), ("Color filters", None), ("Polarizer", MUT)]
    x = 120
    for name, col in layers:
        if col is None:
            for i, c in enumerate((RED, GREEN, BLUE)):
                dr.rectangle([x, 260 + i * 60, x + 90, 300 + i * 60], fill=mix(BG, c, .8), outline=EDGE)
        else:
            dr.rectangle([x, 240, x + 90, 460], fill=mix(BG, col, .35), outline=EDGE, width=2)
        text_a(im, (x + 45, 500), name, F(FR, 18), MUT, 1.0, anchor="mm")
        x += 130
        if x < 1000: arrow(dr, (x - 34, 350), (x - 6, 350), fill=GOLD, width=3)
    # twist molecules in LC layer
    for i in range(6):
        cx, cy = 445, 265 + i * 32
        ang = twist * 1.4 + i * 0.5
        dx, dy = 26 * math.cos(ang), 26 * math.sin(ang)
        dr.line([cx - dx, cy - dy, cx + dx, cy + dy], fill=WHITE, width=4)

def beat1(t):
    # TRIM Dec 29, 2026: sentences 13 -> 11 (old S2 roadmap and old S4
    # restatement deleted; S8/S13 compressed). Anchor remap: plate and
    # warning chip old A[2] -> A[1]; RGB label old A[9] -> A[7];
    # leak + closing band old A[11] -> A[9].
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    if t < A[1] and plate_bg(im, "plate-lcd.mp4", t, "An LCD, taken apart one ray at a time"):
        return im
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Follow one ray from the back", F(FB, 32), FG, ease(t / .8))
    if t >= A[1] and t < A[2]:
        chip(im, dr, (800, 96, 1180, 184), "Mini LED is a backlight", "Not a panel — the panel is still an LCD", ease((t - A[1]) / .6))
    twist = 0.5 + 0.5 * math.sin(t * 0.7)
    if t >= A[9]: twist = 0.06  # shutter (nearly) closed: leak drawn below
    _stack(dr, im, t, twist)
    if t >= A[7]:
        for i, c in enumerate((RED, GREEN, BLUE)):
            text_a(im, (795, 285 + i * 60), "RGB subpixels", F(FR, 18), c, ease((t - A[7]) / .6)) if i == 0 else None
    if t >= A[9]:
        for k in range(14):  # leaked light rays past the closed shutter
            y = 250 + k * 15
            dr.line([880, y, 1010, y], fill=mix(BG, (250, 240, 200), .35), width=2)
        _paste_band(im, ease((t - A[9]) / .6)); band_fit(im, 610, "The shutter never fully closes — black is really a dark gray", ease((t - A[9]) / .6))
    return im

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Two ways to arrange the crystals", F(FB, 32), FG, hdr_gate(t))
    # IPS left, VA right
    for side, (x0, label, col) in enumerate(((90, "IPS — crystals lie flat, rotate in plane", CYAN), (670, "VA — crystals stand upright", GOLD))):
        panel_box(dr, [x0, 170, x0 + 520, 470])
        text_a(im, (x0 + 260, 200), label, F(FB, 21), col, 1.0, anchor="mm")
        for i in range(7):
            cx, cy = x0 + 90 + i * 55, 330
            if side == 0:
                ang = 0.5 * math.sin(t * 0.8 + i)
                dr.line([cx - 22 * math.cos(ang), cy - 22 * math.sin(ang), cx + 22 * math.cos(ang), cy + 22 * math.sin(ang)], fill=WHITE, width=4)
            else:
                dr.line([cx, cy - 26, cx, cy + 26], fill=WHITE, width=4)
    if t >= A[3]:
        chip(im, dr, (90, 500, 470, 588), "IPS: about 1000:1", "Wide angles — blacks stay gray", ease((t - A[3]) / .6))
    if t >= A[5]:
        chip(im, dr, (670, 500, 1050, 588), "VA: 3000:1 and past it", "Deep blacks — washes out off center", ease((t - A[5]) / .6), title_col=CYAN)
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / .6)); band_fit(im, 640, "Edge-lit: lights around the rim. Full-array: a grid behind the panel", ease((t - A[7]) / .6))
    return im

def beat3(t):
    # TRIM Dec 29, 2026: sentences 14 -> 13 (old S10 signpost deleted).
    # Anchor remap: iPad line old A[10] -> A[9]; closing band old
    # A[12] -> A[11]. COLLISION FIX (screens prep §3, Dec 27 patterns):
    # the two chips sat at y 96..184 ON the headline line (M3) — they
    # move to the bottom row (y 556..644, flanking the centred
    # "Local dimming zones" label, >=30 px clear each side) and are
    # end-gated out before the iPad line takes the y=610 baseline
    # (M2/M5: one owner per baseline); the iPad line itself becomes a
    # band line at y=610 for A[9]..A[11], end-gated where the closing
    # band line succeeds it (M2).
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Thousands of small lights — and the arithmetic", F(FB, 32), FG, hdr_gate(t))
    # zone grid that subdivides over time
    stage = 0 if t < A[1] else (1 if t < A[5] else 2)
    n = (4, 10, 20)[stage]
    gx, gy, gw, gh = 190, 170, 900, 380
    bright = (int(t * 2) % n, int(t * 1.3) % n)
    for i in range(n):
        for j in range(n):
            x, y = gx + i * gw / n, gy + j * gh / n
            on = (i, j) == bright
            dr.rectangle([x + 1, y + 1, x + gw / n - 1, y + gh / n - 1], fill=mix(BG, (250, 240, 200), .85 if on else .12), outline=EDGE)
    text_a(im, (640, 580), "Local dimming zones", F(FR, 20), MUT, 1.0, anchor="mm")
    if t >= A[4]:
        chip(im, dr, (120, 556, 490, 644), "4K: about 8.3 million pixels", "Zones serve thousands of pixels each", ease((t - A[4]) / .6) * end_gate(t, A[9]))
    if t >= A[7]:
        chip(im, dr, (790, 556, 1160, 644), "A zone is not a pixel", "One brightness decision per patch", ease((t - A[7]) / .6) * end_gate(t, A[9]), title_col=CYAN)
    if A[9] <= t < A[11]:
        _paste_band(im, ease((t - A[9]) / .6)); text_a(im, (640, 610), "iPad Pro: over 10,000 Mini LEDs in 2,596 zones", F(FB, 24), GOLD, ease((t - A[9]) / .6), anchor="mm")
    if t >= A[11]:
        _paste_band(im, ease((t - A[11]) / .6)); band_fit(im, 610, "The zones got smaller. They never became pixels", ease((t - A[11]) / .6))
    return im

def beat4(t):
    # COLLISION FIX (screens prep §3, Dec 27 patterns M2/M5): the two
    # dimming chips at y 570..658 share the y=610 baseline with the
    # closing band line from A[8] — the line struck through both
    # chips. The chips are end-gated out (fade completes at A[8]) so
    # the band line owns the baseline alone. Sentence count unchanged
    # by the Dec 29 trim (compressions only): anchors unchanged.
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Blooming — the blunt instrument shows", F(FB, 32), FG, hdr_gate(t))
    # dark scene, one zone lights whole around a moon
    panel_box(dr, [190, 150, 1090, 550], fill=(8, 8, 12))
    zx, zy, zw = 520, 230, 300
    glow = 0.55 + 0.2 * math.sin(t * 1.1)
    dr.rectangle([zx, zy, zx + zw, zy + 220], fill=mix((8, 8, 12), (120, 115, 95), glow * (0.5 if t >= A[5] else 1.0)))
    dr.ellipse([640, 290, 700, 350], fill=(245, 245, 235))
    text_a(im, (640, 480), "One zone, lit whole, around a small bright moon", F(FR, 20), MUT, 1.0, anchor="mm")
    if t >= A[3]:
        chip(im, dr, (120, 570, 520, 658), "Bold dimming", "Shadow detail survives — halos grow", ease((t - A[3]) / .6) * end_gate(t, A[8]))
    if t >= A[5]:
        chip(im, dr, (760, 570, 1160, 658), "Cautious dimming", "Halos shrink — bright things dull", ease((t - A[5]) / .6) * end_gate(t, A[8]), title_col=CYAN)
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / .6)); band_fit(im, 610, "Judged honestly, Mini LED is still the best an LCD has ever been", ease((t - A[8]) / .6))
    if t >= A[9]:
        text_a(im, (640, 130), "Next — the same panel learns a new trick with color: QLED", F(FB, 24), GOLD, ease((t - A[9]) / .6), anchor="mm")
    return im

if __name__ == "__main__":
    render(1, beat1); render(2, beat2); render(3, beat3); render(4, beat4)
    print("CLIPS DONE")
