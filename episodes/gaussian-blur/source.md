# Source anchors — What is Gaussian Blur? (Ep105)

Carried from the approved draft's fact record
(files/doc-review/ep105-gaussian-blur-script-draft-2026-12-20.md).
Wikipedia base: "Gaussian blur", kernel grids traced to
"Kernel (image processing)". Checked Dec 20, 2026.

- Gaussian blur: blurring by a Gaussian function (named for
  Carl Friedrich Gauss); weights fall smoothly with distance;
  sigma sets the width; truncation beyond about 3 sigma;
  surviving weights normalized to sum to one.
- 3x3 grid (1/16)[1 2 1 / 2 4 2 / 1 2 1] — the bell, sampled.
- Low-pass filter: Fourier transform of a Gaussian is another
  Gaussian; no ripples, no ringing.
- Separability: the 2D Gaussian is the product of two 1D
  Gaussians (Shapiro & Stockman, Computer Vision, 2001);
  sigma 8 -> 49-wide kernel; 49^2 = 2401 vs 49 + 49 = 98.
- Successive blurs compose by squares: 6 and 8 give 10.
- Jobs: noise reduction, pre-smoothing before edge detection
  (Laplacian of Gaussian), clean downsampling (anti-aliasing),
  phone-camera high-sensitivity shots, and the blur inside
  unsharp masking (Ep106).

PRODUCTION RULES from the draft's flags:
(1) The integer 3x3 is an APPROXIMATION of the Gaussian (the
article's sampled matrix for sigma ~0.84 differs) — on screen
it is labelled "The Bell, Sampled", never the exact Gaussian.
(2) Point sampling vs area integration at small kernels:
withheld (book note only).
(3) Fast alternatives at high sigma (box cascades, Deriche,
stack blur): withheld; separability is the only speed claim.
(4) Variance-reduction formula: not spoken, not printed.
(5) "Smoothest possible trade" is the draft's plain-language
rendering, not a quoted superlative — kept as narration only.
