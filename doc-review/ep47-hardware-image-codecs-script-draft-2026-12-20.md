# Episode 72 — What are Hardware Image Codecs? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 as part of the
codec block commissioned with the sections refactor: nine new codec
episodes inside the 108-episode order.

Placement: Episode 72 in the Image Codecs section,
immediately after "TGA / JPEG / PNG" (Episode 71) and immediately
before "What is BC7?" (Episode 73). Nothing in the narration depends
on the number — references to other episodes are by topic, never by
position.

Continuity: Episode 71 owns the file formats (JPEG, PNG, TGA) and
their whole-picture decode; this episode takes exactly one step from
them — why a texture cannot be decoded that way — and spends the rest
of its time on the GPU answer. It links back to Episode 21 (HDR Color
Data) by topic for the bandwidth bill that makes staying compressed
worthwhile. It names BC7 only in the closing sentence, as the topic
handoff; BC7's modes and partitions are Episode 73's material and are
not touched here. BC6H is not named at all — it is Episode 76's
episode, and this one does not need it.

Spoken-text rules applied: plain speakable narration, series tone.
Letter acronyms are spaced for the TTS voice ("G P U", "C P U",
"H D R", "D X T", "A S T C"); JPEG is written "jay-peg" per the
series pronunciation rule; ACES-style word acronyms do not arise.
Numbers are written the way the narrator says them ("sixty-four
bits", "zero point eight nine"); the exact bit arithmetic, ratios
against each source format and the specification tables live in the
draft facts below, not in the spoken text. Narration as drafted:
770 words, ≈5:12 at the series' measured pace. Beat headers below
are planning aids for this draft only — they never reach the screen.

Sources the facts rest on: Wikipedia, "S3 Texture Compression" and
"Adaptive Scalable Texture Compression" (the factual base François
directed be used for this episode), traced for every hard number to
the primary sources: Microsoft Learn, "Block Compression (Direct3D
10)" and "Texture Block Compression in Direct3D 11" (BC1–BC5 block
sizes, endpoint layouts, DXT equivalences); Arm, "Adaptive Scalable
Texture Compression User Guide" 102162 (ASTC footprints and bit
rates, Arm/AMD origin); Khronos Group, OpenGL ES 3.2 announcement
and ASTC extension material (ASTC core in OpenGL ES 3.2, a standard
optional feature in Vulkan).

## Beat 1 — A Texture Cannot Wait (clip: beat1.mp4)
"Every picture format so far was a file format. A jay-peg or a P N G sits on disk, and before the G P U can use it, the C P U decodes the whole picture, start to finish, into plain texels. That works because a file is read once, in order. A texture is not read that way. A shader asks for a texel now — any texel, chosen by perspective and motion, with thousands of shaders asking at once, and filtering needs the neighbours too. Nobody knows which texel comes next, and nobody can wait for a whole picture to decode first. So the G P U refuses the deal the file formats offer. Its own image codecs run the other way: the texture never gets decoded into memory at all. It stays compressed on the card, and the texture hardware decodes just the piece it touches, at the moment it touches it, before filtering ever sees it. Compression stops being something you undo before the real work. It becomes the form the texture lives in — and the savings are paid out in memory and in bandwidth, the bill the half-float episode counted, every single frame."

## Beat 2 — Small Blocks, One Fixed Rate (clip: beat2.mp4)
"That one demand — any texel, right now — dictates the whole design. Cut the picture into small blocks, four texels by four, and compress every block on its own, with no help from its neighbours. Then give every block exactly the same number of bits, whether it holds a flat sky or a face. A fixed size is what buys random access: the hardware finds any block with simple arithmetic, the same way you find a seat in a numbered row, and decodes that block alone. Nothing else is touched. There is no stream to rewind, no history to rebuild, no dependence on what was sampled a moment ago. The price is honesty about quality: a hard block cannot borrow bits from an easy one, so the rate never adapts to the picture. Every block pays the same, and the rate is set before a single texel is seen. What the format designer controls is how those fixed bits are spent inside the block — and the oldest answer is still the shape of the whole family. It stores almost nothing, and rebuilds the rest by mixing."

## Beat 3 — Two Endpoints and a Code (clip: beat3.mp4)
"The D X T formats — B C one to B C three in Direct X, born as S three texture compression — spend their bits like this. Take B C one: sixty-four bits for the whole four-by-four block. Two endpoint colors are stored outright, at sixteen bits each, five for red, six for green, five for blue. The other sixteen texels are not stored at all. Each one gets a two-bit code that picks a point on the line between the two endpoints — an endpoint itself, or one of two blends in between. Four colors, rebuilt from two, for sixteen texels: four bits per texel, half a byte, eight times smaller than the thirty-two-bit texture it replaces. Need alpha, and B C two and B C three double the block to one hundred and twenty-eight bits and spend the extra on transparency. The same trick then turns sideways: B C four compresses a single channel, and B C five two channels, each with its own pair of endpoints and its own codes — the shape that made normal maps cheap. One line, two endpoints, a code per texel. Everything after is refinement."

