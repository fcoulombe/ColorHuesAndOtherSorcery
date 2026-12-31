# What is Field of View? — build manifest

## RETITLE + REFRAME — Dec 31, 2026 (owner ruling, Color chat, Dec 31, 2026, 08:50 EST)
Retitled from "What is Angle of View?" to "What is Field of View?"
(slug angle-of-view and position Ep47 unchanged). Unlike the
Dec 26, 2026 title-only retitles, the narration is REFRAMED: the
quantity is taught as FIELD OF VIEW throughout, with ONE bridging
line in beat 1 — "In a lens datasheet, that same angle carries
another name: the angle of view, quoted diagonal, horizontal, and
vertical." Beat 1 sentence 2 now names the field of view at first
definition; beat 2's three "angle (of view)" references became
"field of view". All claims and numbers unchanged (Dec 31, 2026
Optics fact check: Ep47 flawless, 12/12). 421 narration words
(was 394). Both beats RE-RECORDED whole (Rueful Umbrella),
timings re-derived, subtitles regenerated in all 8 tracks
(translation tables in make_subtitles.py updated sentence-for-
sentence; pt-BR/pt-PT kept distinct). On-screen updates: beat-1
header/TITLES → "Focal Length Plus Format Makes the Field of
View" (HEADERS in build_umbrella.py kept == panels.TITLES);
make_clips.py diagram line → "Focal length + frame = field of
view" (both orientations); the territory chips' anchor moved
A[8] → A[9] for the inserted bridging sentence. Cards deleted
and regenerated with the new title at the SAME v2 hue (position
unchanged). sections.json title updated + RETITLE PASS note
appended.

## SPLIT-OFF — Dec 26, 2026 (owner-approved recommended mix; Ep48)
Created from episodes/focal-length/ beats 3–4, inherited whole:
394 narration words, NO re-record (takes md5-verified: beat1
ex-beat3 7cb3a855…, beat2 ex-beat4 4a51ecc6…; timings are the
parent's beats 3–4 subset). TAIL_PAD {1: 0.37} (the parent's
beat-3 pad; beat 2 is last). NEW cinematic opening on beat 1:
generated photographic plate clips/plate-vista.mp4 (1280×720,
24 fps, 10.000 s — dusk mountain lake, centered peak) under a
programmatic crop-zoom for t < A[2] (16.91 s): the visible frame
narrows smoothly from the full vista to 60% of its width, with a
white frame line and corner ticks; the band "One lens — the
frame behind it decides the view" lands at A[1] (1.70 s); the
parent's wedge diagram takes over at A[2]. Proof frames:
hidden_files/optics-mix-proof-2026-12-26/angle-of-view/
(opening-narrow, diagram-takeover verified). Subtitles
regenerated in all 8 tracks (en 51 cues; plain duration
167.76 s; estimated final ≈3:05). Cards regenerated at the
169-order position (hue 342.9°) — see the card pass note.
make_clips.py carries the episode-local fonts/ fix (DejaVu
bundled) for the Mac build.

# What is Focal Length? — build manifest

Goal: this episode must be re-creatable from scratch from this
folder. Finals are produced by the owner's Mac build_all (chain:
build_umbrella.py → make_subtitles.py → join_umbrella.py);
make_clips.py, make_timings.py and the card tools were run here
on the VM during prep (Dec 21, 2026).

Produced Dec 21, 2026 under the owner's production go for the
Optics and Lenses section, on the approved draft
(files/doc-review/ep47-focal-length-script-draft-2026-12-21.md),
used verbatim. Final flat position (sections.json, Dec 21, 2026):
**Episode 83**, in the Optics and Lenses section (80–87) of
the 108-episode order. Card hue: hue(47) =
((47−1)×137.508) mod 360 = 205.4°.

STATUS (Dec 21, 2026): PREP COMPLETE except landscape beat clips
— see CLIPS note. Everything build_all.py consumes is in place:
script.md, narration takes, timings.json, TAIL_PAD patched,
cards, subtitles, chapters.md. Finals PENDING the Mac build.

