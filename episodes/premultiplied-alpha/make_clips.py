"""Animated clips for the episode — What is Premultiplied Alpha? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft
(Ep61 of the 108-episode order). Four beats rendered at
FULL segment length (no looping in the build), 30 fps true
unique frames, timed from the ASR sentence anchors in
timings.json. Cinematic plates carry the scene beats per
the owner's Dec 14, 2026 cinematic-first ruling;
programmatic overlays carry the information; the diagrams
are genuinely diagrammatic and stay drawn.

PIL + numpy + stdlib only (the Mac build must run this).
Plates are read through the PlateReader below and
ping-ponged so there is no loop join.
"""

import io, json, math, os, subprocess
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
TAIL_PAD = {1: 0.43, 2: 0.51, 3: 0.23}  # set from timings.json after ASR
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

def dur_probe(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", p],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])

_ANCH = {}
def anchors(idx):
    if idx not in _ANCH:
        tj = json.load(open(os.path.join(HERE, "timings.json")))
        _ANCH[idx] = [s["start"] for s in tj["beats"][idx - 1]["sentences"]]
    return _ANCH[idx]

def render(idx, fn):
    # Frames stream straight into ffmpeg as rawvideo (Dec 21, 2026
    # VM adaptation: the template's PNG-per-frame pass churned
    # gigabytes of page cache on this shared VM and starved; the
    # produced clip is the same libx264/yuv420p encode either way).
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    if os.path.exists(out):
        try:
            got = dur_probe(out)
            if abs(got - d) < 0.35:
                print("clip exists, skipping", out, f"({got:.2f}s)")
                return
        except Exception:
            pass
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
         "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-pix_fmt", "yuv420p", "-r", "30", out],
        stdin=subprocess.PIPE)
    for k in range(n):
        proc.stdin.write(fn(k / FPS).convert("RGB").tobytes())
        if k % 300 == 0:
            print(f"  beat{idx} frame {k}/{n}", flush=True)
    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise SystemExit(f"render beat{idx} failed rc={proc.returncode}")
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
            # VM memory adaptation (Dec 21, 2026): cache JPEG bytes,
            # not raw frames — a full 10 s plate as raw PIL frames is
            # ~660 MB and got the render OOM-killed on this VM.
            buf = io.BytesIO()
            img.save(buf, "JPEG", quality=88)
            self.cache[idx] = buf.getvalue()
        return img

    def frame(self, src_t):
        idx = max(0, min(self.n - 1, int(round(src_t * self.fps))))
        if idx in self.cache:
            return Image.open(io.BytesIO(self.cache[idx])).copy()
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
    if sub:
        text_a(im, (cx, box[1] + 34), title, F(FB, 30), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, F(FR, 19), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, F(FB, 32), title_col, alpha, anchor="mm")


import panels as _panels  # noqa: E402


def word_onset(idx, s, word, occ=0):
    """Fitted onset of a named DISPLAY word (sentence s, 0-based) of
    beat idx — chips land on their spoken word without hand-counted
    indices: the word is located in panels.DISPLAY and its measured
    onset read from timings.json via word_start()."""
    sent = _panels.split_sentences(_panels.DISPLAY[idx - 1])[s]
    strip = ".,;:!?()\u2014\u2013\""
    hits = [i for i, tk in enumerate(sent.split())
            if tk.strip(strip).lower() == word.strip(strip).lower()]
    if not hits:
        raise ValueError(f"word {word!r} not in beat {idx} sentence {s}")
    return word_start(idx, s, hits[occ])

# ==================================================================
# BEAT 1 — The Multiply Done Early
# ==================================================================
def _pixel_card(im, dr, box, title, lines, a, edge_col=EDGE):
    if a <= 0:
        return
    panel_box(dr, box, fill=mix(BG, PANEL, a), edge=mix(BG, edge_col, a))
    cx = (box[0] + box[2]) / 2
    text_a(im, (cx, box[1] + 36), title, F(FB, 25), GOLD, a, anchor="mm")
    for i, ln in enumerate(lines):
        text_a(im, (cx, box[1] + 84 + i * 40), ln, F(FR, 23), FG, a,
               anchor="mm")


# ------------------------------------------------------------------
# Beat 1 rework v2 (Dec 23, 2026, owner-approved proposal
# doc-review/ep25-opening-and-filtering-proposal-2026-12-23.md):
# the multiply-gate sequence is RETIRED — it argued the wrong
# side (ten different discs each compositing once IS the
# premultiplied pattern) and counted landings, not the
# per-channel multiplications the narration claims. Instead:
# ONE hero element composited over a chain of four backdrop
# cards (crops of this episode's own panes plate), TWICE.
# Straight run (S0–S2): the formula strip's "front × α front"
# term flashes gold at every composite, three channel ticks
# (R/G/B) fire per composite, and the "inside composites"
# tally climbs ×3 / ×6 / ×9 / ×12. The storage worked example
# (S3–S9: hero chips, emission / occlusion — kept from the
# Dec 23 build, where they carried their sentences well) pays
# ×3 ONCE, at storage. The performance sentence (S11) replays
# the same chain premultiplied: the front-term slot sits
# EMPTY, the run tally stays ×0, and the finished stack is
# pixel-identical to the straight run's — both landed
# composites are computed from the same float arrays in
# _chain_composites(). The tallies count ONLY the
# front-premultiply (3 per composite, one per channel) — the
# term the formula collapse deletes. The back-scale term
# back × (1 − α front) exists in BOTH forms and is shown
# greyed in both runs, never counted.
# Pure function of t: every flight is keyed to its landing
# time, so any frame can be rendered independently.
_CARD_BOX = (70, 150, 710, 520)
_CARD_W, _CARD_H = 640, 370
_HERO_RGB = (110.0, 220.0, 130.0)
_LAND1 = [2.4, 14.6, 17.6, 20.6]        # straight-run landings
# Premultiplied replay landings are anchor-relative since the
# Dec 24, 2026 trim (the replay now plays inside the closing
# sentence): see _chain_stage run=2.


def _disc_sprite(r, bright):
    """Soft glowing disc: solid-ish body (the pixel at alpha ~0.8)
    with a one-radius glow skirt. RGB scales with `bright` — 1.0 is
    the full-strength straight colour, 0.5 the premultiplied
    product — while alpha (coverage) never changes."""
    S = 4 * r
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    d = np.hypot(xx - (S - 1) / 2.0, yy - (S - 1) / 2.0)
    a = np.zeros((S, S), np.float32)
    body = d <= r
    a[body] = 205.0
    edge = (d > 0.82 * r) & body
    a[edge] = 205.0 * (0.6 + 0.4 * (r - d[edge]) / (0.18 * r))
    glow = (d > r) & (d < 2 * r)
    u = 1.0 - (d[glow] - r) / r
    a[glow] = 110.0 * u * u
    col = np.zeros((S, S, 4), np.uint8)
    for i in range(3):
        col[..., i] = int(GREEN[i] * bright)
    col[..., 3] = np.clip(a, 0, 255).astype(np.uint8)
    return Image.fromarray(col, "RGBA")


