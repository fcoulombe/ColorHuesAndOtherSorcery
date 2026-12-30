"""Animated clips for this episode (1280x720).

Created Dec 20, 2026, from the owner-approved script draft of the
same day (Ep36 of the 101-episode order). Four beats rendered at
FULL segment length (no looping in the build), 30 fps true unique
frames, timed from the ASR sentence anchors in timings.json.
Cinematic plates carry the scene beats per the owner's Dec 14,
2026 cinematic-first ruling; programmatic overlays carry the
information; the law diagram, the diffuse wander, the Fresnel
curve and the metal/non-metal split are genuinely diagrammatic
and stay drawn:

  Beat 1 — the mirror-lake plate under the opening, then the
  drawn law-of-reflection diagram (incident ray, normal,
  reflected ray, 30 degrees both sides), back to the lake for
  the specular chip on its spoken word.
  Beat 2 — drawn: a ray slips under a matte surface, rattles
  among the grains and escapes at a chance angle; then the
  absorption picture — full spectrum in, the red share out of
  a red book — with the Lambertian chip on its spoken word.
  Beat 3 — the lake, then the drawn Fresnel curve (the true
  unpolarized curve for n = 1.5, computed in code) with the
  head-on formula band and the glass / water chips (about
  4% / about 2% — the draft's hedges kept), the grazing 100%,
  and the wet-road plate for the closing examples.
  Beat 4 — drawn split panels: the non-metal's white highlight
  over its colored diffuse bounce, against the metal's uneven
  spectrum bars (qualitative — no F0 figures, per the draft).

PIL + numpy + stdlib only (the Mac build must run this). Plates
are read through the PlateReader below and ping-ponged so there
is no loop join.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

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
TAIL_PAD = {1: 0.30, 2: 0.19, 3: 0.34}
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
    elif anchor == "rm":
        x, y = x - w + 2, y - h / 2 + 2
    elif anchor == "lm":
        x, y = x + 2, y - h / 2 + 2
    im.alpha_composite(tmp, (int(x) - 2, int(y) - 2))

def _band_fit(im, y, s, alpha, size=26, max_w=1170):
    """One centered band line, font shrunk until it fits the frame."""
    sz = size
    while sz > 17 and tw(F(FB, sz), s) > max_w:
        sz -= 1
    text_a(im, (W / 2, y), s, F(FB, sz), FG, alpha, anchor="mm")


def tw(font, text):
    return _scratch.textlength(text, font=font)

# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate().
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

def disp_col(light, scale=8.0):
    return tuple(int(255 * clamp(c / scale)) for c in light)


# ------------------------------------------------------------------
# Generated cinematic plates (Dec 14, 2026 rework, following the
# Ep20 pattern): generated clips in clips/ carry the beats' scene
# phases, read through a PlateReader (ffmpeg rawvideo pipe — PIL +
# numpy + stdlib only, so the Mac build runs this unchanged).
# Programmatic overlays carry the information on top.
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
    above y=515, ramping to alpha 120 by y=575, holding to y=640,
    feathering out by y=675. Keeps lower-frame overlay text legible
    over bright plate footage."""
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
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


BAND = _bottom_band()


def _wrong_frame(img):
    """A full plate frame read wrong — the wrong_arr treatment (red
    off, brightness off, saturated color muted) applied to footage:
    the same numbers, misunderstood."""
    a = np.asarray(img.convert("RGB")).astype(np.float32) / 255.0
    lum = (a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32))[..., None]
    a = lum + (a - lum) * 0.55
    a[..., 0] *= 0.72
    a = a * 0.92 + 0.10
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), "RGB")


def _top_band():
    """Soft black gradient band across the TOP of the frame (mirror
    of BAND): alpha 110 at the top edge, feathering out by y=200.
    The probe plate's orbit swings bright sky and sun flare through
    the title zone; the band keeps the title legible throughout."""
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


def _paste_top_band(im, a):
    if a <= 0:
        return
    band = TOPBAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))


