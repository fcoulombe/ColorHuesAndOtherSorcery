"""Animated clips for the SDR in DaVinci Resolve episode — What is
SDR in DaVinci Resolve? (1280x720).

Created Dec 30, 2026, with the episode (Ep162, Color in Software
appendix). Four beats rendered at FULL segment length (no looping
in the build), 30 fps true unique frames, timed from the ASR
sentence anchors in timings.json.

The demos are schematic diagrams, NOT fake app screenshots: a
three-card diagram of the input / timeline / output color spaces
over the backdrop plate, with values flowing between the cards
(beat 1); a timeline strip whose differently tagged camera clips
are normalized into one timeline-space gradient as they pass the
timeline card (beat 2); an input/output mapping table drawn as
labeled arrows — three camera inputs, one timeline, three
outputs (beat 3); and one timeline fanning out to three screen
cards with different output settings while the timeline itself
stays unchanged (beat 4). Plate renderings on the screen cards
are computed display transforms of the same source numbers.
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
GREEN = (110, 220, 130); BLUE = (110, 150, 255)

def _font(cands, size):
    for p in cands:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    raise FileNotFoundError(cands)

_DEJA_B = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
           os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf")]
_DEJA = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
         os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf")]
def FB(size): return _font(_DEJA_B, size)
def FR(size): return _font(_DEJA, size)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# The build overlays the beat's header pill over the clip's first
# ~2.9 s; in-scene top-zone text stays at alpha 0 until the pill is
# gone — gate it with hdr_gate().
HDR_CLEAR = 3.0


def hdr_gate(t, fade=0.8):
    return ease((t - HDR_CLEAR) / fade)


TAIL_PAD = {1: 0.1, 2: 0.31, 3: 0.46}  # placeholder; mirrors panels.TAIL_PAD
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

def tw(font, text):
    return _scratch.textlength(text, font=font)

def _band_fit(im, y, s, alpha, size=26, max_w=1170):
    sz = size
    while sz > 17 and tw(FB(sz), s) > max_w:
        sz -= 1
    text_a(im, (W / 2, y), s, FB(sz), FG, alpha, anchor="mm")

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def outline_box(dr, box, edge=EDGE, r=14, width=2):
    """Outline only — for boxes drawn OVER a pasted demo image
    (panel_box would fill over the demo with opaque PANEL)."""
    dr.rounded_rectangle(box, r, outline=edge, width=width)

def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=3)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

def _fit_font(bold, size, text, max_w):
    while size > 10 and tw(FB(size) if bold else FR(size), text) > max_w:
        size -= 1
    return FB(size) if bold else FR(size)

def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(True, 30, title, max_w), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(False, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(True, 32, title, max_w),
               title_col, alpha, anchor="mm")

def _bottom_band():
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

_TJ = None

def word_start(idx, s, w):
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]



# ==================================================================
# Computed helpers for this episode.
# B: the photographic backdrop plate, float 0..1.
# ==================================================================
def _load_backdrop():
    im = Image.open(os.path.join(HERE, "plates", "backdrop.png")).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255.0

B = _load_backdrop()

def tint(arr, gains):
    """Per-channel gain — a clip's private camera tint, computed."""
    g = np.array(gains, dtype=np.float32)
    return np.clip(arr * g[None, None, :], 0, 1)

def gamma(arr, exp):
    """A power-curve interpretation / conversion, computed."""
    return np.clip(arr, 0, 1) ** np.float32(exp)

def tone(arr, gain, gamma_exp, warmth):
    """One display rendering: gain, curve and warmth, computed."""
    out = gamma(arr, gamma_exp) * np.float32(gain)
    return tint(out, warmth)

def to_img(arr):
    return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")

def paste(im, arr, box):
    sub = to_img(arr).resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS)
    im.alpha_composite(sub, (box[0], box[1]))

def label(im, x, y, s, alpha=1.0, size=21, col=None, bold=True, anchor="mm"):
    text_a(im, (x, y), s, _fit_font(bold, size, s, 560), col or FG, alpha, anchor=anchor)

def base():
    return Image.new("RGBA", (W, H), BG + (255,))

