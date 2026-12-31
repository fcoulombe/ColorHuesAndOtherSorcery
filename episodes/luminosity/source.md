# Source anchors — What is Luminosity? (Ep153)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **W3C Compositing and Blending Level 1, §10.2 — the non-separable
  helpers (quoted at spec level; shared by Ep150–153; the ONLY
  machinery this episode teaches — there is no per-channel formula
  for Luminosity):**
  - `Lum(C) = 0.3 × C_red + 0.59 × C_green + 0.11 × C_blue`
  - `Sat(C) = max(C_red, C_green, C_blue) − min(C_red, C_green, C_blue)`
  - `ClipColor(C)`: let `L = Lum(C)`, `n = min(C_red, C_green,
    C_blue)`, `x = max(C_red, C_green, C_blue)`; if `n < 0`, set
    `C = L + (((C − L) × L) / (L − n))`; if `x > 1`, set
    `C = L + (((C − L) × (1 − L)) / (x − L))`; return C. (Both pins
    are taken from the INPUT color's n and x.)
  - `SetLum(C, l) = ClipColor(C + (l − Lum(C)))` — shift every
    channel by the same difference, then clip.
  - `SetSat(C, s)`: sort the channels into min / mid / max roles;
    if max > min, set `mid = ((mid − min) × s) / (max − min)` and
    `max = s`; otherwise set mid = max = 0; in both cases min = 0.
    (Used by Hue and Saturation; Luminosity itself does not call
    it — its backdrop color passes through SetLum untouched in
    hue and saturation, as far as ClipColor allows.)
- **The mode itself (W3C §10.2, quoted):** Luminosity —
  `B(Cb, Cs) = SetLum(Cb, Lum(Cs))`. The spec's own description:
  "Creates a color with the luminosity of the source color and
  the hue and saturation of the backdrop color." It is the exact
  mirror of Color (Ep152, `SetLum(Cs, Lum(Cb))`): the two formulas
  swap which layer is re-lit and which layer donates the light.
  → beats 1 and 3.
- **Neutral element (derived from the formula):** the result
  equals the backdrop exactly when Lum(Cs) = Lum(Cb), pixel by
  pixel — there is NO single neutral color for this mode, and
  beat 2 says so. The clean special case (derived): a top layer
  that IS the backdrop's own luminosity map (the gray image
  Lum(Cb) at every pixel) has Lum(Cs) = Lum(Cb) everywhere, so it
  changes nothing at all — beat 2's proof case, and the visuals
  compute exactly it (result identical to the backdrop).
- **The brightness-swap use (beat 3):** because the result's
  luminosity is Lum(Cs) everywhere and its hue/saturation are the
  backdrop's, the mode transplants one picture's brightness
  structure onto another's color character. The sharpening/toning
  use is stated at BEHAVIOUR level only: a layer blended in
  Luminosity contributes its light-and-dark pattern without
  contributing its hues, which is why editors reach for it when a
  move must not shift hue. No claim is made about any specific
  editor feature's internals.
- **Neither darkens nor lightens (beat 3, derived):** the result
  brightens exactly where Lum(Cs) > Lum(Cb) and darkens where
  Lum(Cs) < Lum(Cb) — the top layer's luminosity MAP decides,
  pixel by pixel. Stated exactly so.
- **Non-separable (beat 4):** Lum is a function of the whole
  color; no per-channel function can reproduce SetLum, because
  shifting one channel changes luminosity, saturation, and hue
  together. Helper composition only — never per-channel math.
- **Family close (beat 4, spec-level):** the four W3C §10.2 modes
  exhaust the component hand-offs: Hue = SetLum(SetSat(Cs,
  Sat(Cb)), Lum(Cb)); Saturation = SetLum(SetSat(Cb, Sat(Cs)),
  Lum(Cb)); Color = SetLum(Cs, Lum(Cb)); Luminosity =
  SetLum(Cb, Lum(Cs)). With Luminosity the family is complete —
  the handoff out of the family to Multiply (Ep154, the classics
  shelf) is the atlas's own order per sections.json.
- **Editor exposure (beat 4):** Photoshop (its own Luminosity
  mode); the W3C `mix-blend-mode` grammar (quoted in Ep134's
  source.md) contains `luminosity`; PDF's blend-mode set likewise
  carries Luminosity.
- **32-bit availability (beat 4):** Adobe's current blending-mode
  documentation lists the modes available for 32-bit images as:
  Normal, Dissolve, Darken, Multiply, Lighten, Linear Dodge
  (Add), Difference, Hue, Saturation, Color, Luminosity.
  Luminosity IS on that list — the episode may and does state it.
- **Linear / HDR behaviour (beat 4, kept at derivation level):**
  the Lum weights (0.3 / 0.59 / 0.11) are the Rec. 601 luma
  weights, defined on the working space's own channels — the
  transplant is computed on whatever encoding the pipeline hands
  it (derived: Lum is not invariant under a nonlinear
  re-encoding). ClipColor's pins are written against the 0–1
  interval (n < 0, x > 1): on HDR values above 1 the x > 1 pin
  engages constantly, rescaling re-lit colors back toward the
  luminosity they were set to — the narration claims exactly
  that and no more. Hue and saturation are held only "as steady
  as the range allows" (the narration's hedge), because a color
  pushed far out of range cannot keep all three properties.
- **Withheld:** any claim about a specific editor's sharpening
  or toning feature internals (the episode claims the blend
  mode's behaviour, not a feature's pipeline); the exact
  out-of-gamut hue behaviour of ClipColor beyond the hedge
  above; any per-channel approximation of the mode.
