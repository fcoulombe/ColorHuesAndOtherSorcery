"""Photographic aberration demonstrations for the Lens Aberration
episode (Ep48) — owner direction, Dec 31, 2026: "you show patterns
but it'd be real useful if you could show the aberrations on a
photograph or an image."

ONE photograph carries every demonstration in beats 1-3:
clips/plate-photo.jpg — a dusk street plate (globe lamps as point
sources at many radii, stone facades and an iron railing for
straight lines, bare backlit branches across the top, a bicycle's
spoked wheels). Each aberration below is an honest image-space
simulation of the same physics the narration states:

- spherical: convolution with a disc-with-a-bright-heart PSF
  (a tight core plus a broad soft disc), uniform over the frame —
  it lives on the axis too.
- longitudinal chromatic: the red and blue channel copies are
  defocused (blurred) by different amounts while green — the
  focus colour — stays sharp; the purple/green fringe on
  high-contrast edges is the difference of the two blurs.
- lateral chromatic: the colour copies differ in magnification —
  each channel is resampled at a slightly different radial scale
  about the centre, so the copies agree at the centre and slide
  apart toward the corners.
- coma: a spatially varying comet PSF — every point spreads into
  a bright head with a fan tail along the radial direction, the
  spread growing with distance from the axis (an accumulation of
  copies displaced along each pixel's own radial direction,
  progressively blurrier and fainter along the fan).
- astigmatism: direction-selective blur — one state blurs along
  the field-radial direction only (lines running that way
  survive, the perpendicular family smears), the other along
  the tangential direction. The two line foci, shown on the
  episode's own spoked wheel.
- field curvature: a radial sharpness falloff whose in-focus
  ring can be swept — focus the centre and the corners swim;
  rack the ring outward and the corners hold while the centre
  lets go.
- distortion: a pure radial remap (no blur) — barrel and
  pincushion as opposite signs of the same cubic term, straight
  lines bowing while everything stays sharp.

Amplitudes are demonstrative (a teaching lens, worse than a good
real one) but every effect's SHAPE is the true one; the source
record in source.md notes the amplification. PIL + numpy + stdlib
only, per the build rules. All heavy states are cached; the
per-frame calls in make_clips.py only quantize a parameter and
fetch (or blend) cached images.
"""

import math
import os

import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
PHOTO_PATH = os.path.join(HERE, "clips", "plate-photo.jpg")
W, H = 1280, 720
CX, CY = W / 2.0, H / 2.0

_CACHE = {}


def photo():
    """The plate at working size (1280x720), cached."""
    if "photo" not in _CACHE:
        im = Image.open(PHOTO_PATH).convert("RGB")
        if im.size != (W, H):
            im = im.resize((W, H), Image.LANCZOS)
        _CACHE["photo"] = im
    return _CACHE["photo"]


def _f(img):
    return np.asarray(img, np.float32) / 255.0


def _p(a):
    return Image.fromarray((np.clip(a, 0.0, 1.0) * 255.0).astype(np.uint8),
                           "RGB")


def _blend(a, b, u):
    return a * (1.0 - u) + b * u


def _rgrid(w, h, cx, cy):
    """Normalized radius (1.0 at the frame corner) and unit
    radial vectors for an image of size (w, h) about (cx, cy)."""
    key = ("rgrid", w, h, cx, cy)
    if key not in _CACHE:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        dx, dy = xx - cx, yy - cy
        r = np.hypot(dx, dy)
        rn = r / math.hypot(max(cx, w - cx), max(cy, h - cy))
        ux = np.where(r > 0, dx / np.maximum(r, 1e-6), 0.0)
        uy = np.where(r > 0, dy / np.maximum(r, 1e-6), 0.0)
        _CACHE[key] = (rn, ux, uy)
    return _CACHE[key]


def _sample(arr, xs, ys):
    """Bilinear sample of a float image at float coordinates."""
    h, w = arr.shape[:2]
    xs = np.clip(xs, 0, w - 1.001)
    ys = np.clip(ys, 0, h - 1.001)
    x0 = xs.astype(np.int32)
    y0 = ys.astype(np.int32)
    fx = (xs - x0)[..., None]
    fy = (ys - y0)[..., None]
    Ia = arr[y0, x0]
    Ib = arr[y0, x0 + 1]
    Ic = arr[y0 + 1, x0]
    Id = arr[y0 + 1, x0 + 1]
    return (Ia * (1 - fx) * (1 - fy) + Ib * fx * (1 - fy)
            + Ic * (1 - fx) * fy + Id * fx * fy)


