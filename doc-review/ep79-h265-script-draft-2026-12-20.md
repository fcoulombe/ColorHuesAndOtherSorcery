# Episode 79 — What is H.265? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 as part of the
codec block commissioned with the sections refactor.

Placement: Episode 79 in the new 108-episode order, in the Video Codecs section, immediately after "What is H.264?" (Episode 78)
and before "What is VP9?" (Episode 80). Nothing in the narration
depends on the episode number — references to earlier material are by
topic, never by position.

Continuity: the episode assumes H.264 as already covered (the fixed
16×16 macroblock, the single MPEG LA pool) and the HDR episodes
(HDR10 and Rec. 2020 sit earlier in the series). It does NOT explain
VP9's or AV1's tools: VP9 is never named, and the closing hands off
to the open-web part of the story by topic only. The licensing beat is
written factual and neutral, in the series' standing posture on
industry disputes: pools, terms and consequences are stated as the
sources state them, with no editorializing. HEIC and HEIF appear in
Beats 3 and 4 (added on the owner's Dec 20, 2026 direction that the
codec block needs WebP and HEIC placed; WebP sits in Episode 80):
HEIF as the still-image container in the landing beat, and HEIC's
licensing inheritance in the thicket beat. AVIF — the same
container carrying AV1 — is deliberately not named here; that is
Episode 81's material.

