# Source anchors — BC7 (Ep48)

Carried from the approved draft's fact record
(files/doc-review/ep48-bc7-script-draft-2026-12-20.md).
Primary: Microsoft Learn, "BC7 Format", "BC7 Format Mode
Reference", "Texture Block Compression in Direct3D 11".
Secondary (per the owner's direction): Wikipedia, "S3 Texture
Compression". BPTC name: Khronos
EXT_texture_compression_bptc specification.

- Frame (Microsoft Learn, "BC7 Format"): "high-quality
  compression of RGB and RGBA data"; fixed 16 bytes (128 bits)
  per 4×4 block = 8 bits per texel; double BC1's 4 bpt; 4:1
  against 32-bit RGBA. Arrived with Direct3D 11 (DirectX 11
  shipped with Windows 7, 22 October 2009 — narration: "two
  thousand and nine"). OpenGL/Vulkan name: BPTC.
- Bit accuracy is MICROSOFT's wording and the narration
  follows it: "BC7 decompression hardware must be bit
  accurate" — where Wikipedia phrases the spec more loosely
  ("ranges of accepted deviation"), Microsoft governs.
- Modes: 8 modes, selected per block, written in the block's
  first bits (zero or more 0 bits followed by a 1). Endpoint
  precision 4–7 bits per channel by mode, some modes adding
  the shared P-bit (a shared extra least-significant bit for
  every component of an endpoint). Indices 2, 3 or 4 bits →
  4, 8 or 16 steps along the endpoint line.
- Partitions (Mode Reference): at most 3 subsets per block.
  Mode 0: 3 subsets, 16 partitions; Modes 1/2/3/7: 64
  partitions (3 subsets in Mode 2, 2 in Modes 1/3/7); Modes
  4/5/6 single-subset, no partition bits. Narration: "sixteen
  patterns in one mode, sixty-four in most others".
- Alpha's three treatments ("BC7 Format"): no explicit alpha
  (decodes as 1.0); combined color+alpha from the same
  endpoints; separate scalar channel with its own endpoints
  and indices. Modes 4/5 carry the 2-bit component rotation
  (swap A with R, G or B). Mode 4's 1-bit index selector is
  bookkeeping only — NOT narrated; do not add it on screen.
- Family tie (Microsoft's own Direct3D 11 table): BC6H and
  BC7 are the two Direct3D 11 additions — BC6H for
  three-channel half-float HDR source, BC7 for standard
  color with optional alpha; Khronos groups both under BPTC.
- FLAGGED CHARACTERISATION (draft's own flag): "the desktop
  quality standard for color textures" / albedo-by-default
  rests on Microsoft's "high-quality compression" summary and
  the owner's brief; no primary source states engine
  defaults. Kept at that wording level, verbatim.
