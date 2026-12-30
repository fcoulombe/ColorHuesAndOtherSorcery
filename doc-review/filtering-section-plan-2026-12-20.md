# Filtering + Anti-Aliasing sections — planned expansion (SCOPING)

Directed by François, Dec 20, 2026 ("Then we need another section about
filtering. We can do what is point sampling or what is aliasing? Then we
can do what is bilinear filtering, what is trilinear filtering, what is
anisotropic filtering? Let's continue with a couple popular ones").
Status: scoping only; no drafts commissioned. Placement RULED
Dec 20, 2026 (see the Placement section): the eight scoped episodes
became TWO sections at the END of the series — Filtering (Episodes
64–68) and Anti-Aliasing (Episodes 69–73), after Measurement and
before Convolution.

## François's topics

1. **What is Point Sampling?** — the nearest-neighbour lookup: one texel,
   no questions asked; magnification blocks and minification shimmer as
   the direct consequences. (François offered "point sampling or
   aliasing?" as the opener — Muse's read: both earn an episode, in
   this order; the mechanism first, then the artifact it creates.)
2. **What is Aliasing?** — sampling below Nyquist: jaggies, crawling,
   shimmering and moiré as one phenomenon wearing four costumes.
3. **What is Bilinear Filtering?** — the weighted tent over four texels:
   smooth magnification, and why it cannot fix minification.
4. **What is Trilinear Filtering?** — bilinear in two mip levels, blended:
   the seam it removes and the blur it accepts.
5. **What is Anisotropic Filtering?** — sampling the footprint the pixel
   actually covers at grazing angles; why roads and runways stay sharp.

## Muse's suggested topics (for François's pick)

6. **What is Mipmapping?** — the prefiltered pyramid itself. Arguably the
   keystone of the section: trilinear and anisotropic are both operations
   ON mipmaps, and Ep13 (Y′CbCr Texture) already leans on texture memory
   without ever explaining the pyramid. Proposed slot: between Aliasing
   and Bilinear. RULED Dec 20, 2026: Bilinear Filtering is Episode
   65 and Mipmapping Episode 66 — bilinear is a single-level lookup
   that must be taught before the mip pyramid it later samples;
   trilinear then blends the two.
7. **What is MSAA?** — multisample anti-aliasing: the geometry-edge
   answer, coverage at sub-samples, and why it does nothing for texture
   aliasing — the two aliasing problems the section keeps separate.
8. **What is TAA?** — temporal anti-aliasing: reprojecting last frame's
   samples into this one, history rejection, ghosting; FXAA as its
   post-process predecessor in one beat. The modern default, and the
   natural closer.

## Placement

RULED Dec 20, 2026, in three steps the same day: first placed before
Alpha Compositing immediately after HDR; then split on François's
question "Is msaa and filtering the same thing?" (they are not —
MSAA samples geometry coverage, TAA accumulates across frames,
neither filters a texture) into Filtering proper and a separate
Anti-Aliasing section; finally both moved to the END of the series
(Decision O: "not as color related as other sections"), keeping
their relative order. Final: **Filtering — Episodes 64–68**
(Point Sampling 64, Bilinear Filtering 65, Mipmapping 66,
Trilinear Filtering 67, Anisotropic Filtering 68);
**Anti-Aliasing — Episodes 69–73**, opening with **Aliasing (69)**
— François ruled the phenomenon episode belongs with its cures —
then Supersampling (70, added as the section's opener-after-Aliasing
during the split), MSAA (71), FXAA (72, added on his "Antialiasing
needs fxaa" — post-process AA before temporal), TAA (73).
Convolution follows at 74–78 and closes the series. Dependencies
stand as scoped: the sections stand on the texture episodes
(Ep8 sRGB Texture, Ep13 Y′CbCr Texture) and on sampling ideas the
codec block uses without naming.

## Status

Scoping, Dec 20, 2026; episode list and placement ruled and folded
into the structure (sections.json) the same day. Next step on
François's word: script drafts in
doc-review with primary sources (Williams 1983 for mipmaps, the Nyquist–
Shannon base, vendor/GL spec material for the filtering modes) — same
pattern as the codec, alpha and measurement work.
