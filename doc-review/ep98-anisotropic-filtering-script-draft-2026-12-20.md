# Episode 98 — What is Anisotropic Filtering? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 for the Filtering section (Episodes 94–98), commissioned
the same day the section was scoped
(filtering-section-plan-2026-12-20.md).

Placement: Episode 98, closing the Filtering section. It
follows Episode 97 (What is Trilinear Filtering?) — whose
final beat isolated the square-footprint assumption this
episode removes — and it is the last word on texture
sampling before the series changes subject entirely
(Anti-Aliasing, Episodes 99–103, follows by position; its
content is neither taught nor promised here beyond the one
closing gesture the section allows itself).

Continuity: the episode is the section's argument completed:
point sampling, bilinear, mipmapping and trilinear each
appear in the closing recap in one line each, in the form
the section taught them. The floor / road / runway surface
that Episodes 96 and 88 used as their test case returns as
this episode's home ground. The closing line is the
section's single permitted forward gesture, verbatim in
spirit: sampling a texture is only half the aliasing story.
It names no technique and promises no episode.

Spoken-text rules applied: plain speakable narration, series
tone. Numbers are written the way the narrator says them
("two to one", "sixteen to one", "a hundred twenty-eight").
"Isotropic" and "anisotropic" are spoken as ordinary words —
the same in all directions, not the same — and the narration
defines them on first use, as the sources do. Narration as
drafted: 797 words, ≈5:22 at the series' measured pace.
Beat headers below are planning aids for this draft only —
they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Anisotropic filtering" (fetched Dec 20,
2026) — a solid standalone article — with "Texture
filtering", § Anisotropic filtering, and the "Mipmap"
article's anisotropic section as seconds. Every hard number
is traced in the Draft facts, including the one figure (the
16× ceiling) that comes from the API specifications rather
than the article.

## Beat 1 — The Floor, One Last Time (clip: beat1.mp4)
"Stand on a runway, a highway, a tiled floor, and look along it. Near your feet the texture is enormous; at the horizon it is crushed into a handful of pixels. In texture space, one screen pixel out there covers a footprint like a stretched shadow: short across, enormously long along the view. The texture is minified hard in one direction and hardly at all in the other. Everything in this section so far filters isotropically — equally in all directions, out of square maps — and on this surface the square is simply the wrong shape. Choose the mip level for the long direction, and the markings across the road blur into soup. Choose it for the short direction, and the road's surface shimmers, under-averaged along its length. Roads and runways are where texture filtering goes to be judged, and the square filters fail there in both directions at once. The word for the situation turns out to be the word for the cure: anisotropy — direction matters. A footprint ten times longer than it is wide is not a smaller square problem. It is a different shape of problem."

## Beat 2 — Probing the Footprint (clip: beat2.mp4)
"Anisotropic filtering — not the same in all directions; the name is the definition — answers by sampling the footprint itself. Instead of one lookup at one level, the hardware lays a row of samples, probes, along the footprint's long axis, following the orientation the surface presents. Each probe is itself a filtered mip sample — typically the trilinear sample of the last episode — and the pixel's color is assembled from all of them. That assembly has a name: footprint assembly, the building of a filter result from probes that fill the pixel's projected shape in texture space. The detail across the road survives, because along the direction that still has detail the probes sit at a fine level. The shimmer dies, because along the crushed direction the probes together average many texels — the averaging minification always wanted, finally aimed along the axis that needs it. The filter, at last, has the same shape as the thing it filters. Nor must the row run along the texture's own axes: tip the surface diagonally and the probes tip with it, following the footprint rather than the grid."

## Beat 3 — The Ratio Dial (clip: beat3.mp4)
"How stretched a footprint the hardware will chase is a setting, quoted as a ratio: two to one, four to one, eight to one, sixteen to one. The number is the maximum elongation the filter handles — a four to one setting keeps sharpening surfaces twice as oblique as two to one can manage. Sixteen to one is where the dial stops on consumer hardware, the ceiling the graphics A P Is expose. The returns diminish in both directions. Only a minority of pixels — the distant, grazing ones, often under a tenth of the frame — are stretched enough to need the high ratios at all, so each doubling of the setting visibly sharpens fewer pixels than the last. And the bill is real: at sixteen to one, with trilinear probes, a single pixel can cost a hundred twenty-eight texel reads. Anisotropic filtering is a bandwidth feature wearing a quality feature's clothes — softened in practice by caches, by texture compression, and by the plain fact that up close, under magnification, no surface needs it at all. It is also the rare setting players are advised to force on globally, in the driver, for everything at once: the cost lands on bandwidth the hardware has to spare, and the benefit lands exactly where the eye is already looking — down the road."

## Beat 4 — Five Answers to One Question (clip: beat4.mp4)
"That is the set. Point sampling takes the nearest texel, and accepts blocks up close and shimmer far away. Bilinear averages the four texels around the point, and smooths the close-up. Mipmapping pre-averages the whole texture into a pyramid, so every distance has a level waiting for it. Trilinear blends between the levels, and erases the seam. And anisotropic filtering abandons the square, and samples the footprint the pixel truly covers, out to sixteen to one. Five filters, one question, asked at five levels of honesty: which texels does this pixel stand for, and in what proportion? Between them they cover the texture's whole life — magnified, minified, blended between levels, and stretched — and every sampler setting in every graphics A P I is a point in the space those five answers map. None of the five is the best filter; each is the best answer at one combination of distance, angle and budget, which is why all five survive on the menu. The technique has been a standard, user-adjustable setting on graphics cards since the late nineteen nineties, which is its own verdict. But sampling a texture is only half the aliasing story."

