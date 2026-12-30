"""Animated clips for Episode 17 — What is HLOG? (1280x720).

Four beats, one animated composite each, rendered at FULL segment
length (no looping in the build), 30 fps true unique frames, timed
from the ASR sentence anchors in timings.json:

  Beat 1 — a broadcast tower at the centre sends one signal outward
  to a fan of screens (HDR television, SDR set, stadium screen,
  phone); the same waveform arrives at all of them unchanged, and
  the broadcast constraints stamp on as they are named ("one
  signal", "live", "No grading pass", "SDR sets still watching").
  A greyed PQ ruler inset at the side is marked "mastered content —
  the other problem". On-screen: Hybrid Log-Gamma (HLG); BBC + NHK;
  ITU-R BT.2100.
  Beat 2 — the HLG curve draws itself on signal axes in two strokes:
  the gamma (square-root) segment rising through the lower half, a
  knee marker lighting at half signal, then the logarithmic segment
  continuing above it, flattening as it climbs so equal signal steps
  keep doubling the light. Below, an SDR display reads only the
  lower curve and shows a normal picture; a highlight that would
  clip under pure gamma rolls off along the log segment. The
  piecewise definition sits as on-screen text at the side.
  Beat 3 — one HLG signal feeds two displays (500-nit and 2,000-nit
  panels); the signal bar stretches to a different height inside
  each while the picture reads as the same scene. An OOTF block
  inside each display lights up, its system-gamma dial higher on
  the brighter panel. A metadata envelope fills up on a ghosted PQ
  path while the HLG path's slot stays empty, stamped
  "No metadata".
  Beat 4 — a split screen: the PQ pipeline (grading suite, absolute
  ruler, metadata envelope, one display tone mapping down) against
  the HLG pipeline (live camera, one tower feed, the same scene
  landing in HDR on one screen and as an ordinary picture on an SDR
  screen). The two curves sit under their pipelines.

Cinematic redo (Dec 28, 2026, owner order — HDR section redo):
every beat is re-based on a cinematic photographic plate with the
phenomenon composited into the scene; diagrams survive only as
in-scene panels over the plates, never as a flat page. Beat 1 rides
plate-stadium (one signal from the floodlights fanning to
composited screens at the frame edges; constraint stamps; greyed
PQ ruler inset). Beat 2 rides plate-tvroom (the hybrid curve draws
in two strokes on an in-scene panel; from the SDR sentence the
plate's own TV shows the SDR reading of the stadium plate, its
pixels re-graded, and the log roll-off demo runs on the panel).
Beat 3 rides plate-tvroom with two composited display panels
(500-nit / 2,000-nit classes) showing the same stadium scene
re-graded to different heights, OOTF dials inside each display and
the "No metadata" stamp. Beat 4 is a split screen: plate-suite
(PQ side) against plate-stadium (HLG side). Range/grade demos are
honest re-grades of the plates' own pixels. All on-screen text
wording/capitalization is identical to the previous build — only
the visual register changed. Text discipline per
doc-review/text-fix-patterns-2026-12-27.md: M1 hdr_gate() on all
beat-start top-zone text, M2 end-gated band lines, M3 chip/headline
clearance, M5 bottom zone y 585-640 single owner, M6 shrink-to-fit
chips. Narration, audio, subtitles, timings and cards untouched.

PIL + numpy + stdlib only (the Mac build must run this). Plates are
read through the PlateReader below and ping-ponged so there is no
loop join.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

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
TAIL_PAD = {1: 0.23, 2: 0.49, 3: 0.32}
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
    """Sentence start times (fitted) for beat idx, from timings.json."""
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

def waveform(dr, x, y, w, amp=10, col=CYAN, width=3, phase=0.0):
    pts = []
    for i in range(41):
        u = i / 40
        pts.append((x + w * u, y - amp * math.sin(u * 9.0 + phase) *
                    (0.4 + 0.6 * math.sin(u * math.pi))))
    dr.line(pts, fill=col, width=width)

def stamp(im, dr, xy, text, font, alpha, col=None):
    col = col or FG
    wtxt = tw(font, text)
    x, y = xy
    dr.rounded_rectangle([x - 12, y - 8, x + wtxt + 12, y + 34], 8,
                         fill=BG, outline=mix(BG, col, alpha), width=2)
    text_a(im, (x, y), text, font, col, alpha)

# ------------------------------------------------------------------
# Text-fix patterns (doc-review/text-fix-patterns-2026-12-27.md)
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """M1: 0 until the build's header pill has fully faded out
    (2.9 s), then an eased fade-in. Multiply into the alpha of every
    beat-start headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """M6 shrink-to-fit: step the font down until the text fits."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    max_w = (box[2] - box[0]) - 24  # M6: never wider than the box
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(FB, 30, title, max_w), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")


# ------------------------------------------------------------------
# Generated cinematic plates, read through a PlateReader (ffmpeg
# rawvideo pipe — PIL + numpy + stdlib only, so the Mac build runs
# this unchanged) and ping-ponged so there is no loop join. Idiom
# copied from episodes/hdr-color-data/make_clips.py.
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


def _pingpong(t, rate):
    u = (t * rate) % 20.0
    return u if u <= 10.0 else 20.0 - u


def _plate_im(name, t, rate=0.5, darken=1.0):
    """Full-frame plate image at ping-ponged time t, optionally
    darkened (an honest re-grade of the plate's own pixels)."""
    src = _plate(name, tail_from=0.0).frame(_pingpong(t, rate))
    if darken >= 0.999:
        return src.convert("RGBA")
    arr = np.asarray(src.convert("RGB")).astype(np.float32) * darken
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8),
                           "RGB").convert("RGBA")


