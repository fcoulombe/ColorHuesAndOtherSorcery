# Episode 102 — What is FXAA? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Commissioned
Dec 20, 2026 with the rest of the Anti-Aliasing section
(Episodes 99–103); François added this episode himself during
the split ("Antialiasing needs fxaa").

Placement: Episode 102, fourth in the Anti-Aliasing section
(99–103), after "What is M S A A?" (Episode 101) and before
"What is T A A?" (Episode 103). The escalation it completes:
supersampling paid in samples, M S A A paid in coverage,
F X A A pays in guesswork — it is the section's post-process
method, and its closing weakness (each frame judged alone) is
the exact door Episode 103 walks through.

Continuity: the episode teaches one method, Lottes' method, and
keeps the section's ledger balanced — beat 3 gives F X A A the
win M S A A could not have (edges inside textures and shaders)
before beat 4 charges it for the blur and the lost detail. It
does not teach the other post-process family (morphological
anti-aliasing and its descendants); they are noted in the Draft
facts only. Nothing past Episode 103 is promised; the closing
line names only the next episode's premise.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("F X A A",
"M S A A"). "HUD" is not spoken as initials: the narration says
"heads-up display" in full at its one appearance, and the term
itself is glossed in the Draft facts. Numbers are written the
way the narrator says them. Narration as drafted: 789 words,
≈5:18 at the series' measured pace. Beat headers below are
planning aids for this draft only — they never reach the
screen.

Factual base (per the owner's standing direction): the Wikipedia
article "Fast approximate anti-aliasing" (fetched Dec 20, 2026)
as the base — Timothy Lottes at Nvidia; the algorithm's steps
(luminance, high-contrast detection, edge direction, the search
along the edge, the blend); the comparison section's advantages
and the three named downsides (texture blur, must run before
the HUD, sub-pixel detail unrecoverable) — with Lottes' FXAA
white paper (Nvidia, February 2009) as the primary beyond
Wikipedia, per the mapping. The temporal-instability point in
beat 4 is anchored in the "Temporal anti-aliasing" article's
comparison section.

## Beat 1 — Fix It in Post (clip: beat1.mp4)
"Every method so far has intervened while the picture was being drawn. Fast approximate anti-aliasing — F X A A — waits until it is finished. It is a screen-space technique: a single shader pass over the completed frame, written by Timothy Lottes at Nvidia and released for anyone to use. It never sees a triangle, a texture, or a depth buffer. It sees a grid of colored pixels, and it treats anti-aliasing as a problem in reading that image: somewhere in this grid are jagged edges, left there by a renderer that has already gone home. Find them, and soften them. Because it asks nothing of the renderer, it works on anything — any engine, any hardware, any style — for roughly the cost of one image filter. It arrived as a shader a developer could drop into a finished engine, and Lottes published it openly, so nothing stopped it spreading. In the years when multisampling was getting expensive and awkward, that bargain put it everywhere."

## Beat 2 — Reading the Picture (clip: beat2.mp4)
"How do you find an edge in a finished picture? By brightness. F X A A works from the luminance of the frame — the brightness at each pixel, carried inside the image or estimated from its green channel. It hunts for high contrast: a pixel whose brightness jumps against its neighbors is probably sitting on an edge, and low-contrast pixels are left strictly alone. For each suspect pixel it asks which way the edge runs — mostly horizontal, or mostly vertical — from the pattern of contrast around it, because the softening must blend across the edge, never along it. Then it goes walking. It searches along the edge's direction to find where the edge actually ends, so a long diagonal stair is blended as one feature instead of a row of separate guesses. The blend factor comes from the local contrast and from that search — how much of the neighbor across the edge to mix in. Then the pixel is rewritten, and the pass moves on. The same contrast logic also stands watch for the loneliest artifact: the single pixel flashing far brighter than everything around it, a sparkle with no edge attached. There is nothing to blend across, but there is a pixel shouting out of proportion, and F X A A reins it in toward its neighbors. Its one real dial is effort: search farther along each edge and the blends get truer while the pass gets slower; search less, and it is nearly free."

## Beat 3 — It Catches What MSAA Cannot (clip: beat3.mp4)
"The payoff is real, and it is exactly M S A A's blind spot. An edge is an edge to F X A A, whatever made it. The shimmering cut edge inside an alpha-blended texture, the hard line a shader drew inside a triangle, the glitter of a specular artifact — none of these exist as geometry, and all of them exist as contrast in the finished frame, so all of them get softened. That is something no amount of coverage sampling could ever do. Feed the pass a photograph, or a pre-rendered cutscene, and it will treat those too — it cannot tell the difference, because as far as the finished grid of pixels is concerned, there is none. But the same blindness is the price. A high-contrast edge inside a texture — the mortar lines in a brick wall, the lettering on a sign — looks exactly like a geometry edge to a reader who only sees brightness. So F X A A softens those too. Textures come out a little blurred, fine detail a little smeared, and the whole image takes on a softness the sampling methods never imposed. It is not smoothing the scene. It is smoothing anything that resembles a stair."

## Beat 4 — The Fine Print (clip: beat4.mp4)
"Two more limits, both consequences of arriving late. First: whatever is not in the frame cannot be recovered. The thin railing that fell between pixel centers and never rendered is not hiding in the image, waiting to be found — it is gone, and no post-process can resurrect it. The sampling methods catch such details because they were present at the sampling. Second: the pass must run before the heads-up display is drawn. Text, crosshairs, menus — to F X A A they are just more high-contrast edges, and it will happily soften your interface into mush. So engines draw the user interface afterward, on top of the treated frame. And because each frame is judged entirely on its own, an edge can be blended one way this frame and another way the next — a faint flicker along edges as things move. The next method takes that weakness as its starting point. What if the pass could remember last frame? That is T A A."

---

Draft facts, for the record: Wikipedia base — "Fast
approximate anti-aliasing" (a screen-space anti-aliasing
algorithm created by Timothy Lottes at Nvidia; FXAA 3 released
under a public domain license, FXAA 3.11 under a 3-clause BSD
license). Primary beyond Wikipedia, and what it anchors:

