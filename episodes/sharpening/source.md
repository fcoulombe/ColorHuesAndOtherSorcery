# Source anchors — What is Sharpening? (Ep106)

Carried from the approved draft's fact record
(files/doc-review/ep106-sharpening-script-draft-2026-12-20.md).
Wikipedia base: "Unsharp masking" (fetched Dec 20, 2026), with the
5x5 unsharp kernel and the sharpen kernel traced to the worked
table in "Kernel (image processing)". Parameter recommendations
rest on Cambridge in Colour's sharpening guide; the darkroom
account is the article's own history section.

- USM: image sharpening technique first implemented in darkroom
  photography; name derives from the blurred ('unsharp') mask.
  Amplifies high-frequency components; creates no new detail.
- Digital form: Gaussian blur of a copy, compared with the
  original; formula sharpened = original + (original - blurred)
  x amount.
- Controls: Amount = magnitude of each overshoot (does not affect
  rim width); Radius = size of edges / width of edge rims (higher
  radius can cause halos); Threshold = minimal brightness change
  sharpened (prevents smooth areas speckling). Recommended
  generally: radius 0.5-2 px, amount 50-150%.
- Single-channel refinement (sharpen brightness/Lab lightness
  only); edge-detection mask = 'smart sharpen'.
- Local contrast: large radius, small amount (article: 30-100 px,
  5-20%) -- narration keeps this qualitative.
- Deconvolution contrast: USM kernel = Dirac delta minus a
  Gaussian blur kernel; deconvolution is an ill-posed inverse
  problem, used in microscopy/astronomy, Hubble early images.
- Canned sharpen kernel [0 -1 0 / -1 5 -1 / 0 -1 0] derived in
  'Unsharp masking' from the formula with a five-cell cross-shaped
  uniform blur and amount 5.

PRODUCTION FLAGS from the draft (honored, not resolved):
(1) Threshold mechanism is described two ways in the article;
    narration follows the parameter-list (gate on difference)
    account, matching real tools.
(2) 'The meaning may differ between implementations' -- the three
    dials' ROLES are universal, their exact scales are not; do NOT
    print the 50-150% / 0.5-2 px ranges on screen as if
    standardized.
(3) Darkroom mask: narration follows the procedural account
    (blurred positive sandwiched with the negative).
(4) Withheld: the 5x5 unsharp kernel grid, the Cornsweet illusion,
    monochrome/transparency masking.
