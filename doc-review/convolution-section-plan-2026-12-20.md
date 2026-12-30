# Convolution section — planned expansion (SCOPING)

Directed by François, Dec 20, 2026 ("Is sobel a filter? We should also
talk about sharpening? What else?"), scope and placement approved the
same day ("Sounds good"). Status: scoping only, no drafts commissioned.

## Why its own section

"Filter" names two different machines in this series. The Filtering
section (28–33) is sampling filters — reconstructing a signal from
samples. Sobel, sharpening and blur are convolution filters — a kernel
of weights slid across an image, each output a weighted sum of its
neighbours. Separate section, separate name, so neither borrows the
other's meaning.

## Episodes (38–42)

38. **What is a Convolution Kernel?** — weights, sliding, borders; box
    blur as the first worked example.
39. **What is Gaussian Blur?** — the bell-weighted kernel, separability
    (two 1D passes), why it is the default blur.
40. **What is Sharpening?** — unsharp masking and the Laplacian: adding
    back the high frequencies.
41. **What is Edge Detection?** — Sobel as the headline: two 3×3
    gradient kernels, magnitude and direction; Prewitt and Laplacian of
    Gaussian in support.
42. **What is a Bilateral Filter?** — the edge-preserving smoother:
    spatial + range weights; the denoising staple and a bridge to
    modern graphics.

Scoped but NOT adopted: **What is a Median Filter?** (the non-linear,
order-statistic filter) — held as an alternate, same status as the
measurement alternates.

## Placement

Ruled Dec 20, 2026, then moved the same day: Convolution sits at the
END of the series, immediately after Anti-Aliasing (Episodes 74–78),
closing the series (Decision O — Filtering, Anti-Aliasing and
Convolution are "not as color related as other sections"). A Median
Filter episode was scoped but NOT adopted. Series total: 78
episodes; Convolution is Episodes 74–78 (Convolution Kernel 74,
Gaussian Blur 75, Sharpening 76, Edge Detection 77, Bilateral
Filter 78 — the series finale).

## Status

Scoping, Dec 20, 2026. Script drafts wait for François's word, same as
the alpha, filtering and anti-aliasing drafts.
