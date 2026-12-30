# What is Linear vs Gamma Blending? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Alpha Compositing section (Dec 21, 2026 "Go"), on the approved draft
(files/doc-review/ep63-linear-vs-gamma-blending-script-draft-2026-12-20.md),
used verbatim. Final flat position (sections.json, Dec 21, 2026):
**Episode 63**, in the Alpha Compositing section (58–63) of the
108-episode order. Card hue: hue(63) = ((63−1)×137.508) mod 360
= 245.5°.

STATUS (Dec 21, 2026): PREP-ONLY, per the owner's pipeline change of
Dec 21, 2026 (09:58 EST) — every production input is complete and
verified in this folder; NO finals were built on the VM and nothing
sits in files/out/ for this episode. The Mac `build_all` run
produces the finals with no further work. Files that do NOT ride
the 10-minute sync and must be pushed in bulk: intro-card.mp4,
intro-card-portrait.mp4, outro-card-landscape.mp4,
outro-card-portrait.mp4, timings.json, script.md, subtitles/,
script.<lang>.md, chapters.md, manifest.md, source.md.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026, used
VERBATIM (4 beats: 1 A Bug This Series Has Met Before · 2 Half the
Code, a Fifth of the Light · 3 Why Alpha Aims the Error · 4 The
Linear Pipeline; 10/11/11/12 sentences). Production rules honored:
the exponent stays "about 2.2"; the worked numbers are code 128 =
0.50 encoded ≈ 0.22 of the light, true half light = code 186;
alpha is carried linearly (the taught convention); "much shipped
software" stays unquantified. All on-screen wording says "blend in
gamma space". Facts are anchored in source.md. American "color"
in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per beat
in audio-umbrella/, recorded Dec 21, 2026. Raw takes 77.84 / 74.92 /
86.60 / 85.08 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.45, 2: 0.32,
3: 0.25}. Loudness at build time: the series chain, −16 LUFS /
TP −1.5 target.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plates
(1280×720, 24 fps, 10.000 s, dark photographic, no people, no
readable text): plate-gradient.mp4 (color-gradient wall with a
sweeping shadow — beat 1), plate-suite.mp4 (dark grading suite —
beat 4). Programmatic overlays carry the information: the
translucent-disc overlap with its darkened seam, the code-vs-light
bars (128 / ≈0.22 / 186), the error-vs-coverage curve (zero at
both ends, peaking mid-coverage) and the four-step linear pipeline
with alpha's un-encoded lane stay drawn. Chips land on their
spoken words. Beat clips at full segment length, 1280×720, 30 fps:
85.13 / 81.83 / 94.47 / 92.57 s (segments 85.06 / 81.75 / 94.38 /
92.48 + encoder padding). VM render adaptations as in the
neighbouring manifests (this VM only). One bug was caught and
fixed during prep: beat 1's disc field first used math.sqrt on a
numpy array (crashed the render); corrected to np.sqrt and the
overlap seam deepened so the error reads on screen — verified
from rendered frames.

## COVER VERIFICATION (from the rendered cards, frames at 4.6 s)
- Landscape intro card: "Episode 63" and "What is Linear vs Gamma
  Blending?" seen exactly, Title Case. Saturated-pixel circular
  mean hue 274.4° → implied base sting hue 28.9° (274.4 − 245.5)
  — hue OK.
- Portrait intro card: "What is Linear vs Gamma Blending?" (title
  only), mean hue 272.9° → implied base 27.4° — hue OK.
- Outro cards: the shared series outro hue-rotated to 245.5°.

## SUBTITLES
subtitles/ holds 8 SRTs timed against the PLAIN cut plus
linear-vs-gamma-blending.en.studio.srt. Plain total 353.67 s. Cue
counts: en 104, fr 99, es 93, it 94, pt-br 92, pt-pt 90, zh 69,
pa 79. Translated scripts script.<lang>.md — machine-draft
translations, sentence-aligned [10,11,11,12] in every language.
Chapters in chapters.md. Segments (plain cuts): 85.06 / 81.75 /
94.38 / 92.48 s.

## TIMINGS note
timings.json was produced with the VM memory fallback the whole
Dec 21, 2026 fleet used: faster-whisper **base** (int8, beam 1,
45 s chunks) instead of small (repeated OOM kills on this shared
VM). Standard make_timings.py alignment and format;
make_timings.py (small) can regenerate on the Mac if desired.

