# What is OpenColorIO? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py →
build_umbrella.py → make_subtitles.py → join_umbrella.py) to rebuild
everything into `out/`.

Produced Dec 21, 2026 (PREP ONLY, per the owner's Dec 21, 2026
09:58 ruling: all inputs completed and verified in this folder;
the finals are built by the owner's single Mac build_all run —
Mac finals are the canonical masters) under the owner's
production go for the full remaining queue (Dec 21, 2026), on the
approved draft (files/doc-review/ep64-opencolorio-script-draft-2026-12-20.md), used verbatim.
Final flat position (definitive map, Dec 21, 2026): **Episode
64**, in the Color in Software section (64–69) of the
108-episode order. Card hue: hue(64) = ((64−1)×137.508) mod 360
= 23.0°.

STATUS (Dec 21, 2026): RENDER-READY PREP. Every production input
is in place and verified (checklist below); the final
build/join has NOT been run on the VM, by the owner's prep-only
ruling. Expected finals once build_all runs on the Mac:
opencolorio-episode-landscape-with-intro-outro.mp4 and
opencolorio-episode-portrait-native-with-intro-outro.mp4 in out/,
plain narration 339.21 s, with-intro-outro ≈ 357.8 s
landscape / ≈ 358.5 s portrait.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026,
used VERBATIM (798 words, 4 beats: 1 Every Tool for Itself · 2 One Config to Carry the Answers · 3 Born at a Studio, Given to the Industry · 4 Version Two, and the Cargo;
[9, 11, 5, 7] sentences). Draft-facts hedges honored exactly; facts are
anchored in source.md. Spelling follows the owner's Dec 20, 2026
rule: American "color" in all show text.

## DEVIATIONS FROM THE DRAFT
None in the narration.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 82.6 / 92.3 / 63.1 / 72.6 s;
fitted at ATEMPO 0.92. TAIL_PAD {1: 0.21, 2: 0.38, 3: 0.47, 4: 0.45} brings the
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
Cinematic-first per the owner's Dec 14, 2026 ruling: an animated photographic glow field (dark-suite register,
drifting color light, no people, no readable text) under
programmatic overlays: the four-application mismatched-frame
chain converging to one answer, the config.ocio document anatomy,
the 2003–2011–2019 timeline, and the version-2 built-in configs
with the ACES cargo handoff.
Designation chips land on their spoken words (timings.json word
onsets). Clips are rendered at FULL segment length (30 fps,
1280×720) in clips/ — no looping in the build. Portrait segments
are derived from the landscape segments by build_umbrella.py
(blurred-pad pattern, as in the neighbours); there are no
separate portrait clips, per the current series pattern.

## COVER VERIFICATION (owner requirement — from the rendered
cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 64" and "What is OpenColorIO?" seen
  exactly, Title Case. Saturated-pixel circular mean hue
  47.8° → implied base sting hue 24.8° (47.8 − 23.0
  rotation), consistent with the series base (≈25–30° measured
  on produced episodes) — hue OK.
- Portrait intro card: "What is OpenColorIO?" only (title-only by design on
  portrait cards), same motif and hue family — own card
  confirmed.

## RENDER-READY CHECKLIST (verified Dec 21, 2026)
- script.md — verbatim against the approved draft (machine-diffed).
- audio-umbrella/beat1–4.mp3 — Rueful Umbrella takes (durations above).
- timings.json — ASR sentence/word onsets, [9, 11, 5, 7] sentences.
- panels.py — DISPLAY captions + TAIL_PAD {1: 0.21, 2: 0.38, 3: 0.47, 4: 0.45}.
- panels/beat1–4.ass — landscape caption files generated.
- clips/beat1–4.mp4 — full-segment-length animated clips (see durations in the prep report).
- intro-card.mp4 / intro-card-portrait.mp4 / outro-card-landscape.mp4 / outro-card-portrait.mp4 — generated at hue 23.0°.
- subtitles/opencolorio.<lang>.srt ×8 (en/es/fr/it/pa/pt-br/pt-pt/zh) + opencolorio.en.studio.srt; script.<lang>.md ×7 — sentence-aligned machine-draft translations [9, 11, 5, 7] in every language.
- chapters.md — from the analytic segment durations.
- build.py / build_umbrella.py / make_clips.py / make_subtitles.py / join_umbrella.py / make_timings.py — the standard chain, in folder.
- NOT SYNCED to the Mac by the 10-minute cron (push explicitly): intro/outro cards, timings.json, script.md, subtitles/, script.<lang>.md, chapters.md, manifest.md, source.md, panels/.