def _paste_band(im, a):
    """Composite the shared BAND onto im at global alpha a."""
    if a <= 0:
        return
    band = BAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))

# ==================================================================

_TJ = None


def word_start(idx, s, w):
    """Fitted onset of DISPLAY word w of sentence s (0-based) of beat
    idx (1-based), from timings.json word_starts — used to land the
    format-name chips (RGBA16F / OpenEXR / scRGB / ACES) on the
    spoken word, per the series chip rule."""
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]


def _pingpong(t, rate):
    u = (t * rate) % 20.0
    return u if u <= 10.0 else 20.0 - u


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    # shrink-to-fit: title/sub never wider than the box
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(FB, 30, title, max_w), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")




def word_start_text(idx, s, word, occ=0):
    """Fitted onset of the `occ`-th occurrence of `word` in sentence
    s (0-based) of beat idx, found by scanning panels.DISPLAY words
    (case-insensitive, punctuation-stripped) and indexing into
    timings.json word_starts."""
    import re as _re
    import panels as _panels
    sent = _panels.split_sentences(_panels.DISPLAY[idx - 1])[s]
    words = sent.split()
    hits = [i for i, w in enumerate(words)
            if _re.sub(r"[^A-Za-z0-9'.-]", "", w).lower() == word.lower()]
    return word_start(idx, s, hits[occ])

# ==================================================================
# BEAT 1 — Not Just Moving Stills
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    if t < A[5]:
        pr = _plate("plate-stream.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        if t < A[2]:
            text_a(im, (110, 84), "The obvious way: a still codec, thirty times a second",
                   F(FB, 30), FG, hdr_gate(t))
        else:
            text_a(im, (110, 84), "It works — and it is wasteful", F(FB, 30), FG,
                   ease((t - A[2]) / 0.6) * hdr_gate(t, 0.6))
        if t >= A[3]:
            _paste_band(im, ease((t - A[3]) / 0.6))
            _band_fit(im, 610, "Almost nothing in the picture has changed",
                      ease((t - A[3]) / 0.6))
        return im
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    text_a(im, (110, 84), "Frame after frame, the same pixels arrive", f_big, FG,
           ease((t - A[5]) / 0.6))
    # six frame thumbnails in a strip; the first is full, the rest are
    # re-described in full (the waste) until the switch at A[10]
    for i in range(6):
        x = 110 + i * 178
        a = ease((t - A[5] - i * 0.12) / 0.5)
        if a <= 0:
            continue
        col = mix(BG, PANEL, a)
        dr.rounded_rectangle([x, 250, x + 150, 350], 8, fill=col,
                             outline=mix(BG, EDGE, a), width=2)
        dr.rectangle([x + 18, 272, x + 132, 306], fill=mix(BG, (70, 90, 120), a))
        dr.rectangle([x + 18, 314, x + 84, 330], fill=mix(BG, (96, 96, 100), a))
        if t < A[10]:
            text_a(im, (x + 75, 378), "Full picture", f_sm, MUT, a, anchor="mm")
        else:
            if i == 0:
                text_a(im, (x + 75, 378), "Full picture", f_sm, MUT, a, anchor="mm")
            else:
                text_a(im, (x + 75, 378), "Change only", f_sm, GOLD, a, anchor="mm")
    if A[7] <= t < A[10]:
        text_a(im, (W / 2, 500), "The redundancy in video lives between pictures — in time",
               f_lab, FG, ease((t - A[7]) / 0.6), anchor="mm")
    if t >= A[10]:
        _paste_band(im, ease((t - A[10]) / 0.6))
        _band_fit(im, 610, "Send the change, not the picture", ease((t - A[10]) / 0.6),
                  size=30)
    return im


# ==================================================================
# BEAT 2 — Three Kinds of Frame
# ==================================================================
def _frame_card(dr, im, x, letter, name, sub, bar_frac, col, a):
    dr.rounded_rectangle([x, 190, x + 320, 470], 12, fill=mix(BG, PANEL, a),
                         outline=mix(BG, EDGE, a), width=2)
    text_a(im, (x + 160, 238), letter, F(FB, 54), col, a, anchor="mm")
    text_a(im, (x + 160, 292), name, _fit_font(FB, 25, name, 296), FG, a, anchor="mm")
    text_a(im, (x + 160, 330), sub, _fit_font(FR, 19, sub, 296), MUT, a, anchor="mm")
    dr.rectangle([x + 40, 392, x + 40 + 240 * bar_frac, 414],
                 fill=mix(BG, col, a))
    dr.rectangle([x + 40, 392, x + 280, 414], outline=mix(BG, EDGE, a), width=1)


def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25)
    text_a(im, (110, 84), "Three kinds of frame", f_big, FG, hdr_gate(t))
    _frame_card(dr, im, 90, "I", "I frame", "Intra — a complete picture",
                1.0, GOLD, ease(t / 0.6))
    if t >= A[3]:
        _frame_card(dr, im, 480, "P", "P frame", "Predicted — looks backward",
                    0.55, CYAN, ease((t - A[3]) / 0.6))
        arrow(dr, (470, 330), (420, 330), fill=CYAN, width=4, head=13)
    if t >= A[5]:
        _frame_card(dr, im, 870, "B", "B frame", "Bidirectional — both ways",
                    0.30, GREEN, ease((t - A[5]) / 0.6))
        arrow(dr, (860, 308), (810, 308), fill=GREEN, width=4, head=13)
        arrow(dr, (1196, 352), (1246, 352), fill=GREEN, width=4, head=13)
    if t >= A[3]:
        text_a(im, (250, 520), "The largest kind", f_lab, GOLD,
               ease((t - A[3]) / 0.6), anchor="mm")
    if t >= A[6]:
        text_a(im, (1030, 520), "Usually the smallest", f_lab, GREEN,
               ease((t - A[6]) / 0.6), anchor="mm")
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "References, unlike pictures, are free to reuse",
                  ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — Guess the Motion, Send the Difference
