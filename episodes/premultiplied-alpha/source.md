# Source anchors — What is Premultiplied Alpha? (Ep61)

Carried from the approved draft's fact record
(files/doc-review/ep61-premultiplied-alpha-script-draft-2026-12-20.md).
Wikipedia base: "Alpha compositing", § "Straight versus
premultiplied" and § Comparison (fetched Dec 20, 2026) — no
standalone article. Governing primary: Porter & Duff 1984
(doi:10.1145/800031.808606). Format convention: OpenEXR
Technical Introduction (openexr.com).

- Straight alpha: RGB holds the surface's color at full
  strength, disregarding opacity. Premultiplied: RGB
  represents the EMISSION of the pixel, alpha its
  OCCLUSION; over then collapses to Co = Ca + Cb(1−αa).
  "The Porter–Duff operations have a simple form only in
  premultiplied alpha" (the 1984 paper introduced it).
- The worked example is the article's own: straight
  (0, 0.7, 0, 0.5) — seventy percent green at fifty percent
  coverage — premultiplies to (0, 0.35, 0, 0.5). Print
  exactly these numbers.
- Filtering (§ Comparison): ordinary interpolation without
  premultiplied alpha leaks RGB out of fully transparent
  (A=0) regions into averages — borders of colors never
  visible in the original; semi-transparent areas are also
  mis-weighted. Premultiplied pixels contribute exactly
  their stored (already scaled) color.
- OpenEXR Technical Introduction, in its own words: "By
  convention, all color channels are premultiplied by
  alpha, so that foreground + (1−alpha) × background
  performs a correct 'over' operation"; pixels with zero
  alpha and non-zero color are LEGAL — "an object that
  emits light even though it is completely transparent,
  for example, a candle flame"; "In the visual effects
  industry premultiplied color channels are the norm";
  un-premultiplying divides by alpha and "fails when alpha
  is zero". Formats table: PNG = straight; TIFF = both
  (narration names only the two clean cases).
- Precision cost (beat 4): premultiplication "can reduce
  the available relative precision in the RGB values when
  using integer or fixed-point representation", visible if
  the color is later brightened or alpha removed.
- PRODUCTION RULES from the draft's flags: (1) the HDR
  float argument ("close to mandatory") is the section's
  commissioned synthesis of two sourced facts — half-float
  pixels hold values far past one (Ep21, audited) and
  straight-alpha filtering leaks (§ Comparison) — keep the
  hedge "close to" wherever the claim is restated on
  screen. (2) The source itself hedges the precision cost
  (a rebuttal exists); the narration keeps the cost for
  the brightening / alpha-stripping cases only. (3)
  Mipmapping is NOT named — Ep96 owns it; "resized, blurred
  or filtered" is the whole claim. (4) Beat 2's fringe is
  the FILTERING fringe; Ep8's fringe (blending in gamma
  space) is the other cause — keep the two separate, as
  Ep63 does.
