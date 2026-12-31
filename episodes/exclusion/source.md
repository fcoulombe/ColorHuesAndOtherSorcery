# Source anchors — What is Exclusion? (Ep147)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **W3C Compositing and Blending Level 1, §10.1.12 (exclusion
  blend mode)** — the governing definition: B(Cb, Cs) = Cb + Cs
  − 2·Cb·Cs, applied per channel. Exclusion is a SEPARABLE
  mode (§10.1). → beats 1 and 4 entire: add the two numbers,
  subtract twice their product.
- **Neutral element (derived):** Cs = 0 gives Cb + 0 − 0 = Cb,
  so black is the identity. → beat 2's "adds nothing, multiplies
  to nothing".
- **White inversion (derived):** Cs = 1 gives Cb + 1 − 2Cb =
  1 − Cb — the same inversion Difference produces, reached by
  arithmetic instead of an absolute value. → beat 2's "by the
  same road".
- **The fifty-percent signature (derived, the episode's centre):**
  Cs = 0.5 gives Cb + 0.5 − 2·Cb·0.5 = Cb + 0.5 − Cb = 0.5
  for EVERY backdrop — a fifty percent gray top returns fifty
  percent gray regardless of the backdrop. The visuals show this
  exactly: a uniform 0.5 top over the photographic backdrop returns
  a uniform 0.5 field. → beat 2.
- **Identical layers (derived):** Cs = Cb gives 2·Cb·(1 − Cb)
  — NOT black, in crisp contrast with Difference (Ep146).
  Checkpoints: Cb = 0 → 0; Cb = 1 → 0; Cb = 0.5 → 0.5 (the
  curve's peak). → beat 3 entire, including why the forensic
  trick fails: sameness reads as the layer folded against itself,
  not as a black field.
- **Softer cousin (derived geometry):** Difference's response is a
  folded plane with a crease along Cb = Cs (the discarded sign);
  Exclusion's response is the smooth bilinear surface Cb + Cs −
  2CbCs, curved by the product term and crease-free. "Gentler" and
  "bent" in the narration refer to that smoothness and to the
  identical-layer curve peaking at 0.5 — no claim that Exclusion's
  result is always numerically smaller than Difference's (it is
  not: Cb = 0.2, Cs = 0.8 gives Exclusion 0.68 against
  Difference 0.60). → beats 1 and 3.
- **Both directions (derived):** Cb = 0.8, Cs = 0.2 → 0.68
  (darkens the backdrop); Cb = 0.2, Cs = 0.8 → 0.68 (lightens
  it). A comparison, not a one-way push. → beat 3.
- **Editor / web availability:** Photoshop exposes Exclusion in
  its layer blend list; `exclusion` is in the W3C mix-blend-mode
  grammar quoted in Ep134's source.md, so CSS has it in every
  browser. → beat 4.
- **32-bit availability — an absence, stated as one:** Exclusion
  is NOT on Adobe's current 32-bit mode list (Normal, Dissolve,
  Darken, Multiply, Lighten, Linear Dodge (Add), Difference, Hue,
  Saturation, Color, Luminosity — the list quoted in Ep134's
  source.md). The episode says exactly that and no more. →
  beat 4.
- **HDR behaviour (derived, kept at derivation level):** the
  formula's constants are sized for the zero-to-one range. For
  HDR inputs the product term grows with the square of the values
  while the sum grows linearly, so the result can go negative and
  out of range: Cb = Cs = 10 gives 10 + 10 − 200 = −180. The
  gentle inverter does not survive linear HDR data; no stronger
  claim (about any implementation's actual HDR handling) is made.
  → beat 4.
- **Withheld:** the blend-then-composite alpha pipeline detail
  (series machinery, as in Ep146); any claim about Exclusion in
  Lab or other non-RGB working spaces; GIMP/Krita layer-mode
  naming variants.
