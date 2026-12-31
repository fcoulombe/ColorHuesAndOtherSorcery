# Source anchors — What is Saturation? (Ep151)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **W3C Compositing and Blending Level 1, §10.2 (non-separable
  blend modes) — the helpers, quoted at spec level** (the same
  helper set audited for Ep150; repeated here so this episode's
  audit stands alone). For a color C with channels (R, G, B):
  - Lum(C) = 0.3 × R + 0.59 × G + 0.11 × B
  - Sat(C) = max(R, G, B) − min(R, G, B)
  - ClipColor(C): let L = Lum(C), n = min(R, G, B), x = max(R, G, B);
    if n < 0, C = L + (C − L) × L / (L − n); if x > 1,
    C = L + (C − L) × (1 − L) / (x − L); return C. (Both pins
    rescale around L, so ClipColor preserves Lum(C) by
    construction.)
  - SetLum(C, l) = ClipColor(C + (l − Lum(C))).
  - SetSat(C, s): sort the channels into minimum, middle and
    maximum roles; if max > min, set mid = (mid − min) × s /
    (max − min) and max = s; else set mid = max = 0; and set
    min = 0. → beat 2's helper recap.
- **The mode itself (W3C §10.2):** Saturation is defined as
  B(Cb, Cs) = SetLum(SetSat(Cb, Sat(Cs)), Lum(Cb)). In words: the
  BACKDROP color is the one rebuilt — its saturation is re-set
  to the top color's saturation, and its luminosity is then
  restored to its own. The backdrop keeps its hue and luminosity;
  only its saturation is reassigned — beats 1–2.
- **Neutral element (beat 3, derived):** there is no single
  neutral color. The mode is the identity exactly when
  Sat(Cs) = Sat(Cb) pixel for pixel: SetSat(Cb, Sat(Cb)) returns
  Cb shifted so its minimum channel is 0 (SetSat always zeroes
  the minimum), and SetLum then restores exactly Lum(Cb), which
  returns Cb itself for in-range colors. The clean special case taught:
  a top layer carrying the picture's own saturation map changes
  nothing. Stated at that level — no single paint is neutral.
- **Gray-top demo (beat 3, derived):** Sat(Cs) = 0 gives
  SetSat(Cb, 0): every channel role collapses (max := 0,
  mid := 0, min := 0) — the achromatic point — and SetLum raises
  it to Lum(Cb): the backdrop rendered as plain grayscale at its
  own luminosity. Exact.
- **Fully-saturated-top demo (beat 3, derived, with the spec's
  own caveat):** Sat(Cs) = 1 gives SetSat(Cb, 1): the backdrop's
  spread is stretched to the full range while its channel
  proportions are kept, and SetLum restores Lum(Cb). When the
  stretch pushes a channel outside 0–1, ClipColor (inside
  SetLum) rescales around the luminosity and can bend the hue
  slightly — the narration's "small hue shifts at the edges" is
  this documented behaviour of the construction, stated as a
  caveat, not a defect claim about any editor.
- **Darkens / lightens (beats 1, 3):** neither — Lum(result) =
  Lum(Cb) by construction; the mode moves one component
  (saturation) and defends the other two. Stated at that level.
- **Non-separable (beat 1, by construction):** Sat is a property
  of the whole color (a max-min spread); the mode cannot be
  computed channel by channel. The helpers are the same W3C
  §10.2 set as Ep150's, run on the opposite layer — the
  narration's "opposite direction" is the formula's own
  symmetry (Hue rebuilds Cs; Saturation rebuilds Cb).
- **Working-space note (beat 4, derived):** Sat is a plain
  channel spread taken on the values as given; a nonlinear
  encoding stretches channels unequally, so the same layer's
  measured spread differs between a gamma-encoded editor and a
  linear pipeline. Stated as a measurement dependence, at
  derivation level.
- **Editor exposure (beat 4):** Photoshop (component group,
  beside Hue); the W3C mix-blend-mode grammar includes
  `saturation`; the PDF blend-mode set includes Saturation.
- **32-bit availability (beat 4):** Adobe's current
  blending-mode documentation lists the modes available for
  32-bit images as: Normal, Dissolve, Darken, Multiply, Lighten,
  Linear Dodge (Add), Difference, Hue, Saturation, Color,
  Luminosity. Saturation IS on that list — stated.
- **HDR note (beat 4, derived):** in HDR data Sat(C) can exceed
  1 outright (a spread of values above 1), and SetLum's
  ClipColor pins (n < 0, x > 1) engage constantly; the pins
  rescale around the preserved luminosity rather than clamping
  channels. Stated at that level only.
- **Withheld:** (1) any claim that the result's saturation
  equals Sat(Cs) exactly after the full composition — SetSat
  sets it exactly, but the following SetLum shift and ClipColor
  rescale can reduce the achieved spread when clipping engages;
  the narration claims the re-set and the luminosity defence,
  not an unconditional final-spread equality; (2) any
  identification of the spec's Sat with HSL/HSV "saturation" —
  different quantities that share a name; (3) any claim that
  Photoshop's internal implementation is bit-identical to the
  W3C pseudocode — Adobe documents behaviour and grouping; the
  spec supplies the formula taught.
