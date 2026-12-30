"""Animated programmatic clips for Episode 16 — What is
VK_EXT_swapchain_colorspace? (1280x720).

Created Dec 4, 2026, from the owner-approved script draft of Dec 3,
2026. Four beats, one animated diagram each, rendered at FULL segment
length (no looping in the build), 30 fps true unique frames, timed
from the ASR sentence anchors in timings.json:

  Beat 1 — a finished swapchain image travels from an APPLICATION
  block to a PRESENTATION ENGINE / DISPLAY block with a declaration
  tag clipped to it; the tag's two halves light as named (format —
  how the bits are stored | color space — what the values mean, the
  second unfolding into primaries / white point / transfer function);
  a conversion gear between the blocks is greyed and crossed through;
  a callback inset mirrors the Ep8 sRGB texture tag on the input side
  against this tag on the output side.
  Beat 2 — a menu board of declaration tags clipped onto the same
  swapchain image, groups sliding in as the narration tours them,
  each tag printed with its real enum spelling; the extended sRGB
  linear tag stretches a value axis below 0 and above 1; the
  pass-through tag is printed blank.
  Beat 3 — one finished frame; the HDR10 ST2084 tag, then the HDR10
  HLG tag, clipped on in turn, the display's decoded picture
  re-rendering to match and the tag fields lighting as named; the
  view pulls back to the upstream pipeline (render in linear, tone
  map, encode, scale) lighting step by step with the declaration
  stamped LAST; the failure case closes it: the tag says PQ, the
  upstream steps stay dark, and the display decodes a washed-out
  picture, stamped "Exactly as instructed".
  Beat 4 — the application queries the surface
  (vkGetPhysicalDeviceSurfaceFormatsKHR) and a list of (format,
  colorSpace) pairs comes back; the same VK_FORMAT_B8G8R8A8_UNORM row
  repeats with different color spaces; below, the display path chain
  (GPU, driver, compositor, cable, panel) — swapping the panel for an
  HDR television makes the HDR10 rows appear; the mastering-display
  metadata travels as a separate envelope (VK_EXT_hdr_metadata),
  never merging with the tag.

All text is white / light grey (series rule, Nov 29, 2026: no orange
text inside episodes); color is carried by diagram elements only.
PIL + numpy + stdlib only (the Mac build must run this).

Beat 1 phase 1 reworked Dec 14, 2026: the flat travel diagram
(and the Dec 13, 2026 Numbers Fly token variant) was replaced
by two generated cinematic plates (clips/beat1-plate-opening.mp4
and clips/beat1-plate-stream.mp4, Ep1 register) with the
programmatic overlays — headline, declaration tag stamp, dial
locks — drawn on top. Phases 2-3 unchanged.

Dec 19, 2026 (owner review fixes): beat 1's stream-plate tail
no longer loops — the plate plays through once and HOLDS its
final, fully snapped HDR frame for the rest of the phase (the
7.5-10.0 s crossfade loop read as repetitive / pulsing). Beats
2 and 3 composite their unchanged panels over the grading-suite
plates (opening plate under beat 2, stream plate under beat 3,
each slowed to span the beat, darkened, with a feathered dark
backing behind the panels) instead of the flat background —
the diagram content, wording and timing cues are unchanged.

Dec 28, 2026 (HDR cinematic redo pass): beat 1's tag diagram
gains the _SRGB slide fix — the Transfer function field is
dual-fed (a feed line from the format half joins the color-space
half's feed) and a slide line under the tag states the _SRGB
exception; beat 4 is re-based on the suite plate via suite_base()
(it was still on the flat background); beats 2 and 3's beat-start
headlines are gated with hdr_gate() (M1, Dec 27 text patterns).
Narration, audio, subtitles, timings and cards unchanged.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (12, 12, 16); FG = (240, 240, 235); MUT = (172, 172, 168)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255); MAG = (240, 90, 200)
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
TAIL_PAD = {1: 0.34, 2: 0.32, 3: 0.36}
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

def paste_alpha(im, layer, x, y, alpha):
    if alpha <= 0.01: return
    if alpha < 0.999:
        layer = layer.copy()
        layer.putalpha(layer.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(layer, (int(x), int(y)))

def tw(font, text):
    return _scratch.textlength(text, font=font)

def fit_font(text, path, start, maxw, min_size=13):
    s = start
    while s > min_size and tw(F(path, s), text) > maxw:
        s -= 1
    return F(path, s)

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate(). (M1, text-fix
# patterns Dec 27, 2026; added Dec 28, 2026.)
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

# ------------------------------------------------------------------
# A small synthetic "picture": sky gradient, sun, hills — as an array
# (the finished frame the swapchain carries).
def make_picture(w=264, h=176, flat=False):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    sky = np.zeros((h, w, 3), np.float32)
    t = yy / h
    sky[..., 0] = 0.35 + 0.30 * (1 - t); sky[..., 1] = 0.55 + 0.18 * (1 - t)
    sky[..., 2] = 0.85 - 0.25 * t
    sun = (xx - w * 0.72) ** 2 + (yy - h * 0.30) ** 2 < (h * 0.13) ** 2
    sky[sun] = (1.0, 0.85, 0.45)
    hill = yy > h * (0.62 + 0.13 * np.sin(xx / w * 5.0))
    sky[hill] = (0.16, 0.35, 0.18)
    hill2 = yy > h * (0.78 + 0.08 * np.sin(xx / w * 3.0 + 1.7))
    sky[hill2] = (0.10, 0.24, 0.12)
    if flat:  # washed out / never encoded: compress toward mid grey
        sky = 0.5 + (sky - 0.5) * 0.30
        sky = sky * 0.80 + 0.14
    return sky

def grade_arr(a, sat=1.28, warm=0.05):
    s = a * a * (3 - 2 * a)
    a = 0.55 * a + 0.45 * s
    lum = (a @ np.array([0.2126, 0.7152, 0.0722]))[..., None]
    a = lum + (a - lum) * sat
    a[..., 0] += warm * (1 - lum[..., 0]); a[..., 2] += 0.03 * lum[..., 0]
    return np.clip(a, 0, 1)

def arr_to_img(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), "RGB")

PIC = make_picture()
PIC_FLAT = make_picture(flat=True)
PIC_PQ = grade_arr(PIC.copy(), sat=1.35, warm=0.07)
PIC_HLG = grade_arr(PIC.copy(), sat=1.15, warm=0.02)

def pic_layer(w, h, kind):
    a = {"raw": PIC, "flat": PIC_FLAT, "pq": PIC_PQ, "hlg": PIC_HLG}[kind]
    return arr_to_img(a).resize((w, h), Image.BILINEAR).convert("RGBA")

def ease_out_back(u):
    u = clamp(u)
    c = 1.70158
    return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2

def gear(dr, cx, cy, r, fill, rot=0.0):
    """A simple gear: 8 teeth + hub, rotated by `rot` radians."""
    pts = []
    for i in range(8):
        a0 = rot + i * math.pi / 4
        for da, rr in ((-0.16, r * 0.78), (-0.16, r), (0.16, r), (0.16, r * 0.78)):
            pts.append((cx + rr * math.cos(a0 + da), cy + rr * math.sin(a0 + da)))
    dr.polygon(pts, fill=fill)
    dr.ellipse([cx - r * 0.34, cy - r * 0.34, cx + r * 0.34, cy + r * 0.34],
               fill=BG)
    dr.ellipse([cx - r * 0.16, cy - r * 0.16, cx + r * 0.16, cy + r * 0.16],
               fill=fill)

def tag_shape(dr, box, fill, edge, notch=16):
    """A declaration tag: rounded rect with a punched hole at the left."""
    dr.rounded_rectangle(box, 10, fill=fill, outline=edge, width=2)
    cx, cy = box[0] + notch + 4, (box[1] + box[3]) / 2
    dr.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=BG, outline=edge, width=2)

# ------------------------------------------------------------------
# Generated cinematic plates for beat 1 (Dec 14, 2026 rework): two
# 10 s, 24 fps generated clips in clips/ carry phase 1 — the render
# resolving on a workstation monitor (opening), then the image
# dissolving into a digit stream, flying to a reference display and
# re-forming (stream). Programmatic overlays (headline, declaration
# tag, dial locks) are drawn on top of the plate frames. Frames are
# pulled from ffmpeg over a rawvideo pipe — PIL + numpy + stdlib
# only, so the Mac build runs this unchanged.
class PlateReader:
    """Sequential frame source for one plate clip.

    The render loop asks for frames in increasing source-time order,
    so frames are streamed from an ffmpeg rawvideo pipe and only ever
    read forward. From `tail_from` seconds on, every frame read is
    also cached in memory: the stream plate's tail is looped with
    crossfades, which jumps back inside that window, and the cache
    serves those jumps (a pipe cannot rewind). Asking for a time
    before the stream head, outside the cache, restarts the pipe.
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
    feathering out by y=675. Keeps the headline and subline legible
    over the bright plate (the reference display fills the lower
    frame in the stream plate's second half)."""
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


def _suite_backing():
    """Feathered dark backing for the beats 2-3 suite composite
    (Dec 19, 2026): a soft-edged dark field over the central panel
    area, so the menu / pipeline panels and every line of text stay
    fully readable while the grading-suite environment reads
    around the margins — beat 1's gradient-band treatment, widened
    into a panel backing."""
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rectangle([24, 30, W - 24, H - 24], fill=118)
    return mask.filter(ImageFilter.GaussianBlur(28))


SUITE_BACKING = _suite_backing()


def suite_base(plate_name, t, span):
    """One grading-suite environment frame for beats 2/3: the plate
    played once, slowed to span the whole beat, darkened to 55%,
    with the feathered backing composited over it. The beat
    functions draw their (unchanged) panels and text on top of the
    returned image."""
    src = _plate(plate_name).frame(min(t * 10.0 / span, 9.99))
    arr = np.asarray(src.convert("RGB")).astype(np.float32) * 0.55
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8),
                         "RGB").convert("RGBA")
    black = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    black.putalpha(SUITE_BACKING)
    im.alpha_composite(black, (0, 0))
    return im


