"""Animated clips for the LCoS episode — What is LCoS? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of the
same day (Ep34, closing the Projectors section). Four beats
rendered at FULL segment length (no looping in the build), 30 fps,
timed from the ASR sentence anchors in timings.json.
Cinematic-first per the owner's Dec 14, 2026 ruling: a dark suite
register with programmatic overlays carrying the information; the
chip stack, the polarization routing and the fill-factor comparison
are genuinely diagrammatic:

  Beat 1 — the chip stack in cross-section (CMOS wiring, aluminum
  mirror sheet, liquid crystal, glass), the double pass of the
  light, and the fill factor: about 90% live picture against
  roughly 50–70% for transmissive panels — the grid all but gone.
  Beat 2 — polarized routing: beam splitters, three panels, wire
  grid polarizers; the normally black rest state (crystal upright,
  no signal, no light) behind the best native contrast.
  Beat 3 — the roll of names: D-ILA (JVC, 1997), SXRD (Sony,
  2003), Canon's XEED departed, Intel's 2004 push cancelled the
  same year — the retreat upmarket to the home theater.
  Beat 4 — the bill in four parts, then laser phosphor (Sony
  Z Phosphor, JVC BLU-Escent, some twenty thousand hours) and the
  section close into Light and Perception.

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

# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate(). (M1, Dec 27 patterns.)
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w.
    (M6, Dec 27 patterns.)"""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    # shrink-to-fit: title/sub never wider than the box (M6)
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
# BEAT 1 — The Wiring Hides Behind the Mirror
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = BACKDROP.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "The wiring hides behind the mirror", f_big, FG,
           hdr_gate(t))
    # ---- the stack, top (light side) to bottom (silicon) ----
    x0, x1 = 170, 810
    layers = [
        ("Glass seal", (150, 170, 190), 300, A[2]),
        ("Liquid crystal", (110, 200, 220), 330, A[2]),
        ("Aluminum mirrors", (210, 216, 224), 380, A[3]),
        ("CMOS silicon — the wiring beneath", (70, 76, 110), 430, A[1]),
    ]
    for lab, col, yy, at in layers:
        a = ease((t - at) / 0.6)
        hh = 26 if "mirrors" not in lab else 40
        dr.rectangle([x0, yy, x1, yy + hh], fill=mix(BG, col, a) + (255,),
                     outline=EDGE, width=2)
        text_a(im, (x1 + 24, yy + hh / 2), lab, f_sm, FG, a, anchor="lm")
    # mirror pixel ticks
    if t >= A[3]:
        for i in range(13):
            x = x0 + 14 + i * 50
            dr.line([x, 380, x, 420], fill=(90, 96, 110, 255), width=3)
    # double pass: light down through the crystal, back up changed
    if t >= A[4]:
        ph = (t * 0.9) % 1.0
        for k in range(3):
            u = (ph + k / 3) % 1.0
            yy = 210 + u * 170
            dr.ellipse([560, yy, 580, yy + 14], fill=(255, 240, 190, 255))
            yy2 = 380 - u * 170
            dr.ellipse([620, yy2, 640, yy2 + 14], fill=(140, 220, 255, 255))
        text_a(im, (420, 216), "In — polarized", f_sm, (255, 240, 190),
               ease((t - A[4]) / 0.5))
        text_a(im, (660, 216), "Out — rewritten", f_sm, CYAN,
               ease((t - A[4]) / 0.5))
    if t >= A[7]:
        # fill factor bars — moved below the chip stack (Dec 29, 2026):
        # at y 250/330 the meter labels collided with the stack's own
        # layer labels ("Glass seal" at y ~313); at y 515/570 the rows
        # sit in verified-empty space under the stack, clear of the
        # y 640 band line.
        _meter_row(dr, im, 1080, 515, 0.90, GOLD, "LCoS — about 90% live picture",
                   ease((t - A[7]) / 0.7))
        _meter_row(dr, im, 1080, 570, 0.60, MUT,
                   "Transmissive — roughly 50 to 70%", ease((t - A[7]) / 0.7))
    if t >= A[9]:
        _band_fit(im, 640, "The gaps shrink to hairlines — the image turns smooth and film-like",
                  ease((t - A[9]) / 0.6))
    return im

