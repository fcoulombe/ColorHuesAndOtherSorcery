# What is a Lens Coating? — build manifest

## TRIM — Dec 26, 2026 (owner-approved recommended mix; Ep50)
Narration words per beat now [156, 161, 176, 153] (total 646). Beats [1, 2, 3, 4] re-recorded whole (Rueful Umbrella); timings re-derived; TAIL_PAD re-measured {1: 0.24, 2: 0.13, 3: 0.33}; subtitles regenerated in all 8 tracks; plain duration 273.05 s, estimated final ≈4:50. TRIM — Dec 26, 2026 (owner-approved Optics mix): 803 -> 646 words; all four beats re-recorded whole (Rueful Umbrella), timings re-derived. Inside the re-records: beat 4's 'Episode 84's negotiations' corrected to Episode 49 (Lens Aberration, 169 order), and beat 4's spoken planning-language artifact 'the principle is the one from beat two' replaced with a direct statement (same class as Concave's fix). B3's 'visible receipt line kept whole per the proposal's survive list. Old out/ finals are STALE. Pre-trim out/ finals are STALE.


Goal: this episode must be re-creatable from scratch from this
folder. Finals are produced by the owner's Mac build_all (chain:
build_umbrella.py → make_subtitles.py → join_umbrella.py);
make_clips.py, make_timings.py and the card tools were run here
on the VM during prep (Dec 21, 2026).

Produced Dec 21, 2026 under the owner's production go for the
Optics and Lenses section, on the approved draft
(files/doc-review/ep49-lens-coating-script-draft-2026-12-21.md),
used verbatim. Final flat position (sections.json, Dec 21, 2026):
**Episode 85**, in the Optics and Lenses section (80–87) of
the 108-episode order. Card hue: hue(49) =
((49−1)×137.508) mod 360 = 120.4°.

STATUS (Dec 21, 2026): PREP COMPLETE except landscape beat clips
— see CLIPS note. Everything build_all.py consumes is in place:
script.md, narration takes, timings.json, TAIL_PAD patched,
cards, subtitles, chapters.md. Finals PENDING the Mac build.

## SOURCE note
Narration is the owner-approved script draft of Dec 21, 2026,
used VERBATIM (4 beats: 1 Four Percent, Multiplied · 2 A Film a Quarter-Wave Thick · 3 Layers Upon Layers · 4 What the Saved Light Buys; 9/7/9/8 sentences).
Facts are anchored in source.md. Spelling follows the owner's
Dec 20, 2026 rule: American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 77.24 / 71.40 / 81.80 / 70.32 s; fitted
at ATEMPO 0.92. TAIL_PAD {1: 0.50, 2: 0.46, 3: 0.46} brings the first three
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
people, no readable text): plate-bloom.mp4 (a coated front element showing purple/green/amber bloom). NOTE: the generated plate carried a small maker-badge glyph on the barrel; it was removed with ffmpeg delogo before use — no logo or readable text remains.. Drawn: the surface-by-surface loss ladder (0.96^N: 67% at ten surfaces, 45% at twenty — computed live in the clip code), the quarter-wave film with its two reflections cancelling, the layer stack trading the notch for a band, the flare/ghost contrast comparison. References to Interference (Ep39) and Reflection (Ep36) are BACKWARD references, as drafted. The single-layer residue is printed only as "about 1%"; no multicoating layer count is printed; the film is "about 100 nm".
Four frames per episode were spot-checked during prep; five
text-overlap defects found in the first pass (concave beat 2,
aberration beat 1, zoom beat 3, coating beat 2) were fixed in
make_clips.py and re-verified from re-rendered frames.

## CLIPS note
clips/beat1–4.mp4 render on the VM with make_clips.py (30 fps,
full segment length; expected segment durations ≈ the fitted
takes plus TAIL_PAD; episode total 5:38 including the
10 s intro card — see chapters.md). Rendering ran under extreme
fleet contention on Dec 21, 2026 and was still in progress when
this manifest was written; per-beat render workers retry
automatically and skip finished beats. If any beat clip is
missing when the parent syncs, run `python3 make_clips.py` in
this folder on the Mac first (all inputs it needs — timings,
plates, panels — are in place), then build_all.

## COVER VERIFICATION (owner requirement — from the rendered
cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 49" (pre-atlas card; regenerated as Episode 85 in the final card run) and "What is a Lens Coating?"
  seen exactly, Title Case; card-tool hue 120.4° =
  golden-angle hue(49). 
- Portrait intro card: "What is a Lens Coating?" only — no episode number,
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
- Beat 4: "Episode 48's" (Lens Aberration) corrected to "Episode 84's" under the color-first order (one of the 24 mechanical fixes approved by François, Dec 21, 2026, 21:00 EST; files/doc-review/color-first-xref-audit-2026-12-21.md).
- Method: whole-beat re-record (Rueful Umbrella via umbrella_record.py; sub-sentence fragment — a standalone phrase take would carry fragment prosody). Take: 70.32s raw → 69.04s raw.
- timings: beat 4 re-derived with make_timings.py's align_beat() (word timestamps; speech_end 74.565) and merged into timings.json; beats 1–3 entries unchanged. Model: faster-whisper BASE — the small model was repeatedly OOM-killed under fleet memory pressure (documented fallback).
- Subtitles regenerated — all 8 tracks carry the Episode 84 reference (fr "épisode 84", es "episodio 84", it "episodio 84", pt "episódio 84", zh "第 84 集", pa "ਐਪੀਸੋਡ 84"). script.md, panels.py and make_subtitles.py tables updated; script.<lang>.md ×7 regenerated. chapters.md unchanged (beat 4 is last; no boundary moves).
- No beat clips exist for this episode (plate only) — nothing to re-render. Finals NOT rebuilt — they ride the next Mac build run.


---
ATLAS RENUMBER (Dec 22, 2026): this episode's final number is Episode 85 (Optics and Lenses, Episodes 80–87, in the 125-episode final order). Card verifications in this file cite the pre-atlas card; cards were regenerated at the final numbers by the Dec 21, 2026 final card run on the Mac, and the VM card copies were not pushed.
