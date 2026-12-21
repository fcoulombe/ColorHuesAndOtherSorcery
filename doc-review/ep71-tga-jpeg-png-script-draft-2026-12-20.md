# Episode 71 — What are TGA, JPEG and PNG? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 as part of the
sections refactor: the second of the nine commissioned codec episodes.

Placement: Episode 71, in the Image Codecs section
(Episodes 70–76), immediately after "What is an Image Codec?"
(Episode 70) and before the G P U texture episodes that follow in
the section. Nothing in the narration depends on the number — the
formats are introduced by name and topic, never by position.

Continuity: the episode applies Episode 70's shared recipe (blocks,
transform, quantize, entropy-code) to jay-peg explicitly, and its
lossless counterpart (prediction plus entropy coding, with no
quantization) to P N G. Chroma subsampling is NOT re-taught: beat 2
names it in one sentence and points back, in topic terms only, to
the Y prime C b C r episodes (Episodes 11–13), where subsampling
was already covered. It does NOT explain any G P U texture format
or any video codec — those are later episodes in the section, and
none is named or forward-referenced here.

Spoken-text rules applied: plain speakable narration, series tone.
Letter acronyms are spaced for the TTS voice ("D C T", "P N G",
"R F C"); JPEG is spoken "jay-peg"; TGA is spoken as the word
"Targa"; ACES and S-M-P-T-E do not occur. Y′CbCr appears with the
prime (′) in display text in this draft's notes; in the spoken text
it is rendered "Y prime C b C r". Numbers are written the way the
narrator says them ("nineteen eighty-four", "nineteen ninety-two",
"one hundred and twenty-eight"). Narration as drafted: 791 words,
≈5:21 at the series' measured pace. Beat headers below are
planning aids for this draft only — they never reach the screen.