_SPRITES = {}


def _sprite(r, bright):
    lv = round(bright * 20) / 20.0
    key = (r, lv)
    if key not in _SPRITES:
        _SPRITES[key] = _disc_sprite(r, lv)
    return _SPRITES[key]


def _glow_sprite():
    if "glow" not in _SPRITES:
        S = 460
        yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
        d = np.hypot(xx - (S - 1) / 2.0, yy - (S - 1) / 2.0)
        a = 105.0 * np.clip(1.0 - d / (S / 2.0), 0, 1) ** 2
        col = np.zeros((S, S, 4), np.uint8)
        col[..., 0], col[..., 1], col[..., 2] = 168, 255, 205
        col[..., 3] = a.astype(np.uint8)
        _SPRITES["glow"] = Image.fromarray(col, "RGBA")
    return _SPRITES["glow"]


def _shadow_sprite():
    if "shadow" not in _SPRITES:
        wdt, hgt = 250, 76
        yy, xx = np.mgrid[0:hgt, 0:wdt].astype(np.float32)
        q = 1.0 - ((xx - wdt / 2.0) / (wdt / 2.0)) ** 2 \
            - ((yy - hgt / 2.0) / (hgt / 2.0)) ** 2
        a = 205.0 * np.clip(q, 0, 1) ** 0.7
        col = np.zeros((hgt, wdt, 4), np.uint8)
        col[..., 3] = a.astype(np.uint8)
        _SPRITES["shadow"] = Image.fromarray(col, "RGBA")
    return _SPRITES["shadow"]