# ==================================================================
def _grid(dr, x0, y0, cell, n, hi=None, col=GOLD, a=1.0):
    for i in range(n):
        for j in range(n):
            x, y = x0 + i * cell, y0 + j * cell
            fill = mix(BG, (52, 62, 84), a)
            if hi and (i, j) in hi:
                fill = mix(BG, col, a * 0.55)
            dr.rectangle([x, y, x + cell - 3, y + cell - 3], fill=fill,
                         outline=mix(BG, EDGE, a), width=1)


def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    text_a(im, (110, 84), "Block by block: search, match, move", f_big, FG,
           hdr_gate(t))
    hi = {(2, 1), (3, 1), (2, 2), (3, 2)}
    _grid(dr, 130, 200, 62, 5, hi=hi, col=GOLD, a=ease(t / 0.6))
    text_a(im, (285, 540), "Reference frame", f_lab, FG, ease(t / 0.6),
           anchor="mm")
    _grid(dr, 830, 200, 62, 5, hi={(1, 1), (2, 1), (1, 2), (2, 2)},
          col=CYAN, a=ease((t - A[1]) / 0.6) if t >= A[1] else 0.0)
    if t >= A[1]:
        text_a(im, (985, 540), "Current frame", f_lab, FG,
               ease((t - A[1]) / 0.6), anchor="mm")
    if t >= A[2]:
        arrow(dr, (560, 320), (800, 320), fill=GOLD, width=5, head=16)
        text_a(im, (680, 296), "Motion vector", f_lab, GOLD,
               ease((t - A[2]) / 0.6), anchor="mm")
    w_me = word_start_text(3, 3, "motion")
    if t >= w_me:
        _chip(im, dr, (455, 186, 825, 274), "Motion estimation",
              "The search for the best match", ease((t - w_me) / 0.6))
    w_mc = word_start_text(3, 5, "motion")
    if t >= w_mc:
        _chip(im, dr, (455, 364, 825, 452), "Motion compensation",
              "Building the frame from shifted patches",
              ease((t - w_mc) / 0.6))
    if A[6] <= t < A[10]:
        # residual panel: sparse when the guess was good, busy when not;
        # end-gated at A[10] so the closing band line owns y 585-640 alone (M5)
        busy = t >= A[8]
        dr.rounded_rectangle([330, 560, 950, 660], 10, fill=PANEL,
                             outline=EDGE, width=2)
        text_a(im, (370, 592), "Residual", f_lab, FG, ease((t - A[6]) / 0.6))
        if not busy:
            for i, (dx, dy) in enumerate([(450, 30), (560, 58), (700, 26),
                                          (820, 62), (640, 44)]):
                dr.ellipse([330 + dx - 4, 560 + dy - 4, 330 + dx + 4,
                            560 + dy + 4], fill=(150, 150, 150))
            text_a(im, (370, 632), "A good guess: nearly empty", f_sm, MUT,
                   ease((t - A[7]) / 0.6) if t >= A[7] else 0.0)
        else:
            import random
            rng = random.Random(7)
            for _ in range(240):
                dx, dy = rng.randint(420, 600), rng.randint(14, 84)
                c = [(255, 92, 80), (255, 214, 90), (110, 220, 130),
                     (90, 200, 255)][rng.randint(0, 3)]
                dr.ellipse([330 + dx - 3, 560 + dy - 3, 330 + dx + 3,
                            560 + dy + 3], fill=c)
            text_a(im, (370, 632), "A defied guess: the residual grows", f_sm,
                   MUT, ease((t - A[8]) / 0.6))
    if t >= A[10]:
        _paste_band(im, ease((t - A[10]) / 0.6))
        _band_fit(im, 610, "Motion is the guess — the residual is the correction",
                  ease((t - A[10]) / 0.6))
    return im