Factual base (per the owner's direction, Dec 20, 2026): the
Wikipedia articles "Truevision TGA", "JPEG" and "PNG" (all fetched
Dec 20, 2026), with every hard specification number traced to the
primary source Wikipedia cites where practical — both are named
for each format below and in the Draft facts. Primary sources:
Truevision TGA File Format Specification, Version 2.0 (1989;
Technical Manual Version 2.2, January 1991), the format's own
specification, which specifies the packet-based run-length
encoding (Wikipedia's "Truevision TGA" cites this same PDF as its
reference 3 for the technical details); ITU-T Recommendation
T.81 (09/1992), identical in substance to ISO/IEC 10918-1, the
JPEG standard (8×8 blocks, discrete cosine transform, quantization
tables, zigzag sequence, entropy coding — Wikipedia's "JPEG"
infobox and standard table cite T.81 / ISO/IEC 10918-1:1994 the
same way); the PNG Specification, W3C Recommendation 1 October
1996, also published as RFC 2083 (per-scanline filtering, full
alpha channel, patent-free replacement for GIF — Wikipedia's "PNG"
cites the W3C specification for the filtering chapter); and
RFC 1951, the DEFLATE specification (LZ77 plus Huffman coding).
TWO DISAGREEMENTS between Wikipedia and a primary source are
recorded in the Draft facts and were NOT silently resolved: the
1984 attribution of TGA (AT&T EPICenter in Wikipedia, Truevision
in the TGA specification itself — the narration now names neither
as definer), and the RFC 2083 publication month (Wikipedia's PNG
article gives both January and March 1997 in different places;
RFC 2083 itself is dated March 1997 — the narration gives no
month for it).

## Beat 1 — Targa, Simplicity Itself (clip: beat1.mp4)
"Start with the simplest of the three: Targa. The format was defined in nineteen eighty-four, for video boards among the first that could show true color on a personal computer. A Targa file is barely a format at all. It opens with a short, fixed header that says how wide and how tall the picture is, and how many bits each pixel carries. Then come the pixels themselves, in order. That is nearly all of it. There is one optional trick: run-length encoding, done in packets. Each packet begins with a count. Either the pixels that follow are stored literally, one after another, or a single pixel value follows and is repeated, up to one hundred and twenty-eight times. Flat color compresses well that way; a photograph barely shrinks at all, and Targa does not pretend otherwise. And yet it never went away. Graphics pipelines still read and write it constantly, for one plain reason: it is trivial to do so. There is no tangled state to track, no tables to build, and a correct reader or writer is an afternoon's work. When a tool needs a picture on disk and nothing more, simple wins."

## Beat 2 — JPEG, the Lossy Standard (clip: beat2.mp4)
"Jay-peg is the opposite bargain: a real compression standard, built for photographs. It arrived in nineteen ninety-two, as Recommendation T eighty-one from the I T U, and in the I S O numbering as standard ten thousand, nine hundred and eighteen. Baseline jay-peg works the shared recipe from the last episode. The picture is first written as brightness plus two color-difference channels, and the color channels are usually subsampled, stored at lower resolution — the same trade the Y prime C b C r episodes covered, so we will not teach it again. Then each channel is cut into blocks of eight by eight pixels, and each block goes through the discrete cosine transform, the D C T. Its sixty-four pixels become sixty-four coefficients: one for the block's average, the rest for ever finer patterns. Next, quantization, the lossy step: each coefficient is divided by its entry in a quantization table and rounded, with large steps for fine detail, so most of those coefficients become zero. The survivors are read in a zigzag, from broad to fine, so the zeros gather together, and entropy coding packs them losslessly. Decode, and you get a close picture, never the exact one."

## Beat 3 — PNG, the Lossless Answer (clip: beat3.mp4)
"P N G was built to make the opposite promise, for a legal reason. G I F, the web's picture format, used an algorithm called L Z W, and at the end of nineteen ninety-four Unisys announced that software using it must pay royalties on its patent. Within weeks, developers were designing a replacement nobody could charge for. P N G, Portable Network Graphics, became a Recommendation of the World Wide Web Consortium on the first of October, nineteen ninety-six, and was published as R F C two thousand and eighty-three. It never loses a pixel. Its method has two stages. First, each scanline is filtered: the encoder chooses, line by line, one of five ways to predict each byte from pixels already seen, and stores only the difference, which turns smooth areas into small numbers and zeros. Second, those differences are compressed with Deflate, specified in R F C one thousand, nine hundred and fifty-one: L Z seventy-seven, which replaces a repeated stretch of bytes with a pointer back to its earlier occurrence, then Huffman coding gives frequent values short codes. P N G carries a full alpha channel: an opacity value for every pixel, beside the color."

## Beat 4 — Three Formats, Three Promises (clip: beat4.mp4)
"Three formats, three answers to the same question: what may a picture file throw away? Targa throws away almost nothing, and asks almost nothing in return: a header, the pixels, and, if you like, a simple run-length trick. It is the format you choose when the file is a working step inside a pipeline, and reading it must never be the hard part. Jay-peg throws away information the eye is least likely to miss, guided by its quantization tables, and in return it makes photographs small enough to store by the thousand and send across slow links. Its damage is real, though: sharp edges, flat color and text are exactly where its blocks and rounding show, and no decoder can restore what quantization removed. P N G throws away nothing. Filtering and Deflate remove only waste, never information, so the decoded picture matches the original pixel for pixel, which is why it suits graphics, screenshots and anything with an alpha channel to keep honest. Its price is size: on a photograph it cannot approach jay-peg, because it has refused the one lever that makes photographs small. Each answer is right for the job it was built to do."

---

Draft facts, for the record: TGA — Wikipedia "Truevision TGA":
the format is "often referred to as TARGA", the native format of
the TARGA and VISTA boards, "the first graphic cards for IBM PC
compatibles to support high color or true color display"; image
data "may be stored raw, or optionally, a lossless RLE compression
similar to PackBits can be employed", which "performs poorly for
typical photographic images, but works acceptably well for simpler
images"; and "the TGA file format's simpler nature and portability
… is the main reason for its widespread adoption and its continued
success … to this day" — beats 1 and 4 in substance. DISAGREEMENT,
flagged not resolved: Wikipedia's History section says the format
"was originally defined and specified by AT&T EPICenter with
feedback from Island Graphics Inc in 1984", created by Brad Pillow
and Bryan Hunt of EPICenter, and that what became Truevision was
a leveraged employee buyout from AT&T in 1987; the primary source,
the Truevision TGA File Format Specification, Version 2.0
(copyright 1989–1991, Truevision, Inc.), states in its own history
that "Truevision defined the TGA file format in 1984 for use with
its first videographics products" (the TARGA and VISTA boards).
The narration therefore says only that the format "was defined in
nineteen eighty-four", naming no definer. A second, smaller
discrepancy inside Wikipedia's own article (its "Specification
discrepancies" section): the older specification in the Truevision
Technical Guide says RLE packets may cross scan lines, while
page 24 of the v2.0 specification says they should never do so;
the narration makes no scan-line claim, so nothing turns on it. The file opens with a fixed 18-byte header
carrying, among other fields, the image width, height and pixel
depth — the narration's "short, fixed header". Its run-length
encoding (image types 9, 10 and 11) is packet-based exactly as
narrated: each packet opens with a one-byte header whose high bit
selects a run-length packet (one pixel value, repeated) over a raw
packet (literal pixels), and whose low seven bits hold the count
minus one, so a packet covers 1 to 128 pixels. TGA compression is
lossless, and the narration claims no ratio for it. JPEG — ITU-T
Recommendation T.81, "Digital compression and coding of
continuous-tone still images", approved September 1992 (catalogued
09/1992); the identical core standard is ISO/IEC 10918-1 (the ISO
edition was published in 1994 — the narration dates the standard's
arrival to 1992, which is the T.81 approval, and the draft facts
record the distinction). T.81's baseline process is as narrated:
each component is divided into 8×8 blocks; the forward discrete
cosine transform produces 64 coefficients per block, one DC
coefficient (the block average) and 63 AC coefficients; each
coefficient is quantized by dividing by the corresponding entry
of a quantization table and rounding — T.81 specifies no default
tables, and this rounding is the baseline process's lossy step;
the quantized AC coefficients are then read in the standard's
zigzag sequence and entropy-coded (Huffman coding in the baseline
process). Wikipedia "JPEG" states the same pipeline (color space
conversion, downsampling, block splitting, DCT, quantization —
"this rounding operation is the only lossy operation in the whole
process (other than chroma subsampling)" — and entropy coding via
zigzag order, run-length encoding and Huffman coding), cites the
same T.81 / ISO/IEC 10918-1, gives the initial release as
18 September 1992, and notes the standard specifies the codec, not
the file format that contains it (JFIF and Exif do that) — a
distinction the narration does not need, since it calls jay-peg a
compression standard throughout. Wikipedia also states JPEG
"typically achieves 10:1 compression"; the narration deliberately
states no ratio, in line with Episode 70. Baseline encoders commonly convert to Y′CbCr and
subsample the chroma components (4:2:0 is the common case); the
narration says only "usually subsampled" and defers the mechanism
to Episodes 11–13, as directed. PNG — Wikipedia "PNG": initial release
1 October 1996; developed as "an improved, non-patented replacement
for the Graphics Interchange Format (GIF)"; a two-stage compression
process, "pre-compression: filtering (prediction)" then
"compression: DEFLATE", DEFLATE being "a non-patented lossless data
compression algorithm involving a combination of LZ77 and Huffman
coding"; five filter types for filter method 0, each predicting
each byte from the pixel to the left, the pixel above, and the
pixel above-left, encoding the difference, with the filter type
for a scanline prepended to that scanline; and, in its comparison
with JPEG, that JPEG produces smaller files for photographic
images while PNG is lossless and produces visual-artefact-free
results around high-contrast areas — beat 4 in substance. The
primary sources agree: the PNG Specification became a W3C
Recommendation on 1 October 1996 and was published as RFC 2083
in 1997; RFC 2083 describes PNG in its own words as providing
"a patent-free replacement for GIF". DISAGREEMENT on a date,
flagged not resolved: Wikipedia's PNG History section says the
specification was released "later as RFC 2083 on 15 January 1997",
while the same article's lead says PNG "was published as an
informational RFC 2083 in March 1997", and RFC 2083 itself is
dated March 1997; the narration gives no month. One further
Wikipedia note, not a disagreement: Wikipedia gives PNG's official
pronunciation as "ping" (colloquially "pee-en-jee"); the series'
spoken form "P N G" is the owner's TTS rule and is a delivery
choice, not a factual claim. The motive is documented in
the format's history: on 28 December 1994 CompuServe and Unisys
announced licensing terms for the LZW algorithm used in GIF, LZW
being covered by Unisys's patent (US 4,558,302), and design work
on the replacement began within days (first draft posted 4 January
1995). Filtering is as narrated: the PNG Specification (Chapter 6,
Filter Algorithms) defines filter method 0 with five filter types
(None, Sub, Up, Average, Paeth), chosen per scanline, each
scanline in the filtered stream being preceded by a one-byte
filter-type code; the filters are predictors over previously seen
bytes/pixels, and filtering itself is lossless and exactly
reversible. Compression is DEFLATE in a zlib stream: RFC 1951's
abstract defines DEFLATE as a lossless format that "compresses
data using a combination of the LZ77 algorithm and Huffman
coding", LZ77 replacing duplicated strings with (length, backward
distance) pointers — the narration's "short pointer back to its
earlier occurrence". PNG's alpha is specified in the same W3C
specification, which lists a "full alpha channel" among the
format's features, up to 16 bits per channel in the format's
deepest color types; the narration claims only a per-pixel
opacity value. Beat 4's comparative claims (JPEG artefacts show
first at sharp edges and flat areas, PNG files are larger than
JPEG on photographs) are qualitative consequences of the two
mechanisms as specified — blockwise quantization in T.81, and
PNG's refusal of any lossy step in its specification — and no
ratio or size figure is stated for either. None of the byte
layouts, patent numbers or dates above are in the spoken text
beyond what the narration itself states; they are bookkeeping
for production.

Positional correction (Dec 20, 2026, applying the cross-section
consistency pass): the placement note's combined "Image and
Video Codecs section (Episodes 61–73)" is corrected to the
separate Image Codecs section (Episodes 61–67). Nothing else
was changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 47 to Episode 60; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 60 to Episode 62; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 62 to Episode 71; in-text references updated by topic. No teaching content, facts or hedges changed.
