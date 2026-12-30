# What is Reflection? — build manifest

## SPLIT — Dec 26, 2026 (Light and Perception split, Package A)

This episode was re-cut from 4 beats to **2 beats** as
**Episode 31** (165-episode order): beats 1–2 stay here
(**383 words**, 9 + 9 sentences), and the former beats 3–4
moved to the new **Fresnel Effect episode (Ep32)** in
`episodes/fresnel-effect/`, inherited verbatim there (413
words). Changes landed in this folder: panels.py (NARR /
TITLES / DISPLAY → beats 1–2; TAIL_PAD {1: 0.30} — beat 2 is
now last and carries no pad), timings.json (beats 1–2 only,
atempo 0.92 kept), audio/ + audio-umbrella/ (beats 1–2 only;
beats 3–4 copied to fresnel-effect, byte sizes verified, then
removed here), build_umbrella.py (NBEATS=2, HEADERS = the two
titles, TAIL_PAD {1: 0.30}, EP_LABEL ""), build.py (Ep31,
2 beats), make_clips.py (beat1/beat2 + machinery only;
TAIL_PAD {1: 0.30}; font fix — DejaVu bundled in fonts/ and
resolved episode-local first; clips/plate-road.mp4 is now
unreferenced and left in place), make_subtitles.py (tables →
beats 1–2 rows, all 7 translation languages; titles dict →
2 entries; re-run Dec 26, 2026 — cue counts in the Package A
report), script.md / chapters.md (2 beats; chapters 0:10 /
1:22), source.md (kept whole — the Fresnel notes interleave
with the Reflection notes and are not cleanly separable).
TAIL_PAD is identical in panels.py, build_umbrella.py and
make_clips.py: {1: 0.30}.

CARDS: intro/outro cards in this folder are the pre-split
4-beat episode's cards — **pending regeneration centrally**
(title-only, no episode number, per the Dec 26, 2026 card
ruling). The finals under out/ are the pre-split 4-beat
builds and are STALE for Ep31; no rebuild was run in
Package A (proof frames only).

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 20, 2026 under the owner's production order for the
Photography and Cameras section ("Go ahead and…", on the batch
delivery), on the approved draft
(files/doc-review/ep25-reflection-script-draft-2026-12-20.md — the
draft-file renumber pass renames it to match the final number),
used verbatim. Final flat position (definitive map, Dec 21, 2026):
**Episode 36**, in the Light and Perception section (35–43) of the
108-episode order. Card hue: hue(36) = ((36−1)×137.508) mod 360
= 132.8°.

RENUMBER HISTORY (all by owner order): drafted and first built
Dec 20, 2026 as Episode 25 (hue 60.2°), then shifted +7 (Displays
deep-dives) to 32, +1 (Display Calibration) to 33, +2 (CRT and
Plasma) to 35; on Dec 21, 2026 the phenomena moved to the closing
Light section at 94, then to 101 when a standalone Optics and
Lenses section was inserted, and finally to **36** when Light
moved up before Optics and Photography was renamed Cameras
(definitive Dec 21, 2026 map, series total 108). The narration
contains no episode-number references, so no re-recording was
ever needed; each time, the intro/outro cards were regenerated
at the new hue and the finals re-joined (segments unchanged).

STATUS (Dec 21, 2026): BUILT AND VERIFIED ON THE VM at the
definitive number, finals collected in files/out/. Mac finals
remain the canonical masters under the standing workflow.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026,
used VERBATIM (796 words, 4 beats: 1 The Bounce, and Its One Law ·
2 The Untidy Bounce That Shows Us Everything · 3 Fresnel: How Much
Bounces at All · 4 Why Metal Shines Colored and Plastic Shines
White; 9/9/10/9 sentences). Draft-facts hedges honored exactly:
the Fresnel figure is never printed more precisely than "about
four percent" / "about two percent"; the metals beat stays
qualitative (no F0 values). Facts are anchored in source.md.
Spelling follows the owner's Dec 20, 2026 rule: American "color"
in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 20, 2026 with
build-tools/umbrella_record.py. Raw takes 66.8 / 75.76 / 77.44 /
75.36 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.30, 2: 0.19,
3: 0.34} brings the first three joins to ≈0.73 s of air, bridged
by the room-tone bed exactly as in the neighbours'
build_umbrella.py. Loudness: the series chain (compressor +
measured loudnorm + delivered-domain trim), −16 LUFS / TP −1.5
target.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plates
(1280×720, 24 fps, 10.000 s, dark photographic register, no
people, no readable text): plate-lake.mp4 (mountain lake mirror),
plate-road.mp4 (wet asphalt glare). Programmatic overlays carry
the information: designation chips land on their spoken words
(timings.json word onsets); the mirror-ray geometry, the
roughness ladder, the Fresnel curve and the metal/plastic split
are genuinely diagrammatic and stay drawn.

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 36" and "What is Reflection?"
  seen exactly, Title Case. Saturated-pixel circular mean hue
  159.6° → implied base sting hue 26.8° (159.6 − 132.8 rotation),
  consistent with the series base (≈25–30° measured on produced
  Ep21/Ep30 cards) — hue OK.
- Portrait final (out/reflection-episode-portrait-native-with-
  intro-outro.mp4) opens with THIS episode's own portrait card:
  frame at 4.6 s of the final file shows "What is Reflection?"
  (title only, by design on portrait cards), mean hue 159.5° →
  implied base 26.7° — own card confirmed, hue OK.

## FINALS (verified Dec 21, 2026, after the Ep36 re-join)
- out/reflection-episode-landscape-with-intro-outro.mp4 —
  338.92 s, 1280×720, 15,354,965 bytes, exactly 8 subtitle
  tracks (en default; es/fr/it/pa/pt-br/pt-pt/zh), collected to
  files/out/.
- out/reflection-episode-portrait-native-with-intro-outro.mp4 —
  339.00 s, 720×1280, 12,960,532 bytes, exactly 8 subtitle
  tracks, burned captions, collected to files/out/.
- Segments (plain cuts): 72.91 / 82.62 / 84.56 / 82.01 s; plain
  total 322.10 s.
- Chapters in chapters.md. Subtitle files in subtitles/
  (8 SRTs + the English Studio SRT) and translated scripts
  script.<lang>.md — machine-draft translations, sentence-aligned
  [9,9,10,9] in every language.

## DEVIATIONS FROM THE DRAFT
None in the narration. The episode number changed six times by
owner order (25 → 32 → 33 → 35 → 94 → 101 → 36) as the Displays,
Photography/Cameras and Light sections were restructured; cards
and records were updated each time, and the finals re-joined at
each locked number. No spoken or drawn cross-reference exists in
this episode, so nothing else moved.

## FINAL CARD RE-JOIN — Dec 22, 2026
The finals above were originally joined with the previous map's
cards. On Dec 22, 2026 the intro/outro cards in this folder were
regenerated at the FINAL flat number — **Episode 72**
(hue(72) = 43.1°) — and the finals were re-joined from the
unchanged plains (segments, narration and subtitles untouched).
Re-verified after the re-join: landscape final 338.92 s / 15,351,706 bytes,
portrait final 339.00 s / 12,956,773 bytes, exactly 8 subtitle tracks each; the
portrait final's opening frame (4.6 s) is this episode's own
card at the final number — saturated-pixel circular mean hue
72.0° → implied base sting hue 28.9° (series base
≈25–30°) — hue OK. The re-joined finals are the ones collected
in files/out/.
