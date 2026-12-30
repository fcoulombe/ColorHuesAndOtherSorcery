# What is Painter's Algorithm? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Alpha Compositing section (Dec 21, 2026 "Go"), on the approved draft
(files/doc-review/ep59-painters-algorithm-script-draft-2026-12-20.md),
used verbatim. Final flat position (sections.json, Dec 21, 2026):
**Episode 59**, in the Alpha Compositing section (58–63) of the
108-episode order. Card hue: hue(59) = ((59−1)×137.508) mod 360
= 55.5°.

STATUS (Dec 21, 2026): PREP-ONLY, per the owner's pipeline change of
Dec 21, 2026 (09:58 EST) — every production input is complete and
verified in this folder; NO finals were built on the VM and nothing
sits in files/out/ for this episode. The Mac `build_all` run
(build_umbrella → make_subtitles → join_umbrella) produces the
finals with no further work. Files that do NOT ride the 10-minute
sync and must be pushed in bulk: intro-card.mp4,
intro-card-portrait.mp4, outro-card-landscape.mp4,
outro-card-portrait.mp4, timings.json, script.md, subtitles/,
script.<lang>.md, chapters.md, manifest.md, source.md.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026, used
VERBATIM (4 beats: 1 Paint the Far Things First · 2 An Order, Not a
Measurement · 3 The Cycles That Break It · 4 Buried, Not Dead;
10/11/10/9 sentences). Production rules honored: the 1972 method is
"proposed", not "invented"; the beat-4 survival claim is scoped to
compositing/layered rendering; no order-independent transparency,
no OpenEXR deep-data reference. Facts are anchored in source.md.
Spelling follows the owner's Dec 20, 2026 rule: American "color" in
all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per beat
in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 71.12 / 73.44 / 81.64 /
78.60 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.53, 2: 0.45, 3: 0.53}
brings the first three joins to ≈0.73 s of air, bridged by the
room-tone bed. Loudness at build time: the series chain (compressor
+ measured loudnorm), −16 LUFS / TP −1.5 target.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plates
(1280×720, 24 fps, 10.000 s, dark photographic register, no people,
no readable text): plate-vista.mp4 (layered mountain landscape at
dusk), plate-canvas.mp4 (dark studio, canvas on an easel).
Programmatic overlays carry the information: the back-to-front
painted landscape, the depth-order list, the occlusion cycle ring,
the piercing polygons and the Z-buffer grid are genuinely
diagrammatic and stay drawn. Designation chips land on their
spoken words (timings.json word onsets). Beat clips rendered at
full segment length, 1280×720, 30 fps: 77.93 / 80.37 / 89.37 /
85.53 s (segments 77.83 / 80.28 / 89.27 / 85.43 + encoder padding).
VM render adaptations (Dec 21, 2026, this VM's shared-CPU/memory
storm only; outputs unchanged): frames stream to ffmpeg as
rawvideo instead of PNG files, plate frames are cached as JPEG in
the PlateReader, clip encodes run at veryfast/crf 20.

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 59" and "What is Painter's
  Algorithm?" seen exactly, Title Case. Saturated-pixel circular
  mean hue 84.4° → implied base sting hue 28.9° (84.4 − 55.5),
  consistent with the series base (≈25–30°) — hue OK.
- Portrait intro card: "What is Painter's Algorithm?" (title only,
  by design on portrait cards), mean hue 85.7° → implied base
  30.2° — hue OK.
- Outro cards: the shared series outro hue-rotated to 55.5°.

## SUBTITLES
subtitles/ holds 8 SRTs (en default; es/fr/it/pa/pt-br/pt-pt/zh)
timed against the PLAIN cut plus painters-algorithm.en.studio.srt
(English pre-shifted by the 10 s card). Plain total 332.81 s.
Cue counts: en 97, fr 96, es 88, it 89, pt-br 88, pt-pt 87,
zh 63, pa 81. Translated scripts script.<lang>.md — machine-draft
translations, sentence-aligned [10,11,10,9] in every language.
Chapters in chapters.md. Segments (plain cuts): 77.83 / 80.28 /
89.27 / 85.43 s.

