"""Animated clips for the 3LCD episode — What is 3LCD? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of the
same day (Ep33, Projectors section). Four beats rendered at FULL
segment length (no looping in the build), 30 fps, timed from the
ASR sentence anchors in timings.json. Cinematic-first per the
owner's Dec 14, 2026 ruling: a dark suite register with programmatic
overlays carrying the information; the light path, the panel stack
and the brightness measurement are genuinely diagrammatic:

  Beat 1 — the full light path: white beam, two dichroic mirrors
  peeling red then green/blue, three transmissive panels, the
  dichroic (X) prism recombining to one lens.
  Beat 2 — three panels in parallel: the screen is full color at
  every instant (no sequence, no rainbow); organic -> inorganic
  panels; the light-source family ending at laser phosphor.
  Beat 3 — the trade-offs drawn: light leaking through a closed
  valve (black reads dark gray), convergence fringes, the screen
  door grid, a dust spot on an open path.
  Beat 4 — the payoff measurement: white brightness (ANSI, now
  IDMS) vs Color Light Output — equal on this design, a fraction
  on a white-segment design (3,000 white / about 1,500 color).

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
GREEN = (110, 220, 130); BLUE = (110, 150, 255)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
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

HDR_CLEAR = 3.0  # header pill gone by 2.9 s (build_umbrella SEG_HDR_FILTER)


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element (text-fix pattern M1)."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w
    (text-fix pattern M6)."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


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

def beam(dr, p0, p1, col, a, width=8):
    dr.line([p0, p1], fill=col + (int(235 * a),), width=width)

# ==================================================================
# BEAT 1 — Split, Valve, Recombine
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = BACKDROP.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Split, valve, recombine", f_big, FG, hdr_gate(t))
    # white in from the left
    beam(dr, (60, 380), (330, 380), (245, 245, 240), 1.0, 10)
    text_a(im, (80, 330), "White light", f_sm, FG, ease(t / 0.5))
    # dichroic mirror 1: reflects red down, passes the rest
    a1 = ease((t - A[2]) / 0.7)
    dr.line([330, 330, 380, 430], fill=(200, 210, 220, int(255 * a1)),
            width=8)
    text_a(im, (140, 470), "Dichroic mirror", f_sm, MUT, a1)
    beam(dr, (355, 380), (355, 560), RED, a1)
    beam(dr, (355, 380), (620, 380), (170, 235, 200), a1)
    # dichroic mirror 2: green passes, blue drops
    a2 = ease((t - A[3]) / 0.7)
    dr.line([620, 330, 670, 430], fill=(200, 210, 220, int(255 * a2)),
            width=8)
    beam(dr, (645, 380), (645, 560), BLUE, a2)
    beam(dr, (645, 380), (760, 380), GREEN, a2)
    # three panels (valves) — one per channel
    panels = [(RED, 355, 560, "Red panel"), (BLUE, 645, 560, "Blue panel"),
              (GREEN, 760, 380, "Green panel")]
    a3 = ease((t - A[5]) / 0.7)
    for col, px, py, lab in panels:
        if lab == "Green panel":
            dr.rectangle([px, py - 60, px + 16, py + 60],
                         fill=mix(BG, col, 0.55 * a3) + (255,),
                         outline=EDGE, width=3)
            beam(dr, (px + 16, py), (880, py), col, a3)
            text_a(im, (px - 6, py - 92), lab, f_sm, FG, a3)
        else:
            dr.rectangle([px - 60, py, px + 60, py + 16],
                         fill=mix(BG, col, 0.55 * a3) + (255,),
                         outline=EDGE, width=3)
            beam(dr, (px, py + 16), (px, 640), col, a3)
            text_a(im, (px + 70, py + 8), lab, f_sm, FG, a3, anchor="lm")
    text_a(im, (640, 686), "Each panel is a light valve for one channel only",
           f_lab, FG, ease((t - A[6]) / 0.6), anchor="mm")
    # X prism recombines (shown schematically at right for green path)
    a4 = ease((t - A[8]) / 0.7)
    dr.rectangle([880, 320, 960, 440], fill=(70, 80, 100, int(255 * a4)),
                 outline=EDGE, width=4)
    dr.line([880, 320, 960, 440], fill=(200, 210, 220, int(200 * a4)),
            width=4)
    dr.line([880, 440, 960, 320], fill=(200, 210, 220, int(200 * a4)),
            width=4)
    text_a(im, (920, 470), "Dichroic prism", f_sm, MUT, a4, anchor="mm")
    beam(dr, (960, 380), (1180, 380), (245, 245, 240), a4, 10)
    text_a(im, (1230, 330), "One picture, one lens", f_sm, FG, a4,
           anchor="rm")
    if t >= A[10]:
        _chip(im, dr, (830, 96, 1220, 184), "Epson",
              "Developed in the 1980s — licensed from 1988",
              ease((t - A[10]) / 0.6))
    return im

# ==================================================================
# BEAT 2 — All Three Colors, All the Time
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = BACKDROP.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "All three colors, all the time", f_big, FG,
           hdr_gate(t))
    # screen: a full-color gradient picture, present at every instant
    sx0, sy0, sx1, sy1 = 380, 230, 900, 530
    for i in range(24):
        u = i / 23
        col = (int(255 * (1 - u) * 0.8 + 40), int(200 * u + 40),
               int(255 * u * 0.8 + 40))
        dr.rectangle([sx0 + i * (sx1 - sx0) // 24, sy0,
                      sx0 + (i + 1) * (sx1 - sx0) // 24 + 1, sy1],
                     fill=col + (255,))
    dr.rectangle([sx0, sy0, sx1, sy1], outline=EDGE, width=3)
    # three channel bars feeding it simultaneously
    for i, (col, lab) in enumerate([(RED, "Red"), (GREEN, "Green"),
                                    (BLUE, "Blue")]):
        yy = 280 + i * 100
        dr.rectangle([120, yy, 330, yy + 44], fill=col + (255,))
        text_a(im, (225, yy + 62), lab, f_sm, FG, 1.0, anchor="mm")
    text_a(im, (640, 578), "No sequential fields — no spinning wheel",
           f_lab, FG, ease((t - A[2]) / 0.6), anchor="mm")
    if t >= A[3]:
        _chip(im, dr, (905, 230, 1245, 318), "No rainbow artifact",
              "The colors were never separated in time",
              ease((t - A[3]) / 0.6))
    if t >= A[5]:
        # organic -> inorganic: a degradation bar that stops falling
        bx0, by = 150, 650
        dr.rectangle([bx0, by, bx0 + 420, by + 22], outline=EDGE, width=2)
        u_org = clamp(1 - (t - A[5]) * 0.05)
        dr.rectangle([bx0 + 2, by + 2, bx0 + 2 + 416 * u_org, by + 20],
                     fill=mix((120, 60, 50), GOLD, 0.4) + (255,))
        text_a(im, (bx0, by - 36), "Organic layers — degrade with heat",
               f_sm, MUT, ease((t - A[5]) / 0.5))
        dr.rectangle([bx0 + 520, by, bx0 + 940, by + 22], outline=EDGE,
                     width=2)
        dr.rectangle([bx0 + 522, by + 2, bx0 + 938, by + 20],
                     fill=GREEN + (255,))
        text_a(im, (bx0 + 520, by - 36), "Inorganic — holds the picture",
               f_sm, FG, ease((t - A[5]) / 0.5))
    if t >= A[7]:
        cards = [("Lamp", "Bright, cheap, dims", A[7]),
                 ("LED", "Steadier, longer lived", A[8]),
                 ("Laser phosphor", "The mainstream pairing", A[9])]
        for i, (name, sub, at) in enumerate(cards):
            a = ease((t - at) / 0.6)
            x0 = 120 + i * 360
            _chip(im, dr, (x0, 132, x0 + 330, 220), name, sub, a)
    return im

# ==================================================================
# BEAT 3 — The Trade-Offs Follow from the Design
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = BACKDROP.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "The trade-offs follow from the design", f_big,
           FG, hdr_gate(t))
    if t < A[2]:
        # a valve that never quite closes: black leaks to dark gray
        dr.rectangle([150, 220, 560, 500], fill=(52, 52, 58, 255),
                     outline=EDGE, width=3)
        text_a(im, (355, 540), "“Black” on a transmissive valve", f_lab,
               FG, ease(t / 0.6), anchor="mm")
        leak = 0.5 + 0.5 * math.sin(t * 2.0)
        for i in range(5):
            x = 190 + i * 70
            dr.line([x, 500, x + 30, 250],
                    fill=(200, 200, 210, int(60 + 60 * leak)), width=3)
        dr.rectangle([720, 220, 1130, 500], fill=(4, 4, 6, 255),
                     outline=EDGE, width=3)
        text_a(im, (925, 540), "A reflective design's black", f_lab, FG,
               ease((t - A[1]) / 0.6), anchor="mm")
        _band_fit(im, 640, "A liquid crystal valve never quite closes — native contrast is modest",
                  ease((t - A[1]) / 0.6))
        return im
    if t < A[4]:
        # convergence: channels a fraction of a pixel apart
        cx, cy = 640, 380
        for i, col in enumerate((RED, GREEN, BLUE)):
            off = (i - 1) * 7
            dr.rectangle([cx - 190 + off, cy - 130 + off, cx + 190 + off,
                          cy + 130 + off], outline=col, width=4)
        text_a(im, (640, 580), "Convergence error — faint red and green fringes",
               f_lab, FG, ease((t - A[2]) / 0.6), anchor="mm")
        return im
    if t < A[6]:
        # screen door: the grid between pixels, up close
        gx0, gy0, cell = 340, 190, 60
        for r in range(6):
            for c in range(10):
                x, y = gx0 + c * cell, gy0 + r * cell
                dr.rectangle([x + 5, y + 5, x + cell - 5, y + cell - 5],
                             fill=(96, 110, 130, 255))
        text_a(im, (640, 620), "The screen door effect — the wiring needs room",
               f_lab, FG, ease((t - A[4]) / 0.6), anchor="mm")
        w_sd = word_start(3, 5, 21)  # "screen" region of the mesh sentence
        if t >= w_sd:
            _chip(im, dr, (880, 96, 1230, 184), "Screen door effect",
                  "Fainter at higher resolutions",
                  ease((t - w_sd) / 0.6))
        return im
    # dust on an open path
    dr.rectangle([340, 190, 940, 550], fill=(70, 78, 92, 255),
                 outline=EDGE, width=3)
    for (dx, dy, rr) in [(520, 330, 46), (700, 430, 30), (430, 470, 22)]:
        dr.ellipse([dx - rr, dy - rr, dx + rr, dy + rr],
                   fill=(40, 42, 48, 200))
    text_a(im, (640, 620), "Dust on a panel reads as a soft spot on screen",
           f_lab, FG, ease((t - A[6]) / 0.6), anchor="mm")
    _band_fit(im, 664, "", 0)
    return im

# ==================================================================
# BEAT 4 — White Brightness Is Not Color Brightness
# ==================================================================
def _meter(dr, im, x0, y_base, val, maxval, col, lab, sub, a):
    wpx = 380 * val / maxval
    dr.rectangle([x0, y_base - 44, x0 + 380, y_base], outline=EDGE, width=2)
    dr.rectangle([x0 + 2, y_base - 42, x0 + 2 + (wpx - 4) * a, y_base - 2],
                 fill=col + (255,))
    text_a(im, (x0, y_base - 78), lab, F(FB, 26), FG, a)
    text_a(im, (x0 + 388, y_base - 22), sub, F(FR, 21), MUT, a, anchor="lm")

def beat4(t):
    A = anchors(4)
    im = BACKDROP.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "White brightness is not color brightness",
           f_big, FG, hdr_gate(t))
    w_ansi = word_start(4, 1, 14)  # "A N S I" region (trimmed S2)
    if t >= w_ansi:
        _chip(im, dr, (900, 545, 1240, 633), "ANSI / IDMS",
              "White brightness — one pattern",
              ease((t - w_ansi) / 0.6))
    # left column: simultaneous design (this one) — the numbers match
    text_a(im, (130, 190), "A simultaneous design (3LCD)", f_lab, FG,
           ease((t - A[6]) / 0.6))
    a_l = ease((t - A[9]) / 0.8)
    _meter(dr, im, 130, 320, 3000, 3000, (245, 245, 240),
           "White brightness", "3,000 lumens", a_l)
    _meter(dr, im, 130, 470, 3000, 3000, GOLD,
           "Color brightness", "3,000 lumens", a_l)
    # right column: white-segment design — color is a fraction
    text_a(im, (700, 190), "A white-segment design", f_lab, FG,
           ease((t - A[6]) / 0.6))
    a_r = ease((t - A[10]) / 0.8)
    _meter(dr, im, 700, 320, 3000, 3000, (245, 245, 240),
           "White brightness", "3,000 lumens", a_r)
    _meter(dr, im, 700, 470, 1500, 3000, (255, 120, 90),
           "Color brightness", "", a_r)
    text_a(im, (1080, 508), "About 1,500 lumens", F(FR, 21), MUT, a_r,
           anchor="rm")
    w_clo = word_start(4, 6, 0)  # "Color" of Color Light Output
    if t >= w_clo:
        _chip(im, dr, (400, 540, 880, 628), "Color Light Output",
              "Red + green + blue, measured and added",
              ease((t - w_clo) / 0.6))
    if t >= A[13]:
        _band_fit(im, 678, "Ask for both numbers",
                  ease((t - A[13]) / 0.6), size=30)
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
