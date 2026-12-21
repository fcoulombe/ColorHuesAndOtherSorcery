# Episode 100 — What is Supersampling? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Commissioned
Dec 20, 2026 with the rest of the Anti-Aliasing section
(Episodes 99–103).

Placement: Episode 100, second in the Anti-Aliasing section
(99–103), immediately after "What is Aliasing?" (Episode 99) and
before "What is M S A A?" (Episode 101). François added it during
the section split as the opener among the cures: the blunt,
honest method first, so every later method can be introduced as
a way of paying less for the same thing.

Continuity: this episode owns the reference method. It may
promise only what the section contains: beat 4 hands off to
M S A A by name (Episode 101, the hardware learning the adaptive
trick), and nothing past Episode 103 is mentioned. It does not
re-teach Episode 99's phenomenon beyond the one-line premise
that one sample per pixel is too few, and it does not touch
texture filtering — supersampling here is a property of how the
image is rendered, not of how a texture is read.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("S S A A",
"F S A A", "M S A A"). Numbers are written the way the narrator
says them ("four times the pixels"). Narration as drafted: 799 words, ≈5:22 at the series' measured
pace. Beat headers below are planning aids for this draft
only — they never reach the screen.

Factual base (per the owner's standing direction): the Wikipedia
article "Supersampling" (fetched Dec 20, 2026) — the method
(samples at several instances inside the pixel, averaged), the
render-high-and-downsample form, the pattern catalogue (grid,
rotated grid, random, jittered, Poisson disk), the cost account
(memory and bandwidth several times larger), and adaptive
supersampling — with the "Multisample anti-aliasing" article's
framing of full-scene anti-aliasing as the historical
higher-resolution form, and the "Temporal anti-aliasing"
article's verdict that brute-force supersampling is the gold
standard other methods are compared against.

## Beat 1 — The Blunt Cure (clip: beat1.mp4)
"Supersampling is the cure that asks for no cleverness at all. If one sample per pixel is too few, take more: four, eight, sixteen questions inside every pixel, each at its own point, each answered in full — geometry, textures, shading, everything — and then average the answers into the pixel's final color. A diagonal edge that covers a quarter of the pixel now reports itself honestly: one sample in four lands beyond it, and the pixel takes a quarter-strength dose of the far side's color. The staircase softens into a ramp. In practice it usually wears a simpler costume: render the whole scene at double width and double height — four times the pixels — then shrink the result down to the screen. Same arithmetic, bigger canvas. Understand what each of those samples is: not a peek, not a shortcut — a complete miniature rendering. The triangle is tested, the texture is read, the lighting is computed, the whole pipeline runs, at that point, for that point. Nothing about the method is approximate except the number of points. It goes by its initials, S S A A, and by the older name full-scene anti-aliasing. It is not subtle, and it is not cheap. It is simply what the picture actually looks like, sampled properly."

## Beat 2 — Where the Samples Sit (clip: beat2.mp4)
"Where the extra samples sit turns out to matter almost as much as how many. The lazy choice is a regular grid — split the pixel into equal squares, sample each center — and it works, until an edge runs nearly parallel to the grid and the stairs come back in miniature. So the patterns got cleverer. Rotate the grid, so no row of samples lines up with the edges pictures actually have: a near-horizontal edge now crosses each row of samples at a different point, so instead of flipping a whole row at once, it hands its coverage over gradually, sample by sample, row by row. Or scatter the samples at random, which trades the leftover stairs for a fine grain of noise — often the better bargain, because the eye forgives noise sooner than pattern. The refined version keeps the randomness but enforces a minimum distance between samples, an even scatter with no clumps and no deserts: a Poisson disk pattern. Or split the difference: keep the grid, but jitter each sample off its center by a random step. Every pattern is a wager about which lie the eye will mind least — a faint pattern, or a faint noise."

## Beat 3 — The Reference (clip: beat3.mp4)
"What makes supersampling the reference is that nothing is exempt. Every other method in this section chooses a battlefield — edges, or the finished image, or time. Supersampling simply computes the picture at the finer rate, so everything that can alias does get sampled: the silhouette of a character, the weave of a texture, the sparkle of a specular highlight, the thin railing that would otherwise blink in and out as it crosses pixel centers. If a detail survives at four samples, it survives because four honest answers averaged to something close to the truth. That is why, decades on, a new technique is still judged against a supersampled image: show me you match the brute-force answer. Perfection it is not — an edge carries detail finer than any finite grid, so the folding never quite reaches zero. But the residue shrinks with every doubling, and it shrinks everywhere at once. It even calms the crawling from Episode eighty-eight — not by remembering anything, but because each frame's answer is already an average of many, so consecutive frames disagree with each other far less than single-sample frames do."

## Beat 4 — The Bill (clip: beat4.mp4)
"Then the invoice arrives. Four samples per pixel means four times the framebuffer, four times the memory traffic, and the full cost of shading — lights, textures, materials — paid at every sample, including the vast interiors of triangles where one answer would have done. Double the width and the height of a modern frame and you have built a second, larger game for your hardware to run, every single frame. Put numbers on it: a four K frame already holds over eight million pixels. Supersample it four ways and the hardware is juggling some thirty-three million samples, each carrying color and depth, before the screen sees a thing. Offline rendering pays the bill gladly; a film frame has hours. Real-time rendering mostly cannot. So a compromise appeared: adaptive supersampling. Take a few samples first; where they agree, stop — the pixel is settled. Where they disagree, an edge or a detail is present, so spend more samples there. Spend the budget where the aliasing lives. Keep that thought. The next episode is what happened when the hardware itself learned that trick — and learned to stop shading every sample: M S A A."

---

Draft facts, for the record: Wikipedia base — "Supersampling"
(a spatial anti-aliasing method; color samples taken at several
instances inside the pixel, not just at the center, and an
average color value calculated; achievable by rendering at a
much higher resolution and shrinking, or by other per-pixel
strategies; the number of samples determines the quality of the
output). Supporting sources, and what each anchors:

- "Supersampling", § Computational cost and adaptive
  supersampling: the method is expensive in video-card memory
  and memory bandwidth because the buffer used is several times
  larger; adaptive supersampling supersamples only where needed
  — a few samples first, more only if their values differ enough
  — beat 4's invoice and its compromise are this section in
  plain words.
- "Supersampling", § Supersampling patterns and its subsections:
  grid (split the pixel into sub-pixels, sample each center;
  fast, but the regular pattern can still alias at low counts);
  random / stochastic (avoids grid regularity; samples end up
  unnecessary in some areas and lacking in others); Poisson disk
  (random placement with a minimum-distance check, an even but
  random distribution); jittered (grid cells, sample at a random
  point within each sub-pixel); rotated grid (a 2×2 layout
  rotated so samples avoid the horizontal and vertical axes) —
  beat 2's catalogue, in the article's own order of ideas. The
  rotated grid's optimal geometry (rotation arctan(1/2) ≈ 26.6°,
  stretched by √5/2, per the Beyond3D analysis the article
  cites) is recorded here only and is NOT spoken; the narration
  keeps "rotate the grid" at the level of the idea.