## TIMINGS note
timings.json was produced with the VM memory fallback the whole
Dec 21, 2026 fleet used: faster-whisper **base** (int8, beam 1,
45 s chunks) instead of small — the small model's processes were
OOM-killed repeatedly on this shared VM. Alignment method,
ATEMPO and file format are the standard make_timings.py ones;
make_timings.py (small) can regenerate the file on the Mac if
desired. ASR word streams are cached in /tmp.

## DEVIATIONS FROM THE DRAFT
None in the narration.

## BEAT 3 CYCLE VISUAL — FIXED Dec 23, 2026
François's verdict on the staged cut (screenshot at 3:07): the first
scene of beat 3 "makes no sense." It drew three rounded-rectangle
BARS labelled Polygon 1/2/3 that never overlapped (disjoint y bands),
with gold arrows implying covering — three separate bars cannot show
a cyclic overlap. Replaced ONLY that scene in make_clips.py (same
anchors: planks staggered from A[2], caption at A[3]; rest of beat 3
and all other beats untouched): three long flat planks (500×96) lie
along the sides of a triangle, extended past the corners so each pair
crosses exactly once — Polygon 2 (blue) lies over Polygon 1 (orange)
at the bottom-right crossing, Polygon 3 (green) over Polygon 2 at the
bottom-left, and Polygon 1 over Polygon 3 at the top, the closing
crossing drawn by re-drawing the plank 1 ∩ plank 3 intersection in
plank 1's colour (Sutherland–Hodgman clip helper in make_clips.py).
Gold arrows removed; labels sit on the plank bodies away from the
crossings; header and caption unchanged. Beat 3 clip re-rendered on
the VM: 89.37 s, identical to the old clip's 89.37 s; frames at t=22
verified in landscape and in the build's portrait framing (blurred-pad
720×405 foreground) — all three crossings unambiguous. Episode NOT
rebuilt and the staged YouTube upload NOT touched; the Mac rebuild
and any re-upload are handled separately (the sync cron carries the
new clips/beat3.mp4 to the Mac automatically).

