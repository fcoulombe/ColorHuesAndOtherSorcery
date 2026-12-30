# Source anchors — What is Alpha? (Ep22)

Carried from the approved draft's fact record
(files/doc-review/ep58-alpha-script-draft-2026-12-20.md) and
revised Dec 23, 2026 for the owner-approved restructure
(files/doc-review/ep22-restructure-proposal-2026-12-23.md).
Wikipedia base: "Alpha compositing" (fetched Dec 20, 2026) —
the alpha channel's definition and range, the matte/coverage
framing, the formats table, and the history. Governing primary:
Porter & Duff 1984.

- Alpha: a fourth number stored beside the color, ranging
  0 (fully transparent) to 1 (fully opaque); in an 8-bit file
  the scale has 256 steps; the bundle is RGBA.
- READING TAUGHT (revised Dec 23, 2026): Ep22 teaches alpha
  as the blending quantity — the number that sets the mix
  when two pictures share a pixel — and as a general measure
  of partial presence (glass, smoke, shadow fold into the
  same number without any geometric framing). The geometric
  coverage reading (Porter & Duff's framing: alpha records
  the fraction of the pixel the shape covers) is NOT taught
  here anymore: Ep24 founds the coverage geometry itself in
  its own Beat 1 (the four regions), and the dedicated
  "What is Alpha-to-Coverage?" episode (Anti-Aliasing, after
  MSAA; owner decision Dec 23, 2026) treats the geometric
  reading in full, including the smooth-edges consequence.
  Film elements carried a matte — alpha is that matte, per
  pixel (taught in Beat 3, with the history).
- History: introduced in the late 1970s at NYIT's Computer
  Graphics Lab by Alvy Ray Smith and Ed Catmull. Smith (1995,
  "Alpha and the History of Digital Compositing"): the name
  comes from the classic interpolation formula αA + (1−α)B.
  Porter & Duff 1984 (doi:10.1145/800031.808606) gave it its
  full algebra. (Wallace 1981, doi:10.1145/800224.806813,
  derived the same combining rule from a physical model; his
  sentence was cut from the narration for length in the
  Dec 23, 2026 restructure — first restore candidate if the
  owner wants words back. The fact remains anchored here.)
- PRODUCTION RULES from the draft's flags: the storage
  appearances named in the episode are deliberately
  positional-free — the PNG, BC7 and RGBM episodes sit AFTER
  this section in the final order, so storage appearances are
  named by topic only, never as already-aired lessons. PNG
  stores straight alpha (Wikipedia formats table); the
  premultiplied side is stated generically here ("whole
  industries") and anchored to a named format in Ep25. The
  Smith/Catmull → Pixar claim was withheld as untraceable in
  the fetched sources — do not add it on screen.