---

Draft facts, for the record: Wikipedia base —
"Anisotropic filtering" (a technique that improves the
appearance of textures on surfaces viewed at sharp angles,
sharper and more detailed by reducing blur and aliasing;
applies different amounts of filtering in different
directions, unlike bilinear and trilinear, which filter
equally in all directions; a standard feature in most
graphics cards since the late 1990s, now commonly used in
games with user-adjustable settings — beat 4's closing
history line). Claims and their anchors:

- The isotropic failure (beat 1): "Anisotropic filtering",
  Comparison section — in traditional isotropic mipmapping
  each level halves resolution on each axis simultaneously,
  so at an oblique angle "when sampling to avoid aliasing
  on a high-frequency axis, the other texture axes will be
  similarly downsampled and therefore potentially blurred";
  "Texture filtering", § Anisotropic filtering — when a
  surface is at a high angle "the fill area for a texture
  will not be approximately square. Consider the common case
  of a floor in a game: the fill area is far wider than it
  is tall… The result is blurriness and/or shimmering,
  depending on how the fit is chosen" — beat 1's two
  failures, in the sources' own terms.
- Probes and footprint assembly (beat 2): Implementation
  section — in graphics hardware "several probes (texel
  samples) of the texture around the center point are taken
  on a sample pattern mapped according to the projected
  shape of the texture at that pixel"; "each anisotropic
  filtering probe is often in itself a filtered mipmap
  sample" (the narration's "typically the trilinear
  sample"); "the method of building a texture filter
  result from multiple probes filling a projected pixel
  sampling into texture space is referred to as 'footprint
  assembly'".
- The ratio and its returns (beat 3): Degree of anisotropy
  section — the degree "refers to the maximum ratio of
  anisotropy supported"; "4:1 anisotropic filtering will
  continue to sharpen more oblique textures beyond the
  range sharpened by 2:1"; "in highly oblique texturing
  situations, a 4:1 filter will be twice as sharp as a 2:1
  filter"; diminishing returns as the ratio doubles, with
  "only a relatively few highly oblique pixels, mostly on
  more distant geometry" affected; Performance section and
  its cited Tech Report source — highly anisotropic pixel
  fill "generally under 10%" of the frame (beat 3's "often
  under a tenth"), and "texture magnification filters (as a
  general rule) require no anisotropic filtering" (beat 3's
  closing clause).
- The 128-read worst case (beat 3): Implementation —
  "Sixteen trilinear anisotropic samples might require 128
  samples from the stored texture, as trilinear mipmap
  filtering needs to take four samples for each of the two
  mipmaps and then anisotropic sampling (at 16-tap) needs
  to take sixteen of these trilinear filtered probes"
  (16 probes × 2 levels × 4 texels = 128) — spoken as
  "a hundred twenty-eight texel reads", the article's
  arithmetic exactly.

Disagreements and loose ends, flagged rather than resolved:
(1) **The 16× ceiling is not the article's number.** The
article says hardware sets "an upper bound on this ratio"
and applications adjust "up to the threshold", without
naming it. The narration's "sixteen to one… the ceiling
the graphics A P Is expose" traces to the specifications:
Direct3D caps MaxAnisotropy at 16, and 16× is the maximum
anisotropy commonly reported through OpenGL's
EXT_texture_filter_anisotropic — vendor/spec knowledge,
flagged here because it is the one hard number in the
episode the Wikipedia base does not itself state. (2)
**Ripmaps.** The "Anisotropic filtering" article's
illustrative storage scheme — non-square downsampled
copies such as 256×128 — is explicitly disowned in its
own caption text: "Mipmapping and its associated
axis-alignment constraints mean it is suboptimal for true
anisotropic filtering and is used here for illustrative
purposes only." The narration therefore follows the
article's Implementation account (on-the-fly probes and
footprint assembly) and never suggests hardware stores
rectangular mip chains. (3) **Summed-area tables** (Crow
1984), the article's named earlier software method for
anisotropic summation, are withheld from the narration —
a different section of this series owns table-driven
filtering's cousins, and the beat has no room; recorded
here so the omission is a decision, not an oversight.
(4) **"A pixel is not a little square."** The Texture
filtering article's anisotropic section footnotes Alvy
Ray Smith's 1995 memo of that name against the footprint
model this episode uses. The narration's footprint is the
projected-square approximation the hardware implements;
the deeper point (a pixel is a sample, not an area) is
Episode 99's to make if it wants it, and is not
front-run here. (5) **Practice note.** Beat 3's closing
claim — that anisotropic filtering is commonly forced on
globally through driver control panels — is standard
enthusiast practice rather than a claim in the fetched
article (which supports only that the ratio is adjustable
"through driver and software settings"); recorded here as
practice, for the owner's ear.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 74 to Episode 87; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 87 to Episode 89; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 89 to Episode 98; in-text references updated by topic. No teaching content, facts or hedges changed.
