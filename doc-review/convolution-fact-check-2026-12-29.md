# Convolution — claim-by-claim fact check (Dec 29, 2026)

Scope: Ep115–119 at their current numbers (Convolution Kernel, Gaussian
Blur, Sharpening, Edge Detection, Bilateral Filter). Every checkable claim
in the recorded narration (panels.py NARR, identical in script.md) was
checked against primary or reference sources. The episodes carry their own
Dec 20, 2026 fact records (each folder's source.md, anchored on the
"Kernel (image processing)", "Gaussian blur", "Unsharp masking", "Edge
detection" and "Bilateral filter" articles and the primary papers they
cite); this pass re-verified the load-bearing claims independently,
including three web checks on Dec 30, 2026 (Sobel–Feldman provenance,
Tomasi & Manduchi 1998, Durand & Dorsey 2002).

**Totals: 98 claims — 96 CORRECT · 1 IMPRECISE · 1 WRONG.**
The one WRONG is the standing Bilateral Filter close (owner's restored
finale wording — rulings pile, verified in place, NOT fixed). No British
spellings in any of the five narrations.

## Ep115 What is a Convolution Kernel? — 19 claims: 19 CORRECT · 0 IMPRECISE · 0 WRONG

- Kernel = small grid of numbers; each output pixel is a function of the
  input pixels under the grid; three by three the common size. ✓
- The same grid applies at every pixel; "kernel", "convolution matrix"
  and "mask" name the same object. ✓
- True mathematical convolution flips the grid on both axes first; most
  image software computes the un-flipped correlation; the two agree for
  symmetric grids, and for the (antisymmetric) edge detectors the
  difference is a sign, not a substance. ✓ (The section's precision
  promise, stated exactly as the source article frames it.)
- The operation runs once per color channel. ✓
- The worked table: identity leaves the picture untouched; box blur
  outputs the neighborhood average (÷9); the sharpen grid
  [0 −1 0 / −1 5 −1 / 0 −1 0] exaggerates edges; the ridge grid
  [0 −1 0 / −1 4 −1 / 0 −1 0] cancels flat areas to black and lights up
  change. ✓ (All four grids match the reference table verbatim.)
- Normalization divides by the sum of the weights and preserves average
  brightness; zero-sum grids cancel flat areas. ✓
- Border strategies named (extend, wrap, mirror, skip) are the reference
  article's list (Extend, Wrap, Mirror, Crop). ✓
- A separable M×N kernel costs M+N multiplications per pixel instead of
  M×N. ✓
- Cross-references at the current 172 order: "the edge detectors, three
  episodes from now" (Ep118 ✓); "the most useful kernel of all is
  separable — and it is next" (Ep116 ✓).

## Ep116 What is Gaussian Blur? — 19 claims: 19 CORRECT · 0 IMPRECISE · 0 WRONG

- Gaussian blur weights come from the Gaussian function, named for Carl
  Friedrich Gauss; sigma sets the width. ✓
- The 3×3 grid (1/16)·[1 2 1 / 2 4 2 / 1 2 1] is the bell sampled — an
  approximation, and labeled as such on screen ("The Bell, Sampled").
  ✓
- Truncation beyond about three sigma; surviving weights rescaled to sum
  to one. ✓
- A blur is a low-pass filter; the Fourier transform of a Gaussian is
  another Gaussian, so the falloff is smooth with no ripples or ringing,
  where the box blur's response ripples. ✓
