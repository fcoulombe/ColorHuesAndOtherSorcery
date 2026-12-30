# What are Hardware Image Codecs (DXT/ASTC)? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Image Codecs section ("Go", Dec 21, 2026, full production queue), on
the approved draft
(files/doc-review/ep47-hardware-image-codecs-script-draft-2026-12-20.md),
used verbatim. Final flat position (color-first order, sections.json
is the single source of truth): **Episode 47**, in the Image Codecs
section (45–51) of the 125-episode order. Card hue:
hue(47) = ((47−1)×137.508) mod 360 = 205.4°.

RENUMBER HISTORY: prepped through Dec 21, 2026 as Episode 72 under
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
VERBATIM (783 words, 4 beats: 1 A Texture Cannot Wait · 2 Small
Blocks, One Fixed Rate · 3 Two Endpoints and a Code · 4 The Rate
Becomes a Dial; 11/10/10/11 sentences). Draft-facts hedges honored
exactly: BC1's 8:1 is stated against the 32-bit source (not
Wikipedia's 6:1 against 24-bit); ASTC 3D footprints, dual-plane and
the HDR profile are NOT added. Facts are anchored in source.md.
American "color" in all show text; caption DISPLAY text normalizes
the draft's British spelling ("neighbors", not "neighbours") —
narration audio is untouched.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per beat
in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 73.88 / 68.32 / 72.76 /
72.48 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.34, 2: 0.30, 3: 0.25}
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
no readable text or logos; frame read visually at prep):
plate-gpu.mp4 (macro of an unbranded graphics card — heatsink,
copper heat pipes, PCB, fan — generated for this episode).
Programmatic overlays carry the information: the random-access
texel requests and the block decoded at the touch point, the
fixed-bits block bars (flat sky vs detailed face), the BC1
endpoint-line anatomy (two 5-6-5 endpoints, 2-bit codes), the
BC2/BC3 alpha doubling, BC4/BC5, and the ASTC footprint ladder
(8.00 down to 0.89 bits per texel) with the rate dial; designation
chips (OpenGL, Vulkan) land on their spoken words (timings.json
word onsets, verified).

## COVER VERIFICATION (owner requirement — from the rendered cards
themselves, frames read at 4.6 s, FINAL color-first numbers)
- Landscape intro card: "Episode 47" and "Hardware Image Codecs
  (DXT/ASTC)" seen exactly, Title Case (title wraps to two lines).
  Saturated-pixel circular mean hue 231.1° → implied base sting
  hue 25.7° (231.1 − 205.4 rotation), consistent with the series
  base (≈25–30°) — hue OK.
- Portrait intro card: "Hardware Image Codecs (DXT/ASTC)" (title
  only, by design on portrait cards), same blue identity — own
  card confirmed, hue OK.
- Outro cards regenerated at the 205.4° episode rotation in
  landscape and portrait.

## INPUTS (verified Dec 21, 2026)
- script.md (verbatim draft), source.md, chapters.md.
- Takes in audio-umbrella/ (sizes/durations above).
- timings.json (atempo 0.92; speech ends 79.913 / 73.826 / 78.609 /
  78.457 fitted).
- Segments (fitted take + TAIL_PAD): 80.64 / 74.56 / 79.34 / 78.78 s;
  plain total 313.32 s.
- Subtitles in subtitles/ (8 SRTs + the English Studio SRT) and
  translated scripts script.<lang>.md — machine-draft translations,
  sentence-aligned [11,10,10,11] in every language. English cues: 89.
- Portrait caption panels in panels/ (beat1–4.ass, ASR-anchored).
- Clips: clips/beat1–4.mp4 rendered by make_clips.py at full segment
  length (resumable renderer state in frames_anim/); plate in
  clips/ as above.

## DEVIATIONS FROM THE DRAFT
None in the narration. DISPLAY-only American-spelling normalization
("neighbours" → "neighbors") in caption text. Episode number
changed 72 → 47 by the owner's color-first order after prep began;
cards and records updated, narration untouched.

## TRIM + FIRST BUILD — Dec 29, 2026 (owner ruling: trim per the sketches, then build and stage)