- "Multisample anti-aliasing", § Definition: initial
  implementations of full-scene anti-aliasing (FSAA) worked by
  rendering at a higher resolution and downsampling — the anchor
  for beat 1's "older name full-scene anti-aliasing" and for the
  render-high-then-shrink costume.
- "Temporal anti-aliasing", § Comparison to other methods:
  brute-force supersampling "is considered a gold standard for
  spatial anti-aliasing" — beat 3's reference framing ("judged
  against a supersampled image") follows this verdict.
- "Supersampling", § Motivation: perfect elimination of
  aliasing would require proper spatial sampling at the Nyquist
  rate after a 2D anti-aliasing filter; supersampling is the
  spatial-domain approximation — beat 3's "perfection it is not"
  and the shrinking-residue claim rest on this and on Episode
  99's edge argument.

Disagreements and loose ends, flagged rather than resolved:
(1) **"Four times the pixels" arithmetic.** Double width and
double height is four times the AREA, and beat 1 says exactly
that ("double width and double height — four times the
pixels"); production should keep the two clauses welded
together so the line is never misheard as a 4× linear upscale.
(2) **FSAA as a name.** The articles use "full-scene
anti-aliasing" for the render-high-and-downsample form; in the
wild the term was also a vendor marketing umbrella (notably for
hardware modes that were not always full supersampling). The
narration claims only that supersampling "goes by" the older
name, which the MSAA article supports; no vendor history is
taught. (3) **"The eye forgives noise sooner than pattern"**
(beat 2) is a perceptual rule of thumb behind the stochastic
sampling literature (Cook 1986, cited by the article), stated
in the narration as the wager the patterns make, not as a
measured constant. (4) Withheld: the N-Rooks, quincunx,
flipquad/fliptri and quasi-Monte Carlo patterns (in the
article's catalogue) — named patterns multiply faster than
understanding at this length; the four taught (grid, rotated,
random/Poisson, jittered) carry the idea. Also withheld: the
article's note that a CPU-bound program can supersample nearly
free — true and beside the point for the GPU-bound norm this
episode describes. (5) **Two computed/reasoned figures.**
Beat 4's arithmetic is this draft's own: 3840×2160 = 8,294,400
pixels ("over eight million"), ×4 samples = 33,177,600 ("some
thirty-three million") — arithmetic, not a sourced claim, and
spoken rounded. Beat 3's claim that supersampling calms
crawling is a reasoned consequence of per-frame averaging
(consecutive frames are averages of many samples, so they
disagree less), stated in the narration as an effect of the
method, not as a measured figure from any source.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 76 to Episode 89; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 89 to Episode 91; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 91 to Episode 100; in-text references updated by topic. No teaching content, facts or hedges changed.
