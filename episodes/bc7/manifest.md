# What is BC7? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Image Codecs section ("Go", Dec 21, 2026, full production queue), on
the approved draft
(files/doc-review/ep48-bc7-script-draft-2026-12-20.md),
used verbatim. Final flat position (color-first order, sections.json
is the single source of truth): **Episode 48**, in the Image Codecs
section (45–51) of the 125-episode order. Card hue:
hue(48) = ((48−1)×137.508) mod 360 = 342.9°.

RENUMBER HISTORY: prepped through Dec 21, 2026 as Episode 73 under
the morning order; the owner's color-first pass (adopted 10:57 EST,
implementation confirmed 18:55 EST, Dec 21, 2026) moved Image Codecs
to 45–51. Cards were regenerated at the new number/hue and all
in-folder records re-pointed; narration contains no episode-number
references, so no re-recording was needed.

STATUS (Dec 21, 2026): PREP ONLY, per the owner's same-day ruling —
every production input is complete and verified in this folder; the
final build runs ONCE on the owner's Mac via build_all.py (Mac
finals are the canonical masters). NO finals were built on the VM
and nothing was collected to files/out/.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026, used
VERBATIM (806 words, 4 beats: 1 The Expensive End · 2 Eight Modes,
Eight Budgets · 3 Split the Block · 4 Alpha, and the Family;
10/10/12/10 sentences). Substance follows Microsoft Learn's BC7
documentation and Wikipedia's "S3 Texture Compression" per the
draft's facts; where they differ, bit-accuracy follows Microsoft
Learn. Mode 4's index selector is bookkeeping only and is not
narrated; "desktop quality standard" is the draft's flagged
characterisation, kept at draft wording. Facts are anchored in
source.md. American "color" in all show text; caption DISPLAY text
normalizes the draft's British spelling ("apologizing", not
"apologising") — narration audio is untouched.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per beat
in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 76.56 / 80.32 / 80.84 /
77.64 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.32, 2: 0.19, 3: 0.47}
brings the first three joins to ≈0.73 s of air, bridged by the
room-tone bed exactly as in the neighbours' build_umbrella.py.
Loudness: the series chain (compressor + measured loudnorm +
delivered-domain trim), −16 LUFS / TP −1.5 target, applied by
build_umbrella at build time — takes are stored raw, as in every
produced episode. Timings: timings.json from faster-whisper word
timestamps aligned to the DISPLAY script ("small" model repeatedly
OOM-killed under the Dec 21 VM production load; "base" fallback
used, recorded in timings.json's source field).

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plate
(1280×720, 24 fps, 10.000 s, dark photographic register, no people,
no readable text; frame read visually at prep): plate-macro.mp4
(extreme macro — woven fabric, brushed metal edge, plain color
swatches — generated for this episode). Programmatic overlays carry
the information: the rate bars (BC1 4, BC7 8, uncompressed 32 bits
per texel), the 128-bit mode-budget bars, the endpoint precision
ladder with the shared P-bit, the index-step strips (4 / 8 / 16),
the partition shapes (16 patterns in one mode, 64 in most others),
alpha's three treatments with the rotation swap, and the BPTC
family card; the bit-accuracy chip lands on its spoken words
(timings.json word onsets, verified).

## COVER VERIFICATION (owner requirement — from the rendered cards
themselves, frames read at 4.6 s, FINAL color-first numbers)
- Landscape intro card: "Episode 48" and "BC7" seen exactly, Title
  Case. Saturated-pixel circular mean hue 13.1° → implied base
  sting hue 30.2° (13.1 − 342.9 rotation, mod 360), consistent
  with the series base (≈25–30°) — hue OK.
- Portrait intro card: "BC7" (title only, by design on portrait
  cards), same red-orange identity — own card confirmed, hue OK.
- Outro cards regenerated at the 342.9° episode rotation in
  landscape and portrait.

## INPUTS (verified Dec 21, 2026)
- script.md (verbatim draft), source.md, chapters.md.
- Takes in audio-umbrella/ (sizes/durations above).
- timings.json (atempo 0.92; speech ends 82.804 / 86.761 / 87.609 /
  83.978 fitted).
- Segments (fitted take + TAIL_PAD): 83.54 / 87.49 / 88.34 / 84.39 s;
  plain total 343.76 s.
- Subtitles in subtitles/ (8 SRTs + the English Studio SRT) and
  translated scripts script.<lang>.md — machine-draft translations,
  sentence-aligned [10,10,12,10] in every language. English cues: 102.
