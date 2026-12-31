# Source anchors — What is Subtract? (Ep148)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **Formula (Photoshop form):** per channel, B(Cb, Cs) = max(0, Cb −
  Cs). Subtract is a Photoshop-lineage mode that is ALSO in the PDF
  blend-mode set; it is NOT in the W3C Compositing and Blending
  Level 1 grammar (the normative `mix-blend-mode` list quoted in
  Ep134's source.md contains no subtract). Anchor levels, stated
  honestly: Adobe's Photoshop documentation documents the behaviour
  (the blend color is subtracted from the base color, channel by
  channel) and the neutral element; the closed-form formula above
  is implementation consensus, not an Adobe-published equation. →
  beats 1 and 3.
- **PDF form — the same arithmetic (spec + derived):** the PDF
  blend list writes Subtract as B = 1 − min(1, (1 − Cb) + Cs).
  The two forms are identical, by cases on (1 − Cb) + Cs:
  * if (1 − Cb) + Cs ≤ 1, i.e. Cs ≤ Cb, the PDF form gives
    1 − ((1 − Cb) + Cs) = Cb − Cs ≥ 0 — the Photoshop form's
    unfloored value, which its floor leaves alone;
  * if (1 − Cb) + Cs > 1, i.e. Cs > Cb, the PDF form gives
    1 − 1 = 0, and the Photoshop form gives max(0, Cb − Cs) = 0
    because Cb − Cs < 0.
  So 1 − min(1, (1 − Cb) + Cs) = max(0, Cb − Cs) on the whole
  unit square — "two spellings, one subtraction" (beat 3).
- **Neutral element (derived + Adobe's text):** Cs = 0 → Cb − 0 =
  Cb. Black is neutral. → beat 2.
- **White extreme (derived):** Cs = 1 → Cb − 1 ≤ 0 for every Cb in
  [0, 1], so the floor returns 0 in every channel: a white top
  layer gives black everywhere. → beat 2.
- **Worked example (beat 2, derived):** 0.60 − 0.25 = 0.35 — the
  gap between the two colors, kept (no floor involved).
- **Darkens only (derived):** Cb − Cs ≤ Cb ⟺ Cs ≥ 0, and the floor
  can only lower the result further, so Subtract never returns a
  value above the backdrop in any channel: it darkens, it never
  lightens. The floor at zero is where overshoot detail is lost —
  distinct backdrop/top pairs with Cb ≤ Cs all land on the same
  black. → beat 2.
- **Separable (derived from the formula's shape):** the formula
  reads one channel of each layer at a time, so a colored top
  layer subtracts different amounts per channel and hues shift as
  they darken. → beat 3.
- **Editor exposure:** Photoshop native (the arithmetic modes);
  GIMP, Krita and the other editors that mirror Photoshop's shelf
  carry a Subtract mode; absent from CSS mix-blend-mode (the W3C
  grammar above) but present in the PDF blend-mode set — the
  passport beat 3 contrasts with Linear Burn (Ep137), which is in
  neither list. → beat 3.
- **32-bit availability:** Adobe's current blending-mode
  documentation lists the modes available for 32-bit images as:
  Normal, Dissolve, Darken, Multiply, Lighten, Linear Dodge (Add),
  Difference, Hue, Saturation, Color, Luminosity. Subtract is NOT
  on that list — beat 4 states the absence, nothing more.
- **HDR behaviour (DERIVATION level — labelled as such):** plain
  subtraction carries no old-range constant (contrast Linear Burn,
  Ep137, whose subtracted 1 is one full [0, 1] range): Cb − Cs is
  the same arithmetic at any scale, so subtraction is native to
  linear data. The floor at zero is the only range-bound step.
  Skipping the floor is exactly the un-clamped difference
  computation behind difference mattes, where negative results
  still carry information. This is a derivation from the formula,
  NOT a claim about how Photoshop behaves in float — no such
  claim is made anywhere in the episode.
- **Withheld:** any claim about Photoshop's behaviour in
  floating-point beyond the documented formula above; any claim
  about Subtract in video editors (availability varies by
  version); the near-identical arithmetic of Linear Burn beyond
  the one passport contrast beat 3 makes (Ep137's own subject).
