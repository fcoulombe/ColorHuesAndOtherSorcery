# What is Contrast? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 20–21, 2026 under the owner's production order for the
Photography and Cameras batch ("Go ahead and…", on the batch
delivery), on the approved draft
(files/doc-review/ep45-contrast-script-draft-2026-12-20.md), used
verbatim. Final flat position (definitive map, Dec 21, 2026):
**Episode 56**, in the Cameras section (52–57) of the 108-episode
order. Card hue: hue(56) = ((56−1)×137.508) mod 360 = 2.9°.

RENUMBER HISTORY (all by owner order): drafted at Episode 45 in
the 101-episode map, then 40 when the phenomena moved to the
closing Light section, 47 when a standalone Optics and Lenses
section was inserted, and finally **56** in the definitive
Dec 21, 2026 map (Light before Optics; Photography renamed
Cameras; series total 108). The narration contains no
episode-number references, so no re-recording was needed; the
intro/outro cards were regenerated at hue(56) and the episode
built once at the definitive number.

STATUS (Dec 21, 2026): BUILT AND VERIFIED ON THE VM at the
definitive number, finals collected in files/out/. Mac finals
remain the canonical masters under the standing workflow.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026,
used VERBATIM (805 words, 4 beats: 1 The Ratio Itself · 2 The
World's Contrast, and Lighting's Hand in It · 3 The Lens Spends
Contrast Before the Sensor Sees It · 4 After Capture, Contrast
Is a Pencil, Not a Source; 11/11/11/10 sentences). Draft-facts
hedges honored exactly: the definition keeps its qualifier "In
the photographer's working sense" on screen; scene ratios stay
hedged (might/nearer); the beat-3 arithmetic is 1000:1 + 1% veil
→ 1010:11 ≈ 92:1, "under a hundred to one"; the per-surface 4%→1%
figures are consistent with the Reflection and Interference
episodes. Facts are anchored in source.md. Spelling follows the
owner's Dec 20, 2026 rule: American "color" in all show text
(one verbatim exception, see DEVIATIONS).

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 20, 2026 with
build-tools/umbrella_record.py. Raw takes 71.36 / 71.60 / 82.56 /
76.08 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.36, 2: 0.27,
3: 0.23} brings the first three joins to ≈0.73 s of air, bridged
by the room-tone bed exactly as in the neighbours'
build_umbrella.py. Loudness: the series chain (compressor +
measured loudnorm + delivered-domain trim), −16 LUFS / TP −1.5
target.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plates
(1280×720, 10.00 s, dark photographic register, no people, no
readable text): plate-fog.mp4, plate-sunshade.mp4,
plate-glare.mp4. Programmatic overlays carry the information:
designation chips land on their spoken words (timings.json word
onsets); the ratio arithmetic and the veiling-glare build-up are
genuinely diagrammatic and stay drawn.

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 56" and "What is Contrast?"
  seen exactly, Title Case. Saturated-pixel circular mean hue
  30.3° → implied base sting hue 27.4° (30.3 − 2.9 rotation),
  consistent with the series base (≈25–30° measured on produced
  Ep21/Ep30 cards) — hue OK.
- Portrait final (out/contrast-episode-portrait-native-with-
  intro-outro.mp4) opens with THIS episode's own portrait card:
  frame at 4.6 s of the final file shows "What is Contrast?"
  (title only, by design on portrait cards), mean hue 30.8° →
  implied base 27.9° — own card confirmed, hue OK.

## FINALS (verified Dec 21, 2026)
- out/contrast-episode-landscape-with-intro-outro.mp4 —
  345.76 s, 1280×720, 23,025,020 bytes, exactly 8 subtitle
  tracks (en default; es/fr/it/pa/pt-br/pt-pt/zh), collected to
  files/out/.
- out/contrast-episode-portrait-native-with-intro-outro.mp4 —
  345.77 s, 720×1280, 18,443,791 bytes, exactly 8 subtitle
  tracks, burned captions, collected to files/out/.
- Segments (plain cuts): 77.98 / 78.18 / 90.05 / 82.71 s; plain
  total 328.92 s.
- Chapters in chapters.md. Subtitle files in subtitles/
  (8 SRTs + the English Studio SRT) and translated scripts
  script.<lang>.md — machine-draft translations, sentence-aligned
  [11,11,11,10] in every language.

## DEVIATIONS FROM THE DRAFT
Narration verbatim, with one flagged carry-over: the draft's
beat 1 says "its famous neighbour" (British spelling), carried
verbatim from the approved draft into the recording and
subtitles; flagged here and in source.md for the owner's call
(the series rule is American "color" in show text — this is a
narration word, not the word "colour", and it was not silently
rewritten). The episode number changed three times by owner
order (45 → 40 → 47 → 56) as the section structure was rebuilt;
cards and records were updated each time. No spoken or drawn
cross-reference exists in this episode, so nothing else moved.

