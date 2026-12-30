# What is ISO? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 20–21, 2026 under the owner's production order for the
Photography and Cameras batch ("Go ahead and…", on the batch
delivery), on the approved draft
(files/doc-review/ep44-iso-script-draft-2026-12-20.md), used
verbatim. Final flat position (COLOR-FIRST map, Dec 21, 2026):
**Episode 91**, in the Cameras section (88–93) of the 108-episode
order. Card hue: hue(91) = ((91−1)×137.508) mod 360 = 135.7°.

RENUMBER HISTORY (all by owner order): drafted at Episode 44 in
the 101-episode map, then 39 when the phenomena moved to the
closing Light section, 46 when a standalone Optics and Lenses
section was inserted, 55 in the definitive Light-before-Optics
map, and finally **91** in the COLOR-FIRST order (Dec 21, 2026).
The narration contains no episode-number references, so no
re-recording was needed. NOTE: the intro/outro cards joined into
the finals below are the Ep55 cards (hue 225.4°); the central
renumber pass is regenerating all cards at the COLOR-FIRST
numbers — this episode's finals will need a re-join at the Ep91
card when it lands (segments and subtitles are unaffected).

STATUS (Dec 21, 2026): BUILT AND VERIFIED ON THE VM, finals
collected in files/out/ (card re-join at Ep91 pending the
central card regeneration). Mac finals remain the canonical
masters under the standing workflow.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026,
used VERBATIM (802 words, 4 beats: 1 On Film, the Number Was
True · 2 On a Sensor, the Number Is Gain · 3 The Noise Was Never
the ISO's Fault · 4 Invariance, Second Natives, and the Honest
Relabel; 8/11/12/8 sentences). Draft-facts hedges honored
exactly: the ISO-invariance wording is carried EXACTLY as
drafted and never strengthened on screen — "mostly true", "past
some setting", "a property of a sensor's readout design, not a
law of nature", "a measurement, not a promise"; ISO 5800 is
spoken "I S O fifty-eight hundred"; the dual native ISOs are
800 and 5000 (cinema camera unnamed). Facts are anchored in
source.md. Spelling follows the owner's Dec 20, 2026 rule:
American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 20, 2026 with
build-tools/umbrella_record.py. Raw takes 66.48 / 70.44 / 72.24 /
87.40 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.19, 2: 0.40,
3: 0.32} brings the first three joins to ≈0.73 s of air, bridged
by the room-tone bed exactly as in the neighbours'
build_umbrella.py. Loudness: the series chain (compressor +
measured loudnorm + delivered-domain trim), −16 LUFS / TP −1.5
target.
BUILD NOTE: this folder's make_timings.py carries a local fix —
_expand_number crashed on ASR digit tokens ≥2000; spoken-form
cases were added (5800→fifty eight hundred, 6400→sixty four
hundred, 5000→five thousand, 10000→ten thousand, 800→eight
hundred, 100→a hundred).

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plates
(1280×720, 10.00 s, dark photographic register, no people, no
readable text): plate-film.mp4, plate-night.mp4. Programmatic
overlays carry the information: designation chips land on their
spoken words (timings.json word onsets).

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s)
- The card joined into the current finals is the Ep55 card:
  landscape frame shows "Episode 55" and "What is ISO?" exactly,
  Title Case; saturated-pixel circular mean hue 255.6° → implied
  base sting hue 30.2° (255.6 − 225.4 rotation), consistent with
  the series base (≈25–30°) — hue OK for Ep55.
- Portrait final (out/iso-episode-portrait-native-with-intro-
  outro.mp4) opens with THIS episode's own portrait card: frame
  at 4.6 s of the final file shows "What is ISO?" (title only,
  by design on portrait cards), mean hue 254.6° → implied base
  29.2° — own card confirmed.
- The Ep91 card (hue 135.7°) will be verified the same way after
  the central regeneration and re-join.

## FINALS (verified Dec 21, 2026)
- out/iso-episode-landscape-with-intro-outro.mp4 —
  340.33 s, 1280×720, 18,037,029 bytes, exactly 8 subtitle
  tracks (en default; es/fr/it/pa/pt-br/pt-pt/zh), collected to
  files/out/.
- out/iso-episode-portrait-native-with-intro-outro.mp4 —
  340.34 s, 720×1280, 15,019,024 bytes, exactly 8 subtitle
  tracks, burned captions, collected to files/out/.
- Segments (plain cuts): 72.51 / 77.01 / 78.86 / 95.01 s; plain
  total 323.39 s.
- Chapters in chapters.md. Subtitle files in subtitles/
  (8 SRTs + the English Studio SRT) and translated scripts
  script.<lang>.md — machine-draft translations, sentence-aligned
  [8,11,12,8] in every language.