def _paste_c(im, spr, cx, cy, alpha=1.0):
    if alpha <= 0:
        return
    if alpha < 0.999:
        spr = spr.copy()
        spr.putalpha(spr.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(spr, (int(cx - spr.width / 2),
                             int(cy - spr.height / 2)))


def _ride_chip(im, cx, cy, text, a):
    if a <= 0:
        return
    fnt = F(FR, 20)
    wdt = tw(fnt, text) + 30
    box = [cx - wdt / 2, cy - 21, cx + wdt / 2, cy + 21]
    dr = ImageDraw.Draw(im)
    panel_box(dr, box, fill=mix(BG, PANEL, a), edge=mix(BG, GOLD, a))
    text_a(im, (cx, cy), text, fnt, FG, a, anchor="mm")


def _formula(im, t, A10):
    """The over formula, collapsing: the straight form appears with
    'front × α front' highlighted; the multiply term then folds
    away (it already lives inside the stored colour) and the line
    settles into the collapsed band text."""
    fa = ease((t - A10) / 0.6)
    if fa <= 0:
        return
    y = 580
    fnt = F(FB, 29)
    sA = "Front over back  =  "
    sB = "front"
    sC = " × α front"
    sD = "  +  back × (1 − α front)"
    wA, wB, wC, wD = (tw(fnt, s) for s in (sA, sB, sC, sD))
    u = ease((t - (A10 + 5.2)) / 1.9) if t > A10 + 5.2 else 0.0
    wCe = wC * (1.0 - u)
    total = wA + wB + wCe + wD
    x = (W - total) / 2.0
    hl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    hd.rounded_rectangle([x + wA - 9, y - 31, x + wA + wB + wCe + 9,
                          y + 31], 10,
                         fill=(255, 214, 90, int(44 * fa)),
                         outline=(255, 214, 90, int(165 * fa)), width=2)
    im.alpha_composite(hl)
    text_a(im, (x, y), sA, fnt, FG, fa, anchor="lm")
    text_a(im, (x + wA, y), sB, fnt, mix(GOLD, FG, u), fa, anchor="lm")
    if u < 1.0:
        tmp = Image.new("RGBA", (int(wC) + 10, 68), (0, 0, 0, 0))
        text_a(tmp, (4, 34), sC, fnt, GOLD, 1.0, anchor="lm")
        tmp.putalpha(tmp.split()[3].point(
            lambda v: int(v * (1.0 - u) * fa)))
        nw = max(2, int(tmp.width * (1.0 - u)))
        tmp = tmp.resize((nw, 68), Image.BILINEAR)
        im.alpha_composite(tmp, (int(x + wA + wB - 4), y - 34))
    text_a(im, (x + wA + wB + wCe, y), sD, fnt, FG, fa, anchor="lm")


def _panes_cards():
    """Four backdrop cards: crops of this episode's panes plate,
    read once, in increasing time order, and cached."""
    if "cards" not in _SPRITES:
        pr = _plate("plate-panes.mp4")
        crops = [(0, 0), (640, 0), (0, 350), (640, 350)]
        _SPRITES["cards"] = [
            pr.frame(st).convert("RGB").crop(
                (cx, cy, cx + _CARD_W, cy + _CARD_H)).convert("RGBA")
            for st, (cx, cy) in zip((1.0, 3.0, 5.0, 7.0), crops)]
    return _SPRITES["cards"]


def _hero_elem():
    """The hero front element as float arrays: a soft green disc
    — RGB shaded radially, alpha a soft disc peaking at 0.85."""
    if "hero_elem" not in _SPRITES:
        S = 252
        yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
        d = np.hypot(xx - (S - 1) / 2.0, yy - (S - 1) / 2.0)
        u = np.clip((112.0 - d) / 34.0, 0.0, 1.0)
        a = 0.85 * (u * u * (3 - 2 * u))
        shade = np.clip(1.12 - 0.38 * (d / 112.0), 0.72, 1.12)
        rgb = np.zeros((S, S, 3), np.float32)
        for i in range(3):
            rgb[..., i] = _HERO_RGB[i] * shade
        _SPRITES["hero_elem"] = (rgb, a)
    return _SPRITES["hero_elem"]


def _chain_composites():
    """The four landed composites, each computed BOTH ways from
    the same float arrays. Straight: the front-premultiply
    hero_rgb × hero_a is spent inside the composite.
    Premultiplied: it was spent once at storage, and the
    composite adds the stored product. The two results are
    bit-identical — that identity is the episode's claim, and
    the production verify pass asserts it from these arrays and
    from the rendered frames."""
    if "comps" not in _SPRITES:
        rgb, a = _hero_elem()
        ox, oy = 194, 59
        stored = rgb * a[..., None]              # paid once, at storage
        comps = []
        for card in _panes_cards():
            back = np.asarray(card.convert("RGB")).astype(np.float32)
            reg = back[oy:oy + a.shape[0], ox:ox + a.shape[1]]
            straight = rgb * a[..., None] + reg * (1.0 - a[..., None])
            premult = stored + reg * (1.0 - a[..., None])
            assert np.array_equal(straight, premult)
            out = back.copy()
            out[oy:oy + a.shape[0], ox:ox + a.shape[1]] = straight
            comps.append(Image.fromarray(
                np.clip(out, 0, 255).astype(np.uint8), "RGB"
            ).convert("RGBA"))
        _SPRITES["comps"] = comps
    return _SPRITES["comps"]


_CARD_MASK = None


def _paste_card(im, content):
    """Paste a 640×370 card content image into the card box with
    rounded corners, then draw the card's edge."""
    global _CARD_MASK
    if _CARD_MASK is None:
        m = Image.new("L", (_CARD_W, _CARD_H), 0)
        ImageDraw.Draw(m).rounded_rectangle(
            [0, 0, _CARD_W - 1, _CARD_H - 1], 14, fill=255)
        _CARD_MASK = m
    im.paste(content, (_CARD_BOX[0], _CARD_BOX[1]), _CARD_MASK)
    ImageDraw.Draw(im).rounded_rectangle(_CARD_BOX, 14, outline=EDGE,
                                         width=2)


def _chain_formula(im, mode, flash):
    """The over formula, priced, in its panel (740,150)-(1210,262).
    Straight: 'front × α front' present — gold while `flash` is
    up, plain otherwise. Premultiplied: the front-term slot is
    an EMPTY box; the stored front drops straight into the +.
    The back-scale term is greyed in both modes: it exists in
    both forms and is never counted."""
    dr = ImageDraw.Draw(im)
    panel_box(dr, (740, 150, 1210, 262))
    fnt = F(FB, 25)
    # two lines: the front term on line 1, the (greyed, uncounted)
    # back-scale term on line 2
    sA, sB, sC = "over  =  ", "front", " × α front"
    sD = "+  back × (1 − α front)"
    wA, wB, wC = (tw(fnt, s) for s in (sA, sB, sC))
    y1, y2 = 188, 232
    x = 975 - (wA + wB + wC) / 2.0
    text_a(im, (x, y1), sA, fnt, FG, 1.0, anchor="lm")
    text_a(im, (x + wA, y1), sB, fnt, FG, 1.0, anchor="lm")
    if mode == "straight":
        if flash > 0.03:
            hl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(hl).rounded_rectangle(
                [x + wA + wB - 5, y1 - 24, x + wA + wB + wC + 5, y1 + 24],
                8, fill=(255, 214, 90, int(46 * flash)),
                outline=(255, 214, 90, int(170 * flash)), width=2)
            im.alpha_composite(hl)
        text_a(im, (x + wA + wB, y1), sC, fnt, mix(FG, GOLD, flash), 1.0,
               anchor="lm")
    else:
        ImageDraw.Draw(im).rounded_rectangle(
            [x + wA + wB + 3, y1 - 20, x + wA + wB + wC - 3, y1 + 20], 8,
            outline=mix(EDGE, MUT, 0.4), width=2)
    text_a(im, (975, y2), sD, fnt, MUT, 1.0, anchor="mm")


def _channel_ticks(im, t, landings):
    """R/G/B tick chips (740,282)-(1210,372): at each landing the
    three channels light in sequence — the three multiplications
    the front term costs, one per channel. With `landings` empty
    (the premultiplied run) the chips stay dark: nothing fires."""
    dr = ImageDraw.Draw(im)
    panel_box(dr, (740, 282, 1210, 372))
    for i, ch in enumerate("RGB"):
        cx = 838 + i * 128
        lit = 0.0
        for land in landings:
            u = (t - (land + 0.3 * i)) / 0.45
            if 0.0 <= u <= 1.0:
                lit = max(lit, 1.0 - abs(2 * u - 1))
        box = [cx - 44, 300, cx + 44, 354]
        dr.rounded_rectangle(box, 10, fill=mix(PANEL, (84, 66, 20), lit),
                             outline=mix(EDGE, GOLD, lit), width=2)
        text_a(im, (cx, 327), ch, F(FB, 26), mix(MUT, GOLD, lit), 1.0,
               anchor="mm")


def _tally(im, n, run_n=None):
    """The running count, top-right (the Dec 23 counter's spot).
    `n` is the straight run's total inside composites; during
    the premultiplied replay `run_n` shows this run's count,
    which never leaves ×0."""
    text_a(im, (1160, 34), "inside composites", F(FR, 17), MUT, 1.0,
           anchor="rm")
    text_a(im, (1160, 76), f"×{n}", F(FB, 38), GOLD, 1.0, anchor="rm")
    if run_n is not None:
        text_a(im, (1160, 110), f"this run ×{run_n}", F(FB, 21), GREEN,
               1.0, anchor="rm")


def _chain_stage(t, run):
    """One run of the chain. run=1: straight — landings _LAND1,
    the tally climbs ×3 per landing, the front term flashes.
    run=2: the premultiplied replay — landings anchor-relative
    (Dec 24, 2026 trim: inside the closing sentence), the
    front-term slot empty, the run tally pinned at ×0, and a
    final hold with both tallies side by side. (The operator
    flash that followed was removed with its cut sentence.)"""
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    # Dec 24, 2026 trim: run 2's narration partners (the old
    # "cheaper arithmetic" and Porter-Duff-family sentences) were
    # cut; the replay now runs inside the closing sentence
    # (new A[10]), landings anchor-relative at 1.6 s spacing.
    lands = _LAND1 if run == 1 else [A[10] + d for d in (1.5, 3.1, 4.7, 6.3)]
    app = 1.3 if run == 1 else 0.95       # approach window per landing
    t0 = 0.3 if run == 1 else A[10] + 0.2
    cards, comps = _panes_cards(), _chain_composites()

    idx = -1                      # landed composite index (-1: none yet)
    for i, land in enumerate(lands):
        if t >= land:
            idx = i
    flying = idx < 0 or (idx + 1 < len(lands)
                         and t >= lands[idx + 1] - app)
    if flying:
        nxt = idx + 1
        if idx < 0:
            base = cards[0]
        else:
            u = clamp((t - (lands[nxt] - app) - 0.30 * app) / (0.4 * app))
            base = Image.blend(cards[idx], cards[nxt], ease(u)) \
                if u > 0 else cards[idx]
        _paste_card(im, base)
        land = lands[nxt]
        if idx < 0:
            u_in = ease_out((t - t0) / max(0.1, (land - t0) * 0.55))
            hx = -190 + (390 + 190) * u_in
            hy = 335 - 130 * math.sin(
                math.pi * clamp((t - t0) / (land - t0)))
        else:
            u = clamp((t - (land - app)) / app)
            hx = 390
            hy = 335 - 130 * math.sin(math.pi * u)
        _paste_c(im, _sprite(88, 1.0 if run == 1 else 0.5), hx, hy)
    else:
        _paste_card(im, comps[idx])

    flash = 0.0
    if run == 1:
        for land in lands:
            if 0.0 <= t - land <= 0.9:
                flash = max(flash, 1.0 - (t - land) / 0.9)
    _chain_formula(im, "straight" if run == 1 else "premult", flash)

    if run == 1:
        _channel_ticks(im, t, lands)
        n = 3 * sum(1 for land in lands if t >= land + 0.6)
        _tally(im, n)
    else:
        if t < A[10] + 7.7:
            _channel_ticks(im, t, [])
        _tally(im, 12, run_n=0)
        sa = ease((t - (lands[-1] + 0.8)) / 0.7) \
            if t > lands[-1] + 0.8 else 0.0
        if sa > 0:
            panel_box(dr, (740, 282, 1210, 372),
                      fill=mix(BG, PANEL, sa), edge=mix(BG, EDGE, sa))
            for j, (ln, col) in enumerate((
                    ("Straight — ×12 inside the composites", FG),
                    ("Premultiplied — ×0 · paid once, at storage", GREEN))):
                sz = 23
                while sz > 15 and tw(F(FR, sz), ln) > 440:
                    sz -= 1
                text_a(im, (975, 312 + j * 34), ln, F(FR, sz), col, sa,
                       anchor="mm")
        # Dec 24, 2026 trim: the Porter-Duff operator flash that
        # played here is REMOVED — its narration sentence ("The
        # whole Porter-Duff family takes its simple form only in
        # this representation") was cut by the approved trim plan,
        # and the series chip rule times on-screen text to spoken
        # words.
    text_a(im, (110, 84), "The multiply, done once — in advance",
           F(FB, 32), FG, ease(t / 0.8))
    return im


def _s1_overlay(im, t):
    """S1: the weighting performed on visible numbers. The hero
    pixel, big: its green value is multiplied by its alpha on
    screen — 0.7 becomes 0.35 — over the dimmed first composite."""
    A = anchors(1)
    a = min(ease((t - A[1]) / 0.5),
            1.0 - ease((t - (A[2] - 0.5)) / 0.5) if t > A[2] - 0.5 else 1.0)
    if a <= 0:
        return
    veil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    veil.paste((0, 0, 0, int(110 * a)), (0, 0, W, H))
    im.alpha_composite(veil)
    dr = ImageDraw.Draw(im)
    panel_box(dr, (130, 190, 730, 500), fill=mix(BG, PANEL, a),
              edge=mix(BG, EDGE, a))
    u = ease((t - (A[1] + 2.4)) / 3.4) if t > A[1] + 2.4 else 0.0
    sw = mix((0, 178, 0), (0, 89, 0), u)
    dr.rounded_rectangle([185, 265, 335, 415], 12, fill=mix(BG, sw, a),
                         outline=mix(BG, EDGE, a), width=2)
    text_a(im, (260, 232), f"Green {0.7 - 0.35 * u:.2f}", F(FB, 27), FG,
           a, anchor="mm")
    text_a(im, (395, 340), "× α 0.5", F(FB, 30), GOLD, a, anchor="lm")
    eq = "0.7 × 0.5 = "
    text_a(im, (185, 462), eq, F(FB, 26), MUT, a, anchor="lm")
    text_a(im, (185 + tw(F(FB, 26), eq), 462), "0.35", F(FB, 26), GOLD,
           a * u, anchor="lm")


def _hero_state(t, A):
    """Mid-stage hero: (cx, cy, bright, alpha) or None. Enters at
    centre for S3, files itself into the storage slot for S4–S7
    (dimming as the storage multiply lands), returns to centre
    for S8–S9, fades as the formula arrives."""
    if t < A[3] + 0.3:
        return None
    a = ease((t - (A[3] + 0.3)) / 1.0)
    if t > A[9] + 1.3:
        a *= 1.0 - ease((t - (A[9] + 1.3)) / 1.3)
    if a <= 0:
        return None
    if t < A[4] + 0.4:
        return (640, 330, 1.0, a)
    u = ease((t - (A[4] + 0.4)) / 1.4) if t < A[4] + 1.8 else 1.0
    cx, cy = 640 - 150 * u, 330
    bright = 1.0
    if t > A[7]:
        bright = 1.0 - 0.5 * (ease((t - (A[7] + 0.6)) / 2.6)
                              if t < A[7] + 3.2 else 1.0)
    if t > A[8]:
        u2 = ease((t - (A[8] + 0.3)) / 1.5) if t < A[8] + 1.8 else 1.0
        cx, cy = 490 + 150 * u2, 330 - 10 * u2
    return (cx, cy, bright, a)


def _mid_stage(t):
    """S3–S10: the storage worked example (kept from the Dec 23
    build, where it carried its sentences well): the pixel filed
    at full strength with its alpha kept separate beside it, the
    multiply performed ONCE at the filing moment while the
    composites tally sits frozen at ×12, the hero's emission /
    occlusion dressing, and the over formula collapsing."""
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    _tally(im, 12)
    text_a(im, (110, 84), "The multiply, done once — in advance",
           F(FB, 32), FG, 1.0)
    f_lab = F(FB, 26)

    # --- the storage slot (S4–S7) --------------------------------
    s_a = ease((t - A[4]) / 0.8) if t > A[4] else 0.0
    s_a *= 1.0 - (ease((t - A[8]) / 1.1) if t > A[8] else 0.0)
    morph = ease((t - (A[7] + 0.6)) / 2.6) if t > A[7] + 0.6 else 0.0
    if s_a > 0:
        panel_box(dr, (340, 185, 940, 475), fill=mix(BG, PANEL, s_a),
                  edge=mix(BG, EDGE, s_a))
        gv = 0.7 - 0.35 * morph
        gtxt = "Green 0.7" if morph <= 0 else (
            "Green 0.35" if morph >= 1 else f"Green {gv:.2f}")
        for box, txt, gold in (((636, 268, 790, 326), gtxt, True),
                               ((806, 268, 916, 326), "α 0.5", False)):
            panel_box(dr, box, fill=mix(BG, (26, 26, 34), s_a),
                      edge=mix(BG, GOLD if gold else EDGE, s_a))
            text_a(im, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2),
                   txt, F(FB, 24), FG, s_a, anchor="mm")
        text_a(im, (776, 372),
               "stored side by side — kept separate" if morph < 1
               else "stored as one product",
               F(FR, 18), MUT, s_a, anchor="mm")

    # --- the hero -------------------------------------------------
    hs = _hero_state(t, A)
    if hs:
        hx, hy, hb, ha = hs
        eo = ease((t - (A[8] - 0.4)) / 0.9) if t > A[8] - 0.4 else 0.0
        eo *= 1.0 - (ease((t - (A[9] - 0.5)) / 1.4) if t > A[9] - 0.5 else 0.0)
        if eo > 0:
            _paste_c(im, _shadow_sprite(), hx, 502, eo * ha)
            pulse = 0.8 + 0.2 * math.sin(t * 3.1)
            _paste_c(im, _glow_sprite(), hx, hy, eo * ha * 0.85 * pulse)
            rays = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            rd = ImageDraw.Draw(rays)
            for i in range(12):
                ang = i * math.pi / 6 + 0.26
                r1 = 138 + 20 * math.sin(t * 2.2 + i * 1.7)
                rd.line([hx + 76 * math.cos(ang), hy + 76 * math.sin(ang),
                         hx + r1 * math.cos(ang), hy + r1 * math.sin(ang)],
                        fill=(170, 235, 255, int(165 * eo * ha)),
                        width=3)
            im.alpha_composite(rays)
        _paste_c(im, _sprite(62, hb), hx, hy, ha)
        if t >= A[8]:
            ca = ease((t - A[9]) / 0.6)
            text_a(im, (350, 470), "Emission — the light it contributes",
                   f_lab, CYAN, ca * ha, anchor="mm")
            text_a(im, (930, 470), "Occlusion — what it blocks",
                   f_lab, GOLD, ca * ha, anchor="mm")

    # --- readout chips: the filing, and its one-time price --------
    if A[6] <= t < A[8] - 2.1:
        if t < A[7]:
            _ride_chip(im, 640, 528, "Green 0.7 · α 0.5",
                       ease((t - A[6]) / 0.4))
        else:
            ca = (1.0 - ease((t - (A[8] - 3.1)) / 1.0)) if t > A[8] - 3.1 else 1.0
            gv = 0.7 - 0.35 * morph
            txt = "Green 0.35 · α 0.5" if morph >= 1 \
                else f"Green {gv:.2f} · α 0.5"
            _ride_chip(im, 640, 528, txt, ca)
    st_a = ease((t - (A[7] + 3.4)) / 0.7) if t > A[7] + 3.4 else 0.0
    st_a *= 1.0 - (ease((t - A[8]) / 1.1) if t > A[8] else 0.0)
    if st_a > 0:
        txt = "Paid once, at storage ×3"
        fnt = F(FB, 21)
        wdt = tw(fnt, txt) + 40
        box = [640 - wdt / 2, 566, 640 + wdt / 2, 614]
        panel_box(dr, box, fill=mix(BG, PANEL, st_a),
                  edge=mix(BG, GOLD, st_a))
        text_a(im, (640, 590), txt, fnt, GOLD, st_a, anchor="mm")

    # --- formula collapse (S10) ------------------------------------
    if t >= A[9]:
        veil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        veil.paste((0, 0, 0, int(105 * ease((t - A[9]) / 1.3))),
                   (0, 0, W, H))
        im.alpha_composite(veil)
        _formula(im, t, A[9])
    return im


