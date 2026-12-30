# What is TGA/JPEG/PNG? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Image Codecs section ("Go", Dec 21, 2026, full production queue), on
the approved draft
(files/doc-review/ep46-tga-jpeg-png-script-draft-2026-12-20.md),
used verbatim. Final flat position (color-first order, sections.json
is the single source of truth): **Episode 46**, in the Image Codecs
section (45–51) of the 125-episode order. Card hue:
hue(46) = ((46−1)×137.508) mod 360 = 67.9°.

RENUMBER HISTORY: prepped through Dec 21, 2026 as Episode 71 under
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
VERBATIM (791 words, 4 beats: 1 Targa, Simplicity Itself · 2 JPEG,
the Lossy Standard · 3 PNG, the Lossless Answer · 4 Three Formats,
Three Promises; 14/9/9/9 sentences). Draft-facts hedges honored
exactly: the TGA definer disagreement (AT&T EPICenter vs Truevision)
is left unresolved and unnamed in the narration; the RFC 2083 month
is not given; no JPEG compression ratio is stated (Wikipedia's
"typically 10:1" deliberately unused, as Ep45). Facts are anchored
in source.md. Pronunciation: JPEG "jay-peg" throughout the takes.
American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per beat
in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 76.60 / 87.24 / 78.64 /
77.00 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.12, 2: 0.40, 3: 0.43}
brings the first three joins to ≈0.73 s of air, bridged by the
room-tone bed exactly as in the neighbours' build_umbrella.py.
Loudness: the series chain (compressor + measured loudnorm +
delivered-domain trim), −16 LUFS / TP −1.5 target, applied by
build_umbrella at build time — takes are stored raw, as in every
produced episode. Timings: timings.json from faster-whisper word
timestamps aligned to the DISPLAY script ("small" model repeatedly
OOM-killed under the Dec 21 VM production load; "base" fallback
used, recorded in timings.json's source field). PRODUCTION FIX:
make_timings.py gained a spoken-form expansion for ISO 10918 —
"ten thousand, nine hundred and eighteen" (the "-1" is unspoken) —
without which the alignment crashed on this beat; the DCT chip
anchor in make_clips.py was corrected to word 22 of beat 2,
sentence 4 ("...transform, the DCT.") after verification against
the real word_starts.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plate
(1280×720, 24 fps, 10.000 s, dark photographic register, no people,
no readable text; frame read visually at prep): plate-darkroom.mp4
(photographer's darkroom desk, prints and film under a tungsten
lamp — generated for this episode). Programmatic overlays carry the
information: the TGA header/pixel layout and RLE packet diagram,
the JPEG channel split, 8×8 blocks, DCT and quantization, zigzag
readout, the PNG filter/Deflate/alpha treatment, and the three
promise cards; designation chips (T.81, 10918-1, DCT) land on their
spoken words (timings.json word onsets, verified).

## COVER VERIFICATION (owner requirement — from the rendered cards
themselves, frames read at 4.6 s, FINAL color-first numbers)
- Landscape intro card: "Episode 46" and "TGA/JPEG/PNG" seen
  exactly, Title Case. Saturated-pixel circular mean hue 96.2° →
  implied base sting hue 28.3° (96.2 − 67.9 rotation), consistent
  with the series base (≈25–30°) — hue OK.
- Portrait intro card: "TGA/JPEG/PNG" (title only, by design on
  portrait cards), same green identity — own card confirmed, hue OK.
- Outro cards regenerated at the 67.9° episode rotation in
  landscape and portrait.

## INPUTS (verified Dec 21, 2026)
- script.md (verbatim draft), source.md, chapters.md.
- Takes in audio-umbrella/ (sizes/durations above).
- timings.json (atempo 0.92; speech ends 82.652 / 94.500 / 85.174 /
  83.413 fitted).
- Segments (fitted take + TAIL_PAD): 83.38 / 95.23 / 85.91 / 83.70 s;
  plain total 348.22 s.
- Subtitles in subtitles/ (8 SRTs + the English Studio SRT) and
  translated scripts script.<lang>.md — machine-draft translations,
  sentence-aligned [14,9,9,9] in every language. English cues: 99.
- Portrait caption panels in panels/ (beat1–4.ass, ASR-anchored).
- Clips: clips/beat1–4.mp4 rendered by make_clips.py at full segment
  length (resumable renderer state in frames_anim/); plate in
  clips/ as above.

## DEVIATIONS FROM THE DRAFT
None in the narration. Episode number changed 71 → 46 by the
owner's color-first order after prep began; cards and records
updated, narration untouched. Two production-code fixes (10918
expansion; DCT chip word index) — no script or narration change.

## Trim, build and deeper trim — Dec 29–30, 2026

- Dec 29, 2026: trimmed per the length gate (791 → 636 words, all
  four beats re-recorded, faster-whisper small timings) and built
  complete on the Mac: landscape 303.300 s, portrait 303.367 s,
  8 subtitle streams. OVER the 5:00 gate — deliberately NOT
  packaged. The Dec 29 pass also fixed eight frame-audit items in
  make_clips.py/panels.py; five further source-only frame fixes were
  pushed to make_clips.py after that build and were not in the
  Dec 29 finals.
- Dec 30, 2026, owner ruling ("Trim Ep89 and Ep90 deeper per the
  sketches"): deeper trim 636 → 609 words (beats 161/150/157/141;
  sentences unchanged at 12/9/9/7). Beat 1 closer tightened; beat 2
  lost the trailing "as the Y prime C b C r episodes covered"
  clause; beat 4 lost "and anything with an alpha channel" and the
  closing clause "having refused the one lever that makes
  photographs small". The same cuts were applied to all seven
  translation tables. Pre-trim sources and finals backed up in
  files/hidden_files/image-codecs-deeper-trim-backup-2026-12-30/
  (md5-manifested).
- Beats 1, 2 and 4 re-recorded whole (Rueful Umbrella); timings
  re-derived on the Mac with faster-whisper small ([12, 9, 9, 7]).
  No anchor remaps needed (no word anchor pointed into the changed
  sentences).
- Rebuilt on the Mac: make_clips re-rendered ALL FOUR beats from
  the current source, so the five post-Dec 29 source-only frame
  fixes are in these finals; a full frame re-audit at every
  sentence start plus the previously audited sites is clean.
  Finals: landscape 294.833 s, portrait 294.833 s, 8 subtitle
  streams each — under the gate.
- Packaged at files/publishing/staging/image-codecs-section/
  ep90-tga-jpeg-png/ with all 16 subtitle files (the seven
  non-English studio files derived at packaging via the +10.000 s
  shift, byte-verified against the build's English studio file).
  Staging dispatch goes through the parent agent.
