# Source anchors — What is Overlay? (Ep156)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **Formula (W3C Compositing and Blending Level 1, §10.1.4,
  verbatim-level):** per channel, keyed to the BACKDROP:
  Cb ≤ 0.5 → B(Cb, Cs) = 2·Cb·Cs; Cb > 0.5 →
  B(Cb, Cs) = 1 − 2(1 − Cb)(1 − Cs). The parents are Multiply
  (§10.1.2, B = Cb·Cs, Ep154) and Screen (§10.1.3,
  B = 1 − (1 − Cb)(1 − Cs), Ep155), each doubled — beat 1 states
  the weld in exactly those terms, and beat 1 opens from Screen
  because Screen is one of the two parents. The spec's boundary
  (Cb ≤ 0.5 takes the lower half) is the one make_clips.py
  implements. ✓
- **Neutral element (derived, exact):** Cs = 0.5 → lower half
  2·Cb·0.5 = Cb; upper half 1 − 2(1 − Cb)(0.5) = Cb. Both halves
  return the backdrop at 50% gray top. ✓ → beat 1.
- **Seam agreement (derived, exact):** at Cb = 0.5 the lower half
  gives 2·0.5·Cs = Cs and the upper half gives
  1 − 2(0.5)(1 − Cs) = Cs — the doubled parents meet at the seam,
  which is what the doubling is for; undoubled Multiply would
  return Cs/2 there and undoubled Screen 0.5 + Cs/2. ✓ → beat 2.
- **Direction identity (derived, exact; governs beat 3's
  wording):** result − Cb = Cb(2Cs − 1) below the seam and
  (1 − Cb)(2Cs − 1) above it, so relative to the backdrop the
  top color's side of middle gray sets the sign in BOTH halves,
  while the backdrop's side sets which formula — and which
  strength — applies. Beat 3's "dark backdrop regions are
  multiplied toward black, bright regions screened toward white"
  is the banked behaviour-level character (prep sheet, Waves 3–5
  anchors): the multiply/screen assignment by backdrop region is
  the formula itself; the contrast-around-the-backdrop's-own-
  middle claim follows because a neutral top anchors Cb = 0.5
  exactly and the two halves pull away from it in opposite
  directions for any non-neutral top. No stronger per-pixel
  direction claim is made. ✓
- **Per-channel seam split (derived):** the test is per channel,
  so one channel of a color can sit below the seam while another
  sits above it — hues shift as well as tones. ✓ → beat 3.
- **Character / editor use (behaviour level):** Overlay is the
  contrast-group mode editors reach for for a one-pass contrast
  move (deepen shadows, lift highlights, middle anchored); the
  self-overlay demo in the visuals (Overlay(B, B)) is that use
  computed literally. Stated at behaviour level, no vendor
  wording quoted. → beat 3.
- **Separable:** the §10.1 formulas are the spec's separable
  (per-channel) set; Overlay uses no whole-color helper, unlike
  the non-separable §10.2 family (Hue, Saturation, Color,
  Luminosity, Ep150–153) finished just before the survey modes
  (Multiply/Screen). ✓ → beat 4.
- **Editor exposure:** in the W3C mode grammar and the PDF blend
  list (the §10.1.4 formula is the PDF lineage); Photoshop's
  contrast group; GIMP, Krita and Affinity mirror the shelf.
  → beat 4.
- **32-bit (absence, stated as absence):** Adobe's current
  32-bit mode list (quoted in Ep134's source.md) is: Normal,
  Dissolve, Darken, Multiply, Lighten, Linear Dodge (Add),
  Difference, Hue, Saturation, Color, Luminosity. Overlay is NOT
  on it. Beat 4 paraphrases the list by its landmarks and states
  the absence; it does not quote the list as exhaustive wording.
  ✓ → beat 4.
- **HDR (derivation, marked as derivation):** the seam is the
  constant 0.5 — an address in the old [0, 1] range. On an HDR
  backdrop, channels routinely exceed 1 and almost all sit above
  0.5, so the Screen-doubled half fires nearly everywhere and the
  mode degenerates toward it; the Multiply half effectively
  stops participating. No spec text claims this; it is the
  formula read at HDR values, the same constant argument the
  atlas applied at Ep137/Ep143. ✓ → beat 4.
- **Withheld:** any formula claim for Soft Light (Ep157 — its
  published formulas compete and the episode is held for an
  owner ruling; this episode's beat 4 names it only as the
  handoff); Photoshop's unpublished internal implementation
  details beyond the spec formula; any claim that Overlay's
  seam behaviour is defined outside [0, 1] (the spec formula is
  stated on the unit interval; the HDR passage is derivation,
  not spec).
