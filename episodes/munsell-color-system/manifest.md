# What is the Munsell Color System? — manifest

Episode 124 of Color, Hues, And Other Sorcery (Color Spaces and Models
atlas, Ep120–133; position 5 of the section). Produced Dec 30, 2026 in
the Dec 29–30 pipeline pattern (CIELAB pilot machinery), under the
owner's full-production commission.

## Narration
- 530 words (whitespace count of panels.NARR), 4 beats, 7 sentences per
  beat in every one of the 8 subtitle languages.
- Rueful Umbrella takes in audio-umbrella/: raw 44.24 / 60.92 / 54.40 /
  57.96 s, all > 10 KB. Fitted segment durations (atempo 0.92 +
  TAIL_PAD {1: 0.4, 2: 0.6, 3: 0.1}, pads computed from ASR-measured
  tails 0.348 / 0.108 / 0.652 s by pad = clamp(0.75 − tail, 0, 0.6),
  last beat unpadded): 48.49 / 66.82 / 59.23 / 63.00 s; plain total
  237.57 s.
- timings.json: faster-whisper (Mac, chaos-whisper-venv), sentence
  counts [7, 7, 7, 7] matching the script. word_start indices used by
  make_clips.py verified against timings.json: (beat 2, sent 1, word
  16) = "5R", (beat 3, sent 5, word 9) = "tabulated", (beat 4, sent 3,
  word 1) = "dentists,".

## Durations (verified by ffprobe on the VM copies)
- Plain landscape: 237.57 s.
- With-intro-outro landscape final: 254.60 s (≤ 300 s gate ✓), video /
  audio agreement OK in join_umbrella, 8 mov_text subtitle tracks.
- With-intro-outro portrait final: 254.60 s, exists.
- Chapters in chapters.md (intro 0:00, beats at 0:10 / 0:58 / 2:05 /
  3:04).

## Cards
- Intro card title read from the rendered frame: "What is the Munsell
  Color System?" — correct, Title Case, no episode number.
- Outro cards: make_outro_cards.py log printed hue 89.9 (section
  anchor 259.9 + 4 × 137.508 golden-angle walk, position 5) ✓.
- HEADERS == panels.TITLES (build_umbrella sets HEADERS =
  panels.TITLES; header pill frame read: "A Painter's System").

## Claims audit
All narration claims audited against the verified fact spine before
recording; anchors in source.md. Spine items carried: Munsell
(art teacher/painter, A Color Notation 1905, died 1918, Book of Color
1929); three equal-visual-step scales; 5 principal + 5 intermediate
hues × 10 steps = 100 designations, 5R middle red; Value 0–10 ideal
black/white; Chroma open-ended from 0; notation H V/C (5R 5/10) and
N V/ (N 5/); irregular "color tree" (yellows near value 8, blues near
value 3–4); 1943 renotation (Newhall, Nickerson & Judd, JOSA 33(7);
~3,000,000 judgments, 40 observers, 2,734 colors in CIE xyY under
Illuminant C); ASTM D1535 current practice; Book of Color roughly
1,500 chips (hedged, matte/glossy); living uses (soil charts,
archaeology, dentistry, art conservation). Drawn tree maxima are
schematic-but-grounded in the documented qualitative shape (reds
reach chroma ~14+ at mid value) — no invented precise per-hue maxima.
Cross-references: previous OKLCH (Ep123), next Natural Color System
(Ep125); no episode above 133 referenced by number. American "color"
throughout; no planning language on screen.

## Visual verification (frames read from the final)
Intro card (title correct), beat 1 header pill at beat start with the
headline still gated (HDR_CLEAR = 3.0), beat 1 scales, beat 2 hue
circle with 5R 5/10 chip, beat 2 value/chroma axes with N 5/ chip,
beat 2 color tree, beat 3 renotation chips (3,000,000 / 40 /
Spectrophotometer fading in on its spoken sentence), beat 4 use chips
with earth-tone row, beat 4 OKLCH / Munsell 1905 / Natural Color
System hand-off, outro card. One defect found and fixed during
verification: the OKLCH chip's sub-line overflowed its panel;
shortened to "Polar coordinates — previous episode", rebuilt under
the shared Mac lock, frame re-read clean.

## Flags
1. Plain-cut naming: the task named the plains
   munsell-color-system-plain.mp4 / -portrait-plain.mp4, but the
   verbatim join_umbrella.py discovers plains by the
   -landscape.mp4 / -portrait-native.mp4 suffixes (the CIELAB pilot's
   naming). build_umbrella.py therefore assembles the CIELAB-style
   names (exactly one per orientation, so the join succeeds), and
   byte-identical aliases munsell-color-system-plain.mp4 and
   munsell-color-system-portrait-plain.mp4 were copied into out/
   after the build. Both namings are present in out/.
2. The Mac build waited ~18 minutes for the shared build lock
   (several atlas crews building concurrently); the rebuild after the
   chip fix waited ~9 minutes. No lock violations.
3. Nothing was uploaded anywhere; staging package only.
