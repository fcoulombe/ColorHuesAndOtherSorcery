"""Animated programmatic clips for Episode 10 — What is a YCbCr texture?
(1280x720).

Created Dec 3, 2026. Four beats, one animated diagram each, rendered
at FULL segment length (no looping in the build), 30 fps, timed from
the ASR sentence anchors in timings.json:

  Beat 1 — a decoder/camera frame splits into planes (full-resolution
  luma, smaller chroma planes, separate memory), the planes converge
  into a sampler that reconstructs chroma and runs the matrix, and a
  single RGB texture reaches the shader.
  Beat 2 — the VkSamplerYcbcrConversion object as a panel that
  assembles row by row (format, ycbcrModel, ycbcrRange, components,
  chroma offsets, chromaFilter, forceExplicitReconstruction) beside a
  live decode preview whose matrix actually changes with the model
  highlight — the preview is encoded once (709, narrow) and decoded
  with the highlighted model, so 601/2020 decodes shift, as they
  would in hardware.
  Beat 3 — the conversion chained into BOTH the sampler creation and
  the image view creation (remove one link: invalid), then the
  sampler baked into a descriptor set layout as an immutable sampler
  (lock closes; a swap attempt bounces; a second mode is a second
  layout).
  Beat 4 — the sampled RGB hits a gap on the way into a linear
  pipeline ("no sRGB decode") bridged by a hand-written shader block;
  below, the Metal and Direct3D contrast cards (plane textures /
  per-plane views + hand-written conversion; video processor pass).

PIL + numpy + stdlib only (the Mac build must run this).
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
GREEN = (110, 220, 130)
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
TAIL_PAD = {1: 0.45, 2: 0.50, 3: 0.55}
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

# ASR word onsets for the Dec 5, 2026 standard-name audit (timings.json
# word_starts; cross-checked against the English SRT cues):
#  - beat 1 sentence 8, word 11: "s" of "s R G B" ("the way it does for
#    sRGB") at 54.67 s — beat 1 showed no sRGB text anywhere (gap, fixed
#    by the name chip in beat1()).
#  - beat 2 sentence 5, words 8 / 11 / 15: "six" 29.85, "seven" 32.87,
#    "twenty" 34.59 — the model highlight + preview state machine were
#    keyed to stale 31.5 / 36.5 literals, so 2020's emphasis landed
#    during "no matrix at all" (retimed below).
_TJ = json.load(open(os.path.join(HERE, "timings.json")))
SRGB_ON_B1 = _TJ["beats"][0]["sentences"][7]["word_starts"][11]
_MWS = _TJ["beats"][1]["sentences"][4]["word_starts"]
MODEL_ON = (601, _MWS[8]), (709, _MWS[11]), (2020, _MWS[15])

def _name_chip(desig, caption, outline):
    """Standard-name chip (owner rule, Dec 5, 2026): dark (26,26,34)
    rounded chip, bold white 30 px designation, muted 18 px caption,
    3 px outline."""
    fd_, fc_ = F(FB, 30), F(FR, 18)
    wd = _scratch.textlength(desig, font=fd_)
    wc = _scratch.textlength(caption, font=fc_) if caption else 0
    w = int(wd + (14 + wc if caption else 0)) + 32
    im = Image.new("RGBA", (w, 54), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([2, 2, w - 3, 51], 12, fill=(26, 26, 34, 255),
                         outline=outline + (255,), width=3)
    dr.text((16, 9), desig, font=fd_, fill=FG + (255,))
    if caption:
        dr.text((16 + wd + 14, 18), caption, font=fc_, fill=MUT + (255,))
    return im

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

def paste_alpha(im, layer, x, y, alpha):
    if alpha <= 0.01: return
    if alpha < 0.999:
        layer = layer.copy()
        layer.putalpha(layer.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(layer, (int(x), int(y)))

def block_layer(w, h, title, sub, outline, title_size=25, sub_size=19,
                fill=PANEL):
    """A labelled rounded-rect block as a reusable RGBA layer."""
    im = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([4, 4, w + 4, h + 4], 14, fill=fill + (255,),
                         outline=outline + (255,), width=3)
    if title:
        f = F(FB, title_size)
        tw = dr.textlength(title, font=f)
        dr.text((4 + (w - tw) / 2, 4 + 16), title, font=f, fill=FG + (255,))
    if sub:
        f = F(FR, sub_size)
        tw = dr.textlength(sub, font=f)
        dr.text((4 + (w - tw) / 2, 4 + h - sub_size - 18), sub, font=f,
                fill=MUT + (255,))
    return im

def canvas():
    return Image.new("RGBA", (W, H), BG + (255,))

# ------------------------------------------------------------------
# The synthetic test image and its YCbCr planes. A small "photo":
# sky gradient, sun disc, hills, water band — saturated shapes so the
# luma/chroma split and the matrix differences stay visible.
# ------------------------------------------------------------------
def _photo(pw=256, ph=170):
    yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float32)
    img = np.zeros((ph, pw, 3), dtype=np.float32)
    sky = np.clip(1 - yy / (ph * 0.62), 0, 1)
    img[..., 0] = 0.10 + 0.25 * sky          # sky: deep blue -> teal
    img[..., 1] = 0.25 + 0.45 * sky
    img[..., 2] = 0.75 + 0.25 * sky
    sun = (xx - pw * 0.68) ** 2 + (yy - ph * 0.30) ** 2 < (ph * 0.16) ** 2
    img[sun] = (1.0, 0.55, 0.10)            # orange sun
    hill = yy > ph * (0.58 + 0.10 * np.sin(xx / pw * 6.28))
    img[hill] = (0.12, 0.45, 0.18)          # green hills
    water = yy > ph * 0.86
    img[water] = (0.10, 0.35, 0.65)         # blue water band
    barn = (xx > pw * 0.12) & (xx < pw * 0.30) & (yy > ph * 0.52) & (yy < ph * 0.72)
    img[barn] = (0.75, 0.15, 0.15)          # red barn
    return np.clip(img, 0, 1)

PHOTO = _photo()
KRKB = {601: (0.299, 0.114), 709: (0.2126, 0.0722), 2020: (0.2627, 0.0593)}

def encode(model=709, rng="narrow", sub=True):
    """RGB -> (Y, Cb, Cr) code planes in [0,1]; chroma 2x2 subsampled."""
    kr, kb = KRKB[model]; kg = 1 - kr - kb
    r, g, b = PHOTO[..., 0], PHOTO[..., 1], PHOTO[..., 2]
    y = kr * r + kg * g + kb * b
    cb = 0.5 + (b - y) / (2 * (1 - kb))
    cr = 0.5 + (r - y) / (2 * (1 - kr))
    if rng == "narrow":
        y = 16 / 255 + y * (219 / 255)
        cb = 16 / 255 + cb * (224 / 255)
        cr = 16 / 255 + cr * (224 / 255)
    if sub:
        h, w = cb.shape
        cb = cb.reshape(h // 2, 2, w // 2, 2).mean(axis=(1, 3))
        cr = cr.reshape(h // 2, 2, w // 2, 2).mean(axis=(1, 3))
    return y, cb, cr

def decode(y, cb, cr, model=709, rng="narrow"):
    """(Y, Cb, Cr) code planes -> RGB image (float 0..1)."""
    kr, kb = KRKB[model]; kg = 1 - kr - kb
    if cb.shape != y.shape:
        cb = np.repeat(np.repeat(cb, 2, axis=0), 2, axis=1)
        cr = np.repeat(np.repeat(cr, 2, axis=0), 2, axis=1)
    if rng == "narrow":
        y = (y - 16 / 255) / (219 / 255)
        cb = (cb - 16 / 255) / (224 / 255)
        cr = (cr - 16 / 255) / (224 / 255)
    r = y + 2 * (1 - kr) * (cr - 0.5)
    b = y + 2 * (1 - kb) * (cb - 0.5)
    g = (y - kr * r - kb * b) / kg
    return np.clip(np.stack([r, g, b], axis=-1), 0, 1)

def _to_img(arr, w, h, smooth=True):
    im = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8))
    return im.resize((w, h), Image.BICUBIC if smooth else Image.NEAREST)

def photo_img(w, h):
    return _to_img(PHOTO, w, h).convert("RGBA")

def y_img(w, h):
    y, _, _ = encode(709, "full", sub=False)
    return _to_img(np.stack([y] * 3, axis=-1), w, h).convert("RGBA")

def cb_img(w, h, smooth=True):
    _, cb, _ = encode(709, "full")
    a = np.zeros(cb.shape + (3,), dtype=np.float32)
    a[..., 0] = cb * 0.45; a[..., 1] = cb * 0.65; a[..., 2] = 0.35 + cb * 0.65
    return _to_img(a, w, h, smooth).convert("RGBA")

def cr_img(w, h, smooth=True):
    _, _, cr = encode(709, "full")
    a = np.zeros(cr.shape + (3,), dtype=np.float32)
    a[..., 0] = 0.35 + cr * 0.65; a[..., 1] = cr * 0.45; a[..., 2] = cr * 0.40
    return _to_img(a, w, h, smooth).convert("RGBA")

def decoded_img(model, w, h):
    y, cb, cr = encode(709, "narrow")
    return _to_img(decode(y, cb, cr, model, "narrow"), w, h).convert("RGBA")

def framed(im, x, y, outline=EDGE, width=2):
    """An image with a thin outline, as a layer."""
    out = Image.new("RGBA", (im.width + 2 * width, im.height + 2 * width),
                    (0, 0, 0, 0))
    dr = ImageDraw.Draw(out)
    dr.rectangle([0, 0, out.width - 1, out.height - 1],
                 outline=outline + (255,), width=width)
    out.alpha_composite(im, (width, width))
    return out

def label(im, xy, text, size=19, fill=MUT, bold=False, alpha=1.0,
          anchor=None):
    text_a(im, xy, text, F(FB if bold else FR, size), fill, alpha, anchor)

def veil(im, box, color, alpha):
    """A translucent wash over a region (properly composited)."""
    if alpha <= 0.01: return
    ov = Image.new("RGBA", (W, H), color + (255,))
    ov.putalpha(Image.new("L", (W, H), 0))
    ImageDraw.Draw(ov).rectangle(box, fill=color + (int(255 * alpha),))
    im.alpha_composite(ov)

def arrow(im, x0, y0, x1, y1, color=MUT, width=3, alpha=1.0):
    if alpha <= 0.01: return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    dr.line([x0, y0, x1, y1], fill=color + (255,), width=width)
    ang = math.atan2(y1 - y0, x1 - x0)
    for da in (2.6, -2.6):
        dr.line([x1, y1, x1 + 13 * math.cos(ang + da),
                 y1 + 13 * math.sin(ang + da)], fill=color + (255,),
                width=width)
    if alpha < 0.999:
        ov.putalpha(ov.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(ov)


def ap(t, t0, t1):
    return ease(clamp((t - t0) / (t1 - t0)))

def lerp(a, b, u):
    return a + (b - a) * u

# ============================ BEAT 1 ==============================
# Not just a texture: frame -> planes -> sampler -> one RGB texture.
_SRC = block_layer(240, 230, "VIDEO DECODER", "or camera", CYAN,
                   title_size=22)
_SAMP = block_layer(230, 230, "SAMPLER", "conversion in hardware", CYAN)
_SHAD = block_layer(230, 230, "SHADER", "wants one texture", GOLD)
_PHOTO_BIG = photo_img(320, 213)
_Y_BIG = y_img(320, 213)
_CB_BIG = cb_img(160, 107, smooth=False)
_CR_BIG = cr_img(160, 107, smooth=False)
_CB_SM = cb_img(160, 107, smooth=True)
_CR_SM = cr_img(160, 107, smooth=True)

def _ghost_shader():
    im = Image.new("RGBA", (158, 72), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([4, 4, 154, 68], 10, fill=PANEL + (255,),
                         outline=EDGE + (255,), width=2)
    dr.text((16, 12), "shader", font=F(FB, 17), fill=MUT + (255,))
    for r in range(3):
        for c in range(3):
            x, y = 96 + c * 15, 14 + r * 15
            dr.rectangle([x, y, x + 9, y + 9], fill=MUT + (255,))
    dr.text((16, 40), "matrix by hand", font=F(FR, 13), fill=MUT + (255,))
    return im

_GHOST = _ghost_shader()

def beat1(t):
    a = anchors(1)
    im = canvas()
    dr = ImageDraw.Draw(im)
    # source block + the frame inside it (until it leaves at S3)
    paste_alpha(im, _SRC, 50, 240, 1.0)
    leave = ap(t, a[2], a[2] + 2.6)
    px = lerp(74, 400, leave); py = lerp(292, 130, leave)
    pw = int(lerp(192, 320, leave)); ph = int(lerp(128, 213, leave))
    photo = _PHOTO_BIG if (pw, ph) == (320, 213) else \
        photo_img(max(pw, 2), max(ph, 2))
    split = ap(t, a[3], a[3] + 3.0)
    if split < 1.0:
        paste_alpha(im, framed(photo, 0, 0), px - 2, py - 2, 1.0 - split)
    # planes (appear with the split)
    if split > 0.0:
        conv = ap(t, a[5] + 1.5, a[5] + 6.5)  # planes converge into sampler
        lab_a = split * (1.0 - ap(t, a[5] + 1.5, a[5] + 3.0))
        ya = split * (1.0 - conv)
        if ya > 0.01:
            yw = int(lerp(320, 190, conv)); yh = int(lerp(213, 127, conv))
            yimg = _Y_BIG if conv == 0 else \
                _Y_BIG.resize((yw, yh), Image.BICUBIC)
            paste_alpha(im, framed(yimg, 0, 0),
                        lerp(400, 575, conv), lerp(130, 240, conv), ya)
            label(im, (400, 356), "luma plane — full resolution", 19, MUT,
                  alpha=lab_a)
        for img0, img1, x0, ty, lab in (
                (_CB_BIG, _CB_SM, 400, 300, "Cb"),
                (_CR_BIG, _CR_SM, 580, 385, "Cr")):
            cx = lerp(x0, 610, conv); cy = lerp(425, ty, conv)
            cw = int(lerp(160, 110, conv)); ch = int(lerp(107, 74, conv))
            if split > 0.01 and conv < 0.99:
                dr.rounded_rectangle([cx - 8, cy - 8, cx + cw + 8, cy + ch + 8],
                                     8, outline=EDGE + (int(120 * lab_a),))
            p0 = img0 if conv == 0 else img0.resize((cw, ch), Image.NEAREST)
            paste_alpha(im, framed(p0, 0, 0), cx, cy, ya)
            if conv > 0.45:
                p1 = img1.resize((cw, ch), Image.BICUBIC)
                paste_alpha(im, framed(p1, 0, 0), cx, cy,
                            ease(clamp((conv - 0.45) / 0.55)) * ya)
            label(im, (x0 + 4, 546), lab, 19, FG, bold=True, alpha=lab_a)
        label(im, (400, 572), "chroma planes — smaller, separate memory",
              19, MUT, alpha=lab_a)
    # shader block (S5) and sampler block (S6)
    paste_alpha(im, _SHAD, 990, 240, ap(t, a[4], a[4] + 1.2))
    samp_a = ap(t, a[5], a[5] + 1.2)
    paste_alpha(im, _SAMP, 745, 240, samp_a)
    # matrix flash inside the sampler while the planes converge
    if a[5] + 5.0 < t < a[5] + 9.5:
        for r in range(3):
            for c in range(3):
                on = 0.35 + 0.65 * abs(math.sin(t * 3.2 - (r * 3 + c) * 0.7))
                x, y = 833 + c * 22, 322 + r * 22
                dr.rectangle([x, y, x + 15, y + 15],
                             fill=mix(PANEL, GOLD, on) + (255,))
    # the finished RGB texture slides out to the shader (end of S6)
    out = ap(t, a[5] + 8.0, a[6] - 0.3)
    if out > 0.0:
        tx = lerp(860, 1005, out)
        paste_alpha(im, framed(photo_img(200, 133), 0, 0), tx, 292, out)
    if t > a[6] - 0.3:
        # sampling dot scanning the delivered texture
        sx = 1005 + (t * 43) % 196
        sy = 358 + 42 * math.sin(t * 2.3)
        dr.ellipse([sx - 6, sy - 6, sx + 6, sy + 6], fill=GOLD + (255,))
    # the by-hand alternative (S7), dismissed at S8
    g = ap(t, a[6], a[6] + 1.5) * (1.0 - 0.78 * ap(t, a[7], a[7] + 1.5))
    if g > 0.01:
        for gx in (300, 490, 680):
            paste_alpha(im, _GHOST, gx, 566, 0.55 * g)
        label(im, (565, 652), "…or the same work by hand, in every shader",
              19, MUT, alpha=g, anchor="mm")
    if t > a[7]:
        pu = 0.5 + 0.5 * math.sin(t * 2.6)
        dr.rounded_rectangle([749, 244, 971, 466], 14,
                             outline=GOLD + (int(90 + 90 * pu),), width=3)
    # sRGB name chip (Dec 5, 2026 audit): "the way it does for sRGB" —
    # the name rises under the sampler as it is spoken (ASR onset).
    su = ap(t, SRGB_ON_B1, SRGB_ON_B1 + 0.35)
    if su > 0:
        paste_alpha(im, _name_chip("sRGB", "done in hardware", GOLD),
                    745, 486 + int(10 * (1.0 - su)), su)
    # final pulse along the hardware path (S9)
    if t > a[8]:
        u = ((t - a[8]) % 2.2) / 2.2
        if u < 0.45:
            dx = lerp(292, 743, u / 0.45)
        elif u < 0.8:
            dx = lerp(743, 1003, (u - 0.45) / 0.35)
        else:
            dx = 1003
        a_dot = 1.0 if u < 0.85 else (1.0 - u) / 0.15
        dr.ellipse([dx - 5, 350, dx + 5, 360], fill=CYAN + (int(255 * a_dot),))
    return im


# ============================ BEAT 2 ==============================
# The conversion object: a panel that assembles row by row, beside a
# live decode preview (encoded once with 709/narrow; decoded with the
# highlighted model, so the wrong-matrix decodes visibly shift).
_DEC = {m: decoded_img(m, 300, 200) for m in (601, 709, 2020)}
_MINI_Y = y_img(150, 100)
_MINI_CB = cb_img(75, 50)
_MINI_CR = cr_img(75, 50)

def _cb_patch(blocks):
    """The Cb plane as a 46px patch: heavily blocked (nearest) or smooth."""
    _, cb, _ = encode(709, "full")
    a = np.zeros(cb.shape + (3,), dtype=np.float32)
    a[..., 0] = cb * 0.45; a[..., 1] = cb * 0.65; a[..., 2] = 0.35 + cb * 0.65
    im = Image.fromarray((a * 255).astype(np.uint8))
    if blocks:
        im = im.resize((10, 10), Image.BICUBIC).resize((46, 46),
                                                       Image.NEAREST)
    else:
        im = im.resize((46, 46), Image.BICUBIC)
    return im.convert("RGBA")

_CB_BLOCKY = _cb_patch(True)
_CB_SMOOTH = _cb_patch(False)

def _chip(text, outline, fill=FG, size=19, bold=True, bg=PANEL):
    f = F(FB if bold else FR, size)
    tw = _scratch.textlength(text, font=f)
    im = Image.new("RGBA", (int(tw) + 30, size + 20), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([2, 2, im.width - 3, im.height - 3], 9,
                         fill=bg + (255,), outline=outline + (255,), width=2)
    dr.text((15, 8), text, font=f, fill=fill + (255,))
    return im

def _row_label(im, y, text, alpha, two=False):
    if two:
        a, b = text
        label(im, (70, y + 2), a, 18, FG, bold=True, alpha=alpha)
        label(im, (70, y + 24), b, 18, FG, bold=True, alpha=alpha)
    else:
        label(im, (70, y + 12), text, 20, FG, bold=True, alpha=alpha)

def beat2(t):
    a = anchors(2)
    im = canvas()
    dr = ImageDraw.Draw(im)
    # panel + header
    pa = ap(t, 0.0, 1.2)
    panel = Image.new("RGBA", (772, 594), (0, 0, 0, 0))
    pd = ImageDraw.Draw(panel)
    pd.rounded_rectangle([3, 3, 769, 591], 16, fill=PANEL + (255,),
                         outline=(GOLD if t > a[9] else EDGE) + (255,),
                         width=3)
    paste_alpha(im, panel, 43, 83, pa)
    label(im, (70, 104), "VkSamplerYcbcrConversion", 29, FG, bold=True,
          alpha=pa)
    label(im, (70, 142), "one object — every decoding mode", 19, GOLD,
          alpha=ap(t, a[9], a[9] + 0.8))
    rows_y = [176, 246, 316, 386, 456, 526, 596]
    starts = [a[2], a[4], a[5], a[6], a[7], a[7] + 5.83, a[8]]
    # R1 format
    ra = ap(t, starts[0], starts[0] + 0.7)
    if ra > 0:
        y = rows_y[0]
        _row_label(im, y, "format", ra)
        label(im, (258, y + 2), "VK_FORMAT_G8_B8R8_2PLANE_420_UNORM", 19,
              FG, alpha=ra)
        for i in range(2):
            dr.rounded_rectangle([716, y + 2 + i * 13, 762, y + 12 + i * 13],
                                 3, outline=CYAN + (int(255 * ra),), width=2)
        la = ap(t, a[3], a[3] + 0.7)
        label(im, (258, y + 28), "VK_FORMAT_G8_B8_R8_3PLANE_420_UNORM", 19,
              FG, alpha=la)
        for i in range(3):
            dr.rounded_rectangle([716, y + 30 + i * 10, 762, y + 38 + i * 10],
                                 3, outline=CYAN + (int(255 * la),), width=2)
    # R2 ycbcrModel
    ra = ap(t, starts[1], starts[1] + 0.7)
    if ra > 0:
        y = rows_y[1]
        _row_label(im, y, "ycbcrModel", ra)
        label(im, (258, y - 4), "VK_SAMPLER_YCBCR_MODEL_CONVERSION_", 15,
              MUT, alpha=ra)
        # highlight follows the spoken model names (ASR onsets,
        # MODEL_ON — Dec 5, 2026 audit retime; was stale 31.5 / 36.5)
        hi = None
        if t < a[5]:
            for mname, mon in MODEL_ON:
                if t >= mon:
                    hi = mname
        for j, mname in enumerate(("YCBCR_601", "YCBCR_709", "YCBCR_2020")):
            on = (mname == f"YCBCR_{hi}") if hi else False
            chip = _chip(mname, GOLD if on else EDGE,
                         FG if on else MUT)
            paste_alpha(im, chip, 258 + j * 168, y + 13, ra)
        label(im, (258, y + 56), "RGB_IDENTITY · YCBCR_IDENTITY", 15, MUT,
              alpha=ra)
    # R3 ycbcrRange
    ra = ap(t, starts[2], starts[2] + 0.7)
    if ra > 0:
        y = rows_y[2]
        _row_label(im, y, "ycbcrRange", ra)
        label(im, (258, y + 0), "VK_SAMPLER_YCBCR_RANGE_ITU_FULL", 18, MUT,
              alpha=ra)
        label(im, (258, y + 22), "VK_SAMPLER_YCBCR_RANGE_ITU_NARROW", 18,
              FG, alpha=ra)
        bx0, bx1, by = 258, 640, y + 46
        dr.rectangle([bx0, by, bx1, by + 9], outline=MUT + (int(255 * ra),),
                     width=1)
        nx0 = bx0 + (bx1 - bx0) * 16 / 255; nx1 = bx0 + (bx1 - bx0) * 235 / 255
        dr.rectangle([nx0, by, nx1, by + 9], fill=GOLD + (int(255 * ra),))
        label(im, (nx0 - 5, by + 12), "16", 12, MUT, alpha=ra)
        label(im, (nx1 - 9, by + 12), "235", 12, MUT, alpha=ra)
    # R4 components
    ra = ap(t, starts[3], starts[3] + 0.7)
    if ra > 0:
        y = rows_y[3]
        _row_label(im, y, "components", ra)
        label(im, (258, y + 5), "VkComponentMapping", 18, MUT, alpha=ra)
        cols = [(255, 110, 90), (110, 220, 130), (110, 160, 255), FG]
        for j, (cc, ch) in enumerate(zip(cols, "RGBA")):
            x = 258 + j * 74
            dr.rounded_rectangle([x, y + 29, x + 44, y + 65], 7,
                                 outline=cc + (int(255 * ra),), width=2)
            label(im, (x + 22, y + 35), ch, 20, cc, bold=True, alpha=ra,
                  anchor="mm")
    # R5 chroma offsets
    ra = ap(t, starts[4], starts[4] + 0.7)
    if ra > 0:
        y = rows_y[4]
        _row_label(im, y, ("x/yChroma", "Offset"), ra, two=True)
        label(im, (258, y + 2), "VK_CHROMA_LOCATION_COSITED_EVEN", 18, FG,
              alpha=ra)
        label(im, (258, y + 26), "VK_CHROMA_LOCATION_MIDPOINT", 18, MUT,
              alpha=ra)
        gx, gy = 690, y + 8
        for r in range(2):
            for c in range(2):
                dr.ellipse([gx + c * 34 - 5, gy + r * 34 - 5,
                            gx + c * 34 + 5, gy + r * 34 + 5],
                           fill=FG + (int(255 * ra),))
        mu = ap(t, 57.5, 58.5)
        dx = lerp(gx, gx + 17, mu); dy = lerp(gy, gy + 17, mu)
        dr.ellipse([dx - 7, dy - 7, dx + 7, dy + 7],
                   fill=GOLD + (int(255 * ra),))
    # R6 chromaFilter
    ra = ap(t, starts[5], starts[5] + 0.7)
    if ra > 0:
        y = rows_y[5]
        _row_label(im, y, "chromaFilter", ra)
        label(im, (258, y + 2), "VK_FILTER_NEAREST", 18, FG, alpha=ra)
        label(im, (258, y + 26), "VK_FILTER_LINEAR", 18, MUT, alpha=ra)
        paste_alpha(im, _CB_BLOCKY, 560, y + 4, ra)
        paste_alpha(im, _CB_SMOOTH, 620, y + 4, ra)
    # R7 forceExplicitReconstruction
    ra = ap(t, starts[6], starts[6] + 0.7)
    if ra > 0:
        y = rows_y[6]
        _row_label(im, y, ("forceExplicit", "Reconstruction"), ra, two=True)
        on = ap(t, a[8] + 4.5, a[8] + 5.5)
        label(im, (258, y + 2), "VK_FALSE", 18, mix(FG, MUT, on), alpha=ra)
        label(im, (258, y + 26), "VK_TRUE", 18, mix(MUT, GOLD, on),
              bold=True, alpha=ra)
        for j, u in enumerate((0.0, on)):
            x, yy = 470, y + 2 + j * 24
            dr.rounded_rectangle([x, yy, x + 52, yy + 18], 9,
                                 outline=(GOLD if j == 1 and u > 0.5 else EDGE)
                                 + (int(255 * ra),), width=2)
            kx = lerp(x + 9, x + 43, u if j == 1 else 0.0)
            if j == 0:
                kx = x + 9
            dr.ellipse([kx - 6, yy + 3, kx + 6, yy + 15],
                       fill=(GOLD if j == 1 else MUT) + (int(255 * ra),))
    # ---- decode preview (right) ----
    va = ap(t, a[1], a[1] + 1.0)
    if va > 0:
        label(im, (846, 100), "encoded: 709 · narrow range", 18, MUT,
              alpha=va)
        paste_alpha(im, framed(_MINI_Y, 0, 0), 846, 132, va)
        paste_alpha(im, framed(_MINI_CB, 0, 0), 1008, 132, va)
        paste_alpha(im, framed(_MINI_CR, 0, 0), 1008, 190, va)
        label(im, (846, 240), "Y", 16, FG, bold=True, alpha=va)
        label(im, (1090, 150), "Cb", 16, FG, bold=True, alpha=va)
        label(im, (1090, 208), "Cr", 16, FG, bold=True, alpha=va)
        arrow(im, 990, 262, 990, 306, MUT, 3, va)
        # decode model state machine: 709 reference; during the model
        # sentence the decode follows the highlighted matrix (the data
        # stays 709-encoded, so 601/2020 visibly shift), then returns.
        segs = [(0.0, 709)] + [(mon, m) for m, mon in MODEL_ON] + \
            [(a[5], 709)]
        cur = nxt = 709
        fu = 0.0
        for k in range(1, len(segs)):
            b, m = segs[k]
            if t >= b:
                cur, nxt, fu = segs[k - 1][1], m, ap(t, b, b + 0.4)
            else:
                break
        paste_alpha(im, framed(_DEC[cur], 0, 0), 846, 316, va)
        if fu > 0:
            paste_alpha(im, framed(_DEC[nxt], 0, 0), 846, 316, va * fu)
        shown = nxt if fu > 0.5 else cur
        label(im, (846, 528), "decoded RGB", 19, FG, bold=True, alpha=va)
        if t > a[4]:
            label(im, (846, 554), f"matrix: BT.{shown}", 18, GOLD,
                  alpha=va)
    # S11: the sampler hands the shader finished RGB
    sa = ap(t, a[10], a[10] + 0.8)
    if sa > 0:
        chip = _chip("SHADER — finished RGB", GOLD, FG, 20)
        paste_alpha(im, chip, 846, 600, sa)
        arrow(im, 812, 622, 842, 622, GOLD, 3, sa)
    return im


# ============================ BEAT 3 ==============================
# The catch: immutable samplers. Scene A: the conversion chained
# into the sampler and the image view (one link removed -> invalid).
# Scene B: the sampler baked into a descriptor set layout, locked;
# a second decoding mode is a second layout.
_CONV = block_layer(300, 150, "CONVERSION", "VkSamplerYcbcrConversion", CYAN)
_SAMP3 = block_layer(300, 150, "SAMPLER", "VkSamplerCreateInfo", CYAN)
_VIEW = block_layer(300, 150, "IMAGE VIEW", "VkImageViewCreateInfo", CYAN)

def _chain(im, x0, y0, x1, y1, u, alpha=1.0):
    """A chain drawn from (x0,y0) to (x1,y1), fraction u drawn."""
    if u <= 0 or alpha <= 0.01: return
    n = 7
    pts = [(lerp(x0, x1, k / n), lerp(y0, y1, k / n)) for k in range(n + 1)]
    lim = int(u * n)
    dr = ImageDraw.Draw(im)
    for k in range(lim):
        x, y = pts[k]
        dr.ellipse([x - 8, y - 8, x + 8, y + 8],
                   outline=GOLD + (int(255 * alpha),), width=3)

def _lock(im, x, y, u, alpha=1.0):
    """Padlock at (x, y); u: 0 = shackle open, 1 = closed."""
    if alpha <= 0.01: return
    dr = ImageDraw.Draw(im)
    ox = (1 - u) * 9
    dr.arc([x + 5 + ox, y - 13, x + 27 + ox, y + 9], 180, 360 - 40 * (1 - u),
           fill=GOLD + (int(255 * alpha),), width=4)
    dr.rounded_rectangle([x, y, x + 32, y + 24], 5,
                         outline=GOLD + (int(255 * alpha),), width=3)
    dr.ellipse([x + 13, y + 8, x + 19, y + 14],
               fill=GOLD + (int(255 * alpha),))

def _layout(im, x, y, w, alpha, lock_u, chips, samp_xy=None):
    """A descriptor set layout frame with its baked-in sampler."""
    if alpha <= 0.01: return
    h = 300
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    dr.rounded_rectangle([x, y, x + w, y + h], 16, fill=PANEL + (255,),
                         outline=EDGE + (255,), width=3)
    dr.text((x + 24, y + 18), "DESCRIPTOR SET LAYOUT", font=F(FB, 21),
            fill=FG + (255,))
    sw = w - 180
    sx, sy = samp_xy if samp_xy else (x + 90, y + 78)
    dr.rounded_rectangle([sx, sy, sx + sw, sy + 128], 12,
                         fill=(26, 26, 34, 255), outline=CYAN + (255,),
                         width=3)
    f = F(FB, 24)
    tw = dr.textlength("SAMPLER", font=f)
    dr.text((sx + (sw - tw) / 2, sy + 22), "SAMPLER", font=f,
            fill=FG + (255,))
    f2 = F(FR, 17)
    s2 = "immutable sampler"
    tw = dr.textlength(s2, font=f2)
    dr.text((sx + (sw - tw) / 2, sy + 62), s2, font=f2, fill=MUT + (255,))
    if chips:
        cx = int(x) + 24
        for ctext in chips:
            chip = _chip(ctext, EDGE, FG, 17)
            ov.alpha_composite(chip, (cx, y + h - 58))
            cx += chip.width + 14
    if alpha < 0.999:
        ov.putalpha(ov.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(ov)
    if lock_u > 0:
        _lock(im, sx + sw - 46, sy + 12, lock_u, alpha)

def beat3(t):
    a = anchors(3)
    im = canvas()
    dr = ImageDraw.Draw(im)
    # ---- scene A ----
    paste_alpha(im, _CONV, 490, 96, ap(t, 0.0, 0.9))
    sa = ap(t, a[2], a[2] + 1.0)
    paste_alpha(im, _SAMP3, 70, 300, sa)
    paste_alpha(im, _VIEW, 910, 300, sa)
    inv = ap(t, a[5], a[5] + 0.8) * (1 - ap(t, a[5] + 2.9, a[5] + 3.7))
    _chain(im, 560, 250, 260, 296, ap(t, a[3], a[3] + 1.4))
    _chain(im, 720, 250, 1020, 296, ap(t, a[4], a[4] + 1.4),
           1.0 - 0.88 * inv)
    label(im, (300, 252), "VkSamplerYcbcrConversionInfo", 15, MUT,
          alpha=ap(t, a[3], a[3] + 1.0), anchor="mm")
    label(im, (985, 252), "VkSamplerYcbcrConversionInfo", 15, MUT,
          alpha=ap(t, a[4], a[4] + 1.0) * (1 - inv), anchor="mm")
    if inv > 0.01:
        veil(im, [0, 0, W, 480], (0, 0, 0), 0.35 * inv)
        chip = _chip("INVALID", RED, (255, 170, 160), 20)
        paste_alpha(im, chip, 1000, 262, inv)
    # ---- scene B (from the immutable-sampler sentence) ----
    b = ap(t, a[8], a[8] + 1.2)
    if b > 0:
        veil(im, [0, 0, W, H], BG, 0.78 * b)
        slide = ap(t, a[8] + 0.6, a[8] + 4.2)
        sx = lerp(120, 420, slide); sy = lerp(120, 328, slide)
        move = ap(t, a[13], a[13] + 1.3)
        lx = lerp(330, 60, move); lw = lerp(620, 560, move)
        samp_xy = (sx, sy) if slide < 1 else \
            (lx + 90, 250 + 78)
        _layout(im, lx, 250, lw, b, ap(t, a[8] + 4.2, a[8] + 5.0),
                ["model: BT.709", "range: narrow"]
                if t > a[11] else None, samp_xy if slide < 1 else None)
        if slide >= 1 and t < a[13]:
            label(im, (640, 580), "fixed when the layout is created", 19,
                  GOLD, alpha=b, anchor="mm")
        # swap attempt bounces off the locked slot
        g = ap(t, a[8] + 6.6, a[8] + 7.4) * (1 - ap(t, a[9] - 0.4, a[9] + 0.8))
        if 0 < g and t < a[13]:
            gx = 1130 - 174 * ease_out(ap(t, a[8] + 6.6, a[8] + 9.4)) \
                + 174 * ap(t, a[8] + 9.8, a[9] + 0.6)
            ghost = block_layer(220, 110, "SAMPLER", "a different one", EDGE)
            paste_alpha(im, ghost, gx, 330, 0.5 * g)
            label(im, (gx + 110, 462), "cannot swap at bind time", 16, MUT,
                  alpha=g * ap(t, a[8] + 8.6, a[8] + 9.4), anchor="mm")
        # second layout = second mode
        l2 = ap(t, a[13], a[13] + 1.2)
        if l2 > 0:
            _layout(im, 660, 250, 560, l2, 1.0,
                    ["model: BT.601", "range: full"])
        if t > a[14]:
            pu = 0.5 + 0.5 * math.sin(t * 2.4)
            for (lx2, lw2) in ((60, 560), (660, 560)):
                dr.rounded_rectangle([lx2, 250, lx2 + lw2, 550], 16,
                                     outline=GOLD + (int(70 + 70 * pu),),
                                     width=3)
    return im


# ============================ BEAT 4 ==============================
# The other catch: no sRGB decode. Top: planes -> sampler -> RGB,
# then a gap on the way into linear rendering, bridged by a
# hand-written shader block. Bottom: Metal / Direct3D contrast cards.
_SAMP4 = block_layer(240, 140, "SAMPLER", "conversion object", CYAN)
_LIN = block_layer(290, 140, "LINEAR RENDERING", "lighting · blending · compositing",
                   GOLD, title_size=23, sub_size=16)
_MINI_Y4 = y_img(120, 80)
_MINI_CB4 = cb_img(60, 40)
_MINI_CR4 = cr_img(60, 40)
_THUMB = photo_img(64, 43)

def _card_metal():
    im = Image.new("RGBA", (568, 248), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([3, 3, 565, 245], 14, fill=PANEL + (255,),
                         outline=EDGE + (255,), width=2)
    dr.text((24, 18), "METAL", font=F(FB, 23), fill=FG + (255,))
    s = "no conversion object"
    dr.text((565 - 24 - dr.textlength(s, font=F(FR, 17)), 22), s,
            font=F(FR, 17), fill=MUT + (255,))
    im.alpha_composite(framed(_MINI_Y4, 0, 0), (24, 66))
    im.alpha_composite(framed(_MINI_CB4, 0, 0), (154, 66))
    im.alpha_composite(framed(_MINI_CR4, 0, 0), (154, 112))
    dr.text((26, 152), "plane textures", font=F(FR, 16), fill=MUT + (255,))
    dr.polygon([(238, 100), (258, 108), (238, 116)], fill=MUT + (255,))
    dr.rounded_rectangle([272, 62, 430, 158], 10, fill=(26, 26, 34, 255),
                         outline=EDGE + (255,), width=2)
    dr.text((288, 76), "fragment shader", font=F(FB, 17), fill=FG + (255,))
    for r in range(3):
        for c in range(3):
            x, y = 292 + c * 16, 106 + r * 16
            dr.rectangle([x, y, x + 10, y + 10], fill=GOLD + (255,))
    dr.text((356, 106), "matrix", font=F(FR, 15), fill=MUT + (255,))
    dr.text((356, 126), "by hand", font=F(FR, 15), fill=MUT + (255,))
    dr.text((24, 192), "two plane textures from the camera frame;",
            font=F(FR, 16), fill=MUT + (255,))
    dr.text((24, 214), "the conversion matrix, written by hand",
            font=F(FR, 16), fill=MUT + (255,))
    return im

def _card_d3d():
    im = Image.new("RGBA", (568, 248), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([3, 3, 565, 245], 14, fill=PANEL + (255,),
                         outline=EDGE + (255,), width=2)
    dr.text((24, 18), "Direct3D", font=F(FB, 23), fill=FG + (255,))
    s = "no sampler object"
    dr.text((565 - 24 - dr.textlength(s, font=F(FR, 17)), 22), s,
            font=F(FR, 17), fill=MUT + (255,))
    for j, lab in enumerate(("plane 0 view", "plane 1 view")):
        chip = _chip(lab, EDGE, FG, 16)
        im.alpha_composite(chip, (24, 66 + j * 46))
    dr.polygon([(196, 100), (216, 108), (196, 116)], fill=MUT + (255,))
    dr.rounded_rectangle([230, 62, 372, 158], 10, fill=(26, 26, 34, 255),
                         outline=EDGE + (255,), width=2)
    dr.text((246, 76), "shader", font=F(FB, 17), fill=FG + (255,))
    for r in range(3):
        for c in range(3):
            x, y = 250 + c * 16, 106 + r * 16
            dr.rectangle([x, y, x + 10, y + 10], fill=GOLD + (255,))
    dr.text((300, 118), "by hand", font=F(FR, 15), fill=MUT + (255,))
    dr.text((386, 96), "or", font=F(FR, 17), fill=MUT + (255,))
    dr.rounded_rectangle([416, 62, 548, 158], 10, fill=(26, 26, 34, 255),
                         outline=EDGE + (255,), width=2)
    dr.text((430, 76), "VIDEO", font=F(FB, 16), fill=FG + (255,))
    dr.text((430, 98), "PROCESSOR", font=F(FB, 15), fill=FG + (255,))
    dr.text((430, 126), "separate pass", font=F(FR, 14), fill=MUT + (255,))
    dr.text((24, 192), "per-plane views plus shader conversion,",
            font=F(FR, 16), fill=MUT + (255,))
    dr.text((24, 214), "or the video processor converts the whole frame",
            font=F(FR, 16), fill=MUT + (255,))
    return im

_CARD_METAL = _card_metal()
_CARD_D3D = _card_d3d()
_SHADER_BLOCK = None

def _shader_block():
    global _SHADER_BLOCK
    if _SHADER_BLOCK is None:
        im = Image.new("RGBA", (168, 108), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([3, 3, 165, 105], 10, fill=(26, 26, 34, 255),
                             outline=GOLD + (255,), width=3)
        dr.text((16, 12), "shader", font=F(FB, 19), fill=FG + (255,))
        for k in range(3):
            dr.line([16, 48 + k * 16, 90 - k * 18, 48 + k * 16],
                    fill=MUT + (255,), width=4)
        dr.text((16, 84), "decode by hand", font=F(FR, 14),
                fill=MUT + (255,))
        _SHADER_BLOCK = im
    return _SHADER_BLOCK

def beat4(t):
    a = anchors(4)
    im = canvas()
    dr = ImageDraw.Draw(im)
    # ---- top pipeline ----
    paste_alpha(im, framed(_MINI_Y4, 0, 0), 56, 140, ap(t, 0, 0.8))
    paste_alpha(im, framed(_MINI_CB4, 0, 0), 186, 140, ap(t, 0, 0.8))
    paste_alpha(im, framed(_MINI_CR4, 0, 0), 186, 186, ap(t, 0, 0.8))
    label(im, (56, 232), "frame planes", 17, MUT, alpha=ap(t, 0, 0.8))
    paste_alpha(im, _SAMP4, 300, 130, ap(t, 0, 0.8))
    paste_alpha(im, _LIN, 940, 130, ap(t, a[3], a[3] + 1.0))
    # path + gap ledges
    dr.line([548, 200, 668, 200], fill=MUT + (255,), width=4)
    dr.line([822, 200, 936, 200], fill=MUT + (255,), width=4)
    dr.rounded_rectangle([640, 186, 676, 214], 4, fill=PANEL + (255,),
                         outline=EDGE + (255,), width=2)
    dr.rounded_rectangle([806, 186, 842, 214], 4, fill=PANEL + (255,),
                         outline=EDGE + (255,), width=2)
    chip = _chip("no sRGB decode here", RED, (255, 170, 160), 18)
    paste_alpha(im, chip, 648, 108, ap(t, a[1], a[1] + 0.7))
    # travelling RGB value: stops at the gap until the bridge lands
    bridged = ap(t, a[4] + 0.6, a[4] + 2.2)
    if t > a[1]:
        period = 5.2 if bridged < 1 else 4.2
        u = ((t - a[1]) % period) / period
        x_end = lerp(668, 936, bridged)
        dx = lerp(548, x_end, ease_out(min(u * 1.6, 1.0)))
        da = 1.0 if u < 0.75 else max(0.0, 1 - (u - 0.75) / 0.25)
        paste_alpha(im, _THUMB, dx - 32, 178, da)
        dr.ellipse([dx - 5, 195, dx + 5, 205], fill=GOLD + (int(255 * da),))
    # transfer curve: nonlinear, straightened by the hand-written decode
    ca = ap(t, a[2], a[2] + 0.9)
    if ca > 0:
        gx, gy, gw, gh = 620, 300, 240, 110
        dr.line([gx, gy + gh, gx + gw, gy + gh], fill=MUT + (255,), width=2)
        dr.line([gx, gy + gh, gx, gy], fill=MUT + (255,), width=2)
        expo = lerp(2.2, 1.0, ap(t, a[4] + 3.5, a[4] + 8.5))
        pts = []
        for k in range(25):
            u = k / 24
            pts.append((gx + u * gw, gy + gh - (u ** (1 / expo)) * gh))
        dr.line(pts, fill=FG + (int(255 * ca),), width=3)
        lab = "still nonlinear" if expo > 1.6 else "decoded — by hand"
        label(im, (gx, gy + gh + 10), lab, 17, MUT if expo > 1.6 else GOLD,
              alpha=ca)
    # the hand-written shader block drops into the gap
    if t > a[4]:
        by = lerp(40, 146, ease_out(ap(t, a[4], a[4] + 1.6)))
        paste_alpha(im, _shader_block(), 657, by, ap(t, a[4], a[4] + 0.5))
    # Ep8 callback chip
    ea = ap(t, a[5], a[5] + 0.9)
    if ea > 0:
        chip = _chip("sRGB formats do this in hardware — Episode 8", GOLD,
                     FG, 17)
        paste_alpha(im, chip, 56, 52, ea)
    # ---- contrast cards ----
    ma = ap(t, a[7], a[7] + 1.1)
    if ma > 0:
        paste_alpha(im, _CARD_METAL, 56, lerp(730, 448, ease_out(ma)), ma)
    da2 = ap(t, a[8], a[8] + 1.1)
    if da2 > 0:
        paste_alpha(im, _CARD_D3D, 664, lerp(730, 448, ease_out(da2)), da2)
    # close: Vulkan path lit, cards dim
    if t > a[9]:
        veil(im, [0, 436, W, H], (0, 0, 0), 0.3 * ap(t, a[9], a[9] + 1))
        pu = 0.5 + 0.5 * math.sin(t * 2.4)
        dr.rounded_rectangle([304, 134, 536, 266], 14,
                             outline=GOLD + (int(90 + 90 * pu),), width=3)
    return im


if __name__ == "__main__":
    import sys
    only = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4]
    for idx in only:
        render(idx, {1: beat1, 2: beat2, 3: beat3, 4: beat4}[idx])
    print("CLIPS DONE")