def beat1(t):
    A = anchors(1)
    if t < A[3]:
        im = _chain_stage(t, 1)
        if A[1] <= t < A[2]:
            _s1_overlay(im, t)
        return im
    if t < A[3] + 1.1:
        return Image.blend(_chain_stage(t, 1), _mid_stage(t),
                           ease((t - A[3]) / 1.1))
    if t < A[10]:
        return _mid_stage(t)
    if t < A[10] + 0.9:
        return Image.blend(_mid_stage(t), _chain_stage(t, 2),
                           ease((t - A[10]) / 0.9))
    im = _chain_stage(t, 2)
    if t >= A[10] + 6.9:
        veil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        veil.paste((0, 0, 0, int(105 * ease((t - (A[10] + 6.9)) / 1.3))),
                   (0, 0, W, H))
        im.alpha_composite(veil)
        _band_fit(im, 640,
                  "Not an optimization on top of the algebra — the form it was written in",
                  ease((t - (A[10] + 6.9)) / 0.6), size=22)
    return im


# ==================================================================
# BEAT 2 — Filtering Is Where It Pays
# ==================================================================
_SPR2 = {}


def _sprite_source():
    """The demo sprite, straight-alpha storage (float RGBA): a warm
    red-orange disc rasterised over a BLUE background, the way real
    sprites are actually stored — the RGB and alpha transitions
    coincide at the silhouette (d 122–127), so the fully
    transparent surround stores blue at full strength, exactly the
    hidden colour that filtering later averages in."""
    if "src" in _SPR2:
        return _SPR2["src"]
    N = 256
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
    d = np.hypot(xx - 127.5, yy - 127.5)
    u = np.clip((d - 122.0) / 5.0, 0.0, 1.0)
    prof = u * u * (3 - 2 * u)          # 0 inside -> 1 outside
    a = 1.0 - prof
    shade = np.clip(1.14 - 0.34 * (d / 126.0), 0.0, 1.05)
    blue = np.array([52.0, 92.0, 255.0], np.float32)
    R = (228.0 * shade * (1 - prof) + blue[0] * prof).astype(np.float32)
    G = (72.0 * shade * (1 - prof) + blue[1] * prof).astype(np.float32)
    B = (44.0 * shade * (1 - prof) + blue[2] * prof).astype(np.float32)
    _SPR2["src"] = (R, G, B, a)
    return _SPR2["src"]


