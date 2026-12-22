# Episode 97 — What is Trilinear Filtering? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 for the Filtering section (Episodes 94–98), commissioned
the same day the section was scoped
(filtering-section-plan-2026-12-20.md).

Placement: Episode 97, fourth in the Filtering section. It
exists because of Episode 96's closing artifact — the visible
band where a mipmapped texture switches levels — and it
precedes Episode 98 (What is Anisotropic Filtering?), whose
problem this episode's final beat isolates: every filter so
far assumes a square footprint.

Continuity: assumes Episode 95's bilinear lookup and Episode
96's pyramid and level selection as built. No new machinery
is introduced beyond one more interpolation; the episode's
second job is to lay out the sampler menu (magnification
filter, minification filter, level treatment) that the whole
section has been implicitly using, with the API names —
OpenGL's constant and Vulkan's two dials — recorded in the
Draft facts and spoken only in their plain-word form.
Nothing from the Anti-Aliasing section is taught or
promised.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("Open
G L", "A P I"). Numbers are written the way the narrator
says them ("three point six", "forty sixty"). Narration as
drafted: 800 words, ≈5:23 at the series' measured pace.
Beat headers below are planning aids for this draft only —
they never reach the screen.

Factual base (per the owner's standing direction): "Texture
filtering", § Trilinear filtering (fetched Dec 20, 2026) —
trilinear has no standalone Wikipedia article; its coverage
is that section, seconded by the "Mipmap" article's
Mechanism section, which describes interpolating between
the two nearest levels when trilinear filtering is active.
Every hard claim is traced in the Draft facts.

## Beat 1 — A Seam at a Fixed Distance (clip: beat1.mp4)
"Trilinear filtering exists because of one specific embarrassment: the band. Take the last episode's floor — mipmapped, bilinear within each level. Near the camera it is crisp. Far away it is soft, correctly. But between the two, at exactly the distance where the hardware hands over from one mip level to the next, the quality changes all at once: a visible line across the surface where the texture drops a notch, and as you move, the line moves with you, sweeping through the world like a tide line. Nothing is wrong in either region. The artifact lives entirely in the transition. Mip levels are a staircase; distance is a ramp; and the eye is very good at finding the edge where a staircase pretends to be a ramp. Every filter so far in this section has smoothed a choice that used to be a jump — texel to texel, in Episode 95. The level is the jump that remains. Hold perfectly still and the line can hide inside the texture's own detail; the moment the camera breathes — a slow push-in, a drifting pan — the bands crawl, and a crawling artifact is one the eye cannot unsee."

## Beat 2 — Bilinear Twice, Then Blend (clip: beat2.mp4)
"The fix treats the level the way bilinear treated the texel: not as a choice, but as a weight. The hardware already computes a continuous level for each pixel — a fractional position between two neighboring levels; call it level three point six. Trilinear filtering simply honors the fraction. It runs the bilinear lookup in the level below: level three, four texels, weighted by distance. It runs the bilinear lookup in the level above: level four, four more texels. Then it blends the two results by the fraction — three point six sits sixty percent of the way toward level four, so the final color leans on the two lookups in that proportion. Eight texels per sample: two bilinear lookups and a blend. Because the fraction is honored, a surface gliding away from the camera now softens the way distance itself softens things: continuously, with no address where the change lives. That is the whole mechanism, and the name is the count of its kindnesses — linear along one axis, linear along the other, and now linear across the levels. Three linears: trilinear."

## Beat 3 — The Menu It Completes (clip: beat3.mp4)
"Seen from the sampler's side, trilinear is less an invention than the far corner of a menu that was there all along. The sampler asks three questions. The magnification filter: nearest, or linear? The minification filter: nearest, or linear? And once mipmaps enter, a third: when a pixel falls between levels, jump to the nearest level, or blend the two nearest? Nearest or linear, three times — and the combinations spell this whole section. Point sampling with a hard level jump is one corner. Bilinear within a level, levels still jumping, is the middle. Linear within, linear between: that is trilinear, the smooth corner, and its full name in Open G L reads like the recipe — linear mipmap linear. Vulkan cuts the same menu into a filter and a mipmap mode: same choices, two dials. Two footnotes ride along. Nearer than level zero there is nothing above to blend with, so up close, trilinear quietly is bilinear. And the cost is real — eight texels where bilinear reads four — which is why the cheaper corners of the menu never went away. For a generation of games, the graphics quality menu was, in large part, this menu: bilinear for speed, trilinear for quality — the setting players learned to tick."

## Beat 4 — The Limit of Squares (clip: beat4.mp4)
"And still the floor is not finished with us. Every filter in this section assumes the pixel's footprint on the texture is roughly a square: a two by two block of texels, a square mip level, a square blend. A floor at a grazing angle offers no squares. Perspective squeezes the texture hard along the direction of view and barely at all across it, so the footprint stretches into a long, thin shape — many texels long, few texels wide. A square filter must choose its poison. Take the level fine enough for the wide direction, and the long direction shimmers, starved of averaging. Take the level coarse enough for the long direction, and the wide direction drowns in blur. On a runway the ratio between the footprint's two directions is not two or three — it runs to tens, and worse toward the horizon, beyond any square's ability to compromise. Trilinear, dutifully isotropic — the same in all directions — picks the compromise and pays both taxes at once: a little shimmer, traded against a little softness, everywhere the surface runs away from the camera. The way out is to stop demanding a square: sample the footprint the pixel actually has. That is the section's last filter."

---

Draft facts, for the record: Wikipedia base — "Texture
filtering", § Trilinear filtering, in its own words:
"Trilinear filtering is a remedy to a common artifact seen
in mipmapped bilinearly filtered images: an abrupt and very
noticeable change in quality at boundaries where the
renderer switches from one mipmap level to the next.
Trilinear filtering solves this by doing a texture lookup
and bilinear filtering on the two closest mipmap levels
(one higher and one lower quality), and then linearly
interpolating the results. This results in a smooth
degradation of texture quality as distance from the viewer
increases, rather than a series of sudden drops. Of course,
closer than Level 0 there is only one mipmap level
available, and the algorithm reverts to bilinear filtering."
Beat 1 is the artifact paragraph dramatized; beat 2 is the
mechanism paragraph with the article's own example shape
(a fractional level between two integer ones) given the
number 3.6; beat 3's second footnote is the Level 0
sentence verbatim in substance. Seconded by "Mipmap",
Mechanism: the renderer will "interpolate between the two
nearest, if trilinear filtering is activated". Primary and
API sources, and what each anchors:

- The sampler menu (beat 3): OpenGL's minification filter
  constants — GL_NEAREST, GL_LINEAR, GL_NEAREST_MIPMAP_
  NEAREST, GL_NEAREST_MIPMAP_LINEAR, GL_LINEAR_MIPMAP_
  NEAREST, GL_LINEAR_MIPMAP_LINEAR — are the three-question
  menu spelled out (magnification takes only the first
  two); GL_LINEAR_MIPMAP_LINEAR is trilinear, and its
  spoken form in the narration is the constant's name with
  the underscores removed. Vulkan's equivalent split is
  VkFilter (NEAREST / LINEAR) × VkSamplerMipmapMode
  (NEAREST / LINEAR), with magnification and minification
  filters set separately — beat 3's "two dials". These are
  specification facts (Khronos), recorded here; "Texture
  filtering" supports the general claim that "Graphics APIs
  such as OpenGL allow the programmer to set different
  choices for minification and magnification filters."
- Beat 4's footprint argument: "Anisotropic filtering"
  (the next episode's article), Comparison section — when
  sampling to avoid aliasing on a high-frequency axis, the
  other texture axes "will be similarly downsampled and
  therefore potentially blurred" under isotropic
  mipmapping; and "Texture filtering", § Anisotropic
  filtering: on a surface at a high angle "none of the
  square maps are a good fit. The result is blurriness
  and/or shimmering, depending on how the fit is chosen" —
  beat 4's two taxes, in the sources' own diagnosis.

Disagreements and loose ends, flagged rather than resolved:
(1) **"Three linears."** The name counts the two in-plane
interpolations of bilinear plus the across-level one; the
narration's phrasing ("linear along one axis, linear along
the other, and now linear across the levels") follows the
universal usage and the Texture filtering section's own
construction. Strictly, per the "Bilinear interpolation"
article, the in-plane result is quadratic along diagonals
(Episode 95's flagged subtlety, inherited here); the name
is a count of blend operations, not a claim about the
surface's polynomial degree, and the narration stays on the
safe side of that line. (2) **The fractional level.** The
continuous level (λ) the narration says the hardware
"already computes" is the specifications' level-of-detail
parameter; the fetched articles describe the interpolation
between levels without naming λ. Recorded as spec
knowledge, as in Episode 96. (3) **Linear mipmap
filtering.** "Texture filtering" also lists a mixed mode —
nearest within levels, linear between them (OpenGL's
"linear mipmap filtering", GL_NEAREST_MIPMAP_LINEAR) —
which the narration's menu implies but never names as a
resident of the middle ground; the menu's middle is
described with the bilinear-with-jump combination instead,
because that is the artifact beat 1 opens on. The mixed
mode is recorded here for production's chip list.
(4) **Practice note.** Beat 3's closing claim — that game
quality menus long presented bilinear-for-speed versus
trilinear-for-quality as the texture-filtering choice —
is universal period practice rather than a claim in the
fetched articles; recorded here as practice, for the
owner's ear, as with Episode 94's pixel-art note.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 73 to Episode 86; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 86 to Episode 88; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 88 to Episode 97; in-text references updated by topic. No teaching content, facts or hedges changed.
