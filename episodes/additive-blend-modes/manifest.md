# What is Additive Blending? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Alpha Compositing section (Dec 21, 2026 "Go"), on the approved draft
(files/doc-review/ep62-blend-modes-script-draft-2026-12-20.md),
used verbatim. Final flat position (sections.json, Dec 21, 2026):
**Episode 62**, in the Alpha Compositing section (58–63) of the
108-episode order. Card hue: hue(62) = ((62−1)×137.508) mod 360
= 108.0°.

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
VERBATIM (4 beats: 1 Plus: The Operator That Adds Light · 2
Multiply and Screen: The Layer Pair · 3 The Contrast Family · 4
Modes Still End in Over; 11/12/10/11 sentences). Production rules
honored: Soft Light is given NO formula anywhere (it has no
canonical one — the visuals show three diverging tool curves);
Dissolve and the hue-family modes are omitted; "stacked filters"
keeps its "reads like" hedge. Facts are anchored in source.md.
American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per beat
in audio-umbrella/, recorded Dec 21, 2026. Raw takes 82.28 / 75.84 /
73.80 / 77.24 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.45, 2: 0.32,
3: 0.23}. Loudness at build time: the series chain, −16 LUFS /
TP −1.5 target.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plates
(1280×720, 24 fps, 10.000 s, dark photographic, no people, no
readable text): plate-flame.mp4 (candle flame — beat 1), plate-
smoke.mp4 (smoke over dark glass — beat 4), plate-sparks.mp4
(embers — generated plate, unused in the final beat designs, kept
in clips/). Programmatic overlays carry the information: the
two-lamps addition, the 8-bit clip vs float headroom bars, the
multiply/screen ramps with their neutral elements, the overlay
S-curve and the soft-light divergence stay drawn. Chips land on
their spoken words. Beat clips at full segment length, 1280×720,
30 fps: 89.97 / 82.83 / 80.53 / 84.03 s (segments 89.88 / 82.75 /
80.45 / 83.96 + encoder padding). VM render adaptations as in the
neighbouring manifests (this VM only).

## COVER VERIFICATION (from the rendered cards, frames at 4.6 s)
- Landscape intro card: "Episode 62" and "What is Additive and
  Blend Modes?" seen exactly, Title Case. Saturated-pixel circular
  mean hue 135.7° → implied base sting hue 27.7° (135.7 − 108.0)
  — hue OK.
- Portrait intro card: "What is Additive and Blend Modes?" (title
  only), mean hue 136.4° → implied base 28.4° — hue OK.
- Outro cards: the shared series outro hue-rotated to 108.0°.

## SUBTITLES
subtitles/ holds 8 SRTs timed against the PLAIN cut plus
additive-blend-modes.en.studio.srt. Plain total 337.04 s. Cue
counts: en 102, fr 96, es 90, it 89, pt-br 87, pt-pt 90, zh 70,
pa 79. Translated scripts script.<lang>.md — machine-draft
translations, sentence-aligned [11,12,10,11] in every language.
Chapters in chapters.md. Segments (plain cuts): 89.88 / 82.75 /
80.45 / 83.96 s.

## TIMINGS note
timings.json was produced with the VM memory fallback the whole
Dec 21, 2026 fleet used: faster-whisper **base** (int8, beam 1,
45 s chunks) instead of small (repeated OOM kills on this shared
VM). Standard make_timings.py alignment and format;
make_timings.py (small) can regenerate on the Mac if desired.

## DEVIATIONS FROM THE DRAFT
None in the narration.

## DISTINCTION LINE — Dec 23, 2026
At François's direction (Dec 23, 2026 — sharpen the Ep24/Ep26
distinction where it is felt), beat 1 now opens with two new
sentences, verbatim in script.md / panels.py NARR / all subtitle
tables and translated scripts: "Porter-Duff decided where a
layer's paint survives — which parts of the pixel it covers.
Blend modes answer a different question: when two colors meet
in that pixel, what color do they make?" Nothing else in the
beat changed. (Beat 4 already states the same division from the
other side; the opening now mirrors it up front.)

Carry-through, same pattern as the Ep23/Ep25 sentence passes:
- Beat 1 re-recorded WHOLE (no splice), Rueful Umbrella, via
  build-tools/umbrella_record.py. New raw take 91.60 s (was
  82.28 s); fitted segment 100.02 s (was 89.88 s); clip 100.10 s
  (was 89.97 s). Plain total now 347.17 s (was 337.04 s).
  ASR-verified (faster-whisper small): both new sentences open
  the take, in order.
- Timings: beat 1 re-derived with faster-whisper **small**;
  beats 2–4 keep their Dec 21, 2026 base-model timings (takes
  unchanged) — timings.json's source field says exactly this.
  Beat 1 is now 13 sentences; new anchors (fitted): S1 0.00,
  S2 6.33, old S0 at 13.39.
