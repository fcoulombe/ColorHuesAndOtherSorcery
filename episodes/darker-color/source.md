# Source anchors — What is Darker Color? (Ep138)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **Adobe Photoshop documentation, "Blending mode descriptions"**
  (the definition this episode teaches, quoted): "Darker Color —
  Compares the total of all channel values for the blend and base
  color and displays the lower value color. Darker Color does not
  produce a third color, which can result from the Darken blend,
  because it chooses the lowest channel values from both the base
  and the blend color to create the result color." The operative
  semantics, consistent across Adobe's manuals and every
  implementation: the comparison key is the TOTAL (the plain sum
  R + G + B) of each whole color, and the winning color is kept
  ENTIRE — all three channels — so the result is always exactly the
  base color or exactly the blend color ("does not produce a third
  color" is Adobe's own contrast with Ep135's per-channel minimum).
  Adobe's final clause ("chooses the lowest channel values from
  both…") is Adobe's own compressed wording for that whole-color
  choice; the narration follows the operative semantics and the
  computed visuals will implement whole-color selection by total,
  so narration and pixels agree. → beats 1–3.
- **Worked example (beat 2, derived):** deep blue (0.05, 0.05,
  0.90), total 1.00, vs warm gray (0.45, 0.40, 0.35), total 1.20:
  the blue wins — while its blue channel (0.90) is brighter than
  the gray's (0.35). "Darker by total, brighter in part" is exact.
  The visuals will use this pair.
- **Neutral element (derived from Adobe's definition):** white's
  total is 3, the maximum, so a white top layer never has the
  lower total and the backdrop is kept (a tie at total 3 returns
  white either way); black's total is 0, the minimum, so black
  always wins. Neutral = white, as with Darken — beat 3 states
  exactly this.
- **Non-separable:** the comparison is over the whole color, not
  per channel — Darker Color is the atlas's first component
  (non-separable) mode. It is NOT one of the W3C non-separable
  modes (hue / saturation / color / luminosity, §10.2) and does
  not use their Lum() helper (0.3 / 0.59 / 0.11 weights): Adobe's
  definition is the UNWEIGHTED total. The two must not be
  conflated; the narration says "a total: the three channel
  values, added together" and nothing about luminance. The
  Lum-weighted comparison belongs to Ep150–153's audit.
- **Editor exposure:** Photoshop (Darken group, directly under
  Darken). Absent from the W3C mix-blend-mode grammar (quoted in
  Ep134's source.md) — beat 3's "the web's blend list does not
  carry it at all".
- **Working-space dependence (beat 4, derived, with a checkable
  example):** unlike a per-channel minimum, a sum does not commute
  with a nonlinear encoding. Example with a square-root encoding
  standing in for a gamma curve: A = (0.30, 0.30, 0.30), linear
  total 0.90; B = (0.95, 0.02, 0.02), linear total 0.99. In linear
  data A has the lower total and wins. Encoded (√): A → (0.548,
  0.548, 0.548), total 1.643; B → (0.975, 0.141, 0.141), total
  1.257 — now B has the lower total and wins. Same two colors,
  opposite verdicts, decided only by the space the sum is taken
  in. The narration states the general fact ("their sums can
  trade places"); the demo will compute both verdicts honestly.
- **HDR note (beat 4):** the comparison needs no headroom and the
  result is always an existing color, so range alone does not
  break the mode — stated at that level.
- **CONFLICT FOUND AND WITHHELD:** Photoshop's 32-bit availability
  for Darker Color is documented inconsistently — Adobe's CURRENT
  blending-mode page (checked Dec 30, 2026) lists the 32-bit modes
  as Normal, Dissolve, Darken, Multiply, Lighten, Linear Dodge
  (Add), Difference, Hue, Saturation, Color, Luminosity (no
  Darker Color), while an older Adobe help text (Photoshop
  10.0-era) lists Darker Color and Lighter Color as available for
  32-bit images. Because the sources conflict, the episode makes
  NO 32-bit availability claim for this mode; beat 4 teaches the
  working-space dependence instead. Flagged in the wave prep sheet
  as an audit note, not an owner ruling item (the episode does not
  need the claim).
- **Withheld:** implementations that compare by weighted luminance
  instead of the plain total exist in some compositing tools; the
  episode teaches Adobe's documented definition and does not claim
  universality ("in Photoshop's own definition" is said aloud in
  beat 2 for exactly this reason).
