# Source anchors — What is Linear Light? (Ep143)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **Formula (implementation consensus):** per channel,
  Cs < 0.5 → LinearBurn(Cb, 2·Cs); Cs ≥ 0.5 → LinearDodge(Cb,
  2·(Cs − 0.5)), the parents as established in Ep137 (Linear Burn)
  and Ep29 (Linear Dodge = Plus). Not in the W3C grammar, not in
  the PDF blend list; Adobe documents the behaviour (below), the
  closed form is implementation consensus (Wikipedia, "Blend
  modes", Linear Light). Anchor level stated honestly. → beat 1.
- **The single-line identity (beat 2, derived, exact):**
  LinearBurn(Cb, 2Cs) = max(0, Cb + 2Cs − 1) and
  LinearDodge(Cb, 2(Cs − 0.5)) = min(1, Cb + 2Cs − 1): both halves
  are the SAME expression, B = clamp(Cb + 2Cs − 1, 0, 1) — the
  backdrop shifted by the top color's signed distance from middle
  gray, doubled. The weld has no seam discontinuity and no curve;
  beat 2's claim is this identity in words. ✓
- **Neutral element (derived):** Cs = 0.5 → Cb + 0 = Cb from both
  halves. ✓ → beat 1.
- **Fixed-rate cost (beat 3, derived):** the shift is (2Cs − 1),
  independent of Cb: Cs = 0.25 shifts every channel by −0.5, so
  any backdrop channel ≤ 0.5 lands on black — "shadows end, half a
  range early" is the arithmetic, not a metaphor. Mirror above
  the seam. ✓
- **Adobe description (beat 3):** "Burns or dodges the colors by
  decreasing or increasing the brightness, depending on the blend
  color. If the blend color (light source) is lighter than 50%
  gray, the result color is lightened by increasing the
  brightness. If the blend color is darker than 50% gray, the
  result color is darkened by decreasing the brightness." (Adobe
  Photoshop blending-mode descriptions.) The brightness/contrast
  contrast with Vivid Light (Ep142) is Adobe's own framing. ✓
- **Editor exposure:** Photoshop (contrast group); GIMP, Krita,
  Affinity mirror the shelf. Absent from CSS and PDF. → beat 4.
- **HDR / 32-bit (beat 4):** the weld's shift is bounded by one
  unit of the [0, 1] range (the −1 in Cb + 2Cs − 1), so against
  HDR values in the tens or hundreds the whole mode is a nudge —
  Ep137's constant argument applied to the weld. Adobe's current
  32-bit mode list (quoted in Ep134's source.md) does NOT include
  Linear Light. ✓
- **Withheld:** nothing material. No competing published formula.
