# Episode 101 — What is MSAA? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Commissioned
Dec 20, 2026 with the rest of the Anti-Aliasing section
(Episodes 99–103).

Placement: Episode 101, third in the Anti-Aliasing section
(99–103), after "What is Supersampling?" (Episode 100) and before
"What is F X A A?" (Episode 102). This episode answers the
question the whole end of the series is built on — François's
own, asked while scoping: "Is msaa and filtering the same
thing?" They are not, and beat 1 says so in terms: filtering
reconstructs a texture's signal; M S A A samples geometry
coverage and never touches how a texture is read.

Continuity: the episode inherits supersampling as the reference
(Episode 100) and spends it down. Its blind-spots beat names the
three things coverage cannot fix — shader aliasing, alpha-tested
edges, texture shimmer — and routes the third explicitly back to
the filtering episodes (85–89, referred to generically). It ends
by motivating the post-process turn (deferred rendering made
multisampling awkward), which Episode 102 picks up; nothing past
Episode 103 is promised.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("M S A A",
"F X A A", "Open G L" written as words where it is named).
Fractions are written as the narrator says them ("five of
eight", "five-eighths"). Narration as drafted: 792 words,
≈5:19 at the series' measured pace. Beat headers below are
planning aids for this draft only — they never reach the
screen.

Factual base (per the owner's standing direction): the Wikipedia
article "Multisample anti-aliasing" (fetched Dec 20, 2026) as
the base, with its governing primary, the OpenGL
GL_ARB_multisample specification, for the definition the whole
episode rests on: the renderer evaluates the fragment program
once per pixel and only truly supersamples the depth and
stencil values. The "Temporal anti-aliasing" article anchors
the deferred-shading point in beat 4.

## Beat 1 — Coverage Is Not Color (clip: beat1.mp4)
"Start with the question that splits this whole end of the series in two. Is multisampling a kind of filtering? No — and the difference is the point. The filtering episodes were about how a texture is read: many texels lying under one pixel, combined into one honest color. M S A A never touches that. It answers a different question: not, what color is the surface here, but, how much of this pixel does the surface cover? Supersampling, last episode, paid full price at every sample — shading included. Multisample anti-aliasing is supersampling with the bill itemized. The geometry is tested at several points inside the pixel. The shading — the expensive part, the lights and textures and materials — is computed once per pixel, exactly as if nothing had changed. Coverage is supersampled. Color is not. So when a settings menu offers you two times, four times, eight times M S A A, the multiplier counts the coverage questions — the sample points tested against the geometry. The color questions stay at one times, always."

## Beat 2 — Coverage, Depth, Resolve (clip: beat2.mp4)
"Here is the machinery, which lives in the graphics hardware and follows the Open G L multisample specification. Scatter a handful of sample points inside the pixel — two, four, eight in the usual modes. As each triangle is drawn, the hardware asks of every sample point: are you inside? The samples that pass are marked covered, and each one keeps its own depth, so two triangles crossing the same pixel still sort themselves out correctly, at finer than pixel precision. The pixel's single shading result is then written to the covered samples only. A pixel deep inside one triangle has every sample covered by the same surface wearing the same color — nothing gained, nothing spent. A pixel on the silhouette might have five of eight samples covered: those five carry the surface's color, and the other three carry whatever lies behind. At the end, the samples are averaged — resolved — into the color you see: five-eighths surface, three-eighths background. The edge lands as a blend, not a stair. The same machinery even handles two triangles that share an edge inside one pixel: the samples split between them, each side's single shading is written to its own samples, and the seam between the two surfaces blends exactly like the silhouette does. Once resolved, the extra samples are gone for good — everything downstream sees the same flat grid of pixels as any other image. Remember that; it is the world the next method is built for."

## Beat 3 — Edges for Almost Free (clip: beat3.mp4)
"That is the whole trick, and notice where the money went. The interiors of triangles — most of the screen, most of the time — cost barely more than no anti-aliasing at all: one shading, replicated across the samples. Only edge pixels do anything interesting, and even they shade just once. What you buy is exactly the artifact that shouted loudest in the last two episodes: the geometric edge — the silhouette, the staircase on every model, building and railing. Even geometry thinner than a pixel, the distant mast or railing wire that plain rendering drops entirely, can survive: if a sample point lands on it, it registers its fraction in the final average instead of vanishing. For the era of forward rendering, this was the sweet spot of the entire section: most of supersampling's edge quality at a small multiple of plain rendering's cost — the extra memory traffic stays modest, because depth and color at the sample points compress well — built into the hardware, essentially free to switch on. Geometry edges, solved — as long as the problem is geometry."

## Beat 4 — The Blind Spots (clip: beat4.mp4)
"But one shading per pixel is also the confession. Anything wrong inside that single shading stays wrong. A specular highlight that sparkles and crawls as the view moves — shader aliasing — is computed once and written to every covered sample, unfiltered. A chain-link fence, or a leafy branch drawn as a texture with its holes cut out by an alpha test, fares worse: the cut is decided per pixel, so either every sample survives or none does, and the cutout's edge gets no coverage blend at all. And texture shimmer — the minified brick wall from Episode eighty-eight — is not M S A A's department at all. That is a texture being read too coarsely, and it belongs to the filtering episodes and their mipmaps. M S A A smooths the outlines of things; it cannot see inside them. Then the industry changed how it renders: deferred shading, which lights the scene from stored buffers, made multisample buffers awkward and expensive to keep. The next cure gives up on samples entirely — and just fixes the finished picture: F X A A."

---

Draft facts, for the record: Wikipedia base — "Multisample
anti-aliasing" (a type of spatial anti-aliasing; an optimization
of supersampling in which only the necessary parts are sampled
more). Governing primary, and what it anchors:

- OpenGL GL_ARB_multisample specification (as quoted by the
  article): "multisampling" is a specific optimization of
  supersampling in which the renderer evaluates the fragment
  program ONCE per pixel and only "truly" supersamples the depth
  and stencil values. Beats 1 and 2 are this definition unfolded:
  per-sample coverage and depth, one shading per pixel, the
  shading result applied to all covered sample locations, then
  combined (resolved) into the displayed pixel. The article's
  Description section confirms each step, including the interior
  case (one triangle covering every sample = one shading, no
  different from the non-anti-aliased image) and the extreme case
  (every sample under a different triangle = the cost and result
  of full supersampling).
- "Multisample anti-aliasing", § Advantages: the pixel shader is
  usually evaluated once per pixel; polygon edges — the most
  obvious source of aliasing in 3D graphics — are anti-aliased;
  sub-pixel polygonal detail missed without MSAA can be captured
  if enough samples are taken. Beat 3, in the article's order.
- "Multisample anti-aliasing", § Disadvantages / Alpha testing:
  the alpha test discards fragments per pixel, so all multisamples
  of a pixel are discarded together and alpha-tested transparent
  edges receive no multisampling benefit; the result can alias
  along edges of transparent objects and within textures. Beat
  4's fence and branch. § Aliasing: because interior fragments
  are calculated once per pixel, aliasing remains visible where
  fragment shader output contains high-frequency components —
  beat 4's specular sparkle, verbatim in substance.
- "Multisample anti-aliasing", § Quality: most modern GPUs
  support 2×, 4× and 8× MSAA; additional bandwidth is reasonably
  low if Z and color compression are available — beat 2's "two,
  four, eight in the usual modes" and beat 3's cost framing.
- "Temporal anti-aliasing", § Comparison to other methods:
  MSAA "does not work well with deferred shading," and
  post-processing methods (FXAA among them) were developed to
  overcome that limitation — beat 4's closing turn and the
  handoff to Episode 102.

Disagreements and loose ends, flagged rather than resolved:
(1) **The spec's own escape hatch.** The article notes that by
the OpenGL 1.5 specification the definition of multisampling had
been widened to also include fully supersampling implementations
— i.e., an implementation may shade per sample and still call
itself multisampling. The narration teaches the ARB definition
(shade once, supersample coverage/depth), which is the behaviour
the term means in practice and the one the section's founding
question turns on; the widened definition is recorded here so
production is not caught by it. (2) **Sample patterns.** The
article's regular / sparse / stochastic pattern catalogue largely
repeats Episode 100's; the narration says only "a handful of
sample points," deliberately — the patterns were taught once,
and MSAA's point is not where its samples sit but what is done
at them. (3) **Withheld mitigations:** alpha-to-coverage (the
article's own See Also — it converts alpha to a coverage mask
and does give alpha-tested edges MSAA benefit) and vendor
variants (coverage-sampling and enhanced-quality modes). Both
are real; both are withheld so beat 4's blind spot stays honest
as the DEFAULT behaviour François will meet in engines, with the
mitigations noted here for production. (4) **"Essentially free
to switch on"** is scoped by the narration itself to the
forward-rendering era and to edge quality; the article's
Performance section warns MSAA can be several times more
expensive than post-process methods in fragment-heavy scenes —
the sentence survives because beat 4 immediately charges the
method with its blind spots and its deferred-rendering problem,
but production should keep beat 3's enthusiasm and beat 4's bill
in the same episode, as drafted. (5) **Beat 2's two corollaries**
— the shared-edge seam between two triangles blending like a
silhouette, and the post-resolve flatness of the image — follow
directly from the Description's per-sample account (each sample
carries its own covering triangle's shading; the resolve
averages the samples into one displayed pixel and the samples
themselves are not retained downstream). They are stated as
consequences of the mechanism, which is how the narration
presents them.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 77 to Episode 90; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 90 to Episode 92; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 92 to Episode 101; in-text references updated by topic. No teaching content, facts or hedges changed.
