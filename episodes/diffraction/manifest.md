# What is Diffraction? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 20–22, 2026 under the owner's production order for the
Photography and Cameras batch ("Go ahead and…", on the batch
delivery), on the approved draft
(files/doc-review/ep27-diffraction-script-draft-2026-12-20.md),
used verbatim except for the owner-ordered renumber updates below.
Final flat position (COLOR-FIRST map as landed by the central
renumber pass, Dec 21–22, 2026): **Episode 74**, in Light and
Perception (71–79) of the 125-episode order. Card hue:
hue(74) = ((74−1)×137.508) mod 360 = 318.1°.

RENUMBER HISTORY (all by owner order): drafted at Episode 27 in
the 101-episode map, then 34, 35, 37 as Displays grew, 96 when the
phenomena moved to the closing Light section, 103 with the
standalone Optics section, 38 in the definitive Light-before-
Optics map, and finally **74** in the COLOR-FIRST order.

STATUS (Dec 22, 2026): BUILT AND VERIFIED ON THE VM, finals
collected in files/out/. Mac finals remain the canonical masters
under the standing workflow.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026
(4 beats: 1 Light Refuses to Travel in Perfectly Straight Lines ·
2 The Pattern: Rings Around Every Point · 3 Gratings: Diffraction
as a Sorting Machine · 4 The Camera Pays: The Diffraction Limit;
10/9/9/10 sentences). Draft-facts hedges honored exactly: the f/16
Airy disc is "more than twenty micrometres" (≈21.5 µm arithmetic
kept off screen); the only spoken formula is 1.22 λ/D in words.
Facts are anchored in source.md. Spelling follows the owner's
Dec 20, 2026 rule: American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded with
build-tools/umbrella_record.py. Raw takes 74.72 / 80.92 / 73.08 /
79.92 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.43, 2: 0.19,
3: 0.27} brings the first three joins to ≈0.73 s of air, bridged
by the room-tone bed exactly as in the neighbours'
build_umbrella.py. Loudness: the series chain (compressor +
measured loudnorm + delivered-domain trim), −16 LUFS / TP −1.5
target. Beat 4's take is the Dec 22, 2026 whole-beat re-record at
the final wording (see the XREF FIX note below for the fix's
approval and text history; the take in this folder was recorded
Dec 22 at the identical approved wording and run through the
full standard timings pass, so the folder is internally
consistent).

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plates
(1280×720, 10.00 s, dark photographic register, no people, no
readable text): plate-cd.mp4, plate-star.mp4. Programmatic
overlays carry the information: designation chips land on their
spoken words (timings.json word onsets). BUILD NOTE: this
folder's make_clips.py carries a local fix — the Airy-pattern
lookup in _airy_img (dict LUT float-key mismatch, KeyError) was
replaced with np.interp over sorted xs. Beat 4's drawn band
carries the final-map reference "Episode 93, on the f-number,
strikes that bargain in numbers".

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s)
- Portrait final (out/diffraction-episode-portrait-native-with-
  intro-outro.mp4) opens with THIS episode's own portrait card
  (regenerated centrally at the COLOR-FIRST number): frame at
  4.6 s of the final file read visually — "What is Diffraction?"
  exactly, Title Case (title only, by design on portrait cards),
  saturated-pixel circular mean hue 345.6° → implied base sting
  hue 27.5° (345.6 − 318.1 rotation), consistent with the series
  base (≈25–30°) — own card confirmed, hue OK for Episode 74.
  The landscape final's card frame measures 344.7° (base 26.6°),
  consistent.

## FINALS (verified Dec 22, 2026)
- out/diffraction-episode-landscape-with-intro-outro.mp4 —
  353.44 s, 1280×720, 18,858,218 bytes, exactly 8 subtitle
  tracks (en default; es/fr/it/pa/pt-br/pt-pt/zh), collected to
  files/out/.
- out/diffraction-episode-portrait-native-with-intro-outro.mp4 —
  353.50 s, 720×1280, 17,420,902 bytes, exactly 8 subtitle
  tracks, burned captions, collected to files/out/.
- Segments (plain cuts): 81.65 / 88.22 / 79.79 / 86.92 s; plain
  total 336.58 s.
- Chapters in chapters.md. Subtitle files in subtitles/
  (8 SRTs + the English Studio SRT) and translated scripts
  script.<lang>.md — machine-draft translations, sentence-aligned
  [10,9,9,10] in every language.

## DEVIATIONS FROM THE DRAFT
One, by owner order (the renumbering): beat 4's closing
cross-reference names the F-Number episode; the final recorded
wording is "Episode Ninety-Three, on the F number, will strike
that bargain in numbers." (F-Number = 93 in the final order),
applied identically in panels.py, script.md, the drawn band in
make_clips.py and all seven subtitle languages. Everything else
is verbatim from the approved draft. Build notes: (1) under the
Dec 21–22 fleet contention the umbrella was completed with a
seg-level resume wrapper around the unmodified
build_umbrella.py (identical commands; completed segments whose
durations already matched were not re-encoded); (2) beat 4's
segment encode initially kept dying because a corrupt frame
(2593.png, truncated by a killed render) had shortened the beat
clip below the segment length, sending build_umbrella's loop
extension into its whole-clip crossfade path, whose frame
buffering (~3.6 GB) tripped the cell OOM killer — the frame was
re-rendered, the clip restored to its full 2,609 frames, and
the segment then encoded on the pipeline's simple path.

## XREF FIX + ATLAS RETARGET — Dec 21, 2026 (central renumber pass note, preserved)
- Beat 4: "Episode fifty-four, on the F number, will strike that bargain in numbers." First fixed to "Episode Ninety" under the color-first order (one of the 24 mechanical fixes approved by François, Dec 21, 2026, 21:00 EST; files/doc-review/color-first-xref-audit-2026-12-21.md), then RETARGETED to "Episode Ninety-Three" the same evening when the atlas shift moved F-Number from Ep90 to Ep93 (files/doc-review/atlas-shift-xref-audit-2026-12-21.md).
- Method: whole-beat re-record (Rueful Umbrella via umbrella_record.py; sub-sentence fragment — a standalone phrase take would carry fragment prosody). Take history: original 80.00s raw → "Ninety" take 77.20s (superseded by the retarget, backed up) → final "Ninety-Three" take 78.48s raw.
- timings.json re-derived (make_timings.py, faster-whisper small ASR; beat4 speech_end 84.848). Subtitles regenerated — all 8 tracks carry the corrected reference (fr "quatre-vingt-treize", es "noventa y tres", it "novantatré", pt "noventa e três", zh "第九十三集", pa "ਤਰਾਨਵੇਂ"). script.md, panels.py (NARR; DISPLAY derives) and make_subtitles.py tables updated; script.<lang>.md ×7 regenerated.
- clips/beat4.mp4 re-rendered at the new segment length (85.40s, 2,562 frames) from the new timings. Finals NOT rebuilt — they ride the next Mac build run.
