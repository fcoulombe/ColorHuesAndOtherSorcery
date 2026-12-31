"""Animated clips for the Lens Coating episode — What is a Lens Coating? (1280x720).

Dec 27, 2026 — 3D UPGRADE (owner direction): the flat 2D programmatic
scene graphics and the generated bloom plates are replaced by a
genuine numpy 3D renderer in the series' current register (the
Dec 26-27 Light / Optics reworks are the bar): a perspective camera,
glass elements ray-traced per pixel (two spherical surfaces, Snell
refraction computed at entry and exit, per-channel dispersion), and —
the physics of this episode — thin-film interference reflectance
computed from the actual film stack (characteristic-matrix method,
per wavelength and incidence angle, tabulated into RGB LUTs):

  bare glass            -> Fresnel, ~4.3% at normal incidence
  single MgF2 layer     -> 99.6 nm (quarter-wave at 550 nm), ~1.3%
  multicoat stack       -> MgF2 / high-index / mid-index stack
                           (QHQ design), a few tenths of a percent
                           with a magenta residual — the sheen

The reflected beam on every element is the scene radiance sampled
along the computed reflection direction, weighted by that stack's
LUT, so an uncoated element throws a strong mirror ghost and veiling
glare on the sensor plane while the coated element's reflection
interferes with itself and dies; as the camera / viewing angle
sweeps, the multicoat residual sweeps magenta -> green -> amber
exactly as the LUT's spectral balance shifts. Layer stepping
(bare -> single -> multi) is shown on the same 3D element, with the
reflected / transmitted split taken from the render's own LUTs.

  Beat 1 — OPENING: a hero element under a bright source, its mirror
  glare melting away as the invisible film lands on it (the stack
  mix sweeps bare -> single across the opening); then the tax
  ladder over a dimmed element; then a 3-element barrel whose stolen
  light bounces between surfaces onto the sensor — flare wash and
  ghost copies.
  Beat 2 — the same element, coated: incident ray, the film-front
  and glass-beneath reflections drawn from the surface geometry,
  the cancellation waves, the transmitted ray going through strong.
  Beat 3 — the stack builds on the element (single -> multi at the
  narration's turn), the spectrum diagram over it; then the element
  tilts under a lamp and the computed residual sheen blooms across
  its face.
  Beat 4 — a 7-element 3D barrel, surfaces spent freely, rays
  threading every element; then the moth's eye: a 3D forest of
  sub-wavelength cones on a glass slab, almost nothing bouncing.

HARD PRESERVATION (Dec 27, 2026): narration, audio, subtitle text
and timings are NOT touched — visuals only. Every on-screen text
element (headlines, bands, chips, labels) keeps its exact wording,
timing windows, positions and gating from the previous version —
hdr_gate()/HDR_CLEAR = 3.0 header-pill gating, end-gated caption
bands, one owner per bottom baseline (y 585-640), the shrink-to-fit
_chip/_fit_font helpers — preserved verbatim in the overlay code
below; only the scene graphics underneath changed. Beat durations
are driven by the existing audio/timings exactly as before.

Frames: scene rendered at half resolution in HDR, tone-mapped and
upscaled; text drawn at full 1280x720. Clips are streamed to ffmpeg
(rawvideo pipe) at native 30 fps, FULL segment length per beat, so
the build never loops them. PIL + numpy + stdlib only (the Mac
build runs this unchanged).

Dec 28, 2026 — 2D CONSTRUCTION PASS (optics-2d-construction-
standard-2026-12-28.md): the thin-film SCHEMATICS are redrawn as
clean 2D diagrams on the standard's clean dark panel (panel mode:
the cinematic plate composite is bypassed for those frames):
beat 1's tax ladder, beat 2's film-on-glass stack (true side
profile, exaggerated film thickness, bold boundaries, air / film /
glass labelled in the plane, bold incident + two reflected rays
with phase-flip marks at both reflection points, the cancellation
waves inset), beat 3's layer stack (single -> multi at the same
scale over the same glass block, spectrum bar), and beat 4's
moth's-eye profile (slab + cone forest in side view, with the
final-beat exit: the construction fades out from the last
sentence's anchor, leaving the closing band line alone on the
panel). The opening hero element, the flare barrel, the sheen
scene and the 7-element barrel are SCENES (the sheen is the
phenomenon's signature) and keep their 3D renders + plate exactly
as they were. PARENT SPHERE: not applied — no beat of this episode
introduces the coated lens's own shape or speaks of substrate
curvature; the subject is the film, so the sphere device is
skipped per the standard's Ep49 note. All text wording, sentence
anchors and gating preserved; the only text change is beat 2's
film label, set on two lines so it clears the incident ray (same
words), and in-plane repositioning of the Air / Glass labels to
sit beside the layers they name.

Dec 31, 2026 — HYBRID FIX (owner ruling: "Fix the 3 true
hybrids, leave the 2 mild ones"): the fix pass's audit found two
survivors of the register the owner banned — beat 1's opening
hero (a glossy ray-traced element keyed over the lens
photograph) and beat 4's 3D barrel (the same rendered-element
row over the photograph). The opening is now the plate
photograph itself, full-frame, with bare glass's veiling wash
and bloom simulated over its front element and melting on the
original coat_u sweep as the film lands (_opening_plate; the
simulation is disclosed in source.md, the same idiom as beat
1's with/without demonstration). Beat 4's train is now a clean
flat 2D construction on the panel — seven true-profile elements
in a flat barrel outline, the gold bundle threading them to the
sensor, elements multiplying 3 -> 7 at the narration's turn —
in beat 1's flare-construction language. scene_open and
scene_barrel remain in the file as dead code; nothing calls
them. Beat 3's sheen scene (a genuine phenomenon render, kept
by the owner) and beat 2's element are untouched, as are
narration, audio, subtitle text, timings and every overlay.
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
def _font(name, system_path):
    local = os.path.join(HERE, "fonts", name)
    return local if os.path.exists(local) else system_path


FB = _font("DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
FR = _font("DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def mix(c1, c2, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92

# Mirror of build_umbrella.TAIL_PAD (clips render at full segment length).
TAIL_PAD = {1: 0.24, 2: 0.13, 3: 0.33}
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
    """One centered band line, font shrunk until it fits the frame."""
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

def disp_col(light, scale=8.0):
    return tuple(int(255 * clamp(c / scale)) for c in light)


def _bottom_band():
    """Soft black gradient band across the lower frame: transparent
    above y=515, ramping to alpha 120 by y=575, holding to y=640,
    feathering out by y=675. Keeps lower-frame overlay text legible
    over bright plate footage."""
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


def _top_band():
    """Soft black gradient band across the TOP of the frame (mirror
    of BAND): alpha 110 at the top edge, feathering out by y=200.
    The probe plate's orbit swings bright sky and sun flare through
    the title zone; the band keeps the title legible throughout."""
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 70:
            a = 1.0
        elif y < 200:
            a = 1.0 - (y - 70) / 130.0
        else:
            a = 0.0
        prof[y] = a * 110.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")


TOPBAND = _top_band()


def _paste_top_band(im, a):
    if a <= 0:
        return
    band = TOPBAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))


def _paste_band(im, a):
    """Composite the shared BAND onto im at global alpha a."""
    if a <= 0:
        return
    band = BAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))

# ==================================================================

_TJ = None


def word_start(idx, s, w):
    """Fitted onset of DISPLAY word w of sentence s (0-based) of beat
    idx (1-based), from timings.json word_starts — used to land the
    format-name chips (RGBA16F / OpenEXR / scRGB / ACES) on the
    spoken word, per the series chip rule."""
    global _TJ
    if _TJ is None:
        _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]


# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate().
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)


def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    # shrink-to-fit: title/sub never wider than the box
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(FB, 30, title, max_w), title_col, alpha,
               anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")


# ==================================================================
# 2D CONSTRUCTION PANEL (Dec 28, 2026 standard): solid near-black
# ground (10, 10, 14) with a faint top gradient band; construction
# frames bypass the cinematic plate composite in render().
# ==================================================================
GROUND = (10, 10, 14)
GLASS_FILL = (56, 76, 110)      # glass blue (120,170,255) at ~alpha 100 over GROUND
GLASS_EDGE = (200, 220, 255)
FILM_FILL = (150, 120, 190)     # the MgF2 film layer, exaggerated thickness
_PANEL_FLAG = [False]           # set by beat fns: this frame is panel mode


def panel_image():
    """The clean dark panel: GROUND with a faint top gradient band
    (rows 0..220 easing from (24, 24, 32) down to GROUND)."""
    arr = np.tile(np.asarray(GROUND, np.float32), (H, W, 1))
    top = np.asarray((24, 24, 32), np.float32)
    for y in range(220):
        u = 1.0 - y / 220.0
        arr[y, :, :] = np.asarray(GROUND, np.float32) * (1 - u) \
            + top * u
    return Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")


def _ray2d(im, pts, col=GOLD, width=6, alpha=1.0, arrow_end=True):
    """A bold diagram ray: soft glow pass (width+6, alpha <= 60)
    under a solid core, arrowhead at the last point."""
    if alpha <= 0:
        return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.line(pts, fill=col + (int(55 * alpha),), width=width + 6,
            joint="curve")
    ld.line(pts, fill=col + (int(255 * alpha),), width=width,
            joint="curve")
    if arrow_end and len(pts) >= 2:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        ang = math.atan2(y1 - y0, x1 - x0)
        for da in (2.65, -2.65):
            ld.line([(x1, y1), (x1 + 17 * math.cos(ang + da),
                                y1 + 17 * math.sin(ang + da))],
                    fill=col + (int(255 * alpha),), width=width)
    im.alpha_composite(lay)


def _flip(im, c, r=13, alpha=1.0):
    """Phase-flip mark at a reflection point: a 180-degree arc over
    the point plus a centre dot — the ray's phase turns over here."""
    if alpha <= 0:
        return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.arc([c[0] - r, c[1] - r, c[0] + r, c[1] + r], start=180, end=360,
           fill=(240, 240, 235, 235), width=3)
    ld.ellipse([c[0] - 3, c[1] - 3, c[0] + 3, c[1] + 3],
               fill=(240, 240, 235, 255))
    if alpha < 0.999:
        lay.putalpha(lay.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(lay)


# ==================================================================
# THIN-FILM PHYSICS — characteristic-matrix reflectance of the film
# stack, per wavelength and incidence angle, tabulated into RGB
# LUTs (angle 0..90 deg). Layers are listed incident-side first;
# substrate is crown glass n = 1.52, incident medium air.
# ==================================================================
def _stack_R(wl_nm, theta_deg, layers, n0=1.0, ns=1.52):
    th = math.radians(theta_deg)
    tot = 0.0
    for pol in ("s", "p"):
        M = [[1.0 + 0j, 0j], [0j, 1.0 + 0j]]
        for (n, d) in layers:
            c = math.acos(min(1.0, math.sqrt(max(0.0, 1.0 - (n0 * math.sin(th) / n) ** 2))))
            delta = 2 * math.pi * n * d * math.cos(c) / wl_nm
            eta = n * math.cos(c) if pol == "s" else n / math.cos(c)
            m = [[math.cos(delta), 1j * math.sin(delta) / eta],
                 [1j * eta * math.sin(delta), math.cos(delta)]]
            M = [[M[0][0] * m[0][0] + M[0][1] * m[1][0],
                  M[0][0] * m[0][1] + M[0][1] * m[1][1]],
                 [M[1][0] * m[0][0] + M[1][1] * m[1][0],
                  M[1][0] * m[0][1] + M[1][1] * m[1][1]]]
        cs = math.acos(min(1.0, math.sqrt(max(0.0, 1.0 - (n0 * math.sin(th) / ns) ** 2))))
        et0 = n0 * math.cos(th) if pol == "s" else n0 / math.cos(th)
        ets = ns * math.cos(cs) if pol == "s" else ns / math.cos(cs)
        B = M[0][0] + M[0][1] * ets
        C = M[1][0] + M[1][1] * ets
        r = (et0 * B - C) / (et0 * B + C)
        tot += abs(r) ** 2
    return tot / 2.0


STACKS = {
    # bare glass: no film (the matrix reduces to Fresnel, 4.26%)
    "bare": [],
    # single layer: MgF2, quarter-wave at 550 nm: 550/(4*1.38) = 99.6 nm
    "single": [(1.38, 99.6)],
    # multicoat: quarter-half-quarter design — MgF2 quarter-wave,
    # high-index (n 2.30) half-wave, mid-index (n 1.65) quarter-wave
    # on the glass: a few tenths of a percent across the band, with
    # the residual concentrated in the blue — the magenta sheen.
    "multi": [(1.38, 99.6), (2.30, 119.6), (1.65, 83.3)],
}
_WLS = (650.0, 550.0, 450.0)  # R, G, B sample wavelengths


def _make_lut(layers):
    lut = np.zeros((91, 3), np.float32)
    for a in range(91):
        for ch, wl in enumerate(_WLS):
            lut[a, ch] = _stack_R(wl, float(a), layers)
    return lut


LUTS = {k: _make_lut(v) for k, v in STACKS.items()}


def lut_mix(name_a, name_b, u):
    """Effective reflectance LUT of a surface part-way between two
    stacks (the film landing / layers being added)."""
    if u <= 0.0:
        return LUTS[name_a]
    if u >= 1.0:
        return LUTS[name_b]
    return LUTS[name_a] * (1.0 - u) + LUTS[name_b] * u


def stack_R_rgb(name, theta_deg):
    lut = LUTS[name]
    a = min(90.0, max(0.0, theta_deg))
    i = int(a)
    f = a - i
    return lut[i] * (1 - f) + lut[min(90, i + 1)] * f


# ==================================================================
# 3D ENGINE (numpy, PIL + stdlib only — Mac build runs this
# unchanged; pattern established by episodes/optics-lenses).
# World: X = lens axis (light travels -X -> +X), Y up, Z toward the
# side camera. A biconvex element is the intersection of two spheres
# of radius R centred on the axis at x = +/-(R - t).
# ==================================================================
RW, RH = 512, 288  # landscape scene render res (upscaled x2.5)


class Cam:
    def __init__(self, pos, look, fov=46.0):
        self.pos = np.asarray(pos, np.float32)
        fwd = np.asarray(look, np.float32) - self.pos
        fwd = fwd / np.linalg.norm(fwd)
        right = np.cross(fwd, np.array([0, 1, 0], np.float32))
        right = right / np.linalg.norm(right)
        up = np.cross(right, fwd)
        self.fwd, self.right, self.up = fwd, right, up
        self.tanf = math.tan(math.radians(fov) / 2.0)

    def rays(self, rw, rh):
        xs = ((np.arange(rw) + 0.5) / rw * 2 - 1) * self.tanf * (rw / rh)
        ys = ((np.arange(rh) + 0.5) / rh * 2 - 1) * self.tanf
        d = (self.fwd[None, None, :]
             + xs[None, :, None] * self.right[None, None, :]
             - ys[:, None, None] * self.up[None, None, :])
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        return d.astype(np.float32)

    def project(self, P, w, h):
        v = np.asarray(P, np.float32) - self.pos
        z = float(v @ self.fwd)
        if z <= 0.05:
            return None
        xn = float(v @ self.right) / (z * self.tanf * (w / h))
        yn = float(v @ self.up) / (z * self.tanf)
        return ((xn * 0.5 + 0.5) * w, (0.5 - yn * 0.5) * h, z)


_SPRITES = {}
def _sprite(r):
    if r not in _SPRITES:
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
        d2 = (xx * xx + yy * yy) / float(r * r)
        _SPRITES[r] = (np.exp(-2.2 * d2)
                       * np.clip(1 - d2, 0, None) ** 2).astype(np.float32)
    return _SPRITES[r]


def stamp(hdr, x, y, r, col, gain):
    if gain <= 0.001 or r < 1:
        return
    spr = _sprite(int(r))
    h, w = hdr.shape[:2]
    rr = int(r)
    x0, y0 = int(round(x)) - rr, int(round(y)) - rr
    x1, y1 = x0 + 2 * rr + 1, y0 + 2 * rr + 1
    sx0, sy0 = max(0, -x0), max(0, -y0)
    sx1, sy1 = 2 * rr + 1 - max(0, x1 - w), 2 * rr + 1 - max(0, y1 - h)
    if x1 <= 0 or y1 <= 0 or x0 >= w or y0 >= h or sx1 <= sx0 or sy1 <= sy0:
        return
    hdr[y0 + sy0:y0 + sy1, x0 + sx0:x0 + sx1] += \
        spr[sy0:sy1, sx0:sx1, None] * (np.asarray(col, np.float32) * np.float32(gain))


def draw_ray(hdr, cam, pts, col, gain, w_img, h_img, step=2.5, r=6):
    """Glow-stamp chain along a projected 3D polyline (volumetric ray)."""
    scr = []
    for P in pts:
        p = cam.project(P, w_img, h_img)
        if p is None:
            return
        scr.append((p[0], p[1]))
    for (x0, y0), (x1, y1) in zip(scr, scr[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / step))
        for i in range(n):
            u = i / n
            stamp(hdr, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, r, col, gain)


def _refract(D, N, eta):
    """Vectorised Snell refraction. D, N: (..., 3) unit, N against D.
    Returns (refracted dir, tir mask)."""
    cosi = -np.sum(D * N, axis=-1, keepdims=True)
    k = 1.0 - eta * eta * (1.0 - cosi * cosi)
    tir = k < 0
    out = eta * D + (eta * cosi - np.sqrt(np.maximum(k, 0.0))) * N
    refl = D + 2.0 * cosi * N
    return np.where(tir, refl, out), tir[..., 0]


def _sphere_interval(O, D, C, R):
    """(t_in, t_out) of ray O + tD through sphere (C, R); NaN if miss."""
    oc = O - np.asarray(C, np.float32)
    b = np.sum(D * oc, axis=-1)
    c = np.sum(oc * oc, axis=-1) - R * R
    disc = b * b - c
    sq = np.sqrt(np.maximum(disc, 0.0))
    return np.where(disc > 0, -b - sq, np.nan), np.where(disc > 0, -b + sq, np.nan)


class Lens:
    """Biconvex element on the X axis: centre cx, half-thickness th,
    aperture radius ap. Sphere radius R = (ap^2 + th^2) / (2 th),
    centres at cx +/- (R - th)."""
    def __init__(self, cx, th, ap):
        self.cx, self.th, self.ap = cx, th, ap
        self.R = (ap * ap + th * th) / (2 * th)
        self.d = self.R - th

    def surfaces(self):
        return ((self.cx + self.d, 0.0, 0.0), (self.cx - self.d, 0.0, 0.0))


def trace_through_lens(P0, D0, lens):
    """Trace one ray (python floats) through the lens with real Snell
    bends. Returns [P0, entry, exit, end] or None."""
    O = np.asarray(P0, np.float64); D = np.asarray(D0, np.float64)
    D = D / np.linalg.norm(D)
    CA, CB = lens.surfaces()
    best = None
    for C in (CA, CB):
        oc = O - np.asarray(C)
        b = float(D @ oc); c = float(oc @ oc) - lens.R ** 2
        disc = b * b - c
        if disc <= 0:
            continue
        sq = math.sqrt(disc)
        for t in (-b - sq, -b + sq):
            if t <= 1e-4:
                continue
            P = O + D * t
            if math.hypot(P[1], P[2]) <= lens.ap + 1e-6:
                other = CB if C == CA else CA
                if np.sum((P - np.asarray(other)) ** 2) <= lens.R ** 2 + 1e-6:
                    if best is None or t < best[0]:
                        best = (t, P, C)
    if best is None:
        return None
    t1, P1, C1 = best
    N1 = (P1 - np.asarray(C1)) / lens.R
    if float(N1 @ D) > 0:
        N1 = -N1
    D2, tir = _refract(D[None, :], N1[None, :], 1.0 / 1.52)
    D2 = D2[0]
    if tir[0]:
        return None
    best2 = None
    for C in (CA, CB):
        oc = P1 - np.asarray(C)
        b = float(D2 @ oc); c = float(oc @ oc) - lens.R ** 2
        disc = b * b - c
        if disc <= 0:
            continue
        sq = math.sqrt(disc)
        for t in (-b - sq, -b + sq):
            if t <= 1e-4:
                continue
            P = P1 + D2 * t
            if math.hypot(P[1], P[2]) <= lens.ap + 1e-6:
                # the exit point must lie in the lens volume: inside
                # the OTHER sphere too (the far side of one sphere
                # alone is outside the element — chaining traces
                # through a barrel depends on this)
                other = CB if C == CA else CA
                if np.sum((P - np.asarray(other)) ** 2) > lens.R ** 2 + 1e-6:
                    continue
                if best2 is None or t > best2[0]:
                    best2 = (t, P, C)
    if best2 is None:
        return None
    _t2, P2, C2 = best2
    N2 = (P2 - np.asarray(C2)) / lens.R
    if float(N2 @ D2) < 0:
        N2 = -N2
    D3, tir = _refract(D2[None, :], -N2[None, :], 1.52)
    D3 = D3[0]
    if tir[0]:
        return None
    return [tuple(O), tuple(P1), tuple(P2), tuple(P2 + D3 * 14.0)]


def shade_lenses(hdr, cam, items, blobs, exposure=1.0, sensor_x=None, refl_gain=2.4,
                 trans_gain=1.6, refl_blobs=()):
    """Per-pixel ray trace of the lens elements into the HDR buffer.

    items: (Lens, lut) pairs — lut is the element's thin-film
    reflectance LUT (91 x 3). The transmitted radiance is sampled
    along the twice-refracted ray (per-channel dispersion); the
    reflected radiance along the computed reflection direction,
    weighted per channel by the stack LUT at the pixel's incidence
    angle — so the mirror image on the glass, its strength and its
    color are the film stack's own, not a painted tint.
    blobs: (dir_y, dir_z, (r,g,b), size) emissive scene lights."""
    rh, rw = hdr.shape[:2]
    D = cam.rays(rw, rh)
    O = cam.pos
    for lens, lut in items:
        CA, CB = lens.surfaces()
        xs, ys = [], []
        for dx in (-lens.th, lens.th):
            for dy in (-lens.ap, lens.ap):
                for dz in (-lens.ap, lens.ap):
                    p = cam.project((lens.cx + dx, dy, dz), rw, rh)
                    if p:
                        xs.append(p[0]); ys.append(p[1])
        if not xs:
            continue
        x0 = max(0, int(min(xs)) - 3); x1 = min(rw, int(max(xs)) + 4)
        y0 = max(0, int(min(ys)) - 3); y1 = min(rh, int(max(ys)) + 4)
        if x1 <= x0 or y1 <= y0:
            continue
        d = D[y0:y1, x0:x1]
        shp = d.shape[:2]
        tA0, tA1 = _sphere_interval(O, d, CA, lens.R)
        tB0, tB1 = _sphere_interval(O, d, CB, lens.R)
        t_in = np.maximum(tA0, tB0)
        t_out = np.minimum(tA1, tB1)
        hit = (t_in < t_out) & (t_out > 0) & np.isfinite(t_in)
        if not hit.any():
            continue
        P1 = O[None, None, :] + d * np.where(hit, t_in, 0)[..., None]
        cen = np.where((tA0 >= tB0)[..., None], np.asarray(CA, np.float32),
                       np.asarray(CB, np.float32))
        N1 = (P1 - cen) / lens.R
        flip = np.sum(N1 * d, axis=-1, keepdims=True) > 0
        N1 = np.where(flip, -N1, N1)
        cosi = np.clip(-np.sum(d * N1, axis=-1), 0, 1)
        ang = np.degrees(np.arccos(cosi))
        # reflected direction (for the mirror sample), computed once
        Rfl = d + 2.0 * cosi[..., None] * N1
        sub = hdr[y0:y1, x0:x1]
        for ch in range(3):
            eta = (1.0 / 1.52) * (1.0 + 0.014 * (ch - 1))
            D2, _tir = _refract(d, N1, eta)
            t_out2 = np.full(shp, -1.0, np.float32)
            C2 = np.zeros(shp + (3,), np.float32)
            for C in (CA, CB):
                _ti, to = _sphere_interval(P1, D2, C, lens.R)
                m = np.isfinite(to) & (to > 1e-3) & (to > t_out2)
                t_out2 = np.where(m, to, t_out2)
                C2 = np.where(m[..., None], np.asarray(C, np.float32), C2)
            P2 = P1 + D2 * np.where(hit, np.maximum(t_out2, 0), 0)[..., None]
            N2 = (P2 - C2) / lens.R
            flip2 = np.sum(N2 * D2, axis=-1, keepdims=True) < 0
            N2 = np.where(flip2, -N2, N2)
            D3, _t3 = _refract(D2, -N2, 1.52 / (1.0 + 0.014 * (ch - 1)))
            rad_t = np.zeros(shp, np.float32)
            rad_r = np.zeros(shp, np.float32)
            for (by, bz, col, size) in blobs:
                a2t = (D3[..., 1] - by) ** 2 + (D3[..., 2] - bz) ** 2
                rad_t += col[ch] * np.exp(-a2t / (size * size))
                a2r = (Rfl[..., 1] - by) ** 2 + (Rfl[..., 2] - bz) ** 2
                rad_r += col[ch] * np.exp(-a2r / (size * size))
            for (by, bz, col, size) in refl_blobs:
                # reflection-only lights (e.g. the sheen scene's lamp,
                # which sits behind the camera side and so can never
                # be seen THROUGH the element)
                a2r = (Rfl[..., 1] - by) ** 2 + (Rfl[..., 2] - bz) ** 2
                rad_r += col[ch] * np.exp(-a2r / (size * size))
            rad_t += 0.10  # faint ambient through glass
            if sensor_x is not None:
                with np.errstate(divide="ignore", invalid="ignore"):
                    ts = (sensor_x - P2[..., 0]) / np.where(
                        np.abs(D3[..., 0]) < 1e-6, 1e-6, D3[..., 0])
                hy = P2[..., 1] + D3[..., 1] * ts
                hz = P2[..., 2] + D3[..., 2] * ts
                on_s = (ts > 0) & (np.abs(hy) < 1.7) & (np.abs(hz) < 1.15)
                rad_t += np.where(on_s, 0.55, 0.0)
            # thin-film reflectance at this pixel's angle, this channel
            ai = np.clip(ang, 0, 90)
            i0 = np.floor(ai).astype(np.int32)
            fr = (ai - i0)[..., None]
            fres = lut[i0, ch] * (1 - fr[..., 0]) + lut[np.minimum(i0 + 1, 90), ch] * fr[..., 0]
            val = rad_t * (1.0 - fres) * trans_gain + rad_r * fres * refl_gain
            sub[..., ch] = np.where(hit, np.maximum(sub[..., ch], val * exposure),
                                    sub[..., ch])
        hdr[y0:y1, x0:x1] = sub
        rim = hit & (np.abs(np.sum(d * N1, axis=-1)) < 0.30)
        sub2 = hdr[y0:y1, x0:x1]
        sub2[rim] += np.asarray((0.25, 0.30, 0.38), np.float32) * exposure
        hdr[y0:y1, x0:x1] = sub2


def bg_gradient(rw, rh, top=(0.012, 0.014, 0.022), bot=(0.004, 0.004, 0.008)):
    arr = np.zeros((rh, rw, 3), np.float32)
    g = np.linspace(1.0, 0.0, rh, dtype=np.float32)[:, None]
    for i in range(3):
        arr[:, :, i] = bot[i] + (top[i] - bot[i]) * g
    return arr


_DITHER = {}
def finish(hdr, w, h, exposure=1.15):
    """Tonemap in float, upscale in float, quantise once with dither."""
    img = 1.0 - np.exp(-np.maximum(hdr, 0) * exposure)
    chans = []
    for c in range(3):
        f = Image.fromarray(img[..., c].astype(np.float32)).resize((w, h), Image.BICUBIC)
        chans.append(np.asarray(f, np.float32))
    arr = np.stack(chans, axis=2)
    for _ in range(2):
        p = np.pad(arr, ((0, 0), (1, 1), (0, 0)), mode="edge")
        arr = (p[:, :-2] + 2 * p[:, 1:-1] + p[:, 2:]) * 0.25
        p = np.pad(arr, ((1, 1), (0, 0), (0, 0)), mode="edge")
        arr = (p[:-2] + 2 * p[1:-1] + p[2:]) * 0.25
    key = (w, h)
    if key not in _DITHER:
        rng = np.random.RandomState(777)
        _DITHER[key] = (rng.rand(h, w, 1).astype(np.float32) - 0.5) * (1.5 / 255.0)
    out = np.clip((arr + _DITHER[key]) * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGB")


WARM = (1.0, 0.93, 0.78)
HERO_BLOBS = [(-0.02, 0.05, (1.0, 0.88, 0.62), 0.30),
              (0.28, -0.30, (0.45, 0.65, 1.0), 0.22),
              (-0.34, -0.22, (1.0, 0.55, 0.30), 0.20),
              (0.05, 0.38, (0.55, 1.0, 0.75), 0.18),
              (-0.15, 0.02, (1.0, 0.97, 0.90), 0.10)]

SIDE = Cam((0.4, 1.5, 8.6), (0.3, 0.0, 0.0), 46.0)


def _sensor(hdr, cam, cx, w_img, h_img, hy=1.7, hz=1.15):
    """Sensor plane at x=cx: dark slab drawn into the HDR buffer."""
    corners = [(cx, -hy, -hz), (cx, hy, -hz), (cx, hy, hz), (cx, -hy, hz)]
    scr = [cam.project(P, w_img, h_img) for P in corners]
    if any(p is None for p in scr):
        return scr
    img = Image.fromarray(np.clip(hdr * 255, 0, 255).astype(np.uint8))
    dr = ImageDraw.Draw(img, "RGBA")
    dr.polygon([(p[0], p[1]) for p in scr], fill=(10, 12, 18, 255),
               outline=(86, 94, 110, 255), width=2)
    hdr[:] = np.asarray(img, np.float32) / 255.0
    return scr


def _bundle(hdr, cam, lens, sources, aim_y, t, col=WARM, gain=0.12,
            pulses=True, sensor_x=4.6, spot_gain=0.5):
    """Bundles from scene points through the lens (Snell-traced);
    stamps the sensor spots where they land."""
    spots = []
    for S in sources:
        for ay in aim_y:
            path = trace_through_lens(S, (lens.cx - S[0], ay - S[1], 0.0 - S[2]), lens)
            if path is None:
                continue
            draw_ray(hdr, cam, path[:3], col, gain, RW, RH, r=5)
            P2, end = np.asarray(path[2]), np.asarray(path[3])
            D3 = end - P2
            if abs(D3[0]) > 1e-6:
                ts = (sensor_x - P2[0]) / D3[0]
                if ts > 0:
                    hitp = P2 + D3 * ts
                    spots.append(tuple(hitp))
                    p = cam.project(tuple(hitp), RW, RH)
                    if p and spot_gain > 0:
                        stamp(hdr, p[0], p[1], 8, col, spot_gain)
            if pulses and spots:
                u = (t * 0.55 + (S[1] + 2.0) * 0.13 + ay) % 1.0
                pts = [np.asarray(q, np.float64) for q in path[:3]]
                pts.append(np.asarray(spots[-1]))
                segs = [float(np.linalg.norm(pts[i + 1] - pts[i])) for i in range(3)]
                L = sum(segs)
                s = u * L
                for i in range(3):
                    if s <= segs[i]:
                        P = pts[i] + (pts[i + 1] - pts[i]) * (s / max(segs[i], 1e-6))
                        pp = cam.project(tuple(P), RW, RH)
                        if pp:
                            stamp(hdr, pp[0], pp[1], 6, (1.0, 0.98, 0.92), 0.8)
                        break
                    s -= segs[i]
    return spots


# ==================================================================
# SCENES — each returns (finished PIL image, cam). Landscape text
# overlays are drawn afterwards at full res by the beat functions.
# ==================================================================
def _glow_line(im, pts, col, width=4, gain=1.0):
    """A glowing annotation ray in screen space (beat 2's diagram
    rays over the ray-traced element)."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    for wdt, a in ((width + 7, 60), (width + 3, 110), (width, 235)):
        ld.line(pts, fill=col + (int(a * gain),), width=wdt, joint="curve")
    im.alpha_composite(lay)


def scene_open(t, coat_u):
    """Beat 1 opening — hero element, bright source left, sensor
    right. coat_u sweeps 0 -> 1: the stack mix goes bare -> single,
    the mirror glare (the LUT-weighted reflection sample) dies, the
    veiling glare on the sensor lifts, the transmitted bundle
    strengthens. A shimmer front sweeps the face as the film lands."""
    cam = Cam((0.4 + 0.4 * math.sin(t * 0.07), 1.5, 8.6 - 0.6 * ease(t / 12.0)),
              (0.3, 0.0, 0.0), 46.0)
    hdr = bg_gradient(RW, RH)
    lens = Lens(0.0, 0.55, 1.55)
    lut = lut_mix("bare", "single", coat_u)
    srcs = [(-6.0, yy, 0.0) for yy in (-1.35, -0.7, 0.0, 0.7, 1.35)]
    cols = [(1.0, 0.80, 0.45), (0.55, 0.75, 1.0), (1.0, 0.97, 0.90),
            (1.0, 0.55, 0.30), (0.55, 1.0, 0.75)]
    for S, c in zip(srcs, cols):
        p = cam.project(S, RW, RH)
        if p:
            stamp(hdr, p[0], p[1], 15, c, 0.85)
            stamp(hdr, p[0], p[1], 6, (1.0, 0.99, 0.95), 1.1)
    _sensor(hdr, cam, 4.6, RW, RH)
    shade_lenses(hdr, cam, [(lens, lut)], HERO_BLOBS, exposure=1.05, sensor_x=4.6)
    for S, c in zip(srcs, cols):
        _bundle(hdr, cam, lens, [S], (-0.5, 0.0, 0.5), t, col=c,
                gain=0.09 + 0.05 * coat_u, pulses=True)
    # the mirror beam thrown off the front surface, up-left toward
    # the source side: strength from the stack's own reflectance at
    # the bundle's incidence (~25 deg), so it dies as the film lands
    r_eff = float(np.mean(lut_mix("bare", "single", coat_u)[25]))
    hp = (-0.52, 0.42, 0.0)  # on the entry surface
    draw_ray(hdr, cam, [hp, (-3.4, 2.6, 0.4), (-6.4, 4.4, 0.6)],
             (1.0, 0.92, 0.75), 0.55 * (r_eff / 0.0426), RW, RH, r=6)
    # veiling glare: a broad wash stamped on the sensor, lifting as
    # the coating lands
    sp = cam.project((4.6, 0.0, 0.0), RW, RH)
    if sp:
        stamp(hdr, sp[0], sp[1], 44, (0.95, 0.93, 0.88),
              0.34 * (1.0 - coat_u) + 0.04)
        stamp(hdr, sp[0], sp[1], 20, (1.0, 0.97, 0.90),
              0.22 * (1.0 - coat_u) + 0.03)
    # the film landing: an iridescent shimmer front sweeping the
    # entry face top -> bottom while coat_u is in flight
    if 0.0 < coat_u < 1.0:
        tint = stack_R_rgb("multi", 42.0)
        tn = tint / max(float(np.max(tint)), 1e-6)
        for yy in np.linspace(-1.35, 1.35, 25):
            u = (yy / lens.ap + 1.0) / 2.0
            env = math.exp(-((u - coat_u) * 5.0) ** 2)
            if env < 0.03:
                continue
            xx = lens.d - math.sqrt(max(lens.R ** 2 - yy * yy, 0.0))
            p = cam.project((xx, yy, 0.55), RW, RH)
            if p:
                stamp(hdr, p[0], p[1], 7,
                      (0.45 + 0.55 * float(tn[0]), 0.45 + 0.55 * float(tn[1]),
                       0.45 + 0.55 * float(tn[2])), 0.30 * env)
    return finish(hdr, W, H), cam


def scene_dim(t):
    """Beat 1 ladder backdrop — the coated element, dimmed far down
    so the tax-ladder bars (data) read clean over it."""
    hdr = bg_gradient(RW, RH)
    lens = Lens(0.9, 0.42, 1.15)
    shade_lenses(hdr, SIDE, [(lens, LUTS["single"])], HERO_BLOBS, exposure=0.30)
    return finish(hdr, W, H, exposure=0.9), SIDE


def scene_flare(t):
    """Beat 1 close — a 3-element bare-glass barrel: the transmitted
    bundle threads the elements; the stolen light bounces between
    surfaces (ghost path) and lands on the sensor from the wrong
    direction — wash + ghost spots, gains from the bare LUT."""
    hdr = bg_gradient(RW, RH)
    lenses = [Lens(-1.9, 0.45, 1.30), Lens(-0.1, 0.30, 1.30), Lens(1.7, 0.50, 1.35)]
    srcs = [(-6.0, yy, 0.0) for yy in (-0.8, 0.0, 0.8)]
    for S in srcs:
        p = SIDE.project(S, RW, RH)
        if p:
            stamp(hdr, p[0], p[1], 12, (1.0, 0.85, 0.5), 0.7)
    _sensor(hdr, SIDE, 4.6, RW, RH)
    shade_lenses(hdr, SIDE, [(l, LUTS["bare"]) for l in lenses],
                 HERO_BLOBS, exposure=0.95, sensor_x=4.6)
    # transmitted bundle through all three elements (Snell-traced
    # through the first, then threaded through the rest)
    draw_ray(hdr, SIDE, [(-6.0, 0.6, 0.0), (-1.95, 0.38, 0.0), (-0.1, 0.22, 0.0),
                         (1.65, 0.10, 0.0), (4.6, 0.0, 0.0)],
             WARM, 0.13, RW, RH, r=5)
    draw_ray(hdr, SIDE, [(-6.0, -0.5, 0.0), (-1.95, -0.30, 0.0), (-0.1, -0.18, 0.0),
                         (1.65, -0.08, 0.0), (4.6, -0.3, 0.0)],
             WARM, 0.10, RW, RH, r=5)
    # ghost path: off element 3's front, back to element 2, forward
    # again to the sensor — gain from the bare stack at ~20 deg,
    # two bounces (R^2 still visible because the source is bright)
    r_bare = float(np.mean(LUTS["bare"][20]))
    g_gain = 6.0 * r_bare * r_bare * 14.0
    draw_ray(hdr, SIDE, [(1.22, 0.52, 0.0), (-0.42, 0.88, 0.0),
                         (1.22, 0.30, 0.0), (4.6, 0.95, 0.0)],
             (1.0, 0.72, 0.38), min(0.5, g_gain), RW, RH, r=5)
    draw_ray(hdr, SIDE, [(1.22, -0.40, 0.0), (-0.42, -0.75, 0.0),
                         (1.22, -0.22, 0.0), (4.6, -0.85, 0.0)],
             (1.0, 0.72, 0.38), min(0.4, g_gain * 0.8), RW, RH, r=4)
    # veiling wash + ghost spots on the sensor face
    sp = SIDE.project((4.6, 0.0, 0.0), RW, RH)
    if sp:
        stamp(hdr, sp[0], sp[1], 46, (0.95, 0.93, 0.88), 0.30)
    for (gy, gr, gg) in ((0.95, 13, 0.5), (0.45, 10, 0.42), (-0.05, 8, 0.36),
                         (-0.5, 7, 0.3), (-0.85, 6, 0.26)):
        p = SIDE.project((4.6, gy, 0.25), RW, RH)
        if p:
            stamp(hdr, p[0], p[1], gr, (1.0, 0.80, 0.42), gg)
    return finish(hdr, W, H), SIDE


def scene_coat2(t):
    """Beat 2 — one big coated element, close. Returns the image,
    the camera and the screen point where the annotation ray meets
    the entry surface (computed from the surface geometry)."""
    cam = Cam((-0.9, 1.3, 7.6), (-0.9, 0.0, 0.0), 46.0)
    hdr = bg_gradient(RW, RH)
    lens = Lens(-1.2, 0.62, 1.75)
    shade_lenses(hdr, cam, [(lens, LUTS["single"])], HERO_BLOBS, exposure=1.1)
    # a lamp source upper-left, whose mirror image sits on the glass
    lp = cam.project((-5.6, 2.6, 0.3), RW, RH)
    if lp:
        stamp(hdr, lp[0], lp[1], 13, (1.0, 0.88, 0.60), 0.9)
        stamp(hdr, lp[0], lp[1], 5, (1.0, 0.99, 0.95), 1.2)
    im = finish(hdr, W, H)
    # entry-surface hit point at world y = -0.30 (sphere centred cx+d)
    y = -0.30
    x = (lens.cx + lens.d) - math.sqrt(max(lens.R ** 2 - y * y - 0.05 ** 2, 0.0))
    hp = cam.project((x, y, 0.05), W, H)
    return im, cam, (hp[0], hp[1])


def scene_stack(t, multi_u):
    """Beat 3 first phase — the element behind the stack diagram,
    dimmed; its stack steps single -> multi as multi_u sweeps."""
    hdr = bg_gradient(RW, RH)
    lens = Lens(0.9, 0.42, 1.15)
    lut = lut_mix("single", "multi", multi_u)
    shade_lenses(hdr, SIDE, [(lens, lut)], HERO_BLOBS, exposure=0.34)
    return finish(hdr, W, H, exposure=0.9), SIDE


def scene_sheen(t):
    """Beat 3 close — the multicoated element tilts under a lamp:
    the camera swings slowly, the per-pixel incidence angles change,
    and the LUT's residual (magenta at face-on angles, greener at
    oblique) blooms and sweeps across the front element."""
    # three-quarter view of the front element, swinging slowly:
    # median incidence ~40 deg, where the multicoat LUT's residual
    # is at its most selective (blue + red over green: magenta)
    cam = Cam((5.2 + 1.3 * math.sin(t * 0.30), 1.7 + 0.6 * math.sin(t * 0.21),
               5.5 - 1.0 * math.sin(t * 0.30)),
              (0.0, 0.0, 0.0), 46.0)
    hdr = bg_gradient(RW, RH)
    lens = Lens(0.0, 0.55, 1.60)
    # the lamp is BRIGHT (HDR values): a real coating residual of a
    # few tenths of a percent is plainly visible against a lamp,
    # and it is the LUT's spectral balance that colors it. The blob
    # sits at the front surface's median reflection direction.
    # dark room, one lamp: the transmitted scene stays dim so the
    # disc reads as glass, and the lamp exists almost only in the
    # reflection — where the LUT colors it
    blobs = [(0.30, 0.30, (0.20, 0.24, 0.30), 0.50),
             (-0.34, -0.22, (0.30, 0.17, 0.09), 0.22)]
    lamp = [(-0.12, -0.39, (10.0, 8.6, 7.2), 0.30)]
    shade_lenses(hdr, cam, [(lens, LUTS["multi"])], blobs, exposure=1.05,
                 refl_gain=7.0, trans_gain=0.5, refl_blobs=lamp)
    return finish(hdr, W, H), cam


def scene_barrel(t, upto=7):
    """Beat 4 — a 7-element barrel in 3D: elements along the axis,
    bundles threading them (Snell-traced through each in turn by
    chaining traces), surfaces spent freely, all multicoated.
    upto: how many elements have been added so far (the narration
    adds them as it goes)."""
    cam = Cam((0.3, 1.6, 11.5), (0.3, 0.0, 0.0), 46.0)
    hdr = bg_gradient(RW, RH)
    xs = [-3.0, -2.0, -1.05, -0.1, 0.85, 1.8, 2.75]
    specs = [(0.34, 1.02), (0.20, 1.02), (0.30, 1.02), (0.26, 1.02),
             (0.19, 1.02), (0.32, 1.02), (0.24, 1.02)]
    lenses = [Lens(x, th, ap) for x, (th, ap) in zip(xs, specs)][:upto]
    shade_lenses(hdr, cam, [(l, LUTS["multi"]) for l in lenses],
                 HERO_BLOBS, exposure=0.9)
    srcs = [(-6.5, yy, 0.0) for yy in (-0.85, 0.0, 0.85)]
    for S in srcs:
        p = cam.project(S, RW, RH)
        if p:
            stamp(hdr, p[0], p[1], 9, (1.0, 0.85, 0.5), 0.55)
    # thread a bundle element to element: trace through lens 1,
    # continue the exit ray into lens 2, and so on
    for S in srcs:
        O = S
        D = (1.0, (0.0 - S[1]) * 0.12, 0.0)
        pts = [O]
        ok = True
        for l in lenses:
            path = trace_through_lens(O, D, l)
            if path is None:
                ok = False
                break
            pts.extend(path[1:3])
            P2, end = np.asarray(path[2]), np.asarray(path[3])
            D = tuple(end - P2)
            O = tuple(P2)
        if ok:
            pts.append(tuple(np.asarray(pts[-1]) + np.asarray(D) * 0.55))
            draw_ray(hdr, cam, pts, WARM, 0.10, RW, RH, step=3.0, r=4)
    return finish(hdr, W, H), cam


def scene_moth(t):
    """Beat 4 close — the moth's eye: a glass slab whose top face
    carries a forest of sub-wavelength cones (3D geometry, projected
    and depth-sorted, two-face shading). An incident ray reaches the
    forest and almost nothing comes back: the reflected stub's gain
    is the graded surface's near-zero reflectance."""
    cam = Cam((0.2, 2.7, 8.2), (0.0, -0.35, 0.0), 46.0)
    hdr = bg_gradient(RW, RH, top=(0.010, 0.012, 0.018), bot=(0.003, 0.003, 0.006))
    im = finish(hdr, W, H)
    dr = ImageDraw.Draw(im, "RGBA")
    top_y, slab_bot = -0.25, -1.30

    def P(x, y, z):
        p = cam.project((x, y, z), W, H)
        return (p[0], p[1])

    # slab: top face then front face (painter's order)
    dr.polygon([P(-3.4, top_y, -1.15), P(3.4, top_y, -1.15),
                P(3.4, top_y, 1.15), P(-3.4, top_y, 1.15)],
               fill=(38, 54, 70, 255))
    dr.polygon([P(-3.4, top_y, 1.15), P(3.4, top_y, 1.15),
                P(3.4, slab_bot, 1.15), P(-3.4, slab_bot, 1.15)],
               fill=(26, 38, 52, 255))
    dr.line([P(-3.4, top_y, 1.15), P(3.4, top_y, 1.15)],
            fill=(90, 120, 145, 255), width=2)
    # cone forest, back rows first
    cones = []
    for gz in (-0.66, -0.22, 0.22, 0.66):
        for i in range(15):
            gx = -2.94 + i * 0.42
            cones.append((gz, gx))
    cones.sort(key=lambda c: -c[0])
    for gz, gx in cones:
        apex = P(gx, top_y + 0.50, gz)
        bl = P(gx - 0.20, top_y, gz)
        br = P(gx + 0.20, top_y, gz)
        bc = P(gx, top_y, gz + 0.20)
        dr.polygon([bl, apex, bc], fill=(86, 148, 118, 255))
        dr.polygon([apex, br, bc], fill=(128, 196, 152, 255))
    # incident ray to the forest + the near-vanished reflection
    ip = cam.project((-3.6, 1.05, 0.0), RW, RH)
    hp = cam.project((-0.9, top_y + 0.50, 0.0), RW, RH)
    rp = cam.project((0.9, 1.7, 0.0), RW, RH)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    if ip and hp:
        ld.line([(ip[0] * 2.5, ip[1] * 2.5), (hp[0] * 2.5, hp[1] * 2.5)],
                fill=(255, 214, 90, 235), width=4)
    if hp and rp:
        ld.line([(hp[0] * 2.5, hp[1] * 2.5), (rp[0] * 2.5, rp[1] * 2.5)],
                fill=(255, 214, 90, 60), width=3)
    im = im.convert("RGBA")
    im.alpha_composite(lay)
    return im, cam


def _elem_pts(cx, cy, hh, ht, kind):
    """True-profile element outline (circular-arc family, the
    section's diagram language): biconvex, or a positive meniscus
    whose two surfaces bow the same way."""
    pts_r, pts_l = [], []
    for i in range(25):
        u = -1 + 2 * i / 24
        y = cy + u * hh
        s = math.sqrt(max(0.0, 1 - u * u))
        if kind == "biconvex":
            pts_r.append((cx + ht * s + 1.5, y))
            pts_l.append((cx - ht * s - 1.5, y))
        elif kind == "biconcave":
            # thin in the middle (half-thickness 4), thick at the
            # rim (ht): each face caves toward the other
            pts_r.append((cx + ht - (ht - 4) * s + 1.5, y))
            pts_l.append((cx - ht + (ht - 4) * s - 1.5, y))
        else:
            pts_r.append((cx + ht * s + 1.5, y))
            pts_l.append((cx + (ht - 11) * s - 9, y))
    return pts_r + pts_l[::-1]


_DEMO = {}


def _demo_frames():
    """The with/without coating demonstration (Dec 31, 2026 —
    owner direction: "show an image with and without to show what
    kind of problems it helps with"). One photograph shot into
    the sun (a lake at dawn, the sun just over the ridge),
    rendered two ways by a simulation keyed to this episode's own
    verified figures. UNCOATED: every surface throws back ~4%, so
    the double bounces land on the sensor as a chain of aperture
    ghosts along the sun-centre axis, and the scattered light
    veils the whole frame — a warm lift, strongest near the sun,
    that raises the shadows and drops the contrast. COATED: the
    photograph itself, contrast intact, the ghosts down to ~1/16
    and tinted with the coating's residual magenta-green. The
    ghost stamps are amplified relative to a strict 0.04 x 0.04
    of scene luminance because the sun in the frame is clipped
    far above the scene — they are the chain a real uncoated
    lens shows against the sun, sized to read at phone size.
    No sharpening anywhere: the coated frame is the untouched
    photograph."""
    if _DEMO:
        return _DEMO["u"], _DEMO["c"]
    src = Image.open(os.path.join(CLIPS, "demo-lake.png")).convert("RGB")
    src = src.resize((W, H), Image.LANCZOS)
    a = np.asarray(src).astype(np.float32) / 255.0
    sun = np.array([0.59 * W, 0.395 * H], np.float32)
    ctr = np.array([W / 2, H / 2], np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d2 = ((xx - sun[0]) ** 2 + (yy - sun[1]) ** 2) / (0.55 * W) ** 2
    # veiling glare: a warm lift, strongest near the sun
    lift = 0.15 + 0.22 * np.exp(-d2)
    wash = np.array([1.0, 0.96, 0.88], np.float32)
    unc = a * (1 - lift[..., None]) + lift[..., None] * wash

    def ghost(img, s, r, gain, col):
        c = ctr + (sun - ctr) * s
        pts = []
        for k in range(8):
            ang = math.pi / 8 + k * math.pi / 4
            pts.append((c[0] + r * math.cos(ang),
                        c[1] + r * math.sin(ang)))
        lay = Image.new("L", (W, H), 0)
        ImageDraw.Draw(lay).polygon(pts, fill=255)
        lay = lay.filter(_CineIF.GaussianBlur(r * 0.35))
        m = np.asarray(lay).astype(np.float32) / 255.0
        return img + m[..., None] * (gain * np.array(col, np.float32))

    chain = [(0.60, 44, 0.50), (0.28, 32, 0.40), (-0.10, 24, 0.33),
             (-0.42, 18, 0.27), (-0.70, 13, 0.22)]
    warm = (1.0, 0.88, 0.66)
    for s, r, g in chain:
        unc = ghost(unc, s, r, g, warm)
    unc = unc + np.exp(-d2 * 5.0)[..., None] * 0.25 \
        * np.array(warm, np.float32)
    unc_i = Image.fromarray((np.clip(unc, 0, 1) * 255).astype(np.uint8))
    coa = a.copy()
    tints = [(0.85, 1.0, 0.88), (1.0, 0.78, 0.95), (0.85, 1.0, 0.88),
             (1.0, 0.78, 0.95), (0.85, 1.0, 0.88)]
    for (s, r, g), tc in zip(chain, tints):
        coa = ghost(coa, s, r, g * 0.06, tc)
    coa_i = Image.fromarray((np.clip(coa, 0, 1) * 255).astype(np.uint8))
    _DEMO["u"], _DEMO["c"] = unc_i, coa_i
    return unc_i, coa_i


def _state_chip(im, label):
    """Small dark state chip over the demonstration photo."""
    f = F(FR, 20)
    dr = ImageDraw.Draw(im)
    w_ = int(dr.textlength(label, font=f)) + 26
    chip = Image.new("RGBA", (w_, 36), (0, 0, 0, 0))
    cd = ImageDraw.Draw(chip)
    cd.rounded_rectangle([0, 0, w_ - 1, 35], 9, fill=(10, 10, 14, 190))
    im.paste(chip, (36, 36), chip)
    text_a(im, (49, 54), label, f, FG, 1.0, anchor="lm")


_OPEN_CACHE = {}


def _opening_plate(coat_u):
    """Beat 1 opening (Dec 31, 2026 — owner hybrid ruling): the
    cinematic plate itself, full-frame — a genuine photograph of a
    lens under a warm source. The uncoated state is that same
    photograph with bare glass's veiling wash and bloom simulated
    over the front element (the episode's own demonstration idiom,
    gains from its ~4%-per-surface figures; disclosed in
    source.md); as coat_u sweeps the wash dies and the photograph
    stands clean — the film landing, shown on a photograph. The
    glossy ray-traced hero element that used to be keyed over
    this plate (fake-3D-over-photo) is gone; scene_open is no
    longer called. The wash/bloom fields are static in frame
    space and computed once; the plate's own slow push-in keeps
    the element inside them."""
    if "bg" not in _OPEN_CACHE:
        _OPEN_CACHE["bg"] = _PlateBG(_CINE_PLATE, W, H)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        # the plate is dark, so the wash is scaled to it: a gentle
        # frame-wide veil plus a stronger milky lift over the
        # element — veiling glare, not fog
        d2 = ((xx - 575.0) ** 2 + (yy - 340.0) ** 2) / (0.42 * W) ** 2
        lift = 0.04 + 0.13 * np.exp(-d2)
        _OPEN_CACHE["lift"] = lift[..., None]
        _OPEN_CACHE["wash"] = np.array([1.0, 0.96, 0.88], np.float32)
        d2e = ((xx - 575.0) ** 2 + (yy - 340.0) ** 2) / 250.0 ** 2
        _OPEN_CACHE["bloom"] = (np.exp(-d2e * 3.0)[..., None] * 0.10
                                * np.array([1.0, 0.9, 0.7], np.float32))
    b = _OPEN_CACHE["bg"].next() / 255.0
    if coat_u >= 0.999:
        return Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8))
    lift = _OPEN_CACHE["lift"]
    unc = b * (1 - lift) + lift * _OPEN_CACHE["wash"] + _OPEN_CACHE["bloom"]
    out = unc * (1.0 - coat_u) + b * coat_u
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))


