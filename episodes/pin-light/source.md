# Source anchors — What is Pin Light? (Ep144)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026; anchors banked in
doc-review/blend-modes-prep-2026-12-30.md, "Waves 3–5"):

- **Formula (implementation consensus):** per channel,
  Cs < 0.5 → min(Cb, 2·Cs) — Darken fed the doubled source;
  Cs > 0.5 → max(Cb, 2·(Cs − 0.5)) — Lighten fed the doubled
  excess. Photoshop native; NOT in the W3C Compositing and
  Blending Level 1 mode list and NOT in the PDF blend-mode set.
  Adobe documents the behaviour and the contrast-group filing
  (below); the closed form is implementation consensus
  (Wikipedia, "Blend modes", Pin Light) — the same anchor level
  Ep137 (Linear Burn) stated for its formula. → beats 1–2.
- **Adobe description (beats 1, 3):** Adobe's Photoshop
  blending-mode descriptions characterize Pin Light as replacing
  colors depending on the blend color: where the blend color is
  darker than 50% gray, backdrop pixels lighter than the blend
  color are replaced and darker ones do not change; where it is
  lighter than 50% gray, the mirror holds. The narration's
  beat-3 form (below the seam nothing can brighten, above it
  nothing can darken; each channel lands on the backdrop or the
  doubled source) is that behaviour read off the closed form:
  min and max SELECT one of their two arguments, so no channel
  value is ever blended into a new intermediate. Derived, exact.
  ✓
- **Neutral element (derived):** Cs = 0.5 → min(Cb, 1) = Cb from
  the Darken half and max(Cb, 0) = Cb from the Lighten half:
  50% gray exactly, and the two halves agree there, so the seam
  is continuous — no jump at the weld. ✓ → beat 1.
- **Extremes (derived, exact):** Cs = 0 → min(Cb, 0) = 0 (black);
  Cs = 1 → max(Cb, 1) = 1 (white). Unlike the Vivid Light parents
  (Ep142), whose pins reserve single points and forced hedged
  narration, the min/max parents reach their extremes on the
  whole channel, so beat 2 states the extremes without a hedge.
  ✓
- **The hook (derived):** the weld switches PARENTS at the seam —
  Darken/Lighten here, Color Burn/Color Dodge in Vivid Light
  (Ep142), the additive Linear Burn/Linear Dodge pair in Linear
  Light (Ep143). Beat 1 opens from Ep143's recorded handoff
  ("the weld learns to swap parents entirely — darken and
  lighten take their turns at the seam"). ✓
- **Separable (derived):** the formula is per channel with no
  cross-channel term; the beat-2 demo pixel is computed, not
  asserted: Cb = (0.70, 0.30, 0.50), Cs = (0.30, 0.70, 0.50) →
  (min(0.70, 0.60), max(0.30, 0.40), 0.50) = (0.60, 0.40, 0.50) —
  one channel darkens, one lightens, one sits on the seam. ✓
- **Editor exposure:** Photoshop (contrast group, with Vivid
  Light, Linear Light and Hard Mix); the editors that mirror
  Photoshop's shelf carry it. Absent from CSS and PDF. → beat 4.
- **HDR / 32-bit (beat 4, derived):** the seam (0.5) and the
  doubling are units of the old [0, 1] range — the doubled
  candidates still stop at 1. Against HDR backdrop values far
  past 1, Lighten (max) can never lift them (the backdrop always
  wins) and Darken (min) can only crush them down to ≤ 1, so the
  balanced choice the weld promises is gone — the Ep142/143
  old-range argument applied to a selection weld. Adobe's
  current 32-bit mode list (quoted in Ep134's source.md:
  Normal, Dissolve, Darken, Multiply, Lighten, Linear Dodge
  (Add), Difference, Hue, Saturation, Color, Luminosity) does
  NOT include Pin Light; beat 4 states the absence. ✓
- **Withheld:** GIMP/Krita/Affinity availability stated only at
  the "mirrors Photoshop's shelf" level (no version-specific
  claims); Photoshop's internal 8-bit rounding of the doubled
  source (the closed form is stated in continuous values, as
  throughout the atlas); any claim about behaviour at Cs
  exactly 0.5 beyond the derived continuity above (both halves
  return Cb, so no implementation choice is audible in the
  narration).
