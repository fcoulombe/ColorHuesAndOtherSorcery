# Source anchors — What is Hard Light? (Ep158)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026). It opens by recalling Overlay
(Ep156) directly and closes the atlas; the atlas entry between
them is neither taught, named nor depended on here.

- **Formula (W3C Compositing and Blending Level 1, §10.1.9,
  verbatim-level):** per channel, keyed to the SOURCE:
  Cs ≤ 0.5 → B(Cb, Cs) = 2·Cb·Cs; Cs > 0.5 →
  B(Cb, Cs) = 1 − 2(1 − Cb)(1 − Cs). Same two doubled parents as
  Overlay (Multiply §10.1.2, Screen §10.1.3); only the keying
  layer differs. The spec's boundary (Cs ≤ 0.5 takes the lower
  half) is the one make_clips.py implements. ✓ → beat 1, which
  opens with the banked recall line: Overlay asked the backdrop
  which half of the weld to use; Hard Light asks the top layer.
- **Swap identity (derived, exact — the episode's spine):**
  HardLight(Cb, Cs) == Overlay(Cs, Cb). Case split on Cs:
  Cs ≤ 0.5 → Hard Light gives 2·Cb·Cs; Overlay with backdrop
  Cs (≤ 0.5, its lower half) gives 2·Cs·Cb — identical.
  Cs > 0.5 → Hard Light gives 1 − 2(1 − Cb)(1 − Cs); Overlay
  with backdrop Cs (> 0.5, its upper half) gives
  1 − 2(1 − Cs)(1 − Cb) — identical. The seam case Cs = 0.5
  lands in both formulas' lower halves consistently. Verified
  numerically in make_clips.py (check_swap_identity(): fixed-seed
  random 512×512×3 grid plus the {0, 0.25, 0.5, 0.75, 1}² seam
  corners in both seats; max abs error 0.0 — reported with the
  episode's production record). ✓ → beat 2.
- **Neutral element (derived, exact):** Cs = 0.5 → lower half
  2·Cb·0.5 = Cb; upper half 1 − 2(1 − Cb)(0.5) = Cb. Also
  consistent through the swap: Overlay keyed to a 0.5 backdrop
  returns its top color (Ep156 beat 2), so the swapped identity
  returns Cb here too. ✓ → beats 1–2.
- **Character (Adobe, behaviour level):** Adobe's Photoshop
  blending-mode description frames Hard Light as a harsh
  spotlight shone through the blend layer — beat 3 attributes
  the framing to Adobe and states it at behaviour level ("Adobe
  frames it as…"), not as a formula claim. The doubled-strength
  claim is derived: below the seam the result is 2·Cb·Cs ≤ Cb
  (multiply with the source doubled), above it the
  Screen-doubled form ≥ Cb, with equality only at Cs = 0.5 or
  the endpoints. ✓ → beat 3.
- **Editor uses (behaviour level):** a neutral-gray Hard Light
  layer carrying texture/grain stamps the pattern into the layer
  below (dark and bright deviations both fire, gray is neutral —
  derived from the neutral element); the high-pass-on-gray
  sharpening trick is the same construction with the picture's
  own detail as the top layer. Both are long-standing editor
  practice, stated at behaviour level; the visuals compute both
  literally. → beat 3.
- **Separable:** §10.1 per-channel formula, no whole-color
  helper — like Overlay, and unlike the non-separable §10.2
  family (Ep150–153) visited just before the survey set.
  ✓ → beat 4.
- **Editor exposure:** in the W3C mode grammar and the PDF blend
  list; Photoshop's contrast group; GIMP, Krita and Affinity
  mirror the shelf. → beat 4.
- **32-bit (absence, stated as absence):** Adobe's current
  32-bit mode list (quoted in Ep134's source.md) is: Normal,
  Dissolve, Darken, Multiply, Lighten, Linear Dodge (Add),
  Difference, Hue, Saturation, Color, Luminosity. Hard Light is
  NOT on it. Beat 4 names the list in full before stating the
  absence. ✓ → beat 4.
- **HDR (derivation, marked as derivation):** Overlay's seam
  argument retold from the source seat: the seam constant 0.5 is
  an old-range address, so HDR top layers — values routinely
  above 1 — sit almost entirely in the Screen-doubled half and
  the mode degenerates toward it. Derivation from the formula,
  not spec text. ✓ → beat 4.
- **Atlas close (count check):** "twenty-five modes" is the
  MODES25 shelf (Dissolve through Hard Light) enumerated in
  make_clips.py and in the atlas order Ep134–158; Hard Light is
  the last entry, so beat 4's closing thought and the handoff
  out of the section ("Working Color Space.", Ep159, the Color
  in Software appendix opener) are structural facts from
  build-tools/sections.json. ✓ → beat 4.
- **Withheld:** the neighbouring atlas entry's subject entirely
  (its episode is held for an owner ruling on competing
  published formulas) — nothing here teaches or depends on it;
  Photoshop's unpublished internal implementation details
  beyond the spec formula.