# ==================================================================
# BEAT 1 — Four Percent, Multiplied
# ==================================================================
def beat1(t):
    A = anchors(1)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[2]:
        # OPENING (Dec 31, 2026 — owner hybrid ruling): the plate
        # photograph full-frame; bare glass's glare is simulated
        # over its front element and melts as the film lands
        # (coat_u, the opening's original sweep). Panel-flagged:
        # the photograph is used exactly as graded, never keyed.
        _PANEL_FLAG[0] = True
        coat_u = ease((t - 2.5) / 9.0)
        im = _opening_plate(coat_u).convert("RGBA")
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease(t / 0.8))
        text_a(im, (110, 84), "Every surface has been quietly taxing the light",
               f_big, FG, hdr_gate(t))
        if t >= A[1]:
            _chip(im, dr, (830, 128, 1180, 216), "Bare glass, head-on",
                  "About 4% thrown back", ease((t - A[1]) / 0.6))
        return im
    if t < A[5]:
        # 2D CONSTRUCTION (Dec 28 standard): the tax ladder is a
        # diagram — clean dark panel, no dimmed element under it.
        _PANEL_FLAG[0] = True
        im = panel_image()
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "Four percent, multiplied", f_big, FG,
               ease((t - A[2]) / 0.6))
        # ten surfaces, the bar shrinking at every one
        x0, y = 190, 300
        val = 1.0
        steps = 10
        upto = steps if t >= A[4] else (5 if t >= A[3] else 3)
        for i in range(upto):
            x = x0 + i * 92
            hgt = 190 * val
            dr.rectangle([x, y + 190 - hgt, x + 52, y + 190],
                         fill=mix(BG, GOLD, 0.9), outline=GLASS_EDGE, width=3)
            text_a(im, (x + 26, y + 214), f"{round(val * 100)}", F(FR, 17),
                   MUT, 1.0, anchor="mm")
            val *= 0.96
        dr.line([x0 - 20, y + 190, x0 + 920, y + 190], fill=MUT, width=3)
        text_a(im, (x0, y - 44), "Light arriving at each surface (%)", f_sm,
               MUT, 1.0)
        if t >= A[3]:
            text_a(im, (W / 2, 144), "A dozen or more surfaces where glass meets air",
                   f_lab, FG, ease((t - A[3]) / 0.6), anchor="mm")
        if t >= A[4]:
            _chip(im, dr, (760, 520, 1140, 608), "After ten surfaces",
                  "Barely two-thirds arrives", ease((t - A[4]) / 0.6))
        return im
    # Dec 31, 2026 (owner direction): the 3D flare scene is gone —
    # glossy fake-3D elements over a lens photograph broke the
    # Dec 28 construction standard. The stolen light is now a
    # clean flat 2D construction on the panel (true-profile
    # elements, the transmitted bundle, one ghost bounce drawn
    # true, the wash and ghost spots on the sensor), and from
    # A[7] the episode SHOWS the thing itself: one photograph
    # into the sun, uncoated, then coated (see _demo_frames).
    # Panel mode throughout: frames are used exactly as drawn.
    _PANEL_FLAG[0] = True
    if t < A[7]:
        im = panel_image()
        dr = ImageDraw.Draw(im)
        fa = ease((t - A[5]) / 0.6)
        text_a(im, (480, 144), "The stolen light does not leave — it bounces inside the barrel",
               f_lab, FG, fa, anchor="mm")
        cy = 380
        for cx, ht, kind in ((300, 24, "biconvex"), (480, 20, "meniscus"),
                             (660, 27, "biconvex")):
            poly = _elem_pts(cx, cy, 150, ht, kind)
            dr.polygon(poly, fill=mix(GROUND, GLASS_FILL, fa))
            dr.line(poly + [poly[0]], fill=mix(GROUND, GLASS_EDGE, fa),
                    width=3)
        dr.rectangle([1024, cy - 150, 1036, cy + 150],
                     fill=mix(GROUND, PANEL, fa),
                     outline=mix(GROUND, EDGE, fa), width=3)
        text_a(im, (1030, cy + 178), "Sensor", f_sm, MUT, fa, anchor="mm")
        # the transmitted bundle: parallel through the train,
        # then bent to the focal point on the sensor
        for yy in (300, 380, 460):
            _ray2d(im, [(60, yy), (700, yy), (1030, 395)], GOLD, 6,
                   alpha=fa)
        # the ghost path: off the third element's front surface,
        # back to the second, forward again — landing off-axis
        ga = ease((t - A[5] - 0.35) / 0.6)
        if ga > 0:
            _ray2d(im, [(646, 318), (494, 262), (1030, 478)],
                   (255, 140, 70), 5, alpha=ga)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            ld.ellipse([946, 246, 1034, 524], fill=(255, 240, 210, 34))
            for gy, gr in ((478, 15), (300, 10), (408, 8)):
                ld.ellipse([1030 - gr, gy - gr, 1030 + gr, gy + gr],
                           fill=(255, 170, 90, 150))
            lay = lay.filter(_CineIF.GaussianBlur(10))
            if ga < 0.999:
                lay.putalpha(lay.split()[3].point(
                    lambda v: int(v * ga)))
            im.alpha_composite(lay)
        if t >= A[6]:
            text_a(im, (880, 606), "Flare — a wash that lifts the shadows",
                   f_sm, FG, ease((t - A[6]) / 0.6), anchor="mm")
        return im
    # the demonstration: the same frame into the sun — uncoated
    # while the narration names the disease, crossfading to
    # coated as the closing line lands
    unc, coa = _demo_frames()
    seg = seg_dur(1)
    span = max(0.1, seg - A[8])
    fu = ease((t - (A[8] + 0.45 * span)) / (0.35 * span))
    if fu <= 0.0:
        im = unc.copy().convert("RGBA")
    elif fu >= 1.0:
        im = coa.copy().convert("RGBA")
    else:
        im = Image.blend(unc, coa, fu).convert("RGBA")
    dr = ImageDraw.Draw(im)
    # the caption sits over bright sky: a soft dark pill behind it
    # (the chip idiom) keeps it legible over the photograph
    _ga = ease((t - A[7]) / 0.6)
    if _ga > 0:
        _gt = "Ghosts — copies of the aperture itself"
        _gw = dr.textlength(_gt, font=f_sm)
        pill = Image.new("RGBA", (int(_gw) + 36, 40), (0, 0, 0, 0))
        pd = ImageDraw.Draw(pill)
        pd.rounded_rectangle([0, 0, pill.width - 1, 39], 10,
                             fill=(10, 10, 14, int(150 * _ga)))
        im.paste(pill, (int(990 - _gw / 2) - 18, 180), pill)
        dr = ImageDraw.Draw(im)
    text_a(im, (990, 200), "Ghosts — copies of the aperture itself",
           f_sm, GOLD, _ga, anchor="mm")
    _state_chip(im, "Coated" if fu >= 0.5 else "Uncoated")
    if t >= A[8]:
        _paste_band(im, ease((t - A[8]) / 0.6))
        _band_fit(im, 610, "Point an uncoated lens at the sun and the picture goes milky and pale",
                  ease((t - A[8]) / 0.6))
    return im


