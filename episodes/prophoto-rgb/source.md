# What is ProPhoto RGB? — claims anchors (source.md)

Audited Dec 30, 2026, before recording, against the primary source:
the ROMM RGB specification, standardized as ISO 22028-2 (Reference
Output Medium Metric RGB, developed by Kodak). Every narration claim
below traces to the verified fact spine supplied with the commission
and to that specification.

- **Origin / naming.** ProPhoto RGB is Kodak's very-wide-gamut working
  space, standardized as ROMM RGB (Reference Output Medium Metric) in
  ISO 22028-2; "ProPhoto RGB" is the name Adobe's products popularized.
  Narration beat 1 states the standardization, the expansion of the
  acronym, and the Adobe popularization. The ISO number itself is
  carried on screen (beat-1 chip), not spoken. ✓ (ISO 22028-2.)
- **Design brief.** The space was drawn so that essentially every real
  surface color fits inside it — it covers about 90% of the CIELAB
  surface-color volume (Pointer's gamut class). Narration hedges:
  "essentially every color a camera can capture, and every real
  surface color, fits inside it" (beat 1) and "covers about ninety
  percent of real surface colors" (beat 3). ✓
- **Primaries.** R (0.7347, 0.2653), G (0.1596, 0.8404), B (0.0366,
  0.0001) in CIE 1931 xy. The red primary sits essentially on the
  spectral locus (it coincides with the locus's long-wave end),
  green at the locus's edge, and the BLUE primary lies OUTSIDE the
  locus — an imaginary color no real light can be. Narration beat 2
  states all six coordinates and the blue primary's status. ✓
  (ISO 22028-2 primaries table.)
- **White point.** D50, xy (0.3457, 0.3585) — the print world's white,
  not D65. Narration beat 2; the D50 xy is shown on screen, not
  spoken. ✓
- **Transfer function.** Gamma 1.8 with a short linear toe near black;
  the toe joins the power curve at 1/512 ≈ 0.001953. Narration beat 2
  gives the gamma and the toe's existence ("a short straight toe near
  black"); the 1/512 join value is carried on screen (beat-2 chip)
  and here, not spoken. ✓ (ISO 22028-2 encoding function.)
- **Imaginary share.** Roughly 13% of the encodable gamut is imaginary
  colors — code values outside the spectral locus. Narration beat 3
  hedges both ways the spine prescribes: "roughly an eighth" and
  "about thirteen percent of its gamut". Note: this is a share of the
  encodable gamut, NOT a share of the triangle's xy-diagram area
  (sampling the drawn xy polygon gives a much smaller area share);
  the beat-3 visual therefore labels it as a share of encodable
  colors and never as diagram area. ✓
- **The 16-bit rule.** With that much empty room, 8 bits per channel
  spread too thin and steps become visible as banding in smooth
  gradients; 16-bit per channel is effectively mandatory. Adobe's own
  guidance: never edit ProPhoto RGB in 8-bit. Narration beat 3 states
  the mechanism and quotes the guidance's substance ("never edit Pro
  Photo in eight bits"). ✓
- **Role.** An editing/archival MASTER space, not a delivery space:
  nothing a user owns can display most of it, so delivery always
  means converting down (sRGB for the web, a press profile for
  print). Narration beat 4. ✓
- **Lightroom.** Lightroom's internal develop space uses ProPhoto's
  primaries and D50 with a linear tone curve (the RIMM variant).
  Narration beat 4 states it exactly that way — "shares Pro Photo's
  primaries and its D fifty white, with a linear tone curve" — never
  "Lightroom works in ProPhoto". ✓
- **Cross-references.** Previous Ep129 Adobe RGB (spoken as the
  opening contrast, beat 1: "Adobe RGB was the compromise"). Next
  Ep131 ACEScg — spoken handoff beat 4: stills went wide with
  imaginary primaries; cinema went scene-referred. No episode above
  133 is referenced by number anywhere in narration. ✓
- **Withheld:** no "% of visible colors" conversion of any diagram
  figure; no claim that the space matches any display or press; the
  RIMM acronym is not spoken (the linear-curve fact is stated
  without it); no numeric banding threshold invented — the beat-3
  banding visual is computed from real quantization (see
  make_clips.py).
- **Visual data.** The chromaticity diagram in make_clips.py is drawn
  from tabulated CIE 1931 spectral-locus xy points embedded in the
  file; all three triangles (sRGB, Adobe RGB, ProPhoto RGB) are
  plotted from their real published primaries. The part of the
  ProPhoto triangle outside the locus is shaded distinctly and
  labelled as imaginary territory. The banding panels quantize a real
  gradient through the actual ProPhoto encoding (primaries matrix
  from the xy primaries + D50 white, gamma 1.8 with the 1/512 toe,
  Bradford adaptation to D65 for the sRGB screen) at 8-bit and
  16-bit depths.