## Beat 4 — The Rate Becomes a Dial (clip: beat4.mp4)
"A S T C, developed by Arm and A M D and adopted by Khronos, asks what happens if the block stops being four by four. The block still costs exactly one hundred and twenty-eight bits — that never changes. What changes is how many texels those bits must cover. The footprint is a choice: four by four at the tight end, stretching through rectangles and squares all the way to twelve by twelve. Same bits, more texels, lower rate. At four by four the rate is eight bits per texel. At twelve by twelve it falls to zero point eight nine — under one bit per texel, from the same one hundred and twenty-eight bits. The rate stops being a property of the format and becomes a dial turned per texture: fine steps in between, one decoder. It is the mobile world's answer — core in Open G L E S three point two, a standard optional feature in Vulkan — where bandwidth is scarcest. The desktop B C family made the opposite bet: keep the block at four by four, and spend the full one hundred and twenty-eight bits on quality. And that is where B C seven comes in."

---

Draft facts, for the record: the file-format contrast in beat 1 is
Episode 71's own ground (JPEG and PNG are decoded whole before use);
the hardware side is stated in Microsoft Learn, "Block Compression
(Direct3D 10)": block compression stores the texture compressed, the
hardware automatically decodes it, and "there is no performance
penalty for using compressed textures" — the narration's "decodes
just the piece it touches, before filtering" matches the BC7 page's
ordering ("The BC7 decoder performs decompression before texture
filtering is applied", Microsoft Learn, "BC7 Format"), which holds
across the BC family. The Ep21 bandwidth link is continuity, not a
new claim: Episode 21 already priced an uncompressed frame and its
per-frame sampling bill.

BC1 arithmetic (beat 3): Microsoft Learn (Direct3D 10 block
compression) — BC1 works on 4×4 blocks, stores 2 reference colors
and 16 2-bit indices, reduces 48 bytes (16 texels × 3 components ×
1 byte, its stated largest case) to 8 bytes; endpoints are 5:6:5
(5 bits red, 6 green, 5 blue). Wikipedia, "S3 Texture Compression",
agrees exactly: DXT1/BC1 stores 16 input pixels in 64 bits — two
16-bit RGB 5:6:5 values and a 4×4 two-bit lookup table — and the two
interior colors are the ⅓ and ⅔ blends, as narrated. 64 bits ÷ 16
texels = 4 bits per texel = 0.5 bytes per texel. Ratios: 8:1 against
a 32-bit RGBA texture (the narration's "eight times smaller than the
thirty-two-bit texture"); Wikipedia's comparison table quotes BC1
at 6:1 because it measures against a 24-bit RGB source — both are
correct against their stated source, and the narration names its
source format so the two cannot be confused. DXT naming: Microsoft
Learn's Direct3D 11 table gives BC1 = D3DFMT_DXT1, BC2 = DXT2/DXT3,
BC3 = DXT4/DXT5; Wikipedia traces the family to S3 Graphics (Savage
3D, 1998) — the narration's "born as S three texture compression",
spoken for S3TC. BC2 and BC3 are 16 bytes (128 bits) per block
(Microsoft's table), BC2 adding explicit 4-bit alpha and BC3
interpolated alpha (Wikipedia: DXT2/3 carry 64 bits of 4-bit alpha
data; DXT4/5 carry two 8-bit alpha values and a 3-bit lookup).
BC4/BC5: added in Direct3D 10 (Wikipedia and Microsoft agree); BC4
is one 8-bit channel in 8 bytes per block, BC5 two 8-bit channels in
16 bytes, each channel coded as two reference values plus 3-bit
indices (Microsoft, Direct3D 10 page, BC4/BC5 sections); Wikipedia
notes BC5's canonical use as tangent-space normal maps — the
narration's "the shape that made normal maps cheap".

ASTC (beat 4): Wikipedia, "Adaptive Scalable Texture Compression" —
developed by Jørn Nystad et al. of ARM Ltd. and AMD, adopted by the
Khronos Group on 6 August 2012; fixed 128-bit blocks with variable
2D footprints from 4×4 to 12×12 texels and bit rates from 8.00 bits
per texel down to 0.89, with the full intermediate table (5×4 6.40,
5×5 5.12, 6×5 4.27, 6×6 3.56, 8×5 3.20, 8×6 2.67, 10×5 2.56, 10×6
2.13, 8×8 2.00, 10×8 1.60, 10×10 1.28, 12×10 1.07). Arm's ASTC User
Guide 102162 states the same endpoints and the same arithmetic —
128 ÷ (4×4) = 8 bpt, 128 ÷ (12×12) = 0.89 bpt — so Wikipedia and
the primary source agree to the digit. API status: the ASTC LDR
profile is mandatory in OpenGL ES 3.2 (Khronos's OpenGL ES 3.2
announcement lists "ASTC compression to reduce the memory footprint
and bandwidth used to process textures" among its core additions)
and a standardized optional feature in Vulkan (Arm/ASTC format
overview, hosted with the Khronos astc-encoder documentation) — the
narration's "core in Open G L E S three point two, a standard
optional feature in Vulkan". ASTC's 3D footprints, dual-plane mode
and HDR profile exist but are deliberately not narrated: they are
not needed for the rate-as-a-dial point and would front-load detail
the series does not return to. None of the specification tables,
dates or division arithmetic above are in the spoken text beyond
what the narration itself states; they are bookkeeping for
production.

Positional correction (Dec 20, 2026, applying the cross-section
consistency pass): the placement note's combined "Image and
Video Codecs section" is corrected to the Image Codecs section.
Nothing else was changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 48 to Episode 61; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 61 to Episode 63; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 63 to Episode 72; in-text references updated by topic. No teaching content, facts or hedges changed.
