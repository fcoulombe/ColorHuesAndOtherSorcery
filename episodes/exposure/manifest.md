# What is Exposure? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 20–22, 2026 under the owner's production order for the
Photography and Cameras batch ("Go ahead and…", on the batch
delivery), on the approved draft
(files/doc-review/ep31-exposure-script-draft-2026-12-20.md), used
verbatim except for the owner-ordered renumber updates below.
Final flat position (COLOR-FIRST map as landed by the central
renumber pass, Dec 21–22, 2026): **Episode 91**, opening the
Cameras section proper (capture trio 88–90, cameras 91–96) of
the 125-episode order. Card hue: hue(91) = ((91−1)×137.508)
mod 360 = 135.7°.

RENUMBER HISTORY (all by owner order): drafted at Episode 31 in
the 101-episode map, then 38, 39, 41 as Displays grew, 36 when
Photography shrank around Optics, 43 with the standalone Optics
section, 52 in the definitive Light-before-Optics map, 88 in the
first COLOR-FIRST order, and finally **91** when the Cameras
capture trio landed at 88–90.

STATUS (Dec 22, 2026): BUILT AND VERIFIED ON THE VM, finals
collected in files/out/. Mac finals remain the canonical masters
under the standing workflow.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026
(4 beats: 1 The Definition Is One Line; the Craft Is the Rest ·
2 Stops, and the Two Honest Controls · 3 Exposure Value: One
Number for the Light Itself · 4 The Third Control, and Where to
Stand in the Range; 9/10/9/11 sentences). Draft-facts hedges
honored exactly: indoor light as the span "between EV five and
seven"; the ISO hedge "mostly amplification" survives. Facts
are anchored in source.md. Spelling follows the owner's
Dec 20, 2026 rule: American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded with
build-tools/umbrella_record.py. Raw takes 73.08 / 72.64 / 75.88 /
82.16 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.30, 2: 0.21,
3: 0.25} brings the first three joins to ≈0.73 s of air, bridged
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
readable text): plate-snow.mp4, plate-overlook.mp4. Programmatic
overlays carry the information: designation chips land on their
spoken words (timings.json word onsets). Beat 2's drawn label
carries the final-map reference "Depth of field — Episode 93's
whole visit".

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s)
- Landscape final frame read visually: "Episode 91" and "What
  is Exposure?" exactly, Title Case; saturated-pixel circular
  mean hue 162.7° → implied base sting hue 27.0° (162.7 − 135.7
  rotation), consistent with the series base (≈25–30°).
- Portrait final (out/exposure-episode-portrait-native-with-
  intro-outro.mp4) opens with THIS episode's own portrait card:
  frame at 4.6 s shows "What is Exposure?" (title only, by
  design on portrait cards), mean hue 162.7° → base 27.0° —
  own card confirmed, hue OK for Episode 91.