# ==================================================================
# BEAT 2 — A Film a Quarter-Wave Thick
# ==================================================================
def beat2(t):
    A = anchors(2)
    # 2D CONSTRUCTION (Dec 28 standard): the thin-film stack in true
    # side profile on the clean dark panel — air above, the film as
    # a real layer with bold boundaries (thickness exaggerated, as
    # every textbook draws it), the glass block below; labels in the
    # plane beside the layers they name.
    _PANEL_FLAG[0] = True
    im = panel_image()
    dr = ImageDraw.Draw(im)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    text_a(im, (110, 84), "Give the surface a skin", f_big, FG, hdr_gate(t))
    X0, X1 = 120, 620          # the stack, side profile
    FILM_T, FILM_B = 400, 438  # film: 38 px for ~100 nm (exaggerated)
    GL_B = 575                 # glass block bottom
    HIT = (560, FILM_T)        # where the incident ray meets the film
    # glass block, then the film layer on top of it (bold boundaries)
    dr.rectangle([X0, FILM_B, X1, GL_B], fill=GLASS_FILL,
                 outline=GLASS_EDGE, width=6)
    dr.rectangle([X0, FILM_T, X1, FILM_B], fill=FILM_FILL,
                 outline=(235, 215, 255), width=5)
    # quarter-wave thickness bracket at the film's right edge
    dr.line([648, FILM_T, 648, FILM_B], fill=MUT, width=3)
    dr.line([640, FILM_T, 656, FILM_T], fill=MUT, width=3)
    dr.line([640, FILM_B, 656, FILM_B], fill=MUT, width=3)
    # in-plane region labels, left of / above the layers
    text_a(im, (150, 240), "Air", f_sm, MUT, 1.0)
    fa = ease((t - A[1]) / 0.6)
    if fa > 0:
        # the film label, two lines (same words) so its ink clears
        # the incident ray; a tick ties it to the film layer below
        text_a(im, (150, 300), "The film — about 100 nm,", f_sm,
               (190, 160, 230), fa)
        text_a(im, (150, 335), "a quarter of a wavelength", f_sm,
               (190, 160, 230), fa)
        dr.line([150, 368, 150, 394], fill=(190, 160, 230), width=3)
    # incident ray, bold gold, arrowhead at the film's front surface
    _ray2d(im, [(370, 175), HIT], GOLD, 6)
    _flip(im, HIT, 13, 1.0)
    if t >= A[2]:
        ra = ease((t - A[2]) / 0.6)
        # reflection one — off the film's front
        _ray2d(im, [HIT, (695, 245)], GOLD, 6, alpha=ra)
        text_a(im, (720, 195), "Reflection one — off the film's front",
               f_sm, GOLD, ra)
        # reflection two — the ray crosses the film, reflects off
        # the glass beneath (film-glass interface), and emerges
        # parallel, offset by the double crossing
        rb = ease((t - A[2] - 0.3) / 0.6)
        leg = (578, FILM_B)
        out2 = (596, FILM_T)
        _ray2d(im, [HIT, leg], (255, 170, 90), 5, alpha=rb,
               arrow_end=False)
        _ray2d(im, [leg, out2], (255, 170, 90), 5, alpha=rb,
               arrow_end=False)
        _flip(im, leg, 11, rb)
        _ray2d(im, [out2, (770, 245)], (255, 170, 90), 6, alpha=rb)
        text_a(im, (790, 260), "Reflection two — off the glass beneath",
               f_sm, (255, 170, 90), rb)
        # the two waves, set against each other, cancel (inset,
        # right of the stack, drawn on its own layer for the fade)
        wa = ease((t - A[2] - 0.5) / 0.6)
        if wa > 0:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            _sine(ld, 830, 1150, 350, 26, 0.0, GOLD + (255,), 3)
            _sine(ld, 830, 1150, 350, 26, math.pi, (255, 170, 90, 255), 3)
            ld.line([830, 406, 1150, 406], fill=CYAN + (255,), width=3)
            if wa < 0.999:
                lay.putalpha(lay.split()[3].point(lambda v: int(v * wa)))
            im.alpha_composite(lay)
            text_a(im, (990, 446), "Set against each other — they cancel",
                   f_sm, CYAN, wa, anchor="mm")
    # the transmitted ray goes through, strong
    _ray2d(im, [HIT, (585, GL_B), (610, 630)], (240, 240, 235), 6)
    if t >= A[3]:
        _chip(im, dr, (120, 126, 500, 214), "Thin-film interference",
              "Named in Episode 39 — the mechanism", ease((t - A[3]) / 0.6))
    if t >= A[4]:
        _chip(im, dr, (830, 470, 1180, 558), "Magnesium fluoride",
              "The classic coating — hard, durable", ease((t - A[4]) / 0.6))
        text_a(im, (880, 150), "One layer: from 4% to about 1%", f_lab, FG,
               ease((t - A[4] - 0.4) / 0.6), anchor="mm")
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "Denied its reflection, the light goes through — the lens is brighter",
                  ease((t - A[6]) / 0.6))
    # the glass label sits below the block, clear of the band line;
    # drawn last so the band backdrop never dims it (as before)
    text_a(im, (150, 650), "Glass", f_sm, MUT, 1.0)
    return im