def _meter_row(dr, im, x_right, yy, frac, col, lab, a):
    dr.rectangle([x_right - 300, yy, x_right, yy + 24], outline=EDGE,
                 width=2)
    dr.rectangle([x_right - 298, yy + 2, x_right - 298 + 296 * frac * a,
                  yy + 22], fill=col + (255,))
    text_a(im, (x_right - 300, yy - 14), lab, F(FR, 19), FG, a)

# ==================================================================
# BEAT 2 — Polarized Light, Three Panels, and a Black That Rests
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = BACKDROP.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    # Headline at x 92, not the usual 110 (Dec 29, 2026, M3): at
    # FB 32 this headline's ink is 728 px wide, ending at 838 from
    # x 110 — 8 px INSIDE the Wire grid chip (x0 830, live from
    # A[2] on). From x 92 the ink ends at 820, 10 px clear.
    text_a(im, (92, 84), "A projector that thinks in polarized light",
           f_big, FG, hdr_gate(t))
    # three panels fed at once
    for i, (col, lab) in enumerate([(RED, "Red panel"), (GREEN, "Green panel"),
                                    (BLUE, "Blue panel")]):
        x = 170 + i * 330
        a = ease((t - A[1]) / 0.6)
        dr.rectangle([x, 240, x + 240, 400],
                     fill=mix(BG, col, 0.35 * a) + (255,), outline=EDGE,
                     width=2)
        # polarization ticks inside the panel
        for k in range(5):
            xx = x + 30 + k * 44
            dr.line([xx, 280, xx, 360], fill=col + (int(220 * a),),
                    width=3)
        text_a(im, (x + 120, 436), lab, f_sm, FG, a, anchor="mm")
    text_a(im, (640, 500), "Three panels, one per color — all working at once",
           f_lab, FG, ease((t - A[1]) / 0.6), anchor="mm")
    if t >= A[2]:
        _chip(im, dr, (830, 96, 1230, 184), "Wire grid polarizers",
              "Wires finer than the wavelength of light",
              ease((t - A[2]) / 0.6))
    if t >= A[5]:
        # normally black: upright crystal at rest, nothing leaks
        a = ease((t - A[5]) / 0.7)
        panel_box(dr, [150, 540, 640, 660], fill=mix(BG, PANEL, a),
                  edge=mix(BG, EDGE, a))
        for k in range(7):
            xx = 200 + k * 60
            dr.line([xx, 640, xx, 580], fill=CYAN + (int(230 * a),),
                    width=4)
        text_a(im, (395, 566), "At rest: upright — normally black",
               f_sm, FG, a, anchor="mm")
        panel_box(dr, [660, 540, 1150, 660], fill=mix(BG, PANEL, a),
                  edge=mix(BG, EDGE, a))
        text_a(im, (905, 600), "No signal, no light", f_lab, GOLD, a,
               anchor="mm")
    if t >= A[8]:
        _band_fit(im, 700 - 14, "", 0)
        # moved down from y 130 (Dec 29, 2026): at y 130 the line's ink
        # ran into the Wire grid polarizers chip (830, 96, 1230, 184);
        # at y 212 it clears the chip's bottom (184) and the panels'
        # top (240) by 12 px on both sides.
        text_a(im, (640, 212), "The best native contrast of the three",
               f_big, GOLD, ease((t - A[8]) / 0.7), anchor="mm")
    return im

