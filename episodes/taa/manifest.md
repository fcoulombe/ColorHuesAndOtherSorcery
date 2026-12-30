# What is TAA? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Prepared Dec 21, 2026 under the owner's production order for the
Anti-Aliasing section ("Go", Dec 21, 2026), on the approved draft
(files/doc-review/ep103-taa-script-draft-2026-12-20.md), used
verbatim. Final flat position (definitive map, Dec 21, 2026):
**Episode 103**, in the Anti-Aliasing section (99–103) of the
108-episode order. Card hue: hue(103) = ((103−1)×137.508) mod 360
= 345.8°.

## STALE PLACEMENT — RESOLVED, THEN RETARGETED TO EPISODE 102

Beat 1, sentence 2 said: "The older one is a whole class of
techniques against temporal aliasing itself — the wagon-wheel
effect from **Episode eighty-eight**, wheels turning backward,
motion strobing from frame to frame." The owner ruled on
Dec 21, 2026 (17:38 EST): fix all three held Anti-Aliasing
episodes to point at the aliasing episode and finish them.
The line was first corrected to "Episode ninety-nine" and
recorded. Then, the same evening (22:03 EST), the atlas
structure shift landed — Cameras gained a capture trio at
its front and everything downstream moved +3 — so "What is
Aliasing?" became **Episode 102**. The line was retargeted
to **"Episode One Hundred Two"** in script.md, source.md and
every translation table in make_subtitles.py (FR cent deux,
ES ciento dos, IT centodue, PT cento e dois, ZH 第一百零二集,
PA ਇੱਕ ਸੌ ਦੂਜੇ ਐਪੀਸੋਡ), and beat 1 was re-recorded with the
new line (ASR-verified: "episode 102"). This episode's own
flat position is now **Episode 106** (Anti-Aliasing section
102–106); EP_LABEL and the intro/outro cards still carry the
pre-atlas "Episode 103" pending the fleet renumber pass.
See files/doc-review/atlas-shift-xref-audit-2026-12-21.md.
(The draft's consistency note citing "(Episodes 85–89)" is
planning text, not narration.)

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026,
used VERBATIM (786 words, 4 beats: 1 Two Techniques, One Name ·
2 Jitter and the History Buffer · 3 Reprojection and Rejection ·
4 Softness, Ghosts, and the Default; 11/9/11/13 sentences).
Anti-aliasing is NOT filtering (owner's ruling) — TAA is
presented as amortized supersampling, never as a filter.
Spelling follows the owner's Dec 20, 2026 rule: American
"color" in all show text. Facts are anchored in source.md.

## PREP STATE (Dec 22, 2026) — PREP COMPLETE (render-ready)

- script.md, source.md — with the owner-ruled retarget applied
  (see above).
- panels.py, build_umbrella.py, join_umbrella.py, build.py,
  make_timings.py — scaffolded from the series template
  (contrast), EP_LABEL "Episode 103", EP_TITLE "What is TAA?"
  (EP_LABEL/cards predate the atlas shift — see retarget note).
- make_clips.py — full beat visuals in the series' dark
  register (strobed wagon wheel + exposure-blur toolbox for the
  older meaning, accumulation plate for the modern technique,
  Halton jitter pixel, history-buffer stack, reprojection with
  motion vectors and the no-honest-past reveal, cross-examination
  clamp box, softness pair and ghost trail). One broadcast fix
  during prep: _scene()'s background gradient multiplied the
  RGB triple by the gradient in an order numpy cannot
  broadcast; reordered (gradient × triple) — no visual change
  beyond making the plate render at all.
- Narration: 4/4 Rueful Umbrella takes recorded (raw
  75.84/82.28/80.24/79.68 s; fitted at atempo 0.92 →
  82.44/89.44/87.22/86.61 s). Beat 1 was re-recorded
  Dec 21, 2026 for the Episode 102 retarget.
- timings.json: produced with faster-whisper **base** (the
  canonical "small" model was repeatedly OOM-killed under fleet
  load; documented in timings.json's source field). Sentence
  counts validated 11/9/11/13; ASR speech ends
  81.913/89.217/86.848/86.348 s.
- TAIL_PAD {1: 0.21, 2: 0.51, 3: 0.36, 4: 0} set identically in
  panels.py, make_clips.py, build_umbrella.py (rule: 0.73 −
  (fitted − speech_end)). Segment durations
  82.65/89.95/87.58/86.61 s.
- clips/beat1–4.mp4 rendered and decode-verified end-to-end:
  82.73/90.03/87.67/86.70 s. (Beat 1's encode repeatedly died
  under fleet contention and was finally encoded in five
  frame-range parts, x264 veryfast / 1 thread, joined with
  the concat demuxer — decode-verified end-to-end.)
- panels/beat1–4.ass generated (write_ass with fitted speech
  durations).
- Subtitles: 8 tracks + EN studio SRT (cues: en 102, fr 88,
  es 88, it 88, pt-br 87, pt-pt 87, zh 67, pa 79);
  script.<lang>.md ×7 written.
- chapters.md written (beat titles at cumulative segment
  starts + 10 s intro).
- Intro/outro cards, both orientations (see COVER VERIFICATION).
- Non-syncing files pushed to the Mac byte-verified.
Plain fitted narration total 345.7 s; with segment pads
346.8 s; with intro/outro cards ≈ 357.0 s.

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 103" and "What is TAA?" seen
  exactly, Title Case. Saturated-pixel circular mean hue 15.5°
  → predicted sting hue (27.4 + 345.8) mod 360 = 13.2° — within
  2.3°, hue OK.
- Portrait intro card: title only, no episode number, by design
  (verified on the section's portrait cards).

## DEVIATIONS FROM THE DRAFT
One, owner-ruled: the stale "Episode eighty-eight" reference
was corrected — first to "Episode ninety-nine" under the
Dec 21, 2026 ruling, then retargeted to "Episode One
Hundred Two" the same evening when the atlas shift moved
Aliasing to Episode 102 (see RESOLVED/RETARGETED above) —
in script.md, source.md, and all translation tables, with
beat 1 re-recorded for the final wording. Plus one code-only
broadcast fix in make_clips.py's _scene() gradient (no text
change; the plate could not render as written).

## TRIM/BUILD UPDATE — Dec 30, 2026
Trimmed under the owner's Dec 29, 2026 pattern ruling. Narration
788 → 631 words (three passes: 667 → 642 → 631; the first record
projected 305.5 s and the second 301.9 s, both over the gate);
all four beats re-recorded (Rueful Umbrella); timings re-run on
the Mac (faster-whisper small); anchors remapped. Citation fix
landed: beat 1's "Episode One Hundred Two" is now "Episode One
Hundred Nine" in EN and all translation lists. Beat 3's two
cross-examination sentences merged into one; the drawn second
line now fires at word_start(3, 8, 28) ("failure"). Collision
fixes: Halo: Reach chip widened, beat-2 caption shrink-to-fit;
post-build, beat 3's cross-examination text block was moved below
the revealed-wall annotation and shrink-to-fit (it had run off
the right edge) and the episode rebuilt. Known cosmetic nit left
as designed: the Ghosting chip's sub-line is wider than its chip
box (legible, inside the frame; pre-existing). Cards regenerated
title-only, hue scheme v2 (position 6, nominal 280.3°). Built on
the Mac. Final: 292.000 s, 8 subtitle tracks, both orientations.
Package: files/publishing/staging/anti-aliasing-section/ep114-taa/
(Episode 114 in the 172-episode order.)
