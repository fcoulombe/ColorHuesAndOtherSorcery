"""Animated programmatic clips for Episode 8 — What is an sRGB Texture?
(1280x720).

Created Dec 1, 2026 by splitting Episode 7 (sdr, "What is SDR?"):
beats 2-3 are Ep7's former beats 5-6, moved here when the owner ruled
the six-beat Ep7 too long for the series' ~3-minute format. Beat 1
(added Dec 2, 2026, owner) — when do you use an sRGB texture: the
pipeline rule (sRGB texture in -> linear space -> sRGB framebuffer
out) and the two-sphere lighting proof (linear shading reaches
exactly half at the N·L = 0.5 contour; gamma-space shading reaches
only 0.21 there). Beat 2 — sRGB texture sampling: API view-format
chips (Vulkan / Metal / Direct3D), a texel grid with a hard edge, a
2x2 sampling kernel that sweeps the edge, the API opening sequence
and the mipmap filtering scene (Dec 2, 2026). Beat 3 — sRGB
framebuffer / swapchain blending: a translucent fragment fading over
a gradient, blended in linear (correct) vs in gamma space (too dark,
with a fringe), the decode -> blend -> encode write path, and the
compute footer (no view -> no conversion). Clips render at FULL
segment length (no looping in the build), 30 fps.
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
TAIL_PAD = {1: 0.480, 2: 0.480}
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


# sRGB transfer helpers (copied from Ep7's beat-4 section;
# beat 2's value readouts convert through them)
def srgb_dec(v):
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4

def srgb_enc(l):
    return 12.92 * l if l <= 0.0031308 else 1.055 * l ** (1 / 2.4) - 0.055


# ============================== BEAT 1 (Dec 2, 2026) ============
# When do you use an sRGB texture? The rule first, as a pipeline
# diagram (sRGB texture in -> LINEAR SPACE -> sRGB framebuffer out),
# then the proof: two diffuse spheres under the same light, one
# shaded in linear, one in gamma space. The contour where N·L = 0.5
# is marked on both: in linear the light there is exactly half
# (0.50 -> code 188); in gamma space it is 0.21 -> code 128 — not
# half — and the half-light contour (188) only shows up at
# N·L = 0.735. Every number is computed from the same cos field the
# spheres are rendered from, so the labels match the render.

_SPH_ANCH = None

def _sph_anchors():
    global _SPH_ANCH
    if _SPH_ANCH is None:
        a = {"pipe": 20.0, "light": 34.0, "sph": 42.0, "cont": 47.0,
             "gam": 57.0}
        try:
            import panels as _p
            disp = _p.split_sentences(_p.DISPLAY[0])
            def idx(pre):
                for i, t_ in enumerate(disp):
                    if t_.startswith(pre):
                        return i
                return None
            tj = json.load(open(os.path.join(HERE, "timings.json")))
            st = tj["beats"][0]["sentences"]
            a = {"pipe": st[idx("When you want to render")]["start"],
                 "light": st[idx("And you want linear space")]["start"],
                 "sph": st[idx("Take a sphere")]["start"],
                 "cont": st[idx("Shaded in linear")]["start"],
                 "gam": st[idx("Do the same math")]["start"]}
        except Exception:
            pass
        _SPH_ANCH = a
    return _SPH_ANCH


def _sphere_field(R=230):
    yy, xx = np.mgrid[-R:R, -R:R].astype(np.float32) / R
    r2 = xx ** 2 + yy ** 2
    inside = r2 <= 1.0
    nz = np.sqrt(np.clip(1.0 - r2, 0.0, None))
    # Light STRAIGHT OVERHEAD, pointing down (owner, Dec 5, 2026): the
    # old side light (0.85, -0.20, 0.49) made the spheres read as
    # vertical half-lit eggs. The in-plane direction is now straight up
    # (image -y); the out-of-plane tilt (z = 0.4894) is kept from the
    # old light, so the projected N·L contours stay shallow ellipses
    # matching the existing camera, and the terminator / 0.5 contour
    # become horizontal bands across the sphere.
    L = np.array([0.0, -0.8721, 0.4894], dtype=np.float32)
    L = L / np.linalg.norm(L)
    cos = np.clip(xx * L[0] + yy * L[1] + nz * L[2], 0.0, None)
    return inside, cos

_SPH = None

def _sph_layers():
    global _SPH
    if _SPH is None:
        inside, cos = _sphere_field()
        def to_img(vals):
            g = np.clip(np.round(vals * 255), 0, 255).astype(np.uint8)
            im = Image.fromarray(np.repeat(g[:, :, None], 3, axis=2),
                                 "RGB").convert("RGBA")
            im.putalpha(Image.fromarray(
                np.where(inside, 255, 0).astype(np.uint8)))
            return im
        def band(target, color):
            m = inside & (np.abs(cos - target) < 0.018)
            arr = np.zeros((cos.shape[0], cos.shape[1], 4),
                           dtype=np.uint8)
            arr[..., 0], arr[..., 1], arr[..., 2] = color
            arr[..., 3] = np.where(m, 235, 0).astype(np.uint8)
            return Image.fromarray(arr, "RGBA")
        # centre-column crossing (image y) of the N·L = 0.5 contour —
        # with the light overhead the contour is a horizontal band, so
        # the chip anchors where the band crosses the sphere's vertical
        # axis (Dec 5, 2026 relight; was the equator-row x crossing).
        col = cos[:, cos.shape[1] // 2]
        cross = int(np.argmin(np.abs(col - 0.5)))
        _SPH = {"lin": to_img(_srgb_enc_np(cos)), "gam": to_img(cos),
                "band05": band(0.5, GOLD), "band188": band(0.7354, CYAN),
                "cross": cross}
    return _SPH

def _b1_pipe_frame(t, A):
    im = Image.new("RGBA", (W, H), BG + (255,))
    boxes = [(60, "sRGB TEXTURE", "Sample: decode to linear", CYAN),
             (470, "LINEAR SPACE", "Shading · lighting · blending", GOLD),
             (880, "sRGB FRAMEBUFFER", "Write: encode back to sRGB", CYAN)]
    cues = [A["pipe"], A["pipe"] + 2.0, A["pipe"] + 1.0]
    alphas = []
    for i, (x0, title, sub, oc) in enumerate(boxes):
        a = 0.22 + 0.78 * ease((t - cues[i]) / 0.7)
        alphas.append(a)
        lay = Image.new("RGBA", (340, 150), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([1, 1, 338, 148], 14, fill=(22, 22, 28, 255),
                             outline=oc + (255,), width=3)
        fnt = F(FB, 26)
        tw = _scratch.textlength(title, font=fnt)
        ld.text(((340 - tw) / 2, 34), title, font=fnt, fill=FG + (255,))
        fnt2 = F(FR, 19)
        tw2 = _scratch.textlength(sub, font=fnt2)
        ld.text(((340 - tw2) / 2, 82), sub, font=fnt2, fill=MUT + (255,))
        paste_alpha(im, lay, x0, 285, a)
    for i, ax in enumerate((412, 822)):
        text_a(im, (ax, 345), "→", F(FB, 34), MUT,
               alpha=max(alphas[i], alphas[i + 1]))
    la = ease((t - A["light"]) / 0.8)
    if la > 0:
        txt = "Light does not add up in encoded values"
        tw = _scratch.textlength(txt, font=F(FR, 22))
        text_a(im, ((W - tw) / 2, 520), txt, F(FR, 22), MUT, alpha=la)
    return im

def _b1_sphere_frame(t, A):
    S = _sph_layers()
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    for cx, img, lab in ((320, S["lin"], "Shaded in linear light"),
                         (960, S["gam"], "Shaded in gamma space")):
        im.alpha_composite(img, (cx - 230, 140))
        dr.ellipse([cx - 230, 140, cx + 230, 600],
                   outline=(108, 108, 116), width=2)
        tw = _scratch.textlength(lab, font=F(FB, 26))
        text_a(im, (cx - tw / 2, 96), lab, F(FB, 26), FG)
    ca = ease((t - A["cont"]) / 0.7)
    if ca > 0:
        for cx in (320, 960):
            paste_alpha(im, S["band05"], cx - 230, 140, ca)
        tag = "N·L = 0.5"
        tf = F(FR, 19)
        twd = _scratch.textlength(tag, font=tf)
        # Chip centred on the linear sphere, floating just above the
        # horizontal 0.5 band where it crosses the sphere's vertical
        # axis (frame y = 140 + cross) — attached to the contour
        # without covering it (Dec 5, 2026 relight).
        bx = 320 - (int(twd) + 20) // 2
        by = 140 + S["cross"] - 50
        chip = Image.new("RGBA", (int(twd) + 20, 34), (0, 0, 0, 0))
        ImageDraw.Draw(chip).rounded_rectangle(
            [0, 0, int(twd) + 19, 33], 8, fill=(0, 0, 0, 165))
        paste_alpha(im, chip, bx, by, ca)
        text_a(im, (bx + 10, by + 6), tag, tf, FG, alpha=ca)
    ra = ease((t - A["cont"] - 0.3) / 0.8)
    if ra > 0:
        txt = "Halfway point · 0.50 linear → 188"
        tw = _scratch.textlength(txt, font=F(FR, 21))
        text_a(im, (320 - tw / 2, 622), txt, F(FR, 21), FG, alpha=ra)
    ga = ease((t - A["gam"]) / 0.8)
    if ga > 0:
        txt = "Same point · 0.21 linear → 128"
        tw = _scratch.textlength(txt, font=F(FR, 21))
        text_a(im, (960 - tw / 2, 622), txt, F(FR, 21), FG, alpha=ga)
    ha = ease((t - A["gam"] - 1.2) / 0.9)
    if ha > 0:
        paste_alpha(im, S["band188"], 960 - 230, 140, ha)
        txt = "Half (188) lands here instead"
        tw = _scratch.textlength(txt, font=F(FR, 21))
        text_a(im, (960 - tw / 2, 656), txt, F(FR, 21), FG, alpha=ha)
    return im

def b1(t):
    A = _sph_anchors()
    im = _b1_pipe_frame(t, A)
    sa = ease((t - A["sph"]) / 1.2)
    if sa >= 0.999:
        return _b1_sphere_frame(t, A)
    if sa > 0:
        return Image.blend(im, _b1_sphere_frame(t, A), sa)
    return im


# ============================== BEAT 2 (was Ep7's beat 5) =======
# sRGB texture sampling with linear filtering: view-format chips for
# the three APIs (Dec 1, 2026 views correction — the image is plain,
# the conversion lives in the view), a texel grid with a hard edge, a
# 2x2 sampling kernel that sweeps the edge, and a checkerboard
# averaging demo — the checker minifies and its cells converge to the
# average computed in linear (correct, 188) vs on the encoded codes in
# gamma space (too dark, 128). Rule panels at the bottom: colour
# textures are sampled through sRGB views, data textures through
# plain views.

def _b1_field(u):
    """Encoded source profile across the texture (u in 0..1)."""
    if u < 0.58:
        return 0.12 + 0.25 * u
    return 0.80 + 0.15 * (u - 0.58) / 0.42

def _boxavg(fn, u, hw=0.045):
    xs = np.linspace(max(0.0, u - hw), min(1.0, u + hw), 9)
    return float(np.mean([fn(x) for x in xs]))

B1_STATIC = None
B1_D = None

def _b1_static():
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    # format chips (three APIs, one row; shrink the font until they fit)
    chips = ["Vulkan view — VK_FORMAT_R8G8B8A8_SRGB",
             "Metal view — MTLPixelFormatRGBA8Unorm_sRGB",
             "Direct3D view — DXGI_FORMAT_R8G8B8A8_UNORM_SRGB"]
    for fs in (19, 18, 17, 16, 15, 14, 13, 12):
        lays = [chip_layer(c, F(FB, fs), (26, 26, 34), CYAN, FG) for c in chips]
        if sum(l.width for l in lays) + 2 * 12 <= 1100:
            break
    x = 90
    for lay in lays:
        paste_alpha(im, lay, x, 148, 1.0)
        x += lay.width + 12
    # texture grid: 16 x 8 texels
    tx0, ty0, tw_, th_ = 90, 222, 33, 30
    for r in range(8):
        for c in range(16):
            v = _b1_field((c + 0.5) / 16)
            g = int(round(v * 255))
            dr.rectangle([tx0 + c * tw_, ty0 + r * th_,
                          tx0 + (c + 1) * tw_ - 2, ty0 + (r + 1) * th_ - 2],
                         fill=(g, g, g))
    dr.rectangle([tx0, ty0, tx0 + 16 * tw_, ty0 + 8 * th_],
                 outline=(108, 108, 116), width=2)
    text_a(im, (tx0, ty0 + 8 * th_ + 12),
           "One texture: a gradient, then a hard edge", F(FR, 21), MUT)
    text_a(im, (tx0, ty0 + 8 * th_ + 42),
           "The 2×2 kernel samples and filters along the middle", F(FR, 21), MUT)
    # checkerboard demo frames (titles above each frame, clear of the
    # other): checker patch left, averaged swatch right, values below
    for (py0, title, lab) in (
            (222, "Filtered in linear — correct",
             "Black 0 · white 1 → 0.5 linear → ≈ 188"),
            (380, "Filtered in gamma space — too dark",
             "Codes averaged → 128 · only ≈ 0.21 linear")):
        dr.rectangle([660, py0, 1190, py0 + 108], outline=(108, 108, 116), width=2)
        text_a(im, (660, py0 - 28), title, F(FB, 22), FG)
        text_a(im, (862, py0 + 28), "→", F(FB, 30), MUT)
        text_a(im, (672, py0 + 84), lab, F(FR, 19), MUT)
    # rule panels (two sub-lines each, sized to fit the panel)
    for (rx0, title, s1, s2) in (
            (90, "COLOR textures → sRGB view",
             "Albedo · diffuse · photos",
             "Authored in sRGB, decoded once, on sampling"),
            (660, "DATA textures → plain view",
             "Normal · roughness · metalness · masks",
             "An sRGB view would corrupt the data")):
        dr.rounded_rectangle([rx0, 540, rx0 + 530, 652], 14,
                             fill=(22, 22, 28), outline=(108, 108, 116), width=2)
        text_a(im, (rx0 + 22, 554), title, F(FB, 24), FG)
        text_a(im, (rx0 + 22, 592), s1, F(FR, 20), MUT)
        text_a(im, (rx0 + 22, 618), s2, F(FR, 20), MUT)
    return im

def _b1_checker(mode, cell, q):
    """Checkerboard patch (180x72) for the filtering demo (Dec 1, 2026,
    replacing the twin filtering profiles at the owner's direction).
    cell = checker cell size in px (shrinks = minification); q = how far
    each cell has converged to the average. mode "lin": the cells are
    linear light 0 / 1, mixed toward the 0.5 linear average, then
    encoded for display — settles at 188, the correct mid grey.
    mode "enc": the encoded codes themselves are mixed toward 0.5 —
    settles at 128, only ~0.21 linear, visibly too dark."""
    w, h = 180, 72
    xs = (np.arange(w) // cell).astype(np.int32)
    ys = (np.arange(h) // cell).astype(np.int32)
    v = ((xs[None, :] + ys[:, None]) % 2).astype(np.float32)
    if mode == "lin":
        lin = v * (1.0 - q) + 0.5 * q
        disp = np.where(lin <= 0.0031308, lin * 12.92,
                        1.055 * np.power(lin, 1 / 2.4) - 0.055)
    else:
        disp = v * (1.0 - q) + 0.5 * q
    g = np.clip(np.round(disp * 255), 0, 255).astype(np.uint8)
    return Image.fromarray(np.repeat(g[:, :, None], 3, axis=2),
                           "RGB").convert("RGBA")

# ---- Dec 2, 2026 (owner review round): beat 1 gains (a) an animated
# API opening sequence over the "every graphics API exposes it through
# sRGB pixel formats" passage, replacing the idle checkerboards there,
# and (b) a full-frame mipmap scene over the filtering window, so the
# checker graphics show mipmap generation and the sRGB decode landing
# BEFORE mip calculation. Both are anchored to the ASR sentence
# windows in timings.json (fitted segment time; sentences 2/3 = the
# API passage, 10-12 = the filtering passage), with the Dec 1, 2026
# fitted constants as fallback if timings.json is missing.
_B1_ANCH = None

def _b1_anchors():
    global _B1_ANCH
    if _B1_ANCH is None:
        # fallback: the Dec 2, 2026 trimmed take's fitted windows,
        # shifted -9.326 s from the with-framing take's measurements
        a = {"cs0": 2.631, "cs1": 13.631, "s3e": 18.217,
             "fw0": 78.304, "fw1": 100.565}
        try:
            import panels as _p
            disp = _p.split_sentences(_p.DISPLAY[1])
            def idx(pre):
                for i, t_ in enumerate(disp):
                    if t_.startswith(pre):
                        return i
                return None
            ia = idx("A modern GPU implements")
            if0 = idx("That decode is also")
            if1 = idx("Filter the encoded values")
            tj = json.load(open(os.path.join(HERE, "timings.json")))
            st = tj["beats"][1]["sentences"]
            a = {"cs0": st[ia]["start"], "cs1": st[ia]["end"],
                 "s3e": st[ia + 1]["end"],
                 "fw0": st[if0]["start"], "fw1": st[if1]["end"]}
        except Exception:
            pass
        _B1_ANCH = a
    return _B1_ANCH


_B1_API = None

def _b1_api_layers():
    global _B1_API
    if _B1_API is None:
        apis = [
            ("Vulkan", "VK_FORMAT_R8G8B8A8_SRGB",
             "Vulkan® Specification — VkFormat"),
            ("Metal", "MTLPixelFormatRGBA8Unorm_sRGB",
             "Metal — MTLPixelFormat · Apple Developer Documentation"),
            ("Direct3D", "DXGI_FORMAT_R8G8B8A8_UNORM_SRGB",
             "Direct3D — DXGI_FORMAT · Microsoft Learn"),
        ]
        chips = [chip_layer(f, F(FB, 29), (26, 26, 34), CYAN, FG)
                 for _, f, _ in apis]
        bar = Image.new("RGBA", (1060, 68), (0, 0, 0, 0))
        bd = ImageDraw.Draw(bar)
        bd.rounded_rectangle([1, 1, 1058, 66], 14, fill=(22, 22, 28, 255),
                             outline=GOLD + (255,), width=3)
        txt = "Fixed-function hardware — the exact conversion, for free"
        fnt = F(FB, 26)
        tw = _scratch.textlength(txt, font=fnt)
        bd.text(((1060 - tw) / 2, 20), txt, font=fnt, fill=FG + (255,))
        _B1_API = (apis, chips, bar)
    return _B1_API

def _b1_api_seq(t):
    """Opening sequence: three stacked API panels build in staggered
    — API name (white bold), a gold arrow draws down, the sRGB
    view-format name lands in a cyan-outlined code chip, the spec
    reference fades in beneath — then gold connectors from each chip
    converge on the bottom bar. Panels are stacked (not side by side)
    so the format names stay legible in the 720 px portrait band."""
    a = _b1_anchors()
    apis, chips, bar = _b1_api_layers()
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    tops = (30, 212, 394)
    cs0, cs1 = a["cs0"], a["cs1"]
    chip_right = []
    for i, (name, fmt, spec) in enumerate(apis):
        top = tops[i]
        ps = (cs0 - 6.5 if cs0 >= 7.7 else 1.2) + 2.4 * i
        na = ease((t - ps) / 0.45)
        if na > 0:
            text_a(im, (110, top), name, F(FB, 40), FG, alpha=na)
        ap = clamp((t - ps - 0.45) / 0.60)
        if ap > 0:
            y0, y1 = top + 50, top + 80
            ye = y0 + (y1 - y0) * ease(ap)
            dr.line([134, y0, 134, ye], fill=GOLD, width=5)
            if ap > 0.85:
                dr.polygon([(126, y1 - 2), (142, y1 - 2), (134, y1 + 10)],
                           fill=GOLD)
        ca = ease((t - ps - 1.00) / 0.50)
        chip = chips[i]
        if ca > 0:
            paste_alpha(im, chip, 110, top + 94 - int(6 * (1 - ca)), ca)
        chip_right.append((110 + chip.width, top + 94 + chip.height // 2))
        sa = ease((t - ps - 1.45) / 0.60)
        if sa > 0:
            text_a(im, (112, top + 158), spec, F(FR, 19), MUT, alpha=sa)
    # convergence: a stub from each chip to a right-hand spine, the
    # spine down into the bottom bar, then the bar fades in
    sx = 1140
    cv0 = cs1 - 3.2
    for i, (cxr, cy) in enumerate(chip_right):
        sp = clamp((t - cv0 - 0.25 * i) / 0.50)
        if sp > 0:
            dr.line([cxr + 6, cy,
                     cxr + 6 + (sx - cxr - 6) * ease(sp), cy],
                    fill=GOLD, width=3)
    spp = clamp((t - cv0 - 0.75) / 0.80)
    if spp > 0:
        y0, y1 = chip_right[0][1], 596
        ye = y0 + (y1 - y0) * ease(spp)
        dr.line([sx, y0, sx, ye], fill=GOLD, width=3)
        if spp > 0.9:
            dr.polygon([(sx - 7, 584), (sx + 7, 584), (sx, 596)],
                       fill=GOLD)
    ba = ease((t - (cs1 - 1.1)) / 0.70)
    if ba > 0:
        paste_alpha(im, bar, 110, 596, ba)
    return im


def _checker_img(w, h, cell):
    xs = (np.arange(w) // cell).astype(np.int32)
    ys = (np.arange(h) // cell).astype(np.int32)
    v = ((xs[None, :] + ys[:, None]) % 2).astype(np.uint8) * 255
    return Image.fromarray(np.repeat(v[:, :, None], 3, axis=2),
                           "RGB").convert("RGBA")

def _block(w, h, grey):
    im = Image.new("RGBA", (w, h), (grey, grey, grey, 255))
    ImageDraw.Draw(im).rectangle([0, 0, w - 1, h - 1],
                                 outline=(108, 108, 116), width=2)
    return im

_B1_MIP = None

def _b1_mip_layers():
    global _B1_MIP
    if _B1_MIP is None:
        l0 = _checker_img(232, 152, 29)
        ImageDraw.Draw(l0).rectangle([0, 0, 231, 151],
                                     outline=(108, 108, 116), width=2)
        l0d = l0.copy()
        ImageDraw.Draw(l0d).rectangle([0, 0, 231, 151],
                                      outline=CYAN, width=3)
        _B1_MIP = {
            "l0": l0, "l0d": l0d,
            "l1c": _block(116, 76, 188), "l2c": _block(58, 38, 188),
            "l3c": _block(29, 19, 188),
            "l1w": _block(116, 76, 128), "l2w": _block(58, 38, 128),
            "l3w": _block(29, 19, 128),
            "dec": chip_layer("1 · decode sRGB → linear", F(FB, 21),
                              (26, 26, 34), CYAN, FG),
            "gen": chip_layer("2 · generate mipmaps", F(FB, 21),
                              (26, 26, 34), GOLD, FG),
            "nod": chip_layer("No decode — average the codes", F(FB, 21),
                              (26, 26, 34), RED, FG),
        }
    return _B1_MIP

def _b1_mip_scene(s):
    """Full-frame mipmap scene over the filtering window (s = seconds
    into the window). Correct path (top): the decode chip lands FIRST
    and level 0's caption flips from codes to linear values, THEN the
    mip chain builds level by level, each level averaged from the
    linear values, settling at 188. Wrong path (bottom): no decode —
    the chain averages the encoded codes directly and settles at 128,
    only ~0.21 linear. Both chains then hold their settled state."""
    L = _b1_mip_layers()
    im = Image.new("RGBA", (W, H), BG + (255,))
    text_a(im, (70, 40), "Through an sRGB view — decode to linear FIRST",
           F(FB, 27), FG)
    text_a(im, (70, 384), "Without the decode — mipmaps built from the codes",
           F(FB, 27), FG)

    def chain(y0, lv, caps, times, sw, num, numcol, swcap, res_t):
        # levels 1..3 + result swatch along one row; y0 = level-0 top
        pos = [(370, y0 + 38), (560, y0 + 57), (730, y0 + 66),
               (890, y0 + 38)]
        arr = [(316, y0 + 60, 30), (500, y0 + 64, 24), (640, y0 + 68, 20),
               (800, y0 + 64, 24)]
        for k in range(4):
            ta = ease((s - times[k][0]) / (times[k][1] - times[k][0]))
            if ta <= 0:
                continue
            ax, ay, afs = arr[k]
            text_a(im, (ax, ay), "→", F(FB, afs), MUT, alpha=ta)
            img = (lv + [sw])[k]
            px, py = pos[k]
            paste_alpha(im, img, px, py - int(6 * (1 - ta)), ta)
            if k < 3:
                text_a(im, (px, y0 + 162), caps[k], F(FR, 19), MUT,
                       alpha=ta)
        ra = ease((s - res_t[0]) / (res_t[1] - res_t[0]))
        if ra > 0:
            fnt = F(FB, 30)
            tw = _scratch.textlength(num, font=fnt)
            text_a(im, (pos[3][0] + (116 - tw) / 2, y0 + 60), num, fnt,
                   numcol, alpha=ra)
            text_a(im, (pos[3][0], y0 + 162), swcap, F(FR, 19), MUT,
                   alpha=ra)

    # ---- correct path: decode first, then mips from linear ----
    da = ease((s - 0.4) / 0.6)
    if da > 0:
        paste_alpha(im, L["dec"], 70, 92, da)
    ga = ease((s - 1.9) / 0.6)
    if ga > 0:
        paste_alpha(im, L["gen"], 434, 92, ga)
    im.alpha_composite(L["l0d"] if s >= 1.6 else L["l0"], (70, 150))
    cb = clamp((s - 1.45) / 0.3)
    if cb < 1:
        text_a(im, (70, 312), "Level 0 · codes 0 / 255", F(FR, 19), MUT,
               alpha=1 - cb)
    if cb > 0:
        text_a(im, (70, 312), "Level 0 · linear 0 / 1", F(FR, 19), FG,
               alpha=cb)
    chain(150, [L["l1c"], L["l2c"], L["l3c"]],
          ["level 1 · 0.5", "level 2 · 0.5", "level 3 · 0.5"],
          [(2.4, 3.6), (4.2, 5.2), (5.8, 6.6), (7.2, 8.4)],
          L["l1c"], "188", (16, 16, 16), "0.5 linear, encoded", (7.2, 8.4))
    # ---- wrong path: mips averaged from the encoded codes ----
    na = ease((s - 0.4) / 0.6)
    if na > 0:
        paste_alpha(im, L["nod"], 70, 436, na)
    im.alpha_composite(L["l0"], (70, 494))
    text_a(im, (70, 656), "Level 0 · codes 0 / 255", F(FR, 19), MUT)
    chain(494, [L["l1w"], L["l2w"], L["l3w"]],
          ["level 1 · 128", "level 2 · 128", "level 3 · 128"],
          [(1.6, 2.8), (3.4, 4.4), (5.0, 5.8), (6.4, 7.6)],
          L["l1w"], "128", (245, 245, 245),
          "Only ≈ 0.21 linear — too dark", (6.4, 7.6))
    return im


def b2(t):
    global B1_STATIC, B1_D
    if B1_STATIC is None:
        B1_STATIC = _b1_static()
        B1_D = seg_dur(2)
    im = B1_STATIC.copy()
    dr = ImageDraw.Draw(im)
    # kernel sweep and the checkerboard demo share the filtering window
    # (ASR-anchored, Dec 2, 2026: fitted sentences 10-12 — "That decode
    # is also what makes filtering correct" through "...turn visibly
    # too dark"; the Dec 1, 2026 constants were 83.247 -> 104.095 s)
    a = _b1_anchors()
    u = clamp((t - a["fw0"]) / (a["fw1"] - a["fw0"]))
    ku = 0.06 + ease(u) * 0.88 if u > 0 else 0.06
    # kernel box over texels (rows 3-4)
    tx0, ty0, tw_, th_ = 90, 222, 33, 30
    kx = tx0 + ku * 16 * tw_
    dr.rectangle([kx - tw_, ty0 + 3 * th_, kx + tw_, ty0 + 5 * th_],
                 outline=GOLD, width=4)
    # checkerboard demo: first the cells shrink (minification), then
    # each cell converges to its panel's average — in linear (top,
    # settles at 188) vs on the codes (bottom, settles at 128)
    cell = 36.0 * (4.5 / 36.0) ** ease(clamp(u / 0.45))
    q = ease(clamp((u - 0.45) / 0.55))
    for (py0, mode, avg, numcol) in ((222, "lin", 188, (16, 16, 16)),
                                     (380, "enc", 128, (245, 245, 245))):
        im.alpha_composite(_b1_checker(mode, cell, q), (672, py0 + 8))
        dr = ImageDraw.Draw(im)
        sw = mix(BG, (avg, avg, avg), q)
        dr.rectangle([900, py0 + 8, 1100, py0 + 80], fill=sw)
        if q > 0.03:
            num = str(avg)
            fnt = F(FB, 30)
            nw = _scratch.textlength(num, font=fnt)
            text_a(im, (1000 - nw / 2, py0 + 26), num, fnt,
                   mix(sw, numcol, q), alpha=q)
        dr.rectangle([672, py0 + 8, 852, py0 + 80],
                     outline=(108, 108, 116), width=2)
        dr.rectangle([900, py0 + 8, 1100, py0 + 80],
                     outline=(108, 108, 116), width=2)
    # full-frame mipmap scene over the filtering window (fades in/out
    # over 0.6 s at both ends; the composite underneath keeps its
    # converged end state, which the scene hands back to)
    fw0, fw1 = a["fw0"], a["fw1"]
    if fw0 - 0.6 <= t <= fw1 + 0.6:
        sa = clamp((t - (fw0 - 0.6)) / 0.6) * clamp(((fw1 + 0.6) - t) / 0.6)
        if sa >= 0.999:
            im = _b1_mip_scene(t - fw0)
        elif sa > 0:
            im = Image.blend(im, _b1_mip_scene(t - fw0), ease(sa))
    # API opening sequence over the composite (crossfades out into it
    # over the last 0.8 s before seq_end)
    seq_end = a["s3e"] + 0.9
    if t < seq_end:
        seq = _b1_api_seq(t)
        if t > seq_end - 0.8:
            im = Image.blend(seq, im, ease((t - (seq_end - 0.8)) / 0.8))
        else:
            im = seq
    return im


# ============================== BEAT 3 (was Ep7's beat 6) =======
# sRGB framebuffer / swapchain with linear blending: a translucent
# fragment fading in and out over a gradient in a slow loop, blended
# in linear (correct) vs in gamma space (too dark + fringe), both
# panels in sync so the blends compare at the same alpha at every
# instant, and the decode -> blend -> encode write path lighting up
# step by step on the right. (Dec 1, 2026 redesign at the owner's
# direction — the original one-shot slide-in read as static.)
# Dec 1, 2026 views correction: the render-target panel now states
# the general rule (images created plain, rendered through an sRGB
# view in all three APIs — no Direct3D-only callout), the pipeline
# heading reads "through an sRGB view", and a footer line carries
# the compute point (no view -> no conversion).

def _enc3(c):
    return tuple(srgb_enc(v) for v in c)

def _dec3(c):
    return tuple(srgb_dec(v) for v in c)

def _mix3(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))

def _srgb_dec_np(v):
    return np.where(v <= 0.04045, v / 12.92,
                    ((v + 0.055) / 1.055) ** 2.4)

def _srgb_enc_np(l):
    return np.where(l <= 0.0031308, l * 12.92,
                    1.055 * np.power(np.clip(l, 0.0, None), 1 / 2.4) - 0.055)

B2_BG = None
B2_ARR = None
B2_D = None
B2_VALS = None
B2_W = None
B2_F = None
# Overlap geometry (Dec 5, 2026, owner): the fragment starts near the
# left edge of the bar and its coverage feathers in across a broad
# 300 px zone, instead of meeting the stored colour at a hard seam
# (ox0 was 190, the fringe a 16 px hairline).
B2_OX0, B2_OX1, B2_FEATHER = 64, 530, 300

_B3_ACT = None

def _b3_active(t):
    """Which write-path step is highlighted at time t — synced to the
    narration (Dec 5, 2026: the old free-running 7 s cycle stepped
    through the boxes on its own clock and confused more than it
    explained). The beat's write-path sentence ("When a translucent
    fragment lands on the target, the GPU decodes the stored pixel
    back to linear, blends it with the incoming color, and re-encodes
    the result on store") walks the four steps in order; the ASR word
    onsets in timings.json place them: Stored from the sentence
    start, then Decode / Blend / Encode at "decodes" / "blends" /
    "re-encodes". Outside that sentence nothing is highlighted; if
    the timing data is unavailable the highlight stays OFF (static
    outlines) rather than free-running."""
    global _B3_ACT
    if _B3_ACT is None:
        _B3_ACT = False
        try:
            import panels as _p
            disp = _p.split_sentences(_p.DISPLAY[2])
            si = next(i for i, s in enumerate(disp)
                      if s.startswith("When a translucent fragment"))
            tj = json.load(open(os.path.join(HERE, "timings.json")))
            sent = tj["beats"][2]["sentences"][si]
            words = disp[si].replace(",", " ").replace(".", " ").split()
            ws = sent["word_starts"]
            if len(ws) == len(words):
                _B3_ACT = (sent["start"], ws[words.index("decodes")],
                           ws[words.index("blends")],
                           ws[words.index("re-encodes")], sent["end"])
        except Exception:
            _B3_ACT = False
    if not _B3_ACT:
        return -1
    s0, dec, ble, enc, s1 = _B3_ACT
    if t < s0 or t >= s1:
        return -1
    if t < dec:
        return 0
    if t < ble:
        return 1
    if t < enc:
        return 2
    return 3

def _b2_bg_panel():
    """Background strip (encoded colours) for the overlap demos: a
    bright gradient across the full panel (the framebuffer)."""
    w, h = 530, 96
    arr = np.zeros((h, w, 3), dtype=np.float32)
    c0 = np.array([0.62, 0.70, 0.86], dtype=np.float32)
    c1 = np.array([0.92, 0.84, 0.66], dtype=np.float32)
    for x in range(w):
        arr[:, x, :] = c0 * (1 - x / (w - 1)) + c1 * (x / (w - 1))
    return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8),
                           "RGB").convert("RGBA")

def b3(t):
    global B2_BG, B2_ARR, B2_D, B2_VALS, B2_W, B2_F
    if B2_BG is None:
        B2_BG = _b2_bg_panel()
        B2_ARR = np.asarray(B2_BG.convert("RGB"),
                            dtype=np.float32) / 255.0
        B2_D = seg_dur(3)
        stored = 0.74
        lin = srgb_dec(stored)
        blend = 0.5 * lin + 0.5 * 0.20
        B2_VALS = (stored, lin, blend, srgb_enc(blend))
        ramp = np.clip(np.arange(B2_OX1 - B2_OX0, dtype=np.float32)
                       / B2_FEATHER, 0.0, 1.0)
        B2_W = ramp * ramp * (3 - 2 * ramp)   # smoothstep coverage
        B2_F = 1.0 - ramp                     # fringe falloff
    im = Image.new("RGBA", (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    # The translucent fragment fades in and out over the background in
    # a slow loop (alpha 0 -> 0.60 -> 0, 5 s cycle), IDENTICAL in both
    # panels, so the two blends can be compared at the same alpha at
    # every instant: the linear panel stays clean, the gamma-space
    # panel visibly darkens across the feather zone and grows a dark
    # fringe band where the fragment meets the uncovered background.
    # (Dec 1, 2026 redesign — the original one-shot slide-in read as
    # static and the panels looked identical. Dec 5, 2026: overlap
    # widened + feathered per B2_OX0/B2_FEATHER above.)
    frag = np.array([0.92, 0.35, 0.22], dtype=np.float32)
    frag_lin = _srgb_dec_np(frag)
    amax = 0.60
    a = amax * (0.5 - 0.5 * math.cos(2 * math.pi * t / 5.0))
    ox0, ox1 = B2_OX0, B2_OX1         # overlap region, panel coords
    for (py0, title, linear) in (
            (196, "Blended in linear — correct", True),
            (368, "Blended in gamma space — too dark, with a fringe", False)):
        text_a(im, (90, py0), title, F(FB, 23), FG)
        if linear:
            # one alpha readout for both panels (they are in sync);
            # the gamma panel's long title leaves no room for its own
            lab = f"α {a:.2f}"
            lw = _scratch.textlength(lab, font=F(FR, 18))
            text_a(im, (620 - lw, py0 + 4), lab, F(FR, 18), MUT)
        out = B2_ARR.copy()
        reg = B2_ARR[:, ox0:ox1, :]
        aw = (a * B2_W)[None, :, None]   # feathered coverage per column
        if linear:
            out[:, ox0:ox1, :] = _srgb_enc_np(
                _srgb_dec_np(reg) * (1 - aw) + frag_lin * aw)
        else:
            bl = reg * (1 - aw) + frag * aw
            # the fringe: a broad dark band across the feather zone,
            # where the fragment meets the uncovered background,
            # deepening with alpha and falling off across the zone
            # (was a flat 16 px hairline before Dec 5, 2026)
            bl *= (1.0 - 0.60 * (a / amax) * B2_F)[None, :, None]
            out[:, ox0:ox1, :] = bl
        panel = Image.fromarray(
            np.clip(np.round(out * 255), 0, 255).astype(np.uint8),
            "RGB").convert("RGBA")
        pd = ImageDraw.Draw(panel)
        pd.rectangle([ox0, 0, ox1 - 1, 95], outline=GOLD, width=3)
        im.alpha_composite(panel, (90, py0 + 34))
        dr = ImageDraw.Draw(im)
    # ---- write-path pipeline (right) ----
    px0, py0 = 660, 196
    text_a(im, (px0, py0), "Every write through an sRGB view:", F(FB, 23), FG)
    stored, lin, blend, outv = B2_VALS
    steps = [f"Stored pixel — sRGB {stored:.2f}",
             f"Decode → linear {lin:.2f}",
             "Blend with the fragment — in linear",
             f"Encode → store sRGB {outv:.2f}"]
    active = _b3_active(t)   # narration-synced (Dec 5, 2026)
    by = py0 + 40
    for i, s in enumerate(steps):
        col = GOLD if i == active else (108, 108, 116)
        dr.rounded_rectangle([px0 + 20, by, px0 + 510, by + 52], 12,
                             fill=(22, 22, 28), outline=col,
                             width=4 if i == active else 2)
        text_a(im, (px0 + 42, by + 13), s, F(FB, 22), FG)
        if i < 3:
            ay = by + 56
            dr.line([px0 + 265, ay, px0 + 265, ay + 16], fill=GOLD, width=4)
            dr.polygon([(px0 + 258, ay + 14), (px0 + 272, ay + 14),
                        (px0 + 265, ay + 24)], fill=GOLD)
        by += 80
    # ---- bottom panels ----
    for (rx0, title, l1, l2) in (
            (90, "Swapchains & targets", "Created plain in every API —",
             "rendered through an sRGB view"),
            (660, "MSAA resolve", "Averages in linear too, on an sRGB view —",
             "edges against bright backgrounds stay clean")):
        dr.rounded_rectangle([rx0, 540, rx0 + 530, 652], 14,
                             fill=(22, 22, 28), outline=(108, 108, 116), width=2)
        text_a(im, (rx0 + 22, 556), title, F(FB, 24), FG)
        text_a(im, (rx0 + 22, 592), l1, F(FR, 20), MUT)
        text_a(im, (rx0 + 22, 618), l2, F(FR, 20), MUT)
    # ---- compute footer (Dec 1, 2026 views correction) ----
    foot = "Compute: no view → no conversion — encode by hand, or hand off to an sRGB view pass"
    fw = _scratch.textlength(foot, font=F(FR, 19))
    text_a(im, ((W - fw) / 2, 668), foot, F(FR, 19), MUT)
    return im


if __name__ == "__main__":
    render(1, b1)
    render(2, b2)
    render(3, b3)
    print("ALL CLIPS DONE")
