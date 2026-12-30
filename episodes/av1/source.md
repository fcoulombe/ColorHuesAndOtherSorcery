# Source anchors — AV1 (Ep81)

Carried from the approved draft's fact record
(files/doc-review/ep81-av1-script-draft-2026-12-20.md).
Primary: AOMedia's release of Mar 28, 2018 and its AV1
Features page; the AV1 Bitstream and Decoding Process
Specification and AOMedia's Algorithm Description; Chen et
al., APSIPA 2020, and Han et al., "A Technical Overview of
AV1"; the AVIF specification v1.2.0 (Oct 16, 2025); Netflix
Technology Blog (Feb 2020, Nov 2021, Jul 2025, Dec 2025);
Meta/YouTube/Vodafone white paper (Sep 2025); Facebook
Engineering (Apr 10, 2018); Apple Newsroom (iPhone 15 Pro,
Sep 2023); NVIDIA GeForce RTX 4080 specifications.
Wikipedia base: "AV1", "AVIF".

- AV1: open, royalty-free, from the Alliance for Open Media
  (consortium launched 2015); designed as the royalty-free
  successor to VP9, for 4K UHD and beyond over the internet.
  Bitstream specification released Mar 28, 2018 (v1.0.0
  validated Jun 25, 2018) — narration claims only the year.
- FLAG: the founding-member lists DISAGREE (Wikipedia names
  seven; AOMedia's 2018 release lists twelve) — the narration
  names NO founding members; members are described only as
  "streaming services, browser makers, and chip companies".
- Partitioning: superblocks up to 128×128 (VP9 started at
  64×64), ten partition patterns including T-shapes and 4:1 /
  1:4 strips, down to 4×4. Intra prediction: 56 directional
  modes against VP9's 8. Warped motion (affine — zoom,
  rotation, shape-changing pans) and overlapped block motion
  compensation (blends neighbouring predictions at edges).
- Loop restoration (Wiener / self-guided) repairs detail
  in-loop, before the frame becomes a reference. Film grain
  synthesis: grain stripped before encoding, only a small
  parameter description sent, decoder synthesizes fresh
  grain — the narration's two-sentence version.
- Efficiency: the "about 30%" figure is ATTRIBUTED to its
  makers ("Its makers claim…") with the hedge "the exact
  gain depends on the picture and the encoder" — the test
  record spreads from ~9.5% to ~34%. Launch encoding cost:
  the first encoder was an unoptimized reference; narration
  keeps only "far slower".
- AVIF: an AV1 intra frame in a conformant HEIF file;
  lossless or lossy, transparency, 8/10/12-bit color, HDR and
  wide gamut. Adoption, date-stamped December 2026 in the
  narration: Netflix streamed AV1 to phones in 2020 and TVs
  in 2021, reporting ~30% of viewing in AV1 (Dec 2025);
  YouTube streams AV1 to supported devices; hardware decode
  in Apple's A17 Pro (decode only) and NVIDIA RTX 40 series
  (encode too) — only these two vendor-sourced lines named.
