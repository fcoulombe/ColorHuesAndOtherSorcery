# Source anchors — What is Color Dodge? (Ep140)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **Formula:** W3C Compositing and Blending Level 1, §10.1.7
  ("color-dodge blend mode"), read directly from the spec Dec 30,
  2026: "if Cb == 0, B = 0; else if Cs == 1, B = 1; else B =
  min(1, Cb / (1 − Cs))" — and its prose: "Brightens the backdrop
  color to reflect the source color. Painting with black produces
  no changes." → beats 1–2. The pin ORDER is the spec's own:
  the backdrop check (Cb == 0) comes FIRST, so white over black
  gives black, not white; beat 2's wording ("white, over any
  backdrop but black", "a black backdrop is checked first") states
  exactly this. The visuals will respect the same order.
- **Neutral element (spec prose + derived):** Cs = 0 → Cb / 1 =
  Cb; black is neutral, per the spec's own sentence. → beat 2.
- **Worked behaviour (beat 2, derived):** Cb = 0.30: Cs = 0.5 →
  0.30 / 0.5 = 0.60 (the backdrop doubles); Cs → 1 drives the
  quotient past 1 and the clamp lands the pixel on white. ✓
- **Adobe description (beat 3):** "brightens the base color to
  reflect the blend color by decreasing contrast between the two.
  Blending with black produces no change." (Adobe Photoshop
  blending-mode descriptions — the contrast clause is what beat 3
  quotes in paraphrase.)
- **Mirror identity (beat 3, derived):** Dodge(Cb, Cs) = 1 −
  Burn(1 − Cb, 1 − Cs) with the W3C pin orders on both sides —
  verified numerically to 0.0 error on the episode layers during
  Ep136's production. Per-channel independent division ⟹ hue skew
  and saturation drain as channels clip at different rates. ✓
- **Range argument (beat 4, derived):** the complement 1 − Cs goes
  negative for Cs > 1, so the formula is meaningless in HDR —
  the mirror of Ep136's inversion argument. Adobe's current
  32-bit mode list (quoted in Ep134's source.md) does NOT include
  Color Dodge. CSS blends encoded values (the W3C grammar's
  domain). ✓
- **Withheld:** nothing material. No competing published formula.
