# Anti-Aliasing Fact Check — Ep109–114 (Dec 29, 2026)

Companion to `anti-aliasing-prep-2026-12-29.md`. Method: every
checkable claim in the five existing narration scripts
extracted and checked against primary sources (the OpenGL
multisample specification's model, the FXAA author's own
release material, the temporal-AA survey literature, and the
sampling-theory canon), following the established section
fact-check method. Ep112 Alpha-to-Coverage has no script —
nothing exists to check; it contributes no claims.

**Totals: 103 claims — 98 CORRECT · 1 IMPRECISE · 4 WRONG.**
All four wrong items are cross-references falsified by the
renumbers and inserts after Dec 21, 2026 (three spoken
"Episode One Hundred Two" citations of Aliasing, now Ep109,
and MSAA's FXAA-next close, falsified by the Alpha-to-Coverage
insert); the section's rendering science is otherwise sound.
Nothing was fixed — narration is the owner's to rule on.

## Ep109 — What is Aliasing? (21 claims: 20 correct · 1 imprecise)

- Beat 1 (4): a render is one point-sample answer per pixel;
  a diagonal edge can only be in or out per pixel, hence the
  staircase; fine patterns sampled too coarsely buckle into
  moiré bands; stairs and moiré are one problem — detail
  finer than the sample grid.
- Beat 2 (6 of 7): film samples 24 times a second; a fast
  spoked wheel's spokes land almost where the following spoke
  was, so the wheel slows, stops, or turns backward (the
  wagon-wheel effect); propellers frozen mid-spin are the
  same frame-rate bargain; still-image artifacts animate
  under motion — crawling stairs, shimmer, blinking thin
  lines; motion animates the old artifact rather than
  creating a new one.
- **IMPRECISE 1 — Beat 2:** "helicopter blades bending like
  rubber" is listed among the wagon-wheel effect's cousins,
  under "The camera's frame rate is the sampling rate, the
  spin is the signal." Bent blades in phone footage are a
  **rolling-shutter** artifact — the sensor reads the frame
  line by line while the blade moves — a different mechanism
  from the frame-rate undersampling the beat is explaining
  (the frozen propeller beside it is genuinely the frame-rate
  effect). The word "cousins" hedges the grouping, but the
  explanatory sentence that follows assigns both to the
  frame-rate bargain. Owner's call; a fix would need the
  beat-2 re-record a trim already implies.
- Beat 3 (4): one sample set fits more than one signal; the
  reconstruction can pick the slow impostor through the same
  dots; "alias" in the old sense of an assumed name / false
  identity; past the describable fineness the impostor slows
  as the true signal quickens — the spectrum folds.
