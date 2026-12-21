# Episode 70 — What is an Image Codec? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 as part of the
sections refactor: the first of the nine commissioned codec episodes.

Placement: Episode 70, opening the Image Codecs section
(Episodes 70–76). It follows "What are ICC Profiles?" (Episode 69,
the last of the Color in Software section) and is followed by
"What are TGA, JPEG and PNG?" (Episode 71). Nothing in the narration depends on the number —
the section is set up by topic, never by position.

Continuity: the episode is fundamentals only. It may name jay-peg and
P N G in passing as examples, but it teaches neither format's
mechanism — those belong to Episode 71. The perception material in
beat 3 builds on the color and perception episodes already covered
earlier in the flat order, and on the Y prime C b C r episodes
(Episodes 11–13), without re-teaching them. It does NOT explain
G P U texture compression or video compression: beats 4's closing
lines set up the codec block's order (stills first, then G P U
textures, then video — the video half is its own section, Episodes
77–82) by topic only, with no mechanism from any later episode.

Spoken-text rules applied: plain speakable narration, series tone.
Letter acronyms are spaced for the TTS voice ("H D R", "G P U");
JPEG is spoken "jay-peg" and PNG is spoken "P N G" where they are
named in passing. Numbers are written the way the narrator says
them. Narration as drafted: 789 words, ≈5:20 at the series' measured
pace. Beat headers below are planning aids for this draft only —
they never reach the screen.

