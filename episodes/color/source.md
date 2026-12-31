# Source anchors — What is Color? (Ep152)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **W3C Compositing and Blending Level 1, §10.2 — the non-separable
  helpers (quoted at spec level; these four definitions are shared
  by Ep150–153 and are the ONLY machinery this episode teaches —
  there is no per-channel formula for Color):**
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
    (Used by Hue and Saturation; Color itself does not call it —
    see the contrast below.)
- **The mode itself (W3C §10.2, quoted):** Color —
  `B(Cb, Cs) = SetLum(Cs, Lum(Cb))`. The spec's own description:
  "Creates a color with the hue and saturation of the source color
  and the luminosity of the backdrop color." That sentence IS the
  episode: the top layer supplies hue and saturation; the backdrop
  supplies luminosity; nothing else survives from either layer.
  → beats 1 and 3.
- **The Hue contrast (beat 3, spec-level, the family's whole
  point):** Hue (Ep150) is
  `SetLum(SetSat(Cs, Sat(Cb)), Lum(Cb))` — it first re-sets the TOP
  color's saturation to the BACKDROP's saturation, so Hue's result
  carries the top's hue, the backdrop's saturation, and the
  backdrop's luminosity. Color has no SetSat step: the top's
  saturation crosses with its hue at full strength. The narration
  states exactly this ("hue kept the backdrop's saturation and
  borrowed only the top layer's hue… the top layer's saturation
  comes across with its hue, at full strength").
- **Neutral element (derived from the formula):** the result
  equals the backdrop exactly when SetLum(Cs, Lum(Cb)) = Cb,
  which needs the top's hue and saturation to already be the
  backdrop's own, pixel by pixel — there is NO single neutral
  color for this mode, and beat 2 says so. The clean special case
  (derived): a flat GRAY top has Sat = 0, so the result is a color
  of zero saturation at the backdrop's luminosity — the backdrop's
  own luminosity map, drawn as gray ("the picture drains to its
  own brightness map"). The visuals compute exactly this.
- **Colorize framing (beat 3):** because the result's luminosity
  is Lum(Cb) everywhere, ALL brightness structure in the result —
  modeling, gradients, shadow — is the backdrop's; applying the
  mode over a grayscale backdrop (Sat(Cb) = 0) is the editor's
  standard colorizing construction. Stated at behaviour level.
- **Non-separable (beat 4):** Lum and Sat are functions of the
  whole color (a weighted sum and a max−min spread); no per-channel
  function B(Cb, Cs) can reproduce SetLum, because shifting one
  channel changes Lum, Sat, and hue together. The episode teaches
  the helper composition only — never per-channel math.
- **Editor exposure (beat 4):** Photoshop (its own Color mode);
  the W3C `mix-blend-mode` grammar (quoted in Ep134's source.md)
  contains `color`; PDF's blend-mode set likewise carries Color.
- **32-bit availability (beat 4):** Adobe's current blending-mode
  documentation lists the modes available for 32-bit images as:
  Normal, Dissolve, Darken, Multiply, Lighten, Linear Dodge
  (Add), Difference, Hue, Saturation, Color, Luminosity. Color IS
  on that list — the episode may and does state it.
- **Linear / HDR behaviour (beat 4, kept at derivation level):**
  the Lum weights (0.3 / 0.59 / 0.11) are the Rec. 601 luma
  weights, defined on the working space's own channels — the spec
  applies them to whatever RGB triple the space hands it, so the
  same two colors can be re-lit differently in a linear space
  than in an encoded one (derived: Lum is not invariant under a
  nonlinear re-encoding). ClipColor's pins are written against
  the 0–1 interval (n < 0, x > 1): on HDR values above 1 the
  x > 1 pin engages constantly, rescaling colors back toward
  their set luminosity — the narration claims exactly that and
  no more. ClipColor's rescaling is about L, so it preserves the
  set luminosity exactly; hue and saturation are held only "as
  steady as the range allows" (the narration's hedge), because a
  color pushed far out of range cannot keep all three.
- **Withheld:** any claim that a named editor's separate
  "Colorize" checkbox/tool is this mode (editor colorize tools
  are typically HSL-space operations, not the W3C composition —
  the episode claims the blend mode only); the exact out-of-gamut
  hue behaviour of ClipColor beyond the hedge above; any
  per-channel approximation of the mode.
