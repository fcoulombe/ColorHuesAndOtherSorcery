# Source anchors — What is Lighter Color? (Ep141)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **Adobe Photoshop documentation, "Blending mode descriptions"**
  (the definition this episode teaches): "Lighter Color —
  Compares the total of all channel values for the blend and base
  color and displays the higher value color. Lighter Color does
  not produce a third color, which can result from the Lighten
  blend, because it chooses the highest channel values from both
  the base and blend color to create the result color." As with
  Ep138, the operative semantics — comparison by the UNWEIGHTED
  total R + G + B, winner kept ENTIRE — is what the narration
  teaches and what the visuals will compute; Adobe's final clause
  is its own compressed wording for that whole-color choice. The
  mode is the exact mirror of Darker Color (Ep138). → beats 1–3.
- **Worked example (beat 2, derived):** warm gray (0.45, 0.40,
  0.35), total 1.20, vs deep blue (0.05, 0.05, 0.90), total 1.00:
  the gray wins — while its blue channel (0.35) is darker than the
  blue it replaced (0.90). "Brighter by total, darker in part" is
  exact. The visuals will use this pair (Ep138's pair, reversed).
- **Neutral element (derived):** black's total is 0, the minimum,
  so a black top layer never has the higher total and the backdrop
  is kept (a tie at total 0 returns black either way); white's
  total is 3, the maximum, so white always wins. Neutral = black,
  as with Lighten — beat 3 states exactly this.
- **Non-separable:** the comparison is over the whole color, not
  per channel. Like Darker Color, it is NOT one of the W3C
  non-separable modes and does not use the Lum() helper:
  Adobe's definition is the unweighted total. → beats 1–2.
- **Editor exposure:** Photoshop (Lighten group, directly under
  Lighten). Absent from the W3C mix-blend-mode grammar (quoted in
  Ep134's source.md) — beat 3's "the web's blend list does not
  carry it at all". NOT to be confused with CSS `plus-lighter`,
  which is a composite operation (Linear Dodge / Add), a different
  thing entirely; the episode does not mention it.
- **Working-space dependence (beat 4, derived):** the mirror of
  Ep138's checked example: A = (0.30, 0.30, 0.30), linear total
  0.90; B = (0.95, 0.02, 0.02), linear total 0.99 — in linear data
  B has the higher total and wins. Encoded (√): A totals 1.643,
  B totals 1.257 — now A wins. Same two colors, opposite verdicts.
  The demo will compute both verdicts honestly.
- **HDR note (beat 4):** the comparison needs no headroom and the
  result is always an existing color, so range alone does not
  break the mode — stated at that level.
- **CONFLICT FOUND AND WITHHELD:** Photoshop's 32-bit availability
  for Lighter Color is documented inconsistently — the same
  conflict recorded in Ep138's source.md (Adobe's current page
  omits both whole-color modes from its 32-bit list; an older
  Adobe help text lists both as 32-bit-capable). The episode
  makes NO 32-bit availability claim for this mode, mirroring
  Ep138's handling exactly.
- **Withheld:** implementations that compare by weighted luminance
  instead of the plain total exist in some compositing tools; the
  episode teaches Adobe's documented definition ("in Photoshop's
  own definition" is said aloud in beat 2 for exactly this reason).
