"""Animated clips for the FXAA episode — What is FXAA? (1280x720).

Created Dec 21, 2026, from the owner-approved script draft of
the same day (Ep102 of the Anti-Aliasing section). Four beats
rendered at FULL segment length (no looping in the build),
30 fps true unique frames, timed from the ASR sentence anchors
in timings.json. FXAA is a post-process over a finished grid of
pixels, so the beats work on one procedural "finished frame":
point-sampled, it carries hard stairs everywhere; the softened
version is the same scene honestly supersampled — the pass is
then shown doing its real steps on that frame (luminance,
contrast detection, edge direction, the walk along the edge,
the blend across it), and charged its real prices (texture
blur, the unrecoverable railing, the HUD rule, the flicker).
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
TAIL_PAD = {1: 0.32, 2: 0.34, 3: 0.34}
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

def _band_fit(im, y, s, alpha, size=26, max_w=1170):
    sz = size
    while sz > 17 and tw(F(FB, sz), s) > max_w:
        sz -= 1
    text_a(im, (W / 2, y), s, F(FB, sz), FG, alpha, anchor="mm")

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

HDR_CLEAR = 3.0

def hdr_gate(t):
    """M1 gate: beat-start headlines in the header-pill zone (pill is
    visible local t 0-2.9 s) stay hidden until the pill clears."""
    return clamp((t - HDR_CLEAR) / 0.5)

def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    if sub:
        text_a(im, (cx, box[1] + 34), title, F(FB, 30), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub, F(FR, 19), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, F(FB, 32), title_col, alpha, anchor="mm")


# ==================================================================
# The finished frame: one procedural scene on a coarse pixel grid.
# scene(u, v) is the continuous truth; the hard render point-
# samples it, the soft render averages 4x4 sub-samples — the same
# relationship the narration draws between rendering and the pass.
# ==================================================================
PW, PH, CELL = 65, 30, 16          # panel pixels: 1040 x 480
PX, PY = 120, 110                  # panel origin on the frame

def _scene(u, v):
    """Continuous scene color at normalized coords (arrays)."""
    u = np.asarray(u, dtype=np.float32); v = np.asarray(v, dtype=np.float32)
    # sky: dark blue-grey gradient
    r = 38 + 26 * (1 - v); g = 48 + 30 * (1 - v); b = 66 + 34 * (1 - v)
    # roof: below the diagonal is warm dark slate
    roof = v > (0.62 - 0.34 * u)
    r = np.where(roof, 96.0, r); g = np.where(roof, 74.0, g); b = np.where(roof, 62.0, b)
    # brick block, lower right
    brick = (u > 0.58) & (v > 0.55)
    bw, bh, mo = 0.075, 0.09, 0.012
    row = np.floor(v / bh)
    uu = u + np.where(row % 2 == 1, bw / 2, 0.0)
    in_b = (uu % bw > mo) & (v % bh > mo)
    r = np.where(brick & in_b, 150.0, r); g = np.where(brick & in_b, 70.0, g); b = np.where(brick & in_b, 54.0, b)
    r = np.where(brick & ~in_b, 104.0, r); g = np.where(brick & ~in_b, 96.0, g); b = np.where(brick & ~in_b, 90.0, b)
    # railing: two thin horizontal bars across the upper third
    rail = ((np.abs(v - 0.30) < 0.008) | (np.abs(v - 0.38) < 0.008)) & (u < 0.8)
    r = np.where(rail, 225.0, r); g = np.where(rail, 228.0, g); b = np.where(rail, 232.0, b)
    # a bright window, upper left
    win = (u > 0.10) & (u < 0.24) & (v > 0.12) & (v < 0.30)
    r = np.where(win, 240.0, r); g = np.where(win, 205.0, g); b = np.where(win, 130.0, b)
    return np.stack([r, g, b], axis=-1)

def _render_scene(sub=1):
    """Panel image (PH, PW, 3): sub=1 point-sampled (hard stairs),
    sub=4 box-averaged (the softened truth)."""
    us = (np.arange(PW * sub) + 0.5) / (PW * sub)
    vs = (np.arange(PH * sub) + 0.5) / (PH * sub)
    uu, vv = np.meshgrid(us, vs)
    img = _scene(uu, vv)
    if sub > 1:
        img = img.reshape(PH, sub, PW, sub, 3).mean(axis=(1, 3))
    return img

_HARD = _render_scene(1)
_SOFT = _render_scene(4)
_LUM = (_HARD @ np.array([0.2126, 0.7152, 0.0722])).astype(np.float32)
# contrast mask: pixels whose luminance jumps against a neighbour
_jump = np.zeros((PH, PW), dtype=bool)
_jump[:, 1:] |= np.abs(_LUM[:, 1:] - _LUM[:, :-1]) > 26
_jump[1:, :] |= np.abs(_LUM[1:, :] - _LUM[:-1, :]) > 26

def _paste_panel(im, arr, alpha=1.0):
    pim = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
    pim = pim.resize((PW * CELL, PH * CELL), Image.NEAREST).convert("RGBA")
    if alpha < 0.999:
        pim.putalpha(pim.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(pim, (PX, PY))

def _panel_frame(dr):
    dr.rectangle([PX - 3, PY - 3, PX + PW * CELL + 3, PY + PH * CELL + 3],
                 outline=EDGE + (255,), width=2)


# ==================================================================
# BEAT 1 — Fix It in Post
# ==================================================================
def beat1(t):
    A = anchors(1)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    _paste_panel(im, _HARD)
    _panel_frame(dr)
    text_a(im, (PX, 84), "The completed frame — the renderer has already gone home",
           F(FR, 24), MUT, ease(t / 0.8) * hdr_gate(t))
    w = word_start(1, 1, 4)
    if t >= w and t < A[5]:
        _chip(im, dr, (880, 620 - 88, 1210, 620), "FXAA",
              "Fast approximate anti-aliasing — a post-process", ease((t - w) / 0.6))
    w2 = word_start(1, 2, 14)
    if t >= w2 and t < A[5]:
        _chip(im, dr, (70, 620 - 88, 470, 620), "Timothy Lottes — Nvidia",
              "Published openly, for anyone to use", ease((t - w2) / 0.6))
    if t >= A[5]:
        # The pass sweeps the frame; behind the sweep the stairs soften.
        sx = PX + clamp((t - A[5]) / 4.5) * PW * CELL
        soft = Image.fromarray(np.clip(_SOFT, 0, 255).astype(np.uint8), "RGB")
        soft = soft.resize((PW * CELL, PH * CELL), Image.NEAREST).convert("RGBA")
        region = soft.crop((0, 0, max(1, int(sx - PX)), PH * CELL))
        im.alpha_composite(region, (PX, PY))
        dr = ImageDraw.Draw(im)
        _panel_frame(dr)
        dr.line([sx, PY - 8, sx, PY + PH * CELL + 8], fill=GOLD + (255,), width=4)
        _paste_band(im, ease((t - A[5]) / 0.6))
        _band_fit(im, 660, "Find the jagged edges in the finished picture — and soften them",
                  ease((t - A[5]) / 0.6))
    if t >= A[6]:
        text_a(im, (W / 2, 660 - 44), "", F(FB, 26), FG, 0.0, anchor="mm")
    return im


# ==================================================================
# BEAT 2 — Reading the Picture
# ==================================================================
def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t >= A[8]:
        # The loneliest artifact: one pixel shouting out of proportion.
        panel_box(dr, (240, 130, 1040, 560))
        dr2 = ImageDraw.Draw(im)
        cx, cy = 640, 345
        settle = ease((t - A[9]) / 1.5) if t >= A[9] else 0.0
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                x = cx + dx * 44; y = cy + dy * 44
                base = 52 + 10 * ((dx * 7 + dy * 13) % 3)
                val = base
                if dx == 0 and dy == 0:
                    val = int(245 - (245 - 96) * settle)
                dr2.rectangle([x - 19, y - 19, x + 19, y + 19],
                              fill=(val, val, val + 6, 255))
        dr2.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=GOLD + (255,), width=3)
        text_a(im, (W / 2, 606), "A single pixel, flashing far brighter than everything around it — reined in",
               F(FR, 25), MUT, ease((t - A[8]) / 0.6), anchor="mm")
        if t >= A[10]:
            # The one dial: effort.
            dx0, dx1, dy = 330, 950, 664
            dr2.line([dx0, dy, dx1, dy], fill=MUT + (255,), width=4)
            mx = dx0 + (dx1 - dx0) * (0.35 + 0.45 * math.sin(t * 0.7) ** 2)
            dr2.ellipse([mx - 11, dy - 11, mx + 11, dy + 11], fill=GOLD + (255,))
            text_a(im, (dx0, dy - 34), "Search less — nearly free", F(FR, 21), MUT, 1.0)
            text_a(im, (dx1, dy - 34), "Search farther — truer blends", F(FR, 21), MUT, 1.0, anchor="rm")
        return im
    lum3 = np.repeat(_LUM[..., None], 3, axis=2)
    _paste_panel(im, lum3)
    _panel_frame(dr)
    text_a(im, (PX, 84), "The frame, read as brightness alone", F(FR, 24), MUT,
           ease((t - A[1]) / 0.6) if t >= A[1] else 0.0)
    if t >= A[3]:
        # Suspect pixels glow where brightness jumps.
        glow = np.zeros((PH, PW, 4), dtype=np.uint8)
        pulse = 0.75 + 0.25 * math.sin(t * 3.0)
        glow[_jump] = (255, 214, 90, int(200 * pulse))
        gim = Image.fromarray(glow, "RGBA").resize((PW * CELL, PH * CELL), Image.NEAREST)
        im.alpha_composite(gim, (PX, PY))
        dr = ImageDraw.Draw(im)
        _panel_frame(dr)
        text_a(im, (W / 2, 630), "High contrast: a pixel whose brightness jumps against its neighbors",
               F(FB, 27), FG, ease((t - A[3]) / 0.6), anchor="mm")
    if t >= A[4] and t < A[5]:
        _chip(im, dr, (400, 620, 880, 690 - 22), "Which way does the edge run?",
              "The blend goes across the edge — never along it", ease((t - A[4]) / 0.6))
    if t >= A[5]:
        # The walk: a dot travels the roofline edge to its end, then
        # the blend crosses the edge along the walked stretch.
        ex0, ey0 = PX + 0.06 * PW * CELL, PY + (0.62 - 0.34 * 0.06) * PH * CELL
        ex1, ey1 = PX + 0.97 * PW * CELL, PY + (0.62 - 0.34 * 0.97) * PH * CELL
        walk = clamp((t - A[5]) / max(1.0, (A[7] - A[5]) * 0.9))
        wx = ex0 + (ex1 - ex0) * walk
        wy = ey0 + (ey1 - ey0) * walk
        dr.line([ex0, ey0, wx, wy], fill=CYAN + (255,), width=4)
        dr.ellipse([wx - 10, wy - 10, wx + 10, wy + 10], fill=CYAN + (255,))
        if t >= A[7]:
            blend = ease((t - A[7]) / 1.2)
            soft = Image.fromarray(np.clip(_SOFT, 0, 255).astype(np.uint8), "RGB")
            soft = soft.resize((PW * CELL, PH * CELL), Image.NEAREST).convert("RGBA")
            soft.putalpha(soft.split()[3].point(lambda v: int(v * 165 * blend)))
            im.alpha_composite(soft, (PX, PY))
            dr = ImageDraw.Draw(im)
            text_a(im, (W / 2, 630), "The blend factor comes from the local contrast — and from that search",
                   F(FR, 25), MUT, ease((t - A[7]) / 0.6), anchor="mm")
    return im


# ==================================================================
# BEAT 3 — It Catches What MSAA Cannot
# ==================================================================
def _row_scene(kind, soft_u):
    """One demo row (1040x118) for beat 3: hard version crossfaded
    to the softened version by soft_u."""
    rw, rh = 260, 30
    us = (np.arange(rw) + 0.5) / rw
    vs = (np.arange(rh) + 0.5) / rh
    uu, vv = np.meshgrid(us, vs)
    if kind == 0:      # alpha cutout: scalloped leaf edge over checker
        leaf = (uu - 0.5) ** 2 + (vv - 0.5) ** 2 < (0.30 + 0.10 * np.sin(uu * 40)) ** 2
        chk = ((np.floor(uu * 26) + np.floor(vv * 8)) % 2) * 26 + 44
        r = np.where(leaf, 92.0, chk); g = np.where(leaf, 168.0, chk); b = np.where(leaf, 84.0, chk)
    elif kind == 1:    # a hard line a shader drew inside a triangle
        tri = (vv > 0.12) & (vv < 0.88) & (uu > 0.08) & (uu < 0.92) & (np.abs(vv - 0.5) < 0.38 - 0.30 * np.abs(uu - 0.5))
        line = tri & (np.abs(vv - (0.24 + 0.5 * uu)) < 0.035)
        r = np.where(tri, 84.0, 30.0); g = np.where(tri, 96.0, 32.0); b = np.where(tri, 128.0, 40.0)
        r = np.where(line, 238.0, r); g = np.where(line, 240.0, g); b = np.where(line, 244.0, b)
    else:              # specular glitter: sparkle dots on a dark surface
        rng = np.random.default_rng(7)
        spark = rng.random((rh, rw)) > 0.986
        base = 46 + 18 * uu
        r = np.where(spark, 245.0, base); g = np.where(spark, 244.0, base); b = np.where(spark, 238.0, base + 8)
    hard = np.stack([r, g, b], axis=-1).astype(np.uint8)
    soft = np.asarray(Image.fromarray(hard).filter(ImageFilter.GaussianBlur(1.6)), dtype=np.float32)
    out = hard.astype(np.float32) * (1 - soft_u) + soft * soft_u
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB") \
        .resize((1040, 118), Image.NEAREST).convert("RGBA")

def beat3(t):
    A = anchors(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t >= A[4]:
        # The price: the same blindness softens texture detail.
        bw_, bh_ = 260, 120
        us = (np.arange(bw_) + 0.5) / bw_
        vs = (np.arange(bh_) + 0.5) / bh_
        uu, vv = np.meshgrid(us, vs)
        bw2, bh2, mo = 0.075, 0.16, 0.014
        row = np.floor(vv / bh2)
        u2 = uu + np.where(row % 2 == 1, bw2 / 2, 0.0)
        in_b = (u2 % bw2 > mo) & (vv % bh2 > mo)
        r = np.where(in_b, 150.0, 104.0); g = np.where(in_b, 70.0, 96.0); b = np.where(in_b, 54.0, 90.0)
        wall = Image.fromarray(np.stack([r, g, b], axis=-1).astype(np.uint8), "RGB")
        wall = wall.resize((880, 400), Image.NEAREST)
        drw = ImageDraw.Draw(wall)
        drw.rectangle([560, 52, 850, 150], fill=(228, 226, 220))
        drw.text((586, 78), "COLOR", font=F(FB, 62), fill=(30, 30, 36))
        blur = ease(clamp((t - A[5]) / 3.0)) * 2.6
        if blur > 0.05:
            wall = wall.filter(ImageFilter.GaussianBlur(blur))
        im.alpha_composite(wall.convert("RGBA"), (200, 130))
        dr = ImageDraw.Draw(im)
        dr.rectangle([197, 127, 1083, 533], outline=EDGE + (255,), width=2)
        text_a(im, (W / 2, 584), "The mortar lines, the lettering on a sign — they look exactly like geometry edges",
               F(FR, 25), MUT, ease((t - A[4]) / 0.6), anchor="mm")
        if t >= A[7]:
            _paste_band(im, ease((t - A[7]) / 0.6))
            _band_fit(im, 640, "Textures come out a little blurred — fine detail a little smeared",
                      ease((t - A[7]) / 0.6))
        if t >= A[8]:
            text_a(im, (W / 2, 84), "It is not smoothing the scene. It is smoothing anything that resembles a stair.",
                   F(FB, 28), GOLD, ease((t - A[8]) / 0.6), anchor="mm")
        return im
    labels = ["The cut edge inside an alpha-blended texture",
              "The hard line a shader drew inside a triangle",
              "The glitter of a specular artifact"]
    for i in range(3):
        y = 120 + i * 168
        soft_u = ease(clamp((t - A[2] - i * 0.9) / 1.6)) if t >= A[2] else 0.0
        im.alpha_composite(_row_scene(i, soft_u), (120, y))
        dr = ImageDraw.Draw(im)
        dr.rectangle([117, y - 3, 1163, y + 121], outline=EDGE + (255,), width=2)
        text_a(im, (120, y + 132), labels[i], F(FR, 23), MUT,
               ease((t - A[1]) / 0.6) if t >= A[1] else 0.0)
    text_a(im, (W / 2, 664), "None of these exist as geometry. All of them exist as contrast.",
           F(FB, 27), FG, ease((t - A[2]) / 0.6) if t >= A[2] else 0.0, anchor="mm")
    return im


# ==================================================================
# BEAT 4 — The Fine Print
# ==================================================================
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    if t >= A[6]:
        # The flicker, then the door to the next method.
        _paste_panel(im, _HARD if int(t * 3) % 2 == 0 else _SOFT)
        _panel_frame(dr)
        if t >= A[7]:
            _paste_band(im, ease((t - A[7]) / 0.6))
            _band_fit(im, 640, "What if the pass could remember last frame?",
                      ease((t - A[7]) / 0.6))
        if t >= A[9]:
            text_a(im, (W / 2, 84), "That is TAA.", F(FB, 40), GOLD,
                   ease((t - A[9]) / 0.6), anchor="mm")
        return im
    if t >= A[3]:
        # The HUD rule: interface drawn over the pass gets softened
        # into mush; drawn afterward, it stays crisp.
        _paste_panel(im, _SOFT)
        _panel_frame(dr)
        hud = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        hd = ImageDraw.Draw(hud)
        hd.line([618, 300, 662, 300], fill=(245, 245, 245, 255), width=5)
        hd.line([640, 278, 640, 322], fill=(245, 245, 245, 255), width=5)
        hd.ellipse([628, 288, 652, 312], outline=(245, 245, 245, 255), width=4)
        hd.rectangle([950, 150, 1210, 210], outline=(245, 245, 245, 255), width=3)
        hd.text((972, 166), "SCORE 1250", font=F(FB, 30), fill=(245, 245, 245, 255))
        hd.rectangle([70, 560, 330, 616], outline=(245, 245, 245, 255), width=3)
        hd.text((92, 576), "MENU", font=F(FB, 28), fill=(245, 245, 245, 255))
        if t < A[5]:
            mush = ease(clamp((t - A[4]) / 1.2))
            if mush > 0.05:
                hud = hud.filter(ImageFilter.GaussianBlur(3.2 * mush))
            im.alpha_composite(hud, (0, 0))
            dr = ImageDraw.Draw(im)
            text_a(im, (W / 2, 664), "To FXAA, text and crosshairs are just more high-contrast edges",
                   F(FR, 25), MUT, ease((t - A[3]) / 0.6), anchor="mm")
        else:
            im.alpha_composite(hud, (0, 0))
            dr = ImageDraw.Draw(im)
            text_a(im, (W / 2, 664), "So the interface is drawn afterward — on top of the treated frame",
                   F(FB, 26), FG, ease((t - A[5]) / 0.6), anchor="mm")
        return im
    # The unrecoverable railing: present in the scene's truth, absent
    # from the finished frame.
    _paste_panel(im, _HARD)
    _panel_frame(dr)
    if t < A[2]:
        # truth overlay: a thin diagonal wire the grid never caught
        gx0, gy0 = PX + 60, PY + 400
        gx1, gy1 = PX + 700, PY + 210
        a = 0.85 * (1 - ease(clamp((t - A[1]) / 1.0))) if t >= A[1] else 0.85
        dr.line([gx0, gy0, gx1, gy1], fill=(255, 92, 80, int(255 * max(0.0, a))), width=3)
        if t >= A[1]:
            text_a(im, (gx1 + 16, gy1 - 8), "The scene's truth", F(FR, 22), RED,
                   max(0.0, a), anchor="lm")
    if t >= A[2]:
        _chip(im, dr, (700, 560, 1210, 648), "Not in the frame",
              "What never rendered cannot be recovered", ease((t - A[2]) / 0.6),
              title_col=RED)
        text_a(im, (W / 2, 84), "The thin railing fell between pixel centers — and never rendered",
               F(FR, 24), MUT, ease((t - A[2]) / 0.6), anchor="mm")
    return im

if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("CLIPS DONE")
