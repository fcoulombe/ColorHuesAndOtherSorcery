"""Animated programmatic clips for Episode 19 — What is Dolby Vision? (1280x720).

Created Dec 4, 2026, from the owner-approved script draft of Dec 3,
2026 (with the two spoken-reference fixes; see manifest.md). Four
beats, one animated diagram each, rendered at FULL segment length
(no looping in the build), 30 fps true unique frames, timed from the
ASR sentence anchors in timings.json. Visual notes follow the draft
AS CORRECTED: the PQ-curve block is Episode 17's material and is
labelled "ST 2084 — PQ" on screen — no episode numbers ever appear
on screen (series rule).

  Beat 1 — a layer stack builds: the PQ curve block (ST 2084 — open
  standard) as the base layer with a 12-bit badge; an enhancement
  layer slab slides in on top (dual-layer heritage), then dissolves
  away, leaving the single PQ layer plus a slim metadata envelope
  clipped to its side.
  Beat 2 — a film strip of scenes under ONE static HDR10 card (ST
  2086 / MaxCLL / MaxFALL) while a television guesses its tone curve;
  the strip re-runs with a trim card clipped to EACH scene, authored
  at a colourist's desk; the television reads the card matching its
  own "1,000-nit class" badge and its curve redraws to follow it.
  Beat 3 — two parallel pipelines from one shared master: the upper
  path carries a Dolby badge and a "licensed" stamp, the lower an
  HDR10+ badge and an "open — royalty-free" stamp (SMPTE ST
  2094-40); both run scene-by-scene metadata cards and arrive at two
  televisions showing near-identical pictures. No winner is
  highlighted; both paths stay equally lit.
  Beat 4 — a chain of five blocks (authoring tools, mastering
  display, encoder, decoder, display) with a certification stamp
  landing on each link and a licence tag hanging from the chain; the
  closing shot splits: the bare PQ curve alone ("a standard — free
  to use") vs the same curve inside the full certified chain
  ("a product").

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
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.16, 2: 0.38, 3: 0.30}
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

# PQ EOTF (ST 2084) — the Episode 17 curve, reused as the base block.
M1 = 0.1593017578125; M2 = 78.84375
C1 = 0.8359375; C2 = 18.8515625; C3 = 18.6875

def pq_eotf(n):
    n = clamp(n)
    nm = n ** (1.0 / M2)
    num = max(nm - C1, 0.0)
    den = C2 - C3 * nm
    return 10000.0 * (num / den) ** (1.0 / M1) if num > 0 else 0.0

def pq_curve_pts(x0, y0, w, h, n=49):
    """Points of the PQ curve inside a box (log-luminance y axis)."""
    pts = []
    for i in range(n):
        c = i / (n - 1)
        lum = max(pq_eotf(c), 0.1)
        ly = (math.log10(lum) + 1.0) / 5.0  # 0.1 .. 10,000 nits
        pts.append((x0 + w * c, y0 + h - h * ly))
    return pts

def stamp(dr, cx, cy, text, font, col, alpha=1.0, angle_box=None):
    """A certification-style stamp: rounded outline + text."""
    wdt = tw(font, text) + 28
    box = [cx - wdt / 2, cy - 20, cx + wdt / 2, cy + 20]
    c = tuple(int(round(a + (b - a) * 0)) for a, b in zip(col, col))
    dr.rounded_rectangle(box, 8, outline=col, width=3)
    return box

# ==================================================================
# BEAT 1 — PQ, plus intent
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 34); f_tick = F(FR, 19)

    # headline (sentences 1-2) — fades in after the build's topic
    # header leaves the top band (2.9 s), so the two never overlap
    ha = ease((t - 3.0) / 0.8) if t >= 3.0 else 0.0
    text_a(im, (W / 2, 92), "Dolby Vision — the first HDR format · 2014",
           f_big, FG, ha, anchor="mm")
    text_a(im, (W / 2, 132), "it reached the market before HDR10 existed",
           f_sm, MUT, ease((t - A[1]) / 0.7) if t >= A[1] else 0.0, anchor="mm")

    # ---- base layer slab (the PQ block) ----
    bx0, bx1 = 240, 1040
    base_y0, base_y1 = 400, 560
    bu = ease_out(clamp((t - A[1]) / max(0.1, (A[3] - A[1]) * 0.8))) if t >= A[1] else 0.0
    if bu > 0:
        wdt = (bx1 - bx0) * bu
        panel_box(dr, (bx0, base_y0, bx0 + wdt, base_y1), fill=PANEL, edge=CYAN)
        if bu > 0.85:
            # the PQ curve inside the slab
            pts = pq_curve_pts(bx0 + 36, base_y0 + 26, 300, 108)
            dr.line(pts, fill=CYAN, width=3)
            text_a(im, (bx0 + 370, base_y0 + 30), "ST 2084 — PQ", f_lab, FG)
            text_a(im, (bx0 + 370, base_y0 + 68), "base layer — the same curve",
                   f_sm, MUT)
            text_a(im, (bx0 + 370, base_y0 + 100), "open standard", f_sm, GREEN)
    # 12-bit badge (sentence 4)
    if t >= A[3]:
        ba = ease((t - A[3]) / 0.5)
        dr.rounded_rectangle([bx1 - 150, base_y0 - 52, bx1 - 20, base_y0 - 8], 10,
                             fill=mix(BG, (44, 36, 10), ba),
                             outline=mix(BG, GOLD, ba), width=2)
        text_a(im, (bx1 - 85, base_y0 - 30), "12-bit", f_lab, GOLD, ba, anchor="mm")

    # ---- enhancement layer (sentence 5): slides in, then dissolves ----
    if t >= A[4]:
        slide = ease_out(clamp((t - A[4]) / 1.2))
        diss = ease(clamp((t - A[5]) / 1.6)) if t >= A[5] else 0.0
        ex1 = bx0 + (bx1 - bx0) * slide
        ey0, ey1 = 268, 384
        if diss < 1.0:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            ld.rounded_rectangle([bx0, ey0, ex1, ey1], 14,
                                 fill=PANEL + (255,), outline=GOLD + (255,), width=2)
            lay.putalpha(lay.split()[3].point(lambda v: int(v * (1 - diss))))
            im.alpha_composite(lay)
            dr = ImageDraw.Draw(im)
            if slide > 0.9:
                text_a(im, (bx0 + 36, ey0 + 24), "enhancement layer", f_lab, FG,
                       1 - diss)
                text_a(im, (bx0 + 36, ey0 + 62),
                       "dual-layer profiles (heritage) — rebuilds the full-quality picture",
                       f_sm, MUT, 1 - diss)
        if diss > 0.4:
            text_a(im, (W / 2, 300), "most delivery today: a single layer of PQ",
                   f_lab, FG, ease((diss - 0.4) / 0.6), anchor="mm")

    # ---- metadata envelope (sentence 6) ----
    if t >= A[5]:
        ma = ease((t - A[5]) / 0.8)
        ex0, ex1b = bx1 + 24, bx1 + 196
        ey0, ey1 = base_y0, base_y1
        panel_box(dr, (ex0, ey0, ex0 + (ex1b - ex0) * ma, ey1),
                  fill=(26, 22, 34), edge=GOLD)
        if ma > 0.8:
            text_a(im, (ex0 + 14, ey0 + 18), "metadata", f_lab, GOLD)
            text_a(im, (ex0 + 14, ey0 + 58), "authored", f_sm, FG)
            text_a(im, (ex0 + 14, ey0 + 86), "shot by shot", f_sm, FG)
            dr.line([ex0 + 60, ey0, ex0 + 60, ey0 - 26], fill=GOLD, width=2)
            text_a(im, (ex0 + 60, ey0 - 52), "the intent", f_sm, GOLD, anchor="mm")

    # ---- closing (sentences 7-8) ----
    if t >= A[6]:
        text_a(im, (330, 648), "The curve is open.", f_lab, FG,
               ease((t - A[6]) / 0.6), anchor="mm")
    if t >= A[7]:
        text_a(im, (950, 648), "The intent is the product.", f_lab, GOLD,
               ease((t - A[7]) / 0.6), anchor="mm")
    return im

# ==================================================================
# BEAT 2 — Trims
# ==================================================================
SCENE_COLS = [(70, 90, 140), (150, 90, 60), (60, 130, 80), (140, 130, 60),
              (100, 70, 140), (60, 120, 130)]

def _film_strip(dr, x0, y, w, h, cards=None, card_alpha=1.0, f_sm=None):
    n = 6
    cw = (w - (n - 1) * 10) / n
    for i in range(n):
        x = x0 + i * (cw + 10)
        dr.rounded_rectangle([x, y, x + cw, y + h], 8, fill=SCENE_COLS[i],
                             outline=EDGE, width=2)
        # sprocket holes
        for k in range(3):
            dr.rectangle([x + 8 + k * (cw - 16) / 2, y + 6, x + 16 + k * (cw - 16) / 2, y + 13],
                         fill=BG)
        if cards and i in cards:
            cy = y - 64
            dr.rounded_rectangle([x, cy, x + cw, cy + 52], 8,
                                 fill=(26, 22, 34), outline=GOLD, width=2)
            if card_alpha > 0.6:
                text_a_cur = f_sm
                dr.text((x + cw / 2, cy + 26), "trim", font=f_sm, fill=GOLD,
                        anchor="mm")

def _tv_block(dr, im, x, y, w, h, mode, t, f_lab, f_sm):
    """A television: mode 'guess' wobbles a dashed curve; mode 'follow'
    draws the solid curve the trim card dictates."""
    panel_box(dr, (x, y, x + w, y + h))
    gx0, gy0, gw, gh = x + 30, y + h - 36, w - 160, h - 80
    dr.line([gx0, gy0, gx0 + gw, gy0], fill=EDGE, width=2)
    dr.line([gx0, gy0, gx0, gy0 - gh], fill=EDGE, width=2)
    if mode == "guess":
        wob = 0.10 * math.sin(t * 2.2)
        pts = []
        for i in range(33):
            u = i / 32
            pts.append((gx0 + gw * u, gy0 - gh * ((u + wob * u * (1 - u)) ** 1.6)))
        # dashed guess curve
        for i in range(0, len(pts) - 1, 2):
            dr.line([pts[i], pts[i + 1]], fill=RED, width=3)
        text_a(im, (x + 30, y + 16), "the television guesses", f_sm, RED)
    else:
        pts = [(gx0 + gw * (i / 32), gy0 - gh * ((i / 32) ** 2.0))
               for i in range(33)]
        dr.line(pts, fill=GREEN, width=3)
        text_a(im, (x + 30, y + 16), "the television follows the trims", f_sm, GREEN)
    # display-class badge
    dr.rounded_rectangle([x + w - 172, y + 14, x + w - 14, y + 50], 8,
                         outline=CYAN, width=2)
    dr.text((x + w - 93, y + 32), "1,000-nit class", font=F(FR, 15), fill=CYAN,
            anchor="mm")

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)

    sx0, sy, sw, sh = 110, 300, 1060, 120
    if t < A[4]:
        # ---- static phase: ONE card over the whole strip ----
        ca = ease((t - A[0]) / 0.7)
        panel_box(dr, (330, 140, 950, 246), fill=(24, 24, 30),
                  edge=mix(BG, EDGE, ca))
        if ca > 0.7:
            text_a(im, (640, 162), "HDR10 — static metadata",
                   f_lab, FG, anchor="mm")
            text_a(im, (640, 198), "ST 2086 · MaxCLL · MaxFALL", f_lab, CYAN, anchor="mm")
            text_a(im, (640, 228), "one description for the whole film", f_tick, MUT, anchor="mm")
        _film_strip(dr, sx0, sy, sw, sh, f_sm=f_sm)
        text_a(im, (sx0, sy + sh + 16), "every scene, the same numbers", f_sm, MUT,
               ease((t - A[1]) / 0.7) if t >= A[1] else 0.0)
        # analysis callouts (sentence 4)
        if t >= A[3]:
            aa = ease((t - A[3]) / 0.7)
            text_a(im, (sx0, 470), "analysis: every scene measured — brightest pixel · averages · colour volume",
                   f_sm, FG, aa)
        _tv_block(dr, im, 340, 520, 600, 170, "guess", t, f_lab, f_sm)
        return im

    # ---- dynamic phase: a trim card on EACH scene ----
    text_a(im, (W / 2, 92), "Dolby Vision — trims, authored scene by scene",
           f_big, FG, ease((t - A[5]) / 0.7), anchor="mm")
    # colourist desk block (sentence 5 tail)
    da = ease((t - A[4]) / 0.8) if t >= A[4] else 0.0
    panel_box(dr, (110, 124, 470, 202), fill=PANEL, edge=mix(BG, GOLD, da))
    if da > 0.6:
        text_a(im, (128, 140), "colourist's desk — trims authored", f_sm, FG)
        text_a(im, (128, 170), "checked against real target displays", f_tick, MUT)
    cards = {}
    prog = clamp((t - A[4] - 1.0) / max(0.1, (A[6] - A[4]) * 0.85))
    for i in range(6):
        if prog * 6 >= i + 0.5:
            cards[i] = True
    _film_strip(dr, sx0, sy, sw, sh, cards=cards, f_sm=f_sm)
    text_a(im, (sx0, sy + sh + 16),
           "shot by shot — in the fullest form, frame by frame", f_sm, MUT,
           ease((t - A[4]) / 0.7))
    _tv_block(dr, im, 340, 520, 600, 170,
              "follow" if t >= A[5] else "guess", t, f_lab, f_sm)
    if t >= A[7]:
        text_a(im, (300, 700 - 34), "", f_sm, FG)  # spacer no-op
    if t >= A[7]:
        ca = ease((t - A[7]) / 0.6)
        text_a(im, (320, 668), "Static metadata describes the film.", f_sm, FG, ca,
               anchor="mm")
    if t >= A[8]:
        text_a(im, (960, 668), "Dynamic trims direct it.", f_sm, GOLD,
               ease((t - A[8]) / 0.6), anchor="mm")
    return im

# ==================================================================
# BEAT 3 — The open rival
# ==================================================================
def _gradient_chip(w, h, seed_shift=0):
    arr = np.zeros((h, w, 3), np.float32)
    xs = np.linspace(0, 1, w)[None, :]
    ys = np.linspace(0, 1, h)[:, None]
    arr[..., 0] = 0.25 + 0.65 * xs + 0.05 * seed_shift
    arr[..., 1] = 0.30 + 0.45 * (1 - ys) * xs + 0.10
    arr[..., 2] = 0.55 - 0.30 * xs + 0.15 * ys
    return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)

    # shared master (left)
    ma = ease(t / 0.8)
    panel_box(dr, (60, 270, 300, 450), fill=mix(BG, PANEL, ma), edge=mix(BG, GOLD, ma))
    if ma > 0.7:
        text_a(im, (180, 330), "one master", f_lab, FG, anchor="mm")
        text_a(im, (180, 368), "the same PQ base", f_sm, MUT, anchor="mm")
        text_a(im, (180, 396), "fed to both systems", f_sm, MUT, anchor="mm")

    # two pipelines
    paths = [
        (110, "Dolby Vision", GOLD, "licensed", None),
        (430, "HDR10+", CYAN, "open — royalty-free", "SMPTE ST 2094-40"),
    ]
    for pi, (py, name, col, stamp_txt, std_txt) in enumerate(paths):
        st = A[1] + pi * 0.4
        pa = ease((t - st) / 0.8) if t >= st else 0.0
        if pa <= 0:
            continue
        # pipe line
        dr.line([300, py + 40, 880, py + 40], fill=mix(BG, col, pa), width=4)
        arrow(dr, (860, py + 40), (884, py + 40), mix(BG, col, pa), 4)
        # badge
        dr.rounded_rectangle([330, py, 560, py + 80], 12,
                             fill=mix(BG, PANEL, pa), outline=mix(BG, col, pa), width=2)
        text_a(im, (445, py + 40), name, f_lab, FG, pa, anchor="mm")
        # scene-by-scene metadata cards travelling the pipe
        if t >= A[1]:
            for k in range(3):
                u = ((t * 0.14 + k / 3.0 + pi * 0.13) % 1.0)
                cx = 580 + u * 280
                dr.rounded_rectangle([cx, py + 22, cx + 44, py + 58], 6,
                                     fill=(26, 22, 34), outline=col, width=2)
            text_a(im, (730, py + 96), "dynamic metadata — scene by scene",
                   f_tick, MUT, pa, anchor="mm")
        # stamp
        if t >= (A[4] if pi == 1 else A[3]):
            sa = ease((t - (A[4] if pi == 1 else A[3])) / 0.6)
            scol = mix(BG, col, sa)
            dr.rounded_rectangle([596, py + 118, 596 + tw(f_sm, stamp_txt) + 28, py + 158],
                                 8, outline=scol, width=3)
            text_a(im, (610, py + 128), stamp_txt, f_sm, col, sa)
            if std_txt:
                text_a(im, (610, py + 166), std_txt, f_tick, MUT, sa)
        # television at the end of the path
        chip = _gradient_chip(150, 100, seed_shift=(0.01 if pi == 1 else 0.0))
        chip.putalpha(chip.split()[3].point(lambda v: int(v * pa)))
        im.alpha_composite(chip, (920, py - 10))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([916, py - 14, 1074, py + 94], 8, outline=mix(BG, EDGE, pa), width=2)
    if t >= A[1]:
        text_a(im, (997, 72), "same master", f_sm, GOLD,
               ease((t - A[6]) / 0.7) if t >= A[6] else 0.35, anchor="mm")
    # ownership lines (sentences 3-5)
    if t >= A[2]:
        text_a(im, (70, 628), "The difference is not the idea. It is the ownership.",
               f_lab, FG, ease((t - A[2]) / 0.7))
    # badges on the box (sentence 9)
    if t >= A[8]:
        ba = ease((t - A[8]) / 0.7)
        labels = ["Dolby Vision only", "HDR10+ only", "both"]
        for i, lab in enumerate(labels):
            x = 330 + i * 200
            dr.rounded_rectangle([x, 316, x + 184, 364], 10,
                                 outline=mix(BG, EDGE, ba), width=2)
            text_a(im, (x + 92, 340), lab, f_tick, FG, ba, anchor="mm")
        text_a(im, (330, 380), "a licensing decision by the manufacturer — not a technical limit",
               f_tick, MUT, ba)
    if t >= A[9]:
        text_a(im, (70, 676), "explaining, not advertising", f_sm, GOLD,
               ease((t - A[9]) / 0.7))
    return im

# ==================================================================
# BEAT 4 — A product, not just a format
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)

    if t < A[6]:
        text_a(im, (W / 2, 96), "a licensed, certified ecosystem — end to end",
               f_big, FG, ease((t - 3.0) / 0.8) if t >= 3.0 else 0.0, anchor="mm")
        # chain of five blocks
        blocks = ["authoring tools", "mastering display", "encoder",
                  "decoder", "display"]
        bx0, bw, gap, by, bh = 60, 216, 20, 250, 120
        # stamp schedule: tools (A2), mastering (A3), decoder+display (A4)
        stamp_at = [A[2], A[3], A[4], A[4], A[4]]
        for i, lab in enumerate(blocks):
            x = bx0 + i * (bw + gap)
            st = A[1] + i * max(0.1, (A[2] - A[1])) / 5.0
            ba = ease((t - st) / 0.5) if t >= st else 0.0
            if ba <= 0:
                continue
            panel_box(dr, (x, by, x + bw, by + bh), fill=mix(BG, PANEL, ba),
                      edge=mix(BG, EDGE, ba))
            words = lab.split()
            if len(words) == 2:
                text_a(im, (x + bw / 2, by + 44), words[0], f_sm, FG, ba, anchor="mm")
                text_a(im, (x + bw / 2, by + 72), words[1], f_sm, FG, ba, anchor="mm")
            else:
                text_a(im, (x + bw / 2, by + 58), lab, f_sm, FG, ba, anchor="mm")
            if i < 4:
                arrow(dr, (x + bw + 2, by + bh / 2), (x + bw + gap - 2, by + bh / 2),
                      mix(BG, MUT, ba), 3)
            # certification stamp lands in turn
            if t >= stamp_at[i]:
                sa = ease((t - stamp_at[i]) / 0.45)
                scol = mix(BG, GREEN, sa)
                dr.rounded_rectangle([x + 34, by + bh + 22, x + bw - 34, by + bh + 62],
                                     8, outline=scol, width=3)
                text_a(im, (x + bw / 2, by + bh + 42), "certified", f_sm, GREEN, sa,
                       anchor="mm")
                # check mark
                cx, cy = x + bw / 2, by + bh - 26
                dr.line([cx - 14, cy, cx - 4, cy + 10], fill=mix(BG, GREEN, sa), width=4)
                dr.line([cx - 4, cy + 10, cx + 16, cy - 12], fill=mix(BG, GREEN, sa), width=4)
        # licence tag hanging from the chain
        if t >= A[4]:
            la = ease((t - A[4]) / 0.7)
            cx = bx0 + 2 * (bw + gap) + bw / 2
            dr.line([cx, by + bh + 62, cx, by + bh + 96], fill=mix(BG, GOLD, la), width=2)
            dr.rounded_rectangle([cx - 70, by + bh + 96, cx + 70, by + bh + 140], 10,
                                 fill=mix(BG, (44, 36, 10), la),
                                 outline=mix(BG, GOLD, la), width=2)
            text_a(im, (cx, by + bh + 118), "licence", f_sm, GOLD, la, anchor="mm")
        if t >= A[5]:
            text_a(im, (W / 2, 640),
                   "the same trims, the same behaviour, on every certified screen",
                   f_lab, FG, ease((t - A[5]) / 0.7), anchor="mm")
        return im

    # ---- closing split (sentences 7-10) ----
    sa = ease((t - A[6]) / 0.8)
    # left: the bare curve
    panel_box(dr, (80, 150, 580, 520), fill=mix(BG, PANEL, sa), edge=mix(BG, EDGE, sa))
    pts = pq_curve_pts(130, 210, 400, 240)
    dr.line(pts, fill=mix(BG, CYAN, sa), width=4)
    if sa > 0.7:
        text_a(im, (330, 180), "PQ — a curve", f_lab, FG, anchor="mm")
        text_a(im, (330, 478), "a standard — free to use", f_sm, CYAN, anchor="mm")
    # right: the curve inside the certified chain
    panel_box(dr, (700, 150, 1200, 520), fill=mix(BG, PANEL, sa), edge=mix(BG, GOLD, sa))
    pts = pq_curve_pts(740, 220, 190, 130)
    dr.line(pts, fill=mix(BG, CYAN, sa), width=3)
    if sa > 0.7:
        text_a(im, (950, 180), "Dolby Vision", f_lab, FG, anchor="mm")
        mini = ["tools", "master", "encode", "decode", "display"]
        for i, lab in enumerate(mini):
            x = 736 + i * 90
            dr.rounded_rectangle([x, 396, x + 82, 436], 8, outline=GOLD, width=2)
            text_a(im, (x + 41, 416), lab, F(FR, 14), FG, anchor="mm")
            dr.line([x + 24, 380, x + 34, 390], fill=GREEN, width=3)
            dr.line([x + 34, 390, x + 50, 372], fill=GREEN, width=3)
        text_a(im, (950, 478), "curve + authored intent + certified delivery",
               f_sm, GOLD, anchor="mm")
    if t >= A[8]:
        text_a(im, (W / 2, 600), "Dolby Vision is that curve, plus authored intent,",
               f_lab, FG, ease((t - A[8]) / 0.7), anchor="mm")
    if t >= A[9]:
        text_a(im, (W / 2, 644), "plus an industry arranged to deliver it intact.",
               f_lab, FG, ease((t - A[9]) / 0.7), anchor="mm")
        text_a(im, (W / 2, 690), "A product, built on top of a function.", f_lab, GOLD,
               ease((t - A[9] - 0.4) / 0.7) if t > A[9] + 0.4 else 0.0, anchor="mm")
    return im

if __name__ == "__main__":
    assert abs(pq_eotf(0.5) - 92.6) < 2.0, pq_eotf(0.5)
    assert abs(pq_eotf(1.0) - 10000) < 1.0, pq_eotf(1.0)
    print("PQ anchors OK:", round(pq_eotf(0.5), 1), round(pq_eotf(1.0), 1))
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
