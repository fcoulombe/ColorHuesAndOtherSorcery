# Source anchors — What is a Bayer Filter? (Ep52)

Authored Dec 30, 2026. Primary sources checked live Dec 30, 2026:
US Patent 3,971,065 (Bayer, "Color Imaging Array", Google Patents /
patent PDF), Wikipedia "Bayer filter", Fujifilm X-Pro1 launch
materials (Jan 2012) and Fujifilm X-Trans documentation.

- Bryce E. Bayer, Eastman Kodak: US Patent 3,971,065, filed
  March 5, 1975, granted July 20, 1976. Narration says "settled in
  1975" / "patented" — the filing year; no grant date is spoken.
- The patent's own terms: green elements are the
  "luminance-sensitive elements", red and blue the
  "chrominance-sensitive elements" — beat 2's wording follows the
  patent, not secondary summaries.
- Pattern: repeating 2x2 tile, one red, two green (diagonal), one
  blue — half green, a quarter red, a quarter blue. Orientations
  vary (RGGB/BGGR/GRBG are rotations of the same tile); narration
  does not commit to a corner order.
- 24 MP arithmetic: 12M green / 6M red / 6M blue samples — exact
  consequence of the fractions.
- Luminance rationale: human detail vision rides a luminance
  signal dominated by green; chroma position is resolved far less
  precisely (the same asymmetry chroma subsampling exploits, Ep8 —
  already shipped, not leaned on).
- X-Trans: Fujifilm, 6x6 block, every horizontal and vertical line
  contains all three colors; introduced with the X-Pro1 (announced
  January 2012 — the year is NOT spoken; only the arrangement is
  claimed).
- Quad grouping: "some phone sensors group four same-colored
  sites" — the Quad Bayer / Tetracell arrangement; no brand named.
- Foveon: stacked layers, each site records all three colors —
  stated as the family exception, one sentence, no depth (it is a
  variant, named as such per the family rule).
- Filter light loss: each absorptive filter passes its own band
  and absorbs the rest; "roughly two-thirds" is the idealized
  figure and is hedged with "roughly" on purpose.
- WITHHELD: no readout-speed figures, no per-brand sensor claims,
  no claim that Bayer is in "every" camera (narration says
  "dominant member of a family").
