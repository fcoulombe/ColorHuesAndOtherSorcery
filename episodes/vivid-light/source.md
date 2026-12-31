# Source anchors — What is Vivid Light? (Ep142)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **Formula (implementation consensus):** per channel,
  Cs < 0.5 → ColorBurn(Cb, 2·Cs); Cs ≥ 0.5 → ColorDodge(Cb,
  2·(Cs − 0.5)), with the parents' W3C formulas (spec §10.1.7 /
  §10.1.8, read directly Dec 30, 2026). Vivid Light itself is NOT
  in the W3C grammar and NOT in the PDF blend-mode set; the closed
  form is the standard documented construction (Wikipedia, "Blend
  modes", Vivid Light; pegtop's blend-mode reference), and Adobe
  documents the behaviour and the contrast description below. The
  anchor level is stated honestly, as with Ep137: Adobe documents
  behaviour, the formula is implementation consensus. → beats 1–2.
- **Neutral element (derived):** Cs = 0.5 → Burn(Cb, 1) = Cb
  (equally, Dodge(Cb, 0) = Cb from the other side): 50% gray is
  neutral, and the two halves agree at the seam. ✓ → beat 1.
- **Doubling (beat 2, derived):** the lower half of the top range
  [0, 0.5] maps onto burn's full input range [0, 1] (2·Cs), the
  upper half onto dodge's (2·(Cs − 0.5)); each parent is driven
  across its whole span by half the top range. The narration's
  extremes are hedged ("almost everything") because the parents'
  own pins reserve single points (burn over a pure-white backdrop
  pixel returns white at any Cs, per the spec's Cb == 1 check).
- **Adobe description (beat 3):** "Burns or dodges the colors by
  increasing or decreasing the contrast, depending on the blend
  color. If the blend color (light source) is lighter than 50%
  gray, the result color is lightened or dodged by decreasing the
  contrast. If the blend color is darker than 50% gray, the result
  color is darkened or burned by increasing the contrast."
  (Adobe Photoshop blending-mode descriptions.) Per-channel seam
  crossing ⟹ one pixel can burn one channel and dodge another —
  derived directly from separability. ✓
- **Editor exposure:** Photoshop (contrast group: Overlay, Soft
  Light, Hard Light, Vivid Light, Linear Light, Pin Light, Hard
  Mix); GIMP, Krita and Affinity mirror the shelf. Absent from CSS
  and PDF. → beat 4.
- **32-bit (beat 4):** Adobe's current 32-bit mode list (quoted in
  Ep134's source.md) does NOT include Vivid Light — consistent
  with both parents (Color Burn, Color Dodge) being excluded too.
- **Edge behaviour at 0 and 1 (audited, for the visuals):**
  Cs = 0 → Burn(Cb, 0): 0 everywhere except Cb == 1 (spec pin);
  Cs = 1 → Dodge(Cb, 1): 1 everywhere except Cb == 0 (spec pin,
  backdrop checked first). The demo layers contain no exact 0/1
  plateaus, so the visuals show the generic behaviour; the
  narration makes no unhedged extreme claim.
- **Withheld:** the seam convention at exactly Cs = 0.5 (some
  implementations put the point on the dodge side); both sides
  return Cb there, so the choice is invisible — not taught.
