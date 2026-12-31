# Source anchors — What is Hue? (Ep150)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **W3C Compositing and Blending Level 1, §10.2 (non-separable
  blend modes) — the helpers, quoted at spec level.** The spec
  defines, for a color C with channels (R, G, B):
  - Lum(C) = 0.3 × R + 0.59 × G + 0.11 × B
  - Sat(C) = max(R, G, B) − min(R, G, B)
  - ClipColor(C): let L = Lum(C), n = min(R, G, B), x = max(R, G, B);
    if n < 0, C = L + (C − L) × L / (L − n); if x > 1,
    C = L + (C − L) × (1 − L) / (x − L); return C. (Both pins
    rescale around L, so ClipColor preserves Lum(C) by
    construction.)
  - SetLum(C, l) = ClipColor(C + (l − Lum(C))) — the same constant
    added to every channel, then clipped.
  - SetSat(C, s): let the channels be sorted into minimum, middle
    and maximum roles; if max > min, set mid = (mid − min) × s /
    (max − min) and max = s; else set mid = max = 0; and set
    min = 0. → the helper teaching in beat 2 ("a weighted sum",
    "the spread", "rebuilds… keeping their proportions", "shifts…
    a clipping step pulls any channel that escaped the range back
    inside").
- **The mode itself (W3C §10.2):** Hue is defined as
  B(Cb, Cs) = SetLum(SetSat(Cs, Sat(Cb)), Lum(Cb)). In words: the
  result takes its hue AND its saturation from the source (top)
  color and its luminosity from the backdrop — beat 1's summary
  and beat 2's closing assembly, in the spec's own order of
  operations (SetSat first, SetLum second).
- **The Lum weights (beat 2, beat 4):** 0.3 / 0.59 / 0.11 are the
  Rec. 601 luma weights. The spec defines them on the working
  space's channel values as given; the weights themselves do not
  change between an encoded editor space and a linear pipeline,
  but the sums they produce do — beat 4 states exactly that, at
  derivation level, and nothing stronger.
- **Neutral element (beat 3, derived from the formula):** there
  is no single neutral COLOR for Hue — no one top color leaves
  every backdrop unchanged, because the result always takes the
  top's hue and saturation. The honest template answer taught is
  the operational one, at the level of the two audited special
  cases below: a gray top (Sat(Cs) = 0) desaturates everything to
  a plain gray at the backdrop's own luminosity, and a gray
  backdrop (Sat(Cb) = 0) makes the mode the identity.
- **Gray-top case (beat 3, derived):** if Cs is gray, SetSat(Cs,
  Sat(Cb)) keeps it gray only when Sat(Cb) is imposed on a color
  with no channel spread of its own — SetSat of an achromatic
  color returns black-point gray (all channels 0 after the
  min := 0 rule, mid/max forced by the max > min test failing),
  and SetLum then raises it to Lum(Cb): the result is the plain
  gray at the backdrop's luminosity. The narration's "lays the
  backdrop's luminosity down as plain gray" is this computation.
- **Gray-backdrop case (beat 3, derived):** if Sat(Cb) = 0,
  SetSat(Cs, 0) collapses the top color to gray (max := 0,
  mid := 0, min := 0 — the achromatic point), and SetLum places
  it at Lum(Cb), which for a gray backdrop is the backdrop color
  itself. Hue over a gray backdrop is the identity — "hue does
  nothing at all… the backdrop shows through unchanged".
- **Darkens / lightens (beat 3):** neither, in the simple sense —
  Lum(result) = Lum(Cb) by construction (SetLum is the last
  operation and ClipColor preserves luminosity), so the mode
  transplants hue and saturation while the luminosity map is
  held. Stated at exactly that level.
- **Non-separable (beats 1, 4):** Lum and Sat are properties of
  the whole color; no per-channel formula exists. Hue is the
  atlas's first W3C non-separable mode — Darker Color (Ep138)
  was whole-color by Adobe's unweighted total, a different
  mechanism, and the two are not conflated in the narration.
- **Editor exposure (beat 4):** Photoshop (component group, with
  Saturation / Color / Luminosity); the W3C mix-blend-mode
  grammar includes `hue`; the PDF blend-mode set includes Hue.
- **32-bit availability (beat 4):** Adobe's current
  blending-mode documentation lists the modes available for
  32-bit images as: Normal, Dissolve, Darken, Multiply, Lighten,
  Linear Dodge (Add), Difference, Hue, Saturation, Color,
  Luminosity. Hue IS on that list — stated.
- **HDR note (beat 4, derived):** the helpers assume the 0–1
  world only through ClipColor's pins (n < 0, x > 1). In HDR
  data, channels above 1 are routine, so the x > 1 pin engages
  constantly inside SetLum; it rescales around the target
  luminosity rather than hard-clamping channels. Stated at that
  level only.
- **Withheld:** (1) any claim that the result's hue equals the
  top color's hue in a cylindrical (HSL/HSV) sense — the spec's
  construction is channel-role surgery, not an angle transplant,
  and ClipColor can bend hues when it engages; (2) any claim
  that Photoshop's internal implementation is bit-identical to
  the W3C pseudocode — Adobe documents the mode's behaviour and
  grouping, the spec supplies the formula taught; (3) the
  degenerate SetSat corner (a top color that is itself
  achromatic under a chromatic backdrop) beyond the two audited
  special cases above — the demo plates keep narration and
  pixels in agreement by computing the spec helpers directly.