def _grade(img, bright=1.0, gamma=1.0, clip_hi=None):
    """Re-grade a plate crop's own pixels: brightness scale, gamma
    bend, optional hard highlight clip (the SDR reading)."""
    a = np.asarray(img.convert("RGB")).astype(np.float32) / 255.0
    if gamma != 1.0:
        a = np.power(np.clip(a, 0.0, 1.0), gamma)
    a = a * bright
    if clip_hi is not None:
        a = np.minimum(a, clip_hi)
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), "RGB")


def _crop_to(src, bw, bh):
    """Centre-crop src to the box's aspect, then resize to the box."""
    sw, sh = src.size
    ta = bw / bh
    if sw / sh > ta:
        nw = int(sh * ta)
        x0 = (sw - nw) // 2
        src = src.crop((x0, 0, x0 + nw, sh))
    else:
        nh = int(sw / ta)
        y0 = (sh - nh) // 2
        src = src.crop((0, y0, sw, y0 + nh))
    return src.resize((bw, bh), Image.LANCZOS)


def _screen(im, box, plate_name, t, rate=0.5, bright=1.0, gamma=1.0,
            clip_hi=None, alpha=1.0):
    """Composite a re-graded crop of a plate into a screen box."""
    x0, y0, x1, y1 = box
    src = _plate(plate_name, tail_from=0.0).frame(_pingpong(t, rate))
    crop = _grade(_crop_to(src.convert("RGB"), x1 - x0, y1 - y0),
                  bright=bright, gamma=gamma, clip_hi=clip_hi)
    if alpha < 0.999:
        black = Image.new("RGB", crop.size, (0, 0, 0))
        crop = Image.blend(black, crop, alpha)
    im.paste(crop.convert("RGBA"), (x0, y0))


def _bottom_band():
    """Soft black gradient band across the lower frame (the
    hdr-color-data idiom): transparent above y=515, ramping to
    alpha 120 by y=575, holding to y=640, feathering out by y=675."""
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


def _paste_band(im, a):
    if a <= 0:
        return
    band = BAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))


def _top_band():
    """Soft black gradient band across the TOP of the frame: alpha
    110 at the top edge, feathering out by y=200. Keeps headline
    text legible over bright plate footage."""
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


_BACKING_CACHE = {}


def _panel_backing(box, alpha=165):
    """Feathered dark backing for an in-scene panel (the suite_base
    idiom): a soft-edged dark field the size of the panel, so drawn
    diagrams stay fully readable while the plate reads around it."""
    if box not in _BACKING_CACHE:
        bw, bh = box[2] - box[0], box[3] - box[1]
        mask = Image.new("L", (bw, bh), 0)
        ImageDraw.Draw(mask).rectangle([0, 0, bw, bh], fill=alpha)
        _BACKING_CACHE[box] = mask.filter(ImageFilter.GaussianBlur(18))
    return _BACKING_CACHE[box]


def _paste_backing(im, box, alpha=165):
    img = Image.new("RGBA", (box[2] - box[0], box[3] - box[1]),
                    (8, 8, 12, 255))
    img.putalpha(_panel_backing(box, alpha))
    im.alpha_composite(img, (box[0], box[1]))


# ------------------------------------------------------------------
# The HLG curve (stylised from the BT.2100 piecewise definition):
# scene light L (relative, nominal peak = 1 at the knee) -> signal.
# Below the knee (signal <= 0.5): square root (gamma family).
# Above: natural logarithm — each doubling of light is the same
# signal step (0.5 * ln2 / ln12 of the code space per doubling here).
LMAX = 12.0
def hlg_signal(L):
    L = max(L, 0.0)
    if L <= 1.0:
        return 0.5 * math.sqrt(L)
    return 0.5 + 0.5 * math.log(L) / math.log(LMAX)

