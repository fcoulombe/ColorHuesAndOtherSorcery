# Source anchors — Image Codec Fundamentals (Ep45)

Carried from the approved draft's fact record
(files/doc-review/ep45-image-codec-fundamentals-script-draft-2026-12-20.md).
Wikipedia base: "Codec", "Image compression", "Lossy compression",
"Lossless compression" (fetched Dec 20, 2026). Primary sources:
ITU-T T.81 (1992) / ISO/IEC 10918-1 (the JPEG baseline pipeline);
PNG Specification, W3C Recommendation 1 October 1996 (also
RFC 2083); RFC 1951 (DEFLATE). Checked Dec 20, 2026.

- A codec is the encoder/decoder pair; the shared RULES are the
  format — two programs following the same rules interoperate.
- Lossless = exact recovery, bit for bit (the PNG Specification's
  own definition of its lossless storage). Lossy = close, not
  equal; re-encoding the decoded picture loses a little more
  (generation loss — quantization is irreversible).
- No compression ratio is stated anywhere in the narration;
  "many times smaller" (lossy vs lossless on photographs) is the
  qualitative claim only.
- Spatial redundancy (neighbouring samples usually close) and
  statistical redundancy (unequal symbol frequencies admit
  unequal code lengths) are the premises of T.81's baseline
  pipeline and of DEFLATE (RFC 1951: LZ77 + Huffman coding —
  Huffman is the short-codes-for-common-values step).
- Perception claims (eye stricter on brightness than on fine
  color detail, and on broad shapes than fine texture) are the
  series' own established premises (fundamentals; Episodes
  11–13 on Y′CbCr), restated here, not new claims.
- Beat 4's four-step recipe (split into blocks → transform →
  quantize → entropy-code; quantization the lossy step, entropy
  coding lossless) is T.81's baseline pipeline generalised; the
  draft deliberately names NO transform, block size or table —
  those are Episode 46's material. Do not add them on screen.
- There is no Wikipedia article titled "Image codec"; "Codec"
  and "Image compression" are the governing articles.