def _sine(dr, x0, x1, ymid, amp, phase, col, width=3, waves=3.0):
    pts = []
    for i in range(81):
        x = x0 + (x1 - x0) * i / 80
        y = ymid + amp * math.sin(phase + waves * 2 * math.pi * i / 80)
        pts.append((x, y))
    dr.line(pts, fill=col, width=width)


# ==================================================================
# BEAT 3 — Layers Upon Layers
# ==================================================================
def beat3(t):
    A = anchors(3)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t >= A[5]:
        im, _cam = scene_sheen(t)
        im = im.convert("RGBA")
        dr = ImageDraw.Draw(im)
        _paste_top_band(im, ease((t - A[5]) / 0.8))
        text_a(im, (110, 84), "The colored sheen — the leftover, made visible",
               f_big, FG, ease((t - A[5]) / 0.6))
        cols = [((178, 130, 230), "Purple"), ((120, 220, 150), "Green"),
                ((255, 190, 90), "Amber")]
        for i, (c, lab) in enumerate(cols):
            if t >= A[5] + i * 0.5:
                _chip(im, dr, (120 + i * 240, 472, 320 + i * 240, 544), lab,
                      "", ease((t - A[5] - i * 0.5) / 0.5), title_col=c)
        if t >= A[7]:
            _paste_band(im, ease((t - A[7]) / 0.6))
            _band_fit(im, 610, "Not a tint, not a defect — the visible receipt of the physics",
                      ease((t - A[7]) / 0.6))
        if t >= A[8]:
            text_a(im, (W / 2, 150), "Every maker's recipe differs — a signature you can learn to read",
                   f_lab, FG, ease((t - A[8]) / 0.6), anchor="mm")
        return im
    # 2D CONSTRUCTION (Dec 28 standard): the layer stack on the
    # clean dark panel — one glass block, film layers as real
    # layers with bold boundaries; the single layer and the
    # six-layer multicoat are drawn at the SAME scale on the SAME
    # block, so the stack's growth is the visible point.
    _PANEL_FLAG[0] = True
    im = panel_image()
    dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Layers upon layers", f_big, FG, hdr_gate(t))
    if t >= A[0]:
        text_a(im, (W / 2, 144), "One layer cancels exactly — for one color, at one angle",
               f_lab, MUT, hdr_gate(t), anchor="mm")
    gy = 480
    dr.rectangle([180, gy, 700, 610], fill=GLASS_FILL,
                 outline=GLASS_EDGE, width=6)
    text_a(im, (200, 640), "Glass", f_sm, MUT, 1.0)
    cols = [(150, 120, 190), (110, 170, 220), (190, 150, 110),
            (120, 200, 170), (170, 120, 150), (140, 150, 200)]
    nshow = 6 if t >= A[2] else 1
    for i in range(nshow):
        dr.rectangle([180, gy - (i + 1) * 22, 700, gy - i * 22],
                     fill=cols[i], outline=(235, 238, 255), width=2)
    text_a(im, (460, 320), "Alternating films — the cancellations overlap",
           f_sm, FG, ease((t - A[2]) / 0.6) if t >= A[2] else 0.0,
           anchor="mm")
    # spectrum bar: covered across the whole visible band
    sx0, sx1, sy = 220, 1060, 250
    for i in range(60):
        u = i / 59
        hue = 270 - 270 * u
        import colorsys
        r, g, b = colorsys.hsv_to_rgb(hue / 360.0, 0.75, 0.95)
        dr.line([sx0 + (sx1 - sx0) * u, sy, sx0 + (sx1 - sx0) * u, sy + 26],
                fill=(int(r * 255), int(g * 255), int(b * 255)), width=15)
    text_a(im, (640, sy - 30), "The whole visible band", f_sm, MUT, 1.0,
           anchor="mm")
    if t >= A[2]:
        _chip(im, dr, (760, 330, 1140, 418), "A good multicoated surface",
              "A few tenths of a percent reflected", ease((t - A[2] - 0.5) / 0.6))
    if t >= A[4]:
        text_a(im, (660, 668), "Never perfect everywhere at once — the leftover is not colorless",
               f_sm, GOLD, ease((t - A[4]) / 0.6), anchor="mm")
    return im


