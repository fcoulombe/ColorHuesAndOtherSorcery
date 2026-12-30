# What is CIELUV? — claims anchors (source.md)

Audited Dec 30, 2026, before recording, against the verified fact spine
supplied with the commission (CIE 1976 L*u*v*, ISO/CIE 11664-5) and the
series' own CIELAB anchors (ISO/CIE 11664-4). No load-bearing claim
beyond the spine is made in narration.

- **Definition / date.** CIE 1976 L*u*v* (CIELUV), standardized
  alongside CIELAB in 1976; current standard text ISO/CIE 11664-5.
  Narration: "the CIE published a sibling the same year, in 1976:
  CIELUV." ✓
- **Shared L*.** L* in Luv is IDENTICAL to Lab's: the same piecewise
  cube-root function of Y/Yn (L* = 116 f(Y/Yn) − 16, f the cube root
  with the linear patch near black). Narration: "identical lightness,
  from the identical cube-root bend of Y over its reference white." ✓
- **Formulas (spoken once, shown on screen).** u′ = 4X/(X + 15Y + 3Z),
  v′ = 9Y/(X + 15Y + 3Z); u* = 13 L*(u′ − u′n), v* = 13 L*(v′ − v′n),
  where u′n, v′n are the reference white's chromaticities. Narration
  speaks the u′/v′ definitions in words and the u* construction as
  "thirteen L star times u prime minus the white's u prime." ✓
- **The u′v′ diagram.** The CIE 1976 UCS (uniform chromaticity scale)
  diagram; a projective rescaling of the 1931 xy diagram. Narration:
  "a projective rescaling of the 1931 x y diagram, stretched so equal
  steps look nearly equal" — hedged with "nearly" (the diagram is
  more uniform than xy, not perfectly uniform). ✓
- **Factor 13.** Chosen so a chromaticity step of 1/13 in u′v′
  corresponds to ΔL* = 1. Narration: "a chromaticity step of one
  thirteenth is meant to match one step of L star" — "meant to"
  carries the design-intent hedge. ✓
- **Straight mixture lines + the caveat.** Because u′v′ is projective,
  additive mixtures of two lights plot on straight lines in u′v′ —
  the property Lab's a*b* plane lacks (mixture paths computed through
  Lab curve; shown computed in the beat 2 clip). Caveat carried in
  narration, per the spine: on the full L*u*v* diagram a mixture line
  at constant L* is straight only when both lights share the same L*;
  otherwise the line curves through the space. Stated in beat 2 and
  recalled in beat 4. ✓
- **Adaptation.** White-point adaptation in Luv is a translation
  (subtract the white's u′n, v′n — Judd-type), unlike Lab's ratio
  (von Kries-style) scaling of XYZ by the white. Narration phrases
  both as "in the spirit of" — the standard textbook characterization,
  hedged. ✓
- **ΔE*uv.** Euclidean distance in L*u*v* (the CIE76 formula for Luv).
  Narration: "the straight-line distance between two points, the 1976
  formula wearing Luv's coordinates." ✓ (The series' Delta E episode
  owns the difference formulas in depth.)
- **Where it wins.** CIELUV is the recommended space for
  self-luminous colors — displays, television, lighting — where
  additive mixing rules; Lab owns surfaces/print. Narration mirrors
  this split exactly. ✓
- **Predecessor.** CIELUV updates/replaces the 1964 CIEUVW space.
  Narration: "retired an older attempt, the 1964 CIEUVW, whose
  diagram warped color mixtures too much to trust" — "too much to
  trust" is narration colour for CIEUVW's known poor uniformity,
  flagged as colour, not a standard's claim.
- **Uniformity limits.** Neither 1976 space is perfectly uniform;
  Luv's hue lines also bend. Narration: "differently uniform… in
  neither 1976 space do equal steps look perfectly equal everywhere."
  ✓ No numeric uniformity claim is made.
- **OKLab handoff.** OKLab (Björn Ottosson, 2020) was designed partly
  in reaction to the two 1976 spaces. Narration: "in 2020 a new space
  took aim at both — built on modern data, keeping the opponent
  shape, shedding the worst bends. That space is OKLab, and it is
  next." (Ep122; referenced by name only, no episode number spoken.)
- **Cross-references.** Previous: Ep120 CIELAB ("the episode's
  CIELAB", "its sibling" phrasing). Next: Ep122 OKLab by name only.
  No episode numbered above 133 and no Blend Modes episode is
  referenced by number in narration.
- **Withheld:** no claim that Luv is "more uniform" than Lab overall;
  no numeric JND for ΔE*uv; u*/v* ranges left unstated (unbounded);
  the saturated-color spacing advantage of the u′v′ plane is shown
  computed in clips but not asserted numerically in narration.
