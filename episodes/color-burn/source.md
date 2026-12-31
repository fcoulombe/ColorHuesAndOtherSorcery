# Source anchors — What is Color Burn? (Ep136)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **W3C Compositing and Blending Level 1, §10.1.8 (color-burn blend
  mode)** — the governing definition, quoted verbatim: "Darkens the
  backdrop color to reflect the source color. Painting with white
  produces no change." Formula:
    if Cb == 1 → B = 1
    else if Cs == 0 → B = 0
    else B = 1 − min(1, (1 − Cb) / Cs)
  Color Burn is SEPARABLE (§10.1). → beat 2's "invert, divide,
  invert" is the same formula read as operations: (1 − Cb) is the
  inverted backdrop, the division by Cs is the engine, min(1, ·) is
  the clamp, and the outer 1 − is the final inversion. Beat 2's
  three division cases check out against the formula: Cs near 1 →
  quotient ≈ (1 − Cb) → B ≈ Cb; Cs = 0.5 → quotient doubles; Cs →
  0 → quotient → ∞ → clamped → B = 0. The Cs == 0 pin ("black
  paint, black result") is the spec's own guard against the
  division by zero, stated in that order in the spec (the Cb == 1
  pin is checked first; see Withheld).
- **Neutral element (from the spec's own text):** "Painting with
  white produces no change" — white is the identity; the formula
  confirms it: Cs = 1 → 1 − min(1, 1 − Cb) = Cb. Darkens only
  (derived): for Cs ≤ 1, (1 − Cb)/Cs ≥ (1 − Cb), so B ≤ Cb always.
- **Adobe Photoshop documentation:** Color Burn "darkens the base
  color to reflect the blend color by increasing the contrast
  between the two. Blending with white produces no change." → beat
  3's "increasing the contrast" framing, attributed to Adobe in the
  narration itself. The per-channel division skewing hues and
  swelling saturation is the formula applied channel-wise
  (separable), demonstrated computed in the visuals.
- **Dodge mirror (beat 3, derived):** with the W3C color-dodge
  formula (§10.1.7: min(1, Cb / (1 − Cs)) with its own pins),
  1 − Dodge(1 − Cb, 1 − Cs) = 1 − min(1, (1 − Cb)/Cs) = Burn(Cb,
  Cs) — Color Burn is exactly Color Dodge evaluated on the inverted
  layers and inverted back. The forward reference is by role only;
  Ep140 Color Dodge will carry the full derivation from its side.
- **Unit-interval dependence (beat 4):** the formula's inversion
  term (1 − Cb) presumes Cb ∈ [0, 1]; for Cb > 1 (linear HDR) the
  term goes negative and the quotient loses the burn meaning.
  Consistent with Adobe's current 32-bit mode list, which does NOT
  include Color Burn (list quoted in Ep134's source.md). CSS
  blending is specified over the (encoded) blending color space, so
  the web's color-burn lives in the encoded world by construction.
- **Darkroom etymology (beat 1):** "burning in" is the standard
  darkroom term for giving a region of a print additional enlarger
  exposure to darken it — general photographic practice, stated at
  that level only.
- **Withheld:** the Cb == 1 checked-first pin (a pure-white
  backdrop stays white even under a black source, by the spec's
  case order) — a real spec detail, but a corner the photographic
  demo will not showcase and the narration does not claim either
  way ("black paint, black result" is claimed in the Cs == 0 case
  for the general backdrop; the demo's plates avoid a pure-white
  backdrop under a pure-black source patch so narration and pixels
  cannot disagree). Vendor-specific rounding of the division in
  8-bit implementations is also withheld.
