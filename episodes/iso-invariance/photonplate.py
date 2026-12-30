"""Photon computation composited into photographic plates.

Created Dec 28, 2026 under the owner's redirect ("Can't you just
use the cinematic?"): every sequence is built the Ep1 way — a
cinematic photographic plate is the base register, and the
computed element (Poisson photon accumulation; the two-gain
invariance comparison) is composited INTO the plate, graded to
match. No naked synthetic renders.

PlatePhotons keeps a per-sensor-cell Poisson count of the
photons a plate's scene would deliver (rate map = the plate's
own luminance). The displayed frame is the plate multiplied by
counts/expectation per cell, so the expectation is the plate
itself and the deviation is pure shot noise: sparse and wobbly
in the shadows early, converging as counts grow — computed,
never speckled on. Wobble readouts are measured from the counts
themselves (per-cell residuals against expectation).
"""
import numpy as np
from PIL import Image

W, H = 1280, 720


def _lum(rgb):
    a = rgb.astype(np.float64) / 255.0
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def bright_ref(pr, tries=(6.0, 4.0, 8.0, 2.0)):
    """The plate fades in from black; pick a fully-exposed frame
    as the photon rate map's reference."""
    best, best_lum = None, -1.0
    for tt in tries:
        fr = pr.frame(tt)
        l = float(np.asarray(fr.convert("L"), dtype=np.float64).mean())
        if l > best_lum:
            best, best_lum = fr, l
        if l > 25:
            break
    return best


class PlatePhotons:
    """Poisson photon accumulation over a photographic plate.

    ref_img: the plate frame the rate map is taken from.
    rate: photons per second on a cell at luminance 1.0.
    qe: quantum efficiency — each landed photon converts to an
    electron with this fixed chance (binomial thinning of the
    actual counts).
    """

    SW, SH = 160, 90  # sensor grid (cells of 8x8 screen px)

    def __init__(self, ref_img, rate=9.0, qe=0.8, seed=20261228):
        small = ref_img.convert("RGB").resize((self.SW, self.SH),
                                              Image.BILINEAR)
        self.lum = _lum(np.asarray(small))
        self.rate = rate
        self.qe = qe
        self.rng = np.random.default_rng(seed)
        self.counts = np.zeros((self.SH, self.SW), dtype=np.float64)
        self.electrons = 0
        self.t = 0.0
        # fixed read-noise fields for the split view (rolled once:
        # they are part of the capture being compared)
        rn = np.random.default_rng(seed + 7)
        self._rn_u = rn.normal(0.0, 0.5, (self.SH, self.SW))
        self._rn_d = rn.normal(0.0, 0.4, (self.SH, self.SW))
        self.shadow_patch, self.bright_patch = self._find_patches()

    def _find_patches(self):
        """(darkest, brightest) 24x14-cell blocks of the rate map,
        so the measured readouts describe this plate's own
        shadows and highlights."""
        bh, bw = 14, 24
        best = {}
        for want in ("min", "max"):
            bv, bp = None, (slice(58, 72), slice(52, 76))
            for y in range(0, self.SH - bh + 1, 7):
                for x in range(0, self.SW - bw + 1, 8):
                    v = self.lum[y:y + bh, x:x + bw].mean()
                    if bv is None or (want == "min" and v < bv) \
                            or (want == "max" and v > bv):
                        bv, bp = v, (slice(y, y + bh), slice(x, x + bw))
            best[want] = bp
        return best["min"], best["max"]

    def advance(self, dt):
        self.t += dt
        new = self.rng.poisson(self.rate * self.lum * dt).astype(np.float64)
        self.counts += new
        if new.sum() > 0:
            self.electrons += int(self.rng.binomial(int(new.sum()), self.qe))

    def _mult(self, mult_grid, size):
        up = Image.fromarray(
            (np.clip(mult_grid, 0, 3.99) * 64).astype(np.uint8)).resize(
            size, Image.NEAREST)
        return np.asarray(up).astype(np.float64) / 64.0

    def modulate(self, img, exposure=1.0):
        """The plate with the accumulation composited in: each
        sensor cell shows plate x counts/expectation."""
        exp = max(self.rate * self.t, 1e-9)
        est = self.counts / exp
        mult = est / np.clip(self.lum, 0.02, None) * exposure
        m = self._mult(mult, img.size)
        a = np.asarray(img.convert("RGB")).astype(np.float64)
        return Image.fromarray(np.clip(a * m[..., None], 0, 255).astype(np.uint8))

    def split(self, img):
        """The invariance performance on the plate: the SAME
        accumulated counts at gain x1 brightened x8 in post (left)
        vs gain x8 at capture (right), shown side by side as the
        same centre crop of the plate at matched viewing exposure.
        Both paths share the photon counts and the upstream read
        noise; only the post path also amplifies the downstream
        read noise — the panels differ by exactly that term, and
        the shadow difference is measured off the composited
        panels."""
        exp = max(self.rate * self.t, 1e-9)
        sig = (self.counts + self._rn_u) / exp
        cap = sig * 8.0 * 0.30
        post = cap + self._rn_d / exp * 8.0 * 0.30
        crop = img.convert("RGB").crop((320, 0, 960, 720))
        panels = []
        for val in (post, cap):
            mult = val / np.clip(self.lum, 0.02, None)
            m = self._mult(mult, crop.size)
            a = np.asarray(crop).astype(np.float64)
            panels.append(np.clip(a * m[..., None], 0, 255))
        left, right = panels
        out = Image.fromarray(
            np.concatenate([left, right], axis=1).astype(np.uint8))
        sh = (slice(400, 580), slice(60, 300))
        diff = float(np.abs(left[sh] - right[sh]).mean() / 255.0 * 100.0)
        return out, diff

    def measured_wobble(self):
        """(shadow %, bright %) Poisson wobble measured from the
        accumulated counts: per-cell counts divided by their
        per-cell expectations, so the scene's structure cancels
        and only the counting noise remains."""
        exp = self.rate * self.lum * max(self.t, 1e-9)
        out = []
        for patch in (self.shadow_patch, self.bright_patch):
            e, c = exp[patch], self.counts[patch]
            m = e > 0.3
            if m.sum() < 4:
                out.append(100.0)
                continue
            r = c[m] / e[m]
            out.append(100.0 * r.std() / r.mean() if r.mean() > 0 else 100.0)
        return out[0], out[1]

    def total_counts(self):
        return int(self.counts.sum())
