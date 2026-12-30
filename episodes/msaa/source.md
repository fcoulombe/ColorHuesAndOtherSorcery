# Source anchors — What is MSAA? (Ep101)

Carried from the approved draft's fact record
(files/doc-review/ep101-msaa-script-draft-2026-12-20.md).

Base: Wikipedia "Multisample anti-aliasing", with its
governing primary, the OpenGL GL_ARB_multisample
specification, for the definition the episode rests on: the
renderer evaluates the fragment program once per pixel and
only truly supersamples the depth and stencil values. The
"Temporal anti-aliasing" article anchors beat 4's deferred-
shading point. Checked Dec 20, 2026.

- Beats 1–2 are the ARB definition unfolded: per-sample
  coverage and depth, one shading per pixel, the shading
  result applied to all covered sample locations, then
  combined (resolved) into the displayed pixel — including
  the interior case (one triangle covering every sample = one
  shading) and the extreme case (every sample under a
  different triangle = full supersampling's cost and result).
- Most modern GPUs support 2×, 4× and 8× MSAA; additional
  bandwidth is reasonably low if Z and color compression are
  available — beat 2's "two, four, eight in the usual modes"
  and beat 3's cost framing.
- Alpha testing (§ Disadvantages): the alpha test discards
  fragments per pixel, so all multisamples of a pixel are
  discarded together and alpha-tested transparent edges
  receive no multisampling benefit — beat 4's fence and
  branch. § Aliasing: interior fragments are calculated once
  per pixel, so aliasing remains where fragment shader output
  contains high-frequency components — beat 4's sparkle.
- The spec's own escape hatch (recorded, not taught): by the
  OpenGL 1.5 specification the definition of multisampling
  was widened to also include fully supersampling
  implementations. The narration teaches the ARB definition,
  the behaviour the term means in practice.
- "Essentially free to switch on" (beat 3) is scoped by the
  narration itself to the forward-rendering era and to edge
  quality; the article's Performance section warns MSAA can
  be several times more expensive than post-process methods
  in fragment-heavy scenes. Beats 3 and 4 stay in the same
  episode, as drafted.
- Beat 2's two corollaries (the shared-edge seam blending
  like a silhouette; the post-resolve flatness of the image)
  follow directly from the Description's per-sample account
  and are stated as consequences of the mechanism.
- Withheld per the draft: alpha-to-coverage; vendor variants
  (coverage-sampling and enhanced-quality modes); the sample
  pattern catalogue (taught once, in Ep100).

## FLAG — STALE PLACEMENT IN NARRATION (RESOLVED Dec 21, 2026)
Beat 4 said: "And texture shimmer — the minified brick wall
from Episode eighty-eight — is not M S A A's department at
all." The brick wall is Episode 99's ("What is Aliasing?")
in the final 108-episode map — "eighty-eight" was a
leftover from an intermediate renumbering (in the final map
Episode 88 sits in the Paint section). The owner ruled on
Dec 21, 2026 (17:38 EST): eighty-eight → ninety-nine. The
fix is applied in script.md, panels.py and all six
translation tables in make_subtitles.py, and the episode
was recorded with the corrected line. All other beats are
unaffected. See the episode manifest.
RETARGET (Dec 21, 2026, 22:03 EST): after the fix above, the
atlas structure shift landed — Cameras gained a capture trio
at its front and everything downstream moved +3, so "What is
Aliasing?" is now Episode 102, not 99. The line was retargeted
to "Episode One Hundred Two" in script.md, panels.py and all
six translation tables, and the beat was re-recorded with the
new line. See files/doc-review/atlas-shift-xref-audit-2026-12-21.md.

