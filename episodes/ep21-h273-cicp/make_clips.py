"""Animated programmatic clips for Episode 21 — What is H.273 / CICP?
(1280x720).

Created Dec 8, 2026, from the owner-approved script (script.md).
Four beats, one animated diagram each, rendered at FULL segment
length (no looping in the build), 30 fps true unique frames, timed
from the ASR sentence anchors in timings.json:

  Beat 1 — a file box filled with a grid of bare numbers; above it
  three empty label slots (Primaries / Transfer / Matrix) with
  question marks; on the last lines the slots stay empty and the
  rendered picture beside the box shifts subtly wrong (red off,
  brightness off).
  Beat 2 — three columns headed Primaries / Transfer / Matrix; rows
  land as spoken (1 -> BT.709, 9 -> BT.2020, 12 -> Display P3;
  13 -> sRGB, 16 -> PQ, 18 -> HLG; 1 -> BT.709, 9 -> BT.2020,
  0 -> RGB); closing assembly: two tag cards build digit by digit —
  "9 · 16 · 9 = HDR10" and "1 · 13 · 0 = sRGB".
  Beat 3 — the tag "9 · 16 · 9" travels into four carriers drawn in
  turn (H.264/H.265 VUI block, MP4 colr box, AV1 color config, PNG
  cICP chunk); the range flag lands beside it; final frame: a big
  "2" stamped UNSPECIFIED over an empty tag.
  Beat 4 — one picture shown twice — left read as 9-16-9 (rich,
  correct), right read as BT.709 (flat, washed, muted) — the SAME
  numbers under both; closing frame: the tag "9 · 16 · 9" stamped
  onto the file, and the correct rendering returns.

Standard-name chips (owner rule, Dec 5, 2026) fire at the ASR word
onsets of the spoken designations: beat 2 — "BT.709" and "BT.2020"
on both spoken mentions each, "ST 2084" on the spoken word "PQ";
beat 4 — "BT.709", "BT.2020". Sequential chips at one anchor never
overlap: each chip's window ends where the next begins (Context.md
standard 18).

All text is white / light grey (series rule, Nov 29, 2026: no orange
text inside episodes); colour is carried by diagram elements only.
PIL + numpy + stdlib only (the Mac build must run this).
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
import sys
sys.path.insert(0, HERE)
import panels  # noqa: E402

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
TAIL_PAD = panels.TAIL_PAD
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

_TJ = None
def _timings():
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ

def anchors(idx):
    """Sentence start times (fitted) for beat idx, from timings.json."""
    return [s["start"] for s in _timings()["beats"][idx - 1]["sentences"]]

def word_onset(idx, sent, word):
    """Fitted onset of DISPLAY word `word` (0-based) of sentence
    `sent` (0-based) in beat idx — the chip timing basis."""
    return _timings()["beats"][idx - 1]["sentences"][sent]["word_starts"][word]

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
    elif anchor == "lm":
        y = y - h / 2 + 2
    im.alpha_composite(tmp, (int(x) - 2, int(y) - 2))

def tw(font, text):
    return _scratch.textlength(text, font=font)

def fit_font(text, path, start, maxw, min_size=13):
    s = start
    while s > min_size and tw(F(path, s), text) > maxw:
        s -= 1
    return F(path, s)

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

def name_chip(im, x, y, name, sub, edge, a):
    """Timed name plate for a spoken standard designation (Dec 5,
    2026 standing rule): dark (26,26,34) rounded chip — designation
    in bold white 30 px, muted 18 px caption under it, 3 px outline
    in a standard colour — fading in over 0.35 s with a 10 px rise.
    `a` is the envelope from chip_env()."""
    if a <= 0:
        return
    f_n, f_s = F(FB, 30), F(FR, 18)
    w = int(max(tw(f_n, name), tw(f_s, sub))) + 48
    lay = Image.new("RGBA", (w + 4, 88), (0, 0, 0, 0))
    dr = ImageDraw.Draw(lay)
    dr.rounded_rectangle([2, 2, w + 2, 86], 10, fill=(26, 26, 34, 255),
                         outline=edge + (255,), width=3)
    dr.text((26, 13), name, font=f_n, fill=FG + (255,))
    dr.text((26, 53), sub, font=f_s, fill=MUT + (255,))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(lay, (int(x), int(y + (1 - ease(a)) * 10)))

def chip_env(t, onset, out_at=None, hold=3.2):
    """Chip envelope: fade+rising in from `onset` (0.35 s), hold,
    fade out over 0.6 s ending at out_at (default onset+hold)."""
    if t < onset:
        return 0.0
    a = ease((t - onset) / 0.35)
    end = out_at if out_at is not None else onset + hold
    if t > end - 0.6:
        a = min(a, ease((end - t) / 0.6))
    return a

# ------------------------------------------------------------------
# A small synthetic "picture": sky gradient, sun, hills — as an array
# (the travelling picture the label describes).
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
    if flat:  # washed out: compress toward mid grey, lift the floor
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

def wrong_arr(a):
    """The same numbers read wrong: red off, brightness off, muted."""
    a = a.copy()
    lum = (a @ np.array([0.2126, 0.7152, 0.0722]))[..., None]
    a = lum + (a - lum) * 0.55          # saturated colour lands muted
    a[..., 0] *= 0.72                    # the wrong red
    a = a * 0.92 + 0.10                  # the wrong brightness (lifted, flat)
    return np.clip(a, 0, 1)

def arr_to_img(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), "RGB")

PIC = grade_arr(make_picture(), sat=1.30, warm=0.06)
PIC_WRONG = wrong_arr(PIC)
PIC_FLAT = make_picture(flat=True)

def pic_layer(w, h, kind):
    a = {"good": PIC, "wrong": PIC_WRONG, "flat": PIC_FLAT}[kind]
    return arr_to_img(a).resize((w, h), Image.BILINEAR).convert("RGBA")

def paste_alpha(im, layer, x, y, alpha):
    if alpha <= 0.01: return
    if alpha < 0.999:
        layer = layer.copy()
        layer.putalpha(layer.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(layer, (int(x), int(y)))

# ==================================================================
# BEAT 1 — The Labeling Problem
# ==================================================================
NUMS = [[128, 64, 201, 33, 250, 12, 99, 178],
        [45, 210, 87, 156, 23, 190, 71, 134],
        [222, 18, 145, 60, 111, 39, 205, 84],
        [96, 173, 52, 238, 141, 77, 26, 195],
        [160, 41, 118, 229, 88, 152, 63, 107]]

def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 20); f_num = F(FR, 22); f_big = F(FB, 40)

    # ---- the three empty label slots ----
    slots = ["Primaries", "Transfer", "Matrix"]
    for i, name in enumerate(slots):
        x = 120 + i * 360
        a = ease((t - A[1] - i * 0.3) / 0.6) if t >= A[1] else 0.0
        if a <= 0: continue
        lay = Image.new("RGBA", (320, 92), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([2, 2, 318, 90], 10, outline=MUT + (255,), width=2)
        # dashed look: overlay BG ticks on the border
        for dx in range(14, 310, 28):
            ld.line([dx, 2, dx + 12, 2], fill=BG + (255,), width=3)
            ld.line([dx, 90, dx + 12, 90], fill=BG + (255,), width=3)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
        im.alpha_composite(lay, (x, 96))
        text_a(im, (x + 160, 122), name, f_lab, FG, a, anchor="mm")
        text_a(im, (x + 160, 160), "?", F(FB, 34), MUT, a, anchor="mm")

    # ---- the file box of bare numbers ----
    ba = ease(t / 0.8)
    box = (120, 240, 760, 560)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle(box, 14, fill=PANEL + (255,), outline=EDGE + (255,), width=2)
    ld.text((box[0] + 28, box[1] + 20), "A picture that travels — just numbers in a box",
            font=f_sm, fill=MUT + (255,))
    for r, row in enumerate(NUMS):
        for c, v in enumerate(row):
            ld.text((box[0] + 34 + c * 76, box[1] + 74 + r * 46), f"{v:3d}",
                    font=f_num, fill=FG + (255,))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * ba)))
    im.alpha_composite(lay, (0, 0))

    # ---- the rendered picture beside the box ----
    if t >= A[4]:
        pa = ease((t - A[4]) / 0.7)
        wrong_u = ease((t - A[11]) / 1.6) if t >= A[11] else 0.0
        good = pic_layer(360, 240, "good")
        if wrong_u > 0:
            wrong = pic_layer(360, 240, "wrong")
            wrong.putalpha(wrong.split()[3].point(lambda v: int(v * wrong_u)))
            good.alpha_composite(wrong, (0, 0))
        paste_alpha(im, good, 820, 240, pa)
        dr.rounded_rectangle([816, 236, 1184, 484], 8, outline=FG, width=2)
        text_a(im, (1002, 512), "Rendered from the numbers", f_sm, MUT, pa, anchor="mm")
        if wrong_u > 0:
            text_a(im, (1002, 548), "The wrong red — the wrong brightness",
                   f_sm, FG, wrong_u, anchor="mm")

    # ---- the swapchain callback ----
    if A[6] <= t < A[9]:
        a = ease((t - A[6]) / 0.6)
        if t >= A[8]:
            a = min(a, ease((A[9] + 1.2 - t) / 0.6))
        text_a(im, (440, 616), "The display was told live — at the swapchain",
               f_lab, FG, a, anchor="mm")
        text_a(im, (440, 652), "Files cannot negotiate", f_sm, MUT, a, anchor="mm")

    # ---- the dictionary title ----
    if t >= A[9]:
        a = ease((t - A[9]) / 0.7)
        text_a(im, (1002, 590), "H.273 — CICP", f_big, FG, a, anchor="mm")
        if t >= A[10]:
            a2 = ease((t - A[10]) / 0.7)
            text_a(im, (1002, 632), "A dictionary of numbers", f_sm, MUT, a2, anchor="mm")
    if t >= A[12]:
        a = ease((t - A[12]) / 0.7)
        text_a(im, (440, 630), "The numbers were fine. The label was missing.",
               fit_font("The numbers were fine. The label was missing.", FB, 25, 620),
               FG, a, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — Three Numbers
# ==================================================================
COLS = [
    ("Primaries", [(1, "BT.709"), (9, "BT.2020"), (12, "Display P3")], 2),
    ("Transfer", [(13, "sRGB"), (16, "PQ"), (18, "HLG")], 3),
    ("Matrix", [(1, "BT.709"), (9, "BT.2020"), (0, "RGB")], 4),
]

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_head = F(FB, 30); f_num = F(FB, 34); f_name = F(FB, 27); f_sm = F(FR, 20)

    if t >= A[1]:
        a = ease((t - A[1]) / 0.7)
        text_a(im, (W / 2, 74), "Every color choice gets a number — three numbers, traveling together",
               fit_font("Every color choice gets a number — three numbers, traveling together",
                        FR, 22, 1150), MUT, a, anchor="mm")

    dim = ease((t - A[7]) / 0.8) if t >= A[7] else 0.0
    base_a = 1.0 - 0.62 * dim
    for ci, (name, rows, sent) in enumerate(COLS):
        x = 90 + ci * 385
        text_a(im, (x + 160, 162), name, f_head, FG, base_a, anchor="mm")
        dr.line([x + 20, 192, x + 300, 192], fill=mix(BG, EDGE, base_a), width=2)
        for ri, (num, label) in enumerate(rows):
            y = 220 + ri * 78
            st = A[sent] + ri * 0.85
            ra = ease((t - st) / 0.55) if t >= st else 0.0
            if ra <= 0: continue
            ra *= base_a
            panel_box(dr, (x, y, x + 320, y + 62),
                      fill=mix(BG, PANEL, ra), edge=mix(BG, EDGE, ra))
            text_a(im, (x + 26, y + 31), str(num), f_num, FG, ra, anchor="mm")
            arrow(dr, (x + 96, y + 31), (x + 138, y + 31), mix(BG, MUT, ra), 3, 8)
            text_a(im, (x + 152, y + 31), label,
                   fit_font(label, FB, 27, 160), FG, ra, anchor="lm")

    # ---- chips (beat 2): BT.709 / BT.2020 on both mentions, ST 2084 on PQ ----
    cx, cy = 880, 470
    o709a = word_onset(2, 2, 7); o2020a = word_onset(2, 2, 10)
    o2084 = word_onset(2, 3, 10)
    o709b = word_onset(2, 4, 7); o2020b = word_onset(2, 4, 10)
    name_chip(im, cx, cy, "BT.709", "The HD Standard", CYAN,
              chip_env(t, o709a, out_at=o2020a))
    name_chip(im, cx, cy, "BT.2020", "The Wide-Gamut Standard", BLUE,
              chip_env(t, o2020a, out_at=o2084))
    name_chip(im, cx, cy, "ST 2084", "The PQ Transfer Function", GOLD,
              chip_env(t, o2084, out_at=o709b))
    name_chip(im, cx, cy, "BT.709", "The HD Standard", CYAN,
              chip_env(t, o709b, out_at=o2020b))
    name_chip(im, cx, cy, "BT.2020", "The Wide-Gamut Standard", BLUE,
              chip_env(t, o2020b, hold=3.4))

    # ---- closing assembly: two tag cards build digit by digit ----
    if t >= A[7]:
        cards = [("9 · 16 · 9", "HDR10", GREEN), ("1 · 13 · 0", "sRGB", CYAN)]
        for ki, (digits, label, edge) in enumerate(cards):
            y = 452 + ki * 118
            st = A[7] + ki * 1.5
            ca = ease((t - st) / 0.6) if t >= st else 0.0
            if ca <= 0: continue
            box = (300, y, 980, y + 96)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            ld.rounded_rectangle(box, 12, fill=(26, 26, 34, 255),
                                 outline=edge + (255,), width=3)
            ld.ellipse([box[0] + 16, y + 42, box[0] + 28, y + 54],
                       fill=BG + (255,), outline=edge + (255,), width=2)
            lay.putalpha(lay.split()[3].point(lambda v: int(v * ca)))
            im.alpha_composite(lay, (0, 0))
            parts = digits.split(" · ")
            shown = ""
            for pi, p in enumerate(parts):
                pst = st + 0.35 + pi * 0.45
                if t >= pst:
                    shown = p if pi == 0 else shown + " · " + p
            if shown:
                text_a(im, (box[0] + 52, y + 27), shown, F(FB, 38), FG, ca)
            if t >= st + 0.35 + 3 * 0.45:
                la = ease((t - st - 1.7) / 0.5)
                lx = box[0] + 52 + tw(F(FB, 38), digits) + 34
                text_a(im, (lx, y + 27), "= " + label, F(FB, 38), FG, la)
    return im

# ==================================================================
# BEAT 3 — Where the Numbers Ride
# ==================================================================
CARRIERS = [
    ("H.264 / H.265", "VUI", "Video usability information", 1),
    ("MP4", "colr box · nclx", "The colour description box", 2),
    ("AV1", "Color configuration", "Carried in the sequence header", 3),
    ("PNG", "cICP chunk", "A chunk in the image file", 3),
]

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 27); f_sm = F(FR, 20); f_tag = F(FB, 30)

    # the travelling tag at the top
    tb = (490, 84, 790, 140)
    dr.rounded_rectangle(tb, 10, fill=(26, 26, 34), outline=GOLD, width=3)
    dr.ellipse([tb[0] + 14, 106, tb[0] + 26, 118], fill=BG, outline=GOLD, width=2)
    text_a(im, (664, 112), "9 · 16 · 9", f_tag, FG, anchor="mm")
    text_a(im, (W / 2, 56), "The three numbers ride inside the stream and the file",
           f_sm, MUT, anchor="mm")

    pos = [(70, 200), (650, 200), (70, 420), (650, 420)]
    for ci, (name, where, sub, sent) in enumerate(CARRIERS):
        st = A[sent] + (0.0 if ci < 3 else (A[4] - A[3]) * 0.45)
        ca = ease((t - st) / 0.6) if t >= st else 0.0
        if ca <= 0: continue
        x, y = pos[ci]
        dimf = 1.0 - 0.55 * (ease((t - A[5]) / 0.8) if t >= A[5] else 0.0)
        panel_box(dr, (x, y, x + 560, y + 180),
                  fill=mix(BG, PANEL, ca * dimf), edge=mix(BG, EDGE, ca))
        text_a(im, (x + 28, y + 24), name, f_lab, FG, ca * dimf)
        text_a(im, (x + 28, y + 66), where, F(FB, 24), FG, ca * dimf)
        text_a(im, (x + 28, y + 102), sub,
               fit_font(sub, FR, 19, 295), MUT, ca * dimf)
        # the tag lands inside the carrier
        ta = ease((t - st - 0.45) / 0.5) if t >= st + 0.45 else 0.0
        if ta > 0:
            ib = (x + 330, y + 118, x + 530, y + 162)
            dr.rounded_rectangle(ib, 8, fill=mix(BG, (26, 26, 34), ta * dimf),
                                 outline=mix(BG, GOLD, ta), width=2)
            text_a(im, ((ib[0] + ib[2]) / 2, (ib[1] + ib[3]) / 2), "9 · 16 · 9",
                   F(FB, 24), FG, ta * dimf, anchor="mm")

    # ---- the range flag (sentence 5) ----
    if t >= A[4]:
        fa = ease((t - A[4]) / 0.6)
        dimf = 1.0 - 0.55 * (ease((t - A[5]) / 0.8) if t >= A[5] else 0.0)
        y = 640
        text_a(im, (90, y), "A fourth value tags along — the range flag:", f_sm, FG, fa * dimf)
        bx = 640
        dr.rounded_rectangle([bx, y - 16, bx + 250, y + 22], 8,
                             fill=(26, 26, 34), outline=CYAN, width=2)
        text_a(im, (bx + 125, y + 3), "Full range", F(FB, 21), FG, fa * dimf, anchor="mm")
        dr.rounded_rectangle([bx + 266, y - 16, bx + 516, y + 22], 8,
                             fill=(26, 26, 34), outline=EDGE, width=2)
        text_a(im, (bx + 391, y + 3), "Limited range", F(FB, 21), MUT, fa * dimf, anchor="mm")

    # ---- the trouble value: 2 = unspecified (sentences 6-8) ----
    if t >= A[5]:
        a = ease((t - A[5]) / 0.7)
        # dark veil over the carriers
        veil = Image.new("RGBA", (W, H), BG + (0,))
        veil.putalpha(int(120 * a))
        im.alpha_composite(veil, (0, 0))
        box = (390, 268, 890, 384)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle(box, 12, fill=(26, 26, 34, 255), outline=RED + (255,), width=3)
        ld.ellipse([box[0] + 16, 320, box[0] + 28, 332], fill=BG + (255,),
                   outline=RED + (255,), width=2)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
        im.alpha_composite(lay, (0, 0))
        text_a(im, (490, 326), "2", F(FB, 64), FG, a, anchor="mm")
        if t >= A[6]:
            a2 = ease((t - A[6]) / 0.6)
            text_a(im, (668, 312), "UNSPECIFIED", F(FB, 34), FG, a2, anchor="mm")
            text_a(im, (668, 352), "In all three tables", f_sm, MUT, a2, anchor="mm")
        if t >= A[7]:
            a3 = ease((t - A[7]) / 0.6)
            text_a(im, (W / 2, 448), "No label at all", F(FB, 30), FG, a3, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — When the Label Is Wrong
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 20); f_big = F(FB, 32)

    closing = t >= A[10]
    dimf = 1.0 - 0.45 * (ease((t - A[10]) / 0.8) if closing else 0.0)

    # left: read correctly; right: read as 709 (flattens over A[3]..A[5])
    paste_alpha(im, pic_layer(500, 333, "good"), 60, 150, 1.0)
    dr.rounded_rectangle([56, 146, 564, 487], 8, outline=GREEN, width=3)
    text_a(im, (310, 120), "Read as 9 · 16 · 9", f_lab, FG, 1.0, anchor="mm")
    flat_u = ease((t - A[3]) / max(0.1, A[5] - A[3])) if t >= A[3] else 0.0
    base = pic_layer(500, 333, "good")
    if flat_u > 0:
        fl = pic_layer(500, 333, "flat")
        fl.putalpha(fl.split()[3].point(lambda v: int(v * flat_u)))
        base.alpha_composite(fl, (0, 0))
    paste_alpha(im, base, 720, 150, dimf)
    dr.rounded_rectangle([716, 146, 1224, 487], 8, outline=RED, width=3)
    text_a(im, (970, 120), "Read as BT.709", f_lab, FG, dimf, anchor="mm")
    text_a(im, (310, 522), "Rich — as mastered", f_sm, MUT, 1.0, anchor="mm")
    text_a(im, (970, 522), "Flat, washed out, muted", f_sm, MUT,
           dimf * flat_u, anchor="mm")
    if t >= A[5]:
        a = ease((t - A[5]) / 0.6)
        if closing:
            a *= 1.0 - ease((t - A[10]) / 0.8)
        text_a(im, (W / 2, 580), "The same numbers under both — nothing crashes",
               f_lab, FG, a, anchor="mm")

    # ---- chips (beat 4) ----
    o709 = word_onset(4, 1, 13); o2020 = word_onset(4, 2, 2)
    name_chip(im, 60, 596, "BT.709", "The HD Standard", CYAN,
              chip_env(t, o709, out_at=o2020))
    name_chip(im, 60, 596, "BT.2020", "The Wide-Gamut Standard", BLUE,
              chip_env(t, o2020, hold=3.4))

    if A[8] <= t < A[10]:
        a = ease((t - A[8]) / 0.6)
        if t >= A[9]:
            a = min(a, ease((A[10] - t) / 0.6))
        text_a(im, (W / 2, 640), "They convert nothing. They testify.",
               f_big, FG, a, anchor="mm")

    # ---- closing: the tag stamped onto the file ----
    if closing:
        a = ease((t - A[10]) / 0.7)
        box = (390, 556, 890, 652)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle(box, 12, fill=(26, 26, 34, 255),
                             outline=GREEN + (255,), width=3)
        ld.ellipse([box[0] + 16, 598, box[0] + 28, 610], fill=BG + (255,),
                   outline=GREEN + (255,), width=2)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
        im.alpha_composite(lay, (0, 0))
        text_a(im, (box[0] + 52, 582), "9 · 16 · 9", F(FB, 40), FG, a)
        if t >= A[11]:
            a2 = ease((t - A[11]) / 0.7)
            tx = box[0] + 52 + tw(F(FB, 40), "9 · 16 · 9") + 30
            text_a(im, (tx, 589), "This is what I am", F(FB, 26), FG, a2)
            text_a(im, (W / 2, 690), "Play me as I was meant to look",
                   f_sm, MUT, a2, anchor="mm")
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