- Backup: files/hidden_files/image-codecs-trim-backup-2026-12-29/hardware-image-codecs/ (VM sources + Mac beat clips, MD5SUMS.txt verified).
- Trim spec: files/hidden_files/image-codecs-trim-spec-2026-12-29/trim-spec.json key "hardware-image-codecs", used verbatim. Words per beat 199/188/194/202 → 162/153/173/167 (total 783 → 655); sentences [11,10,10,11] → [10,9,10,8]. All 4 beats re-recorded whole (Rueful Umbrella, build-tools/umbrella_record.py; raw takes 59.60 / 56.88 / 66.04 / 60.92 s).
- Translations rewritten in make_subtitles.py for all 7 languages to the new sentence sets [10,9,10,8] (unchanged sentences reuse the Dec 21 translations; changed sentences are machine drafts in the same register). panels.py _display needed no new replacements (new spoken forms all covered).
- Timings re-run on the Mac with faster-whisper small (timings.json source: "make_timings.py (faster-whisper small, word timestamps)"); counts [10,9,10,8]; pulled back md5-verified (83db2809c0c718354f87acbf622bc907).
- Cards regenerated (title only, NO episode number): hue_for('hardware-image-codecs') = 139.7° (v2 nominal); rendered-frame check: title "Hardware Image Codecs (DXT/ASTC)" only; saturated-pixel circular mean hue 167.2° → implied base 27.5°, consistent with the series base (≈25–30°).
- Visual fixes in make_clips.py (Dec 27 patterns): M1 hdr_gate on all four beat-start headlines (beat 3's pre-A[1] phase); M6 shrink-to-fit in _chip; beat 1 gold sub-line y 130 → 152 (M4, was striking the headline); beat 2 picture caption re-anchored to frame centre (was clipped at the left edge) and end-gated at A[6], "Random access" chip end-gated at A[6] and its sub-line shortened to the surviving narration (M5), red price line end-gated at A[7] (M4/M5, was striking the caption line); beat 4 chip row (rate dial / OpenGL ES 3.2 / Vulkan) end-gated at A[7] so the closing band line owns y=610 alone (M5). Anchor remaps for the new sentence layout: beat 2 band A[8]/A[9] → A[7]/A[8] (cut sentence "Every block pays the same"); beat 4 dial chip A[7] → A[4], ladder caption A[4] → A[3]+2.0 s, word_start(4,8,9)/(4,8,17) → word_start(4,5,13) "OpenGL" / word_start(4,5,21) "Vulkan", closing band A[10] → A[7]; beat 3 headline text updated to the new sentence ("…for the four-by-four block"). Beat 1 anchors unchanged (merge was in the final sentence only). No British spellings in drawn text.
- Mac build under the shared build lock (waited ~7 min for a sibling build): stale clips/frames_anim deleted, make_clips.py, clean_all.py, build_all.py — SUMMARY OK, joins passing. Finals (Mac canonical): landscape with-intro-outro 282.533 s, portrait with-intro-outro 282.533 s — both ≤ 300.0 s, 8 subtitle streams each. Segment durations 65.157 / 62.218 / 72.075 / 66.314 s.
- Frame audit on the Mac finals: frames at every sentence start of every beat (landscape) + beat-start series (local 0.3/1.5/2.9/3.8) + portrait beats 1 and 4 sentence starts — all audited collisions gone, no new text-on-text collisions; chips land on their spoken words (Random access, OpenGL ES 3.2, Vulkan verified against the new word onsets). EN SRT first cues match the new beat-1 text.
- VM mirror completed (md5-verified): out/ finals, subtitles/ (9 files), script.<lang>.md (7). Staging package: files/publishing/staging/image-codecs-section/ep91-hardware-image-codecs/ (landscape master md5 d423b72d025961b48117d3739c5b0896, 16 subtitle files — generated en.studio.srt byte-identical to the build's own, thumbnail.png from the master at 6.5 s, description.txt with new chapters 0:10 / 1:15 / 2:17 / 3:29). chapters.md updated. Nothing uploaded.