# ==================================================================
# BEAT 4 — Groups of Pictures and the Price of Prediction
# ==================================================================
_GOP = [("I", GOLD), ("B", GREEN), ("B", GREEN), ("P", CYAN),
        ("B", GREEN), ("B", GREEN), ("P", CYAN), ("I", GOLD)]


def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    text_a(im, (110, 84), "A group of pictures — one I frame starts each run",
           f_big, FG, hdr_gate(t))
    y = 240
    for i, (letter, col) in enumerate(_GOP):
        x = 105 + i * 138
        a = ease((t - i * 0.1) / 0.5)
        bad = t >= A[6] and i in (3, 4, 5, 6)
        fill = (148, 42, 38) if bad else PANEL
        dr.rounded_rectangle([x, y, x + 112, y + 92], 10,
                             fill=mix(BG, fill, a), outline=mix(BG, EDGE, a),
                             width=2)
        text_a(im, (x + 56, y + 46), letter, F(FB, 36),
               (255, 120, 110) if bad else col, a, anchor="mm")
        if t >= A[4] and t < A[6]:
            order = {0: 1, 1: 3, 2: 4, 3: 2, 4: 6, 5: 7, 6: 5, 7: 8}[i]
            text_a(im, (x + 56, y + 128), f"decoded {order}", f_sm, MUT, a,
                   anchor="mm")
    dr.line([105, y - 26, 105 + 8 * 138 - 26, y - 26], fill=MUT, width=2)
    text_a(im, (640, y - 52), "Group of pictures (GOP)", f_lab, FG,
           ease(t / 0.6), anchor="mm")
    if A[2] <= t < A[4]:
        text_a(im, (W / 2, 470), "Press seek — playback lands on an I frame",
               f_lab, FG, ease((t - A[2]) / 0.6), anchor="mm")
    if A[4] <= t < A[6]:
        text_a(im, (W / 2, 470),
               "Decoding order is not display order — the player reorders",
               f_lab, FG, ease((t - A[4]) / 0.6), anchor="mm")
    if t >= A[6]:
        text_a(im, (W / 2, 470),
               "Damage travels: every frame predicted from a lost frame inherits the error",
               f_lab, (255, 120, 110), ease((t - A[6]) / 0.6), anchor="mm")
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "Longer groups compress better — shorter groups seek faster, recover sooner",
                  ease((t - A[7]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
