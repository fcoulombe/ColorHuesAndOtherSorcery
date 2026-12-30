# Source anchors — What is Supersampling? (Ep100)

Carried from the approved draft's fact record
(files/doc-review/ep100-supersampling-script-draft-2026-12-20.md).

Base: Wikipedia "Supersampling" (samples at several
instances inside the pixel, averaged; the render-high-and-
downsample form; the pattern catalogue; the cost account;
adaptive supersampling), with the "Multisample anti-aliasing"
article's framing of full-scene anti-aliasing and the
"Temporal anti-aliasing" article's gold-standard verdict.
Checked Dec 20, 2026.

- Patterns (beat 2), in the article's order of ideas: grid
  (split the pixel into sub-pixels, sample each center);
  random / stochastic; Poisson disk (random placement with a
  minimum-distance check); jittered (grid cells, sample at a
  random point within each sub-pixel); rotated grid (2×2
  layout rotated so samples avoid the horizontal and vertical
  axes). The rotated grid's optimal geometry (arctan(1/2) ≈
  26.6°, stretched by √5/2) is recorded in the draft only and
  is NOT spoken.
- FSAA as a name: the articles use "full-scene anti-aliasing"
  for the render-high-and-downsample form; the narration
  claims only that supersampling "goes by" the older name. No
  vendor history is taught.
- "The eye forgives noise sooner than pattern" (beat 2) is a
  perceptual rule of thumb behind the stochastic sampling
  literature (Cook 1986), stated as the wager the patterns
  make, not as a measured constant.
- Beat 4's arithmetic is the draft's own: 3840×2160 =
  8,294,400 pixels ("over eight million"), ×4 samples =
  33,177,600 ("some thirty-three million") — arithmetic, not
  a sourced claim, spoken rounded.
- Beat 3's claim that supersampling calms crawling is a
  reasoned consequence of per-frame averaging, stated as an
  effect of the method, not a measured figure.
- Withheld per the draft: the N-Rooks, quincunx, flipquad/
  fliptri and quasi-Monte Carlo patterns; the article's note
  that a CPU-bound program can supersample nearly free.

## FLAG — STALE PLACEMENT IN NARRATION (RESOLVED Dec 21, 2026)
Beat 3 said: "It even calms the crawling from Episode
eighty-eight." The crawling was taught in "What is
Aliasing?", which is Episode 99 in the final 108-episode
map — "eighty-eight" was a leftover from an intermediate
renumbering (in the final map Episode 88 sits in the Paint
section). The owner ruled on Dec 21, 2026 (17:38 EST):
eighty-eight → ninety-nine. The fix is applied in
script.md, panels.py and all six translation tables in
make_subtitles.py, and the episode was recorded with the
corrected line. All other beats are unaffected. See the
episode manifest.
RETARGET (Dec 21, 2026, 22:03 EST): after the fix above, the
atlas structure shift landed — Cameras gained a capture trio
at its front and everything downstream moved +3, so "What is
Aliasing?" is now Episode 102, not 99. The line was retargeted
to "Episode One Hundred Two" in script.md, panels.py and all
six translation tables, and the beat was re-recorded with the
new line. See files/doc-review/atlas-shift-xref-audit-2026-12-21.md.

