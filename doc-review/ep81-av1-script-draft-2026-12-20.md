# Episode 81 — What is AV1? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 as the last of
the commissioned codec episodes in the sections refactor: the
royalty-free codec that answers H.265, and the still-image format,
AVIF, that comes from it.

Placement: Episode 81 in the new 108-episode order, in the Video Codecs section, immediately before Episode 82, H.273/CICP.
Nothing in the narration below depends on the new number — earlier
codecs are referred to by family and topic, never by episode number,
and the closing line hands off to the color-labelling question by
topic only, without naming or promising the episode that takes it up.

Continuity: the episode closes the codec block the series has built
in order — Video Codec Fundamentals, H.264, H.265, and VP9 and family
sit earlier and are the only episodes this one leans on. It picks up
the stills thread where the VP9 episode left it, with WebP: AVIF is
treated here, in full, as AV1's still-image branch, not held for
later. Tools are kept at the conceptual level the series uses — what
each tool does for the picture, in plain language, with no bitstream
syntax, no mode tables, and no encoder settings.

Spoken-text rules applied: plain speakable narration, series tone.
AV1 is spoken "A V one", VP9 is "V P nine", H.265 is "H two six
five" and H.264 is "H two six four"; MPEG is "em-peg"; AVIF is
spoken "A V I F" and HEIF "H E I F"; HDR is "H D R"; NVIDIA is
spelled "N V I D I A" and RTX written "R T X" for the voice.
Numbers are written the way the narrator says them ("two thousand
and eighteen", "one hundred and twenty-eight by one hundred and
twenty-eight"); the raw figures, test conditions and dates behind
them live in the draft facts below, not in the spoken text.
Adoption claims are date-stamped in the narration itself ("as of
December twenty twenty-six"). Narration as drafted: 755 words,
about 5:05 at the series' measured pace. Beat headers below are
planning aids for this draft only — they never reach the screen.

Sources, per the owner's direction of Dec 20, 2026: the factual
base is the Wikipedia articles "AV1" and "AVIF" (both fetched
Dec 20, 2026). Where the narration states a hard specification
number, a date, the efficiency figure, or an adoption claim, it is
also traced to a primary source, and both are named in the draft
facts: the Alliance for Open Media's own release of Mar 28, 2018
and its AV1 Features page (aomedia.org); the AV1 Bitstream &
Decoding Process Specification and AOMedia's Algorithm Description
of the codec (aomedia.googlesource.com); the AOMedia-authored
overviews of AV1 coding tools (Chen et al., APSIPA 2020, and Han
et al., "A Technical Overview of AV1"); the AV1 Image File Format
(AVIF) specification, v1.2.0, Oct 16, 2025 (AOMedia); the Netflix
Technology Blog (AV1 on Android, Feb 2020; "Bringing AV1 Streaming
to Netflix Members' TVs", Nov 2021; the film grain synthesis post,
Jul 2025; "AV1 — Now Powering 30% of Netflix Streaming", Dec 2025);
the Meta / YouTube / Vodafone white paper on AV1 streaming in
mobile devices (Sep 2025, via Meta Engineering); Facebook
Engineering's AV1 test post (Apr 10, 2018); Apple's Newsroom
release for iPhone 15 Pro (Sep 2023); and NVIDIA's GeForce RTX 4080
product specifications. One disagreement between Wikipedia and a
primary source — the founding-member list — is flagged in the
draft facts, and the narration names no founding members.

## Beat 1 — The Royalty-Free Answer (clip: beat1.mp4)
"The last episodes followed two families: the em-peg line, from H two six four to H two six five, and the open line, from V P nine and its relatives. A V one is where the open line answers H two six five head on. It comes from the Alliance for Open Media, an industry consortium launched in two thousand and fifteen to build media technology anyone could use without paying royalties. Its members, as the Alliance names them, span streaming services, browser makers, and chip companies — the whole chain a web codec has to travel. A V one was designed as the royalty-free successor to V P nine: the same job, moving pictures over the internet, at four K and beyond, on any modern device at any bandwidth, but a generation more efficient. Its bitstream specification was released in two thousand and eighteen, frozen so chip makers could build it in silicon. No licence fee to encode, no licence fee to decode, no fee to distribute. That freedom was the point, as much as the compression itself."

## Beat 2 — Bigger Blocks, More Directions (clip: beat2.mp4)
"The compression comes from giving the encoder more, and finer, choices at every step the earlier episodes described. Where V P nine started from sixty-four by sixty-four blocks, A V one starts from superblocks up to one hundred and twenty-eight by one hundred and twenty-eight, and splits them in many more shapes, T shapes and long thin strips among them, so flat areas stay in one big block, saving bits on describing them, and busy edges get small ones that follow the picture. Inside a frame, prediction can point in fifty-six directions, against eight in V P nine, so an edge at almost any angle can be guessed well from its neighbours. Between frames, motion is no longer just sliding sideways in straight lines: warped motion can follow a zoom, a rotation, or a camera pan that changes shape as it moves, and overlapped block motion compensation blends neighbouring predictions at the edges, so block borders do not show as seams. Every extra choice is a chance to guess the picture better — and less left over to store."

## Beat 3 — Loop Restoration and Film Grain (clip: beat3.mp4)
"After prediction, A V one also cleans up its own work inside the decoding loop. Loop restoration repairs detail lost along the way, before the cleaned frame becomes a reference for the next ones, so errors do not get copied forward. Then comes the trick film lovers should know. Grain is almost random, and random detail is the most expensive thing a codec can try to store. So A V one can strip the grain out before encoding, send the clean picture, and carry only a small description of the grain instead — how strong it is, and how it is textured. The decoder synthesizes fresh grain from that description and lays it over the picture as it plays. The grain you see is not the grain that was filmed, but it looks like it, and it costs almost nothing to send. Its makers claim about thirty percent better compression than V P nine and H two six five at the same quality, though the exact gain depends on the picture and the encoder. The price was speed: the first encoder was an unoptimized reference, and encoding A V one was far slower than the codecs it replaced."

## Beat 4 — A Still Picture and the Hardware Wait (clip: beat4.mp4)
"A single A V one frame is also a still picture, and that branch has its own format: A V I F, the A V one image file format. It stores an A V one intra frame inside an H E I F style box, the same family of container behind the still formats in earlier episodes, picking up where Web P left the web stills story. A V I F can be lossless or lossy, carries transparency, and keeps the codec's range: up to twelve-bit color, with H D R and wide color gamut included. Adoption took the hardware. Netflix first streamed A V one to phones in two thousand and twenty, and to televisions the year after, once sets had decoders built in. As of December twenty twenty-six, Netflix and YouTube both stream A V one to supported devices, Netflix reporting about thirty percent of its viewing in A V one, and hardware decoding sits in current chips, from Apple's A seventeen Pro phone chip to N V I D I A's R T X forty series graphics cards, which encode it in hardware too. The pictures now travel small. What they mean is a labelling question."

---

Draft facts, for the record: every claim below is anchored to the
Wikipedia article named and, where the claim is a hard number, a
date, the efficiency figure, or an adoption claim, to the primary
source named beside it.

Origin and licence. Wikipedia, "AV1": AV1 (AOMedia Video 1) is "an
open, royalty-free video coding format initially designed for video
transmissions over the Internet", "developed as a successor to VP9
by the Alliance for Open Media (AOMedia), a consortium founded in
2015 that includes semiconductor firms, video on demand providers,
video content producers, software development companies and web
browser vendors" — the narration's member description ("streaming
services, browser makers, and chip companies") is that sentence in
plain words. AOMedia's own release of Mar 28, 2018 agrees: "Launched
in 2015, the Alliance for Open Media (AOMedia) was formed to define
and develop media technologies to address marketplace demand for an
open standard for video compression and delivery over the web", and
the codec was built "specifically for the internet video-era", for
"4K UHD or higher" video that "scales to any modern device at any
bandwidth" (AOMedia, AV1 Features page). Royalty-free is AOMedia's
stated design: the Features page headlines AV1 "developed under a
royalty-free patent policy", and the 2018 release calls the format
royalty-free throughout — the narration's "no licence fee" lines
state that policy as its makers present it. DISAGREEMENT, FLAGGED:
on founding members the two bases differ. Wikipedia's History
section names seven founding members — Amazon, Cisco, Google,
Intel, Microsoft, Mozilla, and Netflix — announced Sep 1, 2015.
AOMedia's Mar 28, 2018 release lists twelve names under "Founding
Members": Amazon, Apple, Arm, Cisco, Facebook, Google, IBM, Intel,
Microsoft, Mozilla, Netflix, and NVIDIA (Apple is elsewhere in the
Wikipedia article noted as having joined after the formation). The
narration therefore names no founding members at all, and no member
claim in it depends on either list.

Specification date. Wikipedia, "AV1", infobox and History: initial
release 28 March 2018; the Alliance "announced the release of the
AV1 bitstream specification on 28 March 2018, along with a
reference, software-based encoder and decoder", with a validated
version 1.0.0 following on 25 June 2018. AOMedia's release of the
same date is the primary source: "the public release of the
AOMedia Video Codec 1.0 (AV1) specification". The narration says
only that the specification "was released in two thousand and
eighteen", which both bases support.

Partitioning. Wikipedia, "AV1", Partitioning: superblocks "can
either be of size 128×128 or 64×64 pixels", divided by ten
partitioning patterns including T-shaped splits and horizontal or
vertical splits into four stripes of 4:1 and 1:4 aspect ratio, down
to 4×4. Primary: AOMedia's Algorithm Description — "The largest
coding block unit (LCU) applied in this codec is 128×128" with nine
split patterns beyond no-split — and Chen et al.: AV1 "increases
the largest size (referred to as superblock in VP9/AV1 parlance)
to start from 128×128" and "expands the partition-tree to a 10-way
structure", against VP9's 64×64 start. The narration's "up to one
hundred and twenty-eight by one hundred and twenty-eight" and its
T shapes and long thin strips are exactly these.

Intra prediction. Wikipedia, "AV1", Intra prediction: 8 main
directional modes, each with offsets of three degrees signalled
three above and three below the main angle, "resulting in a total
of 56 angles". Primary: AOMedia's Algorithm Description — the
nominal modes are the set used in VP9, "which includes 8 angles",
and "in total, there are 56 directional intra prediction modes".
The narration's "fifty-six directions, against eight in V P nine"
is that pair of numbers.

Motion tools. Warped motion: Wikipedia, "AV1", Prediction — the
Warped Motion and Global Motion tools recognise patterns "arising
from camera motion", with parameters for a whole frame or derived
locally per block. Primary: Chen et al. — global warped motion
handles camera motion with a frame-level affine model, local
warped motion derives an affine model per block; an affine model
is what follows a zoom or a rotation rather than a straight slide,
as the narration puts it. Overlapped block motion compensation:
Wikipedia — a block's prediction is extended to overlap its
neighbours "by 2 to 32 pixels, and blending the overlapping parts
together", to reduce visible boundaries along block borders.
Primary: Chen et al. — OBMC "can largely decrease prediction
errors near block edges by smoothly combining predictions created
from adjacent motion vectors". The narration names these two
motion tools only, as briefed.

Loop restoration. Wikipedia, "AV1", Filters: after the
Constrained Directional Enhancement Filter there is "the loop
restoration filter based on the Wiener filter and self-guided
restoration filters to remove blur artifacts due to block
processing". Primary: the AV1 specification's loop restoration
stage, as described in Chen et al. and Han et al. In-loop means the
restored frame is the reference later frames predict from — the
narration's "before the cleaned frame becomes a reference for the
next ones, so errors do not get copied forward".

Film grain synthesis. Wikipedia, "AV1", Filters: grain is
traditionally "very expensive to code" because of its randomness;
the tool "removes the grain component from the signal, analyzes
its non-random characteristics, and instead transmits only
descriptive parameters to the decoder, which adds back a
synthetic, pseudorandom noise signal that's shaped after the
original component". Primary: AOMedia's Algorithm Description —
at the encoder the film grain is removed as a denoising process,
its strength estimated, and "the denoised video and film grain
parameters are sent to decoder side" to synthesize the grain and
add it back; and Netflix Technology Blog, Jul 2025, on productising
exactly this at scale: grain stripped before encoding and
resynthesized at the decoder from parameters in the bitstream.
The narration's two-sentence version — strip, encode clean, carry
a small description, synthesize at decode — is those sources
without the parameter detail.

The efficiency figure. The narration attributes the figure, it
does not assert it: "its makers claim about thirty percent better
compression than V P nine and H two six five at the same quality".
AOMedia's AV1 Features page headlines "30% BETTER COMPRESSION —
uses less data while delivering 4k UHD video and beyond when
compared to alternatives", and its Mar 28, 2018 release states
"an average of 30 percent greater compression over competing
codecs according to independent member tests". Chen et al. put
the measured gain at "the majority of the 30% reduction in average
bitrate compared with the most performant libvpx VP9 encoder at
the same quality". VARIANCE, NOTED: the tests Wikipedia, "AV1",
Quality and efficiency, collects do not all land on thirty —
Netflix's 2017 tests found AV1 about 25% more efficient than VP9
(PSNR and VMAF, 720p); Facebook's 2018 tests found 34% higher
compression than libvpx-vp9; and a University of Waterloo 2020
study at 2160p, by mean opinion score, found bitrate savings of
9.5% against HEVC and 16.4% against VP9. That spread is why the
narration attributes the headline figure to its makers and adds
"the exact gain depends on the picture and the encoder".

Encoding cost at launch. AOMedia's 2018 release lists among the
release contents an "unoptimized, experimental software decoder
and encoder" — the narration's "the first encoder was an
unoptimized reference". Wikipedia, "AV1", History, quoting
Bitmovin's Martin Smole: while the format was being worked on
"the encoder was not targeted for production use and speed
optimizations were not prioritized", so "the early version of AV1
was orders of magnitude slower than existing HEVC encoders".
Facebook Engineering, Apr 10, 2018, measured the cost on 400 real
videos: the AV1 reference encoder ran roughly 660 times slower
than libvpx-vp9 in their test configuration. The narration keeps
only "far slower", which every one of these supports.

AVIF. Wikipedia, "AVIF": the AV1 Image File Format is "an open,
royalty-free file format specification for storing images or image
sequences compressed with AV1"; "an AVIF file is designed to be a
conformant HEIF file"; its feature list gives HDR (PQ or HLG
transfer functions and BT.2020 primaries, as part of BT.2100) and
wide color gamut alongside SDR, "both lossless and lossy
compression", "8-, 10-, and 12-bit color depths", film grain
synthesis, image sequences and animation, and alpha transparency.
Primary: the AVIF specification, v1.2.0 (AOMedia, Oct 16, 2025) —
the format "supports the storage of a subset of the syntax and
semantics of an AV1 bitstream in a [HEIF] file", "supports High
Dynamic Range (HDR) and Wide Color Gamut (WCG) images as well as
Standard Dynamic Range (SDR)", supports transparency through
auxiliary image items, and an AVIF file "is designed to be a
conformant [HEIF] file for both image items and image sequences".
The narration's "up to twelve-bit color, with H D R and wide
color gamut included" and its lossless-or-lossy and transparency
lines are that list, kept short. Adoption context the narration
does not use: Wikipedia, "AVIF", records AVIF as "supported by
all major web browsers since 2024", and gives the format's initial
release as v1.0.0, 19 February 2019; AOMedia's own AVIF page makes
the same web-format case. No browser percentage is spoken.

Adoption, date-stamped in the narration to December 2026.
Netflix: Wikipedia, "AV1", Adoption — Netflix "began using AV1 to
stream select titles on Android" on 5 February 2020, announced
streaming to TVs with AV1 decoders on 9 November 2021, and "in
December 2025 they reported that 30% of their streams use AV1".
Primary: Netflix Technology Blog — the Android launch of Feb 2020,
"Bringing AV1 Streaming to Netflix Members' TVs" (Nov 2021,
streaming enabled by certified hardware decoders in sets), and
"AV1 — Now Powering 30% of Netflix Streaming" (Dec 2025):
"Today, AV1 powers approximately 30% of all Netflix viewing,
making it our second most-used codec", a snapshot of Nov 13, 2025
data. The narration's "about thirty percent of its viewing" uses
Netflix's own wording (viewing, not streams). YouTube: Wikipedia,
"AV1", Adoption, records YouTube deploying AV1 from 2018 and
serving 8K in AV1 in 2020; primary: the Meta / YouTube / Vodafone
white paper (Sep 2025) states that the popular content providers
— Meta, Google/YouTube and Netflix — "already support AV1
streaming on their platforms", and that "over 75% of YouTube's
catalog (weighted by watch time) is available in AV1". The
narration claims only that YouTube streams AV1 to supported
devices, which both bases support. Hardware: Apple's Newsroom
release for iPhone 15 Pro (Sep 2023) — "A17 Pro includes a
dedicated AV1 decoder, enabling more efficient, high-quality
video experiences for streaming services" — and Wikipedia's
hardware table likewise lists the A17 Pro as hardware decode,
no hardware encode. NVIDIA's GeForce RTX 4080 specifications
list "AV1 Encode: Yes" and "AV1 Decode: Yes" for the RTX 40
series' eighth-generation NVENC; Wikipedia's hardware support
section covers the same generation. The narration names only
these two product lines, because these are the two with a vendor
source in hand. The closing two sentences are the episode's
editorial handoff, not factual claims: the pictures travelling
small is the block's own summary, and what they mean being "a
labelling question" points at the next topic without naming,
numbering, or describing any later episode or its mechanism.
None of the bit layouts, profile and level tables, test
configurations, or parameter detail above are in the spoken text
beyond what the narration itself states; they are bookkeeping
for production.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 57 to Episode 70; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 70 to Episode 72; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 72 to Episode 81; in-text references updated by topic. No teaching content, facts or hedges changed.