- Portrait caption panels in panels/ (beat1–4.ass, ASR-anchored).
- Clips: clips/beat1–4.mp4 rendered by make_clips.py at full segment
  length (resumable renderer state in frames_anim/); plate in
  clips/ as above.

## DEVIATIONS FROM THE DRAFT
None in the narration. Two draft continuity items are recorded
verbatim and flagged for the owner, per the draft's own continuity
note (both deliberate topic-only references): beat 4 names BC6H as
a sibling although BC6H is Episode 51, after RGBM (49) and OpenEXR
(50); and the closing sentence hands off to video codecs by subject
although Episode 49 (RGBM) is next. DISPLAY-only American-spelling
normalization ("apologising" → "apologizing") in caption text.
Episode number changed 73 → 48 by the owner's color-first order
after prep began; cards and records updated, narration untouched.

## TRIM + FIRST BUILD (Dec 29, 2026)

Trimmed per the owner's Dec 29, 2026 ruling ("Trim per the sketches,
then build and stage") under the length gate, using the verbatim
texts in files/hidden_files/image-codecs-trim-spec-2026-12-29/
trim-spec.json. Words per beat 199/203/198/206 → 157/170/152/175
(total 806 → 654); sentences 10/10/12/10 → 7/8/8/10. All four beats
re-recorded whole (Rueful Umbrella, build-tools/umbrella_record.py;
new raw takes 62.12 / 65.76 / 59.36 / 64.96 s). Pre-trim sources and
the Mac-rendered pre-trim beat clips are backed up in
files/hidden_files/image-codecs-trim-backup-2026-12-29/bc7/
(MD5SUMS.txt verified). All 7 subtitle language lists rewritten to
the new sentence sets (unchanged sentences reuse the existing
translations; changed/new sentences are machine drafts in the same
register). Timings re-run on the Mac with faster-whisper small
(timings.json source field confirms; counts [7,8,8,10]).

Visual fixes in make_clips.py (Dec 27 patterns + anchor remap to the
new sentence layout): every sentence anchor and word_start()
reference re-pointed (beat 1: BPTC word 16→14, "bit" word 23→19,
toolbox scene re-based on sentence 7's word onsets; beat 2: sky/face
panels re-based on the merged sentence 6, face panel on the spoken
word "face"; beat 3: partition scene boundary A[6]→A[5], trade cards
re-based on the single trade sentence's word onsets; beat 4 anchors
unchanged, counts being equal). M1 hdr_gate() on all four beat-start
headlines. M6 shrink-to-fit in _chip() and on the beat-3 trade-card
sub-lines. Audited collisions fixed: (a) beat 1 rate bars — bar
scale 22→18 px/bit, the "Uncompressed … 32 bits per texel" label now
inside the frame; (b) beat 3 "One subset" card sub-line shrunk to
fit its card; (c) beat 4 "Separate" row sub rewrapped to two lines
inside its card; (d) beat 4 closing chip row — "Precise endpoints"
and "Honest alpha" titles shrink to fit their boxes, disjoint.
Frame audit also caught the beat-3 block captions running together
on one baseline (~10 px air): the "Split:" caption is staggered
+30 px (M4). No British spellings in drawn text (American "color"
throughout; narration verbatim per spec).

Cards regenerated title-only (no episode number, read from the
rendered frames): hue_for('bc7') = 277.2° (v2 nominal); measured
saturated-pixel circular mean 302.6° on the settled landscape intro
frame → implied base sting hue 25.4°, inside the series base range
(≈25–30°) — hue OK.

FIRST BUILD on the Mac (build lock, stale clips deleted first):
make_clips → clean_all.py bc7 → build_all.py bc7, SUMMARY OK, JOIN
DONE. Finals (Mac canonical, md5-verified copies in the VM folder):
landscape with-intro-outro 292.133 s, portrait with-intro-outro
292.233 s — both ≤ 300.0 s, both with 8 subtitle streams. Frame
audit on the landscape final at every sentence start of every beat
plus beat-start transition series (0.3/1.5/2.75/3.8 s): all audited
collisions gone, no new collisions, chips land on their spoken
words; portrait spot-checked at every sentence start of beats 1
and 4 (captions carry the new text). EN SRT first cues match the
new beat-1 text. Staging package assembled at
files/publishing/staging/image-codecs-section/ep92-bc7/ (landscape
master, 16 subtitle files — the generated en.studio.srt is
byte-identical to the build's own, thumbnail.png from the master at
6.5 s, description.txt). Nothing uploaded.