- Beat 4 (6): Nyquist — at least two samples per wiggle; the
  Nyquist frequency is half the sampling rate; audio is
  sampled a little over twice the highest audible pitch with
  a filter shaving everything above the line before sampling;
  a hard edge carries detail at every scale, so no pixel grid
  samples it fast enough and some aliasing always survives;
  the only two defences are sampling faster or removing the
  too-fine detail first; the filtering episodes fought the
  same law inside textures, this section fights it as the
  image is drawn. Closing handoff ("next episode… the
  bluntest cure of all: take more samples") verified true —
  Ep110 is Supersampling.

## Ep110 — What is Supersampling? (18 claims: 17 correct · 1 wrong)

- Beat 1 (4): each extra sample is a complete rendering —
  geometry, textures, shading — averaged into the pixel; a
  quarter-covered pixel takes a quarter-strength dose of the
  far side's colour; rendering at double width and height is
  the same arithmetic on a bigger canvas (4× the pixels);
  SSAA, by its initials, is full-scene anti-aliasing.
- Beat 2 (5): a regular grid fails again on near-parallel
  edges; a rotated grid hands coverage over gradually; random
  scatter trades stairs for noise; Poisson disk keeps the
  randomness with a minimum distance (no clumps, no deserts);
  the jittered grid splits the difference.
- **WRONG 1 — Beat 3:** "It even calms the crawling from
  **Episode One Hundred Two**." The crawling was shown in
  What is Aliasing?, which is **Ep109** in the current 172
  order; Ep102 is Point Sampling. The citation was correct
  when retargeted on Dec 21, 2026 (the folder manifest
  records the retarget: Aliasing was Ep102 that evening) and
  was falsified by every later shift — the Dec 26, 2026
  Mitchell-Lanczos audit already catalogued it, and the
  Dec 26 Light split briefly healed it before the Optics
  split, Refraction merge and Cameras splits moved Aliasing
  to 109. Recorded, not fixed.
- Beat 3 (rest, 3): nothing is exempt — silhouette, texture
  weave, specular sparkle and thin geometry all get sampled;
  new techniques are still judged against a supersampled
  reference; the residue shrinks with every doubling and
  never quite reaches zero.
- Beat 4 (5): 4 samples = 4× framebuffer, memory traffic and
  full shading cost, interiors included; a 4K frame holds
  over eight million pixels (3840×2160 = 8,294,400) and 4×
  supersampling juggles some thirty-three million samples;
  offline rendering pays gladly, real-time mostly cannot;
  adaptive supersampling spends more samples only where
  early samples disagree. Closing handoff verified true —
  the next episode is MSAA (Ep111).

## Ep111 — What is MSAA? (22 claims: 20 correct · 2 wrong)

- Beat 1 (4): multisampling is not filtering — filtering
  combines texels under a pixel into one colour, MSAA asks
  how much of the pixel a surface covers; supersampling paid
  full price at every sample, shading included; MSAA shades
  once per pixel; the 2×/4×/8× multiplier counts coverage
  sample points, never colour questions.
- Beat 2 (8): the machinery follows the OpenGL multisample
  specification; two, four, eight sample points in the usual
  modes; each sample is inside-tested per triangle and keeps
  its own depth, so crossing triangles sort at finer than
  pixel precision; the pixel's single shading is written to
  the covered samples only; an interior pixel gains and
  spends nothing; five of eight covered resolves to 5/8
  surface, 3/8 background; two triangles sharing an edge
  inside a pixel split the samples and blend at the seam;
  after the resolve, everything downstream sees a flat pixel
  grid.
- Beat 3 (4): interiors cost barely more than no AA at all;
  geometry thinner than a pixel can survive if a sample point
  lands on it; forward-era sweet spot; per-sample depth and
  colour compress well, keeping the extra traffic modest.
- **WRONG 2 — Beat 4 (the standing rulings-pile item,
  verified in place):** the close promises the next cure by
  name — "The next cure gives up on samples entirely — and
  just fixes the finished picture: **F X A A**." FXAA is
  **Ep113**; the next episode is **Ep112 Alpha-to-Coverage**,
  inserted after MSAA by the owner's Dec 23, 2026 ruling
  (setup only). Beat 2's exit line leans the same way ("it
  is the world the next method is built for" — the flat,
  resolved grid is FXAA's premise; Alpha-to-Coverage works
  on the samples before the resolve). The episode's drawn
  "Next episode: FXAA" card (visual audit, beat 4 end frame)
  says it on screen as well. Recorded for the owner's
  ruling; NOT fixed, per the brief.
- **WRONG 3 — Beat 4:** "texture shimmer — the minified
  brick wall from **Episode One Hundred Two**" — the same
  falsified citation as Ep110 WRONG 1 (Aliasing is Ep109;
  the MSAA manifest records the identical Dec 21, 2026
  retarget). Recorded, not fixed.
- Beat 4 (rest, 4): shader aliasing is computed once and
  written to every covered sample, unfiltered; an
  alpha-tested cutout is decided per pixel — every sample
  survives or none does, and the cut edge gets no coverage
  blend; texture shimmer is a texture read too coarsely and
  belongs to the filtering episodes; deferred shading made
  multisample buffers awkward and expensive to keep.

## Ep112 — What is Alpha-to-Coverage? (0 claims)

No folder, no script, no draft exists on either machine
(structural setup only; production not commissioned). There
is nothing to check. Its existence in the order is what
falsifies Ep111's close (WRONG 2 above).

## Ep113 — What is FXAA? (19 claims, all correct)

