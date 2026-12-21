# Source anchors — Episode 21, What is HDR Color Data?

Carried over from the approved script draft's fact record
(files/doc-review/ep21-halffloat-script-draft-2026-12-20.md).

Split production (Dec 20, 2026): this folder now holds Episode A
of the Ep21 split (files/doc-review/ep21-split-plan-2026-12-20.md).
Beat 2's relative-step sentence carries the fact audit's
corrected wording — "across its working range, the gap between
neighbours is never more than about a tenth of a percent of the
value itself" — because the 0.1% bound fails inside the subnormal
tail below ≈6.1×10⁻⁵ (audit: files/doc-review/
ep21-hdr-color-data-fact-check-2026-12-20.md). Beat 3 ("Half
Float on the GPU") is the draft's expansion of the combined
episode's beat-3 GPU material; the OpenEXR material moved to the
OpenEXR episode (episodes/openexr/), whose own source record
carries the OpenEXR facts below in fuller form.

- A half float is IEEE 754 binary16: 1 sign bit, 5 exponent bits
  (bias 15), 10 mantissa bits. Largest finite value 65,504;
  smallest positive normal 2^-14 ≈ 0.000061; neighbouring values
  near 1.0 are 2^-10 ≈ 0.001 apart, so the relative step is never
  worse than about 0.1% of the value — the narration's "about a
  tenth of a percent". Ten mantissa bits give 1,024 representable
  steps per power-of-two interval (per f-stop).
- The OpenEXR Technical Introduction (openexr.com) puts the 16-bit
  float range at 10^9, "30 f-stops without loss of precision, and
  an additional 10 f-stops at the low end with some loss of
  precision" (the subnormal tail) — the narration's "about thirty
  stops".
- RGBA16F is 4 channels × 2 bytes = 8 bytes per pixel, twice
  RGBA8's 4 bytes; a 3840 × 2160 frame at 8 bytes per pixel is
  66,355,200 bytes ≈ 66 megabytes, before mipmaps.
- OpenEXR facts are from the same Technical Introduction:
  developed at Industrial Light & Magic starting in 1999 for
  digital visual effects production and released as an open-source
  library in early 2003; channel data types are HALF (16-bit
  float, "for regular image data"), FLOAT (32-bit, "used where the
  range or precision of 16-bit is not sufficient, for example
  depth") and UINT; an image "can contain an arbitrary number and
  combination of image channels"; and "most of the available
  compression methods are lossless" — all as the narration states
  them.
- ACES2065-1, the ACES working encoding, is specified as 16-bit
  half-float data in OpenEXR files (SMPTE ST 2065-4, the ACES
  container), which is also what Episode 15 already tells the
  viewer ("production formats like Aces store the picture as
  sixteen-bit half-floats").
- Radiance's RGBE — three 8-bit mantissa bytes sharing one 8-bit
  exponent byte — dates to Greg Ward's Radiance system in the late
  1980s; the RGBM episode takes up RGBE's mechanism in its own
  beat 2, so this episode names the shape and stops.
- The beat-4 hardware history mirrors the RGBM episode's own
  beat 4 ("G P Us lacked half-float textures, or charged too much
  for them"); the "store but not filter" case is the mobile-era
  split between half-float storage and half-float linear filtering
  support.
- Episode 20 beat 2 states scRGB as "s R G B primaries, floating
  point, no curve, values below zero and above one" — beat 3's
  scRGB line agrees with it verbatim in substance.