def full_plate(im, arr, dim=1.0):
    paste(im, arr * dim, (0, 0, W, H))

def stamp(im, cx, cy, s, alpha=1.0, col=None):
    f = _fit_font(True, 22, s, 300)
    wdt = tw(f, s) + 28
    dr = ImageDraw.Draw(im)
    panel_box(dr, (cx - wdt / 2, cy - 20, cx + wdt / 2, cy + 20),
              fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    text_a(im, (cx, cy), s, f, col or FG, alpha, anchor="mm")

MENU_CARDS = [("Input Color Space", "What Each Clip Is"),
              ("Timeline Color Space", "Where the Grade Lives"),
              ("Output Color Space", "The Screen It Meets")]
CARD_BOXES = [(60, 250, 400, 400), (470, 250, 810, 400), (880, 250, 1220, 400)]

def _menu_cards(im, dr, alpha=1.0, highlight=-1, flow=-1.0):
    """The three RCM menus as cards over the plate, arrows between
    them; `flow` (0..1) rides a value dot along the arrows."""
    for i, ((title, sub), box) in enumerate(zip(MENU_CARDS, CARD_BOXES)):
        edge = GOLD if i == highlight else EDGE
        _chip(im, dr, box, title, sub, alpha, GOLD if i == highlight else FG)
        if i == highlight:
            outline_box(dr, box, edge=GOLD, width=4)
    for i in range(2):
        x0 = CARD_BOXES[i][2] + 8; x1 = CARD_BOXES[i + 1][0] - 8
        arrow(dr, (x0, 325), (x1, 325), fill=MUT, width=4)
        if flow >= 0:
            fx = x0 + (x1 - x0) * flow
            dr.ellipse((fx - 9, 316, fx + 9, 334), fill=GOLD)

# ==================================================================
# BEAT 1 — Three Menus That Decide Everything
# ==================================================================
def beat1(t):
    a = anchors(1)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        full_plate(im, B)
        g = hdr_gate(t)
        text_a(im, (W / 2, 300), "The Pipeline, Inside One Program", FB(46), FG, g, anchor="mm")
        text_a(im, (W / 2, 362), "identify the input — work in one space — render for the output",
               FR(24), MUT, g, anchor="mm")
    elif t < a[2]:
        full_plate(im, B, 0.55)
        dr = ImageDraw.Draw(im)
        _menu_cards(im, dr)
        label(im, 640, 470, "DaVinci Resolve — the Grading Tool", 1.0, 24)
    elif t < a[3]:
        # the unmanaged way: three clips, three private tints, no cards
        gains = [(1.16, 0.90, 0.80), (0.85, 1.06, 1.16), (1.02, 0.84, 1.20)]
        for i, gn in enumerate(gains):
            x0 = 70 + i * 400
            paste(im, tint(B, gn), (x0, 210, x0 + 360, 430))
            outline_box(dr, (x0, 210, x0 + 360, 430))
            label(im, x0 + 180, 466, "Its Own Camera's Encoding", 1.0, 18)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "The Unmanaged Way — the Grade Becomes a Rumor",
               FB(28), FG, 1.0, anchor="mm")
    elif t < a[4]:
        # one settings page: a schematic panel with three menu rows
        panel_box(dr, (340, 150, 940, 520))
        label(im, 640, 195, "Project Settings — One Page", 1.0, 24)
        for i, (title, sub) in enumerate(MENU_CARDS):
            y0 = 235 + i * 90
            outline_box(dr, (380, y0, 900, y0 + 66))
            label(im, 410, y0 + 33, title, 1.0, 21, anchor="lm")
            label(im, 880, y0 + 33, sub, 1.0, 16, col=MUT, anchor="rm")
    elif t < a[5]:
        full_plate(im, B, 0.55)
        dr = ImageDraw.Draw(im)
        u = (t - a[4]) % 1.6 / 1.6  # a value riding the arrows, computed from time
        seg = 0 if u < 0.5 else 1
        _menu_cards(im, dr, flow=(u * 2) % 1.0 if seg == 0 else -1.0)
        if seg == 1:
            x0 = CARD_BOXES[1][2] + 8; x1 = CARD_BOXES[2][0] - 8
            fx = x0 + (x1 - x0) * ((u * 2) % 1.0)
            dr.ellipse((fx - 9, 316, fx + 9, 334), fill=GOLD)
        label(im, 640, 470, "Resolve Color Management Takes Over the Conversions", 1.0, 22)
    else:
        full_plate(im, B, 0.55)
        dr = ImageDraw.Draw(im)
        _menu_cards(im, dr)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Three Menus Decide Everything", FB(30), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — The Timeline Is the Working Space
