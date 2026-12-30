# What is Shutter Speed? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 20–21, 2026 under the owner's production order for the
Photography and Cameras batch ("Go ahead and…", on the batch
delivery), on the approved draft
(files/doc-review/ep42-shutter-speed-script-draft-2026-12-20.md),
used verbatim. Final flat position (definitive map, Dec 21, 2026):
**Episode 53**, in the Cameras section (52–57) of the 108-episode
order. Card hue: hue(53) = ((53−1)×137.508) mod 360 = 310.4°.

RENUMBER HISTORY (all by owner order): drafted at Episode 42 in
the 101-episode map, then 37 when the phenomena moved to the
closing Light section, 44 when a standalone Optics and Lenses
section was inserted, and finally **53** in the definitive
Dec 21, 2026 map (Light before Optics; Photography renamed
Cameras; series total 108). The narration contains no
episode-number references, so no re-recording was needed; the
intro/outro cards were regenerated at hue(53) and the episode
built at the definitive number.

STATUS (Dec 21, 2026): BUILT AND VERIFIED ON THE VM at the
definitive number, finals collected in files/out/. Mac finals
remain the canonical masters under the standing workflow.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026,
used VERBATIM (805 words, 4 beats: 1 A Number That Is a Length
of Time · 2 Curtains, Leaves, and Lines of Pixels · 3 The Frame
Is Not an Instant · 4 Sync Speed, and the Law That Fails at the
Edges; 8/11/12/13 sentences). Draft-facts hedges honored exactly:
sync speed is given as a RANGE ("around a two hundredth to a two
hundred and fiftieth"), never one body's number; leaf shutters
"most stop near a five hundredth"; no readout-speed figures are
stated; the marked 1/125 is shown as really 1/128. Facts are
anchored in source.md. Spelling follows the owner's Dec 20, 2026
rule: American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 20, 2026 with
build-tools/umbrella_record.py. Raw takes 73.20 / 71.24 / 76.96 /
76.64 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.51, 2: 0.21,
3: 0.00} brings the first three joins to ≈0.73 s of air, bridged
by the room-tone bed exactly as in the neighbours'
build_umbrella.py. Loudness: the series chain (compressor +
measured loudnorm + delivered-domain trim), −16 LUFS / TP −1.5
target.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plates
(1280×720, 10.00 s, dark photographic register, no people, no
readable text): plate-trails.mp4 (waterfall long exposure),
plate-propeller.mp4, plate-flash.mp4. Programmatic overlays
carry the information: designation chips land on their spoken
words (timings.json word onsets); the curtain/leaf/readout
mechanics are genuinely diagrammatic and stay drawn.
BUILD FIX (Dec 21, 2026): beat 2's readout sweep rectangle
crashed PIL at the modulo wrap (sweep < y0+3); the rectangle's
bottom is now clamped to y0+3 — a ≤3 px sliver on wrap frames,
no visible change.

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 53" and "What is Shutter
  Speed?" seen exactly, Title Case. Saturated-pixel circular
  mean hue 336.1° → implied base sting hue 25.7° (336.1 − 310.4
  rotation), consistent with the series base (≈25–30° measured
  on produced Ep21/Ep30 cards) — hue OK.
- Portrait final (out/shutter-speed-episode-portrait-native-
  with-intro-outro.mp4) opens with THIS episode's own portrait
  card: frame at 4.6 s of the final file shows "What is Shutter
  Speed?" (title only, by design on portrait cards), mean hue
  337.5° → implied base 27.1° — own card confirmed, hue OK.

## FINALS (verified Dec 21, 2026)
- out/shutter-speed-episode-landscape-with-intro-outro.mp4 —
  341.73 s, 1280×720, 26,188,567 bytes, exactly 8 subtitle
  tracks (en default; es/fr/it/pa/pt-br/pt-pt/zh), collected to
  files/out/.
- out/shutter-speed-episode-portrait-native-with-intro-outro.mp4 —
  341.80 s, 720×1280, 21,527,480 bytes, exactly 8 subtitle
  tracks, burned captions, collected to files/out/.
- Segments (plain cuts): 80.13 / 77.72 / 83.72 / 83.32 s; plain
  total 324.89 s.
- Chapters in chapters.md. Subtitle files in subtitles/
  (8 SRTs + the English Studio SRT) and translated scripts
  script.<lang>.md — machine-draft translations, sentence-aligned
  [8,11,12,13] in every language.

## DEVIATIONS FROM THE DRAFT
None in the narration. The episode number changed three times
by owner order (42 → 37 → 44 → 53) as the section structure was
rebuilt; cards and records were updated each time. Two earlier
build attempts were lost (one OOM-killed in make_clips while
builds ran in parallel, one stopped by the beat-2 sweep bug
above); the successful build ran alone after the fix. No spoken
or drawn cross-reference exists in this episode, so nothing
else moved.

## FINAL CARD RE-JOIN — Dec 22, 2026
The finals above were originally joined with the previous map's
cards. On Dec 22, 2026 the intro/outro cards in this folder were
regenerated at the FINAL flat number — **Episode 92**
(hue(92) = 273.2°) — and the finals were re-joined from the
unchanged plains (segments, narration and subtitles untouched).
Re-verified after the re-join: landscape final 341.73 s / 26,196,377 bytes,
portrait final 341.80 s / 21,523,419 bytes, exactly 8 subtitle tracks each; the
portrait final's opening frame (4.6 s) is this episode's own
card at the final number — saturated-pixel circular mean hue
300.0° → implied base sting hue 26.8° (series base
≈25–30°) — hue OK. The re-joined finals are the ones collected
in files/out/.