Factual base (per the owner's direction, Dec 20, 2026): the
Wikipedia articles "Codec", "Image compression", "Lossy
compression" and "Lossless compression" (all fetched Dec 20, 2026),
with every hard specification number traced to the primary source
Wikipedia cites where practical. NOTE: there is no Wikipedia
article titled "Image codec" — searches return "Codec" and "Image
compression" instead, and those two are the articles used here.
Primary sources: ITU-T Recommendation T.81 (1992) / ISO/IEC
10918-1, the JPEG standard, whose baseline pipeline (blocks,
discrete cosine transform, quantization, entropy coding) is the
canonical worked example of the shared recipe in beat 4 — the same
pipeline Wikipedia's "Image compression" article summarises and
cites to T.81; the PNG Specification, W3C Recommendation 1 October
1996 (also RFC 2083), for lossless as exact recovery; RFC 1951
(DEFLATE), for entropy coding as a lossless step; and the series'
own earlier episodes for the perception claims in beat 3 (the eye's
greater sensitivity to brightness than to fine color detail,
already established in the color fundamentals and Y′CbCr
episodes, and stated in the same form in Wikipedia's "Lossy
compression": lossy schemes are designed on research into how
people perceive the data, and its transform-coding section gives
exactly beat 4's scheme — samples chopped into small segments,
transformed, quantized, then entropy coded).

## Beat 1 — What a Codec Is (clip: beat1.mp4)
"An image, stored plainly, is just numbers: a value for every pixel, red, green and blue, row after row. That is honest, and it is huge. A codec is the pair of programs that deals with that size. The encoder takes the plain numbers and rewrites them in a smaller form, following a fixed set of rules. The decoder follows the same rules backwards, and rebuilds a picture from the small form. Codec is simply coder and decoder said in one word. The rules matter more than either program. If two programs follow the same rules, they can talk to each other across decades and across machines, and the small form becomes a format other people can rely on. Everything in this section is a variation on that bargain: spend a little computation, save a great deal of storage and bandwidth. But the bargain comes in two very different kinds, and telling them apart is the first step. One kind promises you will get every number back, exactly as it went in. The other kind promises only that you will get a picture back that looks the same. Those are not the same promise at all."

## Beat 2 — Lossy and Lossless (clip: beat2.mp4)
"A lossless codec loses nothing. Decode its output, and you recover the original numbers, bit for bit, pixel for pixel, every time. That is the right promise for work you will edit again, where a changed value would be a changed fact. A lossy codec loses something on purpose. Decode its output, and you get numbers close to the original, but not equal to it, and the difference is gone for good: encode the decoded picture again, and you lose a little more. That sounds like a flaw, and used carelessly it is. But loss is also the whole source of its power. A lossless coder can only remove waste: patterns it can describe more briefly. A lossy coder can also remove information, and information is most of what a photograph is made of. So lossy files can be many times smaller than lossless ones for the same picture, at a cost you choose. Turn the quality up, keep more, pay more bytes. Turn it down, pay less, and at some point the damage steps into view. Every codec sits somewhere on that line, and its place on the line explains almost everything else about it."

## Beat 3 — Why Compression Works at All (clip: beat3.mp4)
"Compression works at all because a picture is not random. If every pixel were a fresh roll of the dice, no shorter description would exist, and no codec could help. Real pictures are full of redundancy. Neighbouring pixels are usually close in value: skies, walls and skin change slowly, and sharp edges are the exception, not the rule. That is spatial redundancy, the sameness inside one picture. There is statistical redundancy too: some values and patterns turn up far more often than others, so they can be given shorter codes, while rare ones pay full price. Lossless compression lives entirely on those two kinds of waste. Lossy compression adds a third lever: perception. You have already seen that the eye is not a measuring instrument. It is far more sensitive to brightness than to fine color detail, and to broad shapes than to fine texture. So a lossy coder can spend its bits where the eye is strict, and save its bits where the eye is forgiving, discarding detail the viewer was never going to see. Compression, in short, is not magic. It is a careful account of what a picture repeats, and what a viewer will miss."

## Beat 4 — The Shared Recipe (clip: beat4.mp4)
"Different codecs differ in detail, but most lossy image codecs follow one shared recipe, in four steps. First, split the picture into small blocks, and work on one block at a time, because sameness is strongest close up. Second, transform each block: rewrite its pixels as a set of coefficients, most of them describing broad, smooth change, and a few describing fine detail. A good transform packs the energy of a typical block into a handful of large coefficients, and leaves the rest near zero. Third, quantize: divide those coefficients by chosen step sizes and round. This is the lossy step, the one place information is deliberately thrown away, coarsely for fine detail, gently for the broad shapes. Fourth, entropy-code what remains: write the common values in short codes and the rare ones in longer codes, losing nothing at all. That last step is lossless, and it works because quantization left a stream full of zeros and repeated values to exploit. Hold on to that recipe. We will meet it in still pictures first, then in the compressed textures a G P U samples directly, and then in video, where the same ideas learn to use time as well."

---

Draft facts, for the record: Wikipedia base — "Codec" (a codec is
a hardware or software component that encodes or decodes a data
stream; "codec" is a portmanteau of coder/decoder; compression
codecs are classified primarily into lossy and lossless);
"Lossless compression" (lossless allows the original data to be
perfectly reconstructed, with no loss of information, and is
possible because most real-world data exhibits statistical
redundancy; its Historical legal issues section also documents the
Unisys LZW licensing that pushed developers from GIF to PNG);
"Lossy compression" (lossy uses inexact approximations and
partial data discarding; the amount of data reduction possible is
much higher than with lossless; generation loss — repeatedly
compressing and decompressing progressively loses quality; and,
verbatim in substance, its two basic schemes, of which the first
is: samples are "chopped into small segments, transformed into a
new basis space, and quantized. The resulting quantized values are
then entropy coded" — beat 4's recipe); "Image compression"
(image compression may be lossy or lossless; algorithms take
advantage of visual perception and the statistical properties of
image data; transform coding is the most commonly used lossy
method, followed by quantization and entropy coding; run-length
encoding is listed as a lossless method used in TGA, among others).
Primary-source trace: "codec" as coder + decoder is also the usage
of the compression standards cited here (T.81 speaks throughout of
the encoder and the decoder as the two halves of one coding
system), and the transform–quantize–entropy-code recipe is T.81's
baseline pipeline, which Wikipedia's "Image compression" cites to
T.81 (September 1992). No disagreement between the Wikipedia
articles and the primary sources was found on any claim the
narration makes; the one gap is titular — no "Image codec"
Wikipedia article exists, as noted in the header. Lossless meaning exact recovery is the
definition the PNG Specification (W3C Recommendation, 1 October
1996; RFC 2083) itself uses: PNG is specified for the "lossless
… storage of raster images", and a conforming decoder reproduces
the original pixel data exactly — the narration's "bit for bit,
pixel for pixel". The claim that repeated lossy re-encoding loses
a little more each time follows directly from quantization being
irreversible (see Episode 71's draft facts on T.81 quantization);
it is stated qualitatively, with no ratio claimed. No compression
ratio is given anywhere in the narration for any codec — "many
times smaller" for lossy versus lossless on photographs is the
qualitative claim the JPEG standard's own design (a lossy standard
for continuous-tone still images, T.81) rests on, and no number is
put on it. Spatial redundancy (neighbouring samples are usually
close) and statistical redundancy (unequal symbol frequencies
admit unequal code lengths) are the two premises of the baseline
pipeline in T.81 and of DEFLATE in RFC 1951, whose abstract defines
it as combining "the LZ77 algorithm and Huffman coding" — Huffman
coding being precisely the short-codes-for-common-values step of
beat 4. The perception claims in beat 3 (the eye is more sensitive
to brightness than to fine color detail, and to broad shape than
to fine detail) are not new claims for this episode: they are the
premises the series already established in the color fundamentals
and in Episodes 11–13 on Y′CbCr and chroma subsampling, restated
here only as the reason lossy coding can discard anything at all.
The four-step recipe in beat 4 (block split, transform, quantize,
entropy-code, with quantization as the lossy step and entropy
coding as a lossless step) is the baseline JPEG pipeline as
specified in T.81, generalised to the conceptual level the series
uses; the draft deliberately names no transform, block size or
table here, because those specifics are Episode 71's material.
None of the standard numbers or dates above are in the spoken
text beyond what the narration itself states; they are bookkeeping
for production.

Positional corrections (Dec 20, 2026, applying the cross-section
consistency pass): the placement note no longer claims this
episode "follows BC6H (Episode 67, the last of the H D R block)"
— BC6H is Episode 67, the last of this episode's own Image
Codecs section; Episode 61 OPENS that section, preceded by ICC
Profiles (Episode 60). The combined "Image and Video Codecs
section (Episodes 61–73)" is corrected to the separate Image
Codecs section (61–67) here and in the continuity note's
description of beat 4's roadmap. No teaching content, facts or
hedges were changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 46 to Episode 59; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 59 to Episode 61; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 61 to Episode 70; in-text references updated by topic. No teaching content, facts or hedges changed.