- JOIN NOTE: the two with-intro-outro joins were completed by
  running join_umbrella.py's exact norm + xfade + embed steps
  manually (same commands, filters and settings) after repeated
  cell-wide OOM kills aborted the scripted join under fleet
  contention (66 production episodes building in parallel);
  outputs verified identical in structure (durations, 8 tracks).

## DEVIATIONS FROM THE DRAFT
None in the narration. The episode number changed four times
by owner order (44 → 39 → 46 → 55 → 91) as the section structure
was rebuilt; cards and records were updated each time, and the
final COLOR-FIRST card regeneration + re-join is with the
central renumber pass. No spoken or drawn cross-reference
exists in this episode, so nothing else moved.

## FINAL CARD RE-JOIN — Dec 22, 2026
The finals above were originally joined with the previous map's
cards. On Dec 22, 2026 the intro/outro cards in this folder were
regenerated at the FINAL flat number — **Episode 94**
(hue(94) = 188.2°) — and the finals were re-joined from the
unchanged plains (segments, narration and subtitles untouched).
Re-verified after the re-join: landscape final 340.33 s / 18,052,611 bytes,
portrait final 340.34 s / 15,009,150 bytes, exactly 8 subtitle tracks each; the
portrait final's opening frame (4.6 s) is this episode's own
card at the final number — saturated-pixel circular mean hue
216.0° → implied base sting hue 27.8° (series base
≈25–30°) — hue OK. The re-joined finals are the ones collected
in files/out/.

## SPLIT REWORK — Dec 28, 2026 (Episode 60)
Per files/doc-review/cameras-trim-proposals-2026-12-28.md (Ep58 plan,
owner-approved): the episode was trimmed 802 → 529 words and its
former Beat 4 split off as Episode 61, What is ISO Invariance?
- Beats 1–3 re-recorded whole (Rueful Umbrella) with the approved
  compressions ONLY: Beat 1 S5 50→36, S6 33→25 (159 words);
  Beat 2 S2 43→33, S11 21→15 (183); Beat 3 S10 38→29 (187).
  Survivals verbatim: "On film, the number was simply true",
  "What moves is gain", "Not one extra photon is caught", both
  photon-count examples, and the Beat 1 S1 quote of Exposure's
  Beat 4 S1 (exact). New close is Beat 3's last pair.
- Translations for the five changed sentences updated in all
  seven languages in make_subtitles.py (script.<lang>.md
  regenerated by the build).
- Visuals: NEW genuine-3D opening — photon3d.NightStreet (3D
  night street, photons accumulate per sensor pixel in real
  Poisson fashion, wobble measured off the counts) carries
  Beat 1's first three sentences; Beat 2's flat gain chain is
  replaced by photon3d.PixelWell (3D pixel well: photons →
  electrons → gain stage, readouts computed from the sim);
  Beat 3's panel rows carry computed Poisson grids with measured
  wobbles (±1% / ±9% at panel time, matching the spoken 1% / 10%).
  Text patterns per doc-review/text-fix-patterns-2026-12-27.md.
- Cards regenerated at Cameras position 9 (hue v2 nominal 209.6;
  measured intro/outro 235.8°/235.8°). TAIL_PAD re-measured from
  the new takes: {1: 0.23, 2: 0.30}.
- FINALS (Mac-built, md5-verified to this folder's out/):
  landscape with-intro-outro 230.83 s, 8 subtitle tracks;
  portrait native with-intro-outro, 8 tracks. Staging package:
  publishing/staging/cameras-section/ep60-iso/.


## Visual redirect (Dec 28, 2026, owner: "use the cinematic")

The bare-Python 3D renders first built for this rework
(photon3d night street / pixel well) were DISCARDED on the
owner's redirect. Final visuals are the Ep1 way: cinematic
photographic plates carry every scene, computed elements
composited in (photonplate.py). Beat 1 opening = the night
street plate (plate-night.mp4) with the Poisson photon
accumulation composited into it (counts taken off the plate's
own luminance; the image builds sparse/wobbly and settles;
wobble readouts measured). Beat 2 = the gain chain composited
over the dimmed night plate; the doubling is acted out on the
plate itself (same crop at file gain x1 vs x2). Beat 3 =
unchanged plate + computed Poisson grids (grid shifted to
x=880 for sub-line clearance). Final master md5
292746a4926d0d1f989b2d67dc7ac4df, 230.83 s, 8 subtitle tracks,
hues 235.8/235.8. Package:
publishing/staging/cameras-section/ep60-iso/ (refreshed with
the cinematic master).
