# Episode 73 — What is BC7? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 as part of the
codec block commissioned with the sections refactor: nine new codec
episodes inside the 108-episode order.

Placement: Episode 73 in the Image Codecs section,
immediately after "What are Hardware Image Codecs?" (Episode 72) and
immediately before "What is RGBM?" (Episode 74). Nothing
in the narration depends on the number — references to other episodes
are by topic, never by position. The closing sentence hands off to
the video topic by subject only.

Continuity: Episode 72 ends by naming this format as the desktop
family's quality bet; this episode opens inside that promise and
spends the full 128 bits it inherited. It links forward to Episode
76 (BC6H) by topic: BC6H is BC7's HDR sibling in the same BPTC
family, covered later in this section, and is named only in the
closing beat as the family tie — its mechanism is not explained. Episode 21's half floats
stand behind the BC6H mention ("its endpoints half floats") without
being re-taught. Nothing later in the order is referenced as already
covered; the video-codec handoff names a topic, not an episode.

Spoken-text rules applied: plain speakable narration, series tone.
Letter acronyms are spaced for the TTS voice ("G P U", "H D R",
"B P T C"); BC7 is spoken "B C seven" and BC6H "B C six H" per the
series spoken forms. Numbers are written the way the narrator says
them ("one hundred and twenty-eight bits", "two thousand and nine");
the mode-by-mode bit allocations, partition tables and interpolation
weights live in the draft facts below, not in the spoken text.
Narration as drafted: 790 words, ≈5:20 at the series' measured pace.
Beat headers below are planning aids for this draft only — they
never reach the screen.

Sources the facts rest on: Microsoft Learn, "BC7 Format", "BC7
Format Mode Reference" and "Texture Block Compression in Direct3D
11" (the format's own specification documentation: block size, the
8 modes, per-mode subsets, partitions, endpoint precisions, rotation
and index-selector bits, the bit-accuracy requirement), with
Wikipedia, "S3 Texture Compression" (the BC-family article François
directed be used for this episode: BC6H/BC7 added in Direct3D 11,
BC7 as a much-enhanced BC3, 128 bits per block) as the secondary
base, and the Khronos EXT_texture_compression_bptc specification
for the BPTC name in OpenGL and Vulkan.

## Beat 1 — The Expensive End (clip: beat1.mp4)
"B C seven is what happens when the fixed block stops apologising. It arrived with Direct X eleven in two thousand and nine — Open G L and Vulkan know the same format as B P T C — and it spends a full one hundred and twenty-eight bits on a four-by-four tile: eight bits per texel. That is double the rate of B C one, and only four times smaller than the uncompressed thirty-two-bit texture. Nobody spends that much by accident. The older formats chased the smallest texture; B C seven chases the cleanest rebuild, at a rate a desktop G P U can afford. Microsoft calls it high-quality compression for R G B and R G B A data, and the specification is strict about the result: the decompression hardware must be bit accurate, returning exactly the colors the document describes, on every chip. An encoder can be clever or lazy, fast or slow — the decoded picture is defined to the last bit. What the encoder buys with its one hundred and twenty-eight bits is choice. The block that follows is not one scheme. It is a small toolbox, and the first tool is the mode."

## Beat 2 — Eight Modes, Eight Budgets (clip: beat2.mp4)
"Each block opens by declaring its mode — eight of them, written in the block's first bits — and the mode is a budget. It decides how the one hundred and twenty-eight bits are divided among endpoint colors, indices and everything else, and different blocks in the same texture can choose differently. Endpoints come first, and they are stored at a precision the older formats never had: four to seven bits per channel, mode by mode, with some modes adding a shared extra bit that lifts every component of an endpoint at once. Then each texel carries an index, two, three or four bits wide, choosing among four, eight or sixteen steps along the line between its endpoints. Wider indices draw a smoother gradient; narrower ones leave more bits for the endpoints themselves. There is no single right split. A soft sky wants many steps between two colors. A detailed face wants the colors themselves described precisely. So the format refuses to choose once: it offers eight budgets, block by block, and lets the encoder match the spend to the picture sixteen texels at a time. But one line, however well funded, still describes only one gradient — and real blocks contain edges."

