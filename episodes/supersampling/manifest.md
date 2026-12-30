# What is Supersampling? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Prepared Dec 21, 2026 under the owner's production order for the
Anti-Aliasing section ("Go", Dec 21, 2026), on the approved draft
(files/doc-review/ep100-supersampling-script-draft-2026-12-20.md),
used verbatim. Final flat position (definitive map, Dec 21, 2026):
**Episode 100**, in the Anti-Aliasing section (99–103) of the
108-episode order. Card hue: hue(100) = ((100−1)×137.508) mod 360
= 293.3°.

## STALE PLACEMENT — RESOLVED, THEN RETARGETED TO EPISODE 102

Beat 3, sentence 7 said: "It even calms the crawling from
**Episode eighty-eight**." The owner ruled on Dec 21, 2026
(17:38 EST): fix all three held Anti-Aliasing episodes to
point at the aliasing episode and finish them. The line was
first corrected to "Episode ninety-nine" and recorded.
Then, the same evening (22:03 EST), the atlas structure
shift landed — Cameras gained a capture trio at its front
and everything downstream moved +3 — so "What is Aliasing?"
became **Episode 102**. The line was retargeted to
**"Episode One Hundred Two"** in script.md, source.md and
every translation table in make_subtitles.py (FR cent deux,
ES ciento dos, IT centodue, PT cento e dois, ZH 第一百零二集,
PA ਇੱਕ ਸੌ ਦੂਜੇ ਐਪੀਸੋਡ), and beat 3 was re-recorded with the
new line (ASR-verified: "episode 102"). This episode's own
flat position is now **Episode 103** (Anti-Aliasing section
102–106); EP_LABEL and the intro/outro cards still carry the
pre-atlas "Episode 100" pending the fleet renumber pass.
See files/doc-review/atlas-shift-xref-audit-2026-12-21.md.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026,
used VERBATIM (799 words, 4 beats: 1 The Blunt Cure · 2 Where
the Samples Sit · 3 The Reference · 4 The Bill; 12/8/8/13
sentences). Anti-aliasing is NOT filtering (owner's ruling) —
the episode's substance stays distinct from the Filtering
section as drafted: supersampling is presented as sampling,
never as a filter. Spelling follows the owner's Dec 20, 2026
rule: American "color" in all show text. Facts are anchored in
source.md.

## PREP STATE — COMPLETE (Dec 21–22, 2026, prep-only mode)
Render-ready for the Mac mega-build; finals NOT built here.
- Narration: 4/4 Rueful Umbrella takes recorded (raw
  86.00/75.20/76.24/79.80 s; fitted at atempo 0.92 →
  93.48/81.74/82.87/86.74 s). Beat 3 was re-recorded
  Dec 21, 2026 for the Episode 102 retarget (see above).
- timings.json: produced with faster-whisper **base** (the
  canonical "small" model was repeatedly OOM-killed under fleet
  load; documented in timings.json's source field). Sentence
  counts validated 12/8/8/13; ASR speech ends
  93.065/81.152/82.609/86.217 s.
- TAIL_PAD {1: 0.32, 2: 0.14, 3: 0.47, 4: 0} set identically in
  panels.py, make_clips.py, build_umbrella.py (rule: 0.73 −
  (fitted − speech_end)). Segment durations
  93.80/81.88/83.34/86.74 s.
- clips/beat1–4.mp4 rendered and decode-verified end-to-end:
  93.87/81.97/83.43/86.83 s. Beat 3 was re-rendered from
  scratch after the retarget re-record; its encode repeatedly
  OOM-died under fleet contention and was finally encoded in
  five frame-range parts (x264 veryfast, 1 thread) and joined
  with the concat demuxer — decode-verified end-to-end.
- panels/beat1–4.ass generated (write_ass with fitted speech
  durations).
- Subtitles: 8 tracks + EN studio SRT (cues: en 106, fr 92,
  es 87, it 83, pt-br 82, pt-pt 82, zh 65, pa 75);
  script.<lang>.md ×7 written.
- chapters.md written (beat titles at cumulative segment
  starts + 10 s intro).
- Non-syncing files pushed to the Mac byte-verified.
Plain fitted narration total 344.8 s; with segment pads
345.8 s; with intro/outro cards ≈ 356.0 s.

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 100" and "What is
  Supersampling?" seen exactly, Title Case. Saturated-pixel
  circular mean hue 319.1° → predicted sting hue
  (27.4 + 293.3) mod 360 = 320.7° — within 1.6°, hue OK.
- Portrait intro card: title only, no episode number, by design
  (verified on the section's portrait cards).

## DEVIATIONS FROM THE DRAFT
One, owner-ruled: the stale "Episode eighty-eight" reference
was corrected — first to "Episode ninety-nine" under the
Dec 21, 2026 ruling, then retargeted to "Episode One
Hundred Two" the same evening when the atlas shift moved
Aliasing to Episode 102 (see RESOLVED/RETARGETED above) —
in script.md, source.md, and all translation tables, with
beat 3 re-recorded for the final wording. No other text
changes.

## TRIM/BUILD UPDATE — Dec 30, 2026
Trimmed under the owner's Dec 29, 2026 pattern ruling. Narration
801 → 634 words; all four beats re-recorded (Rueful Umbrella);
timings re-run on the Mac (faster-whisper small); anchors remapped.
Citation fix landed: beat 3's "Episode One Hundred Two" is now
"Episode One Hundred Nine" in EN and all translation lists.
Collision fixes: beat-3 caption recentered, beat-4 adaptive grid
cells shrunk (56→38) and the MSAA chip enlarged. The Mac's corrupt
1.3 MB beat-3 clip stub was replaced by the good VM clip via a
chunked SSH transfer — reassembled file is byte-identical to the
VM copy (md5 457e66457bb7511ce5665f9a67b36d55). Cards regenerated
title-only, hue scheme v2 (position 2, nominal 90.3°). Built on
the Mac. Final: 293.800 s, 8 subtitle tracks, both orientations.
Package: files/publishing/staging/anti-aliasing-section/ep110-supersampling/
(Episode 110 in the 172-episode order.)
