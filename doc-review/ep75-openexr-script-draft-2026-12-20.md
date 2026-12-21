# Episode 75 — What is OpenEXR? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as Episode B of the Ep21 split (decision F, Dec 20, 2026;
plan: ep21-split-plan-2026-12-20.md). The produced Episode 21's
OpenEXR material becomes this standalone episode; the half-float
material stays in Episode 21, "What is HDR Color Data?", which
this episode follows.

Placement: Episode 75, in the Image Codecs section (Episodes
70–76), immediately after "What is RGBM?" (Episode 74) and
immediately before "What is BC6H?" (Episode 76), which closes
the section. It follows Episode 21 by topic — the number's file
home, after the number itself — never by position.

What survives from the produced episode: the seed is beat 3's
OpenEXR cluster — the I L M / 2003 sentence, the native-pixel-type
sentence and the arbitrary-channels sentence stand verbatim
(beats 1 and 2 below); "film needed both ends at once" closes
beat 1 with its wording intact; the Radiance cluster and the
"smuggle the range" setup move here from the produced episode's
beats 3–4 and close this episode, redrafted, ending on a look
back at R G B M (Episode 74, which precedes this episode in the
final order) and a handoff to B C six H (Episode 76).
Everything else — the fuller history, the layout and deep data,
the named compression shelf, the metadata notebook — is new,
written for this draft from the sources below. About 11% of the
narration is verbatim approved text; that is the honest price of
the split, and it is why this episode, not Episode 21, is the one
to read closely.

