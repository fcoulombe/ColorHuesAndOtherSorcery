# Source anchors — What is Multiply? (Ep154)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **W3C Compositing and Blending Level 1, §10.1.2 (multiply blend
  mode)** — the governing definition: B(Cb, Cs) = Cb · Cs, applied
  per channel. Multiply is a SEPARABLE mode (§10.1): the function
  is applied to each color component independently. → beat 1's
  formula and closing separability line; beat 4's mirror teaser
  formula for Screen is §10.1.3's, derived below under Ep155.
- **Neutral element (derived from the formula):** Cb · 1 = Cb for
  every channel, so white (Cs = 1) is the identity. Opposite pole
  (derived): Cb · 0 = 0, so a black top layer gives black whatever
  the backdrop held. → beat 2, sentences 1–3.
- **Darkens only (derived):** for a, b in [0, 1], a·b ≤ a and
  a·b ≤ b, so the result never exceeds either input in any
  channel. Worked example fixed for the demo: 0.80 × 0.50 = 0.40 —
  darker than both parents. Half × half = 0.25 (beat 1). → beats
  1–2; the visuals use exactly these values.
- **Physical intuition (behaviour level, flagged as a reading, not
  a quotation):** stacked transparencies and filters multiply
  transmittances — each layer passes a fraction of the light, so
  the surviving light is the product of the fractions. This is
  the standard physical reading of the formula (the Dec 20, 2026
  Ep26 survey draft states it the same way, flagged there as
  interpretation), and it is why the mode reads as the
  shadow-and-print mode: shadows, ink and toner all work by
  removing a fraction of the light. In 3D rendering a light's
  color and a surface's color likewise combine by per-channel
  multiplication in a linear pipeline — the connection the
  series' own rendering episodes rely on. → beat 3.
- **Where editors expose it:** Photoshop files Multiply in its
  darken group (Adobe Photoshop documentation, "Blending mode
  descriptions"); `multiply` is in the W3C mix-blend-mode grammar
  quoted in Ep134's source.md, and Multiply is a member of the
  PDF blend-mode set (ISO 32000). → beat 3's closing sentence.
- **32-bit availability:** Multiply IS on Adobe's current 32-bit
  mode list — Normal, Dissolve, Darken, Multiply, Lighten,
  Linear Dodge (Add), Difference, Hue, Saturation, Color,
  Luminosity (Adobe's current blending-mode documentation,
  quoted in Ep134's source.md). → beat 4. The beat-4 shelf grid
  shows the atlas's 25 modes, of which the nine on that list are
  lit; Normal and Linear Dodge (Add) are on Adobe's list but are
  not atlas entries, so they do not appear in the grid.
- **HDR behaviour (derivation level):** the product is defined at
  any range and needs no ceiling, clamp or special case — the
  product of two HDR values is simply a larger (or smaller) HDR
  value, and in linear light the multiplication IS the physical
  combination of light color and surface color. Stated in the
  script as the one formula HDR never asked to change; this is a
  derivation from the formula's form, not a spec quotation. →
  beat 4, sentences 1–3.
- **Opening continuity:** beat 1 opens from Ep153 Luminosity's
  handoff ("the two oldest modes of all") — Multiply and Screen
  are the atlas's closing pair, appended from the Ep26 survey
  (prep sheet, waves 3–5 anchors, banked Dec 30, 2026).
- **Withheld:** any claim that multiplying ENCODED (gamma-space)
  values is physically exact — the transmittance reading is exact
  only for linear values, and the episode teaches the linear
  pipeline as the native home without asserting that editor
  defaults work there; Multiply in Lab or other non-RGB working
  spaces (implementations differ); the "Multiply" brush-tool and
  layer-effect variants.