# ==================================================================
# BEAT 1 — The other transfer function (plate-stadium: one signal
# from the floodlights fanning to composited screens)
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = _plate_im("plate-stadium.mp4", t, rate=0.5, darken=0.94)
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 34); f_tick = F(FR, 19)
    _paste_top_band(im, 1.0)
    dr = ImageDraw.Draw(im)

    # --- names (sentence 3); the pre-name line is top-zone, so it is
    # gated behind the header pill (M1) ---
    if t >= A[2]:
        a = ease((t - A[2]) / 0.7)
        text_a(im, (W / 2, 66), "Hybrid Log-Gamma (HLG)", f_big, FG, a, anchor="mm")
        text_a(im, (W / 2, 108), "BBC + NHK  ·  ITU-R BT.2100", f_lab, CYAN, a, anchor="mm")
    else:
        text_a(im, (W / 2, 66), "The Other Transfer Function of BT.2100", f_lab, MUT,
               hdr_gate(t), anchor="mm")

    # --- the source: the stadium floodlights (plate, top centre) ---
    # a soft pulse rides the floodlight flare once the narration
    # sends the signal out; the label sits low over the band zone's
    # left, clear of the PQ inset (x >= 430) and the phone inset.
    sx, sy = 505, 60
    if t >= A[1]:
        du = ease_out((t - A[1]) / 1.2)
        for k in range(3):
            r = 16 + ((t * 40 + k * 26) % 78)
            al = (1.0 - (r - 16) / 78.0) * du
            dr.arc([sx - r, sy - r, sx + r, sy + r], -70, 70,
                   fill=mix(BG, CYAN, al * 0.45), width=2)
        _paste_band(im, du)
        text_a(im, (170, 640), "One Broadcast", f_sm, MUT, du, anchor="mm")

    # --- the fan of screens (sentence 5): composited insets at the
    # frame edges, each showing the SAME stadium plate, unchanged ---
    screens = [
        ("HDR television", (760, 150, 1210, 400), 0.0),
        ("Older SDR Set", (760, 430, 980, 560), 0.35),
        ("Stadium Screen", (1000, 430, 1210, 545), 0.7),
        ("phone", (1000, 565, 1090, 665), 1.05),
    ]
    if t >= A[4]:
        # feed lines first, so no line ever crosses a composited screen
        for lab, (x0, y0, x1, y1), delay in screens:
            st = A[4] + delay
            if t < st:
                continue
            a = ease((t - st) / 0.6)
            dr.line([sx + 30, 120, x0 - 6, (y0 + y1) / 2], fill=mix(BG, MUT, a * 0.7), width=2)
        for lab, (x0, y0, x1, y1), delay in screens:
            st = A[4] + delay
            if t < st:
                continue
            a = ease((t - st) / 0.6)
            _screen(im, (x0, y0, x1, y1), "plate-stadium.mp4", t,
                    bright=1.0, alpha=a)
            dr = ImageDraw.Draw(im)
            panel_box(dr, (x0, y0, x1, y1), fill=None,
                      edge=mix(BG, EDGE, a))
            # the SAME waveform arrives at every screen, unchanged
            waveform(dr, x0 + 22, (y0 + y1) / 2 - 8, (x1 - x0) - 44,
                     amp=min(12, (y1 - y0) / 10), col=mix(BG, CYAN, a), phase=t * 2.0)
            # label on a dark strip, clear of the screen's own picture
            lw_ = tw(f_tick, lab)
            dr.rounded_rectangle([(x0 + x1) / 2 - lw_ / 2 - 8, y1 + 1,
                                  (x0 + x1) / 2 + lw_ / 2 + 8, y1 + 27], 6,
                                 fill=(10, 10, 14, int(185 * a)))
            text_a(im, ((x0 + x1) / 2, y1 + 14), lab, f_tick, MUT, a, anchor="mm")
        text_a(im, (400, 168), "One signal — the same waveform at every screen",
               f_sm, FG, ease((t - A[4] - 0.8) / 0.7) if t > A[4] + 0.8 else 0.0,
               anchor="mm")

    # --- constraint stamps, as named (solid backing, as before) ---
    stamps = [(A[3], (70, 150), "live"),
              (A[4], (70, 205), "One Signal"),
              (A[5], (70, 260), "No grading pass"),
              (A[6], (70, 315), "No metadata worth trusting"),
              (A[7], (70, 370), "SDR sets still watching")]
    for st, xy, txt in stamps:
        if t >= st:
            stamp(im, dr, xy, txt, f_sm, ease((t - st) / 0.5))

    # --- greyed PQ inset: the other problem (from the start) ---
    grey = (105, 105, 112)
    box = (430, 600, 900, 690)
    panel_box(dr, box, fill=(16, 16, 18), edge=(58, 58, 62))
    dr.line([box[0] + 24, 670, box[2] - 150, 670], fill=grey, width=3)
    for u in (0.0, 0.5, 1.0):
        x = box[0] + 24 + (box[2] - 174 - box[0]) * u
        dr.line([x, 662, x, 678], fill=grey, width=2)
    text_a(im, (box[0] + 24, box[1] + 12), "PQ — mastered content", f_sm, grey)
    text_a(im, (box[0] + 24, box[1] + 40), "The Other Problem", f_tick, grey)
    text_a(im, (box[2] - 128, 640), "PQ", F(FB, 30), grey)
    return im

