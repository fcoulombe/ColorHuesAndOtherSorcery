# Source anchors — What is Difference? (Ep146)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **W3C Compositing and Blending Level 1, §10.1.11 (difference
  blend mode)** — the governing definition: B(Cb, Cs) = |Cb − Cs|,
  the absolute value of the per-channel difference. Difference is a
  SEPARABLE mode (§10.1): the function is applied to each color
  component independently. → beats 1 and 4 entire: subtraction,
  sign discarded, three independent distances.
- **Neutral element (derived from the formula):** Cs = 0 gives
  |Cb − 0| = Cb for every channel, so black is the identity —
  beat 2's "the distance from any number to zero is the number
  itself".
- **White inversion (derived):** Cs = 1 gives |Cb − 1| = 1 − Cb
  for Cb in [0, 1] — a full inversion of the backdrop. → beat 2.
- **Identical layers (derived):** Cs = Cb gives |Cb − Cb| = 0 in
  every channel — pure black. → beat 2's close and beat 3's
  forensic use.
- **Both directions (derived):** the absolute value is symmetric,
  |a − b| = |b − a|, so swapping the layers changes nothing,
  and the result is a distance, not a mix: Cb = 0.9 under Cs = 0.1
  returns 0.8 (darker than the backdrop), while Cb = 0.1 under
  Cs = 0.9 returns the same 0.8 (lighter than the backdrop).
  Difference can therefore darken AND lighten. → beat 3.
- **Third-color assembly (derived, fixed for the demo):** warm red
  Cb = (0.85, 0.15, 0.15) differenced with its cyan mirror
  Cs = (0.15, 0.85, 0.85) gives (0.70, 0.70, 0.70) — a light gray
  present in neither layer. The visuals use exactly this pair, so
  narration and pixels agree. → beat 4's "colors that neither
  layer ever owned".
- **Alignment / forensic use (implementation consensus, taught at
  behaviour level):** differencing two supposedly identical images
  leaves changed regions non-black against a black field, and a
  one-pixel misregistration produces colored fringes at edges —
  a direct visual consequence of the identical-layers derivation,
  and the mode's standard working use in image comparison. No
  claim is made about any vendor's comparison tooling beyond that
  behaviour. → beat 3.
- **Editor / web availability:** Photoshop exposes Difference in
  its layer blend list; `difference` is in the W3C mix-blend-mode
  grammar quoted in Ep134's source.md, so CSS has it in every
  browser. → beat 4.
- **32-bit availability:** Difference IS on Adobe's current 32-bit
  mode list (Normal, Dissolve, Darken, Multiply, Lighten, Linear
  Dodge (Add), Difference, Hue, Saturation, Color, Luminosity —
  the list quoted in Ep134's source.md). → beat 4.
- **HDR behaviour (derived):** the formula is plain subtraction
  plus an absolute value, so it is native to linear data and
  nothing in the mathematics clamps: two HDR values far apart
  return a distance that can itself exceed 1 (e.g. |0.2 − 4.0| =
  3.8). Stated at derivation level only. → beat 4.
- **Withheld:** the blend-then-composite alpha pipeline detail
  (the W3C composite formula that wraps every blend mode — series
  machinery, not this mode's story); any claim about Difference in
  Lab or other non-RGB working spaces; Photoshop's legacy
  per-version rounding of the absolute value in 8-bit data.