Continuity: this episode teaches one file format. It does NOT
teach the general codec recipe (that was Episode 70's beat 4):
the compression schemes here are named and characterised as
this format's own shelf, not as a general method. It does not
explain RGBM's or BC6H's mechanisms — RGBM is named only in the
closing look-back, BC6H only in the closing handoff. It
agrees with Episode 15 (ACES stores the picture as sixteen-bit
half-floats) and gives that line its anchor in beat 4: the ACES
container is an OpenEXR profile. It stays consistent with
Episode 21: half float is this format's native pixel type, and
nothing here re-teaches the number itself beyond one line.

Spoken-text rules applied: plain speakable narration, series tone.
Letter acronyms are spaced for the TTS voice ("H D R", "G P U",
"R G B M", "Open E X R", "E X R", "D W A"); ACES is written
"Aces" because the series says it as a word. The compression
names are spoken as follows in this draft — flagged for the
owner's ear in the Draft facts: "Piz" as a proper name, "zip" as
the ordinary word, "B forty-four", "P X R twenty-four". Numbers
are written the way the narrator says them ("nineteen
ninety-nine", "two thousand and three"). Narration as drafted:
790 words, ≈5:19 at the series' measured pace. Beat headers below
are planning aids for this draft only — they never reach the
screen.

Factual base (per the owner's standing direction): the Wikipedia
article "OpenEXR" (fetched Dec 20, 2026) as the base, with every
hard number traced to the primary source it cites — the OpenEXR
Technical Introduction (Kainz, Bogart, Stanczyk, Hillman; ILM,
openexr.com) for the format's features, channel types and
compression table; ILM's own history page and the Academy
Software Foundation for the 1999 / 2003 / 2007 / stewardship
record; SMPTE ST 2065-4:2013 for the ACES container. The Dec 20,
2026 fact audit of the produced Episode 21 had already verified
the seed claims against the same primaries (its sources S1, S5,
S6, S9); the new claims below were checked against them for this
draft, and the two places where the sources disagree with each
other are flagged in the Draft facts, not silently resolved.

## Beat 1 — A Format from a Film Studio (clip: beat1.mp4)
"Half float needed a home on disk: a file that stores light the way a renderer produces it — linear, unclamped, with stops to spare. On disk, half float has a home that was designed around it: Open E X R. Industrial Light and Magic built the format for movie production, and released it as open source in two thousand and three. The work had started in nineteen ninety-nine, inside the studio, for its own pictures — and the studio has reached for it on every production since. They gave it away under a free licence, and the industry took it: it became the standard H D R file of film and visual effects, its creators picked up an Academy Award for technical achievement, and today the format is looked after in the open, by the Academy Software Foundation. Why did a film studio's house format win? Because film needed both ends at once: the range of scanned film and rendered light, with fine steps where the eye looks for them."

## Beat 2 — As Many Channels as the Work Needs (clip: beat2.mp4)
"Half is a native pixel type in the format, next to thirty-two-bit float for the channels that need more, like depth. And a file is not limited to four channels: it carries as many named channels as the work needs — depth, motion vectors, mattes — with compression that is mostly lossless. Each channel picks its own type: half for color, thirty-two-bit float for depth, plain integers for labels like object I Ds, where a value names a thing instead of measuring it. Channels group into layers by name — the beauty pass here, one light's contribution there — and a compositor can reach in and rebalance a single layer without rendering anything again. One file can even hold two views at once, left eye and right eye, for stereo work. And the header is a notebook as well as a label: it can carry the camera's position, the color timing of the day, even a note saying exactly which primaries its red, green and blue mean. Leave that note out, and readers assume Rec. seven oh nine."

## Beat 3 — Scan Lines, Tiles, and Deep Pixels (clip: beat3.mp4)
"The pixels themselves can be laid out two ways. As scan lines: row after row, top to bottom, the way a frame is read out. Or as tiles: a grid of small rectangles, so a program can jump straight to the one patch of the picture it needs. A tiled file can also carry its own smaller copies — the whole mip chain, in the same file — ready for a renderer to use as a texture. And since two thousand and thirteen, one file can hold several complete images at once: separate layers, separate views, each with its own channels and its own compression. Some pixels refuse to hold a single value at all. A deep pixel carries a list of samples, each at its own depth: this much smoke in front, the actor behind it, the set behind him. Composite deep images, and the layers settle in depth order on their own — no hand-drawn mattes, no fringes where transparent things overlap. It is the difference between a photograph of the scene and a small database of it."

## Beat 4 — Squeezed Without Loss, and the Shape That Comes Back (clip: beat4.mp4)
"Files this rich would be unusable if they were also huge, so the format squeezes — carefully. Most of its compression is lossless: decode, and every number comes back exact. On grainy film scans the best of it is a wavelet scheme called Piz, which can bring a photographic frame down to between thirty-five and fifty-five percent of its raw size. Zip compression works sixteen scan lines at a time; plain run-length encoding serves flat artwork. The lossy shelf is smaller, and honest about its trade. B forty-four packs half data to a fixed forty-four percent of its size — the same size for every frame, which makes it fast enough to play back in real time. P X R twenty-four trims thirty-two-bit float channels down to twenty-four bits, and leaves half channels untouched. And DreamWorks later contributed D W A, a lossy scheme with a quality dial. On top of the format sits the working standard itself: Aces keeps its production images as half floats in E X R files — the Aces container is this format, wearing a name tag. The instinct behind the previous episode is older than all of it. Years before Open E X R, the Radiance picture format was already sharing one exponent across three color channels. Remember that shape. It came back — shrunk into a G P U texture. Where all the hardware gives you is an ordinary eight-bit texture and an alpha channel, you smuggle the range through in that shape instead. That was R G B M. This format never has to smuggle. The section's last word belongs to the range the hardware compresses itself — and that is where B C six H comes in."

---

Draft facts, for the record: Wikipedia base — "OpenEXR"
(high-dynamic-range, multi-channel raster format by Industrial
Light & Magic; created 1999, released to the public in 2003 with
an open-source library; wide adoption in film and television
production; Academy Award for Technical Achievement, 2007;
OpenEXR 2.0, April 2013, added deep image buffers and multiple
images in a single file; version 2.2, August 2014, added the
lossy DWA compression contributed by DreamWorks Animation;
compression list: none, RLE, Zip per scanline, Zip in 16-scanline
blocks, PIZ wavelet, PXR24, B44, B44A, DWAA, DWAB). Primary
sources, and what each anchors:

- OpenEXR Technical Introduction (openexr.com): the channel-type
  table (HALF "for regular image data"; FLOAT "used where the
  range or precision of 16-bit number is not sufficient (for
  example, depth channels)"; UINT "for discrete per-pixel data
  such as object identifiers") — beat 2's per-channel types are
  this table in plain words. "Arbitrary number and combination of
  image channels"; scanline and tiled storage, tiled files
  allowing random access to rectangular sub-regions and carrying
  multiple resolutions (mipmap/ripmap levels) in one file;
  multi-view (left/right eye in one file); multi-part files
  (multiple images, per-part channels, layout and compression);
  deep data ("an arbitrarily long list of data at each pixel
  location"); arbitrary extra attributes in the header; the
  chromaticities attribute (a file that omits it is read as
  Rec. ITU-R BT.709 — beat 2's closing line). Compression table:
  PIZ (lossless; wavelet transform + Huffman; photographic images
  with film grain shrink to 35–55% of uncompressed size), ZIP
  (lossless; zlib over differences, in blocks of 16 scan lines;
  photographic images 45–55% — the narration calls it the
  all-rounder without quoting its range, since Piz takes the
  number), ZIPS (lossless; zlib, one scan line at a time — not
  named separately in the narration; "zip" covers both),
  RLE (lossless; run-length over differences; fast, best on flat
  areas), PXR24 (lossy for FLOAT only: 32-bit floats rounded to
  24 bits, relative error ≈3×10^-5; HALF and UINT preserved
  exactly — beat 4's "leaves half channels untouched"), B44
  (lossy; 4×4 half blocks of 32 bytes packed into 14 bytes = 44%
  of the original size, independent of image content, decoding
  fast enough for real-time playback — beat 4's "fixed forty-four
  percent… same size for every frame"), B44A (flat blocks packed
  into 3 bytes; not named in the narration).
- ILM, "OpenEXR Joins Academy Software Foundation Projects"
  (May 3, 2019): developed in 1999 at ILM, released as an
  open-source library in 2003, ILM's main image format used on
  every motion picture it has contributed effects work to since
  2000, Academy Scientific and Technical Award 2007, now an
  Academy Software Foundation project — beat 1's history. (The
  Dec 20, 2026 audit's source S9; the narration's "every
  production since" is this claim scoped to the studio's own
  pictures, as ILM states it.)
- SMPTE ST 2065-4:2013 (ACES Image Container File Layout): the
  container "is derived from the popular OpenEXR file format" and
  its pixel data is half (16-bit floating-point) — beat 4's "the
  Aces container is this format, wearing a name tag" and the seed
  line it reshapes (audit sources S5, S6).
- Radiance picture format (Greg Ward): RGBE shares one 8-bit
  exponent across three channels, documented 1991 — beat 4's
  close, carried over from the produced episode's audited claim
  (audit beat-3 claim #11, correct).

Disagreements and loose ends, flagged rather than resolved:
(1) **B44's ratio is stated two ways.** Wikipedia gives a fixed
2.28:1 (or 4.57:1 with luminance/chroma encoding); the Technical
Introduction gives 44% of uncompressed size (≈2.27:1), and ~22%
with luminance/chroma (≈4.5:1). These are the same numbers in two
framings within rounding; the narration follows the primary
source's percent form ("fixed forty-four percent") and does not
use the ratio form. (2) **DWA is missing from the Technical
Introduction's compression table** in its current web edition —
the table stops at B44A — while the same document's attribute
section documents the DWAA/DWAB quality attribute, Wikipedia
lists both schemes, and the 2.2 release (DreamWorks' own
announcement, Aug 2014) introduced them. The narration therefore
names D W A with no hard numbers beyond "a quality dial" (the
attribute's documented behaviour); its block sizes (32 scan lines
for DWAA, 256 for DWAB, per Wikipedia) are recorded here only.
(3) **The 2007 award's name** differs by source — Wikipedia:
"Academy Award for Technical Achievement"; ILM: "Academy
Scientific and Technical Award". The narration's descriptive
lowercase form ("an Academy Award for technical achievement")
follows Wikipedia and asserts nothing about the ceremony's formal
name. (4) **"Initial release 1999"** (Wikipedia infobox) vs the
documented record: 1999 is when development began inside ILM; the
public/open-source release is early 2003 (ILM press release,
Jan 22, 2003). The narration keeps the two events separate
("started in nineteen ninety-nine… released… in two thousand and
three") and never calls 1999 a release. (5) **Spoken forms** —
"Piz" (the scheme's name is a coinage, not initials; the draft
treats it as a proper name), "B forty-four", "P X R twenty-four"
and "D W A" are this draft's proposals; production should confirm
them against the owner's ear, as with SMPTE's deliberate spelling
elsewhere in the series. None of the bit layouts, version numbers
beyond the years spoken, or compression arithmetic above are in
the spoken text beyond what the narration itself states; they are
bookkeeping for production.

Positional corrections (Dec 20, 2026, applying the cross-section
consistency pass): the header no longer calls this episode the
section opener sitting "immediately before RGBM" — Episode 61
opens Image Codecs, RGBM (63) precedes this episode and BC6H
(65) follows it. The continuity note's "as the section opener"
and "Episode 61's beat 4, still to come" are corrected to match
(Episode 61 precedes). Beat 4's close no longer hands off to
RGBM as the next episode: it looks back at RGBM as the previous
episode's subject and hands forward to BC6H. No teaching
content, facts or hedges were changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 51 to Episode 64; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 64 to Episode 66; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 66 to Episode 75; in-text references updated by topic. No teaching content, facts or hedges changed.
