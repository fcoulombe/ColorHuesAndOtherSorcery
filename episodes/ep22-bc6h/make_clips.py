"""Animated programmatic clips for Episode 21 — What is BC6H? (1280x720).

Created Dec 4, 2026, from the owner-approved script draft of Dec 3,
2026. Four beats, one animated diagram each, rendered at FULL segment
length (no looping in the build), 30 fps true unique frames, timed
from the ASR sentence anchors in timings.json:

  Beat 1 — the same HDR texture twice, priced: half float at eight
  bytes per pixel, BC6H at one byte per pixel. The BC6H copy grows a
  visible grid of 4x4 blocks ("128 bits per 4x4 block = 8 bits per
  pixel"); a straight, even value ramp runs 0 to 65,504 (the top of
  half float) with NO curve drawn on it; the two Vulkan spellings
  appear as on-screen text; the unsigned and signed half modes show
  their ranges on two mini axes.
  Beat 2 — one 4x4 block magnified: two endpoint swatches anchor a
  gradient bar, the sixteen pixels light up one at a time with their
  index numbers and snap to their blend points; then a partition
  line cuts diagonally through the block, each region grows its own
  endpoint pair, and a hard edge that was smearing snaps sharp.
  Beat 3 — a reflective sphere samples an environment map of a bright
  sky while the size readout ticks down from the half-float cost to
  the BC6H cost; HDR lightmap and HDR source texture cards join,
  stamped "linear light, compressed"; an alpha slot slides in beside
  the BC6H block and is crossed out, and a BC7 card takes the alpha
  instead.
  Beat 4 — the two-column comparison with Episode 20's RGBM builds
  row by row (BC6H: hardware decompresses at sampling, filtering
  averages decoded light, nothing in your shader; RGBM: an ordinary
  eight-bit texture, multiplier parked in alpha, one multiply in
  your shader, filtering runs on encoded values), then a platform
  strip ticks desktop + console for BC6H and eight-bit-only hardware
  for RGBM.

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
TAIL_PAD = {1: 0.23, 2: 0.38, 3: 0.36}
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
        fn(k / FPS).convert("RGB").save(os.path.join(fd, f"{k:04d}.png"), compress_level=1)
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

def sky_image(w, h):
    """A small HDR-looking sky: blue gradient, bright sun disc, clouds
    suggested by soft bands. Display-tonemapped for the diagram."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    v = 1.0 - yy / max(h - 1, 1)
    r = 0.25 + 0.45 * v; g = 0.45 + 0.35 * v; b = 0.85
    d = np.sqrt(((xx - w * 0.72) / (w * 0.16)) ** 2 +
                ((yy - h * 0.30) / (h * 0.22)) ** 2)
    sun = np.exp(-d * d * 2.2)
    cloud = 0.10 * np.sin(xx / w * 9.0 + v * 4.0) * np.sin(v * 11.0)
    arr = np.stack([r + sun * 1.6 + cloud, g + sun * 1.5 + cloud,
                    b + sun * 1.1 + cloud * 0.5], -1)
    return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8),
                           "RGB").convert("RGBA")

SKY = sky_image(440, 250)

