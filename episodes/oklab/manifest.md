# What is OKLab? — production manifest (Ep122)

Episode 122 of Color, Hues, And Other Sorcery (Color Spaces and
Models atlas, Episodes 120–133; order per files/build-tools/
sections.json). Previous: Ep121 CIELUV. Next: Ep123 OKLCH.
Produced Dec 30, 2026 in the Dec 29–30 pipeline pattern, mirroring
the CIELAB (Ep120) pilot machinery file for file.

## NARRATION
510 words verified by counting panels.NARR BEFORE recording
(beats 116 / 141 / 137 / 116; sentence counts [7, 8, 8, 7] in all
8 languages) — inside the 450–530 target, under the 660 cap.
Rueful Umbrella takes in audio-umbrella/ (recorded with
build-tools/umbrella_record.py; audio/ holds the 0-byte
placeholders): raw 43.16 / 54.24 / 53.92 / 46.88 s. ASR timings
(faster-whisper small, on the Mac) in timings.json; sentence
counts match the script exactly. TAIL_PAD computed from the ASR
trailing tails (0.456 / 0.218 / 0.435 s): {1: 0.29, 2: 0.53,
3: 0.32}, patched identically in panels.py, build_umbrella.py
and make_clips.py. Fitted segment durations 47.20 / 59.55 /
58.94 / 51.02 s; plain total 216.72 s.

## CLAIMS AUDIT
All load-bearing claims audited BEFORE recording against the
primary source (Ottosson, Dec 2020) — anchors in source.md.
Matrix values M1/M2 as commissioned, used verbatim in
make_clips.py and shown on screen; every swatch, ramp, sweep and
gradient in the clips is computed with the real OKLab transform
(CIELAB comparison ramp with the real CIE 15 transform), verified
by a round-trip test (linear sRGB → OKLab → linear sRGB exact).
Withheld: numeric error figures, any "perfectly uniform" claim,
HDR claims, OKLCH formulas (Ep123's).

## CARDS
Intro/outro cards generated with build-tools/make_intro_cards.py
and make_outro_cards.py; outro log printed hue 174.9 (section
anchor + (position 3 − 1) × 137.508°, scheme v2) as expected.
Title only on cards, no episode number.

## BUILD
Mac build under the shared /tmp/chaos-build-lock: explicit
`python3 make_clips.py`, then `python3 build_all.py oklab`
(build_umbrella → make_subtitles → join_umbrella), BUILD_ALL
EXIT 0. HEADERS == panels.TITLES (HEADERS = panels.TITLES in
build_umbrella.py). Exactly one plain cut per orientation in
out/. Finals: landscape with-intro-outro 233.633 s, portrait
with-intro-outro 233.633 s — under the 300 s gate. Each final
carries 8 mov_text subtitle tracks (eng/spa/fra/ita/pan/por/
por/zho). Chapters in chapters.md (intro 0:00; beats 0:10 /
0:57 / 1:57 / 2:56).

## FRAME AUDIT (frames extracted from the joined landscape
## final and read: start, mid-beat ×7, mid-transition ×2, end,
## plus 2 portrait frames)
First pass found three defects, all fixed in make_clips.py and
rebuilt before packaging:
1. Beat-4 polar readout printed "Hue 55°" — a sign error
   (screen-angle atan2(−b, a) instead of the colorimetric
   atan2(b, a)); the correct OKLCH hue of the plotted color is
   305°. Fixed and re-verified on the rebuilt final.
2. Beat-3 structure chip title ("Cone Space + Cube Root +
   Opponent Matrix") overflowed its chip box; box widened
   (290–990 → 170–1110). Re-verified: title inside the box.
3. Beat-4 "+a" axis label collided with the "Same color —
   polar address" line; the redundant line was removed.
   Re-verified clean. Beat-2 "M1 →" arrow nudged right, clear
   of the swatch edge.
Remaining frames clean: headlines Title Case and clear of the
header pill after the HDR_CLEAR 3.0 s gate, chips land on their
spoken words (all word_start indices verified against
timings.json), no planning language on screen, American
"color" throughout, no gamut triangle in a spectral locus.
Portrait frames verified: persistent beat-title pill, burned
captions in the safe zone.

## FLAGS
1. Plain-cut naming follows the CIELAB pilot (oklab-episode-
   landscape.mp4 / oklab-episode-portrait-native.mp4), not the
   "oklab-plain.mp4" shorthand in the commission — the verbatim
   join_umbrella.py discovers plains by the -landscape /
   -portrait-native suffixes, so the pilot naming is required
   for the join to run.
2. Beat-3's CIELAB constant-hue ramp: the two highest-chroma
   steps fall outside the sRGB gamut and are labelled
   "clipped" on screen (honest rendering of the real transform,
   same convention as the CIELAB episode's hue ring).
3. Translations in make_subtitles.py are machine drafts
   (series pattern; PT-PT written in European Portuguese:
   comité, blogue, píxeis, intermédias, otimização).

## PACKAGE
files/publishing/staging/color-spaces-section/ep122-oklab/ —
landscape master (copy of the with-intro-outro final),
thumbnail.png (frame at 6.5 s, 1280×720), description.txt,
subtitles/ with all 16 files (8 plain + 8 studio files shifted
+10.000 s, byte-verified: same cue counts, first cue exactly
+10.000 s). Nothing uploaded; staging dispatch is the parent
agent's.