def _interp_strip(premult, wpx=460, hpx=46):
    """Interpolating between an opaque red pixel and a transparent
    blue one (colour blue, alpha 0), sampled for real: straight
    lerps the stored channels and passes through muddy purple;
    premultiplied lerps the weighted colour and fades cleanly
    through transparent red. Samples are composited over the panel
    colour, as any renderer would present them."""
    key = ("strip", premult)
    if key in _SPR2:
        return _SPR2[key]
    us = np.linspace(0.0, 1.0, wpx, dtype=np.float32)[None, :, None]
    panel = np.array(PANEL, np.float32)[None, None, :]
    red = np.array([228, 72, 44], np.float32)[None, None, :]
    blue = np.array([52, 92, 255], np.float32)[None, None, :]
    a = 1.0 - us
    if premult:
        col = np.repeat(red, wpx, axis=1)
    else:
        col = red * (1.0 - us) + blue * us
    disp = col * a + panel * (1.0 - a)
    strip = np.repeat(disp, hpx, axis=0).astype(np.uint8)
    img = Image.fromarray(strip, "RGB").convert("RGBA")
    _SPR2[key] = img
    return img


def _rzf(arr, size):
    """One float channel resampled to size×size (PIL BILINEAR on a
    mode-F image — the fleet's established float resample)."""
    fi = Image.fromarray(arr.astype(np.float32), "F")
    return np.asarray(fi.resize((size, size), Image.BILINEAR),
                      dtype=np.float32)