## FINAL CARD RE-JOIN — Dec 22, 2026
The finals above were originally joined with the previous map's
cards. On Dec 22, 2026 the intro/outro cards in this folder were
regenerated at the FINAL flat number — **Episode 95**
(hue(95) = 325.8°) — and the finals were re-joined from the
unchanged plains (segments, narration and subtitles untouched).
Re-verified after the re-join: landscape final 345.76 s / 23,024,186 bytes,
portrait final 345.77 s / 18,452,587 bytes, exactly 8 subtitle tracks each; the
portrait final's opening frame (4.6 s) is this episode's own
card at the final number — saturated-pixel circular mean hue
354.2° → implied base sting hue 28.4° (series base
≈25–30°) — hue OK. The re-joined finals are the ones collected
in files/out/.

## SPLIT + TRIM — Dec 28, 2026 (Episode 62, 172-episode order)

Owner-approved split (doc-review/cameras-trim-proposals-2026-12-28.md):
the original Beat 3 became What is Veiling Glare? (Episode 63,
episodes/veiling-glare/ — its take, subtitles and arithmetic moved
whole). This episode now runs Beats 1 + 2 + 4, trimmed 586 → 533
words (173 / 182 / 178) and re-recorded whole (Rueful Umbrella,
Dec 28, 2026). Beat 4 carries the two seam repairs: its loss list
drops the glare item ("What the exposure placed outside the span,
what clipped at either end — no steepening resurrects it, the
separation not in the file.") and its close reads "— and that is
the section's closing question." Visuals: NEW genuine-3D opening
(a 3D street — stone, tree shade, chrome glint — whose luminance
ratio is MEASURED off the render's linear buffer as the weather
moves fog → full sun: 9:1 → 100:1 → 3,800:1); Beat 2 reuses the
same scene under the three lightings; the ratio bars and the tone
curve stay drawn. Cards regenerated at Cameras position 11
(nominal hue 124.6°).

## FINALS (Dec 28, 2026, Mac build, JOIN DONE after card re-push)
- out/contrast-episode-landscape-with-intro-outro.mp4 — 243.23 s,
  8 subtitle tracks, md5 06508a59f8452d8b6e948a348113fca6
  (Mac final, byte-identical in files/out/ and in the staging
  package publishing/staging/cameras-section/ep62-contrast/).
- out/contrast-episode-portrait-native-with-intro-outro.mp4 —
  243.23 s, 8 subtitle tracks, md5 71acb64ce61185b6e9aa799ad8357459.
- Cards: nominal 124.6°; measured on the final intro 151.1° /
  outro 151.1° (matched).
- Narration: 533 words. Chapters in chapters.md.

## CINEMATIC VISUAL REDO — Dec 28, 2026 (owner redirect, 10:47 EST)

The genuine-3D opening was rejected the same day ("Can't you just
use the cinematic?") and replaced the Ep1 way — visuals only;
narration, takes, timings, subtitle text, cards and hues are
byte-identical to the finals above (card/timings/SRT md5s verified
unchanged). Opening: the episode's own Dec 20 photographic street
plate (clips/plate-sunshade.mp4 — stone street, tree shade, hard
sun) graded through fog → ordinary → hard sun grades of the SAME
scene; the on-screen readout ("Measured from the plate: …",
sub-line reworded from "render" to match the new medium) is
measured per frame from the graded plate's linear luminance
percentiles (fog ≈ 11:1, ordinary ≈ 90:1, hard sun ≈ 6,500:1,
glint state ≈ 12,800:1 with a sun-glint bloom composited on the
sunlit stone). Beat 2: the same photographic scene under the three
lightings as graded plates (0.8 s grade transitions at the sentence
anchors; band lines now ride the shared bottom band over the
plate instead of a solid block; the source-spread diagram and
Beat 3's tone curve stay drawn, unchanged). Text rules per
doc-review/text-fix-patterns-2026-12-27.md (header-pill gating
kept; the measured chip's gate now runs to 3.8 s instead of
popping at A[2]). ALSO FIXED in this pass: build_umbrella.py's
HEADERS list still carried the pre-split 4-beat titles, so Beat
3's header pill read "The Lens Spends Contrast…" — the list is
now this episode's three real titles (panels.py TITLES) and the
pill reads "After Capture, Contrast Is a Pencil, Not a Source".
Rebuilt on the Mac (make_clips.py → build_umbrella.py →
join_umbrella.py; make_subtitles.py not re-run — SRTs untouched).
Pre-redo sources and finals backed up at
files/hidden_files/cinematic-redo-backup-2026-12-28/ (proof
frames in its proof/ folder).

## FINALS (cinematic redo, Dec 28, 2026, Mac build, JOIN DONE)
- out/contrast-episode-landscape-with-intro-outro.mp4 — 243.23 s,
  8 subtitle tracks, md5 b7a425a0d123c5ce96617ffa181447a6
  (byte-identical in files/out/ and in the staging package
  publishing/staging/cameras-section/ep62-contrast/, whose
  thumbnail.png was regenerated from the new master at 7 s —
  the intro card frame, unchanged as the card is unchanged).
- out/contrast-episode-portrait-native-with-intro-outro.mp4 —
  243.23 s, 8 subtitle tracks, md5 2d52a9aebe8ffb44d7a1a371b84a31f8.
- Cards: unchanged — nominal 124.6°, measured 151.1° / 151.1°.