# ------------------------------------------------------------------
# Spherical aberration — disc-with-a-bright-heart PSF, everywhere.
# ------------------------------------------------------------------
def _spherical_full():
    if "sph_full" not in _CACHE:
        im = photo()
        core = _f(im.filter(ImageFilter.GaussianBlur(1.1)))
        disc = _f(im.filter(ImageFilter.GaussianBlur(6.0)))
        halo = _f(im.filter(ImageFilter.GaussianBlur(13.0)))
        a = _f(im)
        _CACHE["sph_mid"] = _p(_blend(a, 0.45 * a + 0.35 * core
                                       + 0.20 * disc, 0.85))
        _CACHE["sph_full"] = _p(0.27 * a + 0.28 * core + 0.33 * disc
                                 + 0.12 * halo)
    return _CACHE["sph_full"]


def spherical(strength):
    """strength 0..1 — 0 is the polite fiction (sharp), ~0.5 the
    circle of least confusion (smallest disc), 1 the full miss."""
    s = min(1.0, max(0.0, strength))
    key = ("sph", round(s * 24))
    if key not in _CACHE:
        full = _spherical_full()
        mid = _CACHE["sph_mid"]
        if s <= 0.5:
            out = Image.blend(photo(), mid, s * 2.0)
        else:
            out = Image.blend(mid, full, (s - 0.5) * 2.0)
        _CACHE[key] = out
    return _CACHE[key]


# ------------------------------------------------------------------
# Longitudinal chromatic aberration — unequal channel defocus.
# ------------------------------------------------------------------
def loca(strength):
    s = min(1.0, max(0.0, strength))
    key = ("loca", round(s * 12))
    if key not in _CACHE:
        im = photo()
        if "loca_full" not in _CACHE:
            r, g, b = im.split()
            # focus is taken for the green: red (longest focus)
            # blurs most, blue (shortest) blurs less but is also
            # out — the asymmetry is what paints one side of an
            # edge purple and the other green.
            rf = r.filter(ImageFilter.GaussianBlur(3.1))
            bf = b.filter(ImageFilter.GaussianBlur(2.1))
            _CACHE["loca_full"] = Image.merge("RGB", (rf, g, bf))
        _CACHE[key] = Image.blend(im, _CACHE["loca_full"], s)
    return _CACHE[key]


# ------------------------------------------------------------------
# Lateral chromatic aberration — per-channel magnification.
# ------------------------------------------------------------------
def latca(strength):
    s = min(1.0, max(0.0, strength))
    q = round(s * 8) / 8.0
    key = ("latca", q)
    if key not in _CACHE:
        a = _f(photo())
        if q <= 0.0:
            _CACHE[key] = photo()
            return _CACHE[key]
        k = 0.0075 * q
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dx, dy = xx - CX, yy - CY
        out = np.empty_like(a)
        for ch, sc in ((0, 1.0 + k), (1, 1.0), (2, 1.0 - k)):
            out[..., ch] = _sample(a[..., ch][..., None],
                                   (CX + dx / sc), (CY + dy / sc))[..., 0]
        _CACHE[key] = _p(out)
    return _CACHE[key]


# ------------------------------------------------------------------
# Field curvature — a sweepable ring of focus.
# ------------------------------------------------------------------
def field_curvature(focus):
    """focus -1..1: -1 = centre in focus (corners swim),
    +1 = corners in focus (centre lets go)."""
    f = min(1.0, max(-1.0, focus))
    q = round(f * 12) / 12.0
    key = ("field", q)
    if key not in _CACHE:
        a = _f(photo())
        if "field_blur" not in _CACHE:
            _CACHE["field_blur"] = _f(photo().filter(
                ImageFilter.GaussianBlur(6.0)))
        rn, _ux, _uy = _rgrid(W, H, CX, CY)
        rf = 0.55 + 0.60 * q          # in-focus ring radius
        wgt = np.clip(np.abs(rn - rf) / 0.50, 0.0, 1.0) ** 1.6
        out = a * (1 - wgt[..., None]) + _CACHE["field_blur"] * wgt[..., None]
        _CACHE[key] = _p(out)
    return _CACHE[key]


