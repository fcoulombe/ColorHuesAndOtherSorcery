# Source anchors — What is a Convolution Kernel? (Ep104)

Carried from the approved draft's fact record
(files/doc-review/ep104-convolution-kernel-script-draft-2026-12-20.md).
Wikipedia base: "Kernel (image processing)" (fetched Dec 20, 2026)
— the Convolution section's hub article.

- Kernel (convolution matrix, mask): a small matrix used for
  blurring, sharpening, embossing, edge detection and more; each
  output pixel is a function of the nearby input pixels.
- Algorithm: origin parks on the output pixel (center for a
  symmetric kernel); multiply each weight by the pixel under it,
  sum the products; slide and repeat. True mathematical
  convolution flips the kernel on both axes first; most image
  software computes the un-flipped correlation instead —
  identical for symmetric kernels, a sign difference for the
  antisymmetric derivative kernels of Episode 110. Beat 2 states
  this outright (the section's one precision promise — keep
  intact).
- Worked table (beat 3, verbatim): Identity [0 0 0 / 0 1 0 /
  0 0 0]; Box blur (normalized) (1/9)·[1 1 1 / 1 1 1 / 1 1 1];
  Sharpen [0 −1 0 / −1 5 −1 / 0 −1 0]; Ridge/edge
  [0 −1 0 / −1 4 −1 / 0 −1 0]. Gaussian blur 3×3 and the
  5×5 unsharp masking kernel are table-mates, named only.
- Normalization: divide each element by the sum of all elements;
  a normalized kernel preserves average brightness. Zero-sum
  kernels cancel flat areas to black.
- Edge handling (article's list): Extend, Wrap, Mirror,
  Crop/Avoid overlap, Kernel Crop, Constant — the narration
  names the first four; Kernel Crop and Constant are withheld
  to keep the list speakable (draft decision).
- Separable convolution (article's Optimization section): an
  M×N kernel costs M×N multiplications per sample; separable,
  M+N. Beat 4's close bridges to Episode 108 (Gaussian Blur).
- Per-channel application (beat 2's close) is standard practice,
  implied by the article's GLSL implementation; the draft flags
  it as deliberate and correct.
