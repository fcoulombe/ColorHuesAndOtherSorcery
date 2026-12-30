# Video Codecs Fact Check — Ep96–101 (Dec 29, 2026)

Companion to `video-codecs-prep-2026-12-29.md`. Method: every
checkable claim in the six narration scripts extracted and checked
against primary sources (the standards' own records, the patent
pools' and companies' published statements, and the platform
holders' engineering blogs), following the established section
fact-check method. Vendor-reported figures are marked
correct-as-reported where the narration itself attributes them.

**Totals: 125 claims — 124 CORRECT · 1 IMPRECISE · 0 WRONG.**
The section's technology is sound; the single imprecise item is a
dateline figure in Ep100, and there is one spelling flag (not a
claim) in Ep96.

## Ep96 — Video Codec Fundamentals (21 claims, all correct)

- Beat 1 (4): a still codec re-describes every pixel each frame;
  still-image redundancy lives inside the picture; video
  redundancy lives mostly between pictures; a decoder holding
  the last frame can rebuild from the change alone.
- Beat 2 (5): I frame = complete picture coded within itself,
  decodes cold, by far the largest kind; P frame = no whole
  picture, a rearrangement of earlier frames plus corrections;
  B frame = borrows from before and after, sometimes averaging
  the two, usually the smallest of the three.
- Beat 3 (6): motion estimation = per-block search for the
  best-matching patch in a reference frame; the motion vector
  is the move instruction; motion compensation builds the
  prediction from shifted patches; the residual is the real
  frame minus the prediction, coded with the still codec's
  transform tools; the encoder may fall back to coding a block
  fresh inside the frame.
- Beat 4 (6): a GOP runs I frame to I frame; seek lands on an
  I frame, the only kind that decodes alone; B frames put the
  stream in decoding order, not display order, and the player
  reorders — a wait live/interactive video can ill afford; a
  lost frame's error is inherited by everything predicted from
  it until the next I frame; longer groups compress better,
  shorter groups seek faster, recover sooner, delay less.
- **Spelling flag (wording call, not a claim):** beat 4's
  narration reads "Frames are *organised* into a group of
  pictures" — British spelling in the narration/subtitle text,
  against the standing American-"color" show-text rule. Same
  class as Ep85's "optimise" flag in the Measurement register:
  the owner's call, fixable only in a re-record pass.

## Ep97 — H.264 (22 claims, all correct)

- Beat 1 (5): one standard text with two covers — ITU-T
  Recommendation H.264 and MPEG-4 AVC, ISO/IEC 14496-10;
  written by the Joint Video Team, formed in 2001 from the
  ITU's video experts and MPEG; the brief was to halve the
  bit rate MPEG-2 needed at the same quality; first version
  complete May 2003.
- Beat 2 (6): MPEG-2 predicted motion in one fixed block
  size; H.264 carves blocks to fit the motion; MPEG-2's
  in-frame prediction was little more than a block's average
  (its DC) carried from the block before; H.264 predicts each
  block from the rebuilt pixels above and to the left;
  MPEG-2's P frames looked back at a single earlier picture;
  H.264 keeps several decoded frames and lets each block
  choose its match.
- Beat 3 (6): CAVLC = context-adaptive variable-length
  coding over adapting tables, the simpler and lighter
  packer; CABAC = context-adaptive binary arithmetic coding,
  tighter and more decoder work; profiles are named subsets
  of the tools; Baseline (present from the first version)
  is the lean set and leaves CABAC out; Main adds B frames
  and CABAC; High, added by an early extension (FRExt),
  is the widest of the three and the one broadcast
  television and Blu-ray settled on.
- Beat 4 (5): the joint team's own reports claim savings
  of fifty percent or more against MPEG-2 at the same
  quality; H.264 is a mandatory format on Blu-ray; broadcast
  systems adopted it for HDTV; as of December 2026 it
  remains the closest thing video has to a universal
  language (characterization, stated as such); an H.264
  stream also carries the color labels — the forward
  reference to Ep101 CICP is correct in the 172 order.

## Ep98 — H.265 (25 claims, all correct)

- Beat 1 (6): 4K has four times the pixels of HD
  (3840×2160 vs 1920×1080 — recomputes exactly); the ITU
  and MPEG formed a joint team (JCT-VC) for the successor;
  the result arrived in 2013; formal names Recommendation
  H.265 and ISO/IEC 23008-2; working name HEVC; design
  goal stated from the start: H.264's quality at about
  half the bit rate.
- Beat 2 (4): H.264 cut every picture into macroblocks
  fixed at 16×16 with every decision in that size; the
  coding tree unit reaches 64×64 and subdivides in fours
  as the picture demands; intra prediction offers 35
  modes for brightness against H.264's nine for its small
  blocks (the narration carries the qualifier); motion
  prediction gains finer and more varied block shapes.
- Beat 3 (9): in the standard bodies' own subjective
  comparison tests, for the sequences and settings used,
  HEVC matched H.264's judged quality at roughly half the
  bit rate on average (hedged in the narration exactly as
  sourced); HEVC became a working codec of 4K broadcasting
  and much 4K streaming; the Ultra HD Blu-ray specification
  is built on it, carrying HDR10 as HEVC in its ten-bit
  Main 10 profile; Apple added HEVC capture with iOS 11 —
  iPhone 7 onward records in it, in Apple's words better
  compression than H.264 in less storage at the same
  visual quality; HEIF is the MPEG group's container with
  HEVC as its default picture codec and HEIC as the file;
  with iOS 11 HEIC became the iPhone's default photo
  format; the standard team's still-picture tests reported
  about half the space of an equivalent-quality JPEG
  (correct as reported).
- Beat 4 (6): H.264's patents were licensed mainly
  through one pool administered by MPEG LA — in the
  main, one agreement; HEVC licensing formed in several
  places at once (MPEG LA's HEVC pool; HEVC Advance, run
  by the company now known as Access Advance; Velos
  Media; further holders outside any pool), each covering
  different patents on different terms, no single
  agreement covering the whole standard; an HEIC picture
  answers to the same pools and the container adds no
  royalty; years after the iPhone default, HEIC is still
  not universally supported; on Windows, opening one
  could mean paying Microsoft for the HEVC extension
  (hedged "could" — the paid HEVC Video Extensions listing
  is the referent).

## Ep99 — VP9 and Family (20 claims, all correct)

- Beat 1 (7): the VP family came from On2 Technologies,
  built as alternatives to the MPEG standards; VP8 was
  its last independent codec, first released in 2008 as
  a proprietary product; Google bought On2 (deal closed
  2010); in May 2010 Google released VP8 as open source
  under the WebM project — source under a BSD-style
  licence, the bitstream specification published, and
  Google's own patents on it granted royalty free; WebM
  paired VP8 video with Vorbis audio in a container
  based on Matroska; the stated purpose was a format
  for the open web that any browser could ship without
  negotiating a licence or paying a royalty first.
- Beat 2 (5): VP9 is the successor, released in 2013,
  the same year as H.265; the WebM patent grant is, in
  Google's own words, perpetual, worldwide, non-exclusive,
  no-charge, royalty-free and irrevocable, with one
  stated exception (the litigation-termination clause),
  covering the patents Google holds that its WebM
  implementations necessarily use; the reference code is
  open source; in later published comparisons VP9's
  efficiency generally landed in roughly the same range
  as H.265.
- Beat 3 (4): by 2015 YouTube viewers had watched more
  than 25 billion hours of VP9 video in a single year
  and Google credited the codec with reducing bit rates
  by as much as half against the codecs it discussed —
  Google's own reported figures (YouTube Engineering
  blog, April 2015; Google's HTML5 case study), hedged
  in the narration as such; YouTube switched its default
  player to HTML5 that same year (January 2015); Chrome
  shipped VP9 and Firefox shipped it, with no pool to
  negotiate first.
- Beat 4 (4): WebP (2010) wraps VP8's intra-frame
  coding in a lightweight container; in Google's own
  test, re-encoding about a million web images as WebP
  cut their size by an average of thirty-nine percent
  (Google's published study figure); WebP later grew
  lossless coding, transparency and animation; its
  lossy heart stayed the single VP8 frame.

## Ep100 — AV1 (22 claims: 21 correct · 1 imprecise)

- Beat 1 (6): AV1 comes from the Alliance for Open
  Media, an industry consortium launched in 2015 to
  build media technology usable without royalties; its
  membership spans streaming services, browser makers
  and chip companies; AV1 was designed as the
  royalty-free successor to VP9; its bitstream
  specification was released in 2018, frozen so chip
  makers could build it in silicon; no licence fee to
  encode, decode or distribute.
- Beat 2 (5): VP9 started from 64×64 blocks; AV1 starts
  from superblocks up to 128×128 and splits them in
  many more shapes, T shapes and long thin strips among
  them; intra prediction can point in fifty-six
  directions against eight in VP9 (the standard cited
  directional-mode counts); warped motion can follow a
  zoom, a rotation or a shape-changing pan; overlapped
  block motion compensation blends neighbouring
  predictions at the edges so block borders do not
  show as seams.
- Beat 3 (5): loop restoration repairs detail inside
  the decoding loop before the cleaned frame becomes
  a reference; AV1 can strip film grain before
  encoding and carry only a small description of it;
  the decoder synthesizes fresh grain from that
  description; its makers claim about thirty percent
  better compression than VP9 and H.265 at the same
  quality, with the narration's own hedge ("the exact
  gain depends on the picture and the encoder") —
  correct as a report of the makers' claim; the first
  encoder was an unoptimized reference and encoding
  was far slower than the codecs it replaced.
- Beat 4 (6): AVIF stores an AV1 intra frame inside
  an HEIF-style box; AVIF can be lossless or lossy,
  carries transparency, and keeps the codec's range
  up to twelve-bit color with HDR and wide color
  gamut; Netflix first streamed AV1 to phones in 2020
  and to televisions the year after; hardware decoding
  sits in current chips from Apple's A17 Pro; NVIDIA's
  RTX 40 series decodes AV1 in hardware and encodes
  it too.
- **IMPRECISE 1 — Ep100 beat 4:** "As of December
  twenty twenty-six, Netflix [is] reporting about
  thirty percent of its viewing in A V one." The
  ~30% figure is Netflix's own December 2025
  TechBlog report (snapshot of Nov 13, 2025: AV1 at
  approximately 30% of all Netflix streaming). By
  September 2026 Netflix was publicly saying AV1
  powers *over a third* of its global VOD streaming
  (AOMedia IBC statement). The narration's December
  2026 dateline therefore understates the
  then-current reported figure. A one-line fix in
  any re-record pass ("about a third" / re-dated
  attribution); the episode's drawn chip already
  reads "Netflix's own reporting, December 2026",
  so text and narration move together. The owner's
  call — itemized for a ruling, not fixed here.

## Ep101 — What is H.273 / CICP? (15 claims, all correct)

Re-verified this pass against the script and the
episode's own Dec 8, 2026 verification block; the
section also carries the Dec 19, 2026 primary-source
audit (H.273 / ISO/IEC 23091-2), whose two standing
corrections the narration honors.

- Beat 1 (2): a traveling picture is numbers in a box
  — nothing in the box states which primaries, curve
  or matrix; the swapchain episode showed the display
  being told live (the reference is to the earlier
  swapchain episode, still earlier in the 172 order).
- Beat 2 (5): primaries 1 = BT.709, 9 = BT.2020,
  12 = Display P3; transfer 13 = sRGB, 16 = PQ
  (ST 2084), 18 = HLG; matrix 1 = BT.709, 9 = BT.2020
  non-constant luminance, 0 = identity (plain RGB);
  9-16-9 is HDR10; 1-13-0 is sRGB. All table values
  check against H.273 / ISO/IEC 23091-2 exactly.
- Beat 3 (6): the numbers ride in H.264/H.265's VUI;
  in an MP4's colr box in the nclx form; in AV1's
  color configuration; in a PNG's cICP chunk; a
  full/limited range flag rides alongside; the value
  2 means unspecified in all three tables.
- Beat 4 (2): a player handed no label guesses by
  size — BT.601 for standard definition, BT.709 for
  high definition — stated as what players *do*, not
  as an H.273 default (H.273 defines no default; the
  Dec 19, 2026 audit distinction, and the narration
  honors it); misread HDR arrives flat and washed
  out, saturated color lands muted, and nothing
  crashes.
- Note: Ep101 is EXCLUDED from build programs on the
  owner's Dec 26, 2026 deprioritization ruling; this
  census records it, nothing more.
