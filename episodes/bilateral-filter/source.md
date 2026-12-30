# Source anchors — What is a Bilateral Filter? (Ep108, series finale)

Carried from the approved draft's fact record
(files/doc-review/ep111-bilateral-filter-script-draft-2026-12-20.md).
Wikipedia base: "Bilateral filter" (fetched Dec 20, 2026), governed
by the primary it cites: Tomasi & Manduchi, "Bilateral Filtering
for Gray and Color Images," ICCV 1998, pp. 839–846,
doi:10.1109/ICCV.1998.710815. Durand & Dorsey 2002 anchors the HDR
use (ACM Transactions on Graphics 21(3), pp. 257–266).

- Definition: a non-linear, edge-preserving, noise-reducing
  smoothing filter; each pixel is replaced by a weighted average
  of nearby pixels, weights depending on BOTH Euclidean distance
  and radiometric difference — beat 1, in plain words.
- Filtered value: (1/Wp)·Σ I(xi)·fr(‖I(xi) − I(x)‖)·gs(‖xi − x‖),
  Wp = sum of the same products — beat 2's product of a spatial
  (domain) Gaussian gs and a range Gaussian fr, and beat 2's
  per-pixel re-normalization (worked form w = exp(−d²/2σd² −
  ΔI²/2σr²), output = Σ I·w / Σ w).
- Parameters (article): as σr increases the bilateral filter
  becomes gradually equivalent to Gaussian blur; as σd increases,
  larger features get smoothened — beat 3's two dials and limit
  argument (narration's "toward the infinite" is the limiting
  statement; see the draft's flag 3).
- Limitations (article): staircase effect (intensity plateaus,
  cartoon-like) and gradient reversal (false edges) — beat 3's
  close. Remedies/alternatives recorded, not taught: scaled
  bilateral filter; guided filter.
- HDR use: Durand & Dorsey 2002, fast bilateral filtering for
  HDR display — base/detail decomposition for tone mapping;
  narration dates it (2002) without naming the authors.
- PRODUCTION RULES from the draft's flags: (1) "not, strictly, a
  convolution" is the section's framing — a position, not a
  consensus (adaptive/data-dependent convolution is the other
  defensible framing); the episode keeps the section's line.
  (2) Tomasi & Manduchi are credited with the bilateral filter
  as defined and named — NOT with edge-preserving smoothing
  itself (Beltrami-flow short-time kernel and Perona–Malik
  anisotropic diffusion predate it). (3) Withheld from narration
  and screen: the exact weight formula in symbols beyond the
  two-Gaussian product, Poisson-disk fast subsampling (Banterle
  et al. 2011), mesh/volume extensions, and the implementation
  shelf (Photoshop Surface Blur, GIMP Selective Gaussian Blur,
  OpenCV bilateralFilter). Guided filter (He, Sun & Tang 2010)
  and domain transform (Gastal & Oliveira 2011) are named in
  beat 4's family sentence only.
