# Source anchors — What is Linear Burn? (Ep137)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **Formula:** B(Cb, Cs) = Cb + Cs − 1, clamped to the working
  range (below at 0). Linear Burn is NOT in the W3C Compositing and
  Blending Level 1 grammar and NOT in the PDF blend-mode set — it
  is a Photoshop-lineage mode. Anchors: Adobe Photoshop
  documentation's description ("Looks at the color information in
  each channel and darkens the base color to reflect the blend
  color by decreasing the brightness. Blending with white produces
  no change") and the formula as documented in the standard blend
  mode references (Wikipedia, "Blend modes", Dodge and burn
  section: "The Linear Burn mode sums the value in the two layers
  and subtracts 1. This is the same as inverting each layer, adding
  them together (as in Linear Dodge), and then inverting the
  result. Blending with white leaves the image unchanged."). →
  beats 1 and 3. The anchor level is stated honestly: Adobe
  documents the behaviour and the neutral element; the closed-form
  formula is implementation consensus, not an Adobe-published
  equation.
- **Neutral element (derived + Adobe's text):** Cs = 1 → Cb + 1 −
  1 = Cb. White is neutral, matching Adobe's "blending with white
  produces no change".
- **Floor arithmetic (beat 2, derived):** 0.5 + 0.5 − 1 = 0 — two
  mid grays burn to black. Darkens only: Cb + Cs − 1 ≤ Cb ⟺ Cs ≤
  1. ✓
- **Darker-than-Multiply theorem (beat 2, derived):** for a, b ∈
  [0, 1], ab − (a + b − 1) = (1 − a)(1 − b) ≥ 0, so Linear Burn's
  result never exceeds Multiply's on the same pair, with equality
  iff a = 1 or b = 1. The narration's "the sum minus one never
  exceeds the product; the two agree only when one side is white"
  is this identity in words. (Multiply itself is Ep154; the forward
  reference is by role — "the gentler darkener waiting later in
  this atlas".)
- **Complement identity (beat 3, derived):** Cb + Cs − 1 = Cb −
  (1 − Cs) — "the backdrop minus the top color's complement". And
  Linear Burn is the mirror of Linear Dodge under inversion:
  1 − DodgeLin(1 − Cb, 1 − Cs) = 1 − ((1 − Cb) + (1 − Cs)) =
  Cb + Cs − 1. Linear Dodge = Plus, established in Ep29 (What is
  Additive Blending?: "in image editors it survives under a
  plainer name: linear dodge, which is just the two layers
  summed"). → beat 3's alpha-section callback.
- **Editor exposure:** Photoshop (Darken group), GIMP, Krita,
  Affinity Photo all ship a Linear Burn mode mirroring Photoshop's
  shelf; absent from CSS mix-blend-mode (grammar quoted in Ep134's
  source.md) and from the PDF blend modes. → beat 3.
- **HDR behaviour (beat 4):** the additive part of the formula is
  range-free, but the subtracted constant is one full [0, 1] range:
  at Cb = 100, Cs = 0.5 the result is 99.5 — a negligible relative
  change — so the burn depth is anchored to the SDR white point
  while scene range grows. Consistent with Adobe's current 32-bit
  mode list, which does NOT include Linear Burn (list quoted in
  Ep134's source.md). The narration attributes the 32-bit absence
  to Photoshop's list and presents the constant argument as the
  explanation ("the formula explains the exile") — an inference,
  phrased as one.
- **Withheld:** the Subtract mode's near-identical arithmetic
  (Ep148's subject — Subtract differs in its neutral element;
  importing that distinction here would front-run it); any claim
  about Linear Burn in video editors (availability varies by
  version).