## DEVIATIONS FROM THE DRAFT
None in the narration.

## VISUAL REWORK — Dec 23, 2026
Owner-approved full visual rework of all four beats (his review
of the staged cut: content good, graphics not; the opening
boring). Narration, timings.json, anchors, subtitles and audio
UNTOUCHED — visuals only; every clip re-rendered at exactly its
previous duration (85.133 / 81.833 / 94.467 / 92.567 s, verified
by ffprobe against the pre-rework files). All math is real,
computed per-pixel with the episode's own 2.2 power; the old
beat-1 demo's painted-in overlap value (enc[ov] = 0.30) is
deleted.
- Beat 1: after the unchanged Episode Eight plate opening, two
  soft spotlights (warm / cool) slide together over a dark
  generated scene, composited with real source-over first in
  ENCODED space (dull overlap, dipped penumbra), then again in
  LINEAR light (overlap genuinely brightens). Verified from
  rendered frames against the module's own arrays (within
  ~0.01, codec quantization): overlap-centre luminance in
  light 0.416 (encoded pass) vs 0.491 (linear pass) — +18%.
- Beat 2: bar charts replaced by textured material patches
  whose means measure on the rendered frame at code 127.6
  (the "128" patch), 185.7 (the "186" patch), and the
  black/white 50% composite computed from the values
  themselves: linear path 185.4, encoded average 127.0 —
  the taught 128 / 186 within a code. Numbers in the readout
  chips are computed in code, not typed in.
- Beat 3: a soft-edged amber sprite (three flat-core discs)
  over a generated backdrop, coverage sweeping 0 -> 1 -> 0 ->
  0.5 with the narration, composited side by side in gamma
  space and linear space. Sprite core on the rendered frame:
  gamma (0.545, 0.333, 0.145) vs linear (0.710, 0.404, 0.141)
  — brighter and more saturated in linear, brown-shifted in
  gamma. The inset error curve is computed from the panels
  (sprite-alpha-weighted mean error in light): 0 at coverage
  0, peak 0.082 at coverage 0.55, back to 0.017 at coverage 1.
- Beat 4: one image (a crop of the gradient plate) rides a
  rail through Decode / Composite / Float Buffers / Encode
  Once gates; its look transforms at the gates (stored ->
  raw linear -> encoded once). At Composite the Porter-Duff
  chips light on their spoken words (fitted onsets: over
  12.41, in 12.70, atop 13.35, xor 13.94, plus 14.74 s) while
  a sprite is composited over in linear and a plus glow is
  added; the Float station shows the buffer's true computed
  peak ("Peak 1.29 in float"). The image's alpha matte rides
  a separate rail below, un-encoded, the whole way. The
  closing suite-plate scene is unchanged. The highlighted
  gate follows the image's position, not the sentence clock.
- Portrait framing verified by simulating build_umbrella's
  transform (blurred cover-crop pad + 720x405 band at y=437):
  all content legible, nothing essential outside the band.
- NOT rebuilt — the Mac build_all run produces the new
  finals. make_clips.py and the four clips ride the 10-minute
  sync (beats 1–3 confirmed in the sync manifest at the new
  sizes 3,554,374 / 1,629,532 / 1,462,858 within the hour;
  beat 4's entry was captured mid-render at 262,192 and the
  next run picks up the final 4,254,565 — also pushed
  explicitly with this manifest).

## BEAT-4 LINE FIX — Dec 23, 2026 (owner-approved 17:20 EST)

One sentence changed in beat 4 (the old wording described the
pre-restructure Ep22; Ep22 was restructured the same day to open
with blending): "Six episodes ago, alpha was a spare channel in a
file." -> "Six episodes ago, alpha was just the number that
blends." The following sentence ("It turns out to be where color,
coverage and light all meet.") is unchanged. Whole-beat rule
followed — no splice:

- script.md, panels.py NARR, make_subtitles.py tables and all 7
  translated scripts carry the new sentence (translations match
  the subtitle tables exactly). source.md does not quote the line.
- Beat 4 re-recorded whole (Rueful Umbrella via
  build-tools/umbrella_record.py): audio-umbrella/beat4.mp3,
  1,414,628 bytes, raw 87.08 s. ASR-verified with an independent
  faster-whisper small transcription: new sentence verbatim, old
  sentence absent, full transcript matches the script.