# ==================================================================
# BEAT 4 — What the Saved Light Buys
# ==================================================================
def beat4(t):
    A = anchors(4)
    f_big = F(FB, 32); f_lab = F(FB, 26); f_sm = F(FR, 21)
    if t < A[5]:
        # 2D CONSTRUCTION (Dec 31, 2026 — owner hybrid ruling):
        # the element train on the clean dark panel — seven
        # true-profile elements inside a flat barrel outline, the
        # gold bundle threading them to the sensor; the elements
        # multiply (3 -> 7 at A[1]) as the narration spends
        # surfaces freely. The 3D barrel render that stood here
        # (glossy rendered elements over the lens photograph) is
        # gone — scene_barrel is no longer called; this is beat
        # 1's flare-construction language carried to the train.
        # The sensor bar stands unlabeled: the bottom zone belongs
        # to the caption and chips below. All overlays unchanged.
        _PANEL_FLAG[0] = True
        im = panel_image()
        dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "What the saved light buys", f_big, FG, hdr_gate(t))
        cy = 370
        dr.rounded_rectangle([150, cy - 150, 1010, cy + 150], 18,
                             outline=EDGE, width=3)
        elems = [(245, "biconvex", 130, 26), (360, "biconcave", 130, 22),
                 (475, "biconvex", 130, 24), (590, "biconvex", 130, 20),
                 (705, "biconcave", 130, 22), (820, "biconvex", 130, 24),
                 (925, "biconvex", 118, 18)]
        upto = 7 if t >= A[1] else 3
        for i, (cx, kind, hh, ht) in enumerate(elems[:upto]):
            fa = 1.0 if i < 3 else ease((t - A[1]) / 0.6)
            if fa <= 0.0:
                continue
            poly = _elem_pts(cx, cy, hh, ht, kind)
            dr.polygon(poly, fill=mix(GROUND, GLASS_FILL, fa))
            dr.line(poly + [poly[0]], fill=mix(GROUND, GLASS_EDGE, fa),
                    width=3)
        dr.rectangle([1055, cy - 150, 1067, cy + 150],
                     fill=PANEL, outline=EDGE, width=3)
        for yy in (cy - 80, cy, cy + 80):
            _ray2d(im, [(60, yy), (950, yy), (1061, cy)], GOLD, 6)
        if A[1] <= t < A[3]:
            # caption is end-gated at A[3]: from A[3] the Eyeglasses /
            # Solar cells chip row (y 540..628) owns the bottom zone —
            # the chips sat on this caption's ends at y=550 (M5, one
            # owner per baseline, same gate as the band line below).
            text_a(im, (575, 550), "More elements, more surfaces — spent freely",
                   f_lab, FG, ease((t - A[1]) / 0.6), anchor="mm")
        if A[2] <= t < A[3]:
            # band line is end-gated at A[3]: from A[3] the Eyeglasses /
            # Solar cells chip row owns the bottom zone (one owner per
            # baseline, M5) — the chips sit at y 540..628 over y=610.
            _paste_band(im, ease((t - A[2]) / 0.6))
            _band_fit(im, 610, "Uncoated, the zoom would photograph like a flashlight in fog",
                      ease((t - A[2]) / 0.6))
        if t >= A[3]:
            _chip(im, dr, (120, 540, 460, 628), "Eyeglasses",
                  "The same films, on the face", ease((t - A[3]) / 0.6),
                  title_col=FG)
            _chip(im, dr, (820, 540, 1160, 628), "Solar cells",
                  "The same films, drinking sunlight",
                  ease((t - A[3] - 0.3) / 0.6), title_col=FG)
        if t >= A[4]:
            text_a(im, (W / 2, 150), "A surface costs a few tenths of a percent",
                   f_lab, GOLD, ease((t - A[4]) / 0.6), anchor="mm")
        return im
    # 2D CONSTRUCTION (Dec 28 standard): the moth's eye in side
    # profile on the clean dark panel — a glass slab whose top
    # surface carries the cone forest in profile, a bold incident
    # ray, and a reflected stub at near-zero gain. FINAL-BEAT EXIT:
    # from the last sentence's anchor (A[7]) the whole construction
    # and its labels fade out within 1.5 s, leaving the closing
    # band line alone on the panel for the rest of the beat.
    _PANEL_FLAG[0] = True
    im = panel_image()
    dr = ImageDraw.Draw(im)
    fade = 1.0 - ease((t - A[7]) / 1.5) if t >= A[7] else 1.0
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    # glass slab in profile: top surface at y=440, base at y=530
    ld.rectangle([140, 440, 1140, 530], fill=GLASS_FILL + (255,),
                 outline=GLASS_EDGE + (255,), width=6)
    # the cone forest in profile: triangles on the top surface
    greens = [(128, 196, 152, 255), (86, 148, 118, 255)]
    ci = 0
    for cx in range(188, 1141, 48):
        ld.polygon([(cx - 19, 440), (cx + 19, 440), (cx, 376)],
                   fill=greens[ci % 2], outline=(220, 255, 230, 255),
                   width=2)
        ci += 1
    # incident ray onto a cone tip, bold gold; the reflection is a
    # faint stub — almost nothing comes back
    _ray2d(lay, [(1040, 190), (760, 376)], GOLD, 6)
    ld.line([(760, 376), (640, 300)], fill=GOLD + (70,), width=3)
    if fade < 0.999:
        lay.putalpha(lay.split()[3].point(lambda v: int(v * fade)))
    im.alpha_composite(lay)
    text_a(im, (110, 130), "The newest coatings copy a moth's eye", f_lab, FG,
           ease((t - A[5]) / 0.6) * fade)
    text_a(im, (140, 270), "Bumps smaller than a wavelength of light",
           f_sm, FG, ease((t - A[5]) / 0.6) * fade)
    text_a(im, (560, 240), "Almost nothing bounces", f_sm, GOLD,
           ease((t - A[5] - 0.5) / 0.6) * fade)
    if t >= A[6]:
        _paste_band(im, ease((t - A[6]) / 0.6))
        _band_fit(im, 610, "Do not fight the reflection — arrange for it to cancel itself",
                  ease((t - A[6]) / 0.6))
    # the softens line sits at y=568, inside the band backdrop's
    # ramp — drawn after the band block so the backdrop never dims
    # it (it still fades out with the construction at A[7])
    text_a(im, (640, 568), "The surface softens — until there is almost nothing left to reflect from",
           f_sm, MUT, ease((t - A[5] - 0.3) / 0.6) * fade, anchor="mm")
    return im


