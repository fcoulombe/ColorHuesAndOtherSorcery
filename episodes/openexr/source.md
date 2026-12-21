# Source anchors — What is OpenEXR? (Episode B of the Ep21 split)

Carried over from the approved script draft's fact record
(files/doc-review/ep22-openexr-script-draft-2026-12-20.md), whose
facts were traced from Wikipedia's "OpenEXR" article to the
primaries it cites; disagreements between sources are flagged in
the draft and none were silently resolved.

- OpenEXR was developed at Industrial Light & Magic beginning in
  1999 as the studio's principal format for digital visual effects
  production, and released as an open-source library in early
  2003; it has been ILM's main format ever since. The Academy of
  Motion Picture Arts and Sciences gave its creators an Academy
  Award for Technical Achievement (2007 ceremony, per the Academy;
  the draft uses the descriptive lowercase form and names no
  year). The format is maintained under the Academy Software
  Foundation (Linux Foundation).
- Channel data types per the OpenEXR Technical Introduction: HALF
  (16-bit float, regular image data), FLOAT (32-bit; depth is the
  introduction's own example), UINT ("used for images that store
  discrete values, such as object IDs"). An image "can contain an
  arbitrary number and combination of image channels"; channels
  are grouped into named layers; multi-view files store left/right
  eye views (since 1.7).
- The header carries arbitrary name/value attributes; the standard
  chromaticities attribute records the primaries of the encoded
  color, and readers that find no chromaticities assume Rec.709 —
  the same primaries-expected convention Episodes 20–21 already
  teach.
- Layouts: scanline and tiled (rectangular regions with direct
  access). A tiled file can hold one level, a mip chain, or a
  ripmap in the same file, which is why renderers read .exr
  textures directly. Multi-part files (since 2.0, 2013) hold
  several complete images, each with its own channels, data types
  and compression. Deep data stores multiple samples per pixel at
  different depths, so transparent and volumetrically lit elements
  composite in depth order without hand mattes.
- Compression: "most of the available compression methods are
  lossless" (Technical Introduction). Piz is a wavelet codec that
  achieves about 35–55% of raw size on grainy film scans (the
  introduction's own range); Zip compresses blocks of 16 scan
  lines; RLE serves flat artwork. The lossy three: B44 packs to a
  fixed 44% of raw size on every frame (Wikipedia's framing; the
  narration uses the percent form — see the draft's Draft facts
  for the 2.28:1 alternative framing); PXR24 converts 32-bit float
  to 24-bit and leaves half untouched; DWA (DreamWorks Animation)
  is a lossy codec with a user-set quality trade — named with no
  hard numbers beyond its quality attribute, as the Technical
  Introduction's compression table does not list it.
- ACES2065-1, the ACES working encoding, is specified as 16-bit
  half-float data in OpenEXR files (SMPTE ST 2065-4) — the
  container claim in beat 4.
- The Radiance RGBE shape (three 8-bit mantissa bytes, one shared
  8-bit exponent byte, Greg Ward, late 1980s) is the same fact
  Episode A's source record carries; this episode names the shape
  and hands the mechanism to the RGBM episode, which takes it up
  in its own beat 2.