- timings.json beat 4 re-derived (faster-whisper small via
  make_timings.py align_beat): fitted speech_end 92.065 ->
  94.109 s; beats 1–3 entries byte-identical to before (their
  source stays the Dec 21, 2026 base run; the file's source field
  documents both). New chip onsets (fitted): over 12.848, in
  13.565, atop 14.196, xor 14.913, plus 15.717 (were 12.41 /
  12.70 / 13.35 / 13.94 / 14.74).
- clips/beat4.mp4 re-rendered: 94.733 s, 2,842 frames, full
  decode clean. Frame checks against the new take: t=13.2 only
  Over lit; t=15.3 Over/In/Atop/Xor lit, Plus dark; t=16.2 all
  five lit with the plus glow; t=82.5 closing band on the suite
  plate.
- All subtitle tracks regenerated: en 104, fr 99, es 93, it 94,
  pt-br 92, pt-pt 90, zh 69, pa 79 cues (studio 104 @ +10 s);
  the new sentence grep-verified exactly once in every track,
  the old sentence absent everywhere. New plain total 355.85 s;
  expected landscape-with-intro-outro 372.85 s (was 370.70 s).
  chapters.md unchanged — beat 4 still starts 4:31 with intro.
- NOT rebuilt — the Mac build_all run produces the new final;
  the staged unlisted upload (youtu.be/9usgyeJHJ5o) is replaced
  after that build.

## SECOND REWORK — Dec 23, 2026 (owner-approved 18:22 EST)

Implements files/doc-review/ep27-blending-and-squint-proposal-
2026-12-23.md in full: Beat 1 blending-first visuals, Beat 2
checkerboard reference + inserted narration, Beat 4 closing
line. Beat 3 completely untouched.

- BEAT 1 (visuals only — narration, timings, anchors,
  subtitles untouched): the spotlight demo is replaced by the
  compositing act itself. Two soft-edged translucent panes
  (warm amber, cool blue; flat core alpha 0.75, smoothstep
  rims) composite with real per-pixel `over` over a detailed
  generated backdrop (dark scene + bright architectural
  detail), run twice with identical layer motion: ENCODED
  pass first (chip "Encoded values — the averaging runs on
  the codes"), then the LINEAR replay (decode -> over ->
  encode once; chip "Linear light — the same blend, run on
  the light"), closing on a split hold (encoded left /
  linear right). A magnifier inset at sentences 6–7 samples
  the seam from the arrays: surveyed seam pixel (438, 511),
  disc-mean codes 100 (encoded) vs 126 (linear) from the
  arrays; on the rendered clip frames 98.5 vs 124.9. Rim-zone
  mean |enc−lin| luminance difference 0.063 vs 0.031 in the
  panes' cores — the loss concentrates at the rims, as the
  narration says. Clip re-rendered at the IDENTICAL duration
  85.133 s, full decode clean.
- BEAT 2 (whole-beat re-record, Rueful Umbrella, no splice):
  the approved passage inserted verbatim between sentences 4
  and 5 — "Half the light can be built by hand, with no
  arithmetic at all: a fine checkerboard, half its squares
  full on and half off, sends out exactly half the light, by
  construction. Squint at it. Squinting blurs the squares
  together, and your eye receives their average — one flat
  gray. That gray is not the middle code. It is the brighter
  patch — the one at one eighty-six." (split_sentences yields
  FIVE units from the passage; all 8 subtitle tables carry 5,
  sentence counts now [10, 16, 11, 12].) New take
  audio-umbrella/beat2.mp3, 1,635,812 bytes; independent ASR
  (faster-whisper small) confirms the passage verbatim and
  the full transcript matches the script. Timings re-derived
  (small): fitted speech_end 109.174 s, 16 sentences; beats
  1/3/4 timings entries preserved. Visuals: sentences 1–4
  staging kept (patches measure 127.98 / 186.05 on rendered
  frames); the patches then migrate to flank the checker-
  board (2x2 px cells, 680x320, exactly half on/off — light
  mean exactly 0.5 by construction; rendered board region
  mean 127.2, std 125.7). The squint line holds for the full
  squint passage; the melt is a Gaussian blur (sigma 3 px)
  computed on the DECODED board, encoded once — melt code
  186 from the array, 186.0 measured on the rendered clip
  frame. Composite results with the reference on screen:
  linear 185.98, encoded 127.99 on rendered frames. New
  segment 110.016 s analytic; clip 110.100 s, decode clean.
  Portrait simulation re-run (series transform): board,
  melt, patches and labels all inside the band, legible.
