# Source anchors — What is Screen-Door Transparency? (Ep28)

Full audit: files/doc-review/ep28-screen-door-claim-audit-2026-12-25.md
(claims checked against primary sources before recording,
Dec 25, 2026). Governing primaries:

- Wyman & McGuire, "Hashed Alpha Testing," I3D 2017 /
  Journal of Computer Graphics Techniques — full paper read.
- Enderton, Sintorn, Shirley & Luebke, "Stochastic
  Transparency," I3D 2010 — full paper read.
- OpenGL Advanced Programming course notes, "Screen-Door
  Transparency" (OpenGL.org archive) — the period statement of
  the stipple implementation.
- Mark J. Kilgard, `screendoor.c` (1996) — the canonical
  OpenGL example: 17 stipple masks built from the 4×4 dither
  matrix in Foley et al., Computer Graphics: Principles and
  Practice, 2nd ed., §13.1.2, replicated over the 32×32
  polygon stipple pattern.

## Anchors

- Definition (this episode's demo, computed in make_clips.py):
  keep a fragment iff alpha > threshold(x, y), where the
  thresholds are the 64 values of the 8×8 Bayer matrix,
  normalized to (rank + 0.5) / 64. Over a full pattern period
  the kept fraction is the pattern step nearest alpha, and is
  EXACT for alpha = k/64 — in particular for the narration's
  quarters: 16/64, 32/64, 48/64. Kept fragments are written
  as opaque color with depth; discarded fragments write
  nothing. No blending is performed.
- Depth resolution: with depth testing and depth writes on,
  the nearest KEPT fragment wins a pixel; a farther surface
  is visible only where the nearer surface discarded and the
  farther surface kept. Submission order does not change the
  result (the episode's beat-1 demo verifies this from
  pixels: two opposite submission orders, zero differing
  pixels). This is the ordinary z-buffer property the whole
  technique borrows (Enderton et al. §1: "the ubiquitous
  hardware z-buffer allows programmers to render opaque
  triangles efficiently and in any order"; §3.1: each sample
  "retains the depth and color of the front-most fragment").
- Layer decorrelation is REQUIRED, not optional: the OpenGL
  notes state that overlapping objects need different
  patterns even at the same transparency, or the same pixels
  are drawn for each; Wyman & McGuire §5.3 / §6.1 make the
  same point for hashed thresholds and for screen-door
  specifically ("similar randomization of the interleaved
  alpha thresholds and decorrelation can occur between
  pixels"). Beat 1's demo therefore gives its two surfaces
  different Bayer orientations, and beat 4's narration
  carries the condition.
- History: Enderton et al. §2 — "Screen-door transparency
  replaces transparent surfaces with a set of pixels that
  are fully on or off [Fuchs et al. 1985]"; random stipple
  per polygon was "dubbed cheesy translucency in the
  original OpenGL red book [Neider and Davis 1993]". The
  OpenGL notes: screen-door is implemented with polygon
  stippling; glPolygonStipple defines a 32×32 pattern; a
  fragment survives iff its pattern bit is 1; "the biggest
  advantage of screen-door transparency is that the objects
  do not need to be sorted."
- Hashed alpha testing (Wyman & McGuire 2017): replaces the
  fixed threshold with a threshold chosen by a hash function
  whose outputs are uniform in [0, 1); with object-space
  inputs discretized at pixel scale the noise is anchored to
  the surface and temporally stable (§5, §5.2, §5.4);
  §6.1 applies the same randomization and decorrelation to
  screen-door transparency between pixels. Stochastic alpha
  testing (same paper, §4) uses a uniformly random threshold
  and has expected visibility E[V] = alpha.
- Stochastic transparency (Enderton et al. 2010): screen-door
  with a randomized SUB-PIXEL stipple; a fragment of opacity
  alpha covers a random subset of the pixel's samples of
  size proportional to alpha; the result is "correct
  alpha-blended colors on average, in a single render pass
  with fixed memory size and no sorting, but introduces
  noise" (abstract). More samples reduce the variance
  (§3.1: halving average error by samples alone has the
  classic Monte Carlo diminishing-returns cost).
- Costs: the pattern is visible by construction (the OpenGL
  notes: "the results will not look as smooth"); a finite
  pattern quantizes alpha to its step count; alpha-mapped
  detail disappears when filtered alpha falls below the
  test threshold (Wyman & McGuire §2, the paper's central
  problem); mask seeding choices trade shimmer against
  swimming (Enderton et al. §5: seeding by depth "causes
  the noise pattern of moving objects to change completely
  each frame"; a screen-fixed field makes primitives "move
  through a noise field"). Temporal antialiasing gives
  stochastic/hashed thresholds more samples to average
  (Wyman & McGuire §5.4, §8 Fig. 7).
- Where it lives: Wyman & McGuire §1 — alpha testing "is
  particularly common in engines using deferred rendering
  … as it provides a correct and consistent depth buffer
  for subsequent passes. Today, games widely alpha test
  for foliage, fences, decals, and other small-scale
  details." Dithered translucency / screen-door fading in
  production engines: Unreal's material documentation
  describes BLEND_DitheredTranslucent as evaluating the
  opacity mask "with a dithered pattern that makes it look
  like transparency, even though the material is actually
  masked," and its foliage documentation recommends
  Screen Door Fading for LOD transitions.
- PRODUCTION RULES from the audit: (1) no claim that classic
  screen-door is common today — Wyman & McGuire call it
  "while uncommon today" (§3); beat 4 says "descendants."
  (2) The one-pass / correct-on-average claims belong to
  stochastic transparency's basic form (its paper's
  abstract), not to every variant — the narration keeps
  them inside that sentence. (3) Temporal accumulation is
  claimed only for the stochastic forms (beat 3's wording),
  never for a fixed Bayer frame. (4) The closing hand-off
  names additive blending only — Additive Blending is
  Ep29, so the hand-off is positionally true.