# ==================================================================
# BEAT 2 — The hybrid curve (plate-tvroom: two-stroke curve on an
# in-scene panel; the plate's TV shows the SDR reading)
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = _plate_im("plate-tvroom.mp4", t, rate=0.5, darken=0.96)
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)
    _paste_top_band(im, 1.0)
    dr = ImageDraw.Draw(im)

    # from the SDR sentence on, the plate's own TV (approx. rect
    # 514,104 – 976,420 in the plate) shows the SDR reading of the
    # stadium scene: the same pixels through the gamma reading,
    # highlights hard-clipped — a normal, watchable picture.
    if len(A) > 7 and t >= A[7]:
        sa = ease((t - A[7]) / 0.7)
        _screen(im, (514, 104, 976, 420), "plate-stadium.mp4", t,
                bright=1.12, gamma=0.62, clip_hi=0.92, alpha=sa)
        dr = ImageDraw.Draw(im)

    # --- the curve panel, composited in-scene over the room's left ---
    panel = (80, 140, 890, 655)
    _paste_backing(im, panel, alpha=190)
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle(panel, 14, outline=EDGE, width=2)

    px, py, pw, ph = 130, 545, 700, 380  # x light 0..12, y signal 0..1
    def X(L): return px + pw * L / LMAX
    def Y(s): return py - ph * s
    # axes
    dr.line([px, py, px + pw, py], fill=EDGE, width=2)
    dr.line([px, py, px, py - ph], fill=EDGE, width=2)
    text_a(im, (px + pw / 2, py + 45), "Scene Light (Relative)", f_sm, MUT, anchor="mm")
    text_a(im, (px - 58, py - ph - 38), "signal", f_sm, MUT, hdr_gate(t))
    for s in (0.0, 0.5, 1.0):
        dr.line([px - 8, Y(s), px, Y(s)], fill=EDGE, width=2)
        text_a(im, (px - 16 - tw(f_tick, f"{s:.1f}"), Y(s) - 9), f"{s:.1f}", f_tick, MUT)
    text_a(im, (110, 92), "Hybrid: two curves in one", f_big, FG, hdr_gate(t))

    # gamma segment (sentence 3)
    if t >= A[2]:
        du = clamp((t - A[2]) / max(0.1, (A[3] - A[2]) * 0.95))
        n = max(2, int(49 * ease_out(du)))
        pts = [(X(1.0 * i / 48), Y(hlg_signal(1.0 * i / 48))) for i in range(n)]
        if len(pts) > 1: dr.line(pts, fill=CYAN, width=4)
        text_a(im, (X(0.42), Y(0.36)), "gamma", f_lab, CYAN, ease((t - A[2]) / 0.6))
    # knee (sentence 4)
    if t >= A[3]:
        ka = ease((t - A[3]) / 0.5)
        kx, ky = X(1.0), Y(0.5)
        pulse = 7 + 2 * math.sin(t * 4)
        dr.ellipse([kx - pulse, ky - pulse, kx + pulse, ky + pulse],
                   outline=mix(BG, GOLD, ka), width=3)
        dr.ellipse([kx - 4, ky - 4, kx + 4, ky + 4], fill=mix(BG, GOLD, ka))
        dr.line([kx, ky, kx, py], fill=mix(BG, MUT, ka * 0.7), width=1)
        text_a(im, (kx + 16, ky + 30), "The knee — signal 0.5", f_sm, FG, ka)
    # log segment (sentence 5)
    if t >= A[4]:
        du = clamp((t - A[4]) / max(0.1, (A[5] - A[4]) * 0.95)) if len(A) > 5 else 1.0
        n = max(2, int(73 * ease_out(du)))
        pts = []
        for i in range(n):
            L = 1.0 + (LMAX - 1.0) * i / 72
            pts.append((X(L), Y(hlg_signal(L))))
        if len(pts) > 1: dr.line(pts, fill=GOLD, width=4)
        text_a(im, (X(6.4), Y(0.90)), "log", f_lab, GOLD, ease((t - A[4]) / 0.6))
        # doubling markers: equal signal steps for L = 1, 2, 4, 8
        if du > 0.55:
            ma = ease((du - 0.55) / 0.45)
            for L in (1.0, 2.0, 4.0, 8.0):
                x, y = X(L), Y(hlg_signal(L))
                dr.ellipse([x - 4, y - 4, x + 4, y + 4], fill=mix(BG, FG, ma))
                text_a(im, (x, py + 14), f"×{int(L) if L >= 1 else L}", f_tick,
                       MUT, ma, anchor="mm")
            text_a(im, (X(7.8), Y(0.30)),
                   "Each doubling of light = the same signal step", f_sm, FG, ma,
                   anchor="mm")
    # half labels (sentences 6-7), staggered below the axis title
    # (M4) and kept inside the panel's ink area (M3 clearance)
    if len(A) > 5 and t >= A[5]:
        text_a(im, (245, py + 83), "Gamma where SDR lives", f_sm, CYAN,
               ease((t - A[5]) / 0.6), anchor="mm")
    if len(A) > 6 and t >= A[6]:
        text_a(im, (600, py + 83), "Log where the HDR headroom is", f_sm, GOLD,
               ease((t - A[6]) / 0.6), anchor="mm")

    # piecewise definition panel (side text, shown never spoken)
    if t >= A[3]:
        fa = ease((t - A[3]) / 0.8)
        box = (905, 150, 1252, 330)
        panel_box(dr, box)
        lines = [("HLG transfer function", F(FB, 20), FG),
                 ("signal ≤ 0.5:", F(FR, 19), MUT),
                 ("  square root (gamma family)", F(FR, 19), CYAN),
                 ("signal > 0.5:", F(FR, 19), MUT),
                 ("  logarithm", F(FR, 19), GOLD),
                 ("Joined at the Knee", F(FR, 19), MUT)]
        yy = box[1] + 14
        for txt, fnt, col in lines:
            text_a(im, (box[0] + 16, yy), txt, fnt, col, fa)
            yy += 27

    # SDR inset (sentence 8): reads only the lower curve; the highlight
    # rolls off along the log segment instead of clipping
    if len(A) > 7 and t >= A[7]:
        sa = ease((t - A[7]) / 0.7)
        box = (905, 380, 1252, 662)
        panel_box(dr, box)
        text_a(im, (box[0] + 16, box[1] + 12), "An SDR display reads…", f_sm, FG, sa)
        # mini curve: gamma part solid, log part faint; dashed pure-gamma
        # extension clips at the top of the code space
        mx0, my0, mw, mh = box[0] + 20, box[1] + 190, 200, 120
        pts = [(mx0 + mw * L / LMAX, my0 - mh * hlg_signal(L))
               for L in [i * LMAX / 48 for i in range(49)]]
        dr.line(pts[:9], fill=mix(BG, CYAN, sa), width=3)
        dr.line(pts[8:], fill=mix(BG, GOLD, sa * 0.45), width=3)
        clip_y = my0 - mh * 1.0
        dash = [(mx0 + mw * L / LMAX, my0 - mh * 0.5 * math.sqrt(L))
                for L in [1.0 + i * 0.22 for i in range(30)]]
        for i in range(0, len(dash) - 1, 2):
            p0 = (dash[i][0], max(dash[i][1], clip_y))
            p1 = (dash[i + 1][0], max(dash[i + 1][1], clip_y))
            dr.line([p0, p1], fill=mix(BG, RED, sa * 0.8), width=2)
        text_a(im, (box[0] + 16, box[1] + 226), "…A normal picture — highlights",
               f_tick, MUT, sa)
        text_a(im, (box[0] + 16, box[1] + 250), "Roll off, not clipped", f_tick, MUT, sa)
        # travelling highlight point rolling along the log segment
        u = clamp((t - A[7]) / max(0.1, (seg_dur(2) - A[7]) * 0.8))
        L = 0.2 + u * (LMAX - 0.2)
        hx, hy = X(L), Y(hlg_signal(L))
        dr.ellipse([hx - 6, hy - 6, hx + 6, hy + 6], fill=FG)
    return im

