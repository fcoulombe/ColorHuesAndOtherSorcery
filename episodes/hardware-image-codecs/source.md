# Source anchors — Hardware Image Codecs (DXT/ASTC) (Ep47)

Carried from the approved draft's fact record
(files/doc-review/ep47-hardware-image-codecs-script-draft-2026-12-20.md).
Factual base per the owner's direction: Wikipedia, "S3 Texture
Compression" and "Adaptive Scalable Texture Compression",
traced to Microsoft Learn, "Block Compression (Direct3D 10)"
and "Texture Block Compression in Direct3D 11"; Arm, "Adaptive
Scalable Texture Compression User Guide" 102162; Khronos
OpenGL ES 3.2 announcement / ASTC extension material.

- Hardware model (Microsoft Learn): the texture STAYS
  compressed; the hardware decodes the touched block at
  sampling, before filtering ("The BC7 decoder performs
  decompression before texture filtering is applied" — the
  ordering holds across the BC family).
- Fixed-size blocks buy random access: any block found by
  simple arithmetic, decoded alone; the rate never adapts.
- BC1 (Microsoft Learn, Direct3D 10): 4×4 block, 64 bits —
  two 5:6:5 endpoint colors (16 bits each) + sixteen 2-bit
  indices; interior colors are the ⅓ and ⅔ blends. 4 bits per
  texel = 0.5 bytes; 8:1 against a 32-bit RGBA texture (the
  narration names its source format; Wikipedia's table quotes
  6:1 against 24-bit RGB — both correct against their stated
  source; do not mix them on screen).
- DXT naming: BC1 = DXT1, BC2 = DXT2/DXT3, BC3 = DXT4/DXT5
  (Microsoft's Direct3D 11 table); the family was born as S3
  Texture Compression (S3 Graphics, Savage 3D, 1998).
- BC2/BC3: 128 bits per block; BC2 explicit 4-bit alpha, BC3
  interpolated alpha. BC4: one 8-bit channel, 64 bits; BC5:
  two channels, 128 bits — each channel two endpoints + 3-bit
  indices (Microsoft). BC5's canonical use is tangent-space
  normal maps — "the shape that made normal maps cheap".
- ASTC (Wikipedia + Arm guide agree to the digit): fixed
  128-bit blocks, footprints 4×4 → 12×12, rates 8.00 → 0.89
  bits per texel; developed by Arm and AMD, adopted by
  Khronos 6 August 2012; LDR profile mandatory in OpenGL
  ES 3.2, a standardized optional feature in Vulkan.
  ASTC's 3D footprints, dual-plane mode and HDR profile are
  deliberately NOT narrated — do not add them on screen.