# ==================================================================
# BEAT 1 — A label, not a conversion
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 31); f_tag = F(FB, 22)

    # extension name chip, from the declaration sentence on
    if t >= A[5]:
        a = ease((t - A[5]) / 0.7)
        text_a(im, (W / 2, 74), "VK_EXT_swapchain_colorspace", F(FB, 27), FG, a, anchor="mm")

    if t < A[6]:
        # ---- Cinematic plates (Dec 14, 2026 rework) ----
        # Two generated plates carry the phase, in the Ep1 register:
        # the opening plate (an HDR render resolving on a workstation
        # monitor) is slowed to fill the run-up to "Pixels are just
        # numbers"; the stream plate then plays the dissolve, the
        # flight and the re-form, and holds its final, fully snapped
        # frame for the settled tail. The declaration tag stamps
        # onto the desk beneath the reference display as the picture
        # snaps to full grade, and the three dials lock beside it.
        # (Supersedes the Numbers Fly token diagram of Dec 13, 2026 —
        # owner: "still pretty damn ugly" next to Ep1's generated
        # sequences — and, before it, the Concept A travel diagram.)
        if t < A[2]:
            base = _plate("beat1-plate-opening.mp4").frame(
                t * (10.0 / A[2]))
        else:
            # Play the stream plate through once; when it reaches
            # the fully snapped HDR frame at its end, HOLD that
            # settled frame for the rest of the phase (owner fix,
            # Dec 19, 2026: the previous 7.5-10.0 s tail loop with
            # 0.8 s crossfades on a 1.7 s period read as repetitive
            # / pulsing). PlateReader.frame clamps to the plate's
            # last frame, so frame(s) past the end IS the hold.
            base = _plate("beat1-plate-stream.mp4").frame(t - A[2])
        im.paste(base.convert("RGBA"), (0, 0))
        # soft dark band so the headline/subline stay legible over
        # the bright display picture; fades in with the headline
        ha = ease((t - A[2]) / 0.7) if t >= A[2] else 0.0
        if ha > 0:
            paste_alpha(im, BAND, 0, 0, ha)
        if t >= A[2]:
            text_a(im, (W / 2, 560),
                   "Pixels are just numbers — the meaning travels with the image",
                   f_lab, FG, ha, anchor="mm")
        if t >= A[4]:
            a = ease((t - A[4]) / 0.7)
            text_a(im, (W / 2, 606), "In Vulkan, as a declaration",
                   f_sm, MUT, a, anchor="mm")
        # ---- the declaration tag stamps onto the desk (dark band
        # beneath the reference display, measured off the plate:
        # y 645-715 runs at ~1/6 the display's brightness), timed to
        # the grade snap; the three dials lock beside it ----
        T_STAMP = 26.4
        T_HIT = 26.68
        if t >= T_STAMP:
            if t < T_HIT:
                u = clamp((t - T_STAMP) / 0.28)
                yoff = -74 * (1 - u * u)
            else:
                tau = t - T_HIT
                yoff = 5 * math.sin(tau * 16) * math.exp(-tau * 5.5) \
                    if tau < 0.8 else 0.0
            tb = (452, 654 + yoff, 610, 694 + yoff)
            tag_shape(dr, tb, (34, 34, 44), GOLD)
            if t >= T_HIT:
                text_a(im, (548, 674 + yoff), "declaration",
                       f_sm, FG, clamp((t - T_HIT) / 0.15), anchor="mm")
            if 0 <= t - T_HIT < 0.6:   # impact ring
                tau = t - T_HIT
                lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                ld = ImageDraw.Draw(lay)
                r = 6 + tau * 46
                ld.rounded_rectangle([tb[0] - r * 0.4, tb[1] - r * 0.4,
                                      tb[2] + r * 0.4, tb[3] + r * 0.4],
                                     12, outline=GOLD + (255,), width=2)
                paste_alpha(im, lay, 0, 0, (1 - tau / 0.6) * 0.75)
        # dials fade in on the desk from 26.3, still guessing, then
        # lock one by one at 26.9 / 27.2 / 27.5 as the grade snaps
        if t >= 26.3:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            dial_lab = ["primaries", "White point", "transfer"]
            dial_tgt = [-0.7, 0.35, 1.05]
            for i, lab in enumerate(dial_lab):
                cx, cy = 690 + i * 72, 671
                lock_t = 26.9 + i * 0.3
                if t < lock_t:
                    ang = -1.2 + i * 0.45 + math.sin(t * 2.1 + i * 1.3) * 0.38
                    edge = EDGE
                else:
                    u = clamp((t - lock_t) / 0.45)
                    start = -1.2 + i * 0.45 \
                        + math.sin(lock_t * 2.1 + i * 1.3) * 0.38
                    ang = start + (dial_tgt[i] - start) * ease_out_back(u)
                    edge = mix(GREEN, EDGE, clamp((t - lock_t - 0.1) / 0.5)) \
                        if t - lock_t < 0.6 else EDGE
                ld.ellipse([cx - 17, cy - 17, cx + 17, cy + 17],
                           outline=edge, width=2)
                ld.line([(cx, cy),
                         (cx + 13 * math.cos(ang), cy + 13 * math.sin(ang))],
                        fill=FG, width=2)
                text_a(lay, (cx, cy + 27), lab, F(FR, 13), MUT, anchor="mm")
            paste_alpha(im, lay, 0, 0, clamp((t - 26.3) / 0.6))
        # extension-name chip: drawn on the blank canvas before this
        # branch, but the plate covered it — draw it again on top
        if t >= A[5]:
            a = ease((t - A[5]) / 0.7)
            text_a(im, (W / 2, 74), "VK_EXT_swapchain_colorspace",
                   F(FB, 27), FG, a, anchor="mm")
    elif t < A[11]:
        # ---- parked centre: the surface format tag, enlarged ----
        a_in = ease((t - A[6]) / 0.6)
        paste_alpha(im, pic_layer(170, 113, "pq"), 555, 150, a_in)
        dr.rounded_rectangle([552, 147, 725, 266], 6, outline=FG, width=2)
        text_a(im, (640, 128), "The swapchain image", f_sm, MUT, a_in, anchor="mm")
        # the tag: two halves
        fmt_lit = t >= A[7]; cs_lit = t >= A[8]
        tb = (240, 330, 1040, 420)
        tag_shape(dr, tb, (26, 26, 34), GOLD)
        dr.line([640, tb[1] + 8, 640, tb[3] - 8], fill=EDGE, width=2)
        text_a(im, (440, 356), "format", f_tag, FG, anchor="mm")
        text_a(im, (440, 388), "How the bits are stored", f_sm,
               FG if fmt_lit else MUT, anchor="mm")
        text_a(im, (840, 356), "Color space", f_tag, FG, anchor="mm")
        text_a(im, (840, 388), "What the values mean", f_sm,
               FG if cs_lit else MUT, anchor="mm")
        if fmt_lit:
            hl = (250, 340, 630, 410)
            dr.rounded_rectangle(hl, 8, outline=CYAN, width=3)
        if cs_lit:
            hl = (650, 340, 1030, 410)
            dr.rounded_rectangle(hl, 8, outline=GREEN, width=3)
            # the three fields unfold
            fields = ["primaries", "White point", "Transfer function"]
            for i, fd in enumerate(fields):
                fa = ease((t - A[8] - i * 0.55) / 0.6) if t >= A[8] + i * 0.55 else 0.0
                if fa <= 0: continue
                bx = 250 + i * 270
                if i == 2:
                    # DUAL FEED (_SRGB slide fix, Dec 28, 2026): the
                    # Transfer function field is fed from BOTH halves
                    # of the tag — VK_FORMAT_*_SRGB carries the sRGB
                    # transfer curve in the format itself, so the
                    # clean format/color-space split has this one
                    # exception. A second feed line runs from the
                    # format half's centre (440, 422) and joins the
                    # color-space half's existing feed at its midpoint
                    # (915, 436); it lights with the field itself,
                    # i.e. once both halves have been named (format
                    # at A[7], color space at A[8]).
                    feed_col = mix(BG, CYAN, fa)
                    dr.line([(440, 422), (bx + 125, 436)],
                            fill=feed_col, width=3)
                    dr.ellipse([bx + 121, 432, bx + 129, 440],
                               fill=feed_col)
                panel_box(dr, (bx, 452, bx + 250, 508), fill=(26, 26, 34))
                text_a(im, (bx + 125, 480), fd,
                       fit_font(fd, FB, 26, 226), FG, fa, anchor="mm")
                arrow(dr, (bx + 125, 422), (bx + 125, 450), MUT, 2, 7)
            # _SRGB slide line (Dec 28, 2026): lands under the tag
            # (below the field boxes, clear of the crossed gear that
            # arrives at A[9]) with the Transfer function field.
            if t >= A[8] + 1.1:
                sa = ease((t - A[8] - 1.1) / 0.6)
                text_a(im, (W / 2, 534),
                       "_SRGB formats are the exception: the transfer curve rides in the format itself.",
                       fit_font("_SRGB formats are the exception: the transfer curve rides in the format itself.",
                                FR, 21, 1100), FG, sa, anchor="mm")
        text_a(im, (W / 2, 300), "VkSurfaceFormatKHR { format, colorSpace }",
               fit_font("VkSurfaceFormatKHR { format, colorSpace }", FR, 23, 700),
               MUT, a_in, anchor="mm")
        # ---- the crossed-out conversion gear (sentence 10) ----
        if t >= A[9]:
            ga = ease((t - A[9]) / 0.6)
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            gd = ImageDraw.Draw(layer)
            gear(gd, 640, 596, 40, mix(BG, (110, 110, 118), ga), rot=0.4)
            gd.line([596, 552, 684, 640], fill=RED + (255,), width=7)
            gd.line([596, 640, 684, 552], fill=RED + (255,), width=7)
            paste_alpha(im, layer, 0, 0, ga)
            text_a(im, (W / 2, 668), "It converts nothing — the encoding is the application's job, in its shaders",
                   fit_font("It converts nothing — the encoding is the application's job, in its shaders",
                            FR, 21, 1100), FG, ga, anchor="mm")
    else:
        # ---- callback inset: input tag mirrored by the output tag ----
        a = ease((t - A[11]) / 0.7)
        y = 300
        # pipeline spine
        dr.line([120, y + 60, 1160, y + 60], fill=EDGE, width=3)
        for x, lab in [(150, "input"), (640, "The pipeline"), (1130, "output")]:
            text_a(im, (x, y - 66), lab, f_sm, MUT, a, anchor="mm")
        panel_box(dr, (90, y, 430, y + 120))
        text_a(im, (260, y + 26), "sRGB Texture", f_lab, FG, a, anchor="mm")
        text_a(im, (260, y + 62), "Declares how incoming values", f_sm, MUT, a, anchor="mm")
        text_a(im, (260, y + 90), "get decoded", f_sm, MUT, a, anchor="mm")
        panel_box(dr, (850, y, 1190, y + 120))
        text_a(im, (1020, y + 26), "Swapchain color space",
               fit_font("Swapchain color space", FB, 26, 316), FG, a, anchor="mm")
        text_a(im, (1020, y + 62), "Declares how outgoing values", f_sm, MUT, a, anchor="mm")
        text_a(im, (1020, y + 90), "will be read", f_sm, MUT, a, anchor="mm")
        arrow(dr, (440, y + 60), (560, y + 60), MUT, 3)
        arrow(dr, (720, y + 60), (840, y + 60), MUT, 3)
        dr.rounded_rectangle([565, y + 28, 715, y + 92], 10, fill=PANEL, outline=EDGE, width=2)
        gear(dr, 640, y + 60, 22, (110, 110, 118), rot=t * 0.7)
        text_a(im, (W / 2, 560), "The texture story, mirrored", f_big, FG, a, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — The menu of meanings
# ==================================================================
# (sentence index at which the group appears, [(enum, gloss), ...])
MENU = [
    (1, [("VK_COLOR_SPACE_SRGB_NONLINEAR_KHR", "Base Vulkan — the default")]),
    (3, [("VK_COLOR_SPACE_DISPLAY_P3_NONLINEAR_EXT", "Display P3 — nonlinear"),
         ("VK_COLOR_SPACE_DISPLAY_P3_LINEAR_EXT", "Display P3 — linear")]),
    (5, [("VK_COLOR_SPACE_EXTENDED_SRGB_LINEAR_EXT", "Extended sRGB — linear (scRGB)"),
         ("VK_COLOR_SPACE_EXTENDED_SRGB_NONLINEAR_EXT", "Extended sRGB — nonlinear")]),
    (7, [("VK_COLOR_SPACE_BT709_LINEAR_EXT", "BT.709 — linear"),
         ("VK_COLOR_SPACE_BT709_NONLINEAR_EXT", "BT.709 — nonlinear")]),
    (8, [("VK_COLOR_SPACE_BT2020_LINEAR_EXT", "BT.2020 — linear"),
         ("VK_COLOR_SPACE_HDR10_ST2084_EXT", "Rec.2100 — PQ"),
         ("VK_COLOR_SPACE_HDR10_HLG_EXT", "Rec.2100 — HLG")]),
    (9, [("VK_COLOR_SPACE_ADOBERGB_LINEAR_EXT", "Adobe RGB — linear"),
         ("VK_COLOR_SPACE_ADOBERGB_NONLINEAR_EXT", "Adobe RGB — nonlinear")]),
    (10, [("VK_COLOR_SPACE_PASS_THROUGH_EXT", "pass-through")]),
]

def beat2(t):
    A = anchors(2)
    im = suite_base("beat1-plate-opening.mp4", t, seg_dur(2))
    dr = ImageDraw.Draw(im)
    f_sm = F(FR, 20); f_lab = F(FB, 24)

    # the swapchain image the tags clip onto (top left)
    paste_alpha(im, pic_layer(150, 100, "pq"), 64, 96, 1.0)
    dr.rounded_rectangle([61, 93, 217, 199], 6, outline=FG, width=2)
    # M1 (Dec 28, 2026): this headline sits in the top zone (y 64)
    # from local t=0, under the header pill — gate it until the
    # pill is gone.
    text_a(im, (64, 64), "One swapchain image — many possible declarations", f_lab, FG, hdr_gate(t))
    if t >= A[2]:
        a = ease((t - A[2]) / 0.7)
        text_a(im, (1050, 130), "The menu", F(FB, 30), FG, a, anchor="mm")
        text_a(im, (1050, 168), "Opened by the extension", f_sm, MUT, a, anchor="mm")

    rows = []  # flattened (appear_sentence, enum, gloss)
    for si, grp in MENU:
        for e, g in grp:
            rows.append((si, e, g))
    y0, rh = 212, 30
    for ri, (si, enum, gloss) in enumerate(rows):
        if t < A[si]:
            continue
        u = ease((t - A[si]) / 0.55)
        y = y0 + ri * rh
        xoff = int((1 - u) * 320)
        blank = enum.startswith("VK_COLOR_SPACE_PASS_THROUGH")
        box = (64 + xoff, y, 800 + xoff, y + 28)
        tag_shape(dr, box, (26, 26, 34), GOLD if si == 1 else EDGE, notch=12)
        if not blank:
            text_a(im, (box[0] + 40, y + 5),
                   enum, fit_font(enum, FR, 18, 700), FG, u)
        # gloss to the right of the tag
        text_a(im, (824 + xoff, y + 5), gloss, f_sm, MUT, u)
        if blank and t >= A[11]:
            ba = ease((t - A[11]) / 0.7)
            text_a(im, (box[0] + 40, y + 5), "(Blank — no interpretation promised)",
                   f_sm, FG, ba)

    # extended sRGB value axis (sentences 6-7): stretches past both ends
    if A[5] <= t:
        ax_a = ease((t - A[5]) / 0.8)
        ay = 652
        stretch = ease((t - A[5]) / max(0.1, (A[7] - A[5]) * 0.9)) if t < A[7] else 1.0
        cx = 640
        half = 170 + stretch * 260
        dr.line([cx - half, ay, cx + half, ay], fill=mix(BG, FG, ax_a), width=3)
        # ticks: map value range [-1..2] onto the axis once stretched;
        # before the stretch the visible range is [0..1].
        vlo, vhi = -1.0 * stretch, 1.0 + 1.0 * stretch
        for v in (-1.0, 0.0, 1.0, 2.0):
            if v < vlo - 0.01 or v > vhi + 0.01:
                continue
            x = cx - half + (v - vlo) / (vhi - vlo) * 2 * half
            dr.line([x, ay - 9, x, ay + 9], fill=FG, width=2)
            lab = {(-1.0): "below 0", 0.0: "0", 1.0: "1", 2.0: "above 1"}[v]
            text_a(im, (x, ay + 16), lab, F(FR, 17), MUT, ax_a, anchor="mm")
        text_a(im, (120, ay - 34), "scRGB — floating point, no curve", f_sm, FG, ax_a)
    return im

# ==================================================================
# BEAT 3 — The HDR signals
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = suite_base("beat1-plate-stream.mp4", t, seg_dur(3))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32)

    if t < A[3]:
        # ---- one frame, two tags in turn ----
        kind = "pq" if t < A[2] else "hlg"
        paste_alpha(im, pic_layer(460, 307, kind), 410, 120, 1.0)
        dr.rounded_rectangle([406, 116, 874, 431], 8, outline=FG, width=3)
        # M1 (Dec 28, 2026): centred top-zone headline at local
        # t=0, directly under the header pill — gate it.
        text_a(im, (640, 84), "One finished frame", f_lab, FG, hdr_gate(t), anchor="mm")
        enum = ("VK_COLOR_SPACE_HDR10_ST2084_EXT" if t < A[2]
                else "VK_COLOR_SPACE_HDR10_HLG_EXT")
        tag_t = A[1] if t < A[2] else A[2]
        ta = ease((t - tag_t) / 0.6) if t >= tag_t else 0.0
        if ta > 0:
            tb = (290, 462, 990, 516)
            tag_shape(dr, tb, (26, 26, 34), GOLD)
            text_a(im, (tb[0] + 44, 477), enum,
                   fit_font(enum, FB, 24, 620), FG, ta)
            # fields light as named across the sentence
            fields = (["BT.2020 primaries", "D65 white point", "ST 2084 — PQ transfer"]
                      if t < A[2] else
                      ["BT.2020 primaries", "D65 white point", "HLG — hybrid log gamma"])
            s0 = tag_t; s1 = (A[2] if t < A[2] else A[3])
            for i, fd in enumerate(fields):
                ft = s0 + (s1 - s0) * (0.15 + 0.30 * i)
                fa = ease((t - ft) / 0.5) if t >= ft else 0.0
                if fa <= 0: continue
                bx = 150 + i * 340
                panel_box(dr, (bx, 556, bx + 320, 612), fill=(26, 26, 34))
                text_a(im, (bx + 160, 584), fd, f_sm, FG, fa, anchor="mm")
            text_a(im, (640, 447), "The display decodes:", f_sm, MUT, ta, anchor="mm")
    elif t < A[5]:
        # ---- the promise ----
        a = ease((t - A[3]) / 0.7)
        tb = (290, 250, 990, 320)
        tag_shape(dr, tb, (26, 26, 34), GOLD)
        text_a(im, (tb[0] + 44, 272), "VK_COLOR_SPACE_HDR10_ST2084_EXT",
               fit_font("VK_COLOR_SPACE_HDR10_ST2084_EXT", FB, 24, 620), FG, a)
        text_a(im, (W / 2, 400), "Choosing one does not make anything HDR", f_big, FG, a, anchor="mm")
        if t >= A[4]:
            a2 = ease((t - A[4]) / 0.7)
            # a promise stamp
            dr.rounded_rectangle([490, 470, 790, 536], 10, outline=GREEN, width=4)
            text_a(im, (640, 503), "IT MAKES A PROMISE", F(FB, 28), FG, a2, anchor="mm")
    else:
        # ---- the upstream pipeline; the tag stamped last ----
        steps = ["Render in linear", "Tone map", "Encode PQ / HLG",
                 "Scale to brightness"]
        bx0, bw, by = 60, 215, 210
        fail = t >= A[8]
        for i, name in enumerate(steps):
            x = bx0 + i * (bw + 17)
            if fail:
                lit = 0.0
            else:
                st = A[5] + (A[7] - A[5]) * (i / len(steps))
                lit = ease((t - st) / 0.7) if t >= st else 0.0
            panel_box(dr, (x, by, x + bw, by + 96),
                      fill=mix(PANEL, (30, 44, 34), lit * 0.7))
            text_a(im, (x + bw / 2, by + 48), name,
                   fit_font(name, FB, 22, bw - 24), FG, 0.35 + 0.65 * max(lit, 0.25 if fail else lit), anchor="mm")
            if i < len(steps) - 1:
                arrow(dr, (x + bw + 2, by + 48), (x + bw + 15, by + 48), MUT, 3, 7)
        arrow(dr, (bx0 + 4 * bw + 3 * 17 + 2, by + 48), (bx0 + 4 * bw + 3 * 17 + 22, by + 48), MUT, 3, 7)
        # the declaration tag at the end of the chain
        tb = (bx0 + 4 * bw + 3 * 17 + 30, by, 1240, by + 96)
        stamp = ease((t - A[7]) / 0.45) if t >= A[7] else 0.0
        if t >= A[6] and not fail:
            pre = ease((t - A[6]) / 0.7)
            tag_shape(dr, tb, (26, 26, 34), mix(EDGE, GOLD, pre))
            # the tag's own label clears BEFORE the STAMPED LAST
            # stamp lands — the two texts never share the box, not
            # even mid-fade (owner flag, Dec 9, 2026: they rendered
            # on top of each other)
            lbl = pre
            if t >= A[7] - 0.35:
                lbl = pre * (1 - ease((t - (A[7] - 0.35)) / 0.3))
            text_a(im, (tb[0] + 30, by + 33), "declaration",
                   f_lab, FG, lbl)
        if stamp > 0 and not fail:
            sc = 1.0 + 0.25 * (1 - stamp)
            cx, cy = (tb[0] + tb[2]) / 2, by + 48
            w2, h2 = (tb[2] - tb[0]) * sc / 2, 48 * sc
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(layer)
            ld.rounded_rectangle([cx - w2, cy - h2, cx + w2, cy + h2], 10,
                                 outline=GREEN + (255,), width=4)
            paste_alpha(im, layer, 0, 0, stamp)
            text_a(im, (cx, cy), "STAMPED LAST", F(FB, 24), FG, stamp, anchor="mm")
        text_a(im, (W / 2, 150), "The declaration is the last step of an HDR pipeline",
               f_lab, FG, ease((t - A[5]) / 0.7) if t >= A[5] else 0.0, anchor="mm")
        if fail:
            tag_shape(dr, tb, (26, 26, 34), GOLD)
            text_a(im, ((tb[0] + tb[2]) // 2, by + 48), "Declared: PQ",
                   f_lab, FG, anchor="mm")
        # the decoded picture below
        if fail:
            fa = ease((t - A[8]) / 0.7)
            paste_alpha(im, pic_layer(380, 253, "flat"), 450, 380, fa)
            dr.rounded_rectangle([446, 376, 834, 637], 8, outline=RED, width=3)
            dr.rounded_rectangle([492, 566, 788, 618], 8, fill=(20, 20, 27), outline=RED, width=2)
            text_a(im, (640, 592), "Exactly as instructed",
                   fit_font("Exactly as instructed", FB, 26, 280), FG, fa, anchor="mm")
            text_a(im, (640, 350), "Declared PQ — never encoded as PQ", f_sm, FG, fa, anchor="mm")
        else:
            paste_alpha(im, pic_layer(380, 253, "pq"), 450, 380, 0.95)
            dr.rounded_rectangle([446, 376, 834, 637], 8, outline=EDGE, width=2)
            text_a(im, (640, 350), "The display decodes the picture you promised", f_sm, MUT,
                   ease((t - A[6]) / 0.7) if t >= A[6] else 0.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — The negotiation
# ==================================================================
PAIRS_LAPTOP = [
    ("VK_FORMAT_B8G8R8A8_UNORM", "VK_COLOR_SPACE_SRGB_NONLINEAR_KHR"),
    ("VK_FORMAT_B8G8R8A8_UNORM", "VK_COLOR_SPACE_DISPLAY_P3_NONLINEAR_EXT"),
    ("VK_FORMAT_R16G16B16A16_SFLOAT", "VK_COLOR_SPACE_EXTENDED_SRGB_LINEAR_EXT"),
    ("VK_FORMAT_B8G8R8A8_UNORM", "VK_COLOR_SPACE_BT709_NONLINEAR_EXT"),
]
PAIR_HDR = ("VK_FORMAT_B8G8R8A8_UNORM", "VK_COLOR_SPACE_HDR10_ST2084_EXT")

def beat4(t):
    A = anchors(4)
    # Re-based Dec 28, 2026 (HDR cinematic redo): beat 4 was the
    # last beat still sitting on the flat background — it now uses
    # the same suite_base() idiom as beats 2-3 (opening suite
    # plate slowed to span the beat, darkened, feathered backing
    # panel). Panel content, wording, capitalization and timing
    # cues below are IDENTICAL to the flat version.
    im = suite_base("beat1-plate-opening.mp4", t, seg_dur(4))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 25); f_sm = F(FR, 20); f_big = F(FB, 31)

    # ---- the query (sentences 1-2) ----
    panel_box(dr, (50, 120, 300, 210))
    text_a(im, (175, 152), "APPLICATION", f_lab, FG, anchor="mm")
    text_a(im, (175, 182), "Asks the surface", f_sm, MUT, anchor="mm")
    if t >= A[1]:
        qa = ease((t - A[1]) / 0.7)
        qx = 330 + ease((t - A[1]) / max(0.1, A[2] - A[1])) * 180
        dr.rounded_rectangle([qx, 128, qx + 470, 178], 10, fill=(30, 30, 40), outline=CYAN, width=2)
        text_a(im, (qx + 16, 141), "vkGetPhysicalDeviceSurfaceFormatsKHR",
               fit_font("vkGetPhysicalDeviceSurfaceFormatsKHR", FR, 19, 440), FG, qa)
        arrow(dr, (qx + 480, 153), (qx + 520, 153), MUT, 3, 9)
        text_a(im, (qx + 545, 140), "?", f_lab, FG, qa)

    # ---- the list of pairs ----
    lx, ly, lw = 330, 226, 900
    panel_box(dr, (lx, ly, lx + lw, ly + 226))
    text_a(im, (lx + 20, ly + 14), "VkSurfaceFormatKHR — The Pairs on Offer", f_lab, FG)
    hdr_on = t >= A[6]
    rows = PAIRS_LAPTOP + ([PAIR_HDR] if hdr_on else [])
    for ri, (fmt, cs) in enumerate(rows):
        st = A[1] + ri * 0.55
        ra = ease((t - st) / 0.5) if t >= st else 0.0
        if ra <= 0: continue
        y = ly + 56 + ri * 34
        is_hdr = cs == PAIR_HDR[1]
        if is_hdr:
            dr.rounded_rectangle([lx + 12, y - 2, lx + lw - 12, y + 30], 6,
                                 outline=GREEN, width=2)
        # format column: identical text repeats down the list
        flash = 1.0
        if A[3] <= t < A[4]:
            flash = 0.55 + 0.45 * math.sin(t * 5 + ri * 0.7)
        text_a(im, (lx + 24, y + 4), fmt, fit_font(fmt, FR, 17, 330),
               mix(BG, FG, ra * flash))
        text_a(im, (lx + 380, y + 4), cs, fit_font(cs, FR, 17, 490),
               mix(BG, FG, ra))
    if t >= A[2] and t < A[3]:
        a = ease((t - A[2]) / 0.6)
        text_a(im, (lx + lw / 2, ly + 248), "Your pick has to be on the list", f_lab, FG, a, anchor="mm")
    if A[4] <= t < A[5]:
        a = ease((t - A[4]) / 0.6)
        text_a(im, (lx + lw / 2, ly + 248), "The pair is the contract", f_big, FG, a, anchor="mm")

    # ---- the display path chain (sentence 6 on) ----
    if t >= A[5]:
        ca = ease((t - A[5]) / 0.7)
        chain = ["GPU", "driver", "compositor", "cable", "panel"]
        if hdr_on:
            chain[-1] = "HDR TV"
        bx, by = 60, 520
        for i, name in enumerate(chain):
            x = bx + i * 238
            panel_box(dr, (x, by, x + 210, by + 74),
                      fill=mix(PANEL, (30, 44, 34), ca * 0.5 if i == 4 and hdr_on else 0.0))
            text_a(im, (x + 105, by + 37), name, f_lab, FG, ca, anchor="mm")
            if i < 4:
                arrow(dr, (x + 214, by + 37), (x + 234, by + 37), MUT, 3, 8)
        text_a(im, (60, 486), "The whole display path decides the list", f_sm, MUT, ca)
        if hdr_on:
            ha = ease((t - A[6]) / 0.6)
            text_a(im, (1005, 498), "…And the PQ pair appears", f_sm, FG, ha, anchor="mm")
    if A[7] <= t < A[8]:
        a = ease((t - A[7]) / 0.6)
        text_a(im, (W / 2, 640), "A negotiation with the display path — not a setting you flip",
               fit_font("A negotiation with the display path — not a setting you flip", FB, 25, 1100),
               FG, a, anchor="mm")

    # ---- the metadata envelope (sentence 9) ----
    if t >= A[8]:
        a = ease((t - A[8]) / 0.7)
        ey = 658
        ex = 150 + ease((t - A[8]) / max(0.1, (A[9] - A[8]))) * 300
        dr.rounded_rectangle([ex, ey - 26, ex + 150, ey + 26], 6,
                             fill=(30, 30, 40), outline=GOLD, width=2)
        dr.line([ex, ey - 26, ex + 75, ey + 8], fill=GOLD, width=2)
        dr.line([ex + 150, ey - 26, ex + 75, ey + 8], fill=GOLD, width=2)
        text_a(im, (ex + 170, ey - 11), "VK_EXT_hdr_metadata — mastering display metadata, in its own extension",
               fit_font("VK_EXT_hdr_metadata — mastering display metadata, in its own extension",
                        FR, 20, 760), FG, a)
        text_a(im, (60, ey - 52), "A companion rides separately:", f_sm, MUT, a)
    if t >= A[9]:
        a = ease((t - A[9]) / 0.8)
        text_a(im, (W / 2, 84), "The color space says what the pixels mean", f_big, FG, a, anchor="mm")
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