# ==================================================================
CAM_GAINS = [(1.16, 0.90, 0.80), (0.85, 1.06, 1.16), (1.02, 0.84, 1.20),
             (0.90, 1.16, 0.92), (1.20, 1.10, 0.84)]
CAM_TAGS = ["Camera One Log", "Camera Two Log", "Camera Three Log",
            "Camera Four Log", "Camera Five Log"]

def _timeline_strip(im, dr, y=300, normalized=0.0):
    """Five clip segments on one strip; each starts in its camera's
    computed tint and, as `normalized` rises, cross-fades into the
    one shared timeline-space rendering of the same plate."""
    shared = gamma(B, 1 / 2.2)
    for i, gn in enumerate(CAM_GAINS):
        x0 = 60 + i * 236
        own = tint(B, gn)
        arr = own * (1 - normalized) + shared * normalized
        paste(im, arr, (x0, y, x0 + 212, y + 130))
        outline_box(dr, (x0, y, x0 + 212, y + 130))
        lab = CAM_TAGS[i] if normalized < 0.5 else "Timeline Space"
        label(im, x0 + 106, y + 158, lab, 1.0, 16)

def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _chip(im, dr, (340, 200, 940, 360), "Timeline Color Space", "The Single Working Space", 1.0)
        _timeline_strip(im, dr, y=410)
    elif t < a[2]:
        # schematic gamuts: a wide container triangle, a camera
        # triangle inside it — the space is Resolve's own
        cx, cy = 640, 360
        wide = [(cx - 260, cy + 170), (cx, cy - 220), (cx + 260, cy + 170)]
        cam = [(cx - 130, cy + 120), (cx + 10, cy - 90), (cx + 150, cy + 120)]
        dr.polygon(wide, outline=CYAN, width=4)
        dr.polygon(cam, outline=GOLD, width=3)
        label(im, cx, cy + 225, "DaVinci Wide Gamut — DaVinci Intermediate", 1.0, 23)
        label(im, cx + 330, cy - 170, "The Working Space", 1.0, 18, col=CYAN)
        label(im, cx - 320, cy + 60, "What Cameras Capture", 1.0, 18, col=GOLD)
        label(im, cx, 130, "Introduced in Twenty Twenty", hdr_gate(t), 20, col=MUT)
    elif t < a[3]:
        cx, cy = 640, 360
        wide = [(cx - 260, cy + 170), (cx, cy - 220), (cx + 260, cy + 170)]
        cam = [(cx - 130, cy + 120), (cx + 10, cy - 90), (cx + 150, cy + 120)]
        dr.polygon(wide, outline=CYAN, width=4)
        dr.polygon(cam, outline=GOLD, width=3)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Built Larger Than Cameras Can Capture — Nothing Clips",
               FB(27), FG, 1.0, anchor="mm")
    elif t < a[4]:
        # the log-style encoding: a computed log curve spreading
        # code values, shadows and highlights kept workable
        x0, y0, x1, y1 = 240, 140, 1040, 540
        dr.line((x0, y1, x1, y1), fill=FG, width=3)
        dr.line((x0, y1, x0, y0), fill=FG, width=3)
        pts = []
        for k in range(101):
            u = k / 100.0
            v = math.log1p(u * 15.0) / math.log1p(15.0)  # the log-style curve, computed
            pts.append((x0 + u * (x1 - x0), y1 - v * (y1 - y0)))
        dr.line(pts, fill=GOLD, width=5)
        label(im, 640, 105, "DaVinci Intermediate — a Log-Style Encoding", hdr_gate(t), 24)
        label(im, 330, 590, "Shadows", 1.0, 20)
        label(im, 950, 590, "Highlights", 1.0, 20)
        label(im, 640, 596 - 26, "", 0.0, 1)
    elif t < a[5]:
        # clips pass the timeline card and normalize into one space
        u = ease((t - a[4]) / max(a[5] - a[4], 0.1))
        _chip(im, dr, (470, 120, 810, 230), "Timeline", "One Space", 1.0)
        _timeline_strip(im, dr, y=300, normalized=u)
    else:
        tools = ["Nodes", "Wheels", "Curves", "Qualifier", "Window"]
        _chip(im, dr, (240, 150, 1040, 280), "Every Tool Works in That Space",
              "Color-Space Aware", 1.0)
        for i, name in enumerate(tools):
            x0 = 52 + i * 240
            _chip(im, dr, (x0, 340, x0 + 216, 450), name, "", 1.0)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Five Cameras Behave Like One Camera", FB(29), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 3 — What Goes In, What Comes Out