- make_clips.py beat1() anchor remap (+2 throughout, since the
  insertion is at the top): plate scene now runs t < A[5]; the
  "Plus — the member that never divided anything" header moved
  from t=0 to A[2] (it belongs to old S0); the "Add the two
  pixels" band A[1]→A[3]; "Light simply adds" A[3]→A[5]; lamps
  + caption A[4]→A[6]; Linear-dodge gate A[5]→A[7] with
  word_onset(1, 5, "linear") → word_onset(1, 7, "linear")
  (measured onset 53.54 s); 8-bit/float panels A[8]→A[10];
  glow chips A[10]→A[12]. Clip re-rendered and frame-checked
  at every boundary: bare flame plate under both framing
  sentences, header lands on "Porter-Duff's family…", band on
  "Plus adds…", lamps caption on "Two lamps…", chip just after
  the spoken word "linear", panels on "Adding anything bright
  enough…", chips on "native language of glow".
- Subtitles regenerated (8 languages + EN studio SRT); every
  track opens with the two new sentences at 0.00–6.33 /
  6.33–13.39 (studio +10 s). Cue counts now: en 106, fr 100,
  es 94, it 93, pt-br 91, pt-pt 94, zh 73, pa 83. Translated
  scripts regenerated from the tables by make_subtitles.py.
- Chapters updated: beat 2 at 1:50, beat 3 at 3:12, beat 4 at
  4:33 (were 1:39 / 3:02 / 4:23).
- Mac pushes (serial, byte-verified): script.md, timings.json,
  chapters.md, all 9 SRTs, all 7 script.<lang>.md. The .py
  files, the new take and the re-rendered clip ride the sync
  cron. Episode NOT rebuilt; staged upload untouched.

## Dec 23, 2026 — RETITLE + REFOCUS (owner-approved package, Dec 23, 2026 18:07 EST)

- Title: "What is Additive and Blend Modes?" → **"What is Additive Blending?"**
  (proposal files/doc-review/ep26-retitle-and-opening-proposal-2026-12-23.md).
  Slug unchanged. Records updated everywhere (sections.json, map, Context.md,
  TOC record, release calendar, ready list, wikipedia-mapping — governing
  article now "Alpha compositing"). Live Facebook TOC post NOT touched.
- Refocus: the Multiply/Screen/contrast catalogue beats are CUT; the five
  modes moved to the Blend Modes atlas (Ep147–151, separate setup pass).
  New script 654 words (248/123/140/143): Beat 1 survives with one new
  successor sentence (S2); Beats 2–4 are "Addition Is What Light Does",
  "Where Addition Runs the World", "The Rest of the Shelf" (coda).
- Claim audit (source.md, run BEFORE recording): all claims in the approved
  draft PASS. One nuance recorded: dedicated star-trail stackers default to
  Lighten; pure summation is the single-long-exposure accumulation and is a
  used stacking method — narration stands.
- Recording: all 4 beats re-recorded whole (Rueful Umbrella). ASR
  verification (faster-whisper small, word similarity vs script):
  0.975 / 0.988 / 0.971 / 0.968 — diffs are ASR artifacts.
  Timings re-derived (ASR word onsets): speech ends 100.391 / 51.609 /
  60.022 / 55.957 s. TAIL_PAD {1: 0.40, 2: 0.35, 3: 0.33}.
  Plain total 270.43 s → expected Mac final ≈ 287.43 s (was 364.23 s).
- Clips: all 4 re-rendered. Beat 1 opening REPLACED: two REAL float32
  light fields summed per-pixel over a dark wall (the triangle/mix() code
  deleted in full); marker readouts sampled from the arrays — Lamp A 0.62,
  Lamp B 0.58, crossing 0.6200 + 0.5800 = 1.2000 exactly. Beat 2
  commutativity panels audited PIXEL-IDENTICAL (max abs diff 0); the
  over-contrast uses the Ep24 smoke-over-landscape pair recreated locally.
  Beat 3: persistent-buffer particle accumulation (132 particles, live
  counter), street-lamp halo with float core readout 1.84, 8-exposure
  star-trail stack, premultiplied-plus stored-value chips. Beat 4 coda:
  three catalogue cards, atlas shelf row, two-lamp close, smoke plate.
  Clip durations: 101.17 / 52.40 / 60.80 / 56.40 s; full decode clean;
  frame checks at every key moment; three text-overflow defects found by
  frame check and fixed before the render.
- Subtitles regenerated (9 files): en 79, fr 77, es 70, it 75, pt-br 70,
  pt-pt 71, zh 56, pa 66 cues; EN studio 79 @ +10 s. Beats 2–4 fully
  re-translated in all 7 languages; Beat 1 keeps its Dec 23 translations
  except the successor sentence. Chapters: 0:10 / 1:51 / 2:43 / 3:44.
- Cards regenerated at the new title and VERIFIED FROM THE RENDERED FRAME:
  landscape "Episode 26" + "What is Additive Blending?" (hue 197.7°),
  portrait title-only. All 4 card files pushed to the Mac byte-verified
  (intro card md5-verified after upload-back).
- Mac pushes (serial, byte-verified): script.md, source.md, timings.json,
  chapters.md, manifest.md, all 9 SRTs, all 7 script.<lang>.md, the 4
  cards, panels.py / make_clips.py / make_subtitles.py / build_umbrella.py
  / build.py, plus Context.md, series-episode-map.md and the publishing
  records at the project root. Audio takes and clips verified landed via
  the sync (sizes match).
- Episode NOT rebuilt on the Mac yet — François rebuilds; the staged
  upload https://youtu.be/HqDz4ieby4U (364.23 s, old title) stands until
  then and will be replaced by an upload carrying the new title.
