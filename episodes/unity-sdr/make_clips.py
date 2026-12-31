"""Animated clips for the Unity SDR episode — What is SDR in Unity? (1280x720).

Created Dec 30, 2026, with the episode (Ep168, Color in Software
appendix). Four beats rendered at FULL segment length (no looping in
the build), 30 fps true unique frames, timed from the ASR sentence
anchors in timings.json when it exists (word-share estimates before
recording).

The demos are computed, not drawn. One synthetic texture (a stored,
gamma-encoded scene: gradient, sun disc, lamp disc) is carried
through the actual sRGB decode/encode pair (the piecewise sRGB
transfer function, applied per pixel in numpy):

  beat 1 — the SAME stored values rendered two ways: lights added
    and blended in linear space (decode, add, re-encode) versus in
    gamma space (add the stored codes directly). A schematic
    project-settings card (labeled Diagram, never a fake screenshot)
    carries the Color Space switch; as the switch flips, the scene
    behind it crossfades between the two computed renderings.
  beat 2 — two overlapping light discs composited in gamma space
    versus linear space, pixel by pixel, plus a light-doubling
    readout whose bar lengths and numbers come out of the same
    transfer functions (doubling in linear lands mid-scale;
    doubling the stored code clips).
  beat 3 — a schematic texture-import card (labeled Diagram) with
    the sRGB (Color Texture) checkbox, and three computed chips:
    a color texture decoded by the sampler, a normal map (computed
    from a height field) passed through raw, and the same normal
    map mis-flagged — run through the decode it should never see,
    its colors visibly wrong.
  beat 4 — the return trip: a linear floating-point gradient
    (values to 4.0) held in a buffer box, a tonemapping chip
    (Neutral / ACES, option level only), and the screen image
    computed from the buffer by a single roll-off + encode at the
    edge — the conversion happens once, at the end.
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


TAIL_PAD = {1: 0.1, 2: 0.22, 3: 0.24}  # placeholder; mirrors panels.TAIL_PAD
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
    """Sentence-start times (fitted seconds) for beat idx (1-based).
    ASR anchors from timings.json when it exists; before recording,
    a word-share estimate over a nominal speaking rate, so the module
    imports and renders cleanly with no timings file present."""
    if idx not in _ANCH:
        tj_path = os.path.join(HERE, "timings.json")
        if os.path.exists(tj_path):
            tj = json.load(open(tj_path))
            _ANCH[idx] = [s["start"] for s in tj["beats"][idx - 1]["sentences"]]
        else:
            import panels
            sents = panels.split_sentences(panels.DISPLAY[idx - 1])
            tot = sum(len(s.split()) for s in sents)
            out, t0 = [], 0.0
            for s in sents:
                out.append(t0)
                t0 += len(s.split()) / 2.6  # ~156 wpm nominal
            _ANCH[idx] = out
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

def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)

def outline_box(dr, box, edge=EDGE, r=14, width=2):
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

def to_img(arr):
    return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")

def paste(im, arr, box):
    sub = to_img(arr).resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS)
    im.alpha_composite(sub, (box[0], box[1]))

def label(im, x, y, s, alpha=1.0, size=21, col=None, bold=True, anchor="mm"):
    text_a(im, (x, y), s, _fit_font(bold, size, s, 560), col or FG, alpha, anchor=anchor)

def base():
    return Image.new("RGBA", (W, H), BG + (255,))


# ==================================================================
# The sRGB transfer pair — the actual decode/encode the episode is
# about, applied per pixel. Everything below is computed with these.
# ==================================================================
def srgb_to_linear(c):
    c = np.asarray(c, dtype=np.float32)
    return np.where(c <= 0.04045, c / 12.92,
                    ((c + 0.055) / 1.055) ** 2.4).astype(np.float32)

def linear_to_srgb(c):
    c = np.clip(np.asarray(c, dtype=np.float32), 0.0, None)
    return np.where(c <= 0.0031308, c * 12.92,
                    1.055 * c ** (1 / 2.4) - 0.055).astype(np.float32)


# ==================================================================
# The shared test scene (stored, gamma-encoded values, float 0..1):
# a dusk gradient, a bright sun disc, a warm lamp disc. LIGHTS are
# the two discs' glow, kept separate so each workflow adds them in
# its own space.
# ==================================================================
def _make_scene():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = (yy / H)[..., None]
    stops = [(0.0, (0.16, 0.22, 0.38)), (0.55, (0.45, 0.30, 0.42)),
             (0.78, (0.72, 0.42, 0.30)), (1.0, (0.20, 0.14, 0.16))]
    tex = np.zeros((H, W, 3), np.float32)
    for (v0, c0), (v1, c1) in zip(stops, stops[1:]):
        m = (v >= v0) & (v <= v1)
        u = np.clip((v - v0) / max(v1 - v0, 1e-6), 0, 1)
        for ch in range(3):
            tex[..., ch] = np.where(m[..., 0],
                                    c0[ch] + (c1[ch] - c0[ch]) * u[..., 0],
                                    tex[..., ch])
    # rooftops silhouette along the bottom
    roof = (yy > 0.80 * H + 26 * np.sin(xx / 97.0)) & (yy > 0.86 * H - 30 * np.cos(xx / 61.0))
    tex[roof] = (0.07, 0.07, 0.10)
    d2 = ((xx - 0.72 * W) / (0.16 * W)) ** 2 + ((yy - 0.30 * H) / (0.16 * H)) ** 2
    sun = np.clip(1.0 - d2, 0, 1)
    tex = tex * (1 - sun[..., None] * 0.9) \
        + np.array([0.98, 0.80, 0.52], np.float32) * (sun[..., None] * 0.9)
    return tex.astype(np.float32)

TEX = _make_scene()

def _glow_field():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.zeros((H, W, 3), np.float32)
    for cx, cy, r, col, amp in ((0.72, 0.30, 0.34, (1.0, 0.78, 0.45), 0.55),
                                (0.24, 0.62, 0.20, (1.0, 0.62, 0.30), 0.50)):
        d2 = ((xx - cx * W) / (r * W)) ** 2 + ((yy - cy * H) / (r * H)) ** 2
        fall = np.clip(1.0 - d2, 0, 1) ** 2
        g += np.array(col, np.float32) * (fall * amp)[..., None]
    return g

GLOW_ENC = _glow_field()          # glow as stored codes (gamma path)
GLOW_LIN = srgb_to_linear(_glow_field())  # the same glow as light

def render_gamma():
    """Gamma workflow: values used as stored; the glow is added to
    the stored codes and the result clips — blending in the
    nonlinear space."""
    return np.clip(TEX + GLOW_ENC, 0, 1)

def render_linear():
    """Linear workflow: decode, add the glow as light, re-encode
    once for display."""
    lin = srgb_to_linear(TEX) + GLOW_LIN
    return linear_to_srgb(lin)

SCENE_GAMMA = render_gamma()
SCENE_LINEAR = render_linear()


# ==================================================================
# BEAT 1 — The Most Consequential Switch in Unity
# Schematic settings card (Diagram) over the scene; the switch flip
# crossfades the scene between its two computed renderings.
# ==================================================================
def _settings_card(im, dr, flip, alpha):
    box = (330, 118, 950, 470)
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    text_a(im, (box[0] + 28, box[1] + 30), "Project Settings",
           _fit_font(True, 27, "Project Settings", 380), FG, alpha, anchor="lm")
    text_a(im, (box[2] - 28, box[1] + 30), "Diagram",
           _fit_font(False, 18, "Diagram", 120), MUT, alpha, anchor="rm")
    text_a(im, (cx, box[1] + 76),
           "Player  >  Other Settings  >  Rendering",
           _fit_font(False, 21, "Player  >  Other Settings  >  Rendering", 560),
           MUT, alpha, anchor="mm")
    dr.line((box[0] + 24, box[1] + 102, box[2] - 24, box[1] + 102),
            fill=mix(BG, EDGE, alpha), width=2)
    text_a(im, (box[0] + 28, box[1] + 138), "Color Space",
           _fit_font(True, 25, "Color Space", 300), FG, alpha, anchor="lm")
    # two-position switch: Gamma | Linear
    sx0, sy0, sx1, sy1 = 470, 268, 810, 340
    dr.rounded_rectangle((sx0, sy0, sx1, sy1), 36,
                         fill=mix(BG, (30, 30, 40), alpha),
                         outline=mix(BG, EDGE, alpha), width=2)
    kw = (sx1 - sx0) / 2
    kx = sx0 + flip * kw
    dr.rounded_rectangle((kx + 5, sy0 + 5, kx + kw - 5, sy1 - 5), 30,
                         fill=mix(BG, GOLD if flip > 0.5 else CYAN, alpha))
    text_a(im, (sx0 + kw / 2, (sy0 + sy1) / 2), "Gamma",
           FB(25), FG if flip <= 0.5 else MUT, alpha, anchor="mm")
    text_a(im, (sx0 + kw * 1.5, (sy0 + sy1) / 2), "Linear",
           FB(25), (20, 20, 26) if flip > 0.5 else MUT, alpha, anchor="mm")
    mode = "Linear" if flip > 0.5 else "Gamma"
    text_a(im, (cx, box[3] - 42),
           f"the whole project renders in {mode}",
           _fit_font(False, 21, "the whole project renders in Linear", 560),
           GOLD if flip > 0.5 else CYAN, alpha, anchor="mm")

def beat1(t):
    a = anchors(1)
    im = base()
    if t < a[2]:
        paste(im, SCENE_GAMMA * 0.9, (0, 0, W, H))
        dr = ImageDraw.Draw(im)
        _settings_card(im, dr, 0.0, ease_out(t / 1.2))
    elif t < a[4]:
        flip = ease((t - a[2]) / max(a[4] - a[2], 0.5))
        scene = SCENE_GAMMA * (1 - flip) + SCENE_LINEAR * flip
        paste(im, scene, (0, 0, W, H))
        dr = ImageDraw.Draw(im)
        _settings_card(im, dr, flip, 1.0)
    elif t < a[5]:
        flip = 1.0 - ease((t - a[4]) / 1.0) + ease((t - a[4] - 1.4) / 1.0) if t > a[4] + 1.4 else 1.0 - ease((t - a[4]) / 1.0)
        flip = clamp(flip)
        scene = SCENE_GAMMA * (1 - flip) + SCENE_LINEAR * flip
        paste(im, scene, (0, 0, W, H))
        dr = ImageDraw.Draw(im)
        _settings_card(im, dr, flip, 1.0)
    else:
        paste(im, SCENE_LINEAR, (0, 0, W, H))
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "One switch. Every texture, every light, every blend.",
               FB(30), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 2 — What the Switch Changes
# Overlapping discs composited in gamma vs linear (pixel-level),
# then the light-doubling readout from the same transfer pair.
# ==================================================================
PW2, PH2 = 530, 400
_yy2, _xx2 = np.mgrid[0:PH2, 0:PW2].astype(np.float32)
_BACK2 = np.zeros((PH2, PW2, 3), np.float32); _BACK2[:] = (0.10, 0.11, 0.15)

def _disc(cx, cy, r, col):
    d = np.sqrt((_xx2 - cx) ** 2 + (_yy2 - cy) ** 2)
    a = np.clip((r - d) / 26.0 + 0.5, 0, 1) * 0.78
    return a.astype(np.float32), np.array(col, np.float32)

_A1, _C1 = _disc(195, 200, 128, (0.98, 0.55, 0.16))   # warm disc, encoded
_A2, _C2 = _disc(335, 200, 128, (0.20, 0.62, 0.98))   # cool disc, encoded

def _blend_panel(linear):
    if linear:
        out = srgb_to_linear(_BACK2)
        for a, c in ((_A1, _C1), (_A2, _C2)):
            out = srgb_to_linear(c) * a[..., None] + out * (1 - a[..., None])
        return linear_to_srgb(out)
    out = _BACK2.copy()
    for a, c in ((_A1, _C1), (_A2, _C2)):
        out = c * a[..., None] + out * (1 - a[..., None])
    return out

PANEL_GAMMA = _blend_panel(False)
PANEL_LINEAR = _blend_panel(True)

def beat2(t):
    a = anchors(2)
    im = base(); dr = ImageDraw.Draw(im)
    if t < a[3]:
        g = hdr_gate(t)
        paste(im, PANEL_GAMMA, (70, 140, 70 + PW2, 140 + PH2))
        paste(im, PANEL_LINEAR, (680, 140, 680 + PW2, 140 + PH2))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 140, 70 + PW2, 140 + PH2))
        outline_box(dr, (680, 140, 680 + PW2, 140 + PH2))
        label(im, 70 + PW2 // 2, 576, "Gamma — Blended as Stored", g)
        label(im, 680 + PW2 // 2, 576, "Linear — Blended as Light", g)
        text_a(im, (W / 2, 640),
               "the overlap is computed both ways, from the same two discs",
               FR(22), MUT, g, anchor="mm")
    elif t < a[6]:
        # light-doubling readout: numbers out of the transfer pair
        lin0 = 0.25
        enc0 = float(linear_to_srgb(np.float32(lin0)))
        enc1 = float(linear_to_srgb(np.float32(lin0 * 2)))
        naive = enc0 * 2  # doubling the stored code instead — clips
        u = ease_out((t - a[3]) / 0.9)
        rows = [("Light, in Linear", lin0, lin0 * 2, 0.5, GREEN,
                 f"{lin0:.2f}  >  {lin0 * 2:.2f}   exact"),
                ("Stored Code, Doubled", enc0, naive, 1.0, RED,
                 f"{enc0:.2f}  >  {naive:.2f}   clipped at 1.00"),
                ("The Same Doubling, Encoded", enc0, enc1, 0.5, CYAN,
                 f"{enc0:.2f}  >  {enc1:.2f}   where light doubling lands")]
        text_a(im, (W / 2, 148), "Doubling the Light",
               FB(32), FG, hdr_gate(t, 0.3), anchor="mm")
        for i, (name, v0, v1, scale, col, note) in enumerate(rows):
            y = 226 + i * 148
            text_a(im, (90, y), name, _fit_font(True, 23, name, 330), FG, 1.0, anchor="lm")
            bx0, bx1 = 440, 1010
            dr.rounded_rectangle((bx0, y - 20, bx1, y + 20), 10,
                                 fill=(30, 30, 40), outline=EDGE, width=2)
            wdt = (bx1 - bx0) * clamp(v1 / scale) * u
            dr.rounded_rectangle((bx0, y - 20, bx0 + max(wdt, 8), y + 20), 10, fill=col)
            text_a(im, (1030, y), note, _fit_font(False, 21, note, 240), MUT, 1.0, anchor="lm")
        text_a(im, (W / 2, 668),
               "in linear space the arithmetic is honest: twice the light is twice the value",
               FR(22), MUT, 1.0, anchor="mm")
    else:
        paste(im, PANEL_GAMMA, (70, 140, 70 + PW2, 140 + PH2))
        paste(im, PANEL_LINEAR, (680, 140, 680 + PW2, 140 + PH2))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (70, 140, 70 + PW2, 140 + PH2), edge=RED)
        outline_box(dr, (680, 140, 680 + PW2, 140 + PH2), edge=GREEN)
        label(im, 70 + PW2 // 2, 576, "Gamma — Values as Stored", 1.0)
        label(im, 680 + PW2 // 2, 576, "Linear — Values as Light", 1.0)
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Same scene. Different space. Different picture.",
               FB(30), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 3 — The Checkbox That Guards the Door
# Schematic import card (Diagram) + three computed texture chips.
# ==================================================================
def _photo_chip(n=220):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    img = np.zeros((n, n, 3), np.float32)
    img[..., 0] = 0.35 + 0.55 * (xx / n)
    img[..., 1] = 0.30 + 0.45 * (yy / n)
    img[..., 2] = 0.75 - 0.45 * (xx / n)
    d2 = ((xx - 0.68 * n) / (0.30 * n)) ** 2 + ((yy - 0.32 * n) / (0.30 * n)) ** 2
    glow = np.clip(1 - d2, 0, 1) ** 1.5
    img = img * (1 - glow[..., None] * 0.8) \
        + np.array([1.0, 0.85, 0.55], np.float32) * (glow[..., None] * 0.8)
    return img.astype(np.float32)

def _normal_chip(n=220):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    hgt = np.sin(xx / n * 5.0) * np.cos(yy / n * 4.0) \
        + 0.6 * np.sin((xx + yy) / n * 7.0)
    gx = np.gradient(hgt, axis=1); gy = np.gradient(hgt, axis=0)
    nx, ny, nz = -gx * 2.2, gy * 2.2, np.ones_like(hgt)
    ln = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
    return np.stack([nx / ln * 0.5 + 0.5, ny / ln * 0.5 + 0.5,
                     nz / ln * 0.5 + 0.5], axis=-1).astype(np.float32)

PHOTO = _photo_chip()
NORMAL = _normal_chip()
PHOTO_DECODED = linear_to_srgb(srgb_to_linear(PHOTO))  # identity check path
PHOTO_LINEAR_VIEW = srgb_to_linear(PHOTO)              # working values, shown raw
NORMAL_WRONG = linear_to_srgb(NORMAL)  # data run through the display encode view
NORMAL_DECODED = srgb_to_linear(NORMAL)  # what a mis-flag does at sampling

def beat3(t):
    a = anchors(3)
    im = base(); dr = ImageDraw.Draw(im)
    # import card across the top
    card = (140, 104, 1140, 300)
    u = ease_out(t / 1.0)
    panel_box(dr, card, fill=mix(BG, PANEL, u), edge=mix(BG, EDGE, u))
    text_a(im, (card[0] + 28, card[1] + 32), "Texture Import Settings",
           _fit_font(True, 26, "Texture Import Settings", 460), FG, u, anchor="lm")
    text_a(im, (card[2] - 28, card[1] + 32), "Diagram",
           _fit_font(False, 18, "Diagram", 120), MUT, u, anchor="rm")
    # the checkbox row
    bx, by = card[0] + 30, card[1] + 92
    checked = t >= a[1]
    dr.rounded_rectangle((bx, by, bx + 40, by + 40), 8,
                         fill=mix(BG, (30, 30, 40), u),
                         outline=mix(BG, GOLD if checked else EDGE, u), width=3)
    if checked:
        dr.line((bx + 8, by + 21, bx + 17, by + 30), fill=GREEN, width=5)
        dr.line((bx + 17, by + 30, bx + 33, by + 9), fill=GREEN, width=5)
    text_a(im, (bx + 58, by + 20), "sRGB (Color Texture)",
           _fit_font(True, 26, "sRGB (Color Texture)", 430), FG, u, anchor="lm")
    text_a(im, (card[0] + 30, card[3] - 34),
           "checked: the sampler decodes  ·  clear: values pass through raw",
           _fit_font(False, 20, "checked: the sampler decodes  ·  clear: values pass through raw", 900),
           MUT, u * hdr_gate(t, 0.3), anchor="lm")
    # three chips
    chips = [("Color Texture", PHOTO, PHOTO_LINEAR_VIEW, "Decoded to Linear", CYAN),
             ("Normal Map — Data", NORMAL, NORMAL, "Bypassed — Raw", GREEN),
             ("Normal Map, Mis-Flagged", NORMAL, NORMAL_DECODED, "Decoded — Wrong", RED)]
    for i, (name, before, after, verdict, col) in enumerate(chips):
        x0 = 70 + i * 400
        show_after = t >= a[3] if i == 0 else (t >= a[5] if i == 1 else t >= a[7])
        arr = after if show_after else before
        paste(im, arr, (x0, 356, x0 + 330, 560))
        dr = ImageDraw.Draw(im)
        outline_box(dr, (x0, 356, x0 + 330, 560), edge=col if show_after else EDGE)
        if t < a[9]:
            label(im, x0 + 165, 592, name, 1.0, 20)
            if show_after:
                label(im, x0 + 165, 626, verdict, 1.0, 19, col=col)
    if t >= a[9]:
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Color is converted. Data is not.",
               FB(30), FG, 1.0, anchor="mm")
    return im


# ==================================================================
# BEAT 4 — The Return Trip
# Linear float buffer -> tonemapping chip -> sRGB screen; the
# screen image is computed from the buffer by one roll-off + encode.
# ==================================================================
def _float_gradient(n=300, hgt=150):
    x = np.linspace(0, 1, n, dtype=np.float32)
    vals = (x ** 1.6) * 4.0  # scene-linear values, 0..4
    img = np.repeat(vals[None, :, None], hgt, axis=0)
    img = np.concatenate([img * 0.82, img * 0.88, img], axis=2)
    return img.astype(np.float32), vals

FLOATBUF, FLOATVALS = _float_gradient()
SCREEN = linear_to_srgb(FLOATBUF / (1.0 + FLOATBUF))  # one roll-off, one encode
BUFFER_VIEW = linear_to_srgb(np.clip(FLOATBUF, 0, 1))  # clipped view: what NOT holding float costs

def beat4(t):
    a = anchors(4)
    im = base(); dr = ImageDraw.Draw(im)
    boxes = [(56, 226, 396, 470), (470, 226, 810, 470), (884, 226, 1224, 470)]
    # buffer
    paste(im, BUFFER_VIEW if t < a[1] else linear_to_srgb(FLOATBUF / 4.0),
          (boxes[0][0] + 16, boxes[0][1] + 58, boxes[0][2] - 16, boxes[0][3] - 58))
    dr.rounded_rectangle(boxes[0], 14, outline=EDGE, width=2)
    label(im, 226, boxes[0][1] + 28, "Linear Float Buffer", 1.0, 21, col=CYAN)
    vals = "  ·  ".join(f"{v:.2f}" for v in (0.18, 0.73, 1.00, 2.60, 4.00))
    text_a(im, (226, boxes[0][3] - 26), vals,
           _fit_font(False, 18, vals, 320), MUT, 1.0, anchor="mm")
    # tonemapping chip
    panel_box(dr, boxes[1])
    label(im, 640, boxes[1][1] + 30, "Tonemapping", 1.0, 22, col=GOLD)
    for i, opt in enumerate(("Neutral", "ACES")):
        y0 = boxes[1][1] + 78 + i * 62
        dr.rounded_rectangle((boxes[1][0] + 42, y0, boxes[1][2] - 42, y0 + 46), 10,
                             fill=(30, 30, 40), outline=GOLD if t >= a[2] else EDGE, width=2)
        text_a(im, (640, y0 + 23), opt, FB(22), FG, 1.0, anchor="mm")
    text_a(im, (640, boxes[1][3] - 28), "named options — one curve",
           _fit_font(False, 18, "named options — one curve", 300), MUT, 1.0, anchor="mm")
    # screen
    if t >= a[3]:
        paste(im, SCREEN, (boxes[2][0] + 16, boxes[2][1] + 58,
                           boxes[2][2] - 16, boxes[2][3] - 58))
    dr.rounded_rectangle(boxes[2], 14, outline=EDGE, width=2)
    label(im, 1054, boxes[2][1] + 28, "sRGB Screen", 1.0, 21, col=GREEN)
    text_a(im, (1054, boxes[2][3] - 26), "converted once, at the edge",
           _fit_font(False, 18, "converted once, at the edge", 320), MUT,
           1.0 if t >= a[3] else 0.3, anchor="mm")
    # arrows with a travelling pulse
    for (x0, x1) in ((404, 462), (818, 876)):
        arrow(dr, (x0, 348), (x1, 348), fill=MUT)
        if t >= a[1]:
            px = x0 + (x1 - x0) * ((t * 0.45) % 1.0)
            dr.ellipse((px - 6, 342, px + 6, 354), fill=GOLD)
    text_a(im, (W / 2, 150), "The Return Trip",
           FB(34), FG, hdr_gate(t), anchor="mm")
    if t >= a[4]:
        _paste_band(im, 1.0)
        text_a(im, (W / 2, 596), "Decode in. Work in linear. Convert once, at the end.",
               FB(29), FG, 1.0, anchor="mm")
    return im


if __name__ == "__main__":
    render(1, beat1)
    render(2, beat2)
    render(3, beat3)
    render(4, beat4)
    print("UNITY-SDR CLIPS DONE")