Direction correction (Dec 23, 2026): the pinwheel above ran
OPPOSITE to the beat 3 narration ("the first covers the second, the
second covers the third, and the third, reaching around, covers the
first"). Frame crops showed blue over orange (bottom-right), green
over blue (bottom-left), orange over green (top). Fixed surgically
in make_clips.py: planks now DRAWN in reverse order (3, 2, 1) with
the Sutherland–Hodgman patch moved to the top crossing (plank 3 ∩
plank 1 redrawn in plank 3's colour). Geometry, colours, labels,
header, caption and appearance stagger unchanged. Beat 3 clip
re-rendered: 89.3667 s, unchanged. Crop-zoom verification of the
t=22 frame, per crossing: bottom-right — Polygon 1 (orange) ON TOP
of Polygon 2 (blue); bottom-left — Polygon 2 (blue) ON TOP of
Polygon 3 (green); top — Polygon 3 (green) ON TOP of Polygon 1
(orange). The cycle now matches the narration exactly (1 over 2,
2 over 3, 3 over 1). Episode NOT rebuilt, staged upload NOT
touched; the corrected clip syncs to the Mac via the regular cron.

Beat 4 sentence added (Dec 23, 2026): at François's direction, one
sentence inserted into beat 4 after "...discarded before it is
painted.": "For opaque surfaces the order stops mattering entirely —
a renderer can draw front to back, nearest first, and the buffer
discards whatever arrives behind what is already drawn." Beat 4
re-recorded whole (Rueful Umbrella) and ASR-verified (faster-whisper
small transcript contains the sentence verbatim in substance);
timings.json re-derived for beat 4 (10 sentences, word counts match
the new script exactly; model documented in timings.json "source").
Beat 4 is now sentence index 2 = the new sentence; every later index
shifted +1. Anchor remap in make_clips.py beat4() verified against
the new sentence list: scene 1 (Z-buffer grid) spans sentences 0–3,
caption "No global sort, no cycles, no cutting" gated and faded at
A[3] (one stale A[2] fade reference left by the interrupted pass was
corrected to A[3]); scene 2 ("One winner per pixel is not blending")
spans sentences 4–6, panels from A[5], "Over is not commutative" at
A[6]; scene 3 (vista plate, transparent close) from A[7], summary
band at A[8], closing chip at A[9]. All 8 subtitle tracks + EN studio
SRT regenerated and verified to contain the sentence (or its
translation); the 7 translated scripts carry it too (subtitle tables
in make_subtitles.py updated for all languages). Beat 4 clip
re-rendered: 85.53 s -> 100.73 s (+15.20 s); frames checked at t=20
(grid scene, no caption during the new sentence), t=34 (caption in),
t=45 (scene 2 header), t=56 (commutative panels), t=75 (vista plate,
transparent header), t=93 (summary band + closing chip) — all land
on the right narration. Non-syncing files pushed to the Mac
byte-verified: script.md, timings.json, all 9 SRTs, all 7 translated
scripts. chapters.md unchanged (beats 1–3 untouched, so the beat-4
start is unchanged). Episode NOT rebuilt, staged upload NOT touched.

## BEAT 4 REWORK — ALPHA REQUIRES THE PAINTER (Dec 23, 2026)

Owner direction (Dec 23, 2026, 17:15 EST), proposal approved as
written (17:54 EST): files/doc-review/
ep23-alpha-requires-painter-proposal-2026-12-23.md. Beat 4's
framing changed: the Z-buffer spine is gone; the beat now argues
that alpha REQUIRES the painter's order — a transparent pixel's
color is a mix, and a mix cannot be computed before its
ingredients exist. Beat 4 retitled "Buried, Not Dead" -> "Alpha
Still Needs the Painter" (script.md, panels.py TITLES,
build_umbrella.py HEADERS, make_subtitles.py titles, chapters.md).
Beats 1–3 completely untouched (audio, timings entries and every
subtitle cue verified unchanged).

THE DEC 23 FRONT-TO-BACK SENTENCE — REMOVED, stated plainly: the
sentence added the same morning at the owner's request ("For
opaque surfaces the order stops mattering entirely — a renderer
can draw front to back, nearest first, and the buffer discards
whatever arrives behind what is already drawn.") is REMOVED as a
standalone sentence, and the Z-buffer depth-grid scene built
around it is cut. Its kernel — opaque surfaces can be drawn in
any order — is demoted into a contrast clause in the new
sentence 3. The Z buffer is named exactly once in the new beat,
subordinate, about the opaque world only (sentence 11); its
mechanics are explained nowhere in the episode. source.md
re-anchored accordingly (Beat 4 now anchored in "Alpha
compositing": over is defined on the front/back pair; the back
color is an input to the arithmetic).

Narration: new beat-4 text verbatim from the approved proposal
(247 words). NOTE: the text splits into 12 sentences under
panels.split_sentences (the proposal's map said 10; the thesis
and the demonstration span two sentences each) — scenes are
anchored by content: scene 1 = sentences 1–4, scene 2 = 5–8,
scene 3 = 9–12. Beat 4 re-recorded whole (Rueful Umbrella via
umbrella_record.py): raw take 102.48 s. ASR verification
(faster-whisper small, independent transcript): the new text is
present in substance word for word, and the old Z-buffer passage
("lost its job", "resolves depth pixel by pixel", "order stops
mattering", "No global sort") is entirely absent. timings.json
beat 4 re-derived with faster-whisper small (12 sentences,
fitted speech_end 111.043 s; model documented in the file's
source field); beats 1–3 entries verified byte-identical after
the splice. Beat-4 segment 100.73 s -> 111.39 s; plain total
348.03 s -> 358.77 s; expected landscape-with-intro-outro
365.03 s -> 375.77 s.

Visuals: beat4() fully rewritten around ONE new procedural
plate — a car interior seen from the back seat (windshield
daylight gradient + soft silhouettes, A-pillars, dashboard,
steering wheel, two seat backs; PIL shapes/gradients/blur, no
people, no readable text) — with a tinted glass pane (amber
(250, 176, 92), alpha 0.35) composited by real per-pixel over
math (numpy, premultiplied form). Scene 1: the finished blend,
with an ingredient strip landing on sentence 4 ("a mix cannot
be computed before its ingredients exist") decomposing one
marked pane pixel into tint + back -> pixel swatches sampled
from the computed arrays, with the over formula and alpha =
0.35 shown. Scene 2 (sentences 5–8), visuals synced to the
narration sentence by sentence: the glass alone over darkness
(the back slot in the strip is EMPTY — dashed outline, no
swatch — and the pixel swatch is the honest glass-over-darkness
value); on sentence 7 ("Paint the interior first, the glass
over it...") the right order is built — interior wipes in
first, then the glass blends over it, seats and dashboard
amber-shifted inside the pane, untouched outside, both strip
swatches present; on sentence 8 the glass-first frame returns
and, at the second "paint" (word onset measured from
timings.json), the opaque interior wipes over it and the tint
visibly dies — the final frame is plain interior and the strip
shows pixel = back (the glass contributes nothing). Scene 3:
sentence 9's non-commutativity shown on the demo's own two
outcomes as side-by-side thumbnails (interior-over = glass
buried; glass-over = tint survives), then the previous closing
construction (vista plate) with the summary band reworded to
"Where alpha is involved, the order is forced — back to front,
then blend." and the closing chip on the final sentence. The
pre-existing cosmetic note stands unchanged: the closing chip's
sub-line is wider than its box (present in the previous cut,
left as built). Clip re-rendered: 111.47 s, full decode clean.
Frame checks read from the stills AND from the rendered clip
itself: t=10 (plate + pane), t=30 (strip, both swatches,
result = correct blend), t=44 (glass alone, empty back slot,
dark pixel swatch), t=57 (right order mid-build), t=59 (right
order complete), t=64 (glass-first frame, empty slot), t=67
(burial wipe at the marker — strip pixel flips to the interior
color), t=69 (buried: plain interior), t=75 (thumbnails),
t=86 (vista + new band), t=105 (closing chip).

Subtitles: beat-4 sentence tables replaced in make_subtitles.py
for all 7 translation languages (beat 4 only; beats 1–3 tables
untouched) and all 9 tracks regenerated. Cue counts: en 104,
fr 101, es 94, it 95, pt-br 96, pt-pt 94, zh 68, pa 86 (EN
studio 104 at the +10 s shift; beat 4 studio opens 00:04:17,380
with the new first sentence). Verified: beats 1–3 cue text AND
timings byte-identical to the previous tracks in all 8
languages; the old beat-4 opening line is absent from every
track and translated script; "Z buffer" occurs exactly once in
the EN track. Translated scripts regenerated by
make_subtitles.py with the new beat title. chapters.md: only
the beat-4 title line changed (beat 4 still starts 4:17).
script.md's stale header corrected while the file was open
(Episode 59 / Episodes 58–63 -> Episode 23 / Episodes 22–27);
source.md header updated to Ep23 with it.

Mac pushes for this rework (Dec 23, 2026, byte-verified serial —
every bytes_written equals the VM file size): script.md,
source.md, timings.json, chapters.md, manifest.md, panels.py,
make_clips.py, make_subtitles.py, build_umbrella.py, all 7
translated scripts, all 9 SRTs, audio-umbrella/beat4.mp3
(1,660,772 B) and clips/beat4.mp4 (6,161,244 B, pushed
explicitly). Staging package
files/publishing/staging/alpha-section/ep23-painters-algorithm/
refreshed (subtitles + studio SRTs regenerated at +10 s,
description chapter title, notes.md); its video is NOT replaced
— François rebuilds on the Mac first (expected final 375.77 s),
and the current unlisted upload https://youtu.be/_LSXDR4oL70
stands until the replacement pass. Episode NOT rebuilt on the
VM; nothing public.

## TRIM TO UNDER 5 MINUTES (Dec 24, 2026)

Owner decision (Dec 24, 2026): no episode over 5 minutes; the
approved plan (files/doc-review/alpha-trim-proposals-2026-12-24.md)
cut this episode 841 -> 622 words. Executed as approved; final
narration count 625 words (target 622, within the plan's ±5) —
beats 132 / 127 / 142 / 224; sentence counts 9 / 8 / 8 / 12.
Six one-word micro-trims inside already-compressed or unprotected
sentences were needed to land the count (the plan's per-item
savings ran ~1 word optimistic on em-dash sentences): beat 1
closing drops "also"; beat 2 "The order that results is called"
-> "The resulting order is called", "that will end up buried" ->
"that end up buried"; beat 3 piercing sentence drops "also";
beat 4 "the front layer's coverage" -> "the front coverage",
beat-4 sentence 11 drops "exactly". Every protected element of
the plan is preserved, including beat 1's closing answer to
Ep22's stack-order question.

All four beats re-recorded whole (Rueful Umbrella,
umbrella_record.py; the plan changed narration in every beat).
New raw takes 50.08 / 48.08 / 54.12 / 89.84 s at 150–158 wpm
(no dragged takes). Fitted segments (ATEMPO 0.92 + TAIL_PAD,
pads unchanged): 54.96 / 52.71 / 59.36 / 97.65 s. NEW PLAIN
TOTAL 264.68 s (4:24.7) — under the 5:00 ceiling; the plan's
≈4:42 estimate assumed the old takes' pace. Expected
landscape-with-intro-outro ≈ 281.7 s (cards add ≈17 s).

timings.json re-derived (faster-whisper small; sentence counts
9/8/8/12 match the new narration). Anchors remapped in
make_clips.py: beat 1 final scene from new A[7], the "Visibility
is not calculated — it is buried" band REMOVED (it rode on cut
sentence 8); beat 2 scenes re-based (cards from A[3], rows from
A[3]/A[4], memory scene from A[5]; the Tree card fade is now
absolute 0.9 s; the "Any order that respects occlusion is a
valid one" band moved into the memory scene opening at A[4] —
its own sentence was cut, the band paraphrases the depth-order
definition); beat 3's reverse-painter closing scene (planks +
band) REMOVED with its narration — the rescue/cut scene now
closes the beat; beat 4 anchors unchanged (compressions only).
All four clips re-rendered and verified: decode clean, durations
55.03 / 52.80 / 59.43 / 97.73 s (segments +0.07–0.09 s).

Subtitles: translation tables in make_subtitles.py edited for
all 7 languages (cut sentences deleted, compressed sentences
compressed in parallel); all 9 tracks regenerated. Cue counts:
en 79, fr 76, es 74, it 75, pt-br 76, pt-pt 74, zh 51, pa 72
(studio en 79 at +10 s). Translated scripts regenerated.
chapters.md regenerated (beat starts 0:10 / 1:04 / 1:57 /
2:57). Spelling sweep: no "colour" in show text (the only hit
is the ASS header field name PrimaryColour, an exempt code
identifier). Episode NOT rebuilt on the VM; staged upload
untouched — François rebuilds on the Mac, then the replacement
pass re-stages.