# ------------------------------------------------------------------
# Distortion — pure radial remap, nothing blurs.
# ------------------------------------------------------------------
def distortion(k):
    """k in [-1, 1]: -1 full barrel, +1 full pincushion (the sign
    convention was verified on a synthetic grid: negative k bows
    straight lines outward, away from the centre)."""
    kk = min(1.0, max(-1.0, k))
    q = round(kk * 16) / 16.0
    key = ("dist", q)
    if key not in _CACHE:
        a = _f(photo())
        if q == 0.0:
            _CACHE[key] = photo()
            return _CACHE[key]
        rn, _ux, _uy = _rgrid(W, H, CX, CY)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dx, dy = xx - CX, yy - CY
        # output pixel at radius r shows the scene point at
        # r*(1 - k*0.14*rn^2): magnification falls with height
        # for barrel (k<0 pulls samples inward -> lines bow out).
        fac = 1.0 - q * 0.14 * rn * rn
        out = _sample(a, CX + dx * fac, CY + dy * fac)
        _CACHE[key] = _p(out)
    return _CACHE[key]


# ------------------------------------------------------------------
# Tile-wise spatially varying convolution (coma, astigmatism).
# ------------------------------------------------------------------
def _origins(n, tile, stride):
    if n <= tile:
        return [0]
    xs = list(range(0, n - tile + 1, stride))
    if xs[-1] != n - tile:
        xs.append(n - tile)
    return xs


