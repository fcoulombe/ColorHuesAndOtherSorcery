# What is White Balance? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 20–21, 2026 under the owner's production order for the
Photography and Cameras batch ("Go ahead and…", on the batch
delivery), on the approved draft
(files/doc-review/ep33-white-balance-script-draft-2026-12-20.md —
the draft-file renumber pass renames it to match the final
number), used verbatim. Final flat position (definitive map,
Dec 21, 2026): **Episode 57**, in the Cameras section (52–57) of
the 108-episode order. Card hue: hue(57) = ((57−1)×137.508)
mod 360 = 140.4°.

RENUMBER HISTORY (all by owner order): drafted and first built
as Episode 33, then shifted +7 (Displays deep-dives) to 40, +3
(Shutter Speed/ISO/Contrast inserted) to 43, +1 (Display
Calibration) to 44, +2 (CRT and Plasma) to 46; on Dec 21, 2026
the camera episodes moved to 41 in the 101-episode Light-split
map, to 48 when a standalone Optics and Lenses section was
inserted, and finally to **57** in the definitive map (Light
before Optics; Photography renamed Cameras; series total 108).
The narration contains no episode-number references, so no
re-recording was needed; the intro/outro cards were regenerated
at hue(57) and the episode built at the definitive number.

STATUS (Dec 21, 2026): BUILT AND VERIFIED ON THE VM at the
definitive number, finals collected in files/out/. Mac finals
remain the canonical masters under the standing workflow.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026,
used VERBATIM (4 beats: 1 Light Has a Temperature, and the Scale
Runs Backwards · 2 Your Eye Cheats, and the Sensor Refuses To ·
3 The Correction Is Three Volume Knobs · 4 Where the Decision
Lives: Film, Raw, and the Right to Change Your Mind; 8/9/9/10
sentences). Draft-facts hedges honored exactly: kelvin figures
are approximations on screen ("≈2,700 K", "≈3,200 K"); candle
light is "under two thousand kelvin"; noon daylight is "near
five thousand six hundred" and was NOT "corrected" to D65
(6,500 K is the overcast-sky figure). Facts are anchored in
source.md. Spelling follows the owner's Dec 20, 2026 rule:
American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 20, 2026 with
build-tools/umbrella_record.py. Raw takes 74.96 / 73.88 / 81.28 /
76.48 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.36, 2: 0.14,
3: 0.43} brings the first three joins to ≈0.73 s of air, bridged
by the room-tone bed exactly as in the neighbours'
build_umbrella.py. Loudness: the series chain (compressor +
measured loudnorm + delivered-domain trim), −16 LUFS / TP −1.5
target.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling.
Programmatic overlays carry the information: designation chips
land on their spoken words (timings.json word onsets); the
kelvin ladder and the three-knob correction are genuinely
diagrammatic and stay drawn.

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 57" and "What is White
  Balance?" seen exactly, Title Case. Saturated-pixel circular
  mean hue 167.7° → implied base sting hue 27.3° (167.7 − 140.4
  rotation), consistent with the series base (≈25–30° measured
  on produced Ep21/Ep30 cards) — hue OK.
- Portrait final (out/white-balance-episode-portrait-native-
  with-intro-outro.mp4) opens with THIS episode's own portrait
  card: frame at 4.6 s of the final file shows "What is White
  Balance?" (title only, by design on portrait cards), mean hue
  167.6° → implied base 27.2° — own card confirmed, hue OK.

## FINALS (verified Dec 21, 2026)
- out/white-balance-episode-landscape-with-intro-outro.mp4 —
  351.25 s, 1280×720, 14,387,776 bytes, exactly 8 subtitle
  tracks (en default; es/fr/it/pa/pt-br/pt-pt/zh), collected to
  files/out/.
- out/white-balance-episode-portrait-native-with-intro-outro.mp4 —
  351.30 s, 720×1280, 12,863,928 bytes, exactly 8 subtitle
  tracks, burned captions, collected to files/out/.
- Segments (plain cuts): 81.88 / 80.46 / 88.85 / 83.22 s; plain
  total 334.42 s.
- Chapters in chapters.md. Subtitle files in subtitles/
  (8 SRTs + the English Studio SRT) and translated scripts
  script.<lang>.md — machine-draft translations, sentence-aligned
  [8,9,9,10] in every language.

## DEVIATIONS FROM THE DRAFT
None in the narration. The episode number changed seven times
by owner order (33 → 40 → 43 → 44 → 46 → 41 → 48 → 57) as the
Displays, Photography/Cameras and Light sections were
restructured; cards and records were updated each time. No
spoken or drawn cross-reference exists in this episode, so
nothing else moved.

## FINAL CARD RE-JOIN — Dec 22, 2026
The finals above were originally joined with the previous map's
cards. On Dec 22, 2026 the intro/outro cards in this folder were
regenerated at the FINAL flat number — **Episode 96**
(hue(96) = 103.3°) — and the finals were re-joined from the
unchanged plains (segments, narration and subtitles untouched).
Re-verified after the re-join: landscape final 351.25 s / 14,393,742 bytes,
portrait final 351.30 s / 12,866,312 bytes, exactly 8 subtitle tracks each; the
portrait final's opening frame (4.6 s) is this episode's own
card at the final number — saturated-pixel circular mean hue
130.8° → implied base sting hue 27.5° (series base
≈25–30°) — hue OK. The re-joined finals are the ones collected
in files/out/.

VISUAL REDO (Dec 28, 2026, owner redirect 10:47 EST — cinematic
plates, no bare Python renders): opening rebuilt on the forge
photographic plate (clips/plate-forge.mp4); the billet's glow is
re-graded per frame to the Planck color computed from the
module's own planck_rgb (CIE 1931 CMF integration) along the same
900-6600 K ramp, kelvin ruler drawn over the plate, hedges
intact. Beat 2 redone as two computed grades of the SAME lamplit
plate (clips/plate-mixed.mp4): sensor = plate multiplied by the
2700 K Planck color; adapted = warmth-weighted von Kries gains
against that lamp color (page reads white, window side keeps its
blue). Beat 3: gray-world gains computed from the room plate's own
average (0.889, 1.0, 0.776) applied as a grade on the plate; lawn
failure on a photographic lawn plate (clips/plate-lawn.jpg, new)
graded by its own computed average (1.112, 1.0, 2.824). Beat 4
drawn raw/JPEG panels unchanged. Narration, takes, timings,
subtitle text/timings, cards and hues untouched (all 9 SRT md5s
identical to pre-redo). Mac rebuild verified: landscape and
portrait with-intro-outro 297.833333 s (pre-redo 297.83 s, delta
0.00, <=300.0 gate OK), 8 subtitle tracks, card hues unchanged
(cards not modified). Staging package refreshed (master +
thumbnail only):
files/publishing/staging/cameras-section/ep64-white-balance/.
