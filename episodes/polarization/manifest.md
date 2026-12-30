# What is Polarization? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 20–22, 2026 under the owner's production order for the
Photography and Cameras batch ("Go ahead and…", on the batch
delivery), on the approved draft
(files/doc-review/ep29-polarization-script-draft-2026-12-20.md),
used verbatim except for the owner-ordered renumber updates below.
Final flat position (COLOR-FIRST map as landed by the central
renumber pass, Dec 21–22, 2026): **Episode 76**, in Light and
Perception (71–79) of the 125-episode order. Card hue:
hue(76) = ((76−1)×137.508) mod 360 = 233.1°.

RENUMBER HISTORY (all by owner order): drafted at Episode 29 in
the 101-episode map, then 36, 37, 39 as Displays grew, 98 when the
phenomena moved to the closing Light section, 105 with the
standalone Optics section, 40 in the definitive Light-before-
Optics map, and finally **76** in the COLOR-FIRST order.

STATUS (Dec 22, 2026): BUILT AND VERIFIED ON THE VM, finals
collected in files/out/. Mac finals remain the canonical masters
under the standing workflow.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026
(4 beats: 1 The Wave Has a Direction · 2 Reflection Polarizes:
The Secret Life of Glare · 3 The Photographer's Filter · 4 The
Screen You Are Watching Runs on It; 11/9/7/10 sentences).
Draft-facts hedges honored exactly: a polarizer passes "about
half" the light (never printed as 50%); Brewster "about
fifty-three" for water, "about fifty-six" for glass. Facts are
anchored in source.md. Spelling follows the owner's Dec 20, 2026
rule: American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded with
build-tools/umbrella_record.py. Raw takes 82.36 / 86.20 / 80.88 /
79.88 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.19, 2: 0.14,
3: 0.21} brings the first three joins to ≈0.73 s of air, bridged
by the room-tone bed exactly as in the neighbours'
build_umbrella.py. Loudness: the series chain (compressor +
measured loudnorm + delivered-domain trim), −16 LUFS / TP −1.5
target. Beat 2's take is the Dec 22, 2026 whole-beat re-record at
the final wording (see the XREF FIX note below for the fix's
approval and text history; the take in this folder was recorded
Dec 22 at the identical approved wording and run through the
full standard timings pass, so the folder is internally
consistent).

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plates
(1280×720, 10.00 s, dark photographic register, no people, no
readable text): plate-glare.mp4, plate-lcd.mp4. Programmatic
overlays carry the information: designation chips land on their
spoken words (timings.json word onsets).

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s)
- Portrait final (out/polarization-episode-portrait-native-with-
  intro-outro.mp4) opens with THIS episode's own portrait card
  (regenerated centrally at the COLOR-FIRST number): frame at
  4.6 s of the final file read visually — "What is Polarization?"
  exactly, Title Case (title only, by design on portrait cards),
  saturated-pixel circular mean hue 262.0° → implied base sting
  hue 28.9° (262.0 − 233.1 rotation), consistent with the series
  base (≈25–30°) — own card confirmed, hue OK for Episode 76.

## FINALS (verified Dec 22, 2026)
- out/polarization-episode-landscape-with-intro-outro.mp4 —
  375.57 s, 1280×720, 41,171,960 bytes, exactly 8 subtitle
  tracks (en default; es/fr/it/pa/pt-br/pt-pt/zh), collected to
  files/out/.
- out/polarization-episode-portrait-native-with-intro-outro.mp4 —
  375.60 s, 720×1280, 31,220,339 bytes, exactly 8 subtitle
  tracks, burned captions, collected to files/out/.
- Segments (plain cuts): 89.80 / 93.85 / 88.13 / 86.92 s; plain
  total 358.71 s.
- Chapters in chapters.md. Subtitle files in subtitles/
  (8 SRTs + the English Studio SRT) and translated scripts
  script.<lang>.md — machine-draft translations, sentence-aligned
  [11,9,7,10] in every language.

## DEVIATIONS FROM THE DRAFT
One, by owner order (the renumbering): beat 2's cross-reference
names Reflection's episode number; the final recorded wording
carries "Episode Seventy-Two's" (Reflection = 72 in the
COLOR-FIRST order), applied identically in panels.py, script.md
and all seven subtitle languages. Everything else is verbatim
from the approved draft. Build notes: the umbrella was completed
with a seg-level resume wrapper around the unmodified
build_umbrella.py (identical commands; completed segments whose
durations already matched were not re-encoded), and the two
with-intro-outro joins were completed by running
join_umbrella.py's exact norm + crossfade + embed steps
manually (same commands, filters and settings) after repeated
cell-wide OOM kills and runtime restarts aborted the scripted
join under fleet contention; outputs verified identical in
structure (durations, 8 tracks).

