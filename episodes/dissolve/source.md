# Source anchors — What is Dissolve? (Ep134)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **Dissolve has no blend function B(Cb, Cs).** It is absent from the
  W3C Compositing and Blending Level 1 mode list — the normative
  `mix-blend-mode` grammar (normal | darken | multiply | color-burn |
  lighten | screen | color-dodge | overlay | soft-light | hard-light
  | difference | exclusion | hue | saturation | color | luminosity)
  contains no dissolve — and absent from the PDF blend-mode set for
  the same reason: it is not a per-channel formula but a random
  per-pixel SELECTION applied at compositing. → beat 1's "computes
  nothing / deals", beat 4's "not in the web's blend list, nor in
  PDF".
- **Adobe Photoshop documentation, "Blending mode descriptions"**
  (helpx.adobe.com/photoshop/using/blending-modes.html): Dissolve
  sits in the Normal group ("These modes either replace or randomly
  mix pixels without complex calculations"). Adobe's long-standing
  description: the result color is a random replacement of the
  pixels with the base color or the blend color, depending on the
  opacity at any pixel location. → beat 2's weighted coin: each pixel
  takes the source with probability equal to its opacity, the
  backdrop otherwise; no partial mix exists; at full opacity it is
  indistinguishable from Normal.
- **Expected value (derived, stated carefully):** averaged over many
  pixels the selection reproduces the normal alpha composite in
  expectation, while no individual pixel shows the average — beat 2
  teaches the mechanism, not the expectation claim, to keep the
  episode on the documented mechanics.
- **32-bit availability:** Adobe's current blending-mode
  documentation lists the modes available for 32-bit images as:
  Normal, Dissolve, Darken, Multiply, Lighten, Linear Dodge (Add),
  Difference, Hue, Saturation, Color, Luminosity. Dissolve IS on
  that list. → beat 4's "Photoshop even offers dissolve in its
  thirty-two-bit mode", and the derived reason it survives HDR: the
  result only ever contains values already present in one of the two
  layers, so nothing needs clamping or headroom.
- **Screen-door kinship (beat 3):** Ep28 (What is Screen-Door
  Transparency?) established the fixed-pattern hole model of faked
  transparency; Ep112's own script used the same lineage ("the
  screen-door trick from Episode Twenty-Eight"). Dissolve is the
  same construction with the fixed pattern replaced by a random one
  and the hole density set by opacity — a comparison, not a claim
  about shared implementation.
- **Withheld:** Photoshop's internal pseudo-random dither pattern
  (generated once at startup; a secondary-source implementation
  detail — the script makes no claim about the pattern's
  construction, only that the choice is random per pixel with
  opacity-set odds); any claim that the random choice is
  per-channel (the documented behaviour is a per-PIXEL replacement —
  all channels of the winning color are taken together — and the
  visuals will implement exactly that); GIMP/Krita availability is
  stated at the level of their shipped layer-mode lists (both ship a
  Dissolve mode), no version-specific claims.