## SOURCE note
Narration is the owner-approved script draft of Dec 21, 2026,
used VERBATIM (4 beats: 1 The Number on the Barrel · 2 Measured at Infinity · 3 Focal Length Plus Format Makes the Angle · 4 Same Lens, Different Character; 11/8/9/10 sentences).
Facts are anchored in source.md. Spelling follows the owner's
Dec 20, 2026 rule: American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 79.40 / 69.76 / 71.56 / 82.44 s; fitted
at ATEMPO 0.92. TAIL_PAD {1: 0.44, 2: 0.63, 3: 0.37} brings the first three
joins to ≈0.72 s of air. Loudness is applied in the build chain
(−16 LUFS / TP −1.5 target).

## TIMINGS note (deviation, disclosed)
timings.json was produced per-beat with a driver using
faster-whisper **tiny** (int8) instead of the template's small
model: on Dec 21, 2026 the VM was shared by the full parallel
production fleet and the small model was OOM-killed on every
attempt (six full-run attempts plus per-beat small and base
attempts). Sentence counts match the script exactly in every
beat; the source field inside timings.json states the model
honestly. One alignment crash (focal-length beat 1, a number
expansion edge in the inherited table) was worked around in the
driver only; the episode's make_timings.py is unmodified.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plate
(1280×720, 24 fps, 10.000 s, dark photographic register, no
people, no readable text): plate-moon.mp4 (full moon over a mountain ridge at night). Drawn: the infinity definition with the parallel bundle, the rear-nodal-point offset, the angle wedges per focal length, the two format rectangles, the same-scene framings, the telescope and microscope chains. STANDING FLAG HONORED: every angle printed on screen is a HORIZONTAL angle for the 36 mm frame width (50 mm ≈ 40°, 24 mm over 70°, 85 mm ≈ 24°, 200 mm ≈ 10°); no diagonal figure appears anywhere.
Four frames per episode were spot-checked during prep; five
text-overlap defects found in the first pass (concave beat 2,
aberration beat 1, zoom beat 3, coating beat 2) were fixed in
make_clips.py and re-verified from re-rendered frames.

## CLIPS note
clips/beat1–4.mp4 render on the VM with make_clips.py (30 fps,
full segment length; expected segment durations ≈ the fitted
takes plus TAIL_PAD; episode total 5:41 including the
10 s intro card — see chapters.md). Rendering ran under extreme
fleet contention on Dec 21, 2026 and was still in progress when
this manifest was written; per-beat render workers retry
automatically and skip finished beats. If any beat clip is
missing when the parent syncs, run `python3 make_clips.py` in
this folder on the Mac first (all inputs it needs — timings,
plates, panels — are in place), then build_all.

## COVER VERIFICATION (owner requirement — from the rendered
cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 47" (pre-atlas card; regenerated as Episode 83 in the final card run) and "What is Focal Length?"
  seen exactly, Title Case; card-tool hue 205.4° =
  golden-angle hue(47). 
- Portrait intro card: "What is Focal Length?" only — no episode number,
  by design on portrait cards.

## SUBTITLES note
subtitles/ holds 8 SRTs (en default; es/fr/it/pa/pt-br/pt-pt/
zh) plus the English Studio SRT; script.<lang>.md translated
scripts alongside script.md — machine-draft translations,
sentence-aligned to the English in every language. English cue
count 103.

## FINALS
PENDING — prep-only mode (owner instruction, Dec 21, 2026, 09:58
EST): no finals were produced on the VM. When the owner fires
build_all on the Mac, this folder produces landscape + portrait
finals with exactly 8 subtitle tracks (en default; es/fr/it/pa/
pt-br/pt-pt/zh) into files/out/. Non-syncing files the parent
must bulk-push to the Mac for this episode: intro-card.mp4,
intro-card-portrait.mp4, outro-card-landscape.mp4,
outro-card-portrait.mp4, timings.json, script.md,
script.<lang>.md (x7), subtitles/ (9 files), chapters.md,
manifest.md, source.md. Synced automatically: folder-root *.py,
audio-umbrella/*.mp3, clips/*.mp4.


---
ATLAS RENUMBER (Dec 22, 2026): this episode's final number is Episode 83 (Optics and Lenses, Episodes 80–87, in the 125-episode final order). Card verifications in this file cite the pre-atlas card; cards were regenerated at the final numbers by the Dec 21, 2026 final card run on the Mac, and the VM card copies were not pushed.
