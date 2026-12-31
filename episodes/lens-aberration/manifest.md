# What is Lens Aberration? — build manifest

## TRIM — Dec 26, 2026 (owner-approved recommended mix; Ep49)
Narration words per beat now [158, 145, 169, 160] (total 632). Beats [1, 2, 3, 4] re-recorded whole (Rueful Umbrella); timings re-derived; TAIL_PAD re-measured {1: 0.52, 2: 0.29, 3: 0.24}; subtitles regenerated in all 8 tracks; plain duration 273.31 s, estimated final ≈4:50. Beat 4's cancel sentence carries the number repair: the promise it answers was Concave's close, now Episode 46 (was 'Episode 82' in the old 125 map). Beat 1's 'the last three episodes' and 'a bargain the F-number episode will cash in full' — the F-number tail was trimmed per the itemized plan; the forward reference itself remains true (F-Number sits in Cameras) but is no longer cashed as a promise. Beat 1 S1's 'last three episodes' is TRUE under the mix (Concave, Focal Length, Angle of View precede). Pre-trim out/ finals are STALE. Pass history: the first trim pass landed at 658 words with an estimated final of 5:02 (over the ceiling at the takes' measured pace), a second tightening pass reached 639 words / est 5:00, and a final micro-trim of beats 3-4 settled at 632 words / est 4:50.




Goal: this episode must be re-creatable from scratch from this
folder. Finals are produced by the owner's Mac build_all (chain:
build_umbrella.py → make_subtitles.py → join_umbrella.py);
make_clips.py, make_timings.py and the card tools were run here
on the VM during prep (Dec 21, 2026).

Produced Dec 21, 2026 under the owner's production go for the
Optics and Lenses section, on the approved draft
(files/doc-review/ep48-lens-aberration-script-draft-2026-12-21.md),
used verbatim. Final flat position (sections.json, Dec 21, 2026):
**Episode 84**, in the Optics and Lenses section (80–87) of
the 108-episode order. Card hue: hue(48) =
((48−1)×137.508) mod 360 = 342.9°.

STATUS (Dec 21, 2026): PREP COMPLETE except landscape beat clips
— see CLIPS note. Everything build_all.py consumes is in place:
script.md, narration takes, timings.json, TAIL_PAD patched,
cards, subtitles, chapters.md. Finals PENDING the Mac build.

## SOURCE note
Narration is the owner-approved script draft of Dec 21, 2026,
used VERBATIM (4 beats: 1 The Rim Bends Too Hard · 2 Color Splits the Focus · 3 Off to the Side, Things Smear · 4 The Fix Is a Negotiation; 9/10/10/10 sentences).
Facts are anchored in source.md. Spelling follows the owner's
Dec 20, 2026 rule: American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 71.16 / 67.36 / 83.84 / 86.68 s; fitted
at ATEMPO 0.92. TAIL_PAD {1: 0.52, 2: 0.57, 3: 0.22} brings the first three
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
people, no readable text): plate-branches.mp4 (bare branches against a dusk sky — the chromatic-fringing exhibit, under the fringing callouts). Drawn: the spherical caustic and blur disc, the red/blue focal split (longitudinal) and the corner magnification split (lateral), the off-axis point fanning into the coma flare, the astigmatic line foci, the curved focal surface, the barrel/pincushion grids. OWNER FLAGS HONORED: the six-aberration count is presentational in the narration and is NEVER printed as a total on screen (panels are named individually); the coma tail is not labelled with a canonical direction; distortion is shown only as the typical pairing the draft names.
Four frames per episode were spot-checked during prep; five
text-overlap defects found in the first pass (concave beat 2,
aberration beat 1, zoom beat 3, coating beat 2) were fixed in
make_clips.py and re-verified from re-rendered frames.

## CLIPS note
clips/beat1–4.mp4 render on the VM with make_clips.py (30 fps,
full segment length; expected segment durations ≈ the fitted
takes plus TAIL_PAD; episode total 5:47 including the
10 s intro card — see chapters.md). Rendering ran under extreme
fleet contention on Dec 21, 2026 and was still in progress when
this manifest was written; per-beat render workers retry
automatically and skip finished beats. If any beat clip is
missing when the parent syncs, run `python3 make_clips.py` in
this folder on the Mac first (all inputs it needs — timings,
plates, panels — are in place), then build_all.

## COVER VERIFICATION (owner requirement — from the rendered
cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 48" (pre-atlas card; regenerated as Episode 84 in the final card run) and "What is Lens Aberration?"
  seen exactly, Title Case; card-tool hue 342.9° =
  golden-angle hue(48). 
- Portrait intro card: "What is Lens Aberration?" only — no episode number,
  by design on portrait cards.

## SUBTITLES note
subtitles/ holds 8 SRTs (en default; es/fr/it/pa/pt-br/pt-pt/
zh) plus the English Studio SRT; script.<lang>.md translated
scripts alongside script.md — machine-draft translations,
sentence-aligned to the English in every language. English cue
count 99.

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

## XREF FIX — Dec 21, 2026
- Beat 4: "Episode 46" (Concave Lens) corrected to "Episode 82" under the color-first order (one of the 24 mechanical fixes approved by François, Dec 21, 2026, 21:00 EST; files/doc-review/color-first-xref-audit-2026-12-21.md).
- Method: whole-beat re-record (Rueful Umbrella via umbrella_record.py; sub-sentence fragment — a standalone phrase take would carry fragment prosody). Take: 86.68s raw → 86.16s raw.
- timings: beat 4 re-derived with make_timings.py's align_beat() (word timestamps; speech_end 93.130) and merged into timings.json; beats 1–3 entries unchanged. Model: faster-whisper BASE — the small model was repeatedly OOM-killed under fleet memory pressure (documented fallback).
- Subtitles regenerated — all 8 tracks carry "Episode 82" (fr "épisode 82", es "episodio 82", it "episodio 82", pt "episódio 82", zh "第 82 集", pa "ਐਪੀਸੋਡ 82"). script.md, panels.py and make_subtitles.py tables updated; script.<lang>.md ×7 regenerated. chapters.md unchanged (beat 4 is last; no boundary moves).
- No beat-4 clip existed to re-render (clips/ holds beat 1 + plate). Finals NOT rebuilt — they ride the next Mac build run.


---
ATLAS RENUMBER (Dec 22, 2026): this episode's final number is Episode 84 (Optics and Lenses, Episodes 80–87, in the 125-episode final order). Card verifications in this file cite the pre-atlas card; cards were regenerated at the final numbers by the Dec 21, 2026 final card run on the Mac, and the VM card copies were not pushed.

---
PHOTO REWORK (Dec 31, 2026): demonstrations moved onto one
photograph (clips/plate-photo.jpg + photo_demos.py; see
source.md). Beats 1–3 visuals reworked in make_clips.py; beat
4 untouched except its on-screen negotiation list now matches
the Dec 31 citation fix ("Episode 45", was 46 — the fix pass
had updated script.md/panels.py/make_subtitles.py and the
beat-4 take but not the list text inside make_clips.py).
Narration: no changes in this pass. Finals ride the Mac build.
