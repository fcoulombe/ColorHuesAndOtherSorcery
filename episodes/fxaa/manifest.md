# What is FXAA? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Anti-Aliasing section ("Go", Dec 21, 2026), on the approved draft
(files/doc-review/ep102-fxaa-script-draft-2026-12-20.md), used
verbatim. Final flat position (definitive map, Dec 21, 2026):
**Episode 102**, in the Anti-Aliasing section (99–103) of the
108-episode order. Card hue: hue(102) = ((102−1)×137.508) mod 360
= 208.3°.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026,
used VERBATIM (789 words, 4 beats: 1 Fix It in Post · 2 Reading
the Picture · 3 It Catches What MSAA Cannot · 4 The Fine Print;
9/12/11/11 sentences). The draft contains NO stale
episode-number references — checked line by line against the
definitive map. Anti-aliasing is NOT filtering (owner's
ruling): FXAA is presented as a screen-space reconstruction
pass over the finished frame, not as a filter. Spelling follows
the owner's Dec 20, 2026 rule: American "color" in all show
text. Facts are anchored in source.md.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 63.72 / 96.20 / 73.96 /
63.20 s; fitted at ATEMPO 0.92 → 69.26 / 104.57 / 80.39 / 68.70 s.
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
the script exactly (9/12/11/11) and word onsets were
spot-verified against the narration. Re-running make_timings.py
(small) when load allows will refresh the anchors in place; no
other input depends on the model choice.

## VISUALS note
FXAA operates on a finished picture, so the beats work on a
procedural finished frame (hard point-sampled vs box-averaged
renders of the same scene) in the series' dark register: the
luminance conversion, local-contrast edge hunt, direction call,
span walk and sub-pixel blend are shown as the pass performs
them, and the price beats (texture softening, HUD ordering,
per-frame inconsistency) are shown on the same frame.
Designation chips (FXAA, NVIDIA) land on their spoken words via
timings.json word onsets.

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 102" and "What is FXAA?" seen
  exactly, Title Case. Saturated-pixel circular mean hue
  234.6° → predicted sting hue (27.4 + 208.3) mod 360 = 235.7°
  — within 1.1°, hue OK.
- Portrait intro card: "What is FXAA?" only — no episode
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
Trimmed under the owner's Dec 29, 2026 pattern ruling. Narration
789 → 685 words; all four beats re-recorded (Rueful Umbrella);
timings re-run on the Mac (faster-whisper small); anchors remapped
for the dropped sentences in beats 2–4, and beat 4's retired
sampling caption removed with its sentence. M1 fix: beat 1's
headline is hdr_gate-d (the episode draws on RGBA, so the alpha
gate works) — verified absent under the header pill at 1.5 s and
present at 3.4 s. Beat 1's Timothy chip anchor moved to
word_start(1, 2, 14) for the edited sentence. Cards regenerated
title-only, hue scheme v2 (position 5, nominal 142.8°). Built on
the Mac. Final: 293.033 s, 8 subtitle tracks, both orientations.
Package: files/publishing/staging/anti-aliasing-section/ep113-fxaa/
(Episode 113 in the 172-episode order.)