# ==================================================================
# BEAT 3 — Two Names Left Standing
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = BACKDROP.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Two names left standing", f_big, FG, hdr_gate(t))
    # timeline
    y = 470
    dr.line([120, y, 1180, y], fill=MUT, width=3)
    events = [
        (1997, "D-ILA — JVC", "From the Hughes light valve work", A[2], GOLD),
        (2003, "SXRD — Sony", "Full HD, then 4K panels a year later", A[1], CYAN),
        (2004, "Intel", "Announced — and cancelled the same year", A[6],
         (255, 120, 90)),
    ]
    # Fixed spread positions (Dec 29, 2026): the old year-linear map
    # put SXRD (x 968) and Intel (x 1074) close enough that their
    # name labels overlapped ("Son—Intel") and their sub-lines
    # garbled together and ran off the right frame edge. Spread
    # across the line, every label pair keeps >=40 px of clear air
    # (M4) and every sub-line stays inside the frame.
    _TL_X = {1997: 230, 2003: 620, 2004: 1030}
    for year, name, sub, at, col in events:
        x = _TL_X[year]
        a = ease((t - at) / 0.6)
        dr.ellipse([x - 8, y - 8, x + 8, y + 8], fill=col + (int(255 * a),))
        text_a(im, (x, y - 60), str(year), f_lab, FG, a, anchor="mm")
        text_a(im, (x, y + 44), name, f_lab, col, a, anchor="mm")
        # Intel's sub-line is the widest (458 px at FR 21): even spread
        # out it would sit 14 px from SXRD's sub-line and touch the
        # right frame edge, so it is staggered lower (M4) at y + 110:
        # its ink band (569-591) keeps 12 px of air under SXRD's
        # sub-line (535-557) and 16 px above the y 620 band line
        # (ink tops at ~607) — verified on the first build's frames.
        sub_y = y + 110 if year == 2004 else y + 76
        text_a(im, (x, sub_y), sub, f_sm, MUT, a, anchor="mm")
    if t >= A[3]:
        _chip(im, dr, (830, 130, 1230, 218), "Canon XEED",
              "Built them too — models have left production",
              ease((t - A[3]) / 0.6), title_col=(200, 200, 205))
    if t >= A[8]:
        _band_fit(im, 620, "It retreated upmarket — to the home theater",
                  ease((t - A[8]) / 0.6))
    if t >= A[9]:
        text_a(im, (640, 250), "Its one great gift: native black",
               f_big, GOLD, ease((t - A[9]) / 0.7), anchor="mm")
    return im

# ==================================================================
# BEAT 4 — The Bill, the Laser, and Where It Lives Now
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = BACKDROP.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "The bill comes in four parts", f_big, FG,
           hdr_gate(t))
    bills = [("Costly panels", "Starts where DLP and 3LCD leave off", A[1]),
             ("Brightness per dollar", "The polarizers throw light away",
              A[2]),
             ("Small panels", "Well under an inch — expensive optics",
              A[3]),
             ("Convergence", "Three panels must agree, pixel for pixel",
              A[4])]
    for i, (name, sub, at) in enumerate(bills):
        a = ease((t - at) / 0.6)
        x0 = 90 + (i % 2) * 580
        y0 = 170 + (i // 2) * 130
        _chip(im, dr, (x0, y0, x0 + 540, y0 + 108), name, sub, a,
              title_col=(245, 245, 240))
    if t >= A[6]:
        cards = [("Z Phosphor", "Sony's laser phosphor", A[7]),
                 ("BLU-Escent", "JVC's laser phosphor", A[7]),
                 ("20,000 hours", "The lasers' rated life", A[6])]
        for i, (name, sub, at) in enumerate(cards):
            a = ease((t - at) / 0.6)
            x0 = 90 + i * 390
            _chip(im, dr, (x0, 460, x0 + 360, 548), name, sub, a)
    # Band line end-gated at A[13] (M2 idiom) so the closing line
    # owns the bottom zone alone (M5) — and the closing line itself
    # moved off the headline (Dec 29, 2026): it used to sit at
    # (640, 130), ON "The bill comes in four parts". Its text is the
    # corrected handoff to Ep78 Paint (owner-approved correction,
    # Dec 29, 2026), matching the re-recorded beat 4 close.
    if A[9] <= t < A[13]:
        _band_fit(im, 640, "Flagship home cinema — and simulators that prize its blacks",
                  ease((t - A[9]) / 0.6))
    if t >= A[13]:
        text_a(im, (640, 600), "Next — how does paint work?",
               f_big, GOLD, ease((t - A[13]) / 0.7), anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
