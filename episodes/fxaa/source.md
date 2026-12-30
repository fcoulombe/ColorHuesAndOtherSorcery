# Source anchors — What is FXAA? (Ep102)

Carried from the approved draft's fact record
(files/doc-review/ep102-fxaa-script-draft-2026-12-20.md).

Base: Wikipedia "Fast approximate anti-aliasing" (Timothy
Lottes at Nvidia; the algorithm's steps; the comparison
section's advantages and the three named downsides), with
Lottes' FXAA white paper (Nvidia, February 2009) as the
primary beyond Wikipedia. The temporal-instability point in
beat 4 is anchored in the "Temporal anti-aliasing" article's
comparison section. Checked Dec 20, 2026.

- FXAA 3 was released under a public domain license, FXAA
  3.11 under a 3-clause BSD license — beat 1's "released for
  anyone to use"; the narration does not quote version
  numbers.
- The algorithm (§ Algorithm description): input is the
  rendered image and optionally luminance (passed in the
  alpha channel, calculated, or approximated by the green
  channel); high-contrast pixels found with a high-pass
  filter over the luminance, low-contrast pixels excluded;
  edge direction (horizontal or vertical) from local
  contrast, blend direction perpendicular to it; a blend
  factor from the 3×3 neighborhood; a search along the edge
  finds its end and the edge's true direction, yielding a
  second blend factor; the pixel is blended using the
  maximum of the two. Beat 2 walks these steps in order,
  keeping the two blend factors as one idea. The first blend
  factor is the algorithm's sub-pixel component — beat 2's
  sparkle passage. The edge-search tuning in the same beat is
  the article's step-6 trade (search resolution and distance
  against speed).
- § Comparison: the main advantage is that it does not
  require large amounts of computing power; because it is not
  based on the actual geometry it smooths not only triangle
  edges but also edges inside alpha-blended textures and
  edges resulting from pixel shader effects, "which are
  immune to the effects of multisample anti-aliasing (MSAA)"
  — beat 3's win. The three downsides (high-contrast texture
  maps are blurred; FXAA must be applied BEFORE rendering the
  HUD elements; polygonal details smaller than one pixel
  cannot be captured by FXAA alone) are divided between
  beats 3 and 4.
- "Roughly the cost of one image filter" is the narration's
  plain form of "does not require large amounts of computing
  power" — a comparison of classes, not a benchmark claim.
- HUD spoken form: the narration spells out "heads-up
  display" to keep the series' spoken-acronym discipline;
  the draft notes production may restore the initials on the
  owner's word.
- Withheld per the draft: the morphological family (MLAA,
  SMAA); FXAA's console variant and named quality presets.
