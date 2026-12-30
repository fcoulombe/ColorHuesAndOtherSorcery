# What is Color in Blender? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py →
build_umbrella.py → make_subtitles.py → join_umbrella.py) to rebuild
everything into `out/`.

Produced Dec 21, 2026 (PREP ONLY, per the owner's Dec 21, 2026
09:58 ruling: all inputs completed and verified in this folder;
the finals are built by the owner's single Mac build_all run —
Mac finals are the canonical masters) under the owner's
production go for the full remaining queue (Dec 21, 2026), on the
approved draft (files/doc-review/ep67-color-in-blender-script-draft-2026-12-20.md), used verbatim.
Final flat position (definitive map, Dec 21, 2026): **Episode
67**, in the Color in Software section (64–69) of the
108-episode order. Card hue: hue(67) = ((67−1)×137.508) mod 360
= 75.5°.

STATUS (Dec 21, 2026): RENDER-READY PREP. Every production input
is in place and verified (checklist below); the final
build/join has NOT been run on the VM, by the owner's prep-only
ruling. Expected finals once build_all runs on the Mac:
blender-color-episode-landscape-with-intro-outro.mp4 and
blender-color-episode-portrait-native-with-intro-outro.mp4 in out/,
plain narration 328.60 s, with-intro-outro ≈ 347.1 s
landscape / ≈ 347.9 s portrait.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026,
used VERBATIM (778 words, 4 beats: 1 The Pipeline Hiding in the Free Tool · 2 Textures In, Renders Out · 3 Filmic: Teaching the View Manners · 4 AgX, and Borrowing a Studio's Config;
[10, 8, 9, 8] sentences). Draft-facts hedges honored exactly; facts are
anchored in source.md. Spelling follows the owner's Dec 20, 2026
rule: American "color" in all show text.

## DEVIATIONS FROM THE DRAFT
ONE FLAG (narration recorded VERBATIM per pipeline rule, flagged
for the owner): Beat 1 says Blender's color management is built
on "the library from two episodes ago" — OpenColorIO is Episode
64, which is THREE episodes before this one (67). The same beat's
closing line ("the same architecture the last three episodes
built") correctly spans 64–66, and the referent is unambiguous in
context, but the "two episodes ago" phrase is off by one against
the final 108-episode map. Recorded as drafted; the correction is
the owner's call (one-line re-record of beat 1 if he wants it).

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 75.8 / 82.0 / 67.6 / 75.3 s;
fitted at ATEMPO 0.92. TAIL_PAD {1: 0.5, 2: 0.5, 3: 0.3, 4: 0.47} brings the
first three joins to ≈0.73 s of air, bridged by the room-tone
bed exactly as in the neighbours' build_umbrella.py. Loudness:
the series chain in build_umbrella.py (compressor + measured
loudnorm + delivered-domain trim), −16 LUFS / TP −1.5 target,
applied at build time; raw takes measure ≈ −22 LUFS integrated
(TTS level, pre-normalization, as in the neighbours).
ASR NOTE: timings.json word onsets were produced under extreme
VM contention (a dozen production agents at once) with the
faster-whisper "tiny" model after repeated OOM kills of the
"small" model — the same fallback other section agents in this
wave used (their *-asr-base-cache / *-asr-cache-tiny folders).
Sentence counts, monotonicity and speech-end tails were verified
against the fitted takes; chip onsets were spot-checked.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling: an animated photographic glow field (dark-suite register) under
programmatic overlays: the images-in / scene-linear / view flow,
the lamp-doubling linearity demonstration, the texture conversion
and EXR discipline, plain-vs-Filmic sky strips, and the AgX
desaturation-to-white path with the Filmic-deprecated and Khronos
PBR Neutral cards and the $OCIO config swap.
Designation chips land on their spoken words (timings.json word
onsets). Clips are rendered at FULL segment length (30 fps,
1280×720) in clips/ — no looping in the build. Portrait segments
are derived from the landscape segments by build_umbrella.py
(blurred-pad pattern, as in the neighbours); there are no
separate portrait clips, per the current series pattern.

## COVER VERIFICATION (owner requirement — from the rendered
cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 67" and "What is Color in Blender?" seen
  exactly, Title Case. Saturated-pixel circular mean hue
  102.1° → implied base sting hue 26.6° (102.1 − 75.5
  rotation), consistent with the series base (≈25–30° measured
  on produced episodes) — hue OK.
- Portrait intro card: "What is Color in Blender?" only (title-only by design on
  portrait cards), same motif and hue family — own card
  confirmed.

## RENDER-READY CHECKLIST (verified Dec 21, 2026)
- script.md — verbatim against the approved draft (machine-diffed).
- audio-umbrella/beat1–4.mp3 — Rueful Umbrella takes (durations above).
- timings.json — ASR sentence/word onsets, [10, 8, 9, 8] sentences.
- panels.py — DISPLAY captions + TAIL_PAD {1: 0.5, 2: 0.5, 3: 0.3, 4: 0.47}.
- panels/beat1–4.ass — landscape caption files generated.
- clips/beat1–4.mp4 — full-segment-length animated clips (see durations in the prep report).
- intro-card.mp4 / intro-card-portrait.mp4 / outro-card-landscape.mp4 / outro-card-portrait.mp4 — generated at hue 75.5°.
- subtitles/blender-color.<lang>.srt ×8 (en/es/fr/it/pa/pt-br/pt-pt/zh) + blender-color.en.studio.srt; script.<lang>.md ×7 — sentence-aligned machine-draft translations [10, 8, 9, 8] in every language.
- chapters.md — from the analytic segment durations.
- build.py / build_umbrella.py / make_clips.py / make_subtitles.py / join_umbrella.py / make_timings.py — the standard chain, in folder.
- NOT SYNCED to the Mac by the 10-minute cron (push explicitly): intro/outro cards, timings.json, script.md, subtitles/, script.<lang>.md, chapters.md, manifest.md, source.md, panels/.

## XREF FIX — Dec 21, 2026 (color-first audit)
- Beat 1: "the library from two episodes ago" → "three episodes ago" (OCIO is Ep28; Blender is Ep31 — three back). One of the 24 mechanical fixes approved by François (Dec 21, 2026, 21:00 EST) from files/doc-review/color-first-xref-audit-2026-12-21.md.
- Method: whole-beat re-record (Rueful Umbrella via umbrella_record.py; the changed phrase is a sub-sentence fragment — a standalone phrase take would carry fragment prosody). New beat1 take 75.76s raw (was 75.84s).
- timings.json re-derived (make_timings.py, faster-whisper ASR; only beat1 re-ASR'd, cache hit for beats 2–4). Subtitles regenerated — all 8 tracks carry the corrected reference (fr "trois épisodes", es "tres episodios", it "tre episodi", pt "três episódios", zh "三集之前", pa "ਤਿੰਨ ਐਪੀਸੋਡ"). script.md, panels.py (NARR; DISPLAY derives), make_subtitles.py tables and script.<lang>.md ×7 updated.
- chapters.md boundaries unchanged; clips unchanged (fitted Δ −0.09s). Finals NOT rebuilt — they ride the next Mac build run.
