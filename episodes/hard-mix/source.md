# Source anchors — What is Hard Mix? (Ep145)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026; anchors banked in
doc-review/blend-modes-prep-2026-12-30.md, "Waves 3–5"):

- **Formula, threshold form (implementation consensus):** per
  channel, result is 0 if VividLight(Cb, Cs) < 0.5, else 1, with
  Vivid Light as established in Ep142. Photoshop native; NOT in
  the W3C Compositing and Blending Level 1 mode list and NOT in
  the PDF blend-mode set. → beat 1.
- **Formula, sum form (Adobe-documented):** Adobe's Photoshop
  blending-mode descriptions define Hard Mix by adding the
  channel values of the blend color to those of the base color:
  a resulting sum of 255 or greater returns 255, a sum below 255
  returns 0 (the description is written in 0–255 terms; in unit
  terms: white exactly when Cb + Cs ≥ 1). Adobe also files the
  mode in the contrast group. The narration teaches the
  threshold form first (it is the mode's construction) and the
  sum form as its equivalent test (beat 2). ✓
- **Equivalence (derived + numerically verified Dec 30, 2026):**
  below the seam, Burn(Cb, 2Cs) < 0.5 ⟺ Cb + Cs < 1; above it,
  Dodge(Cb, 2(Cs − 0.5)) < 0.5 ⟺ Cb + Cs < 1 — the algebra is
  Ep142's weld read backwards. `verify_equivalence()` in
  make_clips.py was run standalone (import only; rendering is
  under `__main__`): over a dense float64 random grid of
  2,250,000 (Cb, Cs) pairs the two forms disagreed 0 times. On
  the exact boundary line Cb + Cs == 1, float64 division lands
  ±1 ulp either side of 0.5 (335 of 2,001 probes a hair below),
  so the line was re-checked in exact rational arithmetic
  (Fraction, same weld, W3C pins): Vivid Light is EXACTLY 0.5
  at 1,999 of 2,001 boundary probes — hence not < 0.5, hence
  white — and beat 2's "at exactly one, it tips to white" is
  the exact-arithmetic result. The two non-half probes are the
  line's endpoints: (Cb, Cs) = (1, 0) gives Vivid Light 1
  (both forms white — agreement), and the single corner
  (0, 1) in the withheld note below. ✓ → beat 2.
- **Posterization (derived):** each channel returns only 0 or 1,
  so a pixel has at most 2³ = 8 possible colors — black, white,
  the three primaries and the three secondaries named in
  beat 3. ✓
- **No neutral element (derived — the episode teaches the
  derivation):** a neutral top color would have to return Cb
  for every Cb. The only candidate is Cs = 0.5, where Vivid
  Light returns Cb unchanged (Ep142) — but Hard Mix then
  thresholds that value, returning 0 or 1, never Cb itself
  unless Cb already was 0 or 1. Every other Cs fares worse.
  So, like Dissolve (Ep134), the template's honest answer is
  "there isn't one". ✓ → beat 4.
- **Separable (derived):** the threshold and the sum test both
  run per channel with no cross-channel term. ✓ → beat 2.
- **Darkens and lightens (derived):** the sum test can only
  push a channel to 0 (a darkening, unless it already was 0)
  or to 1 (a lightening, unless it already was 1) — both
  directions, at maximum strength, with the discontinuity at
  the line stated plainly in beat 3. ✓
- **HDR / 32-bit (beat 4, derived):** the threshold is one unit
  of the old [0, 1] range: a backdrop channel already ≥ 1 sums
  past the line against any non-negative top color, so HDR
  pictures collapse toward white. Adobe's current 32-bit mode
  list (quoted in Ep134's source.md: Normal, Dissolve, Darken,
  Multiply, Lighten, Linear Dodge (Add), Difference, Hue,
  Saturation, Color, Luminosity) does NOT include Hard Mix;
  beat 4 states the absence. ✓
- **Withheld:** the single corner (Cb, Cs) = (0, 1), where the
  two forms genuinely part company: the W3C Color Dodge pin
  checks the black backdrop FIRST, so Vivid Light returns 0
  there and the threshold form gives black, while the sum form
  (and Adobe's documented 255 rule) gives white. One point of
  the unit square, invisible in any real picture and inaudible
  in the narration, which claims the equivalence for the
  threshold test as taught; recorded here so the demo code's
  `verify_equivalence()` corner report is never mistaken for a
  contradiction. Also withheld: Photoshop's internal 8-bit
  rounding at the boundary (claims are stated in continuous
  values, as throughout the atlas), and editor availability
  beyond the "mirrors Photoshop's shelf" level.
