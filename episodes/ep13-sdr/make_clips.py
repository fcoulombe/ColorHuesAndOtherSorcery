#!/usr/bin/env python3
"""Animated programmatic clips for Episode 13 — What is SDR? (1280x720).

Nov 26, 2026 redesign (owner: "Ep13 needs much cooler animation too"):
all four beats re-rendered as rich cinematic scenes at 30 fps, each at
FULL segment length (no looping in the build), replacing the plain
15 fps diagram clips. Narration, headers and panels are unchanged.

  beat1 — a CRT glowing in a dim room; a brightness meter fills
          0.1 -> 100 cd/m2, the ratio counts up to 1000:1, and a
          Rec.709 gamut triangle badge ties colour in.
  beat2 — a beam of light travels along a gamma curve; a greyscale
          strip passes through and comes out re-spaced (shadows
          stretched, highlights compressed); a "BT.1886 — the display
          reference" chip sits at top right from the first frame.
  beat3 — colourful image tiles flood in and assemble into a browser
          window; the untagged tile carries its "sRGB (assumed)" tag
          from the moment it lands; timeline chips 1996 / IEC standard.
  beat4 — the TRUE sRGB transfer curve (linear toe 1/12.92 below
          0.04045, ((v+0.055)/1.055)^2.4 above) against a pure-gamma
          ghost; a magnifier zooms into the near-black toe; the
          darkest 20 code steps stay usable on sRGB and crush into
          one blob on pure gamma.

Nov 30, 2026 rework (owner direction): beat 4 rewritten around the
full piecewise definition — both formulas (decode + encode) on screen,
the threshold point marked, the magnifier reframed as the straight
toe vs pure gamma 2.4's near-vertical rise, emphasis borders following
the narration. Two new beats appended:
  beat5 — sRGB texture sampling: API view-format chips (Vulkan /
          Metal / Direct3D), a texel grid with a hard edge, a 2x2 kernel
          sweeping the edge, and a checkerboard that minifies and
          averages two ways — in linear (correct, settles at 188) and
          in gamma space (too dark, settles at 128) — plus the
          colour-vs-data rule (sRGB view vs plain view). (Checker demo
          replaced the twin filtering profiles Dec 1, 2026, owner
          feedback on the preview; view framing Dec 1, 2026.)
  beat6 — sRGB framebuffer / swapchain blending: a translucent
          fragment fading in and out over a gradient in a slow loop,
          blended in linear vs in gamma space (too dark, fringed),
          both panels in sync, and the decode -> blend -> encode
          write path lighting up step by step; the targets panel
          states the plain-image + sRGB-view rule for all three APIs
          and a footer carries the compute point. (Alpha-ramp redesign
          Dec 1, 2026, owner feedback: the old slide-in read static.)

Segment lengths are probed from audio-umbrella/beatN.mp3 (the build
slows narration at atempo 0.92) so each clip exactly covers its beat.
Movement is the scene itself animating — no Ken Burns. All text is
programmatic PIL (localizable). No baked-in titles: the build's
header owns the topic title, so the top band stays clear.

Nov 27, 2026 — no-progressive-reveal pass (visual standard #12, the
Ep16 treatment, approved series-wide by the owner): every label,
chip, badge, value and diagram is present whole from frame 1.
Kept as motion are only genuine demonstrations: the CRT power-on
and the meter fill (beat 1), the beam travelling the gamma curve
while the signal strip re-spaces (beat 2), the gallery tiles flying
in and the untagged tile colourising as "assumed sRGB" takes effect
(beat 3 — its tag now rides in with the tile instead of snapping on
at 25 s), and the magnifier travelling to the toe (beat 4). The
darkest-20 code-step diagram is static from frame 1.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (14, 14, 18); FG = (240, 240, 235); MUT = (172, 172, 168)
ACC = (255, 128, 0); ACC_TXT = (255, 255, 255); AMBER = (255, 170, 60); CYAN = (90, 200, 255)
RED = (255, 92, 80); GREY = (150, 150, 158); GOLD = (255, 214, 90)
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

# Mirror of build_umbrella.TAIL_PAD: clips render at FULL segment length
# (narration + tail pad) so the build never has to loop a clip across a
# join (Nov 30, 2026 — beats 4/5 carry pads; beat 3's pad predates this).
TAIL_PAD = {1: 0.320, 2: 0.240, 3: 0.700, 4: 0.390}
_SEG_DUR_CACHE = {}

def seg_dur(idx):
    if idx in _SEG_DUR_CACHE:
        return _SEG_DUR_CACHE[idx]
    p = os.path.join(HERE, "audio-umbrella", f"beat{idx}.mp3")
    if not os.path.exists(p):
        p = os.path.join(HERE, "audio", f"beat{idx}.mp3")
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", p],
                         capture_output=True, text=True)
    d = float(json.loads(out.stdout)["format"]["duration"]) / ATEMPO \
        + TAIL_PAD.get(idx, 0.0)
    _SEG_DUR_CACHE[idx] = d
    return d

def render(idx, fn):
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    fd = os.path.join(FRAMES, f"beat{idx}"); os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd):
        os.remove(os.path.join(fd, old))
    for k in range(n):
        fn(k / FPS).convert("RGB").save(os.path.join(fd, f"{k:04d}.png"))
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(fd, "%04d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out, f"({n} frames, {n / FPS:.2f}s)")

_scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))

def text_a(im, xy, text, font, fill, alpha=1.0):
    """Draw text with global alpha (small temp layer, cheap)."""
    if alpha <= 0: return
    if alpha >= 0.999:
        ImageDraw.Draw(im).text(xy, text, font=font, fill=fill); return
    bb = _scratch.textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0] + 4, bb[3] - bb[1] + 4
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-bb[0] + 2, -bb[1] + 2), text, font=font,
                             fill=fill + (255,))
    tmp.putalpha(tmp.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(tmp, (int(xy[0]) - 2, int(xy[1]) - 2))

def glow_dot(size, color):
    """Radial glow sprite whose alpha falls smoothly to exactly 0 at
    the sprite edge (no visible square boundary when composited)."""
    yy, xx = np.mgrid[0:size, 0:size]
    r = np.sqrt(((xx - size / 2) / (size / 2)) ** 2 +
                ((yy - size / 2) / (size / 2)) ** 2)
    a = np.clip(1 - r, 0, 1) ** 2
    arr = np.zeros((size, size, 4), dtype=np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = color
    arr[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")

_ALPHA_CACHE = {}

def _scaled_alpha(layer, alpha):
    """Copy of a (reused) layer with its alpha scaled — numpy-fast,
    cached per layer object so big glow sprites stay cheap per frame."""
    key = id(layer)
    ent = _ALPHA_CACHE.get(key)
    if ent is None or ent[0] is not layer:
        arr = np.asarray(layer.split()[3]).astype(np.float32)
        _ALPHA_CACHE[key] = (layer, arr)
    else:
        arr = ent[1]
    out = layer.copy()
    out.putalpha(Image.fromarray((arr * alpha).astype(np.uint8)))
    return out

def paste_glow(im, sprite, cx, cy, alpha):
    if alpha <= 0.01: return
    s = sprite if alpha >= 0.999 else _scaled_alpha(sprite, alpha)
    im.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))

def chip_layer(text, font, fill_bg, outline, text_fill, pad_x=18, pad_y=10):
    bb = _scratch.textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0] + 2 * pad_x, bb[3] - bb[1] + 2 * pad_y
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([1, 1, w - 2, h - 2], 12, fill=fill_bg + (255,),
                         outline=outline + (255,), width=3)
    dr.text((pad_x - bb[0], pad_y - bb[1]), text, font=font, fill=text_fill + (255,))
    return im

def paste_alpha(im, layer, x, y, alpha):
    if alpha <= 0.01: return
    if alpha < 0.999:
        if layer.width * layer.height > 200000:
            layer = _scaled_alpha(layer, alpha)
        else:
            layer = layer.copy()
            layer.putalpha(layer.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(layer, (int(x), int(y)))

# ============================== BEAT 1 ==============================
# CRT in a dim room + brightness meter + ratio + Rec.709 badge.

def _room_bg():
    arr = np.zeros((H, W, 3), dtype=np.float32)
    top = np.array([30, 30, 40], dtype=np.float32)
    mid = np.array([16, 16, 21], dtype=np.float32)
    for y in range(600):
        u = y / 600
        arr[y, :, :] = top * (1 - u) + mid * u
    fl1 = np.array([26, 23, 19], dtype=np.float32)
    fl2 = np.array([13, 12, 11], dtype=np.float32)
    for y in range(600, H):
        u = (y - 600) / 120
        arr[y, :, :] = fl1 * (1 - u) + fl2 * u
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - 640) / 900.0) ** 2 + ((yy - 330) / 620.0) ** 2)
    arr *= np.clip(1.12 - 0.38 * r, 0.55, 1.0)[..., None]
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    dr = ImageDraw.Draw(im)
    dr.line([0, 600, W, 600], fill=(52, 48, 44, 255), width=2)
    return im

def _screen_img():
    w, h = 450, 246
    stops = [(0.0, (18, 22, 62)), (0.45, (96, 42, 96)),
             (0.72, (205, 92, 42)), (0.88, (255, 152, 62)), (1.0, (255, 178, 92))]
    arr = np.zeros((h, w, 3), dtype=np.float32)
    for y in range(h):
        u = y / (h - 1)
        for i in range(len(stops) - 1):
            if stops[i][0] <= u <= stops[i + 1][0]:
                v = (u - stops[i][0]) / (stops[i + 1][0] - stops[i][0])
                c0 = np.array(stops[i][1], dtype=np.float32)
                c1 = np.array(stops[i + 1][1], dtype=np.float32)
                arr[y, :, :] = c0 * (1 - v) + c1 * v
                break
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    sun = glow_dot(150, (255, 196, 110))
    im.alpha_composite(sun, (268 - 75, 92 - 75))
    dr = ImageDraw.Draw(im)
    dr.ellipse([296, 118, 356, 178], fill=(255, 216, 130, 255))
    for amp, base, col, ph in [(16, 196, (38, 22, 44), 0.0), (12, 214, (22, 13, 30), 1.7)]:
        pts = [(x, base + amp * math.sin(x / 74.0 + ph)) for x in range(0, w + 8, 8)]
        dr.polygon(pts + [(w, h), (0, h)], fill=col + (255,))
    bars = [(192, 192, 192), (192, 192, 0), (0, 192, 192), (0, 192, 0),
            (192, 0, 192), (192, 0, 0), (0, 0, 192)]
    bw = w / len(bars)
    for i, c in enumerate(bars):
        dr.rectangle([i * bw, h - 22, (i + 1) * bw, h],
                     fill=mix(c, (0, 0, 0), 0.18) + (255,))
    return im.convert("RGB")

ROOM = _room_bg()
SCREEN = _screen_img()
TV_GLOW = glow_dot(760, (255, 176, 96))
POOL = glow_dot(760, (255, 160, 80))

def _badge_layer():
    lay = Image.new("RGBA", (386, 118), (0, 0, 0, 0))
    dr = ImageDraw.Draw(lay)
    dr.rounded_rectangle([2, 2, 383, 115], 14, fill=(20, 24, 30, 255),
                         outline=CYAN + (255,), width=3)
    bx, by, bw, bh = 24, 18, 96, 82
    def M(x, y): return (bx + (x - 0.02) / 0.78 * bw, by + bh - y / 0.85 * bh)
    tri = [M(0.64, 0.33), M(0.30, 0.60), M(0.15, 0.06)]
    dr.polygon(tri, fill=(90, 200, 255, 60))
    dr.line(tri + [tri[0]], fill=(205, 228, 255, 255), width=2)
    for (x, y), c in zip([(0.64, 0.33), (0.30, 0.60), (0.15, 0.06)],
                         [(255, 80, 70), (90, 255, 120), (90, 140, 255)]):
        px, py = M(x, y)
        dr.ellipse([px - 5, py - 5, px + 5, py + 5], fill=c + (255,))
    dr.text((142, 26), "Rec.709 / sRGB", font=F(FB, 25), fill=CYAN + (255,))
    dr.text((142, 62), "Colour gamut", font=F(FR, 21), fill=MUT + (255,))
    return lay

BADGE = _badge_layer()

def b1(t):
    im = ROOM.copy()
    dr = ImageDraw.Draw(im)
    # ---- meter (right side) ----
    mx0, mx1, my = 806, 1172, 306
    def X(v): return mx0 + (math.log10(v) + 2) / 5.0 * (mx1 - mx0)
    text_a(im, (mx0, 252), "BRIGHTNESS", F(FB, 24), MUT)
    u_fill = ease((t - 6.0) / 7.0)
    cur = 10 ** (-1 + 3 * u_fill)
    dr.rounded_rectangle([mx0, my, mx1, my + 40], 8, outline=(120, 120, 128), width=3)
    dr.rectangle([X(100), my + 3, mx1 - 3, my + 37], fill=(26, 26, 32))
    if u_fill > 0:
        fx1 = max(X(cur), X(0.1) + 6)
        if fx1 - X(0.1) >= 16:
            dr.rounded_rectangle([X(0.1), my + 3, fx1, my + 37], 6, fill=AMBER)
        else:
            dr.rectangle([X(0.1), my + 3, fx1, my + 37], fill=AMBER)
        hx1 = max(X(cur) - 4, X(0.1) + 8)
        if hx1 > X(0.1) + 4:
            dr.rectangle([X(0.1) + 4, my + 6, hx1, my + 18], fill=(255, 205, 120))
    for v, lab, col in [(0.1, "0.1", MUT), (1, "1", MUT), (10, "10", MUT),
                        (100, "100", FG), (1000, "1 000", (110, 110, 118))]:
        dr.line([X(v), my + 40, X(v), my + 50], fill=GREY, width=2)
        bb = _scratch.textbbox((0, 0), lab, font=F(FR, 20))
        text_a(im, (X(v) - (bb[2] - bb[0]) / 2, my + 54), lab, F(FR, 20), col)
    text_a(im, (mx0 - 4, my + 92), "Black ≈ 0.1 cd/m²", F(FB, 23), FG)
    text_a(im, (mx0 - 4, my + 128), "Peak ≈ 100 cd/m²", F(FB, 23), FG)
    if 5.6 < t < 13.6:
        val = f"{cur:.1f}" if cur < 10 else f"{cur:.0f}"
        text_a(im, (mx1 - 118, 252), f"{val} cd/m²", F(FR, 23), AMBER,
               clamp((t - 5.6) / 0.8) * clamp((13.6 - t) / 0.8))
    # ---- ratio readout ----
    text_a(im, (mx0 - 4, 478), "100 ÷ 0.1  ≈  1,000 : 1", F(FB, 31), FG)
    text_a(im, (mx0 - 4, 524), "— the whole range", F(FR, 24), MUT)
    # ---- gamut badge ----
    paste_alpha(im, BADGE, 790, 556, 1.0)
    # ---- TV ----
    u_on = ease((t - 1.2) / 2.2)
    if u_on > 0:
        flick = 0.95 + 0.05 * math.sin(t * 2.3) * math.sin(t * 0.71)
        paste_glow(im, TV_GLOW, 415, 392, 0.50 * u_on * flick)
        paste_glow(im, POOL, 415, 622, 0.16 * u_on)
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([148, 228, 682, 592], 26, fill=(41, 41, 48),
                         outline=(74, 74, 84), width=3)
    dr.rounded_rectangle([152, 232, 678, 264], 22, fill=(52, 52, 60))
    dr.rounded_rectangle([172, 250, 658, 534], 22, fill=(20, 20, 24))
    for i in range(5):
        dr.line([664, 300 + i * 26, 664, 318 + i * 26], fill=(24, 24, 28), width=4)
    dr.rounded_rectangle([330, 592, 500, 606], 5, fill=(34, 34, 40))
    dr.rectangle([268, 606, 562, 614], fill=(28, 28, 34))
    if u_on > 0:
        sh = max(2, int(246 * (0.03 + 0.97 * ease_out(u_on))))
        scr = ImageEnhance.Brightness(SCREEN).enhance(0.30 + 0.70 * u_on)
        if sh < 246:
            scr = scr.resize((450, sh))
        im.paste(scr, (190, 269 + (246 - sh) // 2))
        dr = ImageDraw.Draw(im)
        dr.ellipse([636, 556, 648, 568], fill=(90, 255, 130))
    return im

# ============================== BEAT 2 ==============================
# Gamma: light beam along the curve, strip re-spaced, BT.1886 chip.

def _gamma_strip(width, nsteps, warp):
    """Step strip image + boundary fractions. warp=0: even (light)
    spacing; warp=1: signal spacing after gamma encode (shadows
    stretched, highlights compressed)."""
    im = Image.new("RGBA", (width, 36), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    bounds = [0.0]
    for i in range(1, nsteps + 1):
        even = i / nsteps
        warped = (i / nsteps) ** (1 / 2.2)
        bounds.append(even * (1 - warp) + warped * warp)
    for i in range(nsteps):
        v = (i + 0.5) / nsteps
        g = int(round(255 * (v ** (1 / 2.2) * (1 - warp) + v * warp)))
        dr.rectangle([bounds[i] * width, 0, bounds[i + 1] * width, 36],
                     fill=(g, g, g, 255))
    return im, bounds

B2_CHIP = chip_layer("BT.1886 — the display reference", F(FB, 26),
                     (26, 26, 34), ACC, FG)
B2_BEAM = glow_dot(110, (160, 225, 255))

def b2(t):
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 130, 232, 1150, 512
    def PX(v): return x0 + v * (x1 - x0)
    def PY(v): return y1 - v * (y1 - y0)
    def G(v): return v ** (1 / 2.2)
    for i in range(1, 5):
        gx = x0 + (x1 - x0) * i / 5; gy = y0 + (y1 - y0) * i / 5
        dr.line([gx, y0, gx, y1], fill=(43, 43, 50), width=1)
        dr.line([x0, gy, x1, gy], fill=(43, 43, 50), width=1)
    dr.rectangle([x0, y0, x1, y1], outline=(108, 108, 116), width=3)
    pts = [(PX(v), PY(G(v))) for v in np.linspace(0, 1, 220)]
    dr.line(pts, fill=(30, 80, 110), width=13)
    dr.line(pts, fill=CYAN, width=5)
    text_a(im, (x0 + 16, y0 + 14), "Gamma", F(FB, 26), CYAN)
    u_b = clamp((t - 4.2) / 11.5)
    beam_v = ease(u_b) * 0.999
    warp = ease(u_b)
    if u_b > 0:
        seg = [(PX(v), PY(G(v))) for v in np.linspace(0, beam_v, 120)]
        if len(seg) > 1:
            dr.line(seg, fill=(215, 245, 255), width=7)
    in_im, _ = _gamma_strip(x1 - x0, 16, 0.0)
    out_im, bounds = _gamma_strip(x1 - x0, 16, warp)
    text_a(im, (44, 552), "Light", F(FR, 22), MUT)
    text_a(im, (36, 618), "Signal", F(FR, 22), MUT)
    im.alpha_composite(in_im, (x0, 546))
    im.alpha_composite(out_im, (x0, 612))
    dr = ImageDraw.Draw(im)
    dr.rectangle([x0, 546, x1, 582], outline=(108, 108, 116), width=2)
    dr.rectangle([x0, 612, x1, 648], outline=(108, 108, 116), width=2)
    for b in bounds[1:-1]:
        bx = x0 + b * (x1 - x0)
        dr.line([bx, 582, bx, 612], fill=(70, 70, 78), width=1)
    text_a(im, (x0, 662), "Shadows stretched — highlights compressed",
           F(FR, 22), MUT)
    if u_b > 0:
        bx, by = PX(beam_v), PY(G(beam_v))
        pulse = 0.75 + 0.25 * math.sin(t * 3.0) if u_b >= 1 else 0.85
        paste_glow(im, B2_BEAM, bx, by, pulse)
        dr = ImageDraw.Draw(im)
        dr.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=(255, 255, 255))
        dr.ellipse([bx - 5, by - 5, bx + 5, by + 5], fill=GOLD)
    paste_alpha(im, B2_CHIP, W - 60 - B2_CHIP.width, 158, 1.0)
    return im

# ============================== BEAT 3 ==============================
# sRGB: tiles flood into a browser window; untagged tile gets tagged.

TW, TH = 204, 104

def _vgrad(w, h, top, bot):
    arr = np.zeros((h, w, 3), dtype=np.float32)
    t = np.array(top, dtype=np.float32); b = np.array(bot, dtype=np.float32)
    for y in range(h):
        arr[y, :, :] = t * (1 - y / (h - 1)) + b * (y / (h - 1))
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

def _tiles():
    tiles = []
    # 0 sunset
    im = _vgrad(TW, TH, (26, 28, 84), (255, 138, 58))
    dr = ImageDraw.Draw(im); dr.ellipse([128, 34, 168, 74], fill=(255, 214, 130, 255))
    dr.polygon([(0, 84), (60, 62), (120, 84), (204, 66), (204, 104), (0, 104)], fill=(30, 18, 40, 255))
    tiles.append(im)
    # 1 mountains
    im = _vgrad(TW, TH, (64, 116, 198), (206, 232, 255))
    dr = ImageDraw.Draw(im)
    dr.polygon([(0, 104), (52, 30), (104, 104)], fill=(52, 66, 96, 255))
    dr.polygon([(64, 104), (128, 16), (192, 104)], fill=(70, 84, 116, 255))
    dr.polygon([(120, 34), (128, 16), (138, 34), (132, 30), (126, 38)], fill=(255, 255, 255, 255))
    tiles.append(im)
    # 2 ocean
    im = _vgrad(TW, TH, (18, 58, 138), (64, 182, 222))
    dr = ImageDraw.Draw(im)
    for r in range(4):
        for cx in range(0, TW, 52):
            dr.arc([cx + (r % 2) * 26, 56 + r * 13, cx + 44 + (r % 2) * 26, 76 + r * 13],
                   180, 340, fill=(225, 245, 255, 255), width=3)
    tiles.append(im)
    # 3 forest
    im = _vgrad(TW, TH, (26, 74, 38), (124, 204, 124))
    dr = ImageDraw.Draw(im)
    for x, s in [(18, 52), (58, 68), (104, 58), (146, 72), (182, 50)]:
        dr.polygon([(x, 104), (x + s // 2, 104 - s), (x + s, 104)], fill=(16, 52, 24, 255))
    tiles.append(im)
    # 4 city
    im = _vgrad(TW, TH, (34, 34, 66), (64, 58, 96))
    dr = ImageDraw.Draw(im)
    rng = np.random.default_rng(7)
    for bx, bw, bh in [(6, 34, 62), (46, 28, 82), (80, 40, 54), (126, 30, 76), (162, 38, 60)]:
        dr.rectangle([bx, 104 - bh, bx + bw, 104], fill=(22, 22, 34, 255))
        for _ in range(9):
            wx = bx + 4 + int(rng.integers(0, max(2, bw - 10)))
            wy = 104 - bh + 5 + int(rng.integers(0, max(2, bh - 12)))
            dr.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 206, 110, 255))
    tiles.append(im)
    # 5 flower field
    im = _vgrad(TW, TH, (140, 190, 235), (70, 160, 70))
    dr = ImageDraw.Draw(im)
    dr.rectangle([0, 62, TW, TH], fill=(56, 138, 56, 255))
    rng = np.random.default_rng(11)
    for _ in range(46):
        x = int(rng.integers(4, TW - 4)); y = int(rng.integers(64, TH - 4))
        c = [(255, 90, 120), (255, 220, 80), (255, 255, 255), (200, 120, 255)][int(rng.integers(0, 4))]
        dr.ellipse([x - 3, y - 3, x + 3, y + 3], fill=c + (255,))
    tiles.append(im)
    # 6 portrait (abstract)
    im = _vgrad(TW, TH, (206, 124, 92), (116, 58, 92))
    dr = ImageDraw.Draw(im)
    dr.ellipse([76, 16, 128, 68], fill=(238, 192, 158, 255))
    dr.pieslice([52, 52, 152, 130], 180, 360, fill=(52, 52, 92, 255))
    tiles.append(im)
    # 7 the UNTAGGED tile (grey, unknown) + its colour version
    im = _vgrad(TW, TH, (96, 96, 102), (58, 58, 64))
    dr = ImageDraw.Draw(im)
    dr.text((88, 34), "?", font=F(FB, 44), fill=(168, 168, 174, 255))
    tiles.append(im)
    colour = _vgrad(TW, TH, (240, 170, 60), (180, 60, 120))
    dr = ImageDraw.Draw(colour)
    dr.ellipse([22, 18, 74, 70], fill=(255, 240, 200, 255))
    dr.polygon([(0, 104), (70, 58), (140, 104)], fill=(90, 40, 90, 255))
    dr.polygon([(90, 104), (160, 48), (204, 80), (204, 104)], fill=(60, 30, 80, 255))
    # 8 night sky
    im = _vgrad(TW, TH, (8, 10, 40), (32, 42, 92))
    dr = ImageDraw.Draw(im)
    rng = np.random.default_rng(3)
    for _ in range(34):
        x = int(rng.integers(2, TW - 2)); y = int(rng.integers(2, TH - 2))
        dr.ellipse([x, y, x + 2, y + 2], fill=(235, 240, 255, 255))
    dr.ellipse([150, 14, 190, 54], fill=(238, 240, 220, 255))
    dr.ellipse([138, 10, 178, 50], fill=(10, 12, 42, 255))
    tiles.append(im)
    # 9 desert
    im = _vgrad(TW, TH, (242, 204, 132), (216, 148, 78))
    dr = ImageDraw.Draw(im)
    pts = [(x, 74 + 12 * math.sin(x / 52.0)) for x in range(0, TW + 8, 8)]
    dr.polygon(pts + [(TW, TH), (0, TH)], fill=(188, 118, 58, 255))
    dr.ellipse([24, 12, 58, 46], fill=(255, 226, 150, 255))
    tiles.append(im)
    # 10 food (warm plate)
    im = _vgrad(TW, TH, (148, 78, 30), (232, 172, 92))
    dr = ImageDraw.Draw(im)
    dr.ellipse([52, 18, 152, 88], fill=(245, 242, 235, 255))
    dr.ellipse([66, 28, 138, 80], fill=(214, 120, 52, 255))
    dr.ellipse([88, 40, 116, 64], fill=(140, 190, 80, 255))
    tiles.append(im)
    # 11 RGB gradient
    arr = np.zeros((TH, TW, 3), dtype=np.float32)
    for x in range(TW):
        u = x / (TW - 1)
        if u < 0.5:
            c = mix((255, 40, 40), (40, 220, 60), u * 2)
        else:
            c = mix((40, 220, 60), (50, 80, 255), (u - 0.5) * 2)
        arr[:, x, :] = c
    arr *= (0.75 + 0.25 * np.linspace(0, 1, TH))[:, None, None]
    tiles.append(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA"))
    return tiles, colour

TILES, UNTAGGED_COLOUR = _tiles()
UNTAGGED_IDX = 7
TILE_MASK = Image.new("L", (TW, TH), 0)
ImageDraw.Draw(TILE_MASK).rounded_rectangle([0, 0, TW - 1, TH - 1], 8, fill=255)

def _shell_layer():
    wx0, wy0, wx1, wy1 = 190, 190, 1090, 622
    shell = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shell)
    sd.rounded_rectangle([wx0, wy0, wx1, wy1], 16, fill=(23, 23, 29, 255),
                         outline=(96, 96, 106, 255), width=3)
    sd.rectangle([wx0 + 3, wy0 + 50, wx1 - 3, wy0 + 54], fill=(52, 52, 60, 255))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        sd.ellipse([wx0 + 24 + i * 30, wy0 + 17, wx0 + 40 + i * 30, wy0 + 33],
                   fill=c + (255,))
    sd.rounded_rectangle([wx0 + 130, wy0 + 12, wx0 + 690, wy0 + 40], 13,
                         fill=(16, 16, 22, 255))
    sd.text((wx0 + 148, wy0 + 17), "example.com/gallery", font=F(FR, 19),
            fill=MUT + (255,))
    for r in range(3):
        for c in range(4):
            sx = 214 + c * (TW + 12); sy = 262 + r * (TH + 12)
            sd.rounded_rectangle([sx, sy, sx + TW, sy + TH], 8, fill=(17, 17, 21, 255))
    return shell

B3_SHELL = _shell_layer()
B3_CHIP1 = chip_layer("1996 — HP + Microsoft", F(FB, 24), (26, 26, 34), AMBER, FG)
B3_CHIP2 = chip_layer("IEC standard", F(FB, 24), (26, 26, 34), CYAN, FG)
B3_TAG = chip_layer("sRGB (assumed)", F(FB, 22), ACC, ACC, (12, 12, 16))

def _dashed_round_rect(dr, box, r, color, width=3, dash=13, gap=9, phase=0.0):
    x0, y0, x1, y1 = box
    segs = []
    segs.append(("l", (x0 + r, y0), (x1 - r, y0)))
    segs.append(("a", [x1 - 2 * r, y0, x1, y0 + 2 * r], -90, 0))
    segs.append(("l", (x1, y0 + r), (x1, y1 - r)))
    segs.append(("a", [x1 - 2 * r, y1 - 2 * r, x1, y1], 0, 90))
    segs.append(("l", (x1 - r, y1), (x0 + r, y1)))
    segs.append(("a", [x0, y1 - 2 * r, x0 + r * 2, y1], 90, 180))
    segs.append(("l", (x0, y1 - r), (x0, y0 + r)))
    segs.append(("a", [x0, y0, x0 + 2 * r, y0 + 2 * r], 180, 270))
    acc = phase % (dash + gap)
    for s in segs:
        if s[0] == "l":
            (ax, ay), (bx, by) = s[1], s[2]
            ln = math.hypot(bx - ax, by - ay)
            pos = -acc
            while pos < ln:
                a = max(pos, 0.0); b = min(pos + dash, ln)
                if b > 0:
                    ux, uy = (bx - ax) / ln, (by - ay) / ln
                    dr.line([ax + ux * a, ay + uy * a, ax + ux * b, ay + uy * b],
                            fill=color, width=width)
                pos += dash + gap
            acc = (acc + ln) % (dash + gap)
        else:
            _, bb, a0, a1 = s
            ln = (a1 - a0) * math.pi / 180 * r
            pos = -acc
            while pos < ln:
                a = max(pos, 0.0); b = min(pos + dash, ln)
                if b > 0:
                    aa0 = a0 + a / r * 180 / math.pi
                    aa1 = a0 + b / r * 180 / math.pi
                    dr.arc(bb, aa0, aa1, fill=color, width=width)
                pos += dash + gap
            acc = (acc + ln) % (dash + gap)

def b3(t):
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    paste_alpha(im, B3_SHELL, 0, 0, 1.0)
    # tiles fly in
    order = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
    for k, idx in enumerate(order):
        r, c = divmod(idx, 4)
        sx = 214 + c * (TW + 12); sy = 262 + r * (TH + 12)
        s = 2.2 + k * 0.55
        u = ease_out((t - s) / 1.1)
        if u <= 0: continue
        tile = TILES[idx]
        if idx == UNTAGGED_IDX:
            cu = clamp((t - 27.0) / 2.0)
            if cu > 0:
                tile = Image.blend(TILES[idx], UNTAGGED_COLOUR, ease(cu))
        dy = int((1 - u) * 90)
        lay = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
        lay.paste(tile.resize((TW, TH)), (0, 0), TILE_MASK)
        paste_alpha(im, lay, sx, sy + dy, u)
    dr = ImageDraw.Draw(im)
    # untagged pulse + tag
    r, c = divmod(UNTAGGED_IDX, 4)
    tx, ty = 214 + c * (TW + 12), 262 + r * (TH + 12)
    if 19.0 < t < 26.6:
        a = 0.45 + 0.4 * math.sin((t - 19.0) * 3.2)
        _dashed_round_rect(dr, [tx - 5, ty - 5, tx + TW + 5, ty + TH + 5], 10,
                           GOLD + (int(255 * a),), 3, phase=t * 26)
    elif t >= 26.6:
        dr.rounded_rectangle([tx - 5, ty - 5, tx + TW + 5, ty + TH + 5], 10,
                             outline=GOLD + (150,), width=3)
    # the tag rides in WITH its tile (same fly-in timing as tile idx 7:
    # s = 2.2 + 7*0.55 = 6.05, 1.1 s) at rest scale/position — no late snap
    u_tag = ease_out((t - 6.05) / 1.1)
    if u_tag > 0:
        gx = tx + TW - B3_TAG.width + 12
        gy = ty - 16 + int((1 - u_tag) * 90)
        paste_alpha(im, B3_TAG, gx, gy, u_tag)
    # timeline chips
    paste_alpha(im, B3_CHIP1, 110, 646, 1.0)
    paste_alpha(im, B3_CHIP2, 110 + B3_CHIP1.width + 16, 646, 1.0)
    return im

def _plot_grid(dr, x0, y0, x1, y1):
    for i in range(1, 5):
        gx = x0 + (x1 - x0) * i / 5; gy = y0 + (y1 - y0) * i / 5
        dr.line([gx, y0, gx, y1], fill=(43, 43, 50), width=1)
        dr.line([x0, gy, x1, gy], fill=(43, 43, 50), width=1)
    dr.rectangle([x0, y0, x1, y1], outline=(108, 108, 116), width=3)

def _dashed(dr, pts, col, width=3, dash=14, gap=10):
    acc = 0.0
    for i in range(len(pts) - 1):
        ax, ay = pts[i]; bx, by = pts[i + 1]
        ln = math.hypot(bx - ax, by - ay)
        pos = 0.0
        while pos < ln:
            ph = acc % (dash + gap)
            take = min(ln - pos, (dash - ph) if ph < dash else 0.0)
            if take > 0:
                ux, uy = (bx - ax) / ln, (by - ay) / ln
                dr.line([ax + ux * pos, ay + uy * pos,
                         ax + ux * (pos + take), ay + uy * (pos + take)],
                        fill=col, width=width)
            step = take if take > 0 else min(ln - pos, dash + gap - ph)
            pos += step; acc += step

# ============================== BEAT 4 (rewritten Nov 30, 2026) =====
# The sRGB transfer function, explained properly: the full piecewise
# curve with BOTH formulas on screen (decode + encode), the threshold
# point marked, a near-black magnifier where the straight toe is visibly
# straight against pure gamma 2.4's near-vertical rise, and the
# darkest-20 code steps. Everything is present from frame 1 (standard
# #12); what moves is the glow head travelling the curve early on, and
# the emphasis border that follows the narration (decode panel ->
# encode panel -> magnifier -> code steps).

def srgb_dec(v):
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4

def srgb_enc(l):
    return 12.92 * l if l <= 0.0031308 else 1.055 * l ** (1 / 2.4) - 0.055

B4_BASE = None
B4_D = None

def _b4_base():
    """Static layer: plot, curves, magnifier, code steps, formula texts.
    Emphasis borders are drawn per frame over this."""
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 90, 185, 690, 505
    def PX(v): return x0 + v * (x1 - x0)
    def PY(v): return y1 - srgb_dec(v) * (y1 - y0)
    _plot_grid(dr, x0, y0, x1, y1)
    text_a(im, (x0 - 2, y0 - 34), "Light out", F(FB, 24), FG)
    text_a(im, (596, 474), "Signal →", F(FR, 20), MUT)
    # pure gamma 2.4 ghost (dashed)
    gpts = [(PX(v), y1 - v ** 2.4 * (y1 - y0)) for v in np.linspace(0, 1, 200)]
    _dashed(dr, gpts, (158, 158, 168), 3)
    # sRGB curve
    pts = [(PX(v), PY(v)) for v in np.linspace(0, 1, 260)]
    dr.line(pts, fill=(122, 56, 8), width=14)
    dr.line(pts, fill=ACC, width=7)
    # toe segment overdraw + join point marker
    toe = [(PX(v), PY(v)) for v in np.linspace(0, 0.04045, 8)]
    dr.line(toe, fill=RED, width=9)
    jx, jy = PX(0.04045), PY(0.04045)
    dr.ellipse([jx - 7, jy - 7, jx + 7, jy + 7], fill=GOLD, outline=FG, width=2)
    dr.line([jx + 8, jy - 4, 196, 428], fill=GOLD, width=2)
    text_a(im, (150, 392), "join point", F(FB, 21), GOLD)
    text_a(im, (150, 418), "V = 0.04045", F(FR, 21), FG)
    text_a(im, (430, 232), "sRGB curve", F(FB, 28), ACC_TXT)
    dr.line([540, 266, 594, 290], fill=ACC, width=2)
    text_a(im, (300, 478), "Pure γ 2.4 (dashed)", F(FR, 20), MUT)
    # ---- magnifier inset: the ENCODE direction near black, where a
    # pure power curve's slope runs to infinity (near-vertical rise)
    # and the sRGB toe is a straight line with slope 12.92 ----
    ix0, iy0, ix1, iy1 = 730, 185, 1200, 400
    dr.rounded_rectangle([ix0, iy0, ix1, iy1], 14, fill=(22, 22, 28),
                         outline=(108, 108, 116), width=2)
    text_a(im, (ix0 + 22, iy0 + 14), "Near black, magnified", F(FB, 24), FG)
    text_a(im, (ix0 + 22, iy0 + 46), "encoding: linear light → sRGB value",
           F(FR, 19), MUT)
    gx0, gy0, gx1, gy1 = 762, 252, 1168, 348
    lmax2, vmax2 = 0.01, 0.13
    def IX(l): return gx0 + l / lmax2 * (gx1 - gx0)
    def IY(v): return gy1 - v / vmax2 * (gy1 - gy0)
    g2 = [(IX(l), IY(l ** (1 / 2.4))) for l in np.linspace(0.00008, lmax2, 140)]
    g2 = [p for p in g2 if p[1] >= gy0 + 2]  # keep the dashes inside the plot
    _dashed(dr, g2, (128, 128, 138), 3)
    s2 = [(IX(l), IY(srgb_enc(l))) for l in np.linspace(0, lmax2, 140)]
    dr.line(s2, fill=ACC, width=5)
    t2 = [(IX(l), IY(srgb_enc(l))) for l in np.linspace(0, 0.0031308, 16)]
    dr.line(t2, fill=RED, width=8)
    tx = IX(0.0031308)
    _dashed(dr, [(tx, IY(0.04045)), (tx, gy1)], GOLD, 2, dash=7, gap=6)
    dr.ellipse([tx - 6, IY(0.04045) - 6, tx + 6, IY(0.04045) + 6],
               fill=GOLD, outline=FG, width=2)
    _tw = _scratch.textlength("0.0031308", font=F(FB, 19))
    text_a(im, (tx - _tw / 2, gy1 + 5), "0.0031308", F(FB, 19), GOLD)
    text_a(im, (880, 258), "linear toe", F(FB, 20), (255, 150, 140))
    dr.line([872, 284, 838, 322], fill=(255, 150, 140), width=2)
    text_a(im, (985, 300), "pure γ rears up", F(FR, 20), MUT)
    text_a(im, (ix0 + 22, iy1 - 26),
           "the toe is straight — the power curve is not", F(FR, 19), MUT)
    # ---- darkest-20 code steps ----
    sx0, sy0, sx1, sy1 = 730, 415, 1200, 505
    dr.rounded_rectangle([sx0, sy0, sx1, sy1], 14, fill=(22, 22, 28),
                         outline=(108, 108, 116), width=2)
    text_a(im, (sx0 + 22, sy0 + 10), "The darkest 20 codes (8 bits)",
           F(FB, 21), FG)
    text_a(im, (sx0 + 22, sy0 + 46), "sRGB", F(FB, 19), FG)
    text_a(im, (sx0 + 22, sy0 + 70), "γ 2.4", F(FR, 19), MUT)
    l19 = srgb_dec(19 / 255)
    bx, bw, bgap = 852, 15, 2.7
    for i in range(20):
        xx = bx + i * (bw + bgap)
        hs = max(1.5, srgb_dec(i / 255) / l19 * 17)
        dr.rectangle([xx, sy0 + 64 - hs, xx + bw, sy0 + 64], fill=(110, 110, 122))
        dr.rectangle([xx, sy0 + 64 - hs, xx + bw, sy0 + 64 - hs + 2.5], fill=GOLD)
        hg = (i / 255) ** 2.4 / l19 * 17
        if hg > 0.8:
            dr.rectangle([xx, sy0 + 88 - hg, xx + bw, sy0 + 88], fill=(84, 84, 94))
        else:
            dr.rectangle([xx, sy0 + 86.5, xx + bw, sy0 + 88], fill=(70, 70, 78))
    # ---- formula panels ----
    for (fx0, title, l1, l2) in (
            (90, "DECODE — sRGB → linear",
             "V ≤ 0.04045 :   L = V / 12.92",
             "V > 0.04045 :   L = ((V + 0.055) / 1.055)^2.4"),
            (660, "ENCODE — linear → sRGB",
             "L ≤ 0.0031308 :   V = 12.92 · L",
             "L > 0.0031308 :   V = 1.055 · L^(1/2.4) − 0.055")):
        dr.rounded_rectangle([fx0, 530, fx0 + 530, 652], 14,
                             fill=(22, 22, 28), outline=(108, 108, 116), width=2)
        text_a(im, (fx0 + 22, 544), title, F(FB, 24), FG)
        text_a(im, (fx0 + 22, 584), l1, F(FR, 22), FG)
        text_a(im, (fx0 + 22, 618), l2, F(FR, 22), FG)
    return im

def b4(t):
    global B4_BASE, B4_D
    if B4_BASE is None:
        B4_BASE = _b4_base()
        B4_D = seg_dur(4)
    im = B4_BASE.copy()
    dr = ImageDraw.Draw(im)
    u = t / B4_D
    # emphasis borders follow the narration
    def emph(box):
        dr.rounded_rectangle(box, 14, outline=GOLD, width=4)
    if 0.10 <= u < 0.35:
        emph([90, 530, 620, 652])            # decode panel
    elif 0.35 <= u < 0.47:
        emph([660, 530, 1190, 652])          # encode panel
    elif 0.55 <= u < 0.86:
        emph([730, 185, 1200, 400])          # magnifier
    elif u >= 0.88:
        emph([730, 415, 1200, 505])          # code steps
    # glow head travels the curve during the opening sentences
    p = ease((t - 0.4) / (0.13 * B4_D))
    if 0 < p < 1:
        x0, y0, x1, y1 = 90, 185, 690, 505
        hx = x0 + p * (x1 - x0)
        hy = y1 - srgb_dec(p) * (y1 - y0)
        paste_glow(im, glow_dot(70, (255, 170, 80)), hx, hy, 0.8)
        dr = ImageDraw.Draw(im)
        dr.ellipse([hx - 6, hy - 6, hx + 6, hy + 6], fill=(255, 240, 210))
    return im

# Beats 5-6 (sRGB texture sampling / sRGB framebuffer blending) MOVED
# to episodes/ep18-srgb-hardware on Dec 1, 2026 — see manifest.md.

if __name__ == "__main__":
    render(1, b1)
    render(2, b2)
    render(3, b3)
    render(4, b4)
    print("ALL CLIPS DONE")
