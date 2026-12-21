# Episode 94 — What is Point Sampling? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as the opener of the Filtering section (Episodes 94–98),
commissioned the same day the section was scoped
(filtering-section-plan-2026-12-20.md).

Placement: Episode 94, opening the Filtering section — the
first of three consecutive sections (Filtering
85–89, Anti-Aliasing 90–94, Convolution 95–99). It follows
Episode 93 (What is Gamut Coverage?) by position and nothing
else; by topic it stands on the texture episodes, Episode 8
(What is an sRGB Texture?) above all, with one reach back to
Episode 13 (What is Y′CbCr Texture?).

Continuity: this episode sets up the section's single question —
which texels stand for a pixel, and in what proportion — and
the magnification / minification distinction every later
episode in the section uses. It names the artifacts point
sampling produces (blocks up close, shimmer far away) as
motivation only: aliasing as a phenomenon, with its cures, is
Episode 99's subject and the next section's, and is not taught
or promised here. The section's one permitted forward gesture
is saved for Episode 98's closing line. Percentage-closer
filtering, which shares the anchor article, is out of scope —
it is a shadow-depth test, not color texture reconstruction —
and is not mentioned.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("three D",
"A P I"). Numbers are written the way the narrator says them.
Narration as drafted: 800 words, ≈5:23 at the series' measured
pace. Beat headers below are planning aids for this draft only —
they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Texture filtering" (fetched Dec 20, 2026) as
the base — its need-for-filtering and nearest-neighbor sections
— with "Nearest-neighbor interpolation" for the method itself,
which gives "point sampling" as the method's own alias. Every
hard claim is traced in the Draft facts.

## Beat 1 — The Question Every Lookup Answers (clip: beat1.mp4)
"Every texture in this series — the photographs of Episode 8, the video planes of Episode 13 — ends up in the same place: a shader asks, for one screen pixel, what color does the texture have right here? And right here almost never means exactly on a texel. A texture is a grid of stored samples — texels — each one a single color. A pixel on a three D surface lands wherever perspective puts it: between texels, usually, at some angle, covering a patch of the texture that is almost never one texel square. So every lookup has to answer a question: which texels stand for this pixel, and in what proportion? The question comes in two shapes. Up close, the surface looms large and each texel covers many screen pixels. That is magnification, and the problem is too little data: one texel must paint a whole region. Far away, the surface shrinks until one pixel covers many texels. That is minification, and the problem is too much: dozens of texels must become one color. Even at exactly matched size the grids need not agree: shift the surface half a texel, or turn it, and one pixel covers parts of up to four texels at once. Every filter in this section is an answer to that one question, tuned to one shape or the other. The first answer is the simplest imaginable."

## Beat 2 — One Texel, No Questions Asked (clip: beat2.mp4)
"Point sampling asks nothing. Find the texel whose center is nearest the pixel's landing point, take its color, and stop. The method's other name gives it away: nearest neighbor. The neighbors exist; it ignores them on principle. One fetch, one texel, no arithmetic. The result is a picture built from flat cells: everywhere inside one texel's territory, the color is that texel's color, unmixed — and at the territory's edge it steps, all at once, to the next texel's. Mathematicians call that shape piecewise constant, and each texel's territory is exactly its cell in a Voronoi diagram: every point in the cell is closer to its texel than to any other. You have met this choice once already, wearing a different uniform: the video sampler of Episode 13 rebuilds its missing chroma samples one of two ways, and one of them is nearest. It is the oldest answer, the cheapest answer, and the one every graphics A P I keeps on the menu under the name nearest — a filter you choose on purpose, not a fallback you suffer. And up close and far away, for opposite reasons, it is a visibly wrong one."

## Beat 3 — Up Close: Honest Blocks (clip: beat3.mp4)
"Magnify a texture with point sampling and every texel becomes a rectangle of flat color, as large as the surface demands. Edges stair-step. Gradients turn into terraces. Detail painted inside the texture vanishes into blocks, because no in-between color is ever computed. And yet this is sometimes exactly right. Pixel art is drawn texel by texel, on purpose; smear it and you have destroyed the artwork, so retro-styled games sample with nearest and keep every pixel hard and honest. Charts, maps and interfaces lean on it too: a border drawn one texel wide stays one texel wide, exactly where it was drawn. Data has the same need. A texture storing labels — this texel is object seven, that one is object nine — cannot be averaged: seven and nine do not average into an object eight that exists. Episode 8 made the matching point from the other side: data textures are not colors. Where a value is a name or a measurement rather than a color, the nearest texel is not the crude answer. It is the only one that never invents."

