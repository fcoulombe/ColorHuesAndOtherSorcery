# What is the Natural Color System? — manifest

Episode 125 of Color, Hues, And Other Sorcery (Color Spaces and Models
atlas, Ep120–133; position 6 of the section). Produced Dec 30, 2026 in
the Dec 29–30 pipeline pattern (CIELAB pilot machinery), under the
owner's full-production commission.

## Narration
- 529 words (whitespace count of panels.NARR), 4 beats
  (126 / 132 / 135 / 136), 7 sentences per beat in every one of the
  8 subtitle languages (asserted by make_subtitles.py).
- Rueful Umbrella takes in audio-umbrella/: raw 53.24 / 54.40 /
  53.00 / 59.52 s, all > 10 KB (873,188 / 891,620 / 869,348 /
  973,412 bytes; MD5-verified identical on the Mac). Fitted segment
  durations (atempo 0.92 + TAIL_PAD {1: 0.47, 2: 0.29, 3: 0.4}, pads
  computed from ASR-measured tails 0.283 / 0.456 / 0.348 s by
  pad = clamp(0.75 − tail, 0, 0.6), last beat unpadded): 58.34 /
  59.42 / 58.01 / 64.70 s; plain total 240.46 s.
- timings.json: faster-whisper (Mac, chaos-whisper-venv), sentence
  counts [7, 7, 7, 7] matching the script. word_start indices used
  by make_clips.py verified against timings.json and DISPLAY:
  (beat 4, sent 3, word 4) = "architecture", (4, 3, 6) = "paint:",
  (4, 3, 11) = "interiors".
- make_timings.py carries one local fix over the CIELAB template:
  _expand_number crashed on beat 4's long codes — added branches for
  "19102" (spoken "nineteen one oh two"), generic 4-digit codes read
  as two digit pairs (4055 → forty fifty-five), and ≥5-digit codes
  read digit by digit.

## Durations (verified by ffprobe)
- Plain landscape: 240.46 s (subtitle last end 00:04:00,464).
- With-intro-outro landscape final: 257.500 s (≤ 300 s gate ✓),
  8 mov_text subtitle tracks, video/audio agreement OK in
  join_umbrella.
- With-intro-outro portrait final: 257.533 s, 8 tracks, exists.
- Chapters in chapters.md (intro 0:00, beats at 0:10 / 1:08 / 2:07 /
  3:05).

## Cards
- Intro card title read from the rendered frame: "What is the
  Natural Color System?" — correct, Title Case, no episode number.
- Outro cards: make_outro_cards.py log printed hue 227.4 (section
  anchor 259.9 + 5 × 137.508 golden-angle walk, position 6) ✓.
- HEADERS == panels.TITLES (build_umbrella sets HEADERS =
  panels.TITLES; header pills read on frames: "Six Elementary
  Colors", "Reading a Notation", "The Double Cone", "Where It
  Lives").

## Claims audit
All narration claims audited against the verified fact spine before
recording; anchors in source.md. Hering's opponent pairs (W–S, G–R,
Y–B) and the exclusivity rule; resemblance percentages with
w = 100 − s − c; the worked notation S 2030-Y90R decoded step by
step (S = Second Edition; s 20; c 30; w 50; Y90R = 90% toward red);
double-cone geometry with Y/R/B/G at the quarters; development from
1964 by Hård, Sivik and Tonnquist; SS 19102; the 1,950-color Second
Edition atlas; the 1997 Judd Award; the Swedish flag notations
0580-Y10R / 4055-R95B used verbatim. Cross-references: Previous
Ep124 Munsell (measured chips vs resemblance — contrasted both
ways); Next Ep126 ICtCp framed only as the turn to signal spaces;
no episode above 133 referenced by number. Derived quantities
(saturation m, lightness v) withheld from narration, noted in
source.md. American "color" throughout narration and on-screen
text ("Colour" survives only inside proper names in source.md).

## Visuals / frame audit
make_clips.py (PIL + numpy + stdlib only, Mac-safe): flat 2D on
dark panel (10,10,14); the NCS geometry drawn from the real values
— hue circle with Y/R/B/G at the quarters, the W–S–C hue triangle
with the S 2030-Y90R point plotted barycentrically (w 50 / s 20 /
c 30), the double-cone cross-section, the notation decoded segment
by segment, and the closing swatch mixed from the notation's own
percentages (50% white + 20% black + 30% full Y90R). Headline gate
HDR_CLEAR = 3.0 verified on frames: headline absent at beat +1.0 s
and +1.5 s, present at +4.0 s (beats 1–3 sampled; beat 4 names panel
at +0.9 s is content, its headline gated identically). Frames read
at beat starts, mid-beats, the beat-1 tail and the outro: no text
covered by the header pill, no planning language, no overflowing
labels. One defect found and fixed before packaging: beat 3's
"W — White" cone label sat under the headline/pill — moved beside
the apex; the notation highlight box was also inset to sit tight
on its digits. Rebuilt under the shared lock and re-verified
(frames at 95 / 128.7 / 131.5 / 165 s clean). Portrait spot frame
read: persistent header, burned caption in its box, clean.

## Build notes
- Built on the Mac (make_clips explicit, then build_all.py,
  serialized via /tmp/chaos-build-lock). First rebuild attempt's
  make_clips died silently mid-beat-4 under parallel load (no
  traceback; 660/1943 frames present); beat 4 was re-rendered alone
  and the build completed clean.
- VM↔Mac transfers: the SSH proxy drops transfers above ~0.5 MB, so
  all payloads moved as 400 KB chunks with retries; MD5-verified
  both directions (episode tarball, timings.json, finals tarball).
- Subtitles: 8 SRTs (en 64 cues; fr 57; es 56; it 56; pt-br 53;
  pt-pt 53; zh 39; pa 50) + natural-color-system.en.studio.srt
  (English pre-shifted by the 10.0 s card). PT-PT is genuinely
  European Portuguese (aspeto, percentagem, "De seguida", Prémio).

## Packaging
Staged at files/publishing/staging/color-spaces-section/
ep125-natural-color-system/ (landscape master, thumbnail at 6.5 s,
description.txt, all 16 subtitle files — studio set via the
+10.000 s shift, byte-verified cue counts and first-cue offset).
Not uploaded anywhere; staging dispatch goes through the parent
agent.