# ==================================================================
# BEAT 1 — A format built for HDR
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)
    f_mono = F(FR, 20)

    text_a(im, (110, 84), "the same HDR texture, two very different prices",
           f_big, FG, ease(t / 0.8))
    # ---- two copies of the texture, priced (sentences 1-2) ----
    panels = [(110, 150, "half float", "8 bytes per pixel"),
              (690, 150, "BC6H", "1 byte per pixel")]
    for i, (x0, y0, name, price) in enumerate(panels):
        st = 0.0 if i == 0 else A[1]
        a = ease((t - st) / 0.7) if t >= st else 0.0
        if a <= 0: continue
        sky = SKY.copy()
        sky.putalpha(sky.split()[3].point(lambda v: int(v * a)))
        im.alpha_composite(sky, (x0, y0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([x0, y0, x0 + 440, y0 + 250], 8,
                             outline=mix(BG, EDGE, a), width=2)
        text_a(im, (x0, y0 + 262), name, f_lab, FG, a)
        pw_ = tw(f_lab, price)
        dr.rounded_rectangle([x0 + 440 - pw_ - 24, y0 + 256, x0 + 440,
                              y0 + 296], 8, fill=mix(BG, PANEL, a),
                             outline=mix(BG, GOLD if i else MUT, a), width=2)
        text_a(im, (x0 + 440 - pw_ - 12, y0 + 264), price, f_lab, FG, a)
    # ---- the BC6H copy grows its 4x4 block grid (sentences 3-4) ----
    if t >= A[2]:
        ga = ease((t - A[2]) / 0.9)
        x0, y0 = 690, 150
        bw, bh = 440 / 8, 250 / 8   # block grid at texture scale: 8x8 blocks
        for i in range(9):
            x = x0 + i * bw
            dr.line([x, y0, x, y0 + 250 * ga], fill=mix(BG, FG, ga * 0.85), width=2)
        for j in range(9):
            y = y0 + j * bh
            dr.line([x0, y, x0 + 440 * ga, y], fill=mix(BG, FG, ga * 0.85), width=2)
        # one block highlighted
        hx, hy = x0 + 3 * bw, y0 + 2 * bh
        dr.rectangle([hx, hy, hx + bw, hy + bh], outline=GOLD, width=4)
        if t >= A[3]:
            text_a(im, (690, 452), "stored in 4x4 blocks",
                   f_lab, FG, ease((t - A[3]) / 0.6))
            text_a(im, (690, 488), "128 bits per block = 8 bits per pixel",
                   f_sm, CYAN, ease((t - A[3]) / 0.6))
    if t >= A[4]:
        text_a(im, (110, 452), "the difference is what those bits mean",
               f_lab, FG, ease((t - A[4]) / 0.6))
    # ---- the straight value ramp + API spellings (sentence 6) ----
    if t >= A[5]:
        ra = ease((t - A[5]) / 0.8)
        rx0, rx1, ry = 110, 700, 640
        dr.line([rx0, ry, rx1, ry], fill=mix(BG, FG, ra), width=3)
        # a perfectly straight ramp of ticks: linear light, no curve
        for i in range(25):
            u = i / 24
            x = rx0 + (rx1 - rx0) * u
            hgt = 14 + 46 * u
            dr.line([x, ry, x, ry - hgt], fill=mix(BG, CYAN, ra), width=3)
        dr.line([rx0, ry - 14, rx0 + (rx1 - rx0) * ra, ry - 14 - 46 * ra],
                fill=mix(BG, GOLD, ra), width=3)
        text_a(im, (rx0, ry - 108), "linear values — a straight ramp, no curve",
               f_sm, FG, ra)
        text_a(im, (rx0, ry + 14), "0", f_tick, MUT, ra)
        _lab = "65,504"
        text_a(im, (rx1 - tw(f_tick, _lab), ry + 14), _lab, f_tick, MUT, ra)
        text_a(im, (760, 632), "VK_FORMAT_BC6H_UFLOAT_BLOCK", f_mono, FG, ra)
        text_a(im, (760, 662), "VK_FORMAT_BC6H_SFLOAT_BLOCK", f_mono, FG, ra)
    # ---- the two modes (sentences 7-9) ----
    if t >= A[6]:
        modes = [(7, "unsigned half", "0 … 65,504"),
                 (8, "signed half", "-65,504 … 65,504")]
        for si, name, rng in modes:
            if t < A[si]: continue
            ma = ease((t - A[si]) / 0.6)
            y = 540 + (si - 7) * 48
            text_a(im, (760, y), name, f_lab, FG, ma)
            text_a(im, (1010, y + 4), rng, f_tick, CYAN, ma)
    if t >= A[9]:
        text_a(im, (W / 2, 700 - 8), "", f_sm, FG)  # (kept clear for captions)
    return im

# ==================================================================
# BEAT 2 — How the block works
# ==================================================================
# cell blend weights along x (index per column), two endpoint colours
E0 = (46, 84, 190); E1 = (255, 196, 84)
E2 = (30, 160, 120); E3 = (240, 90, 140)
def _blend(a, b, u): return mix(a, b, u)

def beat2(t):
    A = anchors(2)
    D = seg_dur(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)

    text_a(im, (110, 84), "sixteen HDR pixels in 128 bits", f_big, FG,
           ease(t / 0.8))
    # ---- the magnified block ----
    bx, by, cs = 130, 170, 104   # cell size; block spans 416 px
    part = t >= A[5]
    pu = ease((t - A[5]) / 1.2) if part else 0.0
    lit_prog = 0.0
    if t >= A[3]:
        lit_prog = clamp((t - A[3]) / max(0.1, (A[5] - A[3]) * 0.92))
    n_lit = int(lit_prog * 16 + 0.0001)
    for r in range(4):
        for c in range(4):
            k = r * 4 + c
            x0, y0 = bx + c * cs, by + r * cs
            region_b = (c - r) >= 1     # below-right of the diagonal
            if part and pu > 0:
                # partitioned: two gradients, hard edge on the diagonal
                if region_b:
                    col = _blend(E2, E3, (c + r) / 6.0)
                else:
                    col = _blend(E0, E1, c / 3.0)
                base = _blend(_blend(E0, E1, c / 3.0), col, pu)
            else:
                base = _blend(E0, E1, c / 3.0)
                # the smearing edge before the partition: rows bleed
                if r >= 2:
                    base = mix(base, (200, 170, 120), 0.25)
            if t < A[3]:
                fill = (38, 38, 46) if k >= n_lit else base
                dr.rounded_rectangle([x0 + 3, y0 + 3, x0 + cs - 3, y0 + cs - 3],
                                     8, fill=fill, outline=EDGE, width=2)
                if t < A[1]:
                    text_a(im, ((x0 + x0 + cs) / 2, (y0 + y0 + cs) / 2), "?",
                           f_big, MUT, anchor="mm")
            else:
                on = k < n_lit
                fill = base if on else (38, 38, 46)
                dr.rounded_rectangle([x0 + 3, y0 + 3, x0 + cs - 3, y0 + cs - 3],
                                     8, fill=fill, outline=EDGE, width=2)
                if on:
                    idx = (0, 1, 2, 3)[c] if not (part and region_b) else (0, 1, 2, 3)[(c + r) % 4]
                    text_a(im, (x0 + 10, y0 + 8), str(idx), f_tick, FG)
    dr.rounded_rectangle([bx, by, bx + 4 * cs, by + 4 * cs], 10, outline=FG, width=3)
    # partition line sweeps in
    if part:
        ex = bx + 4 * cs * pu; ey = by + 4 * cs * pu
        dr.line([bx, by, ex, ey], fill=FG, width=4)
    text_a(im, (bx, by + 4 * cs + 16), "one 4x4 block, magnified", f_sm, MUT,
           ease((t - A[1]) / 0.6) if t >= A[1] else 0.0)
    # ---- the gradient bar with endpoints (sentences 4-5) ----
    if t >= A[3]:
        ga = ease((t - A[3]) / 0.7)
        gx0, gx1, gy = 640, 1170, 300
        for i in range(53):
            u = i / 52
            dr.line([gx0 + (gx1 - gx0) * u, gy, gx0 + (gx1 - gx0) * u, gy + 44],
                    fill=mix(BG, _blend(E0, E1, u), ga), width=12)
        dr.rounded_rectangle([gx0 - 58, gy - 6, gx0 - 6, gy + 50], 8,
                             fill=mix(BG, E0, ga), outline=mix(BG, EDGE, ga), width=2)
        dr.rounded_rectangle([gx1 + 6, gy - 6, gx1 + 58, gy + 50], 8,
                             fill=mix(BG, E1, ga), outline=mix(BG, EDGE, ga), width=2)
        text_a(im, (gx0 - 58, gy + 58), "endpoint A", f_tick, MUT, ga)
        text_a(im, (gx1 - 20, gy + 58), "endpoint B", f_tick, MUT, ga)
        text_a(im, (gx0 - 58, gy - 44), "endpoints + per-pixel indices", f_lab,
               FG, ga)
        # a travelling read head: pixel index -> blend point (sentence 5)
        if t >= A[4]:
            hu = ((t - A[4]) * 0.45) % 1.0
            hx = gx0 + (gx1 - gx0) * hu
            dr.line([hx, gy - 18, hx, gy + 62], fill=FG, width=3)
            lx = min(max(hx, gx0 + 185), gx1 - 185)
            text_a(im, (lx, gy + 92), "read a pixel: blend by its index",
                   f_sm, FG, ease((t - A[4]) / 0.5), anchor="mm")
    # ---- the partition's second gradient (sentence 6) ----
    if part:
        ga = ease((t - A[5]) / 0.7)
        gx0, gx1, gy = 640, 1170, 470
        for i in range(53):
            u = i / 52
            dr.line([gx0 + (gx1 - gx0) * u, gy, gx0 + (gx1 - gx0) * u, gy + 44],
                    fill=mix(BG, _blend(E2, E3, u), ga), width=12)
        dr.rounded_rectangle([gx0 - 58, gy - 6, gx0 - 6, gy + 50], 8,
                             fill=mix(BG, E2, ga), outline=mix(BG, EDGE, ga), width=2)
        dr.rounded_rectangle([gx1 + 6, gy - 6, gx1 + 58, gy + 50], 8,
                             fill=mix(BG, E3, ga), outline=mix(BG, EDGE, ga), width=2)
        text_a(im, (gx0 - 58, gy - 44),
               "partitions: two regions, two gradients", f_lab, FG, ga)
        text_a(im, (gx0 - 58, gy + 62),
               "a hard edge stays hard — no smearing", f_sm, GREEN, ga)
    # ---- lossy, but precise (sentence 7) ----
    if t >= A[6]:
        text_a(im, (640, 596), "lossy — but the endpoints are half floats,",
               f_lab, FG, ease((t - A[6]) / 0.6))
        text_a(im, (640, 632), "so the recipe is a precise one", f_lab, FG,
               ease((t - A[6] - 0.4) / 0.6) if t > A[6] + 0.4 else 0.0)
    # ---- free decode (sentences 8-9) ----
    if t >= A[7]:
        da = ease((t - A[7]) / 0.7)
        panel_box(dr, (130, 636, 570, 686), fill=mix(BG, PANEL, da),
                  edge=mix(BG, GREEN, da))
        text_a(im, (150, 652), "decode: texture unit, at sampling — free",
               f_tick, FG, da)
    if t >= A[8]:
        text_a(im, (640, 678), "filtering averages decoded, linear light",
               f_sm, CYAN, ease((t - A[8]) / 0.6))
    return im

# ==================================================================
# BEAT 3 — Where BC6H lives
# ==================================================================
def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)

    text_a(im, (110, 84), "the standard compressed home for HDR data",
           f_big, FG, ease(t / 0.8))
    # ---- environment map + reflective sphere (sentences 1-2) ----
    ex, ey = 110, 150
    env = SKY.resize((520, 300))
    im.alpha_composite(env, (ex, ey))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([ex, ey, ex + 520, ey + 300], 8, outline=EDGE, width=2)
    text_a(im, (ex, ey + 312), "environment map — sky, highlights, sun discs",
           f_sm, FG, ease((t - A[1]) / 0.6) if t >= A[1] else ease(t / 0.8))
    # sampling rays travel map -> sphere
    sx, sy, sr = 880, 300, 118
    for k in range(3):
        ph = ((t * 0.55) + k / 3.0) % 1.0
        px_ = ex + 520 + (sx - sr - (ex + 520)) * ph
        py_ = ey + 150 + (sy - ey - 150) * ph + 26 * math.sin(ph * math.pi)
        dr.ellipse([px_ - 5, py_ - 5, px_ + 5, py_ + 5], fill=FG)
    # the sphere: radial gradient with a sun glint, reflections stay put
    sph = Image.new("RGBA", (2 * sr, 2 * sr), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:2 * sr, 0:2 * sr].astype(np.float32)
    dd = np.sqrt(((xx - sr) / sr) ** 2 + ((yy - sr) / sr) ** 2)
    glint = np.exp(-(((xx - sr * 0.62) / (sr * 0.30)) ** 2 +
                     ((yy - sr * 0.55) / (sr * 0.30)) ** 2) * 2.5)
    base = np.clip(1.05 - dd, 0, 1)
    arr = np.stack([base * 0.45 + glint * 1.5, base * 0.60 + glint * 1.4,
                    base * 0.95 + glint * 1.1], -1)
    arr = np.concatenate([arr, (dd <= 1.0)[..., None].astype(np.float32)], -1)
    sph = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGBA")
    im.alpha_composite(sph, (sx - sr, sy - sr))
    dr = ImageDraw.Draw(im)
    dr.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], outline=EDGE, width=2)
    text_a(im, (sx, sy + sr + 16), "sampled from every reflective surface",
           f_sm, FG, ease((t - A[1]) / 0.6) if t >= A[1] else 0.0, anchor="mm")
    # the size readout ticks down (sentence 2)
    if t >= A[1]:
        du = clamp((t - A[1]) / max(0.1, (A[2] - A[1]) * 0.9))
        cost = 8.0 - 7.0 * ease(du)
        lab = ("1 byte per pixel" if du > 0.98
               else f"{cost:.1f} bytes per pixel")
        text_a(im, (ex, ey + 348), lab, f_lab,
               GREEN if du > 0.98 else FG, ease((t - A[1]) / 0.4))
        if du > 0.5:
            text_a(im, (ex + 300, ey + 352),
                   "bandwidth saving matters as much as memory", f_tick, MUT,
                   ease((du - 0.5) / 0.5))
    # ---- two more cards (sentence 3) ----
    if t >= A[2]:
        ca = ease((t - A[2]) / 0.7)
        for i, name in enumerate(("HDR lightmap", "HDR source texture")):
            x0 = 110 + i * 300; y0 = 556
            panel_box(dr, (x0, y0, x0 + 280, y0 + 92), fill=mix(BG, PANEL, ca),
                      edge=mix(BG, EDGE, ca))
            text_a(im, (x0 + 18, y0 + 16), name, F(FB, 23), FG, ca)
            text_a(im, (x0 + 18, y0 + 52), "linear light, compressed", f_tick,
                   GREEN, ca)
    # ---- the missing alpha (sentences 4-6) ----
    if t >= A[3]:
        aa = ease((t - A[3]) / 0.7)
        bx, by = 740, 540
        # BC6H channel cells R G B + the alpha slot that is not there
        for i, ch in enumerate("RGB"):
            x0 = bx + i * 62
            dr.rounded_rectangle([x0, by, x0 + 54, by + 54], 8,
                                 fill=mix(BG, PANEL, aa), outline=mix(BG, EDGE, aa),
                                 width=2)
            text_a(im, (x0 + 27, by + 27), ch, f_lab, FG, aa, anchor="mm")
        ax = bx + 3 * 62 + 14
        dr.rounded_rectangle([ax, by, ax + 54, by + 54], 8,
                             outline=mix(BG, RED, aa), width=3)
        text_a(im, (ax + 27, by + 27), "A", f_lab, mix(BG, RED, aa), aa,
               anchor="mm")
        dr.line([ax - 6, by - 6, ax + 60, by + 60], fill=mix(BG, RED, aa), width=4)
        dr.line([ax - 6, by + 60, ax + 60, by - 6], fill=mix(BG, RED, aa), width=4)
        text_a(im, (bx, by + 66), "BC6H is colour only",
               f_lab, FG, aa)
        text_a(im, (bx, by + 100), "no alpha channel", f_sm, FG, aa)
        if t >= A[5]:
            ba = ease((t - A[5]) / 0.7)
            text_a(im, (bx, by + 128),
                   "alpha belongs to BC7 — the family's eight-bit member",
                   f_tick, FG, ba)
            text_a(im, (bx, by + 154),
                   "HDR that truly needs alpha: plain half float",
                   f_tick, MUT, ba)
    # ---- closing line (sentences 7-8) ----
    if t >= A[7]:
        text_a(im, (110, 690), "you compress, you sample, you get light",
               f_lab, GREEN, ease((t - A[7]) / 0.7))
    return im

