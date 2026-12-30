# What is an Aspheric Lens? — build manifest

## TRIM — Dec 26, 2026 (owner-approved recommended mix; Ep51)
Narration words per beat now [163, 158, 167, 164] (total 652). Beats [1, 2, 3, 4] re-recorded whole (Rueful Umbrella); timings re-derived; TAIL_PAD re-measured {1: 0.33, 2: 0.31, 3: 0.22}; subtitles regenerated in all 8 tracks; plain duration 274.86 s, estimated final ≈4:52. TRIM — Dec 26, 2026 (owner-approved Optics mix): 789 -> 652 words; all four beats re-recorded whole (Rueful Umbrella), timings re-derived. Inside the re-records: the three 'Episode 84' references (beats 1-2) corrected to Episode 49 (Lens Aberration, 169 order). Old out/ finals are STALE. Pre-trim out/ finals are STALE.


Goal: this episode must be re-creatable from scratch from this
folder. Finals are produced by the owner's Mac build_all (chain:
build_umbrella.py → make_subtitles.py → join_umbrella.py);
make_clips.py, make_timings.py and the card tools were run here
on the VM during prep (Dec 21, 2026).

Produced Dec 21, 2026 under the owner's production go for the
Optics and Lenses section, on the approved draft
(files/doc-review/ep50-aspheric-lens-script-draft-2026-12-21.md),
used verbatim. Final flat position (sections.json, Dec 21, 2026):
**Episode 86**, in the Optics and Lenses section (80–87) of
the 108-episode order. Card hue: hue(50) =
((50−1)×137.508) mod 360 = 257.9°.

STATUS (Dec 21, 2026): PREP COMPLETE except landscape beat clips
— see CLIPS note. Everything build_all.py consumes is in place:
script.md, narration takes, timings.json, TAIL_PAD patched,
cards, subtitles, chapters.md. Finals PENDING the Mac build.

## SOURCE note
Narration is the owner-approved script draft of Dec 21, 2026,
used VERBATIM (4 beats: 1 The Sphere's Built-In Error · 2 A Surface That Changes Its Mind · 3 Making the Unround · 4 The Phone in Your Pocket; 9/7/6/8 sentences).
Facts are anchored in source.md. Spelling follows the owner's
Dec 20, 2026 rule: American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 74.28 / 69.08 / 81.48 / 71.40 s; fitted
at ATEMPO 0.92. TAIL_PAD {1: 0.46, 2: 0.44, 3: 0.50} brings the first three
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
people, no readable text): plate-phone.mp4 (smartphone camera module macro, dark suite). Drawn: the sphere's caustic against the asphere's single crossing (exaggerated profiles, labelled as exaggerated), the slope-deviation curve growing with the fourth power of height, ground/polished/molded route panels, the phone's all-plastic element stack with the sensor kept in proportion. OWNER FLAGS HONORED: no "cheaper" claim for aspheric elements (smaller, lighter, often faster only); the phone stack is drawn all-plastic.
Four frames per episode were spot-checked during prep; five
text-overlap defects found in the first pass (concave beat 2,
aberration beat 1, zoom beat 3, coating beat 2) were fixed in
make_clips.py and re-verified from re-rendered frames.

## CLIPS note
clips/beat1–4.mp4 render on the VM with make_clips.py (30 fps,
full segment length; expected segment durations ≈ the fitted
takes plus TAIL_PAD; episode total 5:33 including the
10 s intro card — see chapters.md). Rendering ran under extreme
fleet contention on Dec 21, 2026 and was still in progress when
this manifest was written; per-beat render workers retry
automatically and skip finished beats. If any beat clip is
missing when the parent syncs, run `python3 make_clips.py` in
this folder on the Mac first (all inputs it needs — timings,
plates, panels — are in place), then build_all.

## COVER VERIFICATION (owner requirement — from the rendered
cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 50" (pre-atlas card; regenerated as Episode 86 in the final card run) and "What is an Aspheric Lens?"
  seen exactly, Title Case; card-tool hue 257.9° =
  golden-angle hue(50). 
- Portrait intro card: "What is an Aspheric Lens?" only — no episode number,
  by design on portrait cards.

