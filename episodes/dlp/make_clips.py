"""Animated clips for the DLP episode — What is DLP? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of the
same day (Ep32, Projectors section). Four beats rendered at FULL
segment length (no looping in the build), 30 fps, timed from the
ASR sentence anchors in timings.json. Cinematic-first per the
owner's Dec 14, 2026 ruling: every beat sits in a dark photographic
register (deep gradient suite, projector beam glow, vignette)
with programmatic overlays carrying the information; the mirror
grid, the bit-plane weighting, the color wheel and the three-chip
prism are genuinely diagrammatic and stay drawn:

  Beat 1 — a grid of hinged mirrors flipping on/off; a beam that
  goes to the lens when on and to the light dump when off.
  Beat 2 — binary bit planes of weights 1, 2, 4, 8 … stacking into
  gray; one pixel's duty cycle ramping from black to white.
  Beat 3 — the spinning color wheel (RGB + clear white segment),
  sequential color fields on screen, the rainbow fringe when the
  eye darts, and the white segment's honest cost.
  Beat 4 — the three-chip prism path; XPR half-pixel shifting
  (four sub-frames, 8.3 million addressable pixels); the light
  source family: lamp, LED, laser phosphor, RGB laser.

PIL + numpy + stdlib only (the Mac build must run this).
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
GREEN = (110, 220, 130); BLUE = (110, 150, 255); WHITE = (245, 245, 240)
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
TAIL_PAD = {}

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

_TJ = None
def word_start(idx, s, w):
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]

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

def tw(font, text):
    return _scratch.textlength(text, font=font)

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def _band_fit(im, y, s, alpha, size=26, max_w=1170):
    sz = size
    while sz > 17 and tw(F(FB, sz), s) > max_w:
        sz -= 1
    text_a(im, (W / 2, y), s, F(FB, sz), FG, alpha, anchor="mm")

# ---- shared cinematic backdrop: dark suite, beam glow, vignette ----
def _backdrop():
    yy = np.linspace(0, 1, H)[:, None]
    xx = np.linspace(0, 1, W)[None, :]
    base = 10 + 14 * (1 - yy) + 6 * np.exp(-((xx - 0.72) ** 2) / 0.08
                                          - ((yy - 0.30) ** 2) / 0.05)
    vig = 1 - 0.35 * (((xx - 0.5) * 2) ** 2 + ((yy - 0.5) * 2) ** 2) / 2
    arr = np.clip(base * vig, 0, 255)
    img = np.stack([arr * 0.95, arr * 0.97, arr * 1.12], axis=-1)
    return Image.fromarray(img.astype(np.uint8), "RGB").convert("RGBA")

BACKDROP = _backdrop()

def _beam(dr, t, a=0.5):
    """A soft projector beam sweeping gently from the left edge."""
    sway = 14 * math.sin(t * 0.35)
    poly = [(0, 300 + sway), (760, 205 + sway), (760, 330 + sway),
            (0, 430 + sway)]
    dr.polygon(poly, fill=(255, 240, 200, int(26 * a)))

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


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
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

# ==================================================================
# BEAT 1 — A Chip Covered in Hinged Mirrors
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = BACKDROP.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    _beam(dr, t)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "A chip covered in hinged mirrors", f_big, FG,
           hdr_gate(t))
    # ---- the DMD grid: mirrors flipping in a travelling wave ----
    gx0, gy0, cell, cols, rows = 330, 190, 34, 19, 11
    for r in range(rows):
        for c in range(cols):
            ph = (t * 2.2 - (c + r) * 0.32) % (2 * math.pi)
            on = 1.0 if math.sin(ph) > -0.2 else 0.0
            u = on
            col = mix((38, 38, 46), (225, 232, 240), u)
            x, y = gx0 + c * cell, gy0 + r * cell
            dr.rectangle([x + 2, y + 2, x + cell - 2, y + cell - 2],
                         fill=col + (255,))
            dr.line([x + 3, y + cell - 3, x + cell - 3, y + 3],
                    fill=mix((20, 20, 26), (150, 158, 168), u) + (255,),
                    width=2)
    w_dmd = word_start(1, 1, 5)   # "D M D" spoken
    if t >= w_dmd:
        _chip(im, dr, (886, 96, 1216, 184), "DMD",
              "Digital micromirror device", ease((t - w_dmd) / 0.6))
    if t >= A[2]:
        text_a(im, (640, 600), "Each mirror stands for one pixel", f_lab,
               FG, ease((t - A[2]) / 0.6), anchor="mm")
    if t >= A[4]:
        a = ease((t - A[4]) / 0.7)
        # on: beam deflected up through the lens; off: down to the dump
        dr.line([150, 560, 330, 430], fill=(255, 240, 200, int(220 * a)),
                width=6)
        dr.line([330, 430, 700, 250], fill=(140, 220, 255, int(220 * a)),
                width=6)
        dr.line([330, 430, 620, 640], fill=(255, 120, 90, int(200 * a)),
                width=5)
        text_a(im, (716, 226), "On — through the lens", f_sm, CYAN, a)
        text_a(im, (636, 664), "Off — onto the light dump", f_sm,
               (255, 150, 120), a)
    if t >= A[4]:
        text_a(im, (110, 640), "About twelve degrees, each way", f_lab,
               GOLD, ease((t - A[4]) / 0.6))
    if t >= A[8]:
        # M3: the centred line at y=130 ran into the DMD chip
        # (886..1216 x 96..184); left-aligned at x=110 in 30 px its
        # ink ends ~832, clear of the chip by ~54 px, and y=148
        # clears the headline (ink 84..116) by 32 px (M4).
        text_a(im, (110, 148), "One mirror, two positions — no in-between",
               F(FB, 30), GOLD, ease((t - A[8]) / 0.7))
    return im

# ==================================================================
# BEAT 2 — Gray Built from Time
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = BACKDROP.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    _beam(dr, t)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Gray built from time", f_big, FG, hdr_gate(t))
    # ---- bit planes: weighted slices of one frame ----
    x0, y_base, unit = 150, 470, 26
    weights = [1, 2, 4, 8, 16, 32, 64, 128]
    total_w = sum(weights)
    scale = 700 / total_w
    # duty cycle of the demo pixel: ramps with the planes shown
    planes_on = 0
    xx = x0
    for i, wgt in enumerate(weights):
        wpx = wgt * scale
        start = A[1] + i * max(0.4, (A[2] - A[1]) / len(weights))
        a = ease((t - start) / 0.5)
        if t >= start:
            planes_on += wgt
        col = mix((46, 46, 56), GOLD, a)
        dr.rectangle([xx, y_base - 54, max(xx + wpx - 3, xx + 1), y_base],
                     fill=col + (255,))
        text_a(im, (xx + wpx / 2, y_base + 26), str(wgt), f_sm, FG, a,
               anchor="mm")
        xx += wpx
    # The label sat at y_base-92=378, where the beam polygon's lower
    # edge (430 -> 330 across the frame) strikes through it; moved to
    # y=150, above the beam's top edge and clear of the headline
    # (ink 84..116) by 34 px (M4).
    text_a(im, (x0, 150), "Binary bit planes — each one weighted",
           f_lab, FG, ease((t - A[1]) / 0.6))
    duty = planes_on / total_w
    if t >= A[2]:
        # the pixel itself: a cell whose brightness is its on-share
        g = int(30 + 225 * duty)
        dr.rectangle([930, 300, 1090, 460], fill=(g, g, g, 255),
                     outline=EDGE, width=2)
        text_a(im, (1010, 500), "One pixel's share of the frame", f_sm,
               MUT, ease((t - A[2]) / 0.6), anchor="mm")
        pct = f"{duty * 100:.0f}% on"
        text_a(im, (1010, 262), pct, f_lab, FG, ease((t - A[2]) / 0.6),
               anchor="mm")
    if t >= A[4]:
        _chip(im, dr, (120, 540, 560, 628), "Over a thousand shades",
              "Ten bits' worth — from a two-state mirror",
              ease((t - A[4]) / 0.6))
    if t >= A[5]:
        text_a(im, (880, 620), "1977 — deformable mirrors", f_lab, FG,
               ease((t - A[5]) / 0.6), anchor="mm")
    if t >= A[6]:
        text_a(im, (880, 656), "1987 — the mirrors go digital", f_lab,
               GOLD, ease((t - A[6]) / 0.6), anchor="mm")
    w_horn = word_start(2, 5, 9)  # "Hornbeck" in the trimmed beat 2
    if t >= w_horn:
        _chip(im, dr, (830, 96, 1210, 184), "Larry Hornbeck",
              "Texas Instruments", ease((t - w_horn) / 0.6))
    return im

# ==================================================================
# BEAT 3 — One Chip, a Wheel, and Color in Sequence
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = BACKDROP.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "One chip, a wheel, and color in sequence",
           f_big, FG, hdr_gate(t))
    # ---- the wheel ----
    cx, cy, R = 300, 400, 150
    segs = [(RED, "Red"), (GREEN, "Green"), (BLUE, "Blue"),
            (WHITE, "White")]
    rot = -t * 2.4
    for i, (col, _lab) in enumerate(segs):
        a0 = rot + i * 90
        dr.pieslice([cx - R, cy - R, cx + R, cy + R], start=a0,
                    end=a0 + 90, fill=col + (235,), outline=(16, 16, 20),
                    width=3)
    dr.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(30, 30, 38),
               outline=EDGE, width=2)
    text_a(im, (cx, cy + R + 34), "The color wheel", f_lab, FG,
           ease(t / 0.8), anchor="mm")
    # segment under the beam cycles the screen tint
    phase = int((t * 2.4 / (math.pi / 2)) % 4)
    scr_col = [RED, GREEN, BLUE, WHITE][phase]
    sx0, sy0, sx1, sy1 = 640, 230, 1150, 520
    glow = mix((24, 24, 30), scr_col, 0.55)
    dr.rectangle([sx0, sy0, sx1, sy1], fill=glow + (255,), outline=EDGE,
                 width=3)
    # bright edge on the screen for the fringe demo
    edge_x = sx0 + 330
    if t < A[4]:
        dr.rectangle([edge_x, sy0 + 60, edge_x + 26, sy1 - 60],
                     fill=(245, 245, 240, 255))
        text_a(im, ((sx0 + sx1) / 2, sy1 + 36),
               "Red, then green, then blue — fused by your eye",
               f_lab, FG, ease((t - A[1]) / 0.6), anchor="mm")
    else:
        a = ease((t - A[4]) / 0.8)
        for i, col in enumerate((RED, GREEN, BLUE)):
            dr.rectangle([edge_x - 16 + i * 16, sy0 + 60, edge_x + 10 + i * 16,
                          sy1 - 60], fill=col + (int(230 * a),))
        text_a(im, ((sx0 + sx1) / 2, sy1 + 36),
               "Move your eyes — the edge splits into fringes",
               f_lab, FG, a, anchor="mm")
        w_rain = word_start(3, 5, 3)  # "rainbow"
        if t >= w_rain:
            # M3: both end chips sat on the headline line (ink
            # 84..116); the row moves to y=136, clear of the headline
            # and of the wheel (top 250) / screen (top 230).
            _chip(im, dr, (700, 136, 1120, 224), "Rainbow artifact",
                  "Your moving eye catches the sequence",
                  ease((t - w_rain) / 0.6))
    if t >= A[6]:
        _chip(im, dr, (90, 136, 520, 224), "The white segment",
              "White leaps — saturated color gains nothing",
              ease((t - A[6]) / 0.6), title_col=(245, 245, 240))
    if t >= A[9]:
        _band_fit(im, 664, "Hold that cost in mind — the next episode takes the other road",
                  ease((t - A[9]) / 0.6))
    return im

# ==================================================================
# BEAT 4 — Three Chips, Shifted Pixels, and New Light
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = BACKDROP.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[3]:
        text_a(im, (110, 84), "Three chips — no wheel, no sequence",
               f_big, FG, hdr_gate(t))
        # prism path: white in, RGB to three chips, recombined out
        dr.line([90, 380, 420, 380], fill=(245, 245, 240, 255), width=7)
        text_a(im, (130, 330), "White light", f_sm, FG, ease(t / 0.6))
        dr.polygon([(420, 320), (420, 440), (540, 380)],
                   fill=(70, 80, 100, 255), outline=EDGE)
        text_a(im, (470, 470), "Prism", f_sm, MUT, 1.0, anchor="mm")
        chips = [(RED, 250, "Red DMD"), (GREEN, 380, "Green DMD"),
                 (BLUE, 510, "Blue DMD")]
        for col, yy, lab in chips:
            a = ease((t - A[0] - 0.4) / 0.7)
            # light-path lines thickened from hairline 5/4 to 8/7
            # (Optics coarseness standard, prep audit borderline item)
            dr.line([540, 380, 800, yy], fill=col + (int(230 * a),),
                    width=8)
            dr.rectangle([800, yy - 34, 872, yy + 34],
                         fill=mix(BG, col, 0.5 * a) + (255,), outline=EDGE,
                         width=2)
            text_a(im, (836, yy + 56), lab, f_sm, FG, a, anchor="mm")
            dr.line([872, yy, 1060, 380], fill=col + (int(200 * a),),
                    width=7)
        dr.line([1060, 380, 1210, 380], fill=(245, 245, 240, 255),
                width=7)
        text_a(im, (1150, 330), "To the lens", f_sm, FG,
               ease((t - A[1]) / 0.6))
        if t >= A[2]:
            # M3 (found in this pass's frame audit): the chip's old
            # top-right slot (760, 96) covered the headline's tail
            # ("...no sequenc[e]"); the bottom-right zone is empty
            # (diagram labels end at y~577), so the chip moves there.
            _chip(im, dr, (760, 600, 1180, 688), "DLP Cinema",
                  "In theaters from 1999", ease((t - A[2]) / 0.6))
        return im
    if t < A[4]:
        text_a(im, (110, 84), "XPR pixel shifting — four looks per frame",
               f_big, FG, ease((t - A[3]) / 0.7))
        # native grid + shifted overlays
        gx0, gy0, cell = 300, 200, 46
        sub = int(((t - A[3]) * 1.6) % 4)
        offs = [(0, 0), (cell // 2, 0), (cell // 2, cell // 2),
                (0, cell // 2)]
        for r in range(8):
            for c in range(12):
                x, y = gx0 + c * cell, gy0 + r * cell
                dr.rectangle([x + 3, y + 3, x + cell - 3, y + cell - 3],
                             outline=(90, 90, 104), width=2)
        for k in range(sub + 1):
            ox, oy = offs[k]
            for r in range(8):
                for c in range(12):
                    x, y = gx0 + c * cell + ox, gy0 + r * cell + oy
                    dr.rectangle([x + 14, y + 14, x + 24, y + 24],
                                 fill=(255, 214, 90, 255))
        w_xpr = word_start(4, 3, 0)  # "XPR" opens the trimmed sentence
        if t >= w_xpr:
            # M3: headline ink ends at x=855 (measured); chip x0=885
            # keeps 30 px of clear air on the shared y-band.
            _chip(im, dr, (885, 96, 1240, 184), "XPR",
                  "eXpanded Pixel Resolution", ease((t - w_xpr) / 0.6))
        w_put = word_start(4, 3, 25)  # "putting eight point three million"
        _band_fit(im, 664, "8.3 million addressable pixels — sold as 4K",
                  ease((t - w_put) / 0.6))
        return im
    text_a(im, (110, 84), "The light itself changed", f_big, FG,
           ease((t - A[4]) / 0.7))
    w_led = word_start(4, 5, 7)  # "LED" inside the merged lamp/LED sentence
    cards = [("Lamp", "Behind the wheel", A[5]),
             ("LED", "No wheel — electronic sequence", w_led),
             ("Laser phosphor", "Blue laser + phosphor wheel", A[6]),
             ("RGB laser", "Three colors of its own", A[7])]
    for i, (name, sub, at) in enumerate(cards):
        a = ease((t - at) / 0.6)
        x0 = 90 + i * 300
        _chip(im, dr, (x0, 300, x0 + 280, 420), name, sub, a)
    if t >= A[8]:
        _band_fit(im, 600, "Next — 3LCD: no mirrors, no sequence, a different answer on color",
                  ease((t - A[8]) / 0.6))
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