# ==================================================================
# BEAT 4 — Compression, or a trick
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    f_lab = F(FB, 26); f_sm = F(FR, 21); f_big = F(FB, 32); f_tick = F(FR, 19)

    text_a(im, (110, 84), "the same problem — HDR data, limited bits",
           f_big, FG, ease(t / 0.8))
    # ---- column headers (sentence 2) ----
    cols = [(110, "BC6H", CYAN), (670, "RGBM", GOLD)]
    if t >= A[1]:
        ha = ease((t - A[1]) / 0.6)
        for x0, name, col in cols:
            dr.rectangle([x0, 140, x0 + 500, 148], fill=mix(BG, col, ha))
            text_a(im, (x0, 160), name, f_big, FG, ha)
    # ---- rows ----
    left = ["hardware decompresses at sampling",
            "filtering averages decoded light",
            "nothing in your shader",
            "linear light from the start —",
            ]
    left2 = [None, None, None, "no dial to tune, no decode to write"]
    right = ["an ordinary eight-bit texture",
             "multiplier parked in alpha",
             "one multiply in your shader —"]
    right2 = [None, None, "filtering runs on encoded values"]
    # row timing: left rows 1-3 at sentence 3, left row 4 at sentence 4,
    # right rows at sentence 5
    row_start = [(2, 0), (2, 1), (2, 2), (3, 3)]
    for x0, rows, rows2, starts in (
            (110, left, left2, row_start), (670, right, right2,
                                            [(4, 0), (4, 1), (4, 2)])):
        for (si, ri) in starts:
            if t < A[si]: continue
            stagger = 0.55 * ri if si in (2, 4) else 0.0
            ra = ease((t - A[si] - stagger) / 0.6)
            if ra <= 0: continue
            y = 226 + ri * 74
            panel_box(dr, (x0, y, x0 + 500, y + 62), fill=mix(BG, PANEL, ra),
                      edge=mix(BG, EDGE, ra))
            if rows2[ri]:
                text_a(im, (x0 + 18, y + 8), rows[ri], f_sm, FG, ra)
                text_a(im, (x0 + 18, y + 34), rows2[ri], f_sm, FG, ra)
            else:
                text_a(im, (x0 + 18, y + 19), rows[ri], f_sm, FG, ra)
    # ---- the verdict (sentences 6-7) ----
    if t >= A[5]:
        text_a(im, (110, 540), "one is compression", f_big, GREEN,
               ease((t - A[5]) / 0.6))
    if t >= A[6]:
        text_a(im, (670, 540), "the other is a trick", f_big, GOLD,
               ease((t - A[6]) / 0.6))
    # ---- platform strip (sentence 8) ----
    if t >= A[7]:
        pa = ease((t - A[7]) / 0.7)
        dr.line([110, 616, 1170, 616], fill=mix(BG, EDGE, pa), width=2)
        t1 = "desktop and console — BC6H is there"
        text_a(im, (110, 632), t1, f_sm, FG, pa)
        text_a(im, (110 + tw(f_sm, t1) + 16, 630), "✓", f_lab, GREEN, pa)
        t2 = "eight-bit-only hardware — RGBM, the trick stays"
        text_a(im, (110, 664), t2, f_sm, FG, pa)
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
