# Source anchors — What is Lighten? (Ep139)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **Formula:** B(Cb, Cs) = max(Cb, Cs), per channel. W3C
  Compositing and Blending Level 1, §10.1.6 ("lighten blend mode":
  "Selects the lighter of the backdrop and source colors… B(Cb,
  Cs) = max(Cb, Cs)"), read directly from the spec Dec 30, 2026.
  The mode is the exact mirror of §10.1.5 darken. → beats 1–2.
- **Invented color (beat 2, derived):** red (0.85, 0.15, 0.15) over
  cyan (0.15, 0.85, 0.85) → per-channel max (0.85, 0.85, 0.85), a
  light gray in neither layer — the mirror image of Ep135's worked
  example. Result ≥ both inputs per channel ⟺ lightens or holds. ✓
- **Neutral element (derived + spec text):** Cs = 0 → max(Cb, 0) =
  Cb. Black is neutral; the W3C dodge section's "painting with
  black produces no changes" is dodge's, but for lighten the same
  fact falls out of the formula directly. Adobe's description:
  "selects the base or blend color — whichever is lighter — as the
  result color." → beat 2.
- **Use (beat 3):** bright material on a black layer (stars,
  sparks, light leaks) composites without a mask because black can
  never win a maximum — the mirror of Ep135's signature case,
  standard editorial practice. Photoshop group: Lighten is the
  namesake of the lighten group. CSS: `lighten` is in the W3C
  mix-blend-mode grammar (§3.4.1, quoted in Ep134's source.md). →
  beat 3.
- **Encoding invariance (beat 4, derived):** a maximum depends only
  on the order of two numbers; every strictly increasing transfer
  curve (gamma, log, PQ) preserves order, so the same channel wins
  in linear light as in encoded values — the mirror of Ep135's
  beat-4 argument, with max for min.
- **HDR / 32-bit (beat 4):** max needs no ceiling or clamp at any
  range. Adobe's current 32-bit mode list (quoted in Ep134's
  source.md) INCLUDES Lighten. ✓
- **Withheld:** nothing material. The mode has no competing
  published formula.
