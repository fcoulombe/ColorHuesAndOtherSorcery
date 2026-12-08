"""Animated programmatic clips for Episode 20 — What is RGBM? (1280x720).

Created Dec 4, 2026, from the owner-approved script draft of Dec 3,
2026. Four beats, one animated diagram each, rendered at FULL segment
length (no looping in the build), 30 fps true unique frames, timed
from the ASR sentence anchors in timings.json:

  Beat 1 — an HDR gradient (readouts 6.0 and 24.0) runs into an
  eight-bit wall and clips flat white; the divide animates: the value
  bar shrinks into the storable range as a multiplier chip peels off
  the colour and slides into the texel's alpha slot (texel drawn as
  four channels R, G, B, A); at the sampler the chip pops back out,
  one multiply flashes, and the brightness bar springs back.
  Beat 2 — RGBE and RGBM format cards side by side (the E tile flips
  to M); the decode formula "colour = stored x (alpha x max)" as
  on-screen text; a "Maximum range" slider sweeping up (ceiling rises,
  a smooth dark ramp breaks into bands) and back down (bands melt,
  bright values clip); a hue strip whose brightness sweeps while its
  hue never moves.
  Beat 3 — a bright texel and a dark texel with their stored colours
  and multipliers; the hardware path averages the ENCODED numbers and
  decodes to a plainly wrong fringe colour; the correct path decodes
  first, then averages the light; the two results sit side by side,
  the wrong one stamped as the price of the trick; a mip pyramid
  inherits the same error.
  Beat 4 — three scene cards build up (baked lightmap, reflection
  probe, phone HDR bloom), each stamped "Eight-bit textures only";
  an RGBM texel stays lit beside a half-float texel and a BC6H block
  greyed out behind a "Not available here" bar.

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
TAIL_PAD = {1: 0.40, 2: 0.34, 3: 0.34}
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

def disp_col(light, scale=8.0):
    return tuple(int(255 * clamp(c / scale)) for c in light)

# ==================================================================
# BEAT 1 — HDR in an eight-bit texture
# ==================================================================
def _hdr_gradient(wd, ht, clipped):
    xs = np.linspace(0, 1, wd)[None, :]
    ys = np.linspace(0, 1, ht)[:, None]
    base = 0.25 + 0.55 * xs + 0.2 * ys
    win = np.exp(-(((xs - 0.72) / 0.16) ** 2 + ((ys - 0.42) / 0.30) ** 2) * 3.0)
    lum = base + win * 24.0
    disp = np.where(lum > 1.0, np.minimum(1.0, lum / 4.0),
                    np.clip(lum / 4.0, 0, 1))
    arr = np.zeros((ht, wd, 3), np.float32)
    arr[..., 0] = disp; arr[..., 1] = disp * 0.82; arr[..., 2] = disp * 0.62
    if clipped:
        arr[lum > 1.0] = (1.0, 1.0, 1.0)
    return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")

def beat1(t):
    A = anchors(1); D = seg_dur(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)

    if t < A[5]:
        text_a(im, (110, 84), "HDR data — values well past one", f_big, FG,
               ease(t / 0.8))
        gim = _hdr_gradient(620, 300, t >= A[3])
        ga = ease(t / 0.7)
        gim.putalpha(gim.split()[3].point(lambda v: int(v * ga)))
        im.alpha_composite(gim, (110, 150))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([108, 148, 732, 452], 8, outline=EDGE, width=2)
        text_a(im, (110, 466), "A lightmap / reflection probe", f_sm, MUT, ga)
        if t >= A[1]:
            ra = ease((t - A[1]) / 0.6)
            # gold readouts sit on the bright window: dark stroke for legibility
            for (lx, ly, lt) in ((560, 196, "24.0"), (330, 330, "6.0")):
                dr.text((lx, ly), lt, font=f_lab, fill=mix(BG, GOLD, ra),
                        stroke_width=2, stroke_fill=(20, 20, 20))
            text_a(im, (150, 400), "0.4", f_sm, FG, ra)
        if t >= A[2]:
            wa = ease((t - A[2]) / 0.7)
            panel_box(dr, (790, 150, 1170, 452), fill=mix(BG, PANEL, wa),
                      edge=mix(BG, EDGE, wa))
            text_a(im, (980, 196), "8-bit texture", f_lab, FG, wa, anchor="mm")
            text_a(im, (980, 240), "256 steps per channel", f_sm, MUT, wa, anchor="mm")
            text_a(im, (980, 300), "Stops at 1.0", f_big, RED, wa, anchor="mm")
            if t >= A[3]:
                text_a(im, (980, 372), "Everything brighter clips", f_sm, FG,
                       ease((t - A[3]) / 0.6), anchor="mm")
                dr.rectangle([880, 396, 1080, 428], fill=(255, 255, 255))
                text_a(im, (980, 412), "clipped", f_tick, (20, 20, 20),
                       ease((t - A[3]) / 0.6), anchor="mm")
        if t >= A[4]:
            text_a(im, (W / 2, 560), "The trick: smuggle the brightness through anyway",
                   f_lab, FG, ease((t - A[4]) / 0.7), anchor="mm")
        return im

    if t < A[8]:
        text_a(im, (110, 84), "Divide by one shared multiplier", f_big, FG,
               ease((t - A[5]) / 0.7))
        bx0, bx1, by = 110, 900, 240
        du = ease((t - A[5]) / max(0.1, (A[7] - A[5]) * 0.9))
        val = 24.0 / (1.0 + 7.0 * du)
        frac = clamp(math.log10(max(val, 0.1) + 0.1) / math.log10(24.1))
        dr.line([bx0, by + 26, bx1, by + 26], fill=EDGE, width=3)
        dr.rectangle([bx0, by, bx0 + (bx1 - bx0) * frac, by + 24],
                     fill=mix(GOLD, CYAN, du))
        text_a(im, (bx0, by - 44), f"brightness: {val:.1f}", f_lab, FG)
        text_a(im, (bx1 + 20, by - 2), "÷ M", f_big, CYAN, ease((t - A[5]) / 0.5))
        if t >= A[6]:
            text_a(im, (bx0, by + 44), "Pulled down into the range an 8-bit texture can hold",
                   f_sm, MUT, ease((t - A[6]) / 0.6))
        labels = [("R", (200, 60, 50)), ("G", (60, 170, 80)),
                  ("B", (70, 110, 220)), ("A", (40, 40, 48))]
        tx, ty, twd, tht, gap = 150, 420, 200, 150, 36
        for i, (lab, col) in enumerate(labels):
            x = tx + i * (twd + gap)
            panel_box(dr, (x, ty, x + twd, ty + tht), fill=col if i < 3 else PANEL)
            text_a(im, (x + twd / 2, ty + 34), lab, f_big, FG, anchor="mm")
            if i < 3:
                sv = (1.0, 0.25, 0.125)[i] * (1.0 - du) + (0.125, 0.031, 0.016)[i] * du
                text_a(im, (x + twd / 2, ty + 104), f"{sv:.3f}"[:5], f_sm, FG,
                       anchor="mm")
            else:
                text_a(im, (x + twd / 2, ty + 104), "alpha", f_sm, MUT,
                       max(0.0, 1.0 - du * 1.4), anchor="mm")
        ax = tx + 3 * (twd + gap)
        sx, sy = 1060, 340
        fx = sx + (ax + twd / 2 - sx) * du
        fy = sy + (ty + tht / 2 - sy) * du
        if du < 0.90:
            dr.rounded_rectangle([fx - 64, fy - 30, fx + 64, fy + 30], 10,
                                 fill=(30, 30, 40), outline=GOLD, width=3)
            text_a(im, (fx, fy), "M = 8", f_lab, GOLD, anchor="mm")
        else:
            text_a(im, (ax + twd / 2, ty + 76), "M = 8", f_lab, GOLD, anchor="mm")
        if t >= A[7]:
            text_a(im, (150, 640), "The multiplier itself goes into alpha — the channel you were not using",
                   f_sm, FG, ease((t - A[7]) / 0.6))
        return im

    text_a(im, (110, 84), "At sampling: read M back out, multiply once", f_big, FG,
           ease((t - A[8]) / 0.7))
    labels = [("R", (200, 60, 50)), ("G", (60, 170, 80)),
              ("B", (70, 110, 220)), ("A", (40, 40, 48))]
    tx, ty, twd, tht, gap = 150, 170, 200, 150, 36
    for i, (lab, col) in enumerate(labels):
        x = tx + i * (twd + gap)
        panel_box(dr, (x, ty, x + twd, ty + tht), fill=col if i < 3 else PANEL)
        text_a(im, (x + twd / 2, ty + 34), lab, f_big, FG, anchor="mm")
        if i < 3:
            text_a(im, (x + twd / 2, ty + 104), f"{(0.125, 0.031, 0.016)[i]:.3f}"[:5],
                   f_sm, FG, anchor="mm")
        else:
            text_a(im, (x + twd / 2, ty + 104), "M = 8", f_lab, GOLD, anchor="mm")
    flash = 0.5 + 0.5 * math.sin(t * 5.0)
    text_a(im, (W / 2, 400), "Stored × M  →  original brightness restored",
           f_lab, mix(FG, GOLD, flash * 0.5), anchor="mm")
    bx0, bx1, by = 110, 1170, 500
    bu = ease((t - A[8]) / max(0.1, (A[9] - A[8]) * 0.9))
    val = 3.0 + 21.0 * bu
    frac = clamp(math.log10(val + 0.1) / math.log10(24.1))
    dr.line([bx0, by + 26, bx1, by + 26], fill=EDGE, width=3)
    dr.rectangle([bx0, by, bx0 + (bx1 - bx0) * frac, by + 24], fill=GOLD)
    text_a(im, (bx0, by - 44), f"brightness: {val:.1f}", f_lab, FG)
    if t >= A[9]:
        text_a(im, (W / 2, 620), "Four eight-bit channels, carrying light far beyond one",
               f_lab, FG, ease((t - A[9]) / 0.7), anchor="mm")
    return im

# ==================================================================
# BEAT 2 — The shared multiplier
# ==================================================================
def _format_card(dr, im, x, y, name, fourth, fourth_col, title, alpha=1.0):
    panel_box(dr, (x, y, x + 490, y + 210), fill=mix(BG, PANEL, alpha),
              edge=mix(BG, EDGE, alpha))
    text_a(im, (x + 245, y + 36), title, F(FB, 26), FG, alpha, anchor="mm")
    tiles = [("R", (200, 60, 50)), ("G", (60, 170, 80)), ("B", (70, 110, 220)),
             (fourth, fourth_col)]
    for i, (lab, col) in enumerate(tiles):
        bx = x + 26 + i * 112
        dr.rounded_rectangle([bx, y + 70, bx + 100, y + 170], 8,
                             fill=mix(BG, col, alpha))
        text_a(im, (bx + 50, y + 120), lab, F(FB, 30), FG, alpha, anchor="mm")
    text_a(im, (x + 245, y + 190), name, F(FR, 19), MUT, alpha, anchor="mm")

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 34); f_tick = F(FR, 19)

    if t < A[3]:
        text_a(im, (110, 84), "The idea is older than it sounds", f_big, FG,
               ease(t / 0.8))
        _format_card(dr, im, 110, 170, "Three colour bytes + shared exponent",
                     "E", (120, 90, 30), "RGBE — Radiance")
        flip = ease((t - A[2]) / 0.8) if t >= A[2] else 0.0
        fourth = "M" if flip > 0.5 else "E"
        _format_card(dr, im, 680, 170, "Three colour bytes + shared multiplier",
                     fourth, mix((120, 90, 30), (30, 110, 130), flip), "RGBM")
        arrow(dr, (608, 275), (672, 275), GOLD, 4, 14)
        if t >= A[1]:
            text_a(im, (110, 440), "RGBE: one shared exponent — a single power of two —", f_lab, FG,
                   ease((t - A[1]) / 0.6))
            text_a(im, (110, 480), "scales all three channels back up at decode", f_lab, FG,
                   ease((t - A[1]) / 0.6))
        if t >= A[2]:
            text_a(im, (W / 2, 580), "RGBM keeps the shape — and swaps the exponent for a multiplier",
                   f_lab, GOLD, ease((t - A[2]) / 0.7), anchor="mm")
        return im

    if t < A[5]:
        text_a(im, (110, 110), "Stored = true colour ÷ multiplier", f_lab, FG,
               ease((t - A[3]) / 0.6))
        text_a(im, (110, 158), "Alpha holds the multiplier itself, scaled against a maximum you choose",
               f_sm, MUT, ease((t - A[3]) / 0.6))
        if t >= A[4]:
            fa = ease((t - A[4]) / 0.7)
            panel_box(dr, (190, 300, 1090, 430))
            text_a(im, (W / 2, 348), "Decode is one multiply:", f_lab, MUT, fa, anchor="mm")
            text_a(im, (W / 2, 398), "Colour = stored × (alpha × max)", F(FB, 38),
                   GOLD, fa, anchor="mm")
        return im

    if t < A[8]:
        text_a(im, (110, 84), "The maximum is a dial", f_big, FG,
               ease((t - A[5]) / 0.6))
        if t < A[6]:
            su = 0.35
        elif t < A[7]:
            su = 0.35 + 0.6 * ease((t - A[6]) / max(0.1, A[7] - A[6]))
        else:
            su = 0.95 - 0.85 * ease((t - A[7]) / max(0.1, (A[8] - A[7]) * 0.95))
        maxv = 2.0 * (16.0 ** su)
        sx0, sx1, sy = 150, 850, 210
        dr.line([sx0, sy, sx1, sy], fill=EDGE, width=5)
        kx = sx0 + (sx1 - sx0) * su
        dr.ellipse([kx - 16, sy - 16, kx + 16, sy + 16], fill=GOLD, outline=FG, width=2)
        text_a(im, (sx0, sy - 58), "Maximum range", f_lab, FG)
        text_a(im, (900, sy - 16), f"max = {maxv:.0f}", f_big, GOLD)
        cy = 470 - 170 * su
        dr.line([110, cy, 760, cy], fill=CYAN, width=3)
        text_a(im, (770, cy - 12), "Brightest storable light", f_sm, CYAN)
        rx0, ry0, rw, rh = 110, 500, 650, 110
        steps = max(3, int(26 - 20 * su))
        arr = np.zeros((rh, rw, 3), np.float32)
        xs = np.linspace(0, 1, rw)
        q = np.floor(xs * steps) / max(steps - 1, 1)
        dark = 0.04 + 0.30 * q
        arr[..., 0] = dark; arr[..., 1] = dark * 0.95; arr[..., 2] = dark * 1.15
        rim = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")
        im.alpha_composite(rim, (rx0, ry0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([rx0 - 2, ry0 - 2, rx0 + rw + 2, ry0 + rh + 2], 6,
                             outline=EDGE, width=2)
        if su > 0.7:
            text_a(im, (rx0, ry0 + rh + 16), "256 steps stretched wide — dark gradients break into bands",
                   f_sm, RED, ease((su - 0.7) / 0.3))
        elif su < 0.25:
            text_a(im, (rx0, ry0 + rh + 16), "Steps stay fine — but bright values clip sooner",
                   f_sm, FG, ease((0.25 - su) / 0.25))
            dr.rectangle([rx0 + rw - 60, ry0 - 34, rx0 + rw, ry0 - 6], fill=(255, 255, 255))
            text_a(im, (rx0 + rw - 30, ry0 - 20), "clip", f_tick, (20, 20, 20), anchor="mm")
        else:
            text_a(im, (rx0, ry0 + rh + 16), "A smooth dark gradient", f_sm, MUT)
        return im

    text_a(im, (110, 110), "One shared number — proportions never change", f_big, FG,
           ease((t - A[8]) / 0.7))
    hx0, hy0, hw, hh = 110, 300, 1060, 150
    sweep = 0.35 + 0.65 * (0.5 + 0.5 * math.sin((t - A[8]) * 1.4))
    arr = np.zeros((hh, hw, 3), np.float32)
    import colorsys
    for x in range(0, hw, 4):
        r, g, b = colorsys.hsv_to_rgb(x / hw, 0.75, sweep)
        arr[:, x:x + 4] = (r, g, b)
    him = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")
    im.alpha_composite(him, (hx0, hy0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([hx0 - 2, hy0 - 2, hx0 + hw + 2, hy0 + hh + 2], 6,
                         outline=EDGE, width=2)
    text_a(im, (hx0, hy0 + hh + 24), f"Multiplier sweeping — brightness {sweep:.2f}x, hue fixed",
           f_sm, MUT)
    if t >= A[9]:
        text_a(im, (110, 580), "The brightness is compressed.", f_lab, FG,
               ease((t - A[9]) / 0.6))
    if t >= A[10]:
        text_a(im, (640, 580), "The hue is untouched.", f_lab, GOLD,
               ease((t - A[10]) / 0.6))
    return im

# ==================================================================
# BEAT 3 — Filtering the wrong numbers
# ==================================================================
A_TRUE = (8.0, 2.0, 1.0); A_ST = (1.0, 0.25, 0.125); A_M = 8.0
B_TRUE = (0.2, 0.1, 0.05); B_ST = (0.2, 0.1, 0.05); B_M = 1.0
WRONG = (2.70, 0.79, 0.39); RIGHT = (4.10, 1.05, 0.525)

def _texel_card(dr, im, x, y, name, stored, mult, true, alpha=1.0):
    panel_box(dr, (x, y, x + 330, y + 190), fill=mix(BG, PANEL, alpha),
              edge=mix(BG, EDGE, alpha))
    dr.rectangle([x + 20, y + 18, x + 92, y + 90], fill=mix(BG, disp_col(true), alpha))
    text_a(im, (x + 112, y + 22), name, F(FB, 24), FG, alpha)
    text_a(im, (x + 112, y + 58), f"true: {true[0]:.2f}, {true[1]:.2f}, {true[2]:.2f}",
           F(FR, 17), MUT, alpha)
    text_a(im, (x + 20, y + 108),
           f"stored: {stored[0]:.3f}, {stored[1]:.3f}, {stored[2]:.3f}", F(FR, 19), FG, alpha)
    text_a(im, (x + 20, y + 142), f"multiplier (alpha): {mult:.1f}", F(FR, 19), GOLD, alpha)

def _chip(dr, im, cx, cy, light, label, col, alpha=1.0):
    dr.rounded_rectangle([cx - 52, cy - 52, cx + 52, cy + 52], 10,
                         fill=mix(BG, disp_col(light), alpha),
                         outline=mix(BG, col, alpha), width=3)
    text_a(im, (cx, cy + 66), label, F(FB, 22), col, alpha, anchor="mm")
    text_a(im, (cx, cy + 98),
           f"{light[0]:.2f}, {light[1]:.2f}, {light[2]:.2f}", F(FR, 18), FG,
           alpha, anchor="mm")

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)

    text_a(im, (110, 72), "Two neighbouring texels", f_big, FG, ease(t / 0.7))
    _texel_card(dr, im, 110, 120, "Bright texel", A_ST, A_M, A_TRUE, ease(t / 0.7))
    _texel_card(dr, im, 840, 120, "Dark texel", B_ST, B_M, B_TRUE,
                ease((t - A[1]) / 0.7) if t >= A[1] else 0.0)
    if t >= A[2]:
        ka = ease((t - A[2]) / 0.6)
        dr.rounded_rectangle([590, 170, 690, 270], 10, outline=mix(BG, CYAN, ka), width=3)
        text_a(im, (640, 150), "Bilinear sample", f_sm, CYAN, ka, anchor="mm")
        text_a(im, (640, 292), "On the edge", f_tick, MUT, ka, anchor="mm")

    if t < A[3]:
        if t >= A[2]:
            text_a(im, (W / 2, 420), "The hardware averages the stored values — colours and multipliers, separately",
                   f_lab, FG, ease((t - A[2]) / 0.7), anchor="mm")
        return im

    if t < A[7]:
        hy = 345
        text_a(im, (110, hy), "Hardware: average stored, then decode", f_lab, RED,
               ease((t - A[3]) / 0.6))
        text_a(im, (110, hy + 44),
               "avg stored (0.600, 0.175, 0.088)  x  avg M 4.5  →", f_sm, FG,
               ease((t - A[3]) / 0.6))
        _chip(dr, im, 1080, hy + 62, WRONG, "Fringe pixel", RED,
              ease((t - A[4]) / 0.6) if t >= A[4] else 0.0)
        if t >= A[5]:
            cy2 = 545
            text_a(im, (110, cy2), "Correct: decode first, then average the light", f_lab, GREEN,
                   ease((t - A[5]) / 0.6))
            text_a(im, (110, cy2 + 44),
                   "avg of the two true lights  →", f_sm, FG,
                   ease((t - A[5]) / 0.6))
            _chip(dr, im, 1080, cy2 + 62, RIGHT, "True in-between", GREEN,
                  ease((t - A[6]) / 0.6) if t >= A[6] else 0.0)
        return im

    text_a(im, (110, 360), "It shows where brightness changes fastest — high-contrast edges",
           f_lab, FG, ease((t - A[7]) / 0.6))
    ey = 420
    dr.rectangle([110, ey, 500, ey + 90], fill=disp_col(A_TRUE))
    dr.rectangle([500, ey, 560, ey + 90], fill=disp_col(WRONG), outline=RED, width=3)
    dr.rectangle([560, ey, 950, ey + 90], fill=disp_col(B_TRUE))
    text_a(im, (305, ey + 104), "bright", f_sm, FG, anchor="mm")
    text_a(im, (530, ey + 104), "fringe", f_sm, RED, anchor="mm")
    text_a(im, (755, ey + 104), "dark", f_sm, FG, anchor="mm")
    text_a(im, (990, ey + 10), "Too bright, or too dark —", f_sm, FG,
           ease((t - A[7]) / 0.6))
    text_a(im, (990, ey + 42), "never the true in-between", f_sm, FG,
           ease((t - A[7]) / 0.6))
    if t >= A[8]:
        mx, my = 990, 580
        for i, s in enumerate((64, 32, 16)):
            x = mx + sum((64, 32, 16)[:i]) + i * 14
            half = s // 2
            dr.rectangle([x, my + 64 - s, x + half, my + 64], fill=disp_col(A_TRUE))
            dr.rectangle([x + half, my + 64 - s, x + s, my + 64], fill=disp_col(WRONG))
        text_a(im, (mx, my - 28), "Mipmaps inherit the error", f_sm, RED,
               ease((t - A[8]) / 0.6))
        text_a(im, (110, 570), "The data is soft — lightmaps, probes, gentle gradients",
               f_sm, FG, ease((t - A[8]) / 0.6))
        text_a(im, (110, 604), "which is why the flaw is survivable",
               f_sm, FG, ease((t - A[8]) / 0.6))
    if t >= A[10]:
        text_a(im, (W / 2, 680), "You are filtering numbers that are not light — and the edges know",
               f_lab, GOLD, ease((t - A[10]) / 0.7), anchor="mm")
    return im

# ==================================================================
# BEAT 4 — Where it earns its keep
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)

    if t < A[5]:
        text_a(im, (110, 84), "Wherever the data is HDR and the hardware budget is not",
               f_big, FG, ease(t / 0.8))
        cards = [
            (A[2], "lightmaps", "Baked lighting with real range"),
            (A[3], "Light + reflection probes", "The same reason"),
            (A[4], "Mobile HDR", "Phones and tablets"),
        ]
        for i, (st, name, sub) in enumerate(cards):
            if t < st:
                continue
            ca = ease((t - st) / 0.6)
            x = 110 + i * 370
            panel_box(dr, (x, 190, x + 340, 470), fill=mix(BG, PANEL, ca),
                      edge=mix(BG, EDGE, ca))
            if i == 0:
                arr = np.zeros((150, 300, 3), np.float32)
                xs = np.linspace(0, 1, 300)[None, :]; ys = np.linspace(0, 1, 150)[:, None]
                g = np.clip(1.1 - np.sqrt((xs - 0.3) ** 2 + (ys - 0.4) ** 2) * 1.6, 0.05, 1)
                arr[..., 0] = g; arr[..., 1] = g * 0.85; arr[..., 2] = g * 0.6
                gim = Image.fromarray((arr * 255).astype(np.uint8), "RGB").convert("RGBA")
                gim.putalpha(gim.split()[3].point(lambda v: int(v * ca)))
                im.alpha_composite(gim, (x + 20, 220))
                dr = ImageDraw.Draw(im)
            elif i == 1:
                cx, cy, r = x + 170, 295, 72
                for rr in range(r, 0, -2):
                    u = rr / r
                    col = (int(200 * (1 - u) + 60 * u), int(180 * (1 - u) + 90 * u),
                           int(150 * (1 - u) + 160 * u))
                    dr.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                               fill=mix(BG, col, ca))
                dr.ellipse([cx - 22, cy - 30, cx + 6, cy - 6], fill=(255, 255, 255))
            else:
                dr.rounded_rectangle([x + 105, 220, x + 235, 368], 16,
                                     outline=mix(BG, FG, ca), width=3)
                bloom = 0.5 + 0.5 * math.sin(t * 3.0)
                dr.ellipse([x + 140, 260, x + 200, 320], fill=mix(BG, GOLD, ca))
                dr.ellipse([x + 128, 248, x + 212, 332], outline=mix(BG, GOLD, ca * (0.4 + 0.4 * bloom)), width=3)
            text_a(im, (x + 170, 402), name,
                   F(FB, 22) if len(name) > 18 else f_lab, FG, ca, anchor="mm")
            text_a(im, (x + 170, 440), sub, f_tick, MUT, ca, anchor="mm")
            dr.rounded_rectangle([x + 40, 486, x + 300, 522], 8,
                                 outline=mix(BG, RED, ca), width=2)
            text_a(im, (x + 170, 504), "Eight-bit textures only", f_sm, RED, ca,
                   anchor="mm")
        if t >= A[4]:
            text_a(im, (110, 580), "GPUs lacked half-float textures — or charged too much for them —", f_sm, FG,
                   ease((t - A[4]) / 0.6))
            text_a(im, (110, 614), "and had no HDR block compression at all", f_sm, FG,
                   ease((t - A[4]) / 0.6))
        return im

    text_a(im, (110, 84), "RGBM's place in the family", f_big, FG,
           ease((t - A[5]) / 0.6))
    panel_box(dr, (110, 170, 500, 420), fill=PANEL, edge=GOLD, width=3)
    text_a(im, (305, 190), "RGBM Texel", f_lab, FG, anchor="mm")
    for i, (lab, col) in enumerate([("R", (200, 60, 50)), ("G", (60, 170, 80)),
                                    ("B", (70, 110, 220)), ("M", (30, 110, 130))]):
        bx = 130 + i * 92
        dr.rounded_rectangle([bx, 210, bx + 82, 300], 8, fill=col)
        text_a(im, (bx + 41, 255), lab, F(FB, 28), FG, anchor="mm")
    text_a(im, (130, 336), "An ordinary 8-bit texture + alpha", f_sm, MUT)
    text_a(im, (130, 366), "HDR-ness is a convention:", f_tick, GOLD)
    text_a(im, (130, 390), "Encoder + one shader multiply", f_tick, GOLD)
    for i, name in enumerate(("Half-float texel", "BC6H block")):
        x = 560 + i * 330
        panel_box(dr, (x, 170, x + 300, 420), fill=(16, 16, 18), edge=(52, 52, 56))
        text_a(im, (x + 150, 255), name, f_lab, (120, 120, 126), anchor="mm")
    if t >= A[6]:
        ga = ease((t - A[6]) / 0.7)
        dr.rounded_rectangle([560, 268, 1220, 322], 8, fill=mix(BG, (40, 16, 14), ga),
                             outline=mix(BG, RED, ga), width=2)
        text_a(im, (890, 295), "Not available here", f_lab, RED, ga, anchor="mm")
    if t >= A[7]:
        text_a(im, (110, 480), "The hardware understands none of it — it sees an ordinary texture and an alpha channel",
               f_sm, FG, ease((t - A[7]) / 0.6))
    if t >= A[8]:
        text_a(im, (110, 540), "When the hardware offers you real HDR storage, you take it",
               f_lab, FG, ease((t - A[8]) / 0.6))
    if t >= A[9]:
        text_a(im, (W / 2, 640), "RGBM is the trick you keep for when it does not",
               f_lab, GOLD, ease((t - A[9]) / 0.7), anchor="mm")
    return im

if __name__ == "__main__":
    avg_st = tuple((a + b) / 2 for a, b in zip(A_ST, B_ST))
    wrong = tuple(s * (A_M + B_M) / 2 for s in avg_st)
    right = tuple((a + b) / 2 for a, b in zip(A_TRUE, B_TRUE))
    assert all(abs(w - e) < 0.01 for w, e in zip(wrong, WRONG)), wrong
    assert all(abs(r - e) < 0.01 for r, e in zip(right, RIGHT)), right
    print("filtering anchors OK:", [round(v, 3) for v in wrong], [round(v, 3) for v in right])
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
