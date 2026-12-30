# Image Codecs Section Fact Check — Ep89–95 (Dec 29, 2026)

Method: one claim per independently checkable assertion in the
recorded narration (script.md, verbatim the owner-approved drafts),
recomputed where computable, checked against primary sources (ITU /
ISO standard numbers, RFCs, the Microsoft BC7/BPTC specification,
the Khronos ASTC / Vulkan specification, the OpenEXR Technical
Introduction and ILM / Academy Software Foundation history,
SMPTE ST 2065-4). The episodes' own source.md anchors were used as
the first reference, never as the verdict.

**Totals: 221 claims — 219 CORRECT · 1 IMPRECISE · 1 WRONG.**
The section's technology is sound throughout: every format fact,
date, standard number and bit budget checked out, including all
recomputed arithmetic (see the clean list). Both defects are
restructure casualties in cross-episode framing, and both were
already standing items in the rulings pile.

## WRONG (1)

1. **Ep94 OpenEXR, beat 4 close — the RGBM handoff points the
   wrong way.** The recorded close builds to "And that is where
   R G B M comes in," presenting RGBM as the NEXT episode. In the
   current 172 order RGBM is Ep93 — it comes BEFORE OpenEXR
   (Ep94), and BC6H (Ep95) is what follows. Verified in place
   Dec 29, 2026 against the recorded script/subtitles: this is the
   standing rulings-pile item (a corrected draft exists there; the
   splice is the owner's call — NOT fixed here). It sits in the
   same beat Ep94's trim sketch targets, so a ruling can land the
   fix in the same re-record pass as the trim.

## IMPRECISE (1)

1. **Ep95 BC6H, beat 4 — "the comparison this pair of episodes is
   really about."** BC6H and RGBM were produced as an adjacent
   pair (Dec 3–4, 2026), but in the current order OpenEXR (Ep94)
   sits between RGBM (Ep93) and BC6H (Ep95): they are no longer a
   consecutive pair, though the comparison itself is legitimate
   and the episode names both formats explicitly. Standing
   rulings-pile item ("BC6H 'this pair of episodes'") — verified
   in place, not fixed.

## CORRECT — verified highlights (the rest checked, unlisted)

- **Ep89 Fundamentals (30 claims, all correct):** the lossless /
  lossy definitions incl. generation loss on re-encode; spatial
  and statistical redundancy; the perceptual lever (brightness
  over fine color detail); the four-step shared recipe with
  quantization as the only lossy step and entropy coding lossless.
  Every claim is appropriately hedged ("most lossy image codecs").
- **Ep90 TGA/JPEG/PNG (38, all correct):** TGA defined 1984; RLE
  packets repeat a pixel up to 128 times (count byte +1, verified);
  JPEG 1992, ITU-T T.81, ISO/IEC 10918-1; 8×8 DCT, 64 coefficients,
  zigzag scan; Unisys LZW royalty announcement end of 1994; PNG a
  W3C Recommendation Oct 1, 1996 and RFC 2083; five per-scanline
  filters; Deflate = RFC 1951 (LZ77 + Huffman); full alpha channel.
- **Ep91 Hardware Codecs (31, all correct):** BC1 = 64 bits per
  4×4 block, two 5-6-5 endpoints, 2-bit codes, 4 bits/texel, 8:1
  against 32-bit (recomputed); BC2/BC3 at 128 bits; BC4/BC5
  single/dual channel; ASTC by Arm + AMD, adopted by Khronos,
  fixed 128-bit blocks, footprints 4×4 → 12×12, 8.00 bits/texel at
  4×4 falling to 0.89 at 12×12 (128/144 = 0.888…, recomputed);
  ASTC core in OpenGL ES 3.2, an optional feature in Vulkan.
- **Ep92 BC7 (33, all correct):** DirectX 11, 2009; BPTC in
  OpenGL/Vulkan; 128 bits per 4×4 = 8 bits/texel, double BC1's
  rate, 4× smaller than 32-bit (recomputed); bit-exact decode
  mandated by the specification; 8 modes; endpoint precision 4–7
  bits/channel plus p-bits; indices 2/3/4 bits → 4/8/16 steps;
  partitions of 16 patterns in one mode (mode 0) and 64 in the
  others (verified against the Microsoft mode table); alpha's
  three treatments incl. mode 5's two rotation bits.
- **Ep93 RGBM (25, all correct):** RGBE from the Radiance format
  (three 8-bit mantissas + one shared exponent byte); RGBM's swap
  of exponent for a multiplier scaled against a chosen maximum;
  decode = stored × alpha × max; 256 steps across the range (the
  banding trade); filtering averages encoded values, so edges
  fringe and mipmaps inherit the error. No numbered cross-
  references; its close makes no forward promise.
- **Ep94 OpenEXR (37 claims: 36 correct, 1 wrong — above):**
  ILM, work begun 1999, open-sourced 2003, now stewarded by the
  Academy Software Foundation; half / 32-bit float / unsigned-int
  pixel types; named channels, layers, stereo views in one file;
  chromaticities header with the Rec. 709 assumption when absent
  (per the Technical Introduction); tiles carrying the mip chain;
  multi-part files since 2013 (OpenEXR 2.0); deep data; Piz at
  35–55% of raw size on grainy scans; zip in 16-scanline blocks;
  B44 at a fixed 44%; PXR24 trimming 32-bit float to 24 bits and
  leaving half untouched; DWA contributed by DreamWorks; the ACES
  container (SMPTE ST 2065-4) as half-float EXR.
- **Ep95 BC6H (27 claims: 26 correct, 1 imprecise — above):**
  128 bits per 4×4 = 8 bits/pixel (recomputed); half-float range
  to 65,504; unsigned/signed variants; two-region partitions (BC6H
  has no three-subset mode — the script says two, correctly);
  8 bytes/pixel uncompressed half RGBA vs 1 byte/pixel BC6H
  (recomputed); no alpha channel; filtering operates on decoded
  linear light.

## Standing items re-verified in place (not fixed)

- Ep94's RGBM handoff (WRONG 1, above) — corrected draft in the
  rulings pile; splice is the owner's call.
- Ep95's "this pair of episodes" (IMPRECISE 1, above).
- No other numbered or directional cross-references exist in the
  section: Ep89–92's narration was written number-free (per their
  manifests) and the Dec 24–28 renumbers falsified nothing in
  them; Ep92's close ("that is where video codecs come in")
  correctly anticipates the Video Codecs section at Ep96.
