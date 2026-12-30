# Source anchors — What is TAA? (Ep103)

Carried from the approved draft's fact record
(files/doc-review/ep103-taa-script-draft-2026-12-20.md).

Base: Wikipedia "Temporal anti-aliasing" (the two-meanings
disambiguation, jitter and the Halton sequence, reprojection
via velocity vectors in the G-buffer, history validation by
depth and color, the transparency drawback, the comparison
verdicts), resting on Yang, Liu & Salvi, "A Survey of
Temporal Antialiasing Techniques," Computer Graphics Forum
2020, and Brian Karis, "High Quality Temporal
Supersampling" (SIGGRAPH 2014) for the validation craft.
Checked Dec 20, 2026.

- The name refers to two distinct forms: the modern meaning,
  formally temporally-amortized supersampling — a spatial
  anti-aliasing technique reusing data from previous frames —
  and the older meaning, a general class of techniques that
  remove temporal aliasing such as the wagon-wheel effect.
  The article itself calls the modern name "somewhat of a
  misnomer." Beat 1 settles the distinction and teaches only
  the modern technique.
- TAA can achieve results comparable to supersampling at a
  small fraction of the computational cost, but produces soft
  images and can cause ghosting; popularized in video games
  in the 2010s with Halo: Reach and Crysis 2 as early
  examples; now the most common form of spatial anti-aliasing
  in real-time rendering and game engines.
- Jitter (§ Implementation): each pixel is sampled at a
  slightly different position each frame via a 2D offset
  following a pattern such as a Halton sequence; old frames
  are blended into the current frame, approaching the result
  of supersampling over time. Beat 2, step for step.
- Reprojection: velocity vectors are maintained in the
  G-buffer; invalid history from occlusion changes causes
  ghosting unless detected; detection compares the historical
  depth against the current pixel's neighborhood depth
  values, and color can validate history. Beat 3's
  cross-examination is these two checks in plain words;
  "color checked against the colors surrounding the pixel
  today" is the plain-words form of Karis's neighborhood
  validation/clamping.
- TAA does not work well with transparent objects, particles
  or reflections (typically one velocity per pixel); ghosting
  and blurriness are its two specific disadvantages; it
  requires more engine- and game-specific tuning than other
  methods; it works with deferred shading where MSAA does
  not. Beats 3 and 4 divide these between them.
- DISAGREEMENT recorded: the "Aliasing" article calls
  temporal anti-aliasing "a special case of MSAA." This
  episode follows the dedicated article and its survey:
  temporally-amortized SUPERsampling. Ep99's record carries
  the same flag from its side.
- "Most of supersampling's verdict" (beat 4) keeps the
  source's hedge ("results comparable to supersampling... at
  a small fraction of the computational cost" — a comparison
  of outcomes in many situations, not a measured equivalence).
- Beat 2's rough first frame after a cut and beat 3's
  camera-swing velocity are stated as observable consequences
  of the implementation account, not as figures from any
  source.
- Withheld per the draft: screen-door transparency as a
  mitigation; Nvidia's TXAA and Lottes' TSSAA; DLSS (a
  reconstruction and upscaling system past this section's
  ledger — naming it would promise an episode the series
  does not contain).
- Consistency-pass correction already applied in the draft:
  beat 4 reads "It smooths shader aliasing along with
  silhouettes" — texture-edge smoothing belongs to the
  Filtering section's side of the boundary, and the earlier
  phrase "and texture edges" was removed Dec 20, 2026.

## FLAG — STALE PLACEMENT IN NARRATION (RESOLVED Dec 21, 2026)
Beat 1 said: "The older one is a whole class of techniques
against temporal aliasing itself — the wagon-wheel effect
from Episode eighty-eight, wheels turning backward, motion
strobing from frame to frame." The wagon-wheel effect is
Episode 99's ("What is Aliasing?") in the final 108-episode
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