# ==================================================================
INPUTS = [("ARRI Log", (1.16, 0.90, 0.80)), ("Sony Log", (0.85, 1.06, 1.16)),
          ("Rec. 709 Clip", (1.02, 0.84, 1.20))]
OUTPUTS = [("SDR Screen", "Rec. 709"), ("Broadcast", "Television File"),
           ("Web", "Streaming Version")]

def _io_table(im, dr, focus="both", tag_stamp=False):
    """The mapping table as arrows: three inputs -> one timeline
    -> three outputs, every arrow labeled with its transform kind."""
    for i, (name, gn) in enumerate(INPUTS):
        y0 = 150 + i * 170
        x0 = 60
        paste(im, tint(B, gn), (x0, y0, x0 + 220, y0 + 120))
        outline_box(dr, (x0, y0, x0 + 220, y0 + 120))
        label(im, x0 + 110, y0 + 148, name, 1.0, 18)
        arrow(dr, (300, y0 + 60), (450, 330), fill=CYAN, width=3)
    _chip(im, dr, (470, 260, 810, 400), "Timeline", "DaVinci Wide Gamut", 1.0)
    label(im, 385, 200, "Input Transform", 1.0, 18, col=CYAN)
    for i, (name, sub) in enumerate(OUTPUTS):
        y0 = 150 + i * 170
        x0 = 1000
        arr = tone(B, 0.95, 1 / 2.2, (1.0, 1.0, 1.0)) if i == 0 else \
            tone(B, 0.90, 1 / 2.0, (1.05, 1.0, 0.95)) if i == 1 else \
            tone(B, 1.05, 1 / 2.4, (0.95, 1.0, 1.08))
        paste(im, arr, (x0, y0, x0 + 220, y0 + 120))
        outline_box(dr, (x0, y0, x0 + 220, y0 + 120))
        label(im, x0 + 110, y0 + 148, f"{name} — {sub}" if i == 0 else name, 1.0, 18)
        arrow(dr, (830, 330), (980, y0 + 60), fill=GOLD, width=3)
    label(im, 905, 200, "Output Transform", 1.0, 18, col=GOLD)
    if tag_stamp:
        stamp(im, 170, 120, "Tag Corrected by Hand", 1.0, GREEN)

def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _io_table(im, dr)
        label(im, 640, 90, "What Goes In Is Decided Clip by Clip", hdr_gate(t), 26)
    elif t < a[2]:
        _io_table(im, dr, tag_stamp=True)
        label(im, 640, 90, "Metadata Where It Can — Corrected by Hand Where It Cannot",
              hdr_gate(t), 21)
    elif t < a[3]:
        _io_table(im, dr)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Converted Once — Never Twice, Never Silently",
               FB(28), FG, 1.0, anchor="mm")
    elif t < a[4]:
        _chip(im, dr, (140, 240, 600, 400), "Arrived In", "The Space Each Clip Came From", 1.0)
        _chip(im, dr, (680, 240, 1140, 400), "Graded In", "The Space It Is Graded In", 1.0)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Two Facts the Unmanaged Workflow Never Wrote Down",
               FB(27), FG, 1.0, anchor="mm")
    elif t < a[5]:
        _io_table(im, dr)
        label(im, 1110, 90, "The Deliverable: a Rec. 709 Screen", hdr_gate(t), 22, col=GOLD)
    else:
        rows = [("Input", "Declared"), ("Timeline", "Declared"), ("Output", "Declared")]
        for i, (name, verdict) in enumerate(rows):
            y0 = 170 + i * 130
            _chip(im, dr, (340, y0, 940, y0 + 100), name, verdict, 1.0,
                  GOLD if i == 2 else FG)
            dr.line((880, y0 + 38, 898, y0 + 58), fill=GREEN, width=5)
            dr.line((898, y0 + 58, 922, y0 + 26), fill=GREEN, width=5)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Three Declared Answers — Checked in That Order",
               FB(28), FG, 1.0, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — Mastering Means Choosing the Screen