## SUBTITLES note
subtitles/ holds 8 SRTs (en default; es/fr/it/pa/pt-br/pt-pt/
zh) plus the English Studio SRT; script.<lang>.md translated
scripts alongside script.md — machine-draft translations,
sentence-aligned to the English in every language. English cue
count 96.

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

## XREF FIXES (×3) — Dec 21, 2026
- Three references to Lens Aberration said "Episode 48"; corrected to "Episode 84" under the color-first order (three of the 24 mechanical fixes approved by François, Dec 21, 2026, 21:00 EST; files/doc-review/color-first-xref-audit-2026-12-21.md):
  - Beat 1: "Episode 84 left a defect with no alibi."
  - Beat 2: "Spend that freedom on Episode 84's defect" and "other errors on Episode 84's list".
- Method: whole-beat re-records of beats 1 and 2 (Rueful Umbrella via umbrella_record.py; sub-sentence fragments — standalone phrase takes would carry fragment prosody). Takes: beat1 74.28s raw → 75.60s raw; beat2 69.08s raw → 72.84s raw.
- timings: beats 1 and 2 re-derived with make_timings.py's align_beat() (word timestamps; speech_end 81.957 / 78.826) and merged into timings.json; beats 3/4 entries unchanged. Model: faster-whisper BASE — the small model was repeatedly OOM-killed under fleet memory pressure (documented fallback).
- Subtitles regenerated — all 8 tracks carry the three Episode 84 references (fr "épisode 84", es "episodio 84", it "episodio 84", pt "episódio 84", zh "第 84 集", pa "ਐਪੀਸੋਡ 84"). script.md, panels.py and make_subtitles.py tables updated; script.<lang>.md ×7 regenerated.
- chapters.md boundaries recomputed from the new fitted durations: beat 2 now starts 1:33, beat 3 at 2:52, beat 4 at 4:21.
- clips/beat1.mp4 predates the fix and needs a re-render at the new segment length (queued; VM frame renders were repeatedly OOM-killed tonight). No beat-2 clip exists. Finals NOT rebuilt — they ride the next Mac build run.

[Close-out note, Dec 22, 2026: the queued re-render was completed — beat 1 re-rendered from the fixed take and timings (2,482 frames, 82.73 s) and pushed to the Mac byte-verified.]


---
ATLAS RENUMBER (Dec 22, 2026): this episode's final number is Episode 86 (Optics and Lenses, Episodes 80–87, in the 125-episode final order). Card verifications in this file cite the pre-atlas card; cards were regenerated at the final numbers by the Dec 21, 2026 final card run on the Mac, and the VM card copies were not pushed.

## FIX1 — Dec 29, 2026 (coordinator spot-check defect)
Beat 1's "Spherical lens" label at (200,160) interleaved with the
centred A[2] sub-line "And yet for centuries, every surface was
spherical" (proof f-36.9). Label moved to (200,195) in
make_clips.py — same column, the beat-2 "Aspheric lens" label's
height; measured on the rebuilt master: label ink y182-206,
sub-line ink y131-155 → 27 px clear air; 46 px above the top ray;
dashed parent-sphere arc passes ≥25 px clear in this column
(centring over the lens at x=430 was rejected: the arc descends
to the lens apex through that spot). Placement only — wording,
anchors, gating unchanged. Sweep of all 35 prior proof frames +
fresh label-window frames found no other instance of the class.
Rebuilt on the Mac under the build lock (log
~/build-log-aspheric-fix1.txt, EXIT=0). New landscape master
md5 f4c69c5bf0ef8fc4005ccd9a567867d7, 291.900 s, 8 subtitle
streams; embedded SRTs byte-identical to the defective master
(extraction-compared), episode subtitles/ byte-identical to the
backup package; cards untouched (Mac card files predate build).
Defective 2D masters backed up to
files/hidden_files/optics-2d-backup-2026-12-28/aspheric-lens/fix1-pre/
(landscape 1aeb98f46592c7532a9f8eea72e7664c, portrait
d3107fa6d738183feff5b5d5f4b03193). Fresh proof set:
files/hidden_files/optics-2d-proof-fix1-2026-12-29/aspheric-lens/
(41 frames, incl. f-36.9 — clean). Staging landscape replaced,
md5-verified.
