# What is Image Codec Fundamentals? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Image Codecs section ("Go", Dec 21, 2026, full production queue), on
the approved draft
(files/doc-review/ep45-image-codec-fundamentals-script-draft-2026-12-20.md),
used verbatim. Final flat position (color-first order, sections.json
is the single source of truth): **Episode 45**, opening the Image
Codecs section (45–51) of the 125-episode order. Card hue:
hue(45) = ((45−1)×137.508) mod 360 = 290.4°.

RENUMBER HISTORY: prepped through Dec 21, 2026 as Episode 70 under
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
VERBATIM (789 words, 4 beats: 1 What a Codec Is · 2 Lossy and
Lossless · 3 Why Compression Works at All · 4 The Shared Recipe;
13/13/13/10 sentences). Draft-facts hedges honored exactly: no
compression ratio is stated anywhere; no transform or block-size
specifics appear on screen (those are Episode 46's material). Facts
are anchored in source.md. Spelling follows the owner's rule:
American "color" in all show text; caption DISPLAY text normalizes
the draft's British spellings ("Neighboring", not "Neighbouring") —
narration audio is untouched.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per beat
in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 76.20 / 76.16 / 76.64 /
81.96 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.36, 2: 0.40, 3: 0.30}
brings the first three joins to ≈0.73 s of air, bridged by the
room-tone bed exactly as in the neighbours' build_umbrella.py.
Loudness: the series chain (compressor + measured loudnorm +
delivered-domain trim), −16 LUFS / TP −1.5 target, applied by
build_umbrella at build time — takes are stored raw, as in every
produced episode. Timings: timings.json from faster-whisper word
timestamps aligned to the DISPLAY script (the "small" model was
repeatedly OOM-killed under the Dec 21 VM production load; the
"base" model fallback was used, recorded in timings.json's source
field; sentence counts and word onsets verified against the script).

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plates
(1280×720, 24 fps, 10.000 s, dark photographic register, no people,
no readable text; frames read visually at prep): plate-printwall.mp4
(gallery wall, one large landscape print — generated for this
episode), plate-sky.mp4 and plate-stage.mp4 (reused from the BC6H /
OpenEXR preps). Programmatic overlays carry the information: the
pixel-value grid, the encoder/decoder flow, the lossless/lossy lanes
with generation loss, the spatial/statistical redundancy bars and
the perception bars, and the four-step recipe panels; designation
chips land on their spoken words (timings.json word onsets).

## COVER VERIFICATION (owner requirement — from the rendered cards
themselves, frames read at 4.6 s, FINAL color-first numbers)
- Landscape intro card: "Episode 45" and "Image Codec Fundamentals"
  seen exactly, Title Case. Saturated-pixel circular mean hue
  316.1° → implied base sting hue 25.7° (316.1 − 290.4 rotation),
  consistent with the series base (≈25–30°) — hue OK.
- Portrait intro card: "Image Codec Fundamentals" (title only, by
  design on portrait cards), same magenta identity — own card
  confirmed, hue OK.
- Outro cards regenerated at the 290.4° episode rotation in
  landscape and portrait.

## INPUTS (verified Dec 21, 2026)
- script.md (verbatim draft), source.md, chapters.md.
- Takes in audio-umbrella/ (sizes/durations above).
- timings.json (atempo 0.92; speech ends 82.457 / 82.457 / 82.870 /
  88.870 fitted).
- Segments (fitted take + TAIL_PAD): 83.19 / 83.18 / 83.60 / 89.09 s;
  plain total 339.06 s.
- Subtitles in subtitles/ (8 SRTs + the English Studio SRT) and
  translated scripts script.<lang>.md — machine-draft translations,
  sentence-aligned [13,13,13,10] in every language. English cues: 100.
- Portrait caption panels in panels/ (beat1–4.ass, ASR-anchored).
- Clips: clips/beat1–4.mp4 rendered by make_clips.py at full segment
  length (resumable renderer state in frames_anim/); plates in
  clips/ as above.

## DEVIATIONS FROM THE DRAFT
None in the narration. DISPLAY-only American-spelling normalization
("Neighbouring" → "Neighboring") in caption text. Episode number
changed 70 → 45 by the owner's color-first order after prep began;
cards and records updated, narration untouched.

## TRIM + FIRST BUILD — Dec 29, 2026 (OVER GATE — NOT PACKAGED, NOT STAGED)

Trim per the owner's Dec 29, 2026 ruling ("Trim per the sketches,
then build and stage"), spec in
files/hidden_files/image-codecs-trim-spec-2026-12-29/trim-spec.json,
applied verbatim. Pre-trim backup (VM sources + Mac beat clips,
MD5SUMS verified):
files/hidden_files/image-codecs-trim-backup-2026-12-29/image-codec-fundamentals/

- Words per beat: 196→154, 196→164, 198→172, 199→162 (total
  789→652). Sentences per beat: [13,13,13,10]→[10,11,11,9].
