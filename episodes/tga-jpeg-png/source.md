# Source anchors — TGA/JPEG/PNG (Ep46)

Carried from the approved draft's fact record
(files/doc-review/ep46-tga-jpeg-png-script-draft-2026-12-20.md).
Wikipedia base: "Truevision TGA", "JPEG", "PNG" (fetched
Dec 20, 2026). Primary sources: Truevision TGA File Format
Specification v2.0 (1989; Technical Manual v2.2, Jan 1991);
ITU-T T.81 (09/1992) = ISO/IEC 10918-1; PNG Specification, W3C
Recommendation 1 October 1996 (RFC 2083); RFC 1951 (DEFLATE).

- TGA: defined 1984 (the narration names NO definer — Wikipedia
  says AT&T EPICenter, the TGA specification itself says
  Truevision; the disagreement is recorded, not resolved).
  18-byte fixed header (width, height, pixel depth). RLE is
  packet-based: one header byte, high bit selects run vs raw,
  low 7 bits hold count−1, so a packet covers 1–128 pixels —
  the narration's "up to one hundred and twenty-eight times".
  Lossless; performs poorly on photographs (Wikipedia, agreed).
- JPEG: T.81 approved September 1992; ISO edition ISO/IEC
  10918-1 published 1994 (the narration dates arrival to 1992,
  the T.81 approval). Baseline: components → 8×8 blocks → FDCT
  (1 DC + 63 AC coefficients) → quantization by table entries
  (T.81 specifies no default tables; the rounding is the lossy
  step) → zigzag → entropy coding (Huffman in baseline).
  Chroma subsampling: "usually subsampled" only — mechanism
  belongs to Episodes 11–13, not re-taught. NO ratio stated
  (Wikipedia's "typically 10:1" deliberately unused, as Ep45).
- PNG: W3C Recommendation 1 October 1996; RFC 2083 dated
  March 1997 (Wikipedia gives both January and March 1997 —
  the narration gives no month). Patent-free replacement for
  GIF after the 28 December 1994 CompuServe/Unisys LZW
  announcement. Two stages: per-scanline filtering (filter
  method 0, five filter types: None, Sub, Up, Average, Paeth —
  predictors over left/above/above-left bytes, differences
  stored, exactly reversible), then DEFLATE (LZ77 backward
  pointers + Huffman codes, RFC 1951). Full alpha channel:
  a per-pixel opacity value.
- Beat 4's comparisons (JPEG artefacts show at sharp edges,
  flat color and text; PNG larger than JPEG on photographs)
  are qualitative consequences of the two mechanisms; no ratio
  or size figure is stated for either.
- PNG's official pronunciation is "ping" per Wikipedia; the
  series' spoken "P N G" is the owner's TTS rule, a delivery
  choice, not a factual claim.