Spoken-text rules applied: plain speakable narration, series tone.
Letter acronyms are spaced for the TTS voice ("H two six five",
"H E V C", "I T U", "M P E G"); numbers are written the way the
narrator says them ("two thousand and thirteen", "sixty-four by
sixty-four", "thirty-five"). Standard names, dates, patent-pool
details and test figures live in the draft facts below, not in the
spoken text, beyond what the narration itself states. Narration as
drafted: 849 words. Beat headers below are planning aids for this
draft only — they never reach the screen.

Primary sources the facts rest on: Wikipedia, "High Efficiency
Video Coding" (factual base, fetched Dec 20, 2026); ITU-T
Recommendation H.265 (04/2013) and the ITU press release of
Jan 25, 2013 ("New video codec to ease pressure on global
networks"); Sullivan, Ohm, Han & Wiegand, "Overview of the High
Efficiency Video Coding (HEVC) Standard," IEEE TCSVT 2012, and Ohm
et al., "Comparison of the coding efficiency of video coding
standards including HEVC," IEEE TCSVT 2012 (both as summarized in
the Wikipedia article); the Blu-ray Disc Association's Ultra HD
Blu-ray specification announcement (May 12, 2015, via the Wikipedia
"Ultra HD Blu-ray" article); Apple Support, "Using HEIF or HEVC
media on Apple devices"; Access Advance, "HEVC Advance Patent
Pool" pages; Via LA (formerly MPEG LA), HEVC/VVC licensing program
pages. For the HEIC material (added Dec 20, 2026): Wikipedia, "High
Efficiency Image File Format" (factual base, fetched Dec 20, 2026);
ISO/IEC 23008-12 (MPEG-H Part 12, the HEIF standard); Apple
Developer, WWDC 2017, "Introducing HEIF and HEVC"; Lainema & Ugur,
"On HEVC still picture coding performance," JCT-VC (2012).

## Beat 1 — Half the Bits, Same Picture (clip: beat1.mp4)
"H two six four had one job left undone. It made high definition practical, but the pictures kept growing — four K has four times the pixels of high definition — and the networks did not grow as fast. So the same two bodies that built it, the I T U and the M P E G group, formed a joint team to build its successor. The result arrived in two thousand and thirteen. Its formal names are Recommendation H two six five and I S O I E C twenty-three thousand and eight dash two. Its working name is the one to remember: High Efficiency Video Coding, H E V C for short. The design goal was stated from the start: the same picture quality as H two six four, at about half the bit rate. Everything in this codec is in service of that one trade — spend more computation on both sides, to spend fewer bits on the wire and on the disc."

## Beat 2 — The Coding Tree Unit (clip: beat2.mp4)
"The headline change is the shape of the work. H two six four cut every picture into macroblocks, fixed at sixteen by sixteen pixels, and every decision happened inside that one size. H two six five replaces the macroblock with the coding tree unit. A coding tree unit can be as large as sixty-four by sixty-four pixels, and it subdivides as the picture demands: the encoder splits it into four, and splits those again, down to small blocks where the detail is. A flat sky is described once, in one large block. An eyelash gets the small blocks it needs. The rest of the toolkit grows in the same direction. Prediction inside a single picture, intra prediction, offers thirty-five modes for brightness, most of them directions, where H two six four offered nine for its small blocks, so an edge can be followed at the angle it runs. Motion prediction gains finer and more varied block shapes, so a moving object can be matched in pieces that fit its outline instead of a grid that ignores it."

## Beat 3 — The Four K and HDR Landing (clip: beat3.mp4)
"Did it deliver? In the standard bodies' own subjective comparison tests, for the sequences and settings they used, H E V C reached the same judged picture quality at roughly half the bit rate of H two six four, on average. That saving is what the next generation of television was waiting for. H two six five became a working codec of four K broadcasting and much four K streaming, and it arrived just in time for high dynamic range. The Ultra H D Blu-ray specification is built on it: those discs carry H D R ten video encoded as H E V C, in its ten-bit main ten profile. And it moved into pockets. Apple added H E V C capture with i O S eleven: phones from the i Phone seven onward can record video in it, in Apple's words offering better compression than H two six four, using less storage while preserving the same visual quality. The same move gave it a second life in still photographs. The container is H E I F, the High Efficiency Image File Format, from the M P E G group, with H E V C as its default picture codec: a photograph stored in it is an H E I C file. With i O S eleven, it became the i Phone's default photo format. The standard team's still-picture tests reported the same trade: about half the space of an equivalent-quality jay-peg. The efficient successor had landed almost everywhere pictures were sold, broadcast or stored."

## Beat 4 — The Licensing Thicket (clip: beat4.mp4)
"Then there is the part of the story that is not about pictures at all. H two six four's patents were licensed mainly through one pool, administered by M P E G L A, so a company shipping it had, in the main, one agreement to sign. H E V C did not stay in one pool. Licensing formed in several places at once: M P E G L A's H E V C pool, a second pool called H E V C Advance, run by the company now known as Access Advance, and a third pool, Velos Media, with other patent holders licensing outside any pool. Each pool covered different patents, on different terms, and no single agreement covered the whole standard. The still photographs inherited the thicket: an H E I C picture is H E V C in a container, so it answers to the same pools; the container adds no royalty. Yet years after the i Phone made it the default, H E I C is still not universally supported, and on Windows, opening one could mean paying Microsoft for the H E V C extension. The practical result was uncertainty: the cost of shipping H E V C was harder to predict than the cost of shipping its predecessor. That uncertainty is part of why a technically successful codec spread unevenly, quickly where discs, broadcasts and phones could absorb the paperwork, and slowly on the open web, where the next part of this story takes place."

---

Draft facts, for the record: HEVC is Recommendation ITU-T H.265,
technically aligned with ISO/IEC 23008-2 (MPEG-H Part 2), developed
by the Joint Collaborative Team on Video Coding (JCT-VC), the joint
group of ITU-T Study Group 16 (VCEG) and ISO/IEC MPEG — Wikipedia,
"High Efficiency Video Coding," Concept section; ITU-T H.265
(04/2013) summary page. Version 1: ITU announced first-stage
approval (consent) on Jan 25, 2013 and MPEG promoted it to Final
Draft International Standard the same day; ITU-T approval followed
on Apr 13, 2013, with formal ITU publication Jun 7, 2013 —
Wikipedia, Standardization section, corroborated by the ITU-T
H.265 history table (edition 1.0, approval 2013-04-13) and the ITU
press release of Jan 25, 2013. The narration's "arrived in two
thousand and thirteen" covers the ratification/approval year
without picking between the January consent and the April approval.
The 50% design goal: the project's preliminary requirements called
for a 50% bit-rate reduction at the same subjective quality versus
H.264/MPEG-4 AVC High Profile (Wikipedia, History section), and the
ITU's Jan 25, 2013 press release states HEVC "will need only half
the bit rate of its predecessor." Coding tree units: HEVC replaces
the 16×16 macroblock with CTUs of up to 64×64 samples (64×64,
32×32 or 16×16), recursively sub-partitioned into variable-sized
structures — Wikipedia, Concept and Coding tools sections, citing
Sullivan et al. 2012; the narration's "splits into four, and splits
those again" is the quadtree subdivision down to 8×8 coding units.
Intra prediction: HEVC defines 35 luma intra modes — planar, DC and
33 angular directions — against the 9 modes (DC plus 8 angular) of
H.264/AVC's 4×4/8×8 luma prediction (Sullivan et al. 2012, as
summarized in the Wikipedia article and the HEVC literature); the
narration says "for brightness" (luma) and "for its small blocks"
to keep that comparison honest. The motion claim is kept general on
purpose: Wikipedia's Concept section lists "improved motion vector
prediction and motion region merging" and "improved motion
compensation filtering" among the primary changes, and HEVC's
asymmetric prediction-unit partitions are part of the same toolset;
no specific motion figure is spoken. Efficiency, stated carefully:
the objective (PSNR) comparison reported in the Wikipedia article
(Ohm et al. 2012) gives a 35.4% average bit-rate reduction versus
H.264/AVC High Profile, while the SUBJECTIVE comparison in the same
work gives 49.3% — the narration therefore says "subjective
comparison tests" and "roughly half," and the earlier JCT-VC
subjective comparison (May 2014, HM-12.1) reported 59% on average.
The spoken claim rests on the subjective line, which is also the
line the ITU press release used. Ultra HD Blu-ray: the Blu-ray
Disc Association completed the specification on May 12, 2015; the
format's video is HEVC (Main 10 profile), supports 4K UHD with
HDR, and launched (Feb 14, 2016) with mandatory HDR10 Media Profile
support — Wikipedia, "Ultra HD Blu-ray," corroborated by the BDA
announcement it cites; the narration's "H D R ten video encoded as
H E V C, in its ten-bit main ten profile" is exactly that. Apple:
Apple Support ("Using HEIF or HEVC media on Apple devices") states
that iOS 11 and macOS High Sierra introduced HEVC support, that
HEIF/HEVC "offer better compression than JPEG and H.264, so they
use less storage space … while preserving the same visual quality,"
and that iPhone 7 / 7 Plus or later (among other devices) can
capture in HEVC — the narration quotes that framing and claims no
specific saving figure for Apple. Licensing: Wikipedia's Concept
section names MPEG LA, Access Advance and Velos Media as the
patent licensing bodies for HEVC, with other licenses available
directly from patent holders; its Patent licensing section dates
the pools — MPEG LA's HEVC license announced Sep 29, 2014; HEVC
Advance formally announced Mar 26, 2015 (Access Advance is the
company behind the HEVC Advance pool; its own site administers the
"HEVC Advance Patent Pool" today); Velos Media announced its HEVC
license Mar 31, 2017, covering Ericsson, Panasonic, Qualcomm,
Sharp and Sony patents; Technicolor's withdrawal from HEVC Advance
in Feb 2016 to license directly is the Wikipedia article's own
example of a holder outside a pool. H.264 contrast: AVC licensing
ran mainly through the single MPEG LA AVC pool (the Episode 78
material). The narration describes the pools as they FORMED
(2014–2017); for the record, the landscape has since consolidated
— MPEG LA combined with Via Licensing in 2023 to form Via LA, and
in Dec 2025 Access Advance acquired Via LA's HEVC/VVC program —
which does not change the formative picture the episode describes.
The closing claim (spread slowed on the open web) is the Wikipedia
article's own assessment: "The licensing fees are one of the main
reasons HEVC adoption has been low on the web." No royalty rates
are spoken; none of the figures above are in the spoken text beyond
what the narration itself states. HEIC and HEIF (added Dec 20,
2026, on the owner's direction): HEIF is a container format for
individual images and image sequences, developed by MPEG and
standardized as ISO/IEC 23008-12 (MPEG-H Part 12); its requirements
were defined in 2013 and the specification was finalized in
mid-2015 — Wikipedia, "High Efficiency Image File Format," lead
and History sections. HEVC is the default image codec used with
HEIF, specified in the normative Annex B to ISO/IEC 23008-12, and
HEIF files containing HEVC-encoded images are HEIC files, mandated
to use the .heic filename extension (Wikipedia, lead and "HEIC:
HEVC in HEIF" sections). One precision the narration does not
carry: the acronym HEIC ("High-Efficiency Image Codec") is not
introduced formally in the standard itself — it is used as a brand
and in the image/heic MIME subtypes (Wikipedia, HEIC section). The
narration's "a photograph stored in it is an H E I C file" follows
the standard's own naming-by-extension. Apple: "Apple was the
first major adopter of the format in 2017 with the introduction of
iOS 11 using the HEIC variant," and HEIC became the default for
iPhones (Wikipedia, History section, citing Apple's WWDC 2017
announcement that it would adopt HEIC as the default image format
in its new operating systems); iPhone 7 and later can capture in
HEIF/HEVC (Wikipedia, Hardware section; Apple Support, already
cited above, covers the same devices for HEVC). The narration's
"became the i Phone's default photo format" is exactly that claim.
The size claim, stated carefully: Wikipedia's HEIC section states
"A HEIC photo takes up about half the space of an equivalent-
quality JPEG file," citing Lainema & Ugur, "On HEVC still picture
coding performance," a JCT-VC technical contribution (2012) — that
is, the figure rests on the standards team's own still-picture
coding study, and Apple made the matching two-times claim when it
introduced the format at WWDC 2017 ("Introducing HEIF and HEVC").
It is not an independent controlled benchmark, and Apple Support's
standing wording is the softer "better compression than JPEG …
less storage … same visual quality" already quoted in the Apple
paragraph above — so the narration attributes the figure to "the
standard team's still-picture tests" and says "about half," the
same attribution posture as the episode's video-efficiency claim.
Licensing inheritance (Beat 4): Wikipedia's HEIF article, Patent
licensing section — "HEIF itself is a container that may not be
subject to additional royalty fees for commercial ISOBMFF
licensees" (Nokia grants its HEIF patents royalty-free for
non-commercial purposes), but "when containing images and image
sequences encoded in a particular format (e.g., HEVC or AVC) its
use becomes subject to the licensing of patents on the coding
format." Hence the narration: an HEIC picture "answers to the same
pools" as HEVC video, and "the container adds no royalty" — the
container/codec split is the article's own. The support friction
is also the article's: HEIC "is not universally supported"
(History section), and its Support section records that Windows 10
needed Microsoft's HEVC Video Extensions to handle HEVC content,
for which "a small amount of money is charged for the use of the
HEVC codec" — the narration's "paying Microsoft for the H E V C
extension" is that charge, phrased as "could mean" because it
applied to the Windows 10 extension path the article describes.
Not spoken, for the record: the same HEIF container also carries
AVC (as AVCI) and AV1 (as AVIF) — AVIF is Episode 81's material
and is kept out of this narration by the continuity rule above.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 55 to Episode 68; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 68 to Episode 70; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 70 to Episode 79; in-text references updated by topic. No teaching content, facts or hedges changed.