# ==================================================================
# BEAT 3 — Scene-referred, and no metadata (plate-tvroom reworked:
# two composited display panels over the room)
# ==================================================================
def _dial(dr, cx, cy, r, frac, col, alpha=1.0):
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], outline=mix(BG, MUT, alpha), width=3)
    ang = math.pi * 0.85 + frac * math.pi * 1.3
    dr.line([cx, cy, cx + r * 0.75 * math.cos(ang), cy + r * 0.75 * math.sin(ang)],
            fill=mix(BG, col, alpha), width=3)
    dr.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=mix(BG, col, alpha))

def beat3(t):
    A = anchors(3)
    im = _plate_im("plate-tvroom.mp4", t, rate=0.5, darken=0.92)
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)
    _paste_top_band(im, 1.0)
    dr = ImageDraw.Draw(im)

    text_a(im, (110, 92), "Scene-referred, and relative — unlike PQ", f_big, FG,
           hdr_gate(t))
    # --- the one signal (left), a glass panel over the dark room ---
    sx0, sy0, sx1, sy1 = 110, 210, 300, 560
    panel_box(dr, (sx0, sy0, sx1, sy1))
    text_a(im, ((sx0 + sx1) / 2, sy0 + 16), "One HLG Signal", f_sm, FG, anchor="mm")
    # signal bar: a position in the scene's range, NOT a nit count
    bx = (sx0 + sx1) / 2
    dr.rectangle([bx - 26, sy0 + 70, bx + 26, sy1 - 60], outline=EDGE, width=2)
    fillu = 0.62
    dr.rectangle([bx - 26, sy1 - 60 - (sy1 - 130 - sy0) * fillu, bx + 26, sy1 - 60],
                 fill=CYAN)
    waveform(dr, sx0 + 24, sy0 + 52, sx1 - sx0 - 48, amp=6, phase=t * 2.0)
    if t >= A[1]:
        na = ease((t - A[1]) / 0.6)
        lab = "Not a number of nits"
        text_a(im, ((sx0 + sx1) / 2, sy1 - 38), lab, f_tick, RED, na, anchor="mm")
        wtxt = tw(f_tick, lab)
        dr.line([(sx0 + sx1) / 2 - wtxt / 2, sy1 - 28, (sx0 + sx1) / 2 + wtxt / 2,
                 sy1 - 44], fill=mix(BG, RED, na), width=2)
    text_a(im, ((sx0 + sx1) / 2, sy1 + 16), "A position in the scene's own range",
           f_tick, MUT, anchor="mm")

    # --- two composited display panels (sentence 3): the same
    # stadium scene, re-graded to each panel's own peak ---
    panels_ = [("500-nit panel", 0.42, (420, 210, 760, 470), 0.60),
               ("2,000-nit panel", 1.0, (830, 210, 1170, 470), 1.0)]
    if t >= A[2]:
        # feed arrows first, so the long arrow to the far panel never
        # crosses the near panel's finished composite
        for name, frac, (x0, y0, x1, y1), bright in panels_:
            a = ease((t - A[2]) / 0.7)
            arrow(dr, (sx1 + 8, (sy0 + sy1) / 2), (x0 - 8, (y0 + y1) / 2),
                  mix(BG, MUT, a), 3)
        for name, frac, (x0, y0, x1, y1), bright in panels_:
            a = ease((t - A[2]) / 0.7)
            panel_box(dr, (x0, y0, x1, y1), fill=mix(BG, PANEL, a),
                      edge=mix(BG, EDGE, a))
            _screen(im, (x0 + 18, y0 + 44, x1 - 90, y1 - 20),
                    "plate-stadium.mp4", t, bright=bright, alpha=a)
            dr = ImageDraw.Draw(im)
            # the bar stretches to a different height in each display
            bx0 = x1 - 66
            dr.rectangle([bx0, y0 + 44, bx0 + 30, y1 - 20], outline=mix(BG, EDGE, a), width=2)
            top = (y1 - 20) - ((y1 - 20) - (y0 + 44)) * (0.30 + 0.62 * frac) * 0.62
            dr.rectangle([bx0, top, bx0 + 30, y1 - 20], fill=mix(BG, CYAN, a))
            text_a(im, ((x0 + x1) / 2, y0 + 16), name, f_sm, FG, a, anchor="mm")
        text_a(im, (795, 578), "The display stretches it to its own peak",
               f_sm, MUT, ease((t - A[2] - 0.5) / 0.7) if t > A[2] + 0.5 else 0.0,
               anchor="mm")
    # --- OOTF blocks (sentence 4) ---
    if t >= A[3]:
        for name, frac, (x0, y0, x1, y1), bright in panels_:
            a = ease((t - A[3]) / 0.7)
            ob = (x0 + 18, y1 + 16, x0 + 200, y1 + 84)
            panel_box(dr, ob, fill=mix(BG, (28, 28, 38), a), edge=mix(BG, GOLD, a))
            text_a(im, (ob[0] + 14, ob[1] + 10), "OOTF", f_lab, GOLD, a)
            _dial(dr, ob[0] + 163, ob[1] + 26, 17, 0.25 + 0.65 * frac, GOLD, a)
            text_a(im, (ob[0] + 14, ob[1] + 46), "System Gamma", f_tick, MUT, a)
        text_a(im, (1015, 628), "OOTF — system gamma scales with display peak",
               f_tick, FG, ease((t - A[3] - 0.4) / 0.7) if t > A[3] + 0.4 else 0.0,
               anchor="mm")
        text_a(im, (1015, 660), "γ = 1.2 + 0.42 × log10(Lw / 1000)", f_tick, MUT,
               ease((t - A[3] - 0.4) / 0.7) if t > A[3] + 0.4 else 0.0, anchor="mm")
    # --- metadata: ghosted PQ path fills, HLG path stays empty ---
    if t >= A[4]:
        a = ease((t - A[4]) / 0.7)
        ghost = (110, 600, 470, 676)
        dr.rounded_rectangle(ghost, 10, outline=(70, 70, 78), width=2)
        text_a(im, (ghost[0] + 14, ghost[1] + 8), "PQ path", f_tick, (130, 130, 138), a)
        # envelope filling up on the ghosted path
        ex0, ey0 = ghost[0] + 130, ghost[1] + 14
        dr.rectangle([ex0, ey0, ex0 + 90, ey0 + 48], outline=(130, 130, 138), width=2)
        fillw = 90 * clamp((t - A[4]) / 2.0)
        dr.rectangle([ex0, ey0 + 48 - fillw * 0.4, ex0 + fillw, ey0 + 48],
                     fill=(88, 88, 96))
        text_a(im, (ex0 + 45, ey0 + 24), "metadata", f_tick, (225, 225, 230), a,
               anchor="mm")
        # HLG slot: empty, stamped
        slot = (500, 600, 760, 676)
        dr.rounded_rectangle(slot, 10, outline=mix(BG, EDGE, a), width=2)
        text_a(im, (slot[0] + 14, slot[1] + 8), "HLG path", f_tick, MUT, a)
        if t >= A[5]:
            sa = ease((t - A[5]) / 0.5)
            stamp(im, dr, (slot[0] + 84, slot[1] + 30), "No metadata", f_sm, sa, RED)
    if len(A) > 6 and t >= A[6]:
        text_a(im, (110, 150), "One production, every receiver, no negotiation",
               f_lab, FG, ease((t - A[6]) / 0.7))
    return im