_CHAIN_SIZES = [240, 168, 118, 82, 58]


def _chain(premult):
    """The staged shrink, CHAINED: each stage is a real resample
    of the PREVIOUS stage's output, the way real minification
    chains accumulate the damage (the word for that chain is
    never used on screen — Ep96 owns it). Straight: the stored
    channels are resampled independently, so the hidden blue
    averages further in at every stage. Premultiplied: the
    weighted channels and alpha are resampled, and the display
    form divides back — the transparent surround contributes
    exactly nothing at any stage. Returns a list of
    (size, display image, display arrays (R, G, B, A) floats,
    with A in 0..1)."""
    key = ("chain", premult)
    if key in _SPR2:
        return _SPR2[key]
    R, G, B, A = _sprite_source()
    cur = (R * A, G * A, B * A, A) if premult else (R, G, B, A)
    stages = []
    for s in _CHAIN_SIZES:
        cur = tuple(_rzf(C, s) for C in cur)
        if premult:
            Rp, Gp, Bp, Ap = cur
            Apc = np.clip(Ap, 0.0, 1.0)
            safe = np.where(Apc > 1e-4, Apc, 1.0)
            disp = tuple(
                np.where(Apc > 1e-4, np.clip(Cp / safe, 0, 255), 0)
                for Cp in (Rp, Gp, Bp)) + (Apc,)
        else:
            disp = (cur[0], cur[1], cur[2], np.clip(cur[3], 0.0, 1.0))
        img = Image.fromarray(np.dstack(
            [disp[0], disp[1], disp[2], disp[3] * 255]).astype(np.uint8),
            "RGBA")
        stages.append((s, img, disp))
    _SPR2[key] = stages
    return stages


def _stored_view(premult):
    """The diagnostic reveal: the sprite's STORED RGB with alpha
    forced fully opaque, at rest size. Straight: the warm disc
    sits in the full-strength blue field that was there all
    along. Premultiplied: the surround is black — the stored
    colour there is exactly zero. The same arrays, alpha
    overridden; nothing is painted in."""
    key = ("stored", premult)
    if key in _SPR2:
        return _SPR2[key]
    R, G, B, A = _sprite_source()
    if premult:
        chans = [_rzf(C * A, 240) for C in (R, G, B)]
    else:
        chans = [_rzf(C, 240) for C in (R, G, B)]
    img = Image.fromarray(np.dstack(
        chans + [np.full((240, 240), 255.0, np.float32)]
        ).astype(np.uint8), "RGBA")
    _SPR2[key] = img
    return img


def _kernel_mean_row(premult, c, row=64):
    """The true bilinear-kernel mean of the stored source arrays
    at source centre c along `row` (float RGBA: RGB 0..255,
    A 0..1, display form). This is the same computation the
    chained resample performs at its grid centres — PIL's
    separable triangle kernel, support = the resample scale —
    verified identical to the 2-D resample offline; the zoom
    band slows it down and magnifies it. Premultiplied: the
    weighted channels are averaged and divided back by the
    averaged alpha, so zero-colour texels contribute nothing."""
    R, G, B, A = _sprite_source()
    scale = 256 / 62.0
    xs = np.arange(256, dtype=np.float64)
    wx = np.maximum(0.0, 1.0 - np.abs(xs - c) / scale)
    wx /= wx.sum()
    ys = np.arange(256, dtype=np.float64)
    wy = np.maximum(0.0, 1.0 - np.abs(ys - row) / scale)
    wy /= wy.sum()
    ap = float(wy @ A.astype(np.float64) @ wx)
    out = []
    for C in (R, G, B):
        src = C.astype(np.float64) * (A.astype(np.float64)
                                      if premult else 1.0)
        v = float(wy @ src @ wx)
        if premult:
            v = v / ap if ap > 1e-4 else 0.0
        out.append(v)
    return out[0], out[1], out[2], ap


_ZOOM_ROW = 64
_ZOOM_X0 = 10
_ZOOM_N = 13


def _zoom_band(im, cx, top, premult, a, sweep_c, highlight):
    """The sprite's edge, magnified: 13 stored texels of source
    row 64 (stored colour as the fill, alpha printed under
    each), a bilinear kernel footprint sweeping across them,
    and the output texel the kernel actually produces — the
    true kernel mean of _kernel_mean_row, composited over the
    panel as any renderer would present it."""
    if a <= 0:
        return
    R, G, B, A = _sprite_source()
    row = _ZOOM_ROW
    bx = cx - 250
    pitch, bw, bh = 33, 32, 46
    ty = top + 6
    dr = ImageDraw.Draw(im)
    for i in range(_ZOOM_N):
        sx = _ZOOM_X0 + i
        av = float(A[row, sx])
        if premult:
            col = tuple(int(round(float(C[row, sx]) * av))
                        for C in (R, G, B))
        else:
            col = tuple(int(round(float(C[row, sx])))
                        for C in (R, G, B))
        x = bx + 4 + i * pitch
        dr.rectangle([x, ty, x + bw, ty + bh], fill=mix(PANEL, col, a),
                     outline=mix(BG, EDGE, a), width=1)
        text_a(im, (x + bw / 2, ty + bh + 13), f"{av:.2f}", F(FR, 12),
               MUT, a, anchor="mm")
        if highlight is not None and i == highlight[0]:
            dr.rounded_rectangle([x - 3, ty - 3, x + bw + 3, ty + bh + 3],
                                 6, outline=mix(BG, GOLD, a * highlight[1]),
                                 width=3)
    if sweep_c is not None:
        fcx = bx + 4 + (sweep_c - _ZOOM_X0) * pitch + bw / 2
        fw = (256 / 62.0) * pitch
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).rounded_rectangle(
            [fcx - fw / 2, ty - 5, fcx + fw / 2, ty + bh + 5], 10,
            outline=(255, 214, 90, int(200 * a)), width=3)
        im.alpha_composite(ov)
        r, g, b, av = _kernel_mean_row(premult, sweep_c)
        disp = tuple(int(round(cc * av + PANEL[k] * (1 - av)))
                     for k, cc in enumerate((r, g, b)))
        ox = bx + 446
        text_a(im, (ox - 16, ty + bh / 2), "=", F(FB, 24), FG, a,
               anchor="mm")
        dr = ImageDraw.Draw(im)
        dr.rectangle([ox, ty, ox + 44, ty + bh], fill=mix(PANEL, disp, a),
                     outline=mix(BG, GOLD, a), width=2)
        text_a(im, (ox + 22, ty + bh + 13), "out", F(FR, 12), MUT, a,
               anchor="mm")