# ==================================================================
# RENDER — stream frames to ffmpeg (rawvideo pipe), full segment
# length per beat at native 30 fps.
# ==================================================================
_BEATS = {1: beat1, 2: beat2, 3: beat3, 4: beat4}



# ============================================================
# CINEMATIC PLATE BACKDROP (Dec 28, 2026 — owner redo: "use the
# cinematic"). Every scene is composited over the episode's
# generated cinematic plate: the plate replaces the bare black
# background (smooth luminance key on the scene frame) and is
# graded dark/soft so the computed optics and all text stay
# legible and in the Ep1 photographic register. Narration, text
# wording, gating, timings and durations are untouched.
# ============================================================
from PIL import ImageFilter as _CineIF  # noqa: E402
_CINE_PLATE = os.path.join(CLIPS, "plate-bloom.mp4")


class _PlateBG:
    """Sequential looping reader for the cinematic plate, graded."""

    def __init__(self, path, w, h):
        self.w, self.h, self.path = w, h, path
        self.proc = None

    def _open(self):
        vf = (f"scale={self.w}:{self.h}:force_original_aspect_ratio=increase,"
              f"crop={self.w}:{self.h},gblur=sigma=1.3")
        self.proc = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", self.path,
             "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-r", "30", "-"],
            stdout=subprocess.PIPE)

    def next(self):
        n = self.w * self.h * 3
        if self.proc is None:
            self._open()
        buf = self.proc.stdout.read(n)
        if len(buf) < n:
            self._open()
            buf = self.proc.stdout.read(n)
        a = np.frombuffer(buf, dtype=np.uint8).astype(np.float32)
        return a.reshape(self.h, self.w, 3) * 0.46