- Parked across an edge, the hill still mixes both sides; it preserves
  boundaries "somewhat better" than the uniform blurs (hedged, and true
  for equal width — the far side's total weight is smaller). ✓
- Separability: the 2D Gaussian is the product of two 1D Gaussians; the
  two passes give the identical result. ✓
- Sigma 8 → a 49-wide kernel (2·3σ + 1); 49² = 2401 ("about twenty-four
  hundred") against 49 + 49 = 98 for the two passes. ✓ (Arithmetic
  verified.)
- Successive blurs compose by squares: σ 6 followed by σ 8 gives σ 10
  (√(36+64)). ✓
- Sigma is the one parameter; radius-style controls in tools are that
  same width reparameterized. ✓
- Jobs: noise reduction, pre-smoothing before measurement (the Laplacian
  of Gaussian), blurring before downsampling, phone cameras' dim-light
  noise reduction. ✓
- Sharpening is built from a Gaussian-blurred twin and the difference —
  and is the next episode (Ep117 ✓). ✓

## Ep117 What is Sharpening? — 20 claims: 19 CORRECT · 1 IMPRECISE · 0 WRONG

- Unsharp masking began in darkroom photography; the mask was a blurred
  ("unsharp") positive copy; sandwiched with the negative it cancels the
  broad, slow information and leaves the fine detail standing. ✓ (The
  source article's own procedural account, which the narration follows.)
- Sharpening creates no new detail; it amplifies what is recorded. ✓
- Digital form: blur a copy, compare with the original;
  sharpened = original + (original − blurred) × amount. ✓
- At an edge the difference is an overshoot/undershoot rim pair; on flat
  ground the difference is zero and nothing is added. ✓
- The blur inside is the previous episode's Gaussian; its width sets the
  rim width. ✓
- **IMPRECISE — beat 2: "the recipe collapses into a single grid, an
  identity minus a Gaussian."** Strictly the collapsed kernel is
  (1 + amount)·identity − amount·Gaussian; the sentence drops both
  coefficients. It follows the source article's own compressed phrasing
  ("USM kernel = Dirac delta minus a Gaussian blur kernel"), and the
  canned kernel shown beside it is the correct worked instance — a
  simplification, not a falsehood, but imprecise as stated.
- The canned sharpen kernel [0 −1 0 / −1 5 −1 / 0 −1 0] is the
  pre-mixed form (derived in the source from the recipe with a
  cross-shaped blur at amount 5). ✓
- Amount sets the size of each overshoot and does not affect rim width;
  Radius sets the width of the edge rims, and pushed up the rims fatten
  into halos; Threshold is the minimal brightness change that gets
  sharpened and keeps smooth areas from speckling. ✓ (Roles as in the
  reference guide; no numeric ranges are stated on screen or in
  narration, per the draft's flag.)
- Sharpening brightness/lightness only avoids color shifts at edges; an
  edge-detection mask can confine sharpening to real edges ("smart
  sharpen"). ✓
- Wide radius at low amount stops being sharpening and becomes local
  contrast. ✓ (Qualitative, as the source frames it.)
- Deconvolution: given a known blur, mathematics can attempt the true
  inverse; it is an ill-posed problem that amplifies noise; it is used
  in microscopy and astronomy, and the early Hubble pictures were
  sharpened this way before the telescope's optics were fixed. ✓
- Cross-reference: edge detection is "the next episode's whole subject"
  (Ep118 ✓). ✓

## Ep118 What is Edge Detection? — 21 claims: 21 CORRECT · 0 IMPRECISE · 0 WRONG

- An edge is any place where brightness changes — object ends, material
  changes, folds, shadow borders. ✓
- Measuring change is taking a derivative; the bare central difference
  is three cells [−1 0 +1]. ✓
- Prewitt gives the three rows three equal votes; Sobel counts the
  middle vote double (the 1, 2, 1 weighting). ✓
- **Sobel and Feldman, Stanford's artificial intelligence laboratory,
  1968, never formally published. ✓** — Web-verified Dec 30, 2026
  against Irwin Sobel's own "History and Definition of the Sobel
  Operator" (2014): a 1968 SAIL talk by Sobel and Gary Feldman,
  unpublished by them; the first printed description is the footnote in
  Duda & Hart (1973), pp. 271–272.
- Gx subtracts the left column from the right with the middle row
  counted twice and the center column zeroed, and lights up on vertical
  edges; Gy is the transposed grid for horizontal edges. ✓ (The
  on-screen grids match this stated convention exactly.)
- Each Sobel grid factors as a [1 2 1] smoothing times a [−1 0 1]
  central difference — separable, a cheap two-pass operation. ✓
- The weighting makes Sobel's answer steadier and its direction more
  even-handed than its plainer cousins (the 1968 talk's subject was
  precisely the operator's isotropy). ✓
- Purists divide the answers by 8 to restore derivative units; most
  software skips the division, and a uniform scale changes no
  conclusion. ✓
- Magnitude = √(Gx² + Gy²); the gradient direction is the direction of
  fastest brightness climb, always square across (perpendicular to) the
  edge itself. ✓
- A magnitude map is not yet an edge map: a threshold decision and a
  thinning decision remain; low thresholds flood the map with false
  edges, high thresholds break real edges into fragments; thinning
  keeps only the local peak along the gradient's direction and
  suppresses the rest, cutting edges to single-pixel curves
  (non-maximum suppression). ✓
- Canny: Gaussian smoothing, gradient measurement, thinning, and a
  two-level threshold that lets strong edges vouch for their faint
  continuations (hysteresis) — published 1986, still the reference
  implementation. ✓
- The rival family: zero crossings of the Laplacian wrapped around a
  Gaussian — the Marr–Hildreth operator — today mostly of historical
  interest. ✓
- Cross-reference: "The last filter of this section computes its weights
  fresh" (Ep119 ✓). ✓

## Ep119 What is a Bilateral Filter? — 19 claims: 18 CORRECT · 0 IMPRECISE · 1 WRONG

- Definition: each pixel is replaced by a weighted average of its
  neighbors, the weights depending on BOTH Euclidean distance and
  radiometric (brightness/color) difference. ✓
- **Tomasi and Manduchi, 1998. ✓** — Web-verified Dec 30, 2026:
  "Bilateral Filtering for Gray and Color Images," ICCV 1998 (Bombay),
  pp. 839–846.
- The weight is the product of two Gaussians — one over distance (the
  distance dial), one over value difference (the similarity dial) — and
  the weights are re-normalized at every pixel so they sum to one. ✓
- On the far side of an edge, the brightness gap collapses the weight to
  nearly nothing, so almost nothing crosses. ✓
- The color difference is measured across all three channels together,
  not channel by channel. ✓ (The 1998 paper operates on the color
  vector at once — its distance is taken in CIE-Lab; the episode's
  phrasing is a fair lay rendering of the joint measurement.)
- "Not, strictly, a convolution": with weights computed from the picture
  itself there is no fixed kernel to precompute, and no separability
  shortcut; the direct form is slow, and fast approximations became a
  research industry. ✓ (The episode's stated framing — its source.md
  records that data-dependent/adaptive convolution is the other
  defensible framing; the episode keeps the section's line, flagged at
  draft time.)
- Limit behavior: as the similarity dial opens toward infinity the
  filter becomes the Gaussian blur again; as the distance dial opens,
  ever larger features get smoothed. ✓ (The source article's parameter
  account.)
- Its own artifacts, pushed hard: the staircase effect (flat,
  cartoon-like plateaus) and gradient reversal (false edges near strong
  ones). ✓
- **Durand and Dorsey, 2002. ✓** — Web-verified Dec 30, 2026: "Fast
  Bilateral Filtering for the Display of High-Dynamic-Range Images,"
  SIGGRAPH 2002 (ACM TOG 21(3), pp. 257–266): the filter splits an HDR
  image into a base layer carrying the large-scale contrast and a
  detail layer; compressing the base fits the range to the screen
  while the detail rides through — exactly the episode's account.
- Successors in the same family: the guided filter and the domain
  transform followed (2010 / 2011; no dates claimed in narration). ✓
- **WRONG (standing rulings-pile item) — beat 4's close:** "That closes
  the convolution section… And that is where the series ends. It began
  with the admission that colors are complicated; it ends with a filter
  that looks at the picture before it decides… That is the end of
  Color, Hues, And Other Sorcery. Thank you for watching." Under the
  current 172-episode order Ep119 closes the CORE only — the Color
  Spaces and Models atlas (Ep120–133), the Blend Modes atlas
  (Ep134–158) and the Color in Software appendix (Ep159–172) follow.
  The wording was the series finale under the map it was written for
  and was restored as the owner's finale text at the final production
  pass (Dec 21, 2026); verified in place and NOT fixed — the
  core-only close is the owner's call, exactly as recorded on the
  rulings pile.

## Method note

Claims were counted at the granularity of the preceding section
registers (one line per checkable assertion or worked value;
cross-references counted as claims). Soft superlatives the drafts
themselves flag as plain-language renderings ("the default blur of
image software", "smoothest possible trade" class) were checked for a
defensible technical reading and counted correct where the hedge or the
reading holds. Nothing in this register was fixed; it is a prep record.