## Beat 3 — Split the Block (clip: beat3.mp4)
"So B C seven lets a block split. In the partitioned modes, the sixteen texels are divided into two or three subsets — three at most — and every subset gets its own pair of endpoints and its own line of colors. A block that holds both a dark roof and a bright wall no longer averages them into one muddy gradient; each side of the edge is rebuilt from endpoints that belong to it. The split is not drawn freely. The encoder picks from fixed tables of partition shapes — sixteen patterns in one mode, sixty-four in most others — shapes the hardware already knows, so the block only stores which pattern, not the pattern itself. Partitions cost bits: more subsets mean more endpoints to describe, and fewer bits left for indices. The modes make that trade explicit. One mode funds three subsets with modest endpoints. Another funds two subsets with richer ones. A single-subset mode spends everything on one pair and the widest indices. It is the same one hundred and twenty-eight bits, argued over three ways: how many gradients, how precise, how smooth. What remains is the channel the older formats handled worst — alpha."

## Beat 4 — Alpha, and the Family (clip: beat4.mp4)
"Alpha gets three treatments, and the mode chooses among them. Some blocks spend nothing on it: alpha decodes as fully opaque, and every bit goes to color. Some interpolate alpha together with color, from the same endpoints, when transparency follows the picture. And some encode alpha separately, as its own scalar channel with its own endpoints and indices — with two rotation bits that swap which channel plays that separate role, so the odd channel out is handled, whichever it is. Put the toolbox together — eight modes, partitions, precise endpoints, honest alpha — and the result is the desktop quality standard for color textures: at eight bits per texel, an encoder lands close enough to the original that albedo maps in engines are stored this way by default. It has a sibling. B C six H, from the H D R color data story, is the B P T C family turned toward light itself, its endpoints half floats instead of fixed point. B C seven is the counterpart for the finished picture — color as the eye will see it. Everything so far has squeezed a still picture. Video has one more dimension to squeeze — and that is where video codecs come in."

---

Draft facts, for the record: BC7's frame (beat 1) is Microsoft
Learn, "BC7 Format": "a texture compression format used for
high-quality compression of RGB and RGBA data"; fixed block size of
16 bytes (128 bits) and fixed tile size of 4×4 texels, hence
128 ÷ 16 = 8 bits per texel; double BC1's 4 bits per texel and a
4:1 ratio against 32-bit RGBA source — the same 4:1 Wikipedia's
"S3 Texture Compression" comparison table lists for BC7. Microsoft
Learn, "Texture Block Compression in Direct3D 11", places BC7 at
minimum feature level Direct3D 11 (BC6H beside it, for three-channel
HDR half-float source); DirectX 11 shipped with Windows 7 on
October 22, 2009 — the narration's "two thousand and nine".
Wikipedia's BC-family coverage agrees: "BC6H and BC7 are added in
Direct3D 11" and BC7 "can be understood as a much-enhanced BC3". The
BPTC name is Khronos's: EXT_texture_compression_bptc states the
formats are "called BC7 and BC6H respectively in Microsoft's
DirectX API". Bit accuracy is Microsoft's own wording: "BC7
decompression hardware must be bit accurate; that is, the hardware
must return results that are identical to the results returned by
the decoder described in this document." (Wikipedia phrases the
BC6H/BC7 specification more loosely — "specified much more exactly,
with ranges of accepted deviation" — where it differs from
Microsoft's bit-accuracy requirement, the narration follows
Microsoft, the format's own documentation.)

