# What is Adobe RGB? — claims anchors (source.md)

Audited Dec 30, 2026, before recording, against the primary source:
Adobe Systems, "Adobe RGB (1998) Color Image Encoding" specification
(Adobe RGB (1998) standard, defining the Adobe RGB (1998) color image
encoding; also standardized as IEC 61966-2-5). Every narration claim
below traces to the verified fact spine supplied with the commission
and to that specification.

- **Origin / purpose.** Developed by Adobe Systems in 1998 as a
  working space for photography and print, designed to encompass most
  of the colors CMYK printing presses can produce, using RGB primaries
  a monitor can show. Narration beat 1: "a working space for
  photography and print, drawn to hold most of the colors a CMYK press
  can produce, in primaries a monitor can still show." ✓ (spec §1/§4;
  the press-gamut motivation is the spec's stated design goal — kept
  hedged to "most of the colors".)
- **Primaries.** R (0.64, 0.33), G (0.21, 0.71), B (0.15, 0.06) in CIE
  1931 xy. Red and blue are identical to sRGB's primaries (IEC
  61966-2-1); sRGB green is (0.30, 0.60), Adobe RGB green (0.21, 0.71)
  sits much closer to the spectral locus. The extra gamut therefore
  lives in cyans and greens, at every lightness level. Narration
  beat 2 states all six coordinates and the move. ✓ (spec Table 1.)
- **White point.** D65, xy (0.3127, 0.3290) — the same white as sRGB.
  Narration: "The white point stays D65." ✓ (spec Table 1.)
- **Transfer function.** A simple power law with exponent exactly
  563/256 = 2.19921875 (≈ 2.2; narration gives 563/256 and 2.1992,
  "in practice 2.2"). Unlike sRGB's piecewise curve there is NO linear
  toe segment. Narration beat 2. ✓ (spec §4.3.)
- **Diagram coverage.** Adobe RGB's triangle covers about 52.1% of
  the CIE 1931 xy chromaticity diagram's visible area, against
  sRGB's about 35.9% — the standard diagram-area computation.
  Narration says "about … percent of the visible area" of the
  chromaticity diagram, never "% of visible colors". ✓
- **Reference display.** White luminance 160 cd/m² in the original
  spec — double sRGB's 80 cd/m² reference white luminance. Narration
  beat 3. ✓ (spec §4.2 viewing/display reference.)
- **The 8-bit bargain.** The gamut is deliberately moderate: wide
  enough for print, small enough that 8-bit-per-channel encoding does
  not band the way a much larger gamut (e.g. ProPhoto RGB at 8 bits)
  would. Narration beat 3 states the mechanism (steps spread thin →
  visible bands) without inventing a numeric banding threshold. ✓
- **Profile dependence / the web mistake.** An Adobe RGB file displays
  correctly only if every application in the chain honors its ICC
  profile; untagged or ignored, the same code values are read as sRGB
  and the image renders flat and desaturated. The classic failure —
  editing in Adobe RGB and posting online without converting to sRGB
  — is narration beat 4. ✓ (This is the spec's encoding definition
  plus standard ICC color-management practice.)
- **Image state.** Adobe RGB (1998) is an output-referred working /
  encoding space (ISO 22028-1 image state terminology), not
  scene-referred. Narration beat 3: "an output-referred encoding —
  colors already rendered for a display or a press, not raw
  measurements of a scene." The ISO number itself is carried on
  screen (beat-3 chip), not spoken. ✓
- **Cross-references.** Previous Ep128 CAM16 (not spoken; description
  chain only). Next Ep130 ProPhoto RGB — spoken handoff beat 4:
  "Next, the maximalist: ProPhoto RGB…" ✓ No episode above 133 is
  referenced by number anywhere in narration.
- **Withheld:** no "% of visible colors" conversion of the diagram
  figures; no claim that all CMYK press colors fit (the spec's goal
  is "most"); no numeric claim about how much saturation the profile
  trap removes (shown computed in the beat-4 visual instead); the
  160 cd/m² figure is attributed to "the original spec" framing via
  "its reference display" — it is the spec's reference value, not a
  claim about any real monitor.
- **Visual data.** The chromaticity diagram in make_clips.py is drawn
  from tabulated CIE 1931 spectral-locus xy points embedded in the
  file; both triangles are plotted from the real primaries above and
  fall inside the locus. No CMYK press-gamut outline is drawn: no
  primary point set was sourced, so it is omitted rather than
  invented (the press motivation is carried by narration and by the
  computed cyan-green swatch strip).