- Lottes, "FXAA" (Nvidia white paper / shader documentation,
  February 2009): the method itself — a single-pass screen-space
  shader operating on the rendered image and its luminance,
  designed for speed and for integration into any pipeline.
  Beat 1's "single shader pass," "written by Timothy Lottes at
  Nvidia" and "released for anyone to use" rest on the paper
  and on the article's licensing record (public domain for
  FXAA 3); the narration does not quote version numbers.
- "Fast approximate anti-aliasing", § Algorithm description:
  the input is the rendered image and optionally luminance
  (passed in the alpha channel, calculated, or approximated by
  the green channel); high-contrast pixels are found with a
  high-pass filter over the luminance, low-contrast pixels
  excluded; edge direction (horizontal or vertical) is determined
  from local contrast and the blend direction is perpendicular
  to it; a blend factor is computed from the 3×3 neighborhood;
  a search along the edge finds its end and the edge's true
  direction, yielding a second blend factor; the pixel is blended
  using the maximum of the two. Beat 2 walks these steps in
  order, in plain words, keeping the two blend factors as one
  idea ("the local contrast and that search") so the beat stays
  speakable. The first blend factor — from local contrast in the
  3×3 neighborhood — is also the algorithm's sub-pixel component
  (it is what reins in a lone over-bright pixel with no edge
  attached); beat 2's sparkle passage is that component in plain
  words, and the edge-search tuning the same beat mentions is
  the article's step-6 trade (search resolution and distance
  against speed).
- "Fast approximate anti-aliasing", § Comparison: the main
  advantage is that it does not require large amounts of
  computing power; because it is not based on the actual
  geometry it smooths not only triangle edges but also edges
  inside alpha-blended textures and edges resulting from pixel
  shader effects, "which are immune to the effects of
  multisample anti-aliasing (MSAA)" — beat 3's win, in the
  article's own terms. The downsides, verbatim in substance:
  high-contrast texture maps are blurred; FXAA must be applied
  BEFORE rendering the HUD elements lest it affect them too;
  polygonal details smaller than one pixel that MSAA and SSAA
  would capture cannot be captured by FXAA alone — beats 3
  and 4 divide these three between them.
- "Temporal anti-aliasing", § Comparison to other methods:
  post-processing anti-aliasing methods (FXAA named among them)
  "can have poor temporal stability, such as causing flickering
  artifacts" — beat 4's closing flicker and the handoff to
  Episode 103.

Disagreements and loose ends, flagged rather than resolved:
(1) **The article's algorithm steps lean on a secondary
summary.** Wikipedia's step list cites Jasper Flick's tutorial
summary of the shader eleven times; the primary is Lottes' own
paper and shader source. The steps as narrated (luminance →
contrast → direction → search → blend) agree with Lottes'
published description of the algorithm's structure; no constant,
search-step count, or quality-preset number from either source
is spoken, so the tutorial-versus-paper gap cannot reach the
narration. (2) **"Roughly the cost of one image filter"** is
the narration's plain form of the article's "does not require
large amounts of computing power"; the FXAA shader's edge search
makes it heavier than a bare 3×3 filter and lighter than any
sampling method — the sentence survives as a comparison of
classes, and production should not let it harden into a
benchmark claim. (3) **HUD spoken form:** the article and all
practice say "HUD"; the narration spells out "heads-up display"
to keep the series' spoken-acronym discipline without forcing
the voice through "H U D" — production may restore the initials
if the owner prefers, a one-word change. (4) Withheld: the
morphological family (MLAA, and SMAA as its refined descendant)
— the other post-process school, which hunts edges with pattern
recognition rather than luminance walks. It is real, it is in
the MSAA article's performance discussion, and it is
deliberately not taught: this episode is Lottes' method, and
naming a second post-process school would blur the section's
one-method-per-episode ledger. Also withheld: FXAA's console
variant and its named quality presets, for the same reason —
the narration keeps only the one tuning idea (search farther,
pay more) that the mechanism itself teaches.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 78 to Episode 91; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 91 to Episode 93; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 93 to Episode 102; in-text references updated by topic. No teaching content, facts or hedges changed.