Modes and budgets (beat 2): Microsoft Learn, "Texture Block
Compression in Direct3D 11" — "The BC7 format can select different
encoding modes for each 4x4 pixel block. A total of 8 different
encoding modes are available"; the mode is encoded in the least
significant bits of the block as zero or more 0 bits followed by a
1 ("BC7 Format"). Endpoint precision: the Direct3D 11 overview
table gives BC7 source resolution as three color channels of 4 to
7 bits per channel with 0 to 8 bits of alpha; the Mode Reference
shows where the range comes from — Mode 0 endpoints at 4 bits per
channel, Mode 2 at 5, Modes 1 and 7 at 6 (5 plus P-bit), Modes 3, 5
and 6 at 7 (Mode 6's 7 plus P-bit). The P-bit is the narration's
"shared extra bit": in the RGBP encoding the P-bit is a shared least
significant bit for every color component of an endpoint, specified
per endpoint or shared per subset depending on mode. Indices: "BC7
stores one palette index per texel" ("BC7 Format"); index precision
is 2, 3 or 4 bits by mode (Mode Reference), and "depending on the
block's index precision, each subset can have 4, 8 or 16 possible
colors" — the narration's four, eight or sixteen steps.

Partitions (beat 3): the Mode Reference, mode by mode — Mode 0:
3 subsets, 16 partitions; Mode 1: 2 subsets, 64 partitions; Mode 2:
3 subsets, 64 partitions; Mode 3: 2 subsets, 64 partitions; Mode 7:
2 subsets, 64 partitions; Modes 4, 5 and 6 are single-subset and
carry no partition bits. So a block holds at most 3 subsets, and
among the partitioned modes only Mode 0 uses a 16-entry table while
the rest use 64 — the narration's "sixteen patterns in one mode,
sixty-four in most others", and its three-way trade (Mode 0's three
subsets at 4-bit endpoints, Modes 1/3/7's two subsets at richer
endpoints, Mode 6's single subset with 4-bit indices) is read
straight off the same table.

Alpha and rotation (beat 4): the three treatments are the "BC7
Format" page's three block families verbatim in structure — blocks
without explicit alpha (endpoints RGB-only, alpha decoded as 1.0
for every texel); blocks with combined color and alpha (alpha
interpolated alongside color from the same endpoints); blocks with
separate color and alpha (an RGB vector and a scalar channel
encoded separately, each with its own indices). The separated modes
(4 and 5) carry the 2-bit component rotation: 00 no swap, 01 swap A
and R, 10 swap A and G, 11 swap A and B — the narration's "swap
which channel plays that separate role"; Mode 4 additionally has a
1-bit index selector choosing which channel set gets the 3-bit
indices (not narrated; bookkeeping only). The family tie is
Microsoft's own table: BC6H and BC7 are the two Direct3D 11
additions, BC6H for three-channel half-float HDR source, BC7 for
standard color with optional alpha — and Khronos groups both under
BPTC. One claim in beat 4 is a characterisation, not a specification
fact, and is flagged as such: that BC7 is "the desktop quality
standard for color textures" and the default for albedo in modern
engines. It rests on Microsoft's "high-quality compression… with
less artifacts" summary and on the owner's own brief for this
episode; no primary source states engine defaults, and the wording
is kept at that level. None of the mode tables, weights or bit
layouts above are in the spoken text beyond what the narration
itself states; they are bookkeeping for production.

Positional corrections (Dec 20, 2026, applying the cross-section
consistency pass): the placement note no longer puts this episode
"immediately before Video Codec Fundamentals (Episode 68)" —
RGBM (63), OpenEXR (64) and BC6H (65) intervene; it now reads
immediately before RGBM (63), and the combined "Image and Video
Codecs section" is corrected to Image Codecs. The continuity
note's "links back to Episode 67 (BC6H)… already covered" had
the direction wrong — BC6H comes AFTER this episode; it now
reads as a forward link to a topic covered later in the section.
The narration itself was not changed. No teaching content, facts
or hedges were changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 49 to Episode 62; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 62 to Episode 64; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 64 to Episode 73; in-text references updated by topic. No teaching content, facts or hedges changed.