## Beat 4 — Far Away: The Shimmer (clip: beat4.mp4)
"Minification is where point sampling falls apart. A distant floor, a fence, a page of text: one screen pixel can cover ten texels, a hundred, on a long floor effectively all of them — and the honest color is some average of everything it covers. Point sampling picks one, whichever texel's center falls nearest, and as the camera drifts the winner changes from pixel to pixel and frame to frame. The surface sparkles. Fine detail crawls. Regular patterns suffer worst of all: a checkerboard, a striped fabric, collapses into broad false waves that belong to no texture — only to the sampling. The picture is not blurred; it is lying, differently every frame. And here is the twist: far away, the cheap method is not even reliably fast. Neighboring pixels land on texels scattered across the whole texture, so fetches jump instead of sweeping, caches miss, and point sampling can end up less efficient than the mipmapped methods built to replace it. So the simplest answer fails at both ends — blocks up close, shimmer far away. The next episode fixes the close end first: it smooths the lookup itself."

---

Draft facts, for the record: Wikipedia base — "Texture
filtering" (two main categories, magnification and minification
filtering; a pixel does not usually correspond directly to one
texel; even at exactly matched size a pixel may be misaligned
or rotated and cover parts of up to four neighboring texels;
insufficient filtering shows as blockiness, jaggies, shimmering)
and "Nearest-neighbor interpolation" (nearest neighbor, also
known as proximal interpolation or, in some contexts, point
sampling; selects the value of the nearest point and does not
consider neighboring points at all, yielding a piecewise-
constant interpolant; commonly used, usually along with
mipmapping, in real-time 3D rendering to select color values
for a textured surface; the Voronoi-diagram connection: each
point's cell holds the locations for which it is the nearest).
Primary and episode sources, and what each anchors:

- "Texture filtering", § Nearest-neighbor interpolation:
  "simply uses the color of the texel closest to the pixel
  center"; artifacts are texture blockiness during
  magnification and aliasing and shimmering during
  minification; fast during magnification, but during
  minification "the stride through memory becomes arbitrarily
  large and it can often be less efficient than MIP-mapping
  due to the lack of spatially coherent texture access and
  cache-line reuse" — beat 4's twist, stated in the narration
  without the memory-stride mechanics.
- "Texture filtering", § Nearest-neighbor with mipmapping:
  nearest texel from the chosen level "reduces the aliasing
  and shimmering significantly during minification but does
  not eliminate it entirely" and "does not help with
  blockiness during magnification" — recorded here because
  beat 4 promises the mipmapped methods as the replacement;
  the nearest-with-mips combination itself is picked up in
  Episode 96's facts, not narrated in this section.
- Episode 13 (produced script): the Vulkan sampler YCbCr
  conversion carries "how to rebuild them, nearest or linear"
  for the chroma samples — beat 2's backward reference,
  verified against the produced script before citing.
- Episode 8 (produced script): "Data textures are not colors.
  Normal maps, roughness, metalness, masks: those are sampled
  through plain views" — beat 3's label-texture argument is
  the sampling-side companion (a label averaged with its
  neighbor produces a value naming nothing); the narration
  states the principle without re-teaching Episode 8's point.

Disagreements and loose ends, flagged rather than resolved:
(1) **Framing difference, deliberate.** "Texture filtering"
classifies minification filtering as "a type of anti-aliasing
(AA)". The series' structure — François's ruling when the
sections were split — keeps texture filtering and
anti-aliasing in separate sections, so this episode describes
artifacts (shimmer, sparkle, crawling) without ever calling
point sampling's failure, or its fixes, anti-aliasing.
Episode 99 owns the phenomenon and the name. (2) **"Point
sampling" as a name.** The interpolation article gives it as
an alias "in some contexts"; in graphics the alias is the
standard usage (the API magnification/minification choice
GL_NEAREST / VK_FILTER_NEAREST is the point-sampling mode),
and the narration uses it as the episode's title term on that
basis. (3) **Pixel art.** The claim that retro-styled games
deliberately choose nearest to preserve hard texel edges is
universal practice and follows from the method's piecewise-
constant shape, but it is not stated in either fetched
article; it is recorded here as practice, not as a sourced
fact, for the owner's ear. Withheld from the narration:
the zero-order-hold name for the same interpolant (signal-
processing vocabulary, no payoff here), the Voronoi formalism
beyond the one sentence used, and percentage-closer filtering
(scope, per the header).

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 70 to Episode 83; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 83 to Episode 85; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 85 to Episode 94; in-text references updated by topic. No teaching content, facts or hedges changed.