- All 4 beats re-recorded whole (Rueful Umbrella, VM
  umbrella_record.py). New raw takes 60.80 / 63.44 / 71.96 / 71.48 s.
- Translations rewritten in make_subtitles.py for all 7 languages
  to the new sentence sets [10,11,11,9]; unchanged English
  sentences kept their existing translations, changed/merged
  sentences re-drafted in the same register.
- Timings re-run on the Mac with faster-whisper small (source
  field confirms); sentence counts [10,11,11,9].
- Cards regenerated (title only, no episode number): hue_for =
  224.7° (v2 nominal); measured saturated-pixel mean hue 254.7°,
  implied base 30.0°, consistent with the series base (~25–30°).
- Visual fixes in make_clips.py (Dec 27 patterns), with every
  sentence anchor and word_start remapped to the new sentence
  layout: (a) beat 2 generation-loss caption moved off the encode
  grids into its own zone right of them, two stacked lines (M5/M2);
  (b) beat 3 gold line "Compression is not magic" moved y130→168,
  clear of the headline (M4 minimum-gap stagger); (c) beat 4
  closing chips — _chip shrink-to-fit (M6, also fixes both titles
  inside their boxes, no mutual overlap, nothing off frame),
  entropy chip box shifted (940→930, 1220→1210), panel-4 footer
  "Common: short · Rare: long" shrink-fitted inside its panel.
  M1 hdr_gate applied to all four beat-start headlines. No British
  spellings in drawn text.
- Mac build under the shared lock: make_clips → clean_all →
  build_all, SUMMARY OK, JOIN DONE. Finals (Mac canonical, pulled
  back to VM out/, md5-verified): landscape with-intro-outro
  309.067 s, portrait with-intro-outro 309.100 s, 8 subtitle
  streams in both.
- **OVER THE 5:00 GATE by ~9.1 s.** The trimmed narration's
  delivered pace (652 words over ~292 s of fitted segments) ran
  slower than the prep estimate. Per the standing gate rule the
  episode was NOT packaged and NOT staged; it awaits the owner's
  ruling (deeper trim of ~25–30 words, or a per-episode override).
- Frame audit of the landscape final at every sentence start (41
  frames) + beat-start transition frames + portrait spot checks:
  the three audited collisions above are gone; header pills sit
  alone in the top zone until 2.9 s and headlines are fully in at
  3.8 s. Two pre-existing, previously unaudited overlaps remain
  for the next pass: beat 2's "Bit for bit" chip covers the last
  value (208) of the lossless output row; beat 3's "Statistical
  redundancy" chip top edge grazes the headline tail ("…others").
  Also noted: beat 4 panel titles are wider than their panels
  (text extends past the panel edges onto the background, legible,
  no collision).
- EN SRT verified: first cues match the new beat-1 text; the
  build's en.studio.srt is the plain track shifted by exactly the
  10.000 s intro card.

## Deeper trim — Dec 30, 2026

- Owner ruling Dec 30, 2026 ("Trim Ep89 and Ep90 deeper per the
  sketches"): the Dec 29 build landed at 309.067 s, over the 5:00
  gate, and was never packaged. Pre-trim sources and finals backed
  up in files/hidden_files/image-codecs-deeper-trim-backup-2026-12-30/
  (md5-manifested).
- Narration cut 652 → 624 words (beats 154/164/149/157; sentences
  10/11/10/9). Beat 3: the callback sentence "You have already seen
  that the eye is not a measuring instrument." dropped; the
  spend/save sentence's trailing clause dropped; the closer
  tightened ("Compression is not magic: a careful account…").
  Beat 4: "leaving the rest near zero" dropped from the transform
  sentence. The same cuts were applied to all seven translation
  tables; per-beat sentence alignment re-verified.
- Beats 3–4 re-recorded whole (Rueful Umbrella); timings re-derived
  on the Mac with faster-whisper small ([10, 11, 10, 9] sentences).
  Beat-3 anchors remapped for the dropped sentence (A[9]→A[8],
  A[10]→A[9], w_fin now word 4 of sentence 10).
- The three Dec 29 frame defects fixed in the same pass: the beat-2
  "Bit for bit" chip moved up to (880, 168, 1150, 240), clear of the
  lossless output row's last value; the beat-3 "Statistical
  redundancy" chip moved down to (800, 132, 1180, 220), clear of the
  headline tail; beat-4 panel titles now shrink-to-fit inside their
  panels. All three verified in the new final's frames.
- Rebuilt on the Mac (make_clips re-rendered all four beats from
  source, then clean_all + build_all under the build lock).
  Finals: landscape 291.433 s, portrait 291.500 s, 8 subtitle
  streams each — under the gate. Full frame re-audit at every
  sentence start plus the three fixed sites: clean.
- Packaged at files/publishing/staging/image-codecs-section/
  ep89-image-codec-fundamentals/ with all 16 subtitle files (the
  seven non-English studio files derived at packaging via the
  +10.000 s shift, byte-verified against the build's English studio
  file). Staging dispatch goes through the parent agent.
