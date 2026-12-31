# Source anchors — What is Screen? (Ep155)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **W3C Compositing and Blending Level 1, §10.1.3 (screen blend
  mode)** — the governing definition: B(Cb, Cs) = Cb + Cs − Cb·Cs,
  equivalently 1 − (1 − Cb)(1 − Cs), applied per channel. Screen
  is a SEPARABLE mode (§10.1): the function is applied to each
  color component independently. → beat 1's two written forms and
  closing separability line.
- **Mirror identity (derived, shown in full):** expanding the
  inverted form, 1 − (1 − Cb)(1 − Cs) = 1 − (1 − Cb − Cs + Cb·Cs)
  = Cb + Cs − Cb·Cs — the product form. So screening two colors
  is exactly the inverted multiply of the inverted colors:
  Screen(Cb, Cs) = 1 − Multiply(1 − Cb, 1 − Cs). → beat 1,
  sentence 4; the beat-1 mirror demo computes the two sides
  separately and shows the same picture.
- **Neutral element (derived from the formula):** Cb + 0 − Cb·0 =
  Cb, so black (Cs = 0) is the identity. Opposite pole (derived):
  Cb + 1 − Cb·1 = 1, so a white top layer gives white whatever
  the backdrop held. → beat 2, sentences 1–3.
- **Lightens only (derived, range-qualified):** on [0, 1],
  B − Cb = Cs(1 − Cb) ≥ 0 and B − Cs = Cb(1 − Cs) ≥ 0, so the
  result never falls below either input. The script states the
  guarantee inside the zero-to-one world, because beat 4 shows
  where it ends. Worked examples fixed for the demo: 0.50
  screened with 0.50 = 0.75 (three quarters, beat 1); 0.40
  screened with 0.50 = 0.70 — brighter than both parents
  (beat 2). → beats 1–2; the visuals use exactly these values.
- **Physical intuition (behaviour level, flagged as a reading,
  not a quotation):** the mode is named for projection — two
  projectors on one screen each contribute the light the other
  lacks — and photographic double exposure is the same
  construction in the darkroom: two frames sharing one piece of
  film, their lights adding. The Dec 20, 2026 Ep26 survey draft
  states the same reading ("Screen is the arithmetic of lights
  combined"). → beat 3.
- **Where editors expose it:** Photoshop files Screen in its
  lighten group (Adobe Photoshop documentation, "Blending mode
  descriptions"); `screen` is in the W3C mix-blend-mode grammar
  quoted in Ep134's source.md. → beat 3's closing sentence.
- **32-bit availability — the honest absence:** Screen is NOT on
  Adobe's current 32-bit mode list — Normal, Dissolve, Darken,
  Multiply, Lighten, Linear Dodge (Add), Difference, Hue,
  Saturation, Color, Luminosity (Adobe's current blending-mode
  documentation, quoted in Ep134's source.md). Its mirror
  Multiply is on the list; Screen is the notable exception among
  the classic modes, and the episode states the absence rather
  than passing over it. → beat 4, sentence 4; the beat-4 shelf
  grid rings Screen in red, unlit.
- **HDR behaviour (derivation level, kept at that level):** the
  inverted form's "one minus" treats 1 as the top of the range —
  an old-range constant. For a value past one, (1 − C) is
  negative, and the inverted form no longer describes projection
  (the beat-4 demo computes it at ×3 and marks the negative
  regions). The product form Cb + Cs − Cb·Cs still computes at
  any range, but the lightens-only guarantee fails there:
  Cb = Cs = 2 gives 2 + 2 − 4 = 0, darker than both inputs, and
  Cb = 2, Cs = 0.5 gives 1.5, darker than the backdrop. → beat
  4, sentences 1–3 and the doubled-backdrop demo.
- **Withheld:** any claim that Screen is physically exact for
  real projected light in encoded space (two projectors ADD
  light; Screen is the bounded-range analogue editors use, and
  the episode teaches it as the arithmetic of lights combined,
  not as a photometric identity); Screen in Lab or other
  non-RGB working spaces; version-specific availability in
  other editors.