def _edge_text(premult):
    """A real fringe texel of the final 58 px stage: the first
    texel on the centre row whose alpha sits in [0.25, 0.75],
    composited over the panel colour exactly as rendered."""
    s, _img, (R, G, B, A) = _chain(premult)[-1]
    row = s // 2
    for x in range(s):
        av = float(A[row, x])
        if 0.25 <= av <= 0.75:
            rgb = tuple(int(round(float(C[row, x]) * av
                                  + PANEL[i] * (1 - av)))
                        for i, C in enumerate((R, G, B)))
            return f"Edge texel ({rgb[0]}, {rgb[1]}, {rgb[2]})"
    return None


def _strip_text(premult):
    px = _interp_strip(premult).getpixel((230, 23))
    return f"Strip midpoint ({px[0]}, {px[1]}, {px[2]})"


def _filter_panel(im, box, premult, t, A, a):
    """One panel of the filtering demo (Dec 23, 2026 rework v2):
    the sprite at rest, the stored-data reveal, the zoomed
    kernel band, the chained shrink, and the interpolation
    strip — all computed for real from the stored arrays."""
    if a <= 0:
        return
    dr = ImageDraw.Draw(im)
    panel_box(dr, box, fill=mix(BG, PANEL, a), edge=mix(BG, EDGE, a))
    x0, y0, x1, y1 = box
    cx = (x0 + x1) / 2
    stages = _chain(premult)
    if not premult:
        # Dec 24, 2026 trim: absolutes converted to anchor-relative
        # (old A[3]=22.74 / A[4]=30.65); step spacing compressed
        # 2.3 -> 1.8 s so the shrink fits the shorter new S5.
        reveal_w, sweep_w = (A[2], A[3]), (A[3] + 1.3, A[4] - 0.4)
        steps = (A[4] + 0.7, A[4] + 2.5, A[4] + 4.3, A[4] + 6.1)
        edge_at, strip_at, hl_from = A[4] + 6.6, A[5], A[5]
        band_from = A[1] + 1.2
    else:
        # Dec 24, 2026 trim: absolutes (old 57.6 = old A[8]) made
        # anchor-relative to new A[7]; steps compressed likewise.
        reveal_w, sweep_w = (A[7], A[7] + 3.0), (A[7] + 3.0, A[7] + 5.4)
        steps = (A[7] + 5.7, A[7] + 6.8, A[7] + 7.9, A[7] + 9.0)
        edge_at, strip_at, hl_from = A[7] + 9.4, None, None
        band_from = A[6] + 0.9

    # --- interpolation strip (kept from the Dec 23 build) --------
    strip = _interp_strip(premult)
    if a < 0.999:
        base = Image.new("RGBA", strip.size, PANEL + (255,))
        strip = Image.blend(base, strip, a)
    im.alpha_composite(strip, (int(cx - 230), y0 + 366))
    ImageDraw.Draw(im).rounded_rectangle(
        [cx - 230, y0 + 366, cx + 230, y0 + 412], 6,
        outline=mix(BG, EDGE, a), width=1)

    # --- the sprite: reveal crossfade, then the chained shrink ---
    w0, w1 = reveal_w
    ru = 0.0
    if t > w0:
        ru = min(ease((t - w0) / 0.9),
                 1.0 - (ease((t - (w1 - 0.9)) / 0.9) if t > w1 - 0.9
                        else 0.0))

    def paste_stage(i, sc):
        if sc <= 0:
            return
        img_i = stages[i][1]
        if ru > 0 and i == 0:
            img_i = Image.blend(img_i, _stored_view(premult), ru)
        if sc < 0.999 or a < 0.999:
            img_i = img_i.copy()
            img_i.putalpha(img_i.split()[3].point(
                lambda v: int(v * sc * a)))
        sz = stages[i][0]
        im.alpha_composite(img_i, (int(cx - sz / 2),
                                   int(y0 + 128 - sz / 2)))

    si = sum(1 for s in steps if t >= s)
    cf = None
    for j, s in enumerate(steps):
        if s <= t < s + 0.45:
            cf = (j, (t - s) / 0.45)
    if cf is None:
        paste_stage(si, 1.0)
    else:
        paste_stage(cf[0], 1.0 - cf[1])
        paste_stage(cf[0] + 1, cf[1])

    # --- the stored-data reveal label ------------------------------
    if ru > 0:
        txt = "Stored color — alpha ignored"
        fnt = F(FR, 17)
        wdt = tw(fnt, txt) + 28
        box2 = [x1 - 14 - wdt, y0 + 14, x1 - 14, y0 + 48]
        dr = ImageDraw.Draw(im)
        panel_box(dr, box2, fill=mix(BG, (26, 26, 34), ru * a),
                  edge=mix(BG, GOLD, ru * a))
        text_a(im, ((box2[0] + box2[2]) / 2, (box2[1] + box2[3]) / 2),
               txt, fnt, FG, ru * a, anchor="mm")

    # --- the zoomed kernel band ------------------------------------
    band_a = a * (ease((t - band_from) / 0.8) if t > band_from else 0.0)
    if band_a > 0:
        sc = None
        sw0, sw1 = sweep_w
        if t >= sw0:
            sc = 12.5 + 8.5 * (ease((t - sw0) / (sw1 - sw0))
                               if t < sw1 else 1.0)
        hl = None
        if hl_from is not None and t >= hl_from:
            hl = (10, 0.65 + 0.35 * math.sin(t * 4.0))
        _zoom_band(im, cx, y0 + 262, premult, band_a, sc, hl)

    # --- sampled readouts -------------------------------------------
    ro = None
    if not premult and edge_at <= t < strip_at:
        ro = _edge_text(premult)
    elif not premult and t >= strip_at:
        ro = _strip_text(premult)
    elif premult and t >= edge_at:
        ro = _edge_text(premult)
    if ro:
        text_a(im, (cx, y0 + 436), ro, F(FR, 20), MUT, a, anchor="mm")