- CARD HISTORY: the central regeneration had landed this
  folder's landscape card at the pre-trio number (88) and left
  the portrait card at an earlier map; both cards were
  regenerated in this folder on Dec 22, 2026 with the series
  card tools at the final number/hue above (label and title
  read from this folder's build_umbrella.py) and the finals
  re-joined.

## FINALS (verified Dec 22, 2026)
- out/exposure-episode-landscape-with-intro-outro.mp4 —
  348.00 s, 1280×720, 19,988,699 bytes, exactly 8 subtitle
  tracks (en default; es/fr/it/pa/pt-br/pt-pt/zh), collected to
  files/out/.
- out/exposure-episode-portrait-native-with-intro-outro.mp4 —
  348.05 s, 720×1280, 16,282,579 bytes, exactly 8 subtitle
  tracks, burned captions, collected to files/out/.
- Segments (plain cuts): 79.81 / 79.23 / 82.77 / 89.31 s; plain
  total 331.13 s.
- Chapters in chapters.md. Subtitle files in subtitles/
  (8 SRTs + the English Studio SRT) and translated scripts
  script.<lang>.md — machine-draft translations, sentence-aligned
  [9,10,9,11] in every language.

## DEVIATIONS FROM THE DRAFT
One, by owner order (the renumbering): beat 2's cross-reference
names the F-Number episode; the final recorded wording is
"Episode Ninety-Three will spend a whole visit on it."
(F-Number = 93 in the final order), applied identically in
panels.py, script.md, the drawn label in make_clips.py and all
seven subtitle languages. Everything else is verbatim from the
approved draft. Build note: the umbrella was completed with a
seg-level resume wrapper around the unmodified
build_umbrella.py (identical commands; completed segments whose
durations already matched were not re-encoded).

## XREF FIX + ATLAS RETARGET — Dec 21, 2026 (central renumber pass note, preserved)
- Beat 2: "Episode fifty-four will spend a whole visit on it" — the F-Number reference. First fixed to "Episode Ninety" under the color-first order (one of the 24 mechanical fixes approved by François, Dec 21, 2026, 21:00 EST; files/doc-review/color-first-xref-audit-2026-12-21.md), then RETARGETED to "Episode Ninety-Three" the same evening when the atlas shift moved F-Number from Ep90 to Ep93 (files/doc-review/atlas-shift-xref-audit-2026-12-21.md).
- Method: whole-beat re-record (Rueful Umbrella via umbrella_record.py; sub-sentence fragment — a standalone phrase take would carry fragment prosody). Take history: original 72.56s raw → "Ninety" take 72.92s (superseded by the retarget, backed up) → final "Ninety-Three" take 75.56s raw.
- timings.json re-derived (make_timings.py, faster-whisper small ASR; beat2 speech_end 81.543). Subtitles regenerated — all 8 tracks carry the corrected reference (fr "quatre-vingt-treize", es "noventa y tres", it "novantatré", pt "noventa e três", zh "第九十三集", pa "ਤਰਾਨਵੇਂ"). script.md, panels.py (NARR; DISPLAY derives) and make_subtitles.py tables updated; script.<lang>.md ×7 regenerated.
- clips/beat2.mp4 re-rendered at the new segment length (82.40s) from the new timings. Finals NOT rebuilt — they ride the next Mac build run.

## TRIM + 3D REWORK — Dec 28, 2026 (Cameras trim pass)
Per files/doc-review/cameras-trim-proposals-2026-12-28.md (owner-approved):
narration trimmed 803 → 616 words (beats 142 / 167 / 148 / 159; targets
141 / 166 / 147 / 160, all within ±4; total within 614 ±6). All 4 beats
re-recorded whole (Rueful Umbrella), timings re-derived, subtitles
regenerated in all 8 tracks. Deletions: B1 S3+S6, B2 S2, B3 S6+S9,
B4 S4. Beat 4 S1 survives verbatim (Ep58 quotes it); the closing line
survives verbatim in spoken form ("The H D R episodes earlier in this
series begin exactly there." — panels.py _display now maps H D R -> HDR
for captions). Beat 2 repair landed: "Episode Fifty-Nine will spend a
visit on it" (Depth of Field = new Ep59), drawn label updated to
Episode 59. Sentence anchors remapped in make_clips.py for every beat.
Visuals: Beat 3's EV 14/13 rung chip and Beat 4's mostly-amplification
band removed (orphaned by deletions). 3D: new genuine-3D opening (two
3D camera rigs at dusk, physical irises, sensor planes accumulating
computed charge — brightness x time equal by construction); Beat 2's
iris (area-doubling, r x sqrt(2)) and curtain are the same rig's
physical parts; Beat 4's placement is a 3D scene-span bar sliding
against the sensor-range frame. Cards regenerated at Cameras
position 4, nominal hue 242.0 (sections.json, hue scheme v2).
FINALS (Mac build, Dec 28, 2026; Mac masters canonical, pulled back
md5-verified): landscape with-intro-outro 276.17 s (≤300.0 gate OK),
8 subtitle tracks, measured intro/outro hues 268.2° / 268.2°
(target ≈269.0, matched pair). Portrait with-intro-outro 276.2 s,
same hues, 8 tracks. Staging package refreshed at
files/publishing/staging/cameras-section/ep55-exposure/ (master,
subtitles, thumbnail, description with new chapters; Previous = Episode 51 (URL as in the folder's prior description.txt), Next = Episode 56 (URL as in STAGED.md's current staged entry)). STAGED.md not edited; nothing uploaded.

VISUAL REDO (Dec 28, 2026, owner redirect 10:47 EST — cinematic
plates, no bare Python renders): opening rebuilt on the dusk
photographic plate (clips/plate-camera.mp4) with the two
equivalent exposures composited in register — photographic iris
glyphs + 8x3 sensor-accumulation panels whose cell fills are
computed from the two routes' rates and meet at the same total.
Beat 2 conversion redone as plate composites: photographic iris
plate (clips/plate-aperture.mp4, from the F-Number episode) as a
circular inset with the computed one-stop ring, and the dusk
plate's light-trail crop behind a sweeping curtain mask. Beat 4
placement redone on the same plate: the plate's own horizon band
re-graded by the computed placement gain under the sliding sensor
bracket. Drawn bars/ladder and beat 3 unchanged. Narration, takes,
timings, subtitle text/timings, cards and hues untouched (all 9
SRT md5s identical to pre-redo). Mac rebuild verified: landscape
with-intro-outro 276.166667 s (pre-redo 276.17 s, delta 0.00),
portrait 276.20 s, 8 subtitle tracks, card hues unchanged (cards
not modified). Staging package refreshed (master + thumbnail
only): files/publishing/staging/cameras-section/ep55-exposure/.