## SPLIT — Dec 28, 2026 (owner-approved, doc-review/cameras-trim-proposals-2026-12-28.md)
This episode is now **Episode 56** in the 172-episode order. Original Beat 3
("The Frame Is Not an Instant") moved whole to the new Episode 57,
**What is Rolling Shutter?** (episodes/rolling-shutter/) — its recorded take,
subtitle text and beat text unchanged there. The parent keeps Beats 1, 2 and
(old) 4, trimmed 601 → 532 words built (plan 528 ±6): Beat 1 196→171,
Beat 2 199→178 (incl. the seam repair in S11: "…that gap gets the next
episode to itself"), Beat 4 206→183; all three beats re-recorded whole
(Rueful Umbrella, Dec 28, 2026). Closing line survives verbatim: "It is the
one that decides what time does to a picture." Visuals reworked to the
Dec 26–27 genuine-3D bar: a 3D focal-plane rig (curtains sweeping a sensor,
propeller turning in front, slit as a travelling band of light) opens the
episode; Beat 2's curtain/leaf/readout mechanics are rebuilt in 3D on the
same rig; Beat 3's (old Beat 4) sync passage is the same rig firing a flash
pulse through the slit. Cards regenerated title-only at Cameras position 5
(hue v2 nominal 19.5°). Originals backed up at
files/hidden_files/cameras-trim-split-backup-2026-12-28/shutter-speed/.

## FINALS — split build (Dec 28, 2026, Mac, SUMMARY-equivalent: chain completed, JOIN DONE)
- out/shutter-speed-episode-landscape-with-intro-outro.mp4 — 239.23 s,
  8 subtitle tracks, md5 5136adc2cd6a2cf74970afd7f8fc0640 (Mac final,
  byte-identical in files/out/ and in the staging package).
- out/shutter-speed-episode-portrait-native-with-intro-outro.mp4 —
  239.30 s, 8 subtitle tracks, md5 0df30ab3cdbfc41a161df141578d0dab.
- Segments (plain cuts): 71.99 / 72.60 / 77.61 s; plain total 222.20 s.
- Cards: nominal hue 19.5° (Cameras position 5, v2); measured on the
  final: intro 43.8° / outro 43.8° (matched; +24.3° sting offset).
- Narration: 532 words (171 / 178 / 183). Chapters in chapters.md.
- Staging package refreshed: publishing/staging/cameras-section/
  ep56-shutter-speed/ (master, 16 SRTs, thumbnail, description with
  Ep55 ← / Ep57 → chains).

## CINEMATIC REDO — Dec 28, 2026 (owner redirect, visuals only)
The Dec 28 split build's software-rendered 3D rig was rejected by the
owner ("Can't you just use the cinematic?"). Rebuilt the Ep1 way:
photographic plates as the base register, mechanics composited in.
Changed file: `make_clips.py` only (pre-redo copy in
files/hidden_files/cinematic-redo-backup-2026-12-28/). Narration,
takes, timings, subtitle text/timings, cards and hues unchanged.
- Opening (Beat 1, was the Python focal-plane rig): the dusk
  plate-propeller plate with the curtain slit composited as a
  travelling band of light across the plate (feathered warm edges,
  curtain fields in graded shadow), propeller turning in the scene.
- Beat 2 conversions: slow/fast focal-plane passages = the same
  propeller plate + curtain grade; leaf passage = plate-aperture
  (photographic aperture blades, copied from episodes/f-number) with
  a feathered iris matte opening/closing over the blades; readout
  passage = propeller plate with a cool read grade behind a glowing
  read line sweeping line by line.
- Beat 3 sync passage (was the rig firing a flash): plate-flash with
  the slit treatment over it; the flash pulse is multiplicative, so
  it lifts the plate's own texture through the slit.
Rebuilt on the Mac (build.py chain, stale beat clips removed first,
ffmpeg-full first in PATH; inputs md5-verified both sides). Proof
frames: files/hidden_files/cinematic-redo-backup-2026-12-28/proof/.

## FINALS — cinematic redo (Dec 28, 2026, Mac, JOIN DONE)
- out/shutter-speed-episode-landscape-with-intro-outro.mp4 —
  239.23 s (pre-redo 239.23 s — unchanged), 8 subtitle tracks,
  md5 f495df438e617f7cb4ac9c3485d71b2f (Mac final, byte-identical in
  files/out/ and in the staging package).
- out/shutter-speed-episode-portrait-native-with-intro-outro.mp4 —
  239.30 s, 8 subtitle tracks, md5 8455f08c3bc7c73ece521406aa00f075.
- Cards untouched (card files predate the redo); measured on the new
  final: intro 44.3° / outro 44.3° (matched; pre-redo measure 43.8°
  by the earlier sampling method).
- Staging package refreshed (master + thumbnail only):
  publishing/staging/cameras-section/ep56-shutter-speed/ —
  description and packaged subtitles unchanged.