def _conv_tiles(arr, kernel_at, tile=224, stride=160, pad=40):
    """Convolve a float image with a kernel that varies by tile.
    kernel_at(cx, cy) -> (K, K) float array for the tile centred
    at image coords (cx, cy). Feathered overlap-add."""
    h, w = arr.shape[:2]
    out = np.zeros_like(arr)
    wsum = np.zeros((h, w, 1), np.float32)
    win1 = np.hanning(tile + 2 * pad).astype(np.float32)
    win = np.outer(win1, win1)[..., None]
    for y0 in _origins(h, tile, stride):
        for x0 in _origins(w, tile, stride):
            tw, th = min(tile, w - x0), min(tile, h - y0)
            cx, cy = x0 + tw / 2.0, y0 + th / 2.0
            kern = kernel_at(cx, cy)
            kk = kern.shape[0]
            # extract the tile plus margin onto a fixed canvas,
            # borders filled by edge replication
            canvas = np.zeros((tile + 2 * pad, tile + 2 * pad, 3),
                              np.float32)
            sy0, sy1 = max(0, y0 - pad), min(h, y0 + tile + pad)
            sx0, sx1 = max(0, x0 - pad), min(w, x0 + tile + pad)
            dy0, dx0 = sy0 - (y0 - pad), sx0 - (x0 - pad)
            canvas[dy0:dy0 + (sy1 - sy0), dx0:dx0 + (sx1 - sx0)] = \
                arr[sy0:sy1, sx0:sx1]
            canvas[:dy0] = canvas[dy0:dy0 + 1]
            canvas[dy0 + (sy1 - sy0):] = canvas[dy0 + (sy1 - sy0) - 1:
                                               dy0 + (sy1 - sy0)]
            canvas[:, :dx0] = canvas[:, dx0:dx0 + 1]
            canvas[:, dx0 + (sx1 - sx0):] = \
                canvas[:, dx0 + (sx1 - sx0) - 1:dx0 + (sx1 - sx0)]
            shp = canvas.shape[:2]
            K = np.fft.rfft2(kern, s=shp)
            conv = np.empty_like(canvas)
            for ch in range(3):
                conv[..., ch] = np.fft.irfft2(
                    np.fft.rfft2(canvas[..., ch]) * K, s=shp)
            conv = np.roll(conv, (-(kk // 2), -(kk // 2)), axis=(0, 1))
            wgt = win[pad:pad + th, pad:pad + tw]
            out[y0:y0 + th, x0:x0 + tw] += \
                conv[pad:pad + th, pad:pad + tw] * wgt
            wsum[y0:y0 + th, x0:x0 + tw] += wgt
    return out / np.maximum(wsum, 1e-6)


def _gauss_kernel(size, sx, sy, ang):
    """Anisotropic gaussian kernel, major axis sx along ang."""
    r = size // 2
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1].astype(np.float32)
    ca, sa = math.cos(ang), math.sin(ang)
    u = xx * ca + yy * sa
    v = -xx * sa + yy * ca
    k = np.exp(-(u * u / (2 * sx * sx) + v * v / (2 * sy * sy)))
    return (k / k.sum()).astype(np.float32)


# ------------------------------------------------------------------
# Coma — comet PSF growing with radius, tails radial. Built as an
# accumulation of displaced, progressively blurrier copies of the
# frame: copy j is shifted along each pixel's own radial
# direction by d_j * rn^1.2 (nothing moves at the centre, the
# fan lengthens outward) and blurred by sigma_j; the weights
# fall along the fan, so every point keeps a bright head and
# grows a tail. A radial mask keeps the on-axis region clean.
# ------------------------------------------------------------------
def coma(strength):
    s = min(1.0, max(0.0, strength))
    q = round(s * 8) / 8.0
    key = ("coma", q)
    if key not in _CACHE:
        if q <= 0.0:
            _CACHE[key] = photo()
            return _CACHE[key]
        a = _f(photo())
        rn, ux, uy = _rgrid(W, H, CX, CY)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        grow = rn ** 1.2
        acc = np.zeros_like(a)
        wsum = 0.0
        steps = 8
        for j in range(steps + 1):
            u = j / steps
            d = q * 170.0 * u ** 1.25
            wgt = (1.0 - u) ** 0.9 + (0.55 if j == 0 else 0.0)
            moved = _sample(a, xx - ux * d * grow, yy - uy * d * grow)
            sig = 1.0 + 4.5 * u
            if sig > 0.85:
                moved = _f(_p(moved).filter(
                    ImageFilter.GaussianBlur(sig)))
            acc += moved * wgt
            wsum += wgt
        acc /= wsum
        m = np.clip((rn - 0.06) / 0.30, 0.0, 1.0)
        m = (m * m * (3.0 - 2.0 * m))[..., None]
        _CACHE[key] = _p(a * (1.0 - m) + acc * m)
    return _CACHE[key]


# ------------------------------------------------------------------
# Astigmatism — the bicycle wheel's two line foci.
# Wheel crop in working-size coords; hub from the plate itself.
# ------------------------------------------------------------------
WHEEL_BOX = (815, 432, 1275, 597)      # (x0, y0, x1, y1) at 1280x720
WHEEL_HUB = (1098, 518)                # rear-wheel hub, same coords


def _astig_state(along_radial):
    key = ("astig", along_radial)
    if key in _CACHE:
        return _CACHE[key]
    x0, y0, x1, y1 = WHEEL_BOX
    crop = photo().crop((x0, y0, x1, y1))
    # presentation lift only: the wheel sits in the plate's
    # darkest corner and the line families must read at panel size
    a = np.clip(_f(crop) * 1.35, 0.0, 1.0)

    def kernel_at(cx, cy):
        # the tangential/sagittal directions belong to the FIELD
        # (the frame's centre), not to the wheel's hub: across
        # this small crop they are near-uniform, which is the
        # textbook spoked-wheel situation.
        ang = math.atan2((cy + y0) - CY, (cx + x0) - CX)
        if not along_radial:
            ang += math.pi / 2.0
        return _gauss_kernel(29, 6.0, 0.85, ang)

    out = _conv_tiles(a, kernel_at, tile=160, stride=120, pad=24)
    _CACHE[key] = _p(out)
    return _CACHE[key]


def astigmatism(phase):
    """phase 0..1: 0 = the radial line focus (blur runs along the
    field-radial direction, so lines running radially survive
    and the tangential family smears), 1 = the tangential line
    focus (the reverse). On the wheel: one family of its lines
    sharp, or the other — never both."""
    u = min(1.0, max(0.0, phase))
    return Image.blend(_astig_state(True), _astig_state(False), u)