_PLATE_CACHE = {}


def _cine(im):
    """Composite one rendered scene frame over the cinematic plate."""
    im = im.convert("RGB")
    w, h = im.size
    if (w, h) not in _PLATE_CACHE:
        _PLATE_CACHE[(w, h)] = _PlateBG(_CINE_PLATE, w, h)
    b = _PLATE_CACHE[(w, h)].next()
    a = np.asarray(im).astype(np.float32)
    lum = a.max(axis=2, keepdims=True)
    m = np.clip((lum - 20.0) / 44.0, 0.0, 1.0)
    m = m * m * (3.0 - 2.0 * m)
    return Image.fromarray(np.clip(b * (1.0 - m) + a * m, 0, 255).astype(np.uint8))


def render(idx, fn):
    d = seg_dur(idx)
    n = int(math.ceil(d * FPS)) + 2
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30", out],
        stdin=subprocess.PIPE)
    for k in range(n):
        _PANEL_FLAG[0] = False
        raw = fn(k / FPS)
        # panel-mode frames (2D constructions) bypass the plate
        # composite: the clean dark panel IS the ground (standard §1)
        frame = raw.convert("RGB") if _PANEL_FLAG[0] else _cine(raw)
        proc.stdin.write(frame.tobytes())
        if k % 300 == 0:
            print(f"  beat{idx} frame {k}/{n}", flush=True)
    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed for beat{idx}")
    print("animated clip", out, f"({n} frames, {n / FPS:.2f}s)", flush=True)


if __name__ == "__main__":
    import sys
    only = [int(a) for a in sys.argv[1:]]
    for i in (1, 2, 3, 4):
        if only and i not in only:
            continue
        render(i, _BEATS[i])
    print("CLIPS DONE")
