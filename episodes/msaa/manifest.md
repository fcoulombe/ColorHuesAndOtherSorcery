# What is MSAA? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Prepared Dec 21, 2026 under the owner's production order for the
Anti-Aliasing section ("Go", Dec 21, 2026), on the approved draft
(files/doc-review/ep101-msaa-script-draft-2026-12-20.md), used
verbatim. Final flat position (definitive map, Dec 21, 2026):
**Episode 101**, in the Anti-Aliasing section (99–103) of the
108-episode order. Card hue: hue(101) = ((101−1)×137.508) mod 360
= 70.8°.

## STALE PLACEMENT — RESOLVED, THEN RETARGETED TO EPISODE 102

Beat 4, sentence 4 said: "And texture shimmer — the minified
brick wall from **Episode eighty-eight** — is not M S A A's
department at all." The owner ruled on Dec 21, 2026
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
PA ਇੱਕ ਸੌ ਦੂਜੇ ਐਪੀਸੋਡ), and beat 4 was re-recorded with the
new line (ASR-verified: "episode 102"). This episode's own
flat position is now **Episode 104** (Anti-Aliasing section
102–106); EP_LABEL and the intro/outro cards still carry the
pre-atlas "Episode 101" pending the fleet renumber pass.
See files/doc-review/atlas-shift-xref-audit-2026-12-21.md.
(The draft header's planning reference to filtering episodes
"(85–89)" is not narration and does not appear in script.md.)

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026,
used VERBATIM (792 words, 4 beats: 1 Coverage Is Not Color ·
2 Coverage, Depth, Resolve · 3 Edges for Almost Free · 4 The
Blind Spots; 14/12/7/9 sentences). The episode opens by ruling
that multisampling is NOT a kind of filtering (owner's standing
ruling — anti-aliasing is not filtering) and keeps texture
filtering explicitly out of MSAA's department. Spelling follows
the owner's Dec 20, 2026 rule: American "color" in all show
text. Facts are anchored in source.md.

## PREP STATE (Dec 22, 2026) — PREP COMPLETE (render-ready)

- script.md, source.md — with the owner-ruled retarget applied
  (see above).
- panels.py, build_umbrella.py, join_umbrella.py, build.py,
  make_timings.py — scaffolded from the series template
  (contrast), EP_LABEL "Episode 101", EP_TITLE "What is MSAA?"
  (EP_LABEL/cards predate the atlas shift — see retarget note).
- make_clips.py — full beat visuals in the series' dark
  register (point-tested triangle grid, multi-point coverage
  interrogation, the 4-sample buffer and resolve with the
  five-of-eight arithmetic, cost ledger, shader-aliasing crawl,
  alpha-cutout leaf, shimmer wall, deferred/FXAA handoff chips).
  One guard fix during prep: the beat-4 brick wall could build
  an inverted PIL rectangle (x1 < x0) for bricks starting past
  the wall's right edge — those bricks are now skipped (they
  are fully outside the wall box; no visual change).
- Narration: 4/4 Rueful Umbrella takes recorded (raw
  74.88/99.24/71.60/70.36 s; fitted at atempo 0.92 →
  81.39/107.87/77.83/76.48 s). Beat 4 was re-recorded
  Dec 21, 2026 for the Episode 102 retarget.
- timings.json: produced with faster-whisper **base** (the
  canonical "small" model was repeatedly OOM-killed under fleet
  load; documented in timings.json's source field). Sentence
  counts validated 14/12/7/9; ASR speech ends
  80.761/107.565/77.348/75.870 s.
- TAIL_PAD {1: 0.10, 2: 0.43, 3: 0.25, 4: 0} set identically in
  panels.py, make_clips.py, build_umbrella.py (rule: 0.73 −
  (fitted − speech_end)). Segment durations
  81.49/108.30/78.08/76.48 s.
- clips/beat1–4.mp4 rendered and decode-verified end-to-end:
  81.57/108.37/78.17/76.57 s.
- panels/beat1–4.ass generated (write_ass with fitted speech
  durations).
- Subtitles: 8 tracks + EN studio SRT (cues: en 102, fr 88,
  es 86, it 87, pt-br 85, pt-pt 85, zh 64, pa 78);
  script.<lang>.md ×7 written.
- chapters.md written (beat titles at cumulative segment
  starts + 10 s intro).
- Intro/outro cards, both orientations (see COVER VERIFICATION).
- Non-syncing files pushed to the Mac byte-verified.
Plain fitted narration total 343.6 s; with segment pads
344.3 s; with intro/outro cards ≈ 354.5 s.

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 101" and "What is MSAA?" seen
  exactly, Title Case. Saturated-pixel circular mean hue 97.8°
  → predicted sting hue (27.4 + 70.8) mod 360 = 98.2° — within
  0.4°, hue OK.
- Portrait intro card: title only, no episode number, by design
  (verified on the section's portrait cards).

## DEVIATIONS FROM THE DRAFT
One, owner-ruled: the stale "Episode eighty-eight" reference
was corrected — first to "Episode ninety-nine" under the
Dec 21, 2026 ruling, then retargeted to "Episode One
Hundred Two" the same evening when the atlas shift moved
Aliasing to Episode 102 (see RESOLVED/RETARGETED above) —
in script.md, source.md, and all translation tables, with
beat 4 re-recorded for the final wording. Plus one code-only
guard fix in make_clips.py's beat-4 brick wall (inverted
rectangle for off-box bricks; no visual or text change).

## TRIM/BUILD UPDATE — Dec 30, 2026
Trimmed under the owner's Dec 29, 2026 pattern ruling. Narration
794 → 641 words (two passes: 652, then an 11-word micro-trim after
the first record projected 298.8 s); all four beats re-recorded
(Rueful Umbrella); timings re-run on the Mac (faster-whisper
small); anchors remapped. Citation fix landed: beat 4's "Episode
One Hundred Two" is now "Episode One Hundred Nine" in EN and all
translation lists. LEFT UNTOUCHED per the owner's standing call:
beat 2's exit line ("Remember that; it is the world the next
method is built for.") and beat 4's closing FXAA promise — both
tied to the unproduced Ep112. Beat 2's shared-edge passage was
dropped outright (deeper than the prep sketch) to meet the gate.
Collision fixes: beat-2 five-of-eight caption shrink-to-fit and
interior chip enlarged; beat-3 mast annotation wrapped to two
lines; beat-4 shimmer caption wrapped, alpha caption shrink-to-
fit, both chips enlarged, band line end-gated at A[8], brick wall
clipped at the panel edge; post-build, the two chips were shifted
down 8 px to clear the wrapped caption and the episode rebuilt.
Cards regenerated title-only, hue scheme v2 (position 3, nominal
227.8°). Built on the Mac. Final: 292.900 s, 8 subtitle tracks,
both orientations. Package:
files/publishing/staging/anti-aliasing-section/ep111-msaa/
(Episode 111 in the 172-episode order.)
