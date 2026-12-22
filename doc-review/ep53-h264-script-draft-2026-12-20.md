# Episode 78 — What is H.264? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 as one of the
nine true codec episodes commissioned the same day (series grows to
108 episodes).

Placement: Episode 78 in the new 108-episode flat order, in the Video Codecs section, immediately after Episode 77 (Video Codec
Fundamentals) and before Episode 79 (H.265). Episode 77 laid out the
shared machinery — I, P and B frames, motion estimation and
compensation, the residual, the group of pictures — in codec-agnostic
terms; this episode names the standard that sharpened every one of
those steps, and is free to use its specifics. It stays at the
conceptual level the brief set: no transform sizes, no level tables,
no encoder settings.

Continuity: the episode may assume Episodes 70–77 (still codecs,
BC7, the H D R formats RGBM, OpenEXR and BC6H, video fundamentals)
and the whole earlier color run. It does
NOT explain H.265, VP9 or AV1 — they keep their own episodes — and
it does not explain CICP: the single closing sentence notes only
that H.264 streams carry color labels, as a topic handoff to the
later CICP episode, with no mechanism stated. Nothing later in the
flat order is referenced as already covered.

Spoken-text rules applied: plain speakable narration, series tone.
H.264 is spoken "H two six four" throughout; MPEG is written
"em-peg"; letter acronyms are spaced for the TTS voice ("A V C",
"I T U", "I S O", "I E C"); CABAC is written "C A B A C" and CAVLC
"C A V L C", as spelled-letter acronyms. Numbers are written the
way the narrator says them ("two thousand and three", "fourteen
thousand, four hundred and ninety-six"). Adoption claims are kept
general and date-stamped ("as of December two thousand and
twenty-six") rather than tied to any single survey figure — see
Draft facts. Narration as drafted: 778 words. Beat headers below
are planning aids for this draft only — they never reach the
screen.

Primary sources the facts rest on: Wikipedia, "Advanced Video
Coding" — the factual base for the narration, per the owner's
direction of Dec 20, 2026 — traced for every hard number and date
to the primary sources: ITU-T Recommendation H.264 (the standard
itself; its published summary records the 1st edition approved
2003-05 and the 2nd edition, 2005-03, adding the High profiles);
the ITU-T Joint Video Team page (JVT formed 2001; "the first
version of the standard was completed in May 2003"); Gary J.
Sullivan, "The road to advanced video coding", ITU News, 2006
(the halving-the-bit-rate goal and its confirmation); Ohm and
Sullivan, "MPEG-4 Advanced Video Coding", MPEG document N7314,
July 2005, on the MPEG site (the tool list and profile definitions);
and Wiegand, Sullivan, Bjøntegaard and Luthra, "Overview of the
H.264/AVC Video Coding Standard", IEEE TCSVT, July 2003. Where
Wikipedia and a primary source disagree, the primary source governs
and the disagreement is flagged in Draft facts and in the report
back.

## Beat 1 — One Standard, Two Names (clip: beat1.mp4)
"H two six four goes by more names than any codec in this series. To the broadcast world it is H two six four, a Recommendation of the I T U, the International Telecommunication Union. To the em-peg world it is em-peg four A V C — Advanced Video Coding — part ten of the em-peg four suite, standard fourteen thousand, four hundred and ninety-six, part ten, from I S O and I E C. They are not two similar codecs. They are one text with two covers, written by one team: the Joint Video Team, formed in two thousand and one when the I T U's video experts and em-peg sat down together. Their brief was blunt — take the video coding of the day, em-peg two, and halve the bit rate it needed for the same picture quality. In May two thousand and three, after a year and a half, the first version of the standard was complete. What they shipped was not a tweak to em-peg two. It was a sharpening of every step the last episode laid out: guess the picture, send the difference, pack the result. H two six four guesses better, at every step."

## Beat 2 — Sharper Predictions Everywhere (clip: beat2.mp4)
"Start with motion. Older codecs predicted movement in one fixed block size; H two six four lets the encoder carve each block to fit what is moving — one large block for a slow pan across a flat wall, a cluster of small ones around hands, lips, and edges, where the motion is detailed. A better fit means a smaller leftover. Then, prediction inside the frame itself. Earlier in-frame prediction was crude — em-peg two predicted little more than a block's average from the block before it. H two six four predicts each block from the pixels above and to the left of it — neighbours the decoder has rebuilt — extends an edge, continues a gradient, and only then codes what the prediction missed. And prediction between frames reaches further: where em-peg two's P frames looked back at a single earlier picture, H two six four keeps several decoded frames and lets each block choose the one that matches it — the frame from before the occlusion, not just the frame before. More candidates, finer blocks, predictions from inside and outside the frame: each tool alone is modest. Together they shrink the residual before anything else has to work."

## Beat 3 — Two Entropy Coders, a Menu of Profiles (clip: beat3.mp4)
"After prediction and transform, everything left — motion vectors, coefficients, decisions — still has to be written as bits, and here H two six four offers two packers. C A V L C, context-adaptive variable-length coding, assigns code words from tables that adapt to what neighbouring blocks just did; it is the simpler, lighter of the two. C A B A C, context-adaptive binary arithmetic coding, goes further: it turns each symbol into a binary stream and squeezes it with an arithmetic coder whose probabilities keep learning from context. C A B A C packs tighter; it also asks more of the decoder, which is why the standard does not force it on everyone. Instead, the standard is sliced into profiles — named subsets of its tools, so a decoder only has to implement what its job needs. Baseline, there from the first version, is the lean set for low-cost and conversational video, and leaves C A B A C out. Main adds bidirectional frames and C A B A C. And High, added by an early extension, brought the widest tool set of the three — the profile that broadcast television and Blu-ray settled on."

## Beat 4 — Half the Bits, and Everywhere (clip: beat4.mp4)
"Did it work? The joint team's own reports say the goal was met: savings of fifty percent or more against em-peg two at the same quality — the same picture for roughly half the bits, or, turned around, twice the programming down the same channel. Broadcasters, disc makers, and streaming services all did the arithmetic, and for the next two decades H two six four became the safe default of moving pictures: a mandatory format on Blu-ray, the codec broadcast systems adopted for high-definition television, and the one streaming, phones, cameras, and browsers could all be trusted to play. Newer codecs have since beaten it on efficiency, but as of December two thousand and twenty-six it remains the closest thing video has to a universal language: encode once, and almost anything, anywhere, will decode it. One thread is left hanging, though. An H two six four stream carries more than pictures: it also carries the color labels that say how those pictures are meant to be read — the labels a later episode takes apart under the name C I C P."

---

Draft facts, for the record: names and identity — Wikipedia,
"Advanced Video Coding": "Advanced Video Coding (AVC), also
referred to as H.264 or MPEG-4 Part 10… The ITU-T H.264 standard
and the ISO/IEC MPEG-4 AVC standard (formally, ISO/IEC 14496-10 –
MPEG-4 Part 10, Advanced Video Coding) are jointly maintained so
that they have identical technical content", standardized by
ITU-T VCEG "together with the ISO/IEC JTC 1 Moving Picture Experts
Group (MPEG). The project partnership effort is known as the Joint
Video Team (JVT)." The ITU-T JVT page confirms the team was
"formed in 2001" and that "the first version of the standard was
completed in May 2003"; the ITU-T H.264 summary records "The 1st
edition of Rec. ITU-T H.264 was approved in 2003-05". Sullivan's
ITU News history gives the joint work's duration: "After a year
and a half of intense work, the team produced the technically
aligned standards now known as ITU-T Recommendation H.264 or as
ISO/IEC 14496-10 (also known as MPEG-4 Part 10) or, simply, as
Advanced Video Coding (AVC)." The halving goal — Sullivan, same
article, under the heading "Halving the bit rate": the project's
"frequently cited, unofficial target was to cut in half the bit
rate needed when using any of the prior major standards", and of
the finished work: "The difficult goal of improving coding
efficiency by cutting the bit rate in half without harming quality
… had been reached. A number of capability testing efforts
confirmed this." Beat 4's figure is stated the way the MPEG site
states it (Ohm and Sullivan, N7314): "Reduction of the bit rate at
same quality level by up to 50% or more as compared to prior
standards such as MPEG-2, H.263, MPEG-4 Part 2 Simple Profile… have
been reported" — hence the narration's attributed "savings of fifty
percent or more against em-peg two at the same quality", reported,
not guaranteed for every sequence. Beat 2's tools are MPEG N7314's
list: "Motion compensation using variable block sizes of size
16x16, 8x8, 16x8, 8x16, 8x8, 8x4, 4x8, or 4x4" (the sizes live here,
not in the narration, which stays conceptual); "Intra-picture
coding is performed by first predicting the entire block from
boundary samples of adjacent blocks"; "Multiple reference picture
prediction allows to define references for prediction of any
macroblock from one of up to F previously decoded pictures", with
values around F = 5 typical at maximum picture size — against
MPEG-2, whose P pictures, per Wiegand et al. 2003, "used only one
previous picture to predict the values in an incoming picture".
Wikipedia's article states the same three in the same terms
("Variable block-size motion compensation (VBSMC) with block sizes
as large as 16×16 and as small as 4×4"; "Spatial prediction from
the edges of neighboring blocks for 'intra' coding, rather than
the 'DC'-only prediction found in MPEG-2 Part 2"; multi-picture
prediction "allowing up to 16 reference frames… in some cases. In
contrast to prior standards, where the limit was typically one").
The narration's "several decoded frames" is the conservative common
ground of the two (maximum 16 in some cases per Wikipedia; around
5 typical at maximum size per MPEG). Beat 3's entropy pair is
N7314's: "Two different entropy coding mechanisms are defined, one
of which is Context-adaptive VLC (CAVLC), the other
Context-adaptive Binary Arithmetic Coding (CABAC)" — the full
expansion "context-adaptive variable-length coding" is the one
given by Wiegand et al. 2003 ("coding methods applied in
H.264/AVC, termed CAVLC (context-adaptive variable-length coding)
and CABAC, both use context-based adaptivity") and by Wikipedia;
N7314's shorter "Context-adaptive VLC" is a compression of the
same name, not a different tool. Wikipedia on the trade-off:
"CABAC compresses data more efficiently than CAVLC but requires
considerably more processing to decode", and CAVLC is "a
lower-complexity alternative to CABAC". Profiles — N7314 defines
the concept ("The concept of profile and level definitions for
decoder conformance points is also implemented in the AVC
standard") and the subsets the narration uses: Baseline is
constrained to "I- and P-type slices… no CABAC"; Main allows "I-,
P- and B-type slices"; High extends Main (8x8 transform, 8x8 intra
prediction, customised quantization scaling, levels aligned to HD
formats). Chronology — the High profile was NOT in the 2003 first
version (which contained Baseline, Main and Extended): Wikipedia's
article records the Fidelity Range Extensions project that created
it as completed in 2004, and the ITU-T H.264 summary records that
"the 2nd edition of ITU-T H.264, approved in 2005-03, contained
modifications… to add four new profiles, referred to as the High,
High 10, High 4:2:2, and High 4:4:4 profiles" — hence the
narration's "added by an early extension". High's adoption is
Wikipedia's profile entry, word for word in substance: "The
primary profile for broadcast and disc storage applications,
particularly for high-definition television applications (for
example, this is the profile adopted by the Blu-ray Disc storage
format and the DVB HDTV broadcast service)", and "By far the most
commonly used profile is the High Profile"; the article's
Applications section adds that "Both the Blu-ray Disc format and
the now-discontinued HD DVD format include the H.264/AVC High
Profile as one of three mandatory video compression formats" and
that "The Digital Video Broadcast project (DVB) approved the use
of H.264/AVC for broadcast television in late 2004". Sullivan
(ITU News) already in 2006 listed adoption "ranging from
high-definition (HD) and standard-definition television, to
videoconferencing… internet streaming video, the new HD DVD and
Blu-Ray Disk storage formats, and mobile devices". The narration's
closing ubiquity claim is deliberately general and date-stamped
December 2026 rather than tied to a survey percentage: Wikipedia's
lead cites 79% of video industry developers as of December 2024
(a Bitmovin industry report figure, not a primary source), which
supports "safe default" qualitatively but is not spoken. The
closing CICP sentence is a handoff only: that H.264 bitstreams
carry color description is anchored in the standard itself (the
video usability information carries color primaries, transfer
characteristics and matrix coefficients identifiers — the CICP
triple the later episode, Episode 82 in the flat order, takes
apart); no part of that mechanism is stated in the narration.
FLAGGED DISAGREEMENT: Wikipedia's article infobox gives "First
published 17 August 2004", while the ITU-T primary sources give
the first version completed in May 2003 and the 1st edition
approved 2003-05. The draft follows the primary sources ("first
version… complete" in May two thousand and three) and does not use
Wikipedia's 2004 date anywhere; the 2004 date appears to track a
later publication step, not the standard's completion. No other
material disagreement between the Wikipedia article and the primary
sources was found; where their numbers differ in emphasis (multiple
reference frames, above), the narration takes the conservative
common ground and both figures are recorded here.

Positional correction (Dec 20, 2026, applying the cross-section
consistency pass): the continuity note's "Episodes 61–68 (still
codecs, BC7, video fundamentals)" gloss omitted Episodes 65–67;
it now names the H D R formats RGBM, OpenEXR and BC6H among the
assumed episodes. Nothing else was changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 54 to Episode 67; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 67 to Episode 69; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 69 to Episode 78; in-text references updated by topic. No teaching content, facts or hedges changed.
