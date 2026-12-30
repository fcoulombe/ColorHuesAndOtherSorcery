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
# BEAT 1 — A Codec Bought and Opened
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    if t < A[3]:
        pr = _plate("plate-opening.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        if t < A[1]:
            text_a(im, (110, 84), "Not every codec comes from a standards committee",
                   F(FB, 29), FG, hdr_gate(t))
        else:
            text_a(im, (110, 84), "The VP family came from a company: On2 Technologies",
                   F(FB, 29), FG, ease((t - A[1]) / 0.6))
        return im
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    text_a(im, (110, 84), "2010: bought — and then opened", f_big, FG,
           ease((t - A[3]) / 0.6))
    steps = [(A[3], "Google buys On2", "A proprietary codec changes hands", GOLD),
             (A[4], "VP8 released as open source", "Source under a BSD-style licence", CYAN),
             (A[4], "The WebM project", "Specification published — patents granted royalty free", GREEN)]
    for i, (at, name, sub, col) in enumerate(steps):
        if t >= at:
            x = 40 + i * 410
            _chip(im, dr, (x, 250, x + 380, 350), name, sub,
                  ease((t - at) / 0.6), title_col=col)
    if t >= A[5]:
        text_a(im, (W / 2, 440), "WebM: VP8 video + Vorbis audio, in a Matroska-based container",
               f_lab, FG, ease((t - A[5]) / 0.6), anchor="mm")
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "A commercial codec, turned into public infrastructure",
                  ease((t - A[6]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — Royalty Free, on Stated Terms
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    if t < A[2]:
        pr = _plate("plate-stream.mp4", tail_from=0.0)
        im.paste(pr.frame(_pingpong(t, 0.45)).convert("RGBA"), (0, 0))
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "VP9 — the successor, released in 2013", F(FB, 30),
               FG, hdr_gate(t))
        if t >= A[1]:
            _paste_band(im, ease((t - A[1]) / 0.6))
            _band_fit(im, 610, "Where H.265 is a standard you license, VP9 is offered on stated terms",
                      ease((t - A[1]) / 0.6))
        return im
    text_a(im, (110, 84), "The WebM patent grant — in Google's own words", f_big,
           FG, ease((t - A[2]) / 0.6))
    words = ["Perpetual", "Worldwide", "Non-exclusive", "No charge",
             "Royalty free", "Irrevocable"]
    for i, w in enumerate(words):
        at = A[2] + i * 0.55
        if t >= at:
            x = 110 + (i % 3) * 360
            y = 210 + (i // 3) * 110
            dr.rounded_rectangle([x, y, x + 320, y + 76], 12,
                                 fill=mix(BG, PANEL, ease((t - at) / 0.5)),
                                 outline=mix(BG, GOLD, ease((t - at) / 0.5)),
                                 width=2)
            text_a(im, (x + 160, y + 38), w, f_lab, FG,
                   ease((t - at) / 0.5), anchor="mm")
    if t >= A[3]:
        text_a(im, (W / 2, 500), "Later comparisons: roughly the same range as H.265",
               f_lab, FG, ease((t - A[3]) / 0.6), anchor="mm")
    if t >= A[5]:
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 610, "Modern efficiency, no royalty, source anyone could ship — and its proving ground was YouTube",
                  ease((t - A[5]) / 0.6))
    return im


# ==================================================================
# BEAT 3 — YouTube and the Browsers
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    text_a(im, (110, 84), "The numbers Google reported tell the scale", f_big,
           FG, hdr_gate(t))
    if t >= A[1]:
        a = ease((t - A[1]) / 0.7)
        text_a(im, (640, 250), "25 billion hours", F(FB, 54), GOLD, a,
               anchor="mm")
        text_a(im, (640, 300), "of VP9 video watched in a single year, by 2015 — Google's own figures",
               f_lab, FG, a, anchor="mm")
        text_a(im, (640, 348), "Bit rates reduced by as much as half, on Google's own service",
               f_sm, MUT, a, anchor="mm")
    if t >= A[2]:
        _chip(im, dr, (140, 420, 560, 508), "HTML5", "YouTube's default player, from 2015",
              ease((t - A[2]) / 0.6))
    if t >= A[4]:
        _chip(im, dr, (720, 420, 1140, 508), "Chrome and Firefox shipped it",
              "No pool to negotiate with first", ease((t - A[4]) / 0.6),
              title_col=CYAN)
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "The codec that could be shipped freely was the codec that shipped",
                  ease((t - A[6]) / 0.6))
    return im


# ==================================================================
# BEAT 4 — WebP, the Stills Branch
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 25); f_sm = F(FR, 20)
    text_a(im, (110, 84), "The stills branch: one VP8 frame, in a container",
           f_big, FG, hdr_gate(t))
    # a single key frame wrapped in a container outline
    dr.rounded_rectangle([240, 180, 1040, 440], 14, fill=PANEL, outline=EDGE,
                         width=2)
    text_a(im, (640, 214), "WebP — a still image format for the web", f_lab,
           FG, ease(t / 0.6), anchor="mm")
    dr.rounded_rectangle([440, 250, 840, 380], 8, fill=(52, 62, 84),
                         outline=GOLD, width=3)
    dr.rectangle([470, 276, 810, 318], fill=(70, 90, 120))
    dr.rectangle([470, 328, 640, 356], fill=(96, 96, 100))
    text_a(im, (640, 412), "A photograph compressed the way a video key frame is compressed",
           f_sm, MUT, ease((t - A[1]) / 0.6), anchor="mm")
    if t >= A[3]:
        a = ease((t - A[3]) / 0.6)
        text_a(im, (640, 500), "About a million web images re-encoded: 39% smaller on average",
               f_lab, GOLD, a, anchor="mm")
        text_a(im, (640, 534), "Google's own test", f_sm, MUT, a, anchor="mm")
    if t >= A[4]:
        text_a(im, (W / 2, 568), "Later: lossless coding, transparency, animation — the lossy heart stayed VP8",
               f_sm, FG, ease((t - A[4]) / 0.6), anchor="mm")
    if t >= A[7]:
        _paste_band(im, ease((t - A[7]) / 0.6))
        _band_fit(im, 610, "The open line did not stop at VP9", ease((t - A[7]) / 0.6),
                  size=28)
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