- Beat 1 (5): FXAA waits for the finished frame — a single
  screen-space shader pass; written by Timothy Lottes at
  Nvidia and released for anyone to use; it never sees a
  triangle, a texture or a depth buffer; it costs roughly one
  image filter and asks nothing of the renderer; it spread
  in the years multisampling got expensive and awkward.
- Beat 2 (7): it works from the frame's luminance, carried in
  the image or estimated from the green channel; high
  contrast marks a probable edge, low-contrast pixels are
  left alone; edge direction (mostly horizontal or vertical)
  is read from the contrast pattern so blending runs across
  the edge, never along it; it searches along the edge to
  find where the edge ends; the blend factor comes from the
  local contrast and that search; a lone pixel flashing far
  brighter than its neighbours is reined in toward them (the
  pass's sub-pixel handling); its one dial is search effort —
  farther is truer and slower, less is nearly free.
- Beat 3 (3): it softens edges whatever made them —
  alpha-texture cut edges, shader-drawn lines, specular
  glitter — none of which coverage sampling could ever
  reach; fed a photograph or a cutscene it treats those too;
  the price is texture detail — mortar lines and lettering
  read as edges and soften with them.
- Beat 4 (4): detail that never rendered cannot be
  recovered by any post-process; the pass must run before
  the HUD is drawn, or it softens the interface; judged
  frame by frame alone, its blends can flicker as things
  move. Closing handoff verified true — the next method
  remembers last frame: TAA (Ep114).

## Ep114 — What is TAA? (23 claims: 22 correct · 1 wrong)

- **WRONG 4 — Beat 1:** "the wagon-wheel effect from
  **Episode One Hundred Two**" — the same falsified citation
  as Ep110 WRONG 1 and Ep111 WRONG 3 (Aliasing is Ep109).
  Recorded, not fixed.
- Beat 1 (rest, 6): the name has carried two meanings — an
  older class of techniques against temporal aliasing itself
  (the wagon wheel; toolbox of exposure and blur) and the
  modern spatial technique; the modern one's formal name,
  **temporally amortized supersampling**, verified against
  Yang, Liu & Salvi, "A Survey of Temporal Antialiasing
  Techniques," Computer Graphics Forum 39(2), 2020 ("TAA,
  formally defined as temporally-amortized supersampling");
  early showcases Halo: Reach and Crysis 2, verified against
  the same survey and the technique's reference literature;
  within the decade it became the most common anti-aliasing
  in modern engines.
- Beat 2 (5): jitter shifts each frame's rendering by a
  fraction of a pixel, spread evenly, e.g. by a Halton
  sequence; the history buffer blends each new frame into
  the accumulated image; a still scene converges toward the
  supersampling answer at barely over one sample per frame;
  a cut restarts the buffer, so the first frame after a cut
  is the roughest.
- Beat 3 (5): reprojection — every pixel carries a velocity
  stating where its surface was a frame ago, including
  velocity earned from camera swing alone; history is
  fetched from the old address so it follows the surface;
  disoccluded history fetched anyway smears — ghosting;
  every history sample is cross-examined (depth against the
  depths on record, colour against today's surrounding
  colours — the neighbourhood clamp/clip) and rejected or
  reined in on failure.
- Beat 4 (6): over-eager rejection collapses back to
  jaggies, lax rejection ghosts; even done well TAA is a
  little soft, a little smeared in motion; transparents —
  smoke, glass, particles, reflections — carry unreliable
  velocities and gather the artifacts; it demands per-game,
  per-scene tuning; it works hand in glove with the deferred
  rendering that broke MSAA and smooths shader aliasing
  along with silhouettes. The close ("That closes this
  section's arc") verified true — TAA is the section's last
  produced episode and its four-answer summary (brute force,
  coverage, guesswork, memory) matches the section's order.

## Spelling sweep

All five scripts were swept for British spellings in
narration/show text (colour, organised, neighbouring, and
the usual family): **none found** ("neighboring" in Ep109
beat 2 is the American form). No spelling flag arises in
this section — unlike Ep96's "organised" and Ep85's
"optimise" in the neighbouring sections' registers.
