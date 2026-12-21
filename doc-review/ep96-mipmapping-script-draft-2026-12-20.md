# Episode 96 — What is Mipmapping? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 for the Filtering section (Episodes 94–98), commissioned
the same day the section was scoped
(filtering-section-plan-2026-12-20.md).

Placement: Episode 96, third in the Filtering section. It
follows Episode 95 (What is Bilinear Filtering?) — whose
closing problem, minification, is this episode's entire
subject — and precedes Episode 97 (What is Trilinear
Filtering?), whose artifact this episode's final beat sets
up. The keystone of the section: trilinear and anisotropic
are both operations on mipmaps.

Continuity: uses Episode 94's magnification / minification
vocabulary and Episode 95's single-level lookups throughout.
Episode 13 leans on texture memory without ever explaining
the pyramid; this episode is the explanation the section
plan promised it. No anti-aliasing content is taught: the
pyramid is presented as prefiltering for texture sampling,
and its one visible failure — the level band — is handed to
Episode 97, not to the next section.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("A P I"
is not needed here; none spoken). Numbers are written the
way the narrator says them ("nineteen eighty-three", "two
hundred fifty-six", "thirty-three percent"). The Latin is
spoken as written: "multum in parvo". Narration as drafted:
789 words, ≈5:19 at the series' measured pace. Beat headers
below are planning aids for this draft only — they never
reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Mipmap" (fetched Dec 20, 2026) as the
base, governed by its own reference [1]: Lance Williams,
"Pyramidal Parametrics", SIGGRAPH 1983. The +33% memory
figure and the level-selection mechanism are the article's;
every hard number is traced in the Draft facts.

## Beat 1 — Much in Little (clip: beat1.mp4)
"In nineteen eighty-three, a researcher named Lance Williams published a paper called Pyramidal Parametrics, and gave texture filtering the structure it still uses. His idea: do not store one texture. Store a pyramid. The levels are called mips, from the Latin multum in parvo — much in little. Level zero is the texture itself, full size. Level one is the same picture at half width and half height, each of its texels the average of a two by two block of the level above. Level two halves it again, and so on down: a two hundred fifty-six texel texture runs two fifty-six, one twenty-eight, sixty-four, thirty-two, sixteen, eight, four, two — and ends at a single texel holding the average of the entire image. Every level is prefiltered: the averaging is done once, when the texture is made, not per pixel per frame. The paper's own summary calls it a prefiltering and sampling geometry — a way of settling the texture question at every scale in advance, before the first frame is ever drawn. Williams's promise for the pyramid was precisely the failure we left behind: prefilter the texture, and a distant surface has something honest to sample."

## Beat 2 — The Price of the Pyramid (clip: beat2.mp4)
"A second set of pictures sounds expensive, and the arithmetic is kinder than it sounds. Each level holds a quarter of the texels of the one above it — half in each direction. Add the whole staircase: a quarter, plus a sixteenth, plus a sixty-fourth, shrinking forever, and the sum settles at exactly one third. A mipmapped texture costs a third more memory than the bare texture — thirty-three percent, the figure quoted wherever the technique is taught — and in exchange, every size the texture will ever be drawn at already exists, pre-averaged. On the two hundred fifty-six example, eight smaller copies ride along with the original, and together they still cost only that extra third. The levels are usually generated automatically when a texture is uploaded, by successive averaging, though more sophisticated generators exist, and the difference matters for picky content. And the single texel at the top is no joke entry: a texture seen from far enough away is, correctly, its own average color, and the pyramid simply keeps that color ready."

## Beat 3 — Choosing the Level (clip: beat3.mp4)
"At sampling time the hardware picks the level where one texel is about one pixel — the level whose texel size matches the footprint this pixel covers on the surface. It can tell, because it watches the texture coordinates: how fast they change from one screen pixel to the next is exactly how much texture each pixel strides across. Fast change means deep minification and a small level; slow change keeps the sample near level zero. Put numbers on it: a two hundred fifty-six texel texture drawn into a forty by forty patch of screen is served by the thirty-two by thirty-two level, slightly magnified — or by a blend of the sixty-four and thirty-two levels, a refinement that gets the next episode. Either way, the texels a pixel touches stay few and fixed, where unaided minification might have needed all sixty-five thousand. The choice is made per pixel, silently, millions of times a frame: two pixels side by side on a sloping floor can legitimately read different levels, and do. The second win is quieter: neighboring pixels now fetch neighboring texels out of one small level, so the cache works the way caches want to work. The pyramid is as much a memory layout as an image trick."

## Beat 4 — The Band (clip: beat4.mp4)
"With mipmaps the distant floor stops shimmering: each pixel reads a pre-averaged texture at its own scale, so the color holds still as the camera moves. But the pyramid trades the old artifact for a subtler one. Levels are discrete — a staircase, not a ramp — while distance is continuous. Walk toward a textured floor and the surface crosses, one after another, the depths where the hardware hands over from one level to the next. At each handover the sharpness steps: the texture is suddenly one notch softer, everywhere along a line across the floor, all at the same distance from you. Sample within each level the ways this section has built so far — nearest, or bilinear — and those steps show as visible bands, one per level, marching through the scene as you move. It is worst exactly where the pyramid should shine: the long floor, the road, the wall receding in perspective — the surfaces that cross every level in a single view wear one band per level, like contour lines on a map. The shimmer is gone. In its place stands a seam with a regular address. Blending that seam away takes one more interpolation — this time, between the levels themselves."

---

Draft facts, for the record: Wikipedia base — "Mipmap"
(mip is an acronym of the Latin multum in parvo, "much in
little"; a pre-calculated, optimized sequence of images,
each a factor of two smaller than the previous; intended to
increase rendering speed and reduce aliasing artifacts; a
more efficient downscaling than sampling all texels that
would contribute to a screen pixel, because it takes a
constant number of samples from the appropriately
downfiltered textures; invented by Lance Williams in 1983,
described in "Pyramidal Parametrics", whose abstract advances
"a 'pyramidal parametric' prefiltering and sampling geometry
which minimizes aliasing effects and assures continuity
within and between target images" — beat 1's closing claim
is that abstract in plain words). Primary and article
details, and what each anchors:

- Mechanism and the worked example: a 256×256 texture's set
  may contain 8 images — 128×128, 64×64, 32×32, 16×16, 8×8,
  4×4, 2×2, 1×1 — each one-fourth the area of the previous;
  a scene rendering the texture in a 40×40 space uses either
  a scaled-up 32×32 or, with trilinear interpolation, an
  interpolation of the 64×64 and 32×32 levels; "the simplest
  way to generate these textures is by successive averaging;
  however, more sophisticated algorithms (perhaps based on
  signal processing and Fourier transforms) can also be
  used" — beats 1, 2 and 3, including beat 3's "sixty-five
  thousand" (256×256 = 65,536, rounded in speech).
- The memory figure, derived in the article two ways: the
  areas sum 1/4 + 1/16 + 1/64 + … converges to 1/3, so
  mipmaps require 4/3 the memory, "i.e. 1/3 ≈ 33% more";
  the lede repeats it as "the cost of 33% more memory per
  texture" — beat 2's headline number, spoken both as "a
  third more" and "thirty-three percent".
- Level selection and cache behaviour: "Texture filtering",
  § Mipmapping (mipmapping is "highly beneficial for cache
  coherency — without it the memory access pattern during
  sampling from distant textures will exhibit extremely poor
  locality") and § Nearest-neighbor with mipmapping (the
  chosen level avoids "arbitrarily large access strides
  through texture memory"). The mechanism the narration
  names — hardware watching how fast texture coordinates
  change between neighboring pixels — is the standard
  derivative-based level-of-detail computation of the
  OpenGL and Vulkan specifications (the λ / footprint
  estimate); neither fetched article spells it out, so it
  is recorded here as spec knowledge, stated in the
  narration only at the level the specs guarantee.

Disagreements and loose ends, flagged rather than resolved:
(1) **The first-patent claim.** The article's History
section gives the first mipmap patent to Yan, Szabo and
Chen (Link Flight Simulation, 1983) alongside Williams's
paper the same year. The narration credits Williams and
the paper only — the mapping for this section names
Williams 1983 as governing, and a patent-priority story
has no payoff in four beats; the claim is recorded here,
not resolved. (2) **"Effectively already anti-aliased."**
The article's Mechanism section calls the mip levels
"effectively already anti-aliased". Per the section's
scoping (filtering is sampling/reconstruction; the
phenomenon and the name belong to Episode 99), the
narration says "pre-averaged" and "prefiltered" and never
applies the anti-aliasing label to the pyramid; the
vocabulary difference is deliberate and flagged. (3)
**Non-power-of-two and ripmap variants.** The article
assumes power-of-two dimensions for its level count;
modern APIs relax this, and the anisotropic storage
variants (ripmaps) belong to Episode 98's facts. Neither
is narrated. None of the storage-layout diagrams (the
RGB-planes square construction behind the 4/3 figure) is
in the spoken text; it is bookkeeping for production.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 72 to Episode 85; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 85 to Episode 87; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 87 to Episode 96; in-text references updated by topic. No teaching content, facts or hedges changed.
