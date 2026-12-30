# What is Aliasing? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Anti-Aliasing section ("Go", Dec 21, 2026), on the approved draft
(files/doc-review/ep99-aliasing-script-draft-2026-12-20.md), used
verbatim. Final flat position (definitive map, Dec 21, 2026):
**Episode 99**, opening the Anti-Aliasing section (99–103) of the
108-episode order. Card hue: hue(99) = ((99−1)×137.508) mod 360
= 155.8°.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026,
used VERBATIM (798 words, 4 beats: 1 Stairs and Stripes · 2 The
Wheel That Turns Backward · 3 The Impostor · 4 The Two-Sample
Law; 13/12/12/12 sentences). The draft contains NO stale
episode-number references — the episode was checked line by
line against the definitive map. Anti-aliasing is NOT filtering
(owner's ruling): the episode states the two defenses (sample
faster / remove the detail first) and explicitly leaves the
filtering fight to the filtering episodes. Spelling follows the
owner's Dec 20, 2026 rule: American "color" in all show text.
Facts are anchored in source.md.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 71.00 / 76.12 / 74.24 /
84.36 s; fitted at ATEMPO 0.92 → 77.17 / 82.74 / 80.70 / 91.70 s.
Loudness: the series chain in build_umbrella.py (compressor +
measured loudnorm + delivered-domain trim), −16 LUFS / TP −1.5
target. TAIL_PAD is set from the ASR speech ends in
timings.json so each join carries ≈0.73 s of air, bridged by
the room-tone bed.

## TIMINGS note (deviation, flagged)
timings.json was produced with faster-whisper **base**, not the
series-standard small: on Dec 21, 2026 the shared VM was
saturated by the parallel section-production fleet and every
small-model attempt was OOM-killed (rc=137). The timings.json
"source" field says so in the file itself. Sentence counts match
the script exactly (13/12/12/12) and word onsets were
spot-verified against the narration. Re-running make_timings.py
(small) when load allows will refresh the anchors in place; no
other input depends on the model choice.

## VISUALS note
The subject is genuinely diagrammatic, so the beats are drawn in
the series' dark register, every picture computed the way the
narration says it is: the edge really is point-sampled at pixel
centers, the moiré is a brick grid sampled on the same lattice,
the wheel really is strobed at 24 samples a second, the impostor
curve really does pass through the same sample dots as the true
wiggle, and the folding spectrum folds at the Nyquist line.
Designation chips (Jaggies, Nyquist) land on their spoken words
via timings.json word onsets.

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 99" and "What is Aliasing?"
  seen exactly, Title Case. Saturated-pixel circular mean hue
  186.1° → predicted sting hue (27.4 + 155.8) mod 360 = 183.2°
  — within 2.9°, hue OK.
- Portrait intro card: "What is Aliasing?" only — no episode
  number, by design on portrait cards; same sting artwork/hue.

## PREP STATE (Dec 21, 2026, prep-only mode — no finals built)
Per the owner's Dec 21, 2026 pipeline change, this episode is
prepped to the exact state build_all.py consumes and STOPPED
before the final build/join; finals are produced by the single
Mac build_all (Mac finals are the canonical masters). Nothing
from this episode is in files/out/.
In place: script.md, source.md, panels.py, make_clips.py,
build_umbrella.py, join_umbrella.py, make_subtitles.py,
make_timings.py, build.py, audio-umbrella/beat1–4.mp3,
timings.json, clips/beat1–4.mp4, panels/beat1–4.ass,
subtitles/ (8 SRTs + English Studio SRT), script.<lang>.md ×7,
intro-card.mp4, intro-card-portrait.mp4,
outro-card-landscape.mp4, outro-card-portrait.mp4,
chapters.md, this manifest.
Sync note: folder-root *.py, audio-umbrella/*.mp3 and
clips/*.mp4 sync to the Mac automatically; cards, timings.json,
script.md, subtitles/, chapters.md and this manifest do NOT —
they are listed in the production report for the bulk push.

## DEVIATIONS FROM THE DRAFT
None in the text. One production deviation: the timings model
(base instead of small), documented above and in timings.json.

## TRIM/BUILD UPDATE — Dec 30, 2026
Trimmed under the owner's Dec 29, 2026 pattern ruling ("Trim per the
sketches, then build and stage"). Narration 798 → 666 words; all
four beats re-recorded (Rueful Umbrella); timings re-run on the Mac
(faster-whisper small); anchors remapped in make_clips.py. Beat 2's
helicopter-blades line (fact-check IMPRECISE) fixed: the frozen-
propeller sentence now stands alone. Cards regenerated title-only,
hue scheme v2 (Anti-Aliasing position 1, nominal 312.8°). Built on
the Mac. Final: 296.833 s, 8 subtitle tracks, both orientations.
Package: files/publishing/staging/anti-aliasing-section/ep109-aliasing/
(Episode 109 in the 172-episode order.)