# ==================================================================
# BEAT 4 — Two siblings, two problems (split screen: plate-suite
# left / PQ, plate-stadium right / HLG)
# ==================================================================
def _half_plate(im, name, t, x0, rate=0.5, darken=0.88):
    src = _plate(name, tail_from=0.0).frame(_pingpong(t, rate))
    crop = src.convert("RGB").crop((280, 0, 1000, 720)).resize((640, 720),
                                                               Image.LANCZOS)
    if darken < 0.999:
        crop = _grade(crop, bright=darken)
    im.paste(crop.convert("RGBA"), (x0, 0))


def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    _half_plate(im, "plate-suite.mp4", t, 0)
    _half_plate(im, "plate-stadium.mp4", t, 640)
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)
    _paste_top_band(im, 1.0)
    dr = ImageDraw.Draw(im)

    text_a(im, (W / 2, 66), "BT.2100 — two transfer functions, two problems",
           f_big, FG, hdr_gate(t), anchor="mm")
    dr.line([W / 2, 110, W / 2, 600], fill=EDGE, width=2)
    midL, midR = 320, 960

    # ---------- LEFT: PQ pipeline (over the grading suite) ----------
    pq_a = ease((t - A[2]) / 0.6) if len(A) > 2 and t >= A[2] else hdr_gate(t)
    text_a(im, (midL, 128), "PQ — absolute, mastered", f_lab,
           GOLD if (len(A) > 2 and t >= A[2]) else FG, pq_a, anchor="mm")
    # grading suite
    gb = (90, 170, 330, 260)
    panel_box(dr, gb)
    text_a(im, ((gb[0] + gb[2]) / 2, gb[1] + 14), "Grading Suite", f_sm, FG, anchor="mm")
    for i, c in enumerate(((200, 60, 60), (60, 200, 90), (70, 110, 230))):
        dr.rectangle([gb[0] + 24 + i * 62, gb[1] + 48, gb[0] + 70 + i * 62, gb[1] + 74],
                     fill=c)
    # the caption sits over the suite monitor's bright picture: a
    # dark strip keeps it legible (M3/M5 clearance over the plate)
    dr.rounded_rectangle([92, gb[3] + 2, 338, gb[3] + 30], 6,
                         fill=(10, 10, 14, 185))
    text_a(im, ((gb[0] + gb[2]) / 2, gb[3] + 16), "A colorist fixes the scale", f_tick,
           MUT, anchor="mm")
    arrow(dr, (midL, 292), (midL, 322), MUT, 3)
    # finished film + metadata envelope + absolute ruler
    fb_ = (90, 330, 330, 386)
    panel_box(dr, fb_)
    text_a(im, ((fb_[0] + fb_[2]) / 2, fb_[1] + 16), "Finished Film", f_sm, FG, anchor="mm")
    ex0, ey0 = 356, 330
    dr.rectangle([ex0, ey0, ex0 + 104, ey0 + 58], fill=(16, 16, 20),
                 outline=GOLD, width=2)
    dr.line([ex0, ey0 + 29, fb_[2] + 4, ey0 + 29], fill=MUT, width=2)
    text_a(im, (ex0 + 52, ey0 + 14), "metadata", f_tick, GOLD, anchor="mm")
    text_a(im, (ex0 + 52, ey0 + 38), "Rides along", f_tick, MUT, anchor="mm")
    # absolute ruler + PQ mini curve, over a dark strip so the
    # ruler stays legible over the suite's bright desk and monitor
    dr.rounded_rectangle([75, 388, 575, 518], 10, fill=(10, 10, 14, 165))
    rx0, rx1, ry = 90, 560, 470
    dr.line([rx0, ry, rx1, ry], fill=FG, width=3)
    for u, lab in ((0.0, "0"), (0.5, "92"), (1.0, "10,000 nits")):
        x = rx0 + (rx1 - rx0) * u
        dr.line([x, ry - 9, x, ry + 9], fill=FG, width=2)
        if u == 1.0:
            # right-align the last label so its ink ends at the ruler's
            # end, inside the dark strip (M3 clearance)
            text_a(im, (x - tw(f_tick, lab), ry + 16), lab, f_tick, MUT)
        else:
            text_a(im, (x, ry + 16), lab, f_tick, MUT, anchor="mm")
    pts = []
    for i in range(49):
        u = i / 48
        pts.append((rx0 + (rx1 - rx0) * u, ry - 44 * (u ** 3.2)))
    dr.line(pts, fill=CYAN, width=3)
    text_a(im, (rx0, ry - 72), "Absolute ruler — code = light", f_tick, MUT)
    arrow(dr, (midL, 520), (midL, 548), MUT, 3)
    db = (130, 556, 510, 612)
    panel_box(dr, db)
    text_a(im, ((db[0] + db[2]) / 2, db[1] + 16), "One display tone maps it down",
           f_sm, FG, anchor="mm")

    # ---------- RIGHT: HLG pipeline (over the stadium) ----------
    hlg_a = ease((t - A[3]) / 0.6) if len(A) > 3 and t >= A[3] else hdr_gate(t)
    text_a(im, (midR, 128), "HLG — relative, broadcast", f_lab,
           CYAN if (len(A) > 3 and t >= A[3]) else FG, hlg_a, anchor="mm")
    # live camera + tower
    cb = (700, 170, 900, 260)
    panel_box(dr, cb)
    text_a(im, ((cb[0] + cb[2]) / 2, cb[1] + 14), "Live Camera", f_sm, FG, anchor="mm")
    dr.ellipse([cb[0] + 78, cb[1] + 44, cb[0] + 122, cb[1] + 82], outline=CYAN, width=3)
    dr.ellipse([cb[0] + 92, cb[1] + 56, cb[0] + 108, cb[1] + 70], fill=CYAN)
    if (t * 2) % 1.0 < 0.6:
        dr.ellipse([cb[0] + 178, cb[1] + 12, cb[0] + 190, cb[1] + 24], fill=RED)
    text_a(im, (cb[2] + 26, cb[1] + 30), "LIVE", f_lab, RED)
    arrow(dr, (960, 266), (960, 296), MUT, 3)
    text_a(im, (974, 270), "One Feed", f_tick, MUT)
    # two screens from the single signal: the same stadium scene,
    # in HDR on one, as an ordinary (SDR-graded) picture on the other
    hdr_b = (690, 330, 940, 470)
    sdr_b = (980, 330, 1230, 470)
    panel_box(dr, hdr_b); panel_box(dr, sdr_b)
    _screen(im, (hdr_b[0] + 14, hdr_b[1] + 36, hdr_b[2] - 14, hdr_b[3] - 12),
            "plate-stadium.mp4", t, bright=1.0)
    _screen(im, (sdr_b[0] + 14, sdr_b[1] + 36, sdr_b[2] - 14, sdr_b[3] - 12),
            "plate-stadium.mp4", t, bright=0.85, gamma=0.62, clip_hi=0.92)
    dr = ImageDraw.Draw(im)
    text_a(im, ((hdr_b[0] + hdr_b[2]) / 2, hdr_b[1] + 8), "HDR screen — in HDR", f_tick,
           FG, anchor="mm")
    text_a(im, ((sdr_b[0] + sdr_b[2]) / 2, sdr_b[1] + 8), "SDR screen — ordinary",
           f_tick, FG, anchor="mm")
    dr.line([960, 306, 815, 330], fill=MUT, width=2)
    dr.line([960, 306, 1105, 330], fill=MUT, width=2)
    # hybrid mini curve under the HLG pipeline, over a dark strip
    # so the curve and its label stay legible over the bright pitch
    dr.rounded_rectangle([678, 528, 1242, 644], 10, fill=(10, 10, 14, 150))
    cx0, cx1, cy = 690, 1230, 602
    pts = []
    for i in range(73):
        L = LMAX * i / 72
        pts.append((cx0 + (cx1 - cx0) * L / LMAX, cy - 64 * hlg_signal(L)))
    dr.line(pts[:13], fill=CYAN, width=3)
    dr.line(pts[12:], fill=GOLD, width=3)
    dr.line([cx0, cy, cx1, cy], fill=EDGE, width=2)
    text_a(im, (cx0, cy + 14), "The hybrid curve — gamma below, log above", f_tick, MUT)
    # trade notes (sentences 6-7)
    if len(A) > 5 and t >= A[5]:
        text_a(im, (960, sdr_b[3] + 20),
               "A decent picture — not a dedicated SDR grade", f_tick, FG,
               ease((t - A[5]) / 0.7), anchor="mm")
    if len(A) > 6 and t >= A[6]:
        text_a(im, (960, hdr_b[3] + 48),
               "Trusting the display's choices", f_tick, FG,
               ease((t - A[6]) / 0.7), anchor="mm")
    # closing line (sentences 8-9): the band zone's single owner (M2/M5)
    if len(A) > 7 and t >= A[7]:
        ca = ease((t - A[7]) / 0.8)
        _paste_band(im, ca)
        text_a(im, (W / 2, 668), "Neither curve is the better one — each fits its pipe",
               f_lab, FG, ca, anchor="mm")
    return im

if __name__ == "__main__":
    assert abs(hlg_signal(0.0)) < 1e-9
    assert abs(hlg_signal(1.0) - 0.5) < 1e-9, hlg_signal(1.0)
    assert abs(hlg_signal(LMAX) - 1.0) < 1e-9, hlg_signal(LMAX)
    step = hlg_signal(4.0) - hlg_signal(2.0)
    assert abs(step - (hlg_signal(8.0) - hlg_signal(4.0))) < 1e-9
    print("HLG anchors OK: knee", hlg_signal(1.0), "top", hlg_signal(LMAX),
          "Doubling Step", round(step, 4))
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
