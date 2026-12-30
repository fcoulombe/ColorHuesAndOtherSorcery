# What is scRGB? — claims anchors (source.md)

Audited Dec 30, 2026, before recording, against the verified fact spine
(primary source: IEC 61966-2-2:2003; Microsoft Windows HDR / DXGI
documentation for the platform claims).

- **Definition / authors / standard.** scRGB is an extended-range RGB
  color encoding created by Microsoft and Hewlett-Packard, standardized
  as IEC 61966-2-2:2003 ("Multimedia systems and equipment — Colour
  measurement and management — Part 2-2: Colour management — Extended
  RGB colour image encoding — scRGB"). Narration: "Microsoft and
  Hewlett-Packard chose a stranger one" / "standardized as IEC
  61966-2-2 in 2003." ✓
- **Same primaries and white.** scRGB keeps sRGB's exact primaries
  (Rec. 709 chromaticities: R 0.64, 0.33; G 0.30, 0.60; B 0.15, 0.06)
  and the D65 white point. The extension is in the value range, not
  the primaries. Narration: "uses exactly the primaries of sRGB — the
  same red, green and blue chromaticities, the same D65 white." ✓
- **Linear, out-of-range values.** In the base encoding the values are
  linear light (no gamma / transfer curve) and may run below 0 and
  above 1. A negative component combined with positive components
  encodes real colors outside the sRGB chromaticity triangle.
  Narration matches; the on-screen example (a saturated cyan-green
  near the 510 nm spectral locus) is computed in make_clips.py from
  CIE 1931 tables and the real sRGB matrix, and does carry a negative
  red component. ✓
- **16-bit encoding range.** The 16-bit-per-channel form maps a value
  v to the code 8192·v + 4096, covering −0.5 to just under +7.5
  (code 0 → −0.5; code 65535 → ≈ +7.4998). Narration: "sixteen bits
  per channel, mapped so the numbers run from minus one half to just
  under seven point five." ✓ The formula is shown on screen, not
  spoken.
- **Imaginary share.** Roughly 80% of the encodable combinations in
  the extended volume are imaginary colors (outside the spectral
  locus). Narration hedges exactly as anchored: "About eighty percent
  of the combinations that encoding can write describe imaginary
  colors no eye can see." ✓ (Stated as encodable combinations, not as
  a share of real colors.)
- **Nonlinear form.** The standard also defines scRGB-nl: a 12-bit-
  per-channel nonlinear encoding that reuses the sRGB transfer curve,
  extended symmetrically to negative values. Narration: "squeezes the
  same range into twelve bits per channel by reusing the sRGB
  transfer curve, extended symmetrically below zero." ✓
- **The 80-nit anchor.** In the sRGB family, white (1, 1, 1)
  corresponds to the reference display luminance of 80 cd/m². In
  Microsoft's Windows HDR pipeline, scRGB value 1.0 = 80 nits, so
  12.5 = 1,000 nits. Narration: "white at one, one, one is the
  reference display luminance — eighty candelas per square meter,
  eighty nits" / "a value of twelve point five is one thousand
  nits." ✓
- **Platform history.** scRGB first shipped in GDI+ with Windows
  Vista; 48-bit (16-bit-per-channel) support arrived in Windows 7
  components — Direct3D, Windows Imaging Component (WIC) and the
  Windows Color System (WCS). Narration matches. ✓
- **Windows HDR desktop today.** Modern Windows HDR desktop
  composition uses fp16 scRGB swapchains — the DXGI "G10" color space
  (DXGI_COLOR_SPACE_RGB_FULL_G10_NONE_P709): half-float, linear
  Rec. 709 primaries, range far beyond the integer encodings' clamps.
  Narration: "The compositor blends windows in half-float scRGB —
  linear Rec 709 primaries, values far beyond the integer encodings —
  so highlights survive the trip to an HDR screen." ✓
- **Series framing.** "The same bargain the last episode's ACEScg
  made for film" is the series' own conceptual comparison (Ep131),
  flagged as framing, not a standards claim: keep the primaries, stay
  linear, let the numbers run out of range.
- **Cross-references.** Previous Ep131 ACEScg; Next Ep133 YCoCg. No
  episode above 133 is referenced by number in the narration. ✓
- **Withheld:** no claim that scRGB is a display standard or a file
  format for delivery (it is a working / interchange encoding); no
  numeric gamut-coverage percentage beyond the hedged imaginary-share
  line; the G10 DXGI enum name is shown on screen only, not spoken.