# ==================================================================
SCREENS = [("SDR Monitor", "Output: Rec. 709", (0.95, 1 / 2.2, (1.0, 1.0, 1.0))),
           ("Broadcast", "Output: Television", (0.90, 1 / 2.0, (1.05, 1.0, 0.95))),
           ("Phone", "Output: Web / Phone", (1.05, 1 / 2.4, (0.95, 1.0, 1.08)))]

def _fan(im, dr, highlight=-1):
    """One timeline card fanning out to three screen cards; the
    timeline card is drawn identically whatever is highlighted."""
    _chip(im, dr, (60, 260, 400, 420), "Timeline", "The Grade — Unchanged", 1.0)
    for i, (name, sub, (gain, gexp, warm)) in enumerate(SCREENS):
        y0 = 130 + i * 200
        x0 = 880
        arr = tone(B, gain, gexp, warm)
        paste(im, arr, (x0, y0, x0 + 300, y0 + 150))
        outline_box(dr, (x0, y0, x0 + 300, y0 + 150),
                    edge=GOLD if i == highlight else EDGE, width=4 if i == highlight else 2)
        label(im, x0 + 150, y0 + 178, name, 1.0, 19)
        label(im, x0 + 150, y0 - 24, sub, 1.0, 15, col=GOLD if i == highlight else MUT)
        arrow(dr, (420, 340), (860, y0 + 75), fill=GOLD if i == highlight else MUT, width=3)

def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[1]:
        _chip(im, dr, (340, 240, 940, 400), "Mastering", "Choosing the Screen — Last", 1.0)
    elif t < a[2]:
        _chip(im, dr, (290, 220, 990, 420), "The Timeline Grade", "Lives Above Any Deliverable", 1.0)
        stamp(im, 640, 500, "Never Baked to a Screen", 1.0, GOLD)
    elif t < a[3]:
        # the output menu cycles; the timeline card never changes
        span = max(a[3] - a[2], 0.1)
        hi = min(2, int((t - a[2]) / span * 3))
        _fan(im, dr, highlight=hi)
        label(im, 640, 90, "Change the Output — the Grade Stays", hdr_gate(t), 24)
    elif t < a[4]:
        _fan(im, dr)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "One Timeline — Every Version from the Same Decisions",
               FB(27), FG, 1.0, anchor="mm")
    elif t < a[5]:
        _chip(im, dr, (60, 240, 400, 400), "Settings Page", "The Three Menus", 1.0)
        _chip(im, dr, (470, 240, 810, 400), "Aces Mode", "The Same Menus, in Aces", 1.0)
        _chip(im, dr, (880, 240, 1220, 400), "Node Sandwich", "Input — Grade — Output", 1.0)
        label(im, 640, 480, "Three Ways to Hold the Same Pipeline", 1.0, 22)
    elif t < a[6]:
        steps = ["Identify the Source", "Work in One Honest Space", "Render at the End"]
        for i, s in enumerate(steps):
            x0 = 52 + i * 400
            _chip(im, dr, (x0, 270, x0 + 376, 390), s, "", 1.0)
            if i < 2:
                arrow(dr, (x0 + 384, 330), (x0 + 392, 330), fill=MUT, width=3)
    else:
        full_plate(im, B)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Next: What is HDR in DaVinci Resolve?",
               FB(29), FG, 1.0, anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("DAVINCI RESOLVE SDR CLIPS DONE")