- BEAT 4 (whole-beat re-record for the closing line ONLY;
  everything else verbatim, including the Dec 23 sentence
  "Six episodes ago, alpha was just the number that
  blends."). Wording history, stated plainly: the original
  brief's successor named OpenColorIO; that variant was
  recorded once (take backed up outside the folder as
  beat4-opencolorio-superseded.mp3) and then SUPERSEDED the
  same evening when the owner restructured Color in
  Software — the section now opens with a new working-color-
  space intro episode and OpenColorIO is its finale. The
  CONFIRMED line (owner, Dec 23, 2026, 18:36 EST), recorded
  verbatim: "What runs this pipeline for a living is where
  the series goes next: Color in Software — the color-
  managed tools of the trade, beginning with the working
  color space." Final take audio-umbrella/beat4.mp3,
  1,405,412 bytes; ASR confirms the line verbatim, the
  Dec 23 sentence present, OpenColorIO and the original
  "next story" line absent, full transcript matches.
  Timings re-derived (small): fitted speech_end 93.500 s.
  Porter-Duff chip onsets re-fitted: over 12.000, in 12.761,
  atop 13.239, xor 13.957, plus 14.370 (were 12.848 /
  13.565 / 14.196 / 14.913 / 15.717) — frame-verified
  (t=12.3 only Over lit; t=14.6 all five lit). The closing
  on-screen band now reads "Next — Color in Software, the
  color-managed tools of the trade". Clip 94.133 s, decode
  clean.
- SUBTITLES: all 9 tracks regenerated (en 112, fr 109,
  es 102, it 102, pt-br 101, pt-pt 99, zh 75, pa 87 cues;
  studio 112 @ +10 s). The inserted passage and the new
  closing line verified exactly once in every track;
  OpenColorIO absent from every track and script. The 7
  translated scripts regenerated from the updated tables.
- CHAPTERS regenerated: 0:10 / 1:35 / 3:25 / 4:59. New
  plain total 383.50 s; expected landscape-with-intro-outro
  400.50 s. NOT rebuilt — the Mac build_all run produces
  the new final; the staged unlisted upload
  (youtu.be/9usgyeJHJ5o) is replaced after that build.

## TRIM (Dec 24, 2026 — owner-approved trim plan, alpha-trim-proposals-2026-12-24.md)

- WORD COUNT: narration 873 -> 636 (target 631 +/-5, in range).
  Beats: 103 / 203 / 177 / 153 words; sentences 6 / 14 / 9 / 11.
  All four beats changed, so all four re-recorded whole (Rueful
  Umbrella). New takes at healthy pace (142-153 wpm raw).
  New plain total 283.06 s = 4:43.1 (was 383.50 s) — under the
  5:00 ceiling with ~17 s of margin, so the plan's named
  fallback (cut beat 2's closing sentence) was NOT needed and
  the closing question stays. Expected landscape-with-intro-
  outro ~300 s, to be confirmed by the Mac build.
- CUTS: beat 1 — framebuffer sentence, "The setup is identical
  at heart", the aphorism, the fringe closing (scene compressed
  to six sentences); beat 2 — the error-size opener and
  "Nothing in the example is exotic"; beat 3 — the two vanish
  sentences merged ("At full or zero coverage, the error
  vanishes"), the gamma-persistence passage compressed to two
  sentences; beat 4 — the "by now familiar" opener cut, the
  composite sentence compressed to "Composite there, in values
  proportional to light." Four micro-trims to land the count:
  "a small number of bits" -> "few bits", "returns to the same
  bug" -> "returns to the bug", "encodes to about point seven
  three" -> "encodes to point seven three", "stays out of the
  encoding entirely" drops "entirely". The closing line is
  VERBATIM: "What runs this pipeline for a living is where the
  series goes next: Color in Software — the color-managed
  tools of the trade, beginning with the working color space."
- CLIP REMAP (make_clips.py): anchors re-based throughout;
  word_onset "plus" lookup in beat 4 replaced by the "light"
  onset of the compressed composite sentence (the plus glow
  lands on "light").
- DEVIATIONS (2, both forced by the cuts + the series chip
  rule): (1) beat 1's split-hold phase is DROPPED — it was
  timed to the cut closing sentence; the beat ends on the
  linear replay's finished frame and its "Every translucent
  edge inherits the error" band. (2) Beat 4's Porter-Duff chip
  row is REMOVED — the operator recital was cut, the words are
  no longer spoken, and chips time to spoken words.
- SUBTITLES: all 8 tracks regenerated (en 82, fr 90, es 85,
  it 85, pt-br 84, pt-pt 82, zh 64, pa 74 cues; studio 82 @
  +10 s); last EN cue ends 4:43.063, matching the fitted total.
  Translation lists edited in all 7 languages (sentence counts
  6/14/9/11 verified); the beat-3 merges merge the translations
  likewise; beat 4's composite sentence drops the operator
  recital in every language.
- CLIPS re-rendered: beat1 46.13 / beat2 90.27 / beat3 81.87 /
  beat4 65.13 s (segments 46.06 / 90.19 / 81.77 / 65.04; all
  decode clean).
- CHAPTERS regenerated: 0:10 / 0:56 / 2:26 / 3:48.
- NOT rebuilt — the Mac build_all run produces the new final;
  the staged unlisted upload is replaced after that build.
  NOTHING from the Alpha section publishes until the trim
  batch is rebuilt and re-staged.

## FALLBACK CUT — Dec 24, 2026 (appended to the TRIM entry above)

The trim's expected final (~300 s at the series' +17.03 s
intro/outro delta) sat ON the owner's 5:00 ceiling, not under
it, so the plan's pre-named fallback was applied: beat 2's
closing question sentence ("The only question is whether it
was computed on the light, or on the codes.", -15 words) is
CUT. Beat 2 only; beats 1/3/4 untouched.

- WORD COUNT: narration 636 -> 621 (beat 2: 203 -> 188 words,
  sentences 14 -> 13; episode sentence counts now 6/13/9/11).
- Beat 2 re-recorded whole (Rueful Umbrella, no splice):
  audio-umbrella/beat2.mp3, 1,244,132 bytes, raw 76.44 s
  (148 wpm raw). Independent ASR (faster-whisper small)
  confirms the full transcript matches the new script — the
  only diffs are ASR digit renderings of the spoken number
  forms — and the closing question is absent. The superseded
  636-word take is backed up outside the folder at
  /tmp/ep27-bak/beat2-trim636-superseded.mp3.
- timings.json beat 2 re-derived (align_beat, small): fitted
  speech_end 89.348 -> 82.609 s, 13 sentences; beats 1/3/4
  entries byte-identical (verified by diff against the
  pre-fallback file).
- make_clips.py needed NO change: beat 2's anchors reference
  sentences 1-12 only, and the final composite tableau simply
  holds for the shorter remainder. clips/beat2.mp4
  re-rendered: 83.50 s (segment 83.41 + encoder padding),
  full decode clean; final frame verified content-rich (the
  board, patches and both composite results on screen).
- SUBTITLES: the sentence removed from all 7 translation
  tables in make_subtitles.py; all 8 tracks regenerated
  (en 80, fr 88, es 84, it 84, pt-br 83, pt-pt 81, zh 63,
  pa 73 cues; studio 80 @ +10 s); last EN cue ends 4:36.281,
  matching the new fitted total. The closing question is
  absent from every track and every translated script.
- New plain total 276.28 s = 4:36.3 (segments 46.06 / 83.41 /
  81.77 / 65.04). NOTE: this is the MEASURED total — the
  ~268 s estimate assumed a brisker take than the series'
  normal pace delivered. Expected landscape-with-intro-outro
  = 276.28 + 17.03 = 293.31 s = ~4:53 — under the 5:00
  ceiling with ~7 s of margin, to be confirmed by the Mac
  build.
- CHAPTERS regenerated: 0:10 / 0:56 / 2:19 / 3:41.
- NOT rebuilt — the Mac build_all run produces the new
  final; the staged unlisted upload is replaced after that
  build.
