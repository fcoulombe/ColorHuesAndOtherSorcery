"""Episode 33 portrait clips (720x1280) — native portrait renders of
the four beats (the same diagrams, re-laid for the tall frame; main
content y 190..850, chips and closing text y 990..1180, clear of the
caption band). Clips are rendered at the FULL segment length (fitted
speech + TAIL_PAD) so the portrait build never loops a clip.
Output: clips/portrait/beatN.mp4 (30 fps true unique frames).

Diagrams mirror make_clips.py factually (Context.md portrait parity):
Beat 1 — file box of bare numbers, three empty label slots, the
rendered picture shifting wrong at the end. Beat 2 — the three
tables stacked (Primaries / Transfer / Matrix) with the same rows,
the same standard-name chips, and the two closing tag cards.
Beat 3 — the tag riding into the same four carriers, the range
flag, the big "2 — UNSPECIFIED" close. Beat 4 — the same picture
read correctly (top) and read as BT.709 (bottom, flattening), the
closing stamped tag.

Beats 1 and 4 reworked Dec 14, 2026 (cinematic-footage-first ruling,
mirroring make_clips.py): the Ep20 plates run as a 720x405 band in
the tall frame (beat 1 at y 320, beat 4 at y 300) with the slots,
labels, chips and closing tag re-laid around them; beat 4's band is
held in the plate's flat pre-snap window until the close. Beats 2-3
unchanged.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
import sys
sys.path.insert(0, HERE)
import panels  # noqa: E402
import make_clips as mc  # picture arrays + helpers (landscape module)

W, H, FPS = 720, 1280, 30
BG = (12, 12, 16)
FG = (238, 238, 242)
MUT = (158, 158, 168)
PANEL = (22, 22, 28)
EDGE = (64, 64, 76)
CYAN = (90, 200, 255)
GOLD = (255, 214, 90)
RED = (255, 110, 110)
GREEN = (120, 230, 150)
BLUE = (120, 160, 255)
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
FB = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
FR = os.path.join(FONT_DIR, "DejaVuSans.ttf")

def F(path, size):
    return ImageFont.truetype(path, size)

def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))

def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)

def mix(a, b, u):
    u = clamp(u)
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))

ATEMPO = 0.92
_SEG = {}
def seg_dur(beat):
    if beat not in _SEG:
        p = os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                              "format=duration", "-of", "json", p],
                             capture_output=True, text=True)
        _SEG[beat] = float(json.loads(out.stdout)["format"]["duration"]) / ATEMPO \
            + panels.TAIL_PAD.get(beat, 0.0)
    return _SEG[beat]

def anchors(idx):
    return mc.anchors(idx)

def word_onset(idx, sent, word):
    return mc.word_onset(idx, sent, word)

def text_a(im, xy, s, font, fill, a=1.0, anchor=None):
    if a <= 0.01 or not s:
        return
    fill = tuple(fill) + (int(255 * clamp(a)),)
    ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor=anchor)

def tw(font, s):
    return ImageDraw.Draw(Image.new("RGB", (8, 8))).textlength(s, font=font)

def fit_font(text, path, start, maxw, min_size=12):
    s = start
    while s > min_size and tw(F(path, s), text) > maxw:
        s -= 1
    return F(path, s)

def panel_box(dr, box, fill=PANEL, edge=EDGE, width=2):
    dr.rounded_rectangle(box, 10, fill=fill, outline=edge, width=width)

def arrow(dr, p0, p1, fill=MUT, width=3, head=9):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0] + head * math.cos(ang + da),
                      p1[1] + head * math.sin(ang + da))], fill=fill, width=width)

def name_chip(im, x, y, name, sub, edge, a):
    if a <= 0.01:
        return
    f_name, f_sub = F(FB, 26), F(FR, 16)
    wpx = int(max(tw(f_name, name), tw(f_sub, sub))) + 44
    hpx = 78
    y = y - int(8 * a)
    lay = Image.new("RGBA", (wpx + 8, hpx + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([3, 3, wpx + 3, hpx + 3], 12,
                        fill=(26, 26, 34, int(242 * a)),
                        outline=tuple(edge) + (int(255 * a),), width=3)
    d.text((24, 12), name, font=f_name, fill=(255, 255, 255, int(255 * a)))
    d.text((24, 48), sub, font=f_sub,
           fill=(178, 178, 188, int(255 * a)))
    im.alpha_composite(lay, (int(x), int(y)))

def chip_env(t, onset, out_at=None, hold=3.2):
    if t < onset:
        return 0.0
    a = ease((t - onset) / 0.35)
    end = out_at if out_at is not None else onset + hold
    if t > end - 0.6:
        a = min(a, ease((end - t) / 0.6))
    return a

def pic(w, h, kind):
    return mc.pic_layer(w, h, kind)


# ------------------------------------------------------------------
# Cinematic plates (Dec 14, 2026 rework, following make_clips.py):
# the Ep20 suite/display plates shown as a 720x405 band in the tall
# frame, read through make_clips' PlateReader (the plates live in
# this episode's clips/, copied from ep20). Overlays are re-laid
# around the band; beats 2-3 stay native diagrams.
def plate_band(name, tail_from, src_t):
    return mc._plate(name, tail_from).frame(src_t).resize(
        (720, 405), Image.BILINEAR)


def _wrong_band(img):
    """The wrong read (red off, brightness off, muted) applied to a
    plate band — the same treatment as make_clips._wrong_frame."""
    a = np.asarray(img.convert("RGB")).astype(np.float32) / 255.0
    lum = (a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32))[..., None]
    a = lum + (a - lum) * 0.55
    a[..., 0] *= 0.72
    a = a * 0.92 + 0.10
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), "RGB")


def render(idx, fn):
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    fd = os.path.join(HERE, "frames_anim", f"portrait-beat{idx}")
    os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd):
        os.remove(os.path.join(fd, old))
    for k in range(n):
        fn(k / FPS).convert("RGB").save(os.path.join(fd, f"{k:04d}.png"))
        if k % 300 == 0:
            print(f"  portrait beat{idx} frame {k}/{n}", flush=True)
    outdir = os.path.join(HERE, "clips", "portrait")
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, f"beat{idx}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(fd, "%04d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("portrait clip", out, f"({n} frames, {n / FPS:.2f}s)")

# ==================================================================
# BEAT 1 — The Labeling Problem
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 24); f_sm = F(FR, 19); f_num = F(FR, 20)

    for i, name in enumerate(["Primaries", "Transfer", "Matrix"]):
        x = 45 + i * 215
        a = ease((t - A[1] - i * 0.3) / 0.6) if t >= A[1] else 0.0
        if a <= 0: continue
        lay = Image.new("RGBA", (200, 84), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([2, 2, 198, 82], 10, outline=MUT + (255,), width=2)
        for dx in range(12, 190, 26):
            ld.line([dx, 2, dx + 11, 2], fill=BG + (255,), width=3)
            ld.line([dx, 82, dx + 11, 82], fill=BG + (255,), width=3)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
        im.alpha_composite(lay, (x, 205))
        text_a(im, (x + 100, 232), name, fit_font(name, FB, 24, 176), FG, a, anchor="mm")
        text_a(im, (x + 100, 264), "?", F(FB, 30), MUT, a, anchor="mm")

    # ---- the plate band: the picture travels (Dec 14, 2026
    # rework — the Ep20 plates, same timing map as landscape) ----
    if t < A[4]:
        band = plate_band("plate-opening.mp4", None, t * (10.0 / A[4]))
    else:
        s = t - A[4]
        if s < 10.0:
            band = plate_band("plate-stream.mp4", 7.3, s)
        else:
            u = (s - 10.0) % 1.6
            band = plate_band("plate-stream.mp4", 7.3,
                              10.0 - (u if u < 0.8 else 1.6 - u))
    wrong_u = ease((t - A[11]) / 1.6) if t >= A[11] else 0.0
    if wrong_u > 0:
        band = Image.blend(band.convert("RGB"), _wrong_band(band), wrong_u)
    im.alpha_composite(band.convert("RGBA"), (0, 320))
    if wrong_u > 0:
        text_a(im, (360, 762), "The wrong red — the wrong brightness",
               f_sm, FG, wrong_u, anchor="mm")

    if A[6] <= t < A[9]:
        a = ease((t - A[6]) / 0.6)
        if t >= A[8]:
            a = min(a, ease((A[9] + 1.2 - t) / 0.6))
        text_a(im, (360, 1030), "The display was told live — at the swapchain",
               fit_font("The display was told live — at the swapchain", FB, 23, 620),
               FG, a, anchor="mm")
        text_a(im, (360, 1072), "Files cannot negotiate", f_sm, MUT, a, anchor="mm")
    if t >= A[9]:
        a = ease((t - A[9]) / 0.7)
        text_a(im, (360, 1036), "H.273 — CICP", F(FB, 38), FG, a, anchor="mm")
        if t >= A[10]:
            a2 = ease((t - A[10]) / 0.7)
            text_a(im, (360, 1084), "A dictionary of numbers", f_sm, MUT, a2, anchor="mm")
    if t >= A[12]:
        a = ease((t - A[12]) / 0.7)
        text_a(im, (360, 1140), "The numbers were fine.",
               F(FB, 24), FG, a, anchor="mm")
        text_a(im, (360, 1178), "The label was missing.",
               F(FB, 24), FG, a, anchor="mm")
    return im

# ==================================================================
# BEAT 2 — Three Numbers
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_head = F(FB, 27); f_num = F(FB, 30); f_name = F(FB, 25)

    dim = ease((t - A[7]) / 0.8) if t >= A[7] else 0.0
    base_a = 1.0 - 0.62 * dim
    for gi, (name, rows, sent) in enumerate(mc.COLS):
        y0 = 200 + gi * 218
        text_a(im, (64, y0 + 18), name, f_head, FG, base_a, anchor="lm")
        dr.line([268, y0 + 18, 650, y0 + 18], fill=mix(BG, EDGE, base_a), width=2)
        for ri, (num, label) in enumerate(rows):
            y = y0 + 44 + ri * 54
            st = A[sent] + ri * 0.85
            ra = ease((t - st) / 0.55) if t >= st else 0.0
            if ra <= 0: continue
            ra *= base_a
            panel_box(dr, (70, y, 650, y + 48),
                      fill=mix(BG, PANEL, ra), edge=mix(BG, EDGE, ra))
            text_a(im, (96, y + 24), str(num), f_num, FG, ra, anchor="mm")
            arrow(dr, (170, y + 24), (212, y + 24), mix(BG, MUT, ra), 3, 8)
            text_a(im, (230, y + 24), label, f_name, FG, ra, anchor="lm")

    cx, cy = 48, 990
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

    if t >= A[7]:
        cards = [("9 · 16 · 9", "HDR10", GREEN), ("1 · 13 · 0", "sRGB", CYAN)]
        for ki, (digits, label, edge) in enumerate(cards):
            y = 1006 + ki * 108
            st = A[7] + ki * 1.5
            ca = ease((t - st) / 0.6) if t >= st else 0.0
            if ca <= 0: continue
            box = (70, y, 650, y + 88)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            ld.rounded_rectangle(box, 12, fill=(26, 26, 34, 255),
                                 outline=edge + (255,), width=3)
            ld.ellipse([box[0] + 14, y + 38, box[0] + 26, y + 50],
                       fill=BG + (255,), outline=edge + (255,), width=2)
            lay.putalpha(lay.split()[3].point(lambda v: int(v * ca)))
            im.alpha_composite(lay, (0, 0))
            parts = digits.split(" · ")
            shown = ""
            for pi, p in enumerate(parts):
                if t >= st + 0.35 + pi * 0.45:
                    shown = p if pi == 0 else shown + " · " + p
            if shown:
                text_a(im, (box[0] + 46, y + 24), shown, F(FB, 34), FG, ca)
            if t >= st + 0.35 + 3 * 0.45:
                la = ease((t - st - 1.7) / 0.5)
                lx = box[0] + 46 + tw(F(FB, 34), digits) + 28
                text_a(im, (lx, y + 24), "= " + label, F(FB, 34), FG, la)
    return im

# ==================================================================
# BEAT 3 — Where the Numbers Ride
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 25); f_sm = F(FR, 19)

    tb = (210, 196, 510, 248)
    dr.rounded_rectangle(tb, 10, fill=(26, 26, 34), outline=GOLD, width=3)
    dr.ellipse([tb[0] + 12, 216, tb[0] + 24, 228], fill=BG, outline=GOLD, width=2)
    text_a(im, (378, 222), "9 · 16 · 9", F(FB, 27), FG, anchor="mm")

    for ci, (name, where, sub, sent) in enumerate(mc.CARRIERS):
        st = A[sent] + (0.0 if ci < 3 else (A[4] - A[3]) * 0.45)
        ca = ease((t - st) / 0.6) if t >= st else 0.0
        if ca <= 0: continue
        y = 272 + ci * 140
        dimf = 1.0 - 0.55 * (ease((t - A[5]) / 0.8) if t >= A[5] else 0.0)
        panel_box(dr, (60, y, 660, y + 128),
                  fill=mix(BG, PANEL, ca * dimf), edge=mix(BG, EDGE, ca))
        text_a(im, (84, y + 16), name, f_lab, FG, ca * dimf)
        text_a(im, (84, y + 54), where, F(FB, 22), FG, ca * dimf)
        text_a(im, (84, y + 88), sub, fit_font(sub, FR, 18, 350), MUT, ca * dimf)
        ta = ease((t - st - 0.45) / 0.5) if t >= st + 0.45 else 0.0
        if ta > 0:
            ib = (452, y + 66, 636, y + 108)
            dr.rounded_rectangle(ib, 8, fill=mix(BG, (26, 26, 34), ta * dimf),
                                 outline=mix(BG, GOLD, ta), width=2)
            text_a(im, (544, y + 87), "9 · 16 · 9", F(FB, 21), FG, ta * dimf, anchor="mm")

    if t >= A[4]:
        fa = ease((t - A[4]) / 0.6)
        dimf = 1.0 - 0.55 * (ease((t - A[5]) / 0.8) if t >= A[5] else 0.0)
        text_a(im, (360, 1030), "A fourth value tags along — the range flag:",
               fit_font("A fourth value tags along — the range flag:", FR, 20, 620),
               FG, fa * dimf, anchor="mm")
        for k, (lab, edge, col) in enumerate([("Full range", CYAN, FG),
                                              ("Limited range", EDGE, MUT)]):
            bx = 70 + k * 300
            dr.rounded_rectangle([bx, 1058, bx + 280, 1102], 8,
                                 fill=(26, 26, 34), outline=edge, width=2)
            text_a(im, (bx + 140, 1080), lab, F(FB, 20), col, fa * dimf, anchor="mm")

    if t >= A[5]:
        a = ease((t - A[5]) / 0.7)
        veil = Image.new("RGBA", (W, H), BG + (0,))
        veil.putalpha(int(120 * a))
        im.alpha_composite(veil, (0, 0))
        box = (110, 480, 610, 600)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle(box, 12, fill=(26, 26, 34, 255), outline=RED + (255,), width=3)
        ld.ellipse([box[0] + 14, 534, box[0] + 26, 546], fill=BG + (255,),
                   outline=RED + (255,), width=2)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
        im.alpha_composite(lay, (0, 0))
        text_a(im, (196, 540), "2", F(FB, 58), FG, a, anchor="mm")
        if t >= A[6]:
            a2 = ease((t - A[6]) / 0.6)
            text_a(im, (400, 524), "UNSPECIFIED", F(FB, 29), FG, a2, anchor="mm")
            text_a(im, (400, 560), "In all three tables", f_sm, MUT, a2, anchor="mm")
        if t >= A[7]:
            a3 = ease((t - A[7]) / 0.6)
            text_a(im, (360, 660), "No label at all", F(FB, 28), FG, a3, anchor="mm")
    return im

# ==================================================================
# BEAT 4 — When the Label Is Wrong
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 24); f_sm = F(FR, 19); f_big = F(FB, 29)

    closing = t >= A[10]
    mis_a = 1.0 - (ease((t - A[10]) / 0.8) if closing else 0.0)

    # ---- the plate band (Dec 14, 2026 rework): the picture
    # travels, re-forms flat and is held wrong; at the close the
    # plate plays through its snap — the correct rendering returns.
    if closing:
        s = t - A[10]
        band = plate_band("plate-stream.mp4", 7.3, 8.15 + min(s, 1.85))
    elif t < 7.35:
        band = plate_band("plate-stream.mp4", 7.3, t)
    else:
        u = (t - 7.35) % 1.6
        band = plate_band("plate-stream.mp4", 7.3,
                          7.35 + (u if u < 0.8 else 1.6 - u))
    im.alpha_composite(band.convert("RGBA"), (0, 300))
    if t >= A[2]:
        text_a(im, (360, 262), "Read as BT.709", f_lab, FG,
               ease((t - A[2]) / 0.6) * mis_a, anchor="mm")
    if t >= A[3]:
        dr.rounded_rectangle([2, 298, 718, 707], 8,
                             outline=mix(RED, GREEN,
                                         ease((t - A[10]) / 0.8)
                                         if closing else 0.0), width=3)
        text_a(im, (360, 745), "Flat, washed out, muted", f_sm, MUT,
               ease((t - A[3]) / 0.6) * mis_a, anchor="mm")
    if t >= A[5]:
        a = ease((t - A[5]) / 0.6)
        if t >= A[8]:
            a *= 1.0 - ease((t - A[8]) / 0.6)
        text_a(im, (360, 1030), "The same numbers — nothing crashes",
               fit_font("The same numbers — nothing crashes", FB, 22, 630),
               FG, a, anchor="mm")

    o601 = word_onset(4, 1, 16); o709 = word_onset(4, 1, 20)
    o2020 = word_onset(4, 2, 2)
    name_chip(im, 48, 990, "BT.601", "The SD Standard", GOLD,
              chip_env(t, o601, out_at=o709))
    name_chip(im, 48, 990, "BT.709", "The HD Standard", CYAN,
              chip_env(t, o709, out_at=o2020))
    name_chip(im, 48, 990, "BT.2020", "The Wide-Gamut Standard", BLUE,
              chip_env(t, o2020, hold=3.4))

    if A[8] <= t < A[10]:
        a = ease((t - A[8]) / 0.6)
        if t >= A[9]:
            a = min(a, ease((A[10] - t) / 0.6))
        text_a(im, (360, 1100), "They convert nothing. They testify.",
               fit_font("They convert nothing. They testify.", FB, 29, 630),
               FG, a, anchor="mm")

    if closing:
        a = ease((t - A[10]) / 0.7)
        box = (85, 1006, 635, 1094)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle(box, 12, fill=(26, 26, 34, 255),
                             outline=GREEN + (255,), width=3)
        ld.ellipse([box[0] + 14, 1044, box[0] + 26, 1056], fill=BG + (255,),
                   outline=GREEN + (255,), width=2)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
        im.alpha_composite(lay, (0, 0))
        text_a(im, (box[0] + 44, 1028), "9 · 16 · 9", F(FB, 34), FG, a)
        if t >= A[11]:
            a2 = ease((t - A[11]) / 0.7)
            text_a(im, (box[0] + 44 + tw(F(FB, 34), "9 · 16 · 9") + 24, 1035),
                   "This is what I am", F(FB, 23), FG, a2)
            text_a(im, (360, 1140), "Play me as I was meant to look",
                   f_sm, MUT, a2, anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("PORTRAIT CLIPS DONE")