def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Filtering is where it pays", f_big, FG,
           ease(t / 0.8))
    _filter_panel(im, (70, 140, 620, 600), False, t, A,
                  ease((t - A[1]) / 0.8) if t > A[1] else 0.0)
    sa = ease((t - A[4]) / 0.6) if t > A[4] else 0.0
    text_a(im, (345, 622), "Straight alpha — the invisible red bleeds in",
           f_sm, RED, sa, anchor="mm")
    text_a(im, (345, 650), "Shrink it, and the sprite grows a halo",
           f_sm, MUT, sa, anchor="mm")
    _filter_panel(im, (660, 140, 1210, 600), True, t, A,
                  ease((t - A[6]) / 0.8) if t > A[6] else 0.0)
    pa = ease((t - A[7]) / 0.6) if t > A[7] else 0.0
    text_a(im, (935, 622), "Premultiplied — the average stays honest",
           f_sm, GREEN, pa, anchor="mm")
    text_a(im, (935, 650), "A transparent pixel contributes exactly nothing",
           f_sm, MUT, pa, anchor="mm")
    if t >= A[8]:
        _band_fit(im, 682, "A second fringe story — same symptom, different cause",
                  ease((t - A[8]) / 0.6), size=23)
    return im


# ==================================================================
# BEAT 3 — Light That Occludes Nothing
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[7]:
        text_a(im, (110, 84), "Color with an alpha of zero", f_big, FG,
               ease(t / 0.8))
        _pixel_card(im, dr, (330, 180, 950, 420), "One pixel",
                    ["Color — real, stored", "Alpha 0.0",
                     "Emits light, blocks nothing"],
                    ease((t - A[1]) / 0.7))
        if t >= A[2]:
            text_a(im, (W / 2, 480), "Straight alpha calls it a contradiction — and discards it",
                   f_lab, RED, ease((t - A[2]) / 0.6), anchor="mm")
        if t >= A[3]:
            text_a(im, (W / 2, 530), "Premultiplied, it is perfectly precise",
                   f_lab, GREEN, ease((t - A[3]) / 0.6), anchor="mm")
        words = ["A candle flame.", "A lens flare.", "A glow."]
        for i, wtxt in enumerate(words):
            tt = A[4] + i * max(0.4, (A[7] - A[4]) / 3.2)
            a = ease((t - tt) / 0.5)
            if a > 0:
                text_a(im, (290 + i * 260, 610), wtxt, f_lab, GOLD, a,
                       anchor="mm")
        return im
    pr = _plate("plate-flame.mp4", tail_from=0.0)
    im.paste(pr.frame(_pingpong(t - A[7], 0.45)).convert("RGBA"), (0, 0))
    dr = ImageDraw.Draw(im)
    _paste_top_band(im, ease((t - A[7]) / 0.8))
    text_a(im, (110, 84), "A flame, stored in a file", f_big, FG,
           ease((t - A[7]) / 0.8))
    wex = word_onset(3, 7, "OpenEXR")
    if t >= wex:
        _chip(im, dr, (730, 96, 1180, 184), "OpenEXR",
              "Premultiplied by the format's own convention",
              ease((t - wex) / 0.6))
    if t >= A[9]:
        _paste_band(im, ease((t - A[9]) / 0.6))
        _band_fit(im, 610, "In float, values in the thousands sit on an alpha of zero — a loaded leak",
                  ease((t - A[9]) / 0.6))
    if t >= A[10]:
        _chip(im, dr, (760, 470, 1180, 558), "In float: close to mandatory", "",
              ease((t - A[10]) / 0.6))
    return im


# ==================================================================
# BEAT 4 — The Price, and the Label That Matters
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[4]:
        text_a(im, (110, 84), "The price: precision at low alpha", f_big, FG,
               ease(t / 0.8))
        # a fine ramp squeezed into a few coarse steps
        for i in range(24):
            v = int(30 + 200 * i / 23)
            dr.rectangle([180 + i * 38, 300, 180 + (i + 1) * 38 - 3, 380],
                         fill=(v, v, v))
        text_a(im, (180, 262), "Full range — many steps", f_sm, MUT, 1.0)
        u = ease((t - A[1]) / 1.2) if t >= A[1] else 0.0
        if u > 0:
            steps = max(2, int(24 - 19 * u))
            for i in range(steps):
                v = int(30 + 200 * i / max(1, steps - 1))
                wdt = 912 / steps
                dr.rectangle([180 + i * wdt, 440, 180 + (i + 1) * wdt - 3, 520],
                             fill=(v, v, v))
            text_a(im, (180, 552), "Through a small alpha — few steps, and the coarseness shows",
                   f_sm, RED, u)
        if t >= A[2]:
            text_a(im, (W / 2, 640), "Divide by alpha to get it back — at alpha zero, the color is gone",
                   f_lab, FG, ease((t - A[2]) / 0.6), anchor="mm")
        return im
    text_a(im, (110, 84), "The formats split — and neither announces which",
           f_big, FG, ease((t - A[4]) / 0.8))
    _chip(im, dr, (150, 200, 590, 300), "PNG", "Stores straight alpha",
          ease((t - A[4]) / 0.6))
    _chip(im, dr, (690, 200, 1130, 300), "OpenEXR", "Stores premultiplied",
          ease((t - A[4] - 0.3) / 0.6))
    if t >= A[5]:
        # confused twice: too dark / washed out
        dr.rounded_rectangle([150, 360, 590, 560], 12, fill=(52, 40, 30),
                             outline=EDGE, width=2)
        text_a(im, (370, 590), "Twice-multiplied — too dark", f_sm, FG,
               ease((t - A[5]) / 0.6), anchor="mm")
        dr.rounded_rectangle([690, 360, 1130, 560], 12, fill=(150, 148, 140),
                             outline=EDGE, width=2)
        text_a(im, (910, 590), "Never-multiplied — washed out", f_sm,
               (30, 30, 34), ease((t - A[5]) / 0.6), anchor="mm")
    if t >= A[7]:
        _band_fit(im, 664, "Color with no occlusion at all — the door to additive effects",
                  ease((t - A[7]) / 0.6), size=24)
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