## XREF FIX — Dec 21, 2026 (central renumber pass note, preserved)
- Beat 2: "Episode thirty-six's mirror story, retold by the wave" — the Reflection reference, corrected to "Episode Seventy-Two's" under the color-first order (one of the 24 mechanical fixes approved by François, Dec 21, 2026, 21:00 EST; files/doc-review/color-first-xref-audit-2026-12-21.md).
- Method: whole-beat re-record (Rueful Umbrella via umbrella_record.py; sub-sentence fragment — a standalone phrase take would carry fragment prosody). Take: 86.88s raw → 87.68s raw.
- timings: beat 2 re-derived with make_timings.py's align_beat() (word timestamps; speech_end 94.761) and merged into timings.json; beats 1/3/4 entries unchanged. NOTE: after three OOM kills of the faster-whisper small model under fleet memory pressure, beat 2 was computed with the documented fallback — faster-whisper BASE (its ASR cache entry for this take is therefore base-derived). Beats 1/3/4 remain small-derived.
- Subtitles regenerated — all 8 tracks carry "Episode Seventy-Two's" (fr "soixante-douze", es "setenta y dos", it "settantadue", pt "setenta e dois", zh "第七十二集", pa "ਬਹੱਤਰ"). script.md, panels.py (NARR; DISPLAY derives) and make_subtitles.py tables updated; script.<lang>.md ×7 regenerated.
- clips/beat2.mp4 re-rendered at the new segment length from the new timings. Finals NOT rebuilt — they ride the next Mac build run.

## TRIM + VISUAL PASS — Dec 26, 2026 (owner ruling)

Owner: "way too long — cut it down by 2 minutes, focus on what
polarizers are for, nicer animation," plus the amendment that the
episode must not front-run the Screens section. Produced per
`files/doc-review/polarization-trim-plan-2026-12-26.md`:
narration 806 → 540 words (25 sentences: 8/9/5/3), all four beats
re-recorded whole (Rueful Umbrella), timings re-derived, subtitles
regenerated in all 8 tracks (last cue 00:04:03,323; plain cut
243.32 s; expected final ≈ 4:20 with cards, vs 375.53 s before).
Beat 4 retitled "The Screen in Your Pocket" (59-word self-contained
LCD coda; the 196-word display-section lecture, the RGB-subpixel
material and every section-pointer are cut). Beat 2's stale
"Episode Seventy-Two" Fresnel reference corrected to Episode
Thirty-One (flagged in the trim plan for owner veto before the
build). make_clips.py rebuilt: computed luminance-keyed glare
attenuation (Malus transmission) on beats 2–3, traveling-ray gate
on beat 1, alpha-drawn Malus beam, single-band rule (fixes the
shipped overlapping band lines), re-spaced LCD stack labels
(fixes the shipped label collision). DejaVu fonts bundled under
fonts/ for Mac parity. NOT built on the VM — Mac build pending;
staged upload W8BiF2yaK5Q needs replacement staging after it.

## VETO REVERT — Dec 26, 2026 (owner ruling, 19:04 EST)

The owner VETOED the trim's Ep72 → Ep31 citation correction above.
Beat 2's Fresnel sentence is restored VERBATIM from the pre-trim
script — "Go back to Episode Seventy-Two's Fresnel bookkeeping: at
a slanted surface, the two polarizations of light do not reflect
equally." — in script.md, panels.py NARR and all seven
make_subtitles.py translation tables (fr "soixante-douze", es
"setenta y dos", it "settantadue", pt-br/pt-pt "setenta e dois",
zh "第七十二集", pa "ਬਹੱਤਰ"); the rest of trimmed beat 2 is
unchanged. Beat 2 re-recorded WHOLE (Rueful Umbrella; raw take
77.72 s vs the trim take's 79.40 s), timings re-derived (beat-2
speech_end 83.913; beats 1/3/4 untouched), subtitles regenerated
in all 8 tracks (last cue 00:04:01,497). New numbers: narration
541 words; beat-2 segment 84.62 s (was 86.44); plain cut 241.50 s;
expected final ≈ 258 s ≈ 4:18 with cards. Chapters: beats 3/4 now
start 2:38 / 3:46. The stale citation stays BY OWNER RULING — a
known, owner-accepted inaccuracy, closed-by-veto in the xref
audits; do NOT re-raise it as an open defect. NOT built on the
VM — Mac build pending; staged upload W8BiF2yaK5Q needs
replacement staging after it.
