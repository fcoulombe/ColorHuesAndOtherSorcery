# Light and Perception Section — Full Fact Check

**Series:** Color, Hues, And Other Sorcery (CHAOS) · **Section:** Light and Perception, Ep30–41 (168-episode order)
**Audit date:** Dec 27, 2026 · **Commissioned by:** François ("run a fact check on all its content")
**Method:** every checkable factual claim in each episode's current narration (script.md as of Dec 27, 2026, including today's re-records) plus on-screen factual text (chips, readouts, labels recorded in source.md / make_clips.py) was extracted and verified against primary or authoritative sources, cited per claim. Verdicts: CORRECT / IMPRECISE (right idea, wrong precision or wording that misleads) / WRONG. Every non-CORRECT claim carries a verbatim quote, the correct fact with its source, and a proposed minimal corrected line — **proposals only; no narration was changed by this audit.**

## Totals — 278 claims

| Verdict | Count |
|---|---|
| CORRECT | 227 |
| IMPRECISE | 46 |
| WRONG | 5 |

## Per-episode tallies

| Ep | Episode | Claims | Correct | Imprecise | Wrong |
|---|---|---|---|---|---|
| 30 | What is Light and Perception? | 32 | 26 | 6 | 0 |
| 31 | What is Reflection? | 20 | 17 | 2 | 1 |
| 32 | What is the Fresnel Effect? | 26 | 19 | 7 | 0 |
| 33 | What is Refraction: Snell's Law? | 26 | 22 | 3 | 1 |
| 34 | What is Refraction: Dispersion and Critical Angle? | 20 | 15 | 3 | 2 |
| 35 | What is Diffraction? | 19 | 16 | 3 | 0 |
| 36 | What is Interference? | 20 | 17 | 3 | 0 |
| 37 | What is Iridescence? | 19 | 15 | 4 | 0 |
| 38 | What is Polarization? | 24 | 19 | 4 | 1 |
| 39 | What is Scattering? | 24 | 22 | 2 | 0 |
| 40 | What is Absorption? | 23 | 17 | 6 | 0 |
| 41 | What is a Rainbow? | 25 | 22 | 3 | 0 |
| **Total** | | **278** | **227** | **46** | **5** |

## The 5 WRONG claims (full detail in the episode sections below)

1. **Ep31 Reflection** — "That missing share is the object's color." Inverted: the object's color is the share that comes back out; the missing (absorbed) share is roughly its complement. The episode's own next line states it correctly, so the episode contradicts itself within two sentences.
2. **Ep33 Refraction** — "A pool floor is never as deep as it looks." Reversed: refraction makes the floor look *shallower*; the real floor is deeper than it looks (the episode's own figures: 2 m real presents as ~1.5 m). The same reversed wording also appears as an on-screen heading in the episode's scene code. Proposed: "A pool floor is always deeper than it looks."
3. **Ep34 Dispersion and Critical Angle** — "An optical fiber is a glass thread whose walls light can never escape, bouncing it around bends for kilometers." Reflection happens at the core–cladding boundary, not the outer walls, and light *does* escape — a too-steep entry or a too-sharp bend drops the incidence below the critical angle (bend loss). ("For kilometers" itself is fine: ~0.2 dB/km.)
4. **Ep34 Dispersion and Critical Angle** — "The prisms inside binoculars fold the light path with faces set past the critical angle, replacing mirrors outright." True for Porro and Abbe–Koenig prisms, false for Schmidt–Pechan/Uppendahl roof prisms — the dominant modern roof design — where one face is struck below the critical angle and requires a mirror coating.
5. **Ep38 Polarization** — "The shine off a lake, a wet road, a showroom window is not just bright light; it is organized light, its swings lying flat." Reflection polarizes light parallel to the *surface*; a showroom window is vertical, so its glare is polarized in the vertical plane, not lying flat. Proposed fix: drop "a showroom window" from the sentence.

## Headline verifications that PASSED

- **Ep33:** Snell worked example 45.0° into crown glass n=1.52 → 27.7°; index ladder 1.00 / 1.33 / 1.52 / 1.62 / 2.42; speed readouts 1.00c / 0.75c / 0.66c / 0.62c / 0.41c = 1/n; apparent depth 2 m → 1.5 m.
- **Ep34:** critical angles recomputed via arcsin(1/n) — glass ~42°, water ~49°, diamond 24.4° — all as narrated; Airy-adjacent figures n/a here, see Ep35.
- **Ep35:** the Airy "about 84%" figure (83.8% encircled energy) stands.
- **Ep37:** the new owner-approved both-flip sentence STANDS — for air (1.00) → MgF₂ (1.38) → glass (1.52), both reflections flip, the flips cancel out of the comparison, and the quarter-wave round trip (λ/2 of optical path) leaves the reflections opposed. OpenStax's own coating example uses exactly this stack.
- **Ep39:** Rayleigh ≈1/10-wavelength threshold, λ⁻⁴ law, blue scattered ≈5.9× red; Mie droplet ~10 µm vs light's fraction of a µm.
- **Ep40:** Beer–Lambert halving/exponential wording and the Bouguer 1729 attribution stand.
- **Ep41:** primary bow 42° red / 40° violet, secondary ~51° with reversed order and red innermost, Alexander's dark band mechanism, full-circle bow from altitude — all as narrated.

## Notes and scope observations

- Ep32's on-screen "100%" marker sits at the 88.7° point of its Fresnel curve, where reflectance is actually 87.7% — detailed in the Ep32 section below.
- Ep38 beat 3 spells "dialled" (British) in script.md and panels.py — a spelling-rule slip, not a factual claim; flagged by the auditor as an observation.
- Ep38's "Episode Seventy-Two" Fresnel citation was excluded from the tally per the owner's documented veto (known owner-accepted inaccuracy).
- The Ep34 doublet production numbers (BK7/SF10 focal spreads) appear nowhere in narration, source.md, or on screen, so there was nothing in-episode to verify them against.
- One Ep40 finding (A23) is panel-only: the subtitle panels carry a few lines the condensed script.md omits.

---

---

# Fact-Check — Ep30 "What is Light and Perception?" and Ep31 "What is Reflection?"

Audit date: 2026-12-27. Scope: ONLY these two episodes (Light and Perception section).
Files read in full: `episodes/light-perception/script.md`, `episodes/light-perception/source.md`,
`episodes/reflection/script.md`, `episodes/reflection/source.md`. Because these folders'
source.md files carry fact anchors rather than a chip/readout log, on-screen text was also
checked where it carries numbers or labels with factual content (`make_clips.py` overlays for
both episodes; `panels.py` carries captions only and adds no factual claims).

Method: every checkable factual claim in the narration (numbers, angles, percentages, named
laws/effects, historical attributions, mechanisms, anatomy/physiology) was extracted and
verified against primary or authoritative sources (CIE-based cone fundamentals, Webvision /
NCBI Bookshelf, SPIE, university open textbooks, peer-reviewed reviews). Verdicts:
CORRECT / IMPRECISE (right idea, wrong precision or wording that misleads) / WRONG.
All corrected lines below are PROPOSALS only — no script was edited.

## Scope notes (read first)

- **No rod/cone counts and no LMS peak wavelengths appear in the Ep30 script.** The audit
  brief anticipated them; they are simply not there — the narration gives no receptor counts
  (~120M rods / ~6–7M cones are never stated) and no peak numbers. The only peak-adjacent
  content is the "red end / greens / blues" labeling of L/M/S, checked as claim E30-12.
- Ep30's file header still says "Episode 34" (pre-split numbering artifact in the file's own
  remarks; sections.json is authoritative). Not a narration claim; not counted.
- Ep31's source.md carries Fresnel figures that are NOT spoken in Ep31 (they moved to Ep32,
  Fresnel Effect, in the Dec 26 split). They were verified anyway as a source-file claim
  (E31-20) and are correct.
- Ep30's source.md quotes a frequency range (750–420 THz) that is not narrated; it is
  consistent with 400–700 nm (c/λ ≈ 749 THz at 400 nm, ≈ 428 THz at 700 nm). Not counted.

## Source key

- [S1] Webvision, "The Perception of Color," NCBI Bookshelf —
  https://www.ncbi.nlm.nih.gov/books/NBK11538/
- [S2] Sharpe, Stockman, Jägle & Nathans, "Opsin genes, cone photopigments, color vision,
  and color blindness" (cone pigment λmax values) —
  https://www.allpsych.uni-giessen.de/karl/colbook/sharpe.pdf
- [S3] "Scotopic vision," Wikipedia (rhodopsin ~498 nm; univariance; rod-only low-light
  vision) — https://en.wikipedia.org/wiki/Scotopic_vision
- [S4] Lucas et al. / Bailes & Lucas, melanopsin/ipRGC reviews, PMC —
  https://pmc.ncbi.nlm.nih.gov/articles/PMC3265846/ and
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6651433/
- [S5] "Light," Wikipedia (visible light usually defined as 400–700 nm, 750–420 THz,
  infrared/ultraviolet adjacency) — https://en.m.wikipedia.org/wiki/Light
- [S6] "Black-body radiation," Wikipedia (idealized opaque, non-reflective body; spectrum
  depends only on temperature) — https://en.wikipedia.org/wiki/Blackbody_radiation
- [S7] SPIE Optipedia, "Color Temperature and CCT," Field Guide to Illumination —
  https://www.spie.org/publications/spie-publication-resources/optipedia-free-optics-information/fg11_p14_color_temperature_and_cct
- [S8] "Color temperature," Wikipedia (definition; candle flame 1,850 K table) —
  https://en.wikipedia.org/wiki/Colour_temperature
- [S9] Standard photography color-temperature charts (candle ~1,900 K, studio tungsten
  3,200 K, daylight/D65 6,500 K, blue/north sky 10,000 K) —
  https://keyandfill.pics/creative-lighting/what-are-the-sources-of-light-in-photography/
  and TAOS Colorimetry Tutorial table —
  https://www.mouser.ca/pdfDocs/TAOSColorimetryTutorial.pdf
- [S10] Nundy, Shimpi & Purves, "The relationship between luminance and brightness,"
  Journal of Vision 2001 (doubling luminance does not double brightness; Stevens/Weber–
  Fechner compression), via Duke Scholars — https://scholars.duke.edu/publication/794323
- [S11] "CIE 1931 color space," Wikipedia (pure spectral colors imply negative values for
  at least one RGB primary; chromaticity outside the primary triangle) —
  https://en.wikipedia.org/w/index.php?title=CIE_1931_color_space&oldid=1242811504
- [S12] Colorimetry explainer, Computer Vision Online (some colors cannot be matched by
  any given three primaries — outside their gamut; amounts must be positive) —
  https://computervisiononline.com/explains/colorimetry/
- [S13] Michigan State University open textbook, "The Law of Reflection" (θr = θi from the
  normal; specular vs diffuse; law holds locally on rough surfaces) —
  https://openbooks.lib.msu.edu/collegephysics2/chapter/the-law-of-reflection-2/
- [S14] "Lambert's cosine law," Wikipedia (radiant intensity ∝ cos θ; radiance constant
  from all viewing angles) — https://en.wikipedia.org/wiki/Lambert%27s_cosine_law
- [S15] "Lambertian reflectance," Wikipedia (named for Johann Heinrich Lambert,
  Photometria, 1760; apparent brightness same from all angles) —
  https://en.wikipedia.org/wiki/Lambertian_reflectance
- [S16] RP Photonics, "Lambertian Emitters and Scatterers" (radiance independent of
  observation angle while radiant intensity follows cos θ) —
  https://www.rp-photonics.com/lambertian_emitters_and_scatterers.html
- [S17] "Diffuse reflection," Wikipedia (mechanism: scattering centers beneath the surface
  of non-metals; metals do not allow light to enter; diffuse reflection is the primary
  mechanism by which non-emitting objects are seen) —
  https://en.wikipedia.org/wiki/Diffuse_interreflection
- [S18] Trettel, "Materials — Shader Programming" course notes (dielectrics: light enters,
  scatters off pigment particles/fibers, partially absorbed; surviving wavelengths are the
  surface color; metals absorb transmitted light, no diffuse term) —
  https://shaders.stevejtrettel.site/notes/3d/06-materials/notes/
- [S19] Fermilab QuarkNet, "Least Time Principle and Geometric Optics" (Euclid c. 300 BCE;
  Hero's Catoptrics; Ptolemy's equal-angles measurements) —
  https://quarknet.org/sites/default/files/content/report/file/2024-11/Least%20Time.pdf
- [S20] Episode source.md's own cited references: "Visual system"
  (https://en.wikipedia.org/wiki/Visual_system — optical system = cornea and lens, neural
  system = retina and visual cortex; rods responsible for scotopic vision, motion detection
  and peripheral awareness), "Cone cell" (https://en.wikipedia.org/wiki/Cone_cell),
  "Photoreceptor cell" (https://en.wikipedia.org/wiki/Photoreceptor_cell),
  "Contrast (vision)" (https://en.wikipedia.org/wiki/Contrast_(vision) — contrast
  definition; vision more sensitive to relative than absolute luminance).

---

# Episode 30 — "What is Light and Perception?" (light-perception)

**Total claims checked: 32 — CORRECT: 26 · IMPRECISE: 6 · WRONG: 0**

## Non-CORRECT claims (full detail)

### E30-4 — IMPRECISE — "two kinds of photoreceptors" (Beat 2)
- Verbatim: "Inside the retina sit two kinds of photoreceptors."
- Correct fact: Rods and cones are the two image-forming photoreceptor classes, but the
  mammalian retina has a third class of photoreceptors: intrinsically photosensitive retinal
  ganglion cells (ipRGCs), which express melanopsin (peak ~480 nm) and drive mainly
  non-image-forming functions (circadian entrainment, pupil reflex), with some contribution
  to vision. [S4]
- Proposed line: "Inside the retina sit the two kinds of photoreceptors that build your
  picture of the world: rods and cones."

### E30-12 — IMPRECISE — L cones as "the red end" (Beat 3)
- Verbatim: "L cones respond to long wavelengths, the red end. M cones to medium
  wavelengths, the greens. S cones to short wavelengths, the blues."
- Correct fact: The L/M/S split by wavelength is right, and L cones do cover the long-wave
  end, but no cone peaks at "its" color name: on the Stockman–Sharpe cone fundamentals the
  peaks are L ≈ 570 nm, M ≈ 543 nm, S ≈ 442 nm (pigment λmax ≈ 558 / 530 / 420 nm). The L
  peak sits in the yellow-green, not the red; the S peak is blue-violet. "Red/green/blue
  cones" is shorthand that misleads about where each type is most sensitive. [S1][S2]
- Proposed line: "L cones respond to long wavelengths — they peak in the yellow-green and
  reach into the red end. M cones to medium wavelengths, the greens. S cones to short
  wavelengths, the blues."

### E30-17 — IMPRECISE — RGB can dial in "almost any LMS response you want" (Beat 4)
- Verbatim: "What R G B gives you is control: mix the three primaries, and you can dial in
  almost any L M S response you want."
- Correct fact: Three real primaries can only produce LMS responses inside their gamut.
  Pure spectral colors (and many saturated real colors) fall outside any RGB primary
  triangle and would need a negative amount of one primary — impossible with real light.
  A large share of visible colors is unreachable by a given RGB set; "almost any" overstates
  the coverage materially. [S11][S12]
- Proposed line: "What R G B gives you is control: mix the three primaries, and you can
  dial in a wide range of L M S responses — though not all of them: the most saturated
  colors sit outside any real set of primaries."

### E30-25 — IMPRECISE — color temperature as an exact black-body match (Beat 6)
- Verbatim: "Match a light to the black body whose glow looks the same, and that
  temperature, in kelvin, is its color temperature."
- Correct fact: Strictly, color temperature is the temperature of the Planckian radiator
  whose chromaticity matches the source; most real sources do not sit exactly on the
  Planckian locus, so what is actually assigned is the correlated color temperature (CCT) —
  the temperature of the black body whose color is closest to the source's. The narration's
  "looks the same" quietly assumes an exact match that usually does not exist. [S7][S8]
- Proposed line: "Match a light to the black body whose glow looks the same — or closest
  to it — and that temperature, in kelvin, is its color temperature."

### E30-29 — IMPRECISE — "Double the light… the scene looks almost unchanged" (Beat 7)
- Verbatim: "Double the light in a room, and the scene looks almost unchanged."
- Correct fact: What stays stable under changing illumination is lightness — the relative
  pattern of surface brightnesses (lightness constancy), which is what the beat's ratio
  point needs. Brightness itself does rise when light doubles, just compressed: perceived
  brightness follows a power law (Stevens exponent ≈ 0.33–0.5), so doubling luminance
  raises perceived brightness by roughly a quarter to two-fifths — clearly noticeable, not
  "almost unchanged." [S10]
- Proposed line: "Double the light in a room, and the scene's pattern holds: every surface
  keeps its brightness relative to its neighbors, even though everything is getting more
  light."

### E30-32 — IMPRECISE (on-screen) — Beat 4 graphic copies LMS values into RGB bars
- On-screen: the orange swatch's illustrative cone responses (L 0.92, M 0.62, S 0.18) are
  redrawn unchanged as the R, G and B bar heights under the line "→ Maps to R G B"
  (make_clips.py beat 4 reuses the same three values for both triples).
- Correct fact: An LMS triple does not map to an RGB triple with the same numbers. RGB
  values are computed from LMS through a color-space transform and generally differ; and
  some LMS triples have no valid (all-positive, in-range) RGB at all (see E30-17). As drawn,
  the graphic asserts the exact one-to-one, equal-value mapping the beat's narration
  explicitly denies ("no primary talks to a single cone type"). The LMS dial values
  themselves are illustrative, not measured cone responses, which is fine — the problem is
  only the identical copy into RGB.
- Proposed fix (graphic, PROPOSAL only): change the overlay line to "→ a different triple:
  R G B" and give the RGB bars visibly different heights (the transform's actual output for
  that swatch), so the visual agrees with the narration.

## CORRECT claims (compact)

- E30-1 — Visual system detects, transduces and interprets light to build a mental model of
  the environment. [S20 Visual system]
- E30-2 — Optical half = cornea + lens; gathers and focuses light. [S20 Visual system]
- E30-3 — Neural half = retina + visual cortex; detects, converts and interprets the light.
  [S20 Visual system]
- E30-5 — Rods run scotopic vision: low light and night. [S3][S20]
- E30-6 — Rods are extremely sensitive (a rod can respond to a single photon; heavy pooling
  trades acuity for sensitivity). [S3]
- E30-7 — Rods pick up motion and cover peripheral awareness (rods dominate the periphery
  and are absent from the fovea; the episode's source assigns motion detection and
  peripheral awareness to rods). [S20 Visual system][S3]
- E30-8 — Rods report brightness only; rod vision has no color (one pigment, rhodopsin,
  peak ≈ 498 nm; a single receptor class cannot separate wavelength from intensity —
  univariance). [S3]
- E30-9 — Cones run photopic vision: bright light. [S20 Cone cell]
- E30-10 — Cones give high spatial acuity and sharp detail. [S20 Cone cell]
- E30-11 — Three cone types split by wavelength sensitivity: L (long), M (medium),
  S (short). [S1][S2]
- E30-13 — Three overlapping cone channels = trichromacy, the basis of human color vision.
  [S1]
- E30-14 — Every color seen arrives as three numbers: the L, M and S cone responses (the
  LMS representation). [S1]
- E30-15 — L and M cone sensitivities overlap heavily (peaks only ~25–27 nm apart:
  ≈ 570 vs ≈ 543 nm). [S1][S2]
- E30-16 — No RGB primary talks to a single cone type; there is no one-cone-per-channel
  mapping (every primary excites more than one cone class because the curves overlap).
  [S11][S12]
- E30-18 — LMS is the visual system's input color space (cone-response space at the head
  of the pipeline). [S1]
- E30-19 — Visible light is electromagnetic radiation the human eye can perceive. [S5]
- E30-20 — Visible wavelengths run from about 400 to about 700 nanometers ("about" covers
  the definitional spread, 380–780 nm in broader definitions). [S5]
- E30-21 — Infrared sits on the long side: longer wavelengths, lower frequencies. [S5]
- E30-22 — Ultraviolet sits on the short side: shorter wavelengths, higher frequencies. [S5]
- E30-23 — A black body is an idealized opaque, non-reflective body. [S6]
- E30-24 — A heated black body's glow color depends only on its temperature (Planck
  spectrum is a function of temperature alone). [S6]
- E30-26 — Heating a black body further shifts its glow from red, through white, toward
  blue (the Planckian locus runs red → orange → yellow → white → blue-white; the narration
  compresses the middle steps). [S6][S8]
- E30-27 — Contrast is the difference in luminance or color that makes an object
  distinguishable from its background. [S20 Contrast (vision)]
- E30-28 — Vision is far more sensitive to relative differences than to absolute luminance.
  [S20 Contrast (vision)]
- E30-30 — Appearance stays fairly stable through large illumination changes because the
  system weights ratios (Weber-style relative coding plus adaptation). [S20][S10]
- E30-31 (on-screen) — Beat 6 color-temperature chart: Candle 1,900 K · Tungsten 3,200 K ·
  Daylight 6,500 K · Blue sky 10,000 K. All four are the standard chart values (candle
  flame 1,850–1,900 K; 3,200 K is studio tungsten; 6,500 K is daylight/D65; clear blue /
  north sky ≈ 10,000 K). [S8][S9]

---

# Episode 31 — "What is Reflection?" (reflection)

**Total claims checked: 20 — CORRECT: 17 · IMPRECISE: 2 · WRONG: 1**

## Non-CORRECT claims (full detail)

### E31-1 — IMPRECISE — "Every photograph begins with a bounce" (Beat 1)
- Verbatim: "Every photograph begins with a bounce. Before light reaches a lens, before it
  reaches your eye, it has struck a surface and come back off it — that return is
  reflection, and it is how the world becomes visible at all."
- Correct fact: True for ordinary non-emitting objects and scenes — diffuse reflection is
  the primary mechanism by which they are seen. But the universal fails for light sources
  themselves: the sun, a flame, an LED, a lightning bolt, or a screen are photographed and
  seen by light they emit directly, with no bounce. "Every" and "at all" overstate a claim
  that is otherwise the episode's correct premise. [S17]
- Proposed line: "Nearly every photograph begins with a bounce. Before light from a scene
  reaches a lens, before it reaches your eye, it has usually struck a surface and come back
  off it — that return is reflection, and it is how most of the world becomes visible."

### E31-14 — WRONG — "That missing share is the object's color" (Beat 2)
- Verbatim: "On its wander inside the material, the light is partly absorbed, and not
  evenly: the wavelengths the material drinks stay missing from what comes back out. That
  missing share is the object's color."
- Correct fact: The sentence inverts the mechanism it just described. The object's color is
  the share that comes back out — the surviving, reflected spectrum. The absorbed ("missing")
  share is what was removed, and it is roughly the complement of the color seen: a red book
  absorbs most green and blue, and its color is the red that returns — which is exactly what
  the very next narration line says ("sends back the red part of the light and keeps the
  rest"), so the episode contradicts itself within two sentences. Absorption determines the
  color; it is not itself the color. [S17][S18]
- Proposed line: "That missing share decides the object's color: the color you see is the
  share that makes it back out."

### E31-16 — IMPRECISE — Lambertian surfaces "spread this light perfectly evenly in all directions" (Beat 2)
- Verbatim: "The simplest surfaces spread this light perfectly evenly in all directions —
  the matte ideal named for Lambert —"
- Correct fact: The attribution is right (Johann Heinrich Lambert, Photometria, 1760), and
  "named for Lambert" is correct. But a Lambertian surface does not send equal light in
  every direction: the quantity that is constant is its radiance, so it looks equally bright
  from any viewing angle. The radiant intensity actually sent in a direction follows
  Lambert's cosine law — strongest along the normal and falling to zero at grazing — with
  the shrinking projected area exactly compensating, which is why the brightness looks
  even. "Spread perfectly evenly in all directions" states the one quantity (intensity per
  direction) that is not even. (The beat's on-screen fan of equal-length rays over the
  hemisphere repeats the same simplification visually.) [S14][S15][S16]
- Proposed line: "The simplest surfaces look equally bright from every direction — the
  matte ideal named for Lambert: the light they send thins out with angle by his cosine
  law, in step with the surface's shrinking face, so the brightness never changes."

## CORRECT claims (compact)

- E31-2 — The law of reflection is one of the oldest rules in optics (stated in the
  Euclidean tradition, c. 300 BCE; Hero's Catoptrics and Ptolemy's measurements follow).
  [S19]
- E31-3 — Law of reflection: the angle at which light arrives equals the angle at which it
  leaves (θi = θr). [S13]
- E31-4 — Both angles are measured from the normal, the line standing square (perpendicular)
  to the surface at the point of impact. [S13]
- E31-5 — Worked example: arrive at 30°, leave at 30°, on the other side of the normal
  (also the on-screen diagram's two 30° labels). [S13]
- E31-6 — Incident ray, reflected ray and normal all lie in one plane (coplanarity is part
  of the law). [S13]
- E31-7 — "That is the whole law, and it never breaks" — within geometric optics the law
  holds at every reflection, including locally at each microfacet of a rough surface. [S13]
- E31-8 — What varies between surfaces is how tidy the bounce is, not the angle law. [S13]
- E31-9 — A surface smooth at the scale of light itself gives specular reflection: rays keep
  the law in formation and the reflected light preserves the picture it arrived with. [S13]
- E31-10 — Specular examples: the mirror, the still pond, the polished hood of a car.
  [S13]
- E31-11 — Specular reflection is the only kind of reflection that can form an image;
  diffuse reflection forms none. [S13][S17]
- E31-12 — Most surfaces are not smooth at the wavelength scale, and most of what we see
  arrives by diffuse reflection. [S13][S17]
- E31-13 — On a non-metal, some light slips just under the surface, scatters among the
  microscopic grains and fibers inside the material, and climbs back out in a random
  direction (subsurface scattering is the general mechanism of diffuse reflection from
  solids; metals are the exception — they do not let light in). [S17][S18]
- E31-15 — On the wander inside, light is partly absorbed, unevenly across wavelengths; the
  absorbed wavelengths stay missing from what comes back out. [S17][S18]
- E31-17 — A red book is red because its diffuse bounce sends back the red part of the
  light and keeps the rest (selective absorption leaves the red to escape). [S18]
- E31-18 — The matte ideal is named for Lambert (Johann Heinrich Lambert, Photometria,
  1760). [S15] (The "perfectly evenly" wording is the E31-16 issue, counted there.)
- E31-19 — Nearly everything ordinarily looked at — faces, pages, walls — is visible by
  this diffuse bounce (diffuse reflection is the primary mechanism of physical observation
  of non-emitting objects). [S17]
- E31-20 (source.md only, not narrated in Ep31 — carried in the folder for Ep32) — Fresnel
  reflectance at normal incidence R = ((n1 − n2)/(n1 + n2))²: glass n = 1.5 in air →
  (0.5/2.5)² = 4.0%; water n = 1.33 → (0.33/2.33)² ≈ 2.0%; reflectance rises with angle to
  100% at grazing incidence. Arithmetic and physics both check out. [S13-family Fresnel
  relations as recorded in the episode's own source.md, traced to Hecht, Optics, and Born &
  Wolf, Principles of Optics]

---

## Tally summary

| Episode | Claims | CORRECT | IMPRECISE | WRONG |
|---|---|---|---|---|
| Ep30 — What is Light and Perception? | 32 | 26 | 6 | 0 |
| Ep31 — What is Reflection? | 20 | 17 | 2 | 1 |
| **Total** | **52** | **43** | **8** | **1** |

The single WRONG claim: Ep31 Beat 2, "That missing share is the object's color" (E31-14) —
the color is the share that returns, not the absorbed share; the episode's own next line
states it correctly.

---

# Fact-check — Light and Perception: Ep32 (Fresnel Effect) and Ep33 (Refraction: Snell's Law)

Auditor scope: ONLY Ep32 `episodes/fresnel-effect/` and Ep33 `episodes/refraction/`.
Sources read in full: each episode's `script.md` and `source.md`, plus the on-screen
text layer (`panels.py` display strings and `make_clips.py` chips, readouts, axis
labels and curve/marker geometry), because `source.md` anchors facts but the chips
and readouts live in the clip code.

Method: every checkable claim extracted; numbers recomputed independently
(Fresnel normal-incidence formula, full unpolarized Fresnel curve, Snell's law,
1/n speed ratios, apparent depth) and checked against authoritative sources
(OpenStax, Johnson & Christy optical constants via refractiveindex.info,
SCHOTT glass data). Verdicts: CORRECT / IMPRECISE (right idea, wrong precision
or wording that misleads) / WRONG. Proposed lines are PROPOSALS only — nothing
in the scripts was edited.

Recomputations performed by the auditor (all match the production's math where noted):

- Fresnel, normal incidence: glass n=1.5 → ((0.5)/(2.5))² = 4.00%; n=1.52 → 4.26%; water n=1.33 → 2.01%; n=1.333 → 2.04%.
- Unpolarized Fresnel curve, n=1.5: 0°→4.0%, 45°→5.0%, 60°→8.9%, 80°→38.8%, 85°→61.3%, 88°→81.9%, **88.7°→87.7%**, 89°→90.4%, 90°→100%. The drawn curve and the opening live readout use the exact equations and are numerically right; the "100%" marker placement is not (see Ep32-S3).
- Snell worked example (on-screen, Ep33 beat 1): air 45.0° into crown glass n=1.52 → asin(sin45°/1.52) = **27.72°** → production's 27.7° is correct.
- Speed ratios 1/n: air 1.000→1.00c, water 1/1.33=0.752→0.75c, crown 1/1.52=0.658→0.66c, flint 1/1.62=0.617→0.62c, diamond 1/2.42=0.413→0.41c. All on-screen ladder readouts correct.
- Ladder interface bends drawn from 34° air incidence (sinθ/n per slab): water 24.9°, crown 21.6°, flint 20.2°, diamond 13.4° — code implements Snell's law with the ratio correctly.
- Apparent depth: 2 m / 1.333 = **1.50 m**. Production's "about 1.5 m" is correct.

---

## Ep32 — "What is the Fresnel Effect?" (episodes/fresnel-effect/script.md)

**Claim count: 26 distinct checkable claims (22 narration, 4 on-screen distinct; on-screen duplicates of narration claims counted once).**
**Tally: CORRECT 19 · IMPRECISE 7 · WRONG 0**

### Non-CORRECT claims — full detail

#### Ep32-6 — IMPRECISE — a window is two surfaces, not one
- Verbatim: "Only four percent of the light bounces off a window or a lens surface head-on; the rest goes through."
- Problem: the 4% figure is per single air–glass surface. The line names "a window" (a pane has two air–glass surfaces) in the same breath as "a lens surface." For a whole uncoated pane, the two surfaces together reflect ≈7.7% (incoherent two-surface sum: R + (1−R)²R/(1−R²) with R=0.04) and transmit ≈92.3%, ignoring absorption — not 4% / 96%. As a per-surface statement it is exact; as a window statement it understates the loss by about half. ("The rest goes through" also silently assumes zero absorption, fine for clear glass, not stated.)
- Correct fact / source: R = ((n₁−n₂)/(n₁+n₂))² = 4% per surface at n=1.5 (OpenStax-derived lecture notes, physics2u PU-206 L09: "for air and crown glass of index about 1.52, R = 0.0426: about 4% **per surface**" — https://physics2u.com/units/PU-206/L09.html); two-surface total ≈8% reflected for a pane (auditor's computation above; consistent with the standard "about 4% off each face, together around 8%" textbook statement).
- Proposed line (proposal only): "Only about four percent of the light bounces off a single glass surface head-on; the rest goes through — and a window, with two surfaces, gives up roughly twice that."

#### Ep32-14 — IMPRECISE — dielectric reflection is not exactly wavelength-neutral
- Verbatim: "When light reflects off the surface of a non-metal — glass, plastic, water, skin — the bounce is even-handed: it returns every wavelength in the same proportion it arrived, so the highlight takes the color of the light, not of the object."
- Problem: stated as exact, it is an approximation. A dielectric's index varies with wavelength (dispersion), so its Fresnel reflectance does too: crown glass reflects ≈4.15% at red (660 nm, n=1.512) vs ≈4.39% at violet (410 nm, n=1.530) — a small but real blue tilt. The PBR convention of treating dielectric F0 as neutral is a model simplification, not a physical identity. The practical conclusion (highlight ≈ light's color) is right; the mechanism wording ("every wavelength in the same proportion") overstates it.
- Correct fact / source: OpenStax University Physics Vol. 3, Table 1.2 (index vs wavelength: crown glass 1.512 red → 1.530 violet), via Physics LibreTexts 10.4 Refraction (https://phys.libretexts.org/Courses/Georgia_State_University/GSU-TM-Physics_II_(2212)/10%3A_Geometrical_Optics/10.04%3A_Refraction); reflectance difference computed by the auditor from the normal-incidence Fresnel formula.
- Proposed line (proposal only): "the bounce is nearly even-handed: it returns almost every wavelength in almost the same proportion it arrived, so the highlight takes the color of the light, not of the object."

#### Ep32-16 — IMPRECISE — light does get inside a metal, a few nanometers
- Verbatim: "In a metal, the incoming light never really gets inside — it is turned back at the surface itself, strongly, at every angle, and unevenly across the spectrum."
- Problem: "never really gets inside" is a useful picture but physically the field penetrates a skin depth (roughly 10–30 nm for visible light in good metals — e.g. ≈13 nm for silver in green light) and whatever is not reflected is absorbed inside that thin layer; that absorption is exactly what makes metal reflection lossy and colored. Nothing crosses a bulk piece, and there is no diffuse return — those parts of the episode's claim are right. Only the "never gets inside / at the surface itself" mechanism is imprecise.
- Correct fact / source: skin-depth treatment of metals — intensity penetration depth δ = λ₀/(4πk), ≈13.2 nm for silver at 550 nm (https://www.bohrium.com/en/sciencepedia/feynman/optics_undergraduate-optical_properties_of_metals_and_the_complex_refractive_index); Kaplan, "Metallic nanolayers," arXiv:1803.02437 — the field "penetrates into the metal to a very shallow skin depth… orders of magnitude lower than the wavelength" (http://export.arxiv.org/pdf/1803.02437).
- Proposed line (proposal only): "In a metal, the incoming light barely gets inside at all — it is turned back within the first few atoms' depth of the surface, strongly, at every angle, and unevenly across the spectrum."

#### Ep32-18 — IMPRECISE — gold's yellows are not reflected "almost completely"
- Verbatim: "Gold turns back the yellows and reds almost completely and swallows much of the blue; copper does the same, shifted redder."
- Problem: the blue and red ends check out (see CORRECT list), but the yellow band does not reach "almost completely." From Johnson & Christy's measured constants, gold's normal-incidence reflectance is ≈79% at 549 nm (green-yellow), climbing steeply through the yellow (≈85–90% near 580–590 nm) to 93% at 617 nm and 96% at 660 nm. Reds qualify as "almost completely"; yellows, at roughly four-fifths to nine-tenths, are overstated by the shared phrase.
- Correct fact / source: Johnson & Christy, "Optical constants of the noble metals," Phys. Rev. B 6, 4370–4379 (1972), tabulated at refractiveindex.info (https://refractiveindex.info/?shelf=main&book=Au&page=Johnson); reflectance computed from those n,k values: 451 nm 41%, 549 nm 79%, 617 nm 93%, 660 nm 96% (table reproduced at https://seethesystems.com/how-surfaces-work/demos/09-gold.html).
- Proposed line (proposal only): "Gold turns back the reds almost completely and most of the yellows, and swallows much of the blue; copper does the same, shifted redder."

#### Ep32-21 — IMPRECISE — aluminum does not reflect "nearly everything" the way silver does
- Verbatim: "Silver and aluminum reflect nearly everything, nearly evenly — which is why the best mirrors are metal, and why they show you the light's color rather than their own."
- Problem: true for silver (≈98–99% across the visible, spectrally flat) but not for aluminum, which reflects ≈88–92% across the visible (≈91.6% at 550 nm) — high and fairly even, but it absorbs roughly a tenth of the light at every bounce, about five times silver's loss. Grouping the two under "nearly everything" overstates aluminum.
- Correct fact / source: mirror-coating data — protected silver ≈96–98% visible, protected aluminum ≈88–92% visible with an interband dip near 800–880 nm (https://www.giaiphotonics.com/silver-vs-gold-vs-aluminum-mirror-coatings/); bare-metal Fresnel values at 550 nm: silver 98.3%, aluminum 91.6% (https://photizon.com/academy/high-reflector-mirrors).
- Proposed line (proposal only): "Silver reflects nearly everything, nearly evenly, and aluminum is not far behind — which is why the best everyday mirrors are metal, and why they show you the light's color rather than their own."

#### Ep32-22 — IMPRECISE — "the best mirrors are metal" needs the broadband qualifier
- Verbatim: (same sentence as Ep32-21) "…which is why the best mirrors are metal…"
- Problem: unqualified, this is beatable: dielectric (Bragg-stack) mirrors reach 99% to >99.9% reflectance — above any metal — within their designed wavelength band and angle. Metal is the best *broadband, any-angle* mirror material (silver highest in the visible), which is what household/telescope mirrors use; it is not the highest-reflectance mirror technology outright.
- Correct fact / source: metallic vs dielectric mirror comparison — metal ≈90–98% over a very wide band; dielectric >99–99.9% only inside a designed stopband at a designed angle (https://www.giaiphotonics.com/metallic-mirror-vs-dielectric-mirror-how-to-choose/).
- Proposed line (proposal only): fold into the Ep32-21 proposal above ("the best everyday mirrors are metal"), or: "Silver and aluminum reflect nearly everything, nearly evenly across the whole visible range at once — which is why everyday mirrors are metal…"

#### Ep32-S3 — IMPRECISE (on-screen) — "100%" marker sits on a point of the curve that is at ≈88%
- Location: `make_clips.py` beat 1 — the cyan dot is placed at x for 88.7° with y = _fresnel_r(88.7), and the text "100%" is drawn beside it.
- Problem: the exact unpolarized Fresnel reflectance for n=1.5 at 88.7° is 87.7% (auditor's computation, same function the code uses). The label reads as the value at that marked point; 100% is reached only in the exact 90° limit, which the curve's endpoint (not the dot) represents. A viewer reading the dot's height against the 0/50/100% axis gets ≈88%, while the label says 100%.
- Correct fact / source: auditor's recomputation of the code's own Fresnel function (Rs/Rp average, n=1.5): R(88°)=81.9%, R(88.7°)=87.7%, R(89°)=90.4%, R(90°)=100%; grazing limit R→1 as θ→90° confirmed by the Fresnel treatment at https://physics2u.com/units/PU-206/L09.html.
- Proposed fix (proposal only): move the "100%" label to the curve's 90° endpoint, or reword the marker text to "→ 100% at grazing". No narration change needed — the spoken "reaches one hundred percent" at a grazing angle is correct as a limit (see CORRECT list).

### CORRECT claims — compact list (Ep32)

1. Law of reflection fixes direction, not amount — law of reflection θi=θr, OpenStax via https://sandboxphysics.com/learn/light-and-imaging/reflection-and-refraction/.
2. Head-on share is small, slant share approaches everything — follows from the Fresnel curve values recomputed above.
3. Bookkeeping is done by the Fresnel equations — standard, Hecht/Born & Wolf lineage noted in source.md.
4. Normal-incidence collapse R = ((n₁−n₂)/(n₁+n₂))², spoken and on-screen chip "R = ((n1 − n2) / (n1 + n2))²" — exact form, https://physics2u.com/units/PU-206/L09.html.
5. Air→glass ≈4% head-on — computed 4.00% (n=1.5) / 4.26% (n=1.52); "about four percent" covers both, per source.md's production rule. On-screen chip "Glass, head-on — About 4% reflected" correct.
6. Air→water ≈2% head-on — computed 2.01–2.04%. On-screen chip "Water, head-on — About 2% reflected" correct.
7. Reflected share climbs slowly at first, then fast, with angle — true for the unpolarized average (4.0% at 0°, 5.0% at 45°, 8.9% at 60°, 38.8% at 80°, 100% at 90°; auditor's computation). (The p-polarized component dips to zero at Brewster's angle en route; the episode's average claim is correct and the split is explicitly deferred to the Brewster episode per source.md.)
8. At a grazing angle the reflection reaches 100% — correct as the θ→90° limit for a smooth dielectric interface of any index contrast; both Rs and Rp → 1 (https://physics2u.com/units/PU-206/L09.html).
9. "Every surface turns into a mirror at a shallow enough angle" — correct for smooth interfaces with an index step, same grazing limit as #8.
10. Wet road ahead mirrors the sky — grazing-angle reflection off the smooth water film; standard consequence of #8.
11. Lake at sunset = sheet of glare vs same lake at noon nearly transparent — geometry checks: looking down near noon ≈ near-normal ≈2% reflected; at sunset the line of sight is grazing → reflectance climbs toward 100% (#7 values).
12. Shop window see-through face-on, mirror from the side — same angle dependence, #5/#7.
13. Red apple: white gleam is the lamp's white riding on the surface; the red lives in the diffuse bounce from light that entered and came back out — standard dielectric surface/subsurface two-component model; correct (the neutrality of the surface term is the approximation flagged in Ep32-14, the apple mechanism itself is right).
14. Metals reflect strongly at every angle (in the unpolarized, broadband sense of the line) — metal reflectance stays high across angles and also →100% at grazing; complex-index Fresnel, Johnson & Christy data via refractiveindex.info.
15. Gold swallows much of the blue — 41% reflected at 451 nm, i.e. ≈59% absorbed (Johnson & Christy, as Ep32-18). Gold's reds almost completely — 93–96% at 617–660 nm (same source).
16. Copper does the same, shifted redder — copper from the same Johnson & Christy table: 54% at 451 nm, 62% at 549 nm, 90% at 617 nm, 94% at 660 nm; its reflectance edge sits at longer wavelengths than gold's, so its color is redder. Correct.
17. For a metal the reflection is the color; there is no diffuse layer beneath — correct for bulk metal: the non-reflected share is absorbed within the skin depth (Ep32-16 sources), none returns as diffuse light.
18. On-screen Fresnel curve (n=1.5, axes 0°/45°/90°, 0%/50%/100%) and the opening live readout ("Angle of arrival: N° / Reflected: P%") — both computed from the exact unpolarized Fresnel equations in code; auditor spot-checked the function at 0/15/30/45/60/80/85/88° against hand computation, all match. (The readout's angle itself is an illustrative animation path, not a measurement; the percentage shown for the stated angle is exact.)
19. On-screen beat-2 labels "Non-metal — Glass, plastic, water, skin" / "Metal — Turned back at the surface itself" — restatements of narration claims #13/#14/#16, verdicts as there.

---

## Ep33 — "What is Refraction: Snell's Law?" (episodes/refraction/script.md)

**Claim count: 26 distinct checkable claims (23 narration, 3 on-screen distinct; on-screen duplicates counted once).**
**Tally: CORRECT 22 · IMPRECISE 3 · WRONG 1**

### Non-CORRECT claims — full detail

#### Ep33-19 — WRONG — the pool sentence states the effect backwards
- Verbatim: "A pool floor is never as deep as it looks."
- Problem: this is the reverse of the physics the episode itself derives two sentences later. Refraction makes the floor look *shallower* than it is: the real floor is **deeper** than it looks (2 m real presents as ≈1.5 m apparent). As written, the sentence claims the real depth is less than the apparent depth — contradicting the episode's own apparent-depth formula, its on-screen band ("a 2 m pool presents as about 1.5 m"), and its on-screen heading in make_clips.py, which repeats the same reversed wording ("A pool floor is never as deep as it looks"). Note the correct idiom would be "never as shallow as it looks" or "always deeper than it looks."
- Correct fact / source: apparent depth = real depth / n for near-normal viewing, so apparent < real — "a pool… looks shallower when you look straight down" (https://stempylab.com/courses/physics/grade11-12/reflection-and-refraction-of-light/refraction-and-total-internal-reflection); "a swimming pool looks shallower than it is… a 2 m deep pool looks about 1.5 m deep" (https://calculatorjunction.com/snells-law-calculator).
- Proposed line (proposal only): "A pool floor is always deeper than it looks."

#### Ep33-18 — IMPRECISE — the bend is set by the ratio of indices (and the incidence angle), not the "gap"
- Verbatim: "The bend at each boundary is set by the gap between rungs: the bigger the step, the harder the turn." (Repeated on-screen as the beat-2 band: "The bend is set by the gap between rungs — the bigger the step, the harder the turn.")
- Problem: Snell's law depends on the **ratio** n₂/n₁, not the arithmetic difference, and on the incidence angle. Same gap, different bend: a step of +0.52 from air (1.00→1.52) bends a 45° ray to 27.7° (a 17.3° turn), while the same +0.52 step higher up the ladder (1.52→2.04) bends a 45° ray only to 31.8° (a 13.2° turn). And at exactly normal incidence there is no bend at all, however big the step. Within the episode's ladder — every crossing compared against air, at a fixed angle — "bigger step, harder turn" points the right way, which is why this is IMPRECISE rather than WRONG; but as a statement of what sets the bend, "gap" is the wrong quantity. (The production's own ladder animation implements the ratio correctly — only the words simplify it away.)
- Correct fact / source: n₁ sinθ₁ = n₂ sinθ₂ — the refraction angle follows from sinθ₂ = (n₁/n₂) sinθ₁, i.e. the ratio (OpenStax College Physics 25.3, https://openstax.org/books/college-physics/pages/25-3-the-law-of-refraction); auditor's counterexample computed from Snell's law above.
- Proposed line (proposal only): "The bend at each boundary is set by the ratio between rungs: the bigger the jump in index, the harder the turn."

#### Ep33-17 — IMPRECISE — diamond is not the highest-index common transparent material
- Verbatim: "And diamond at two point four two, the highest of the common transparent materials."
- Problem: diamond's value (2.417, spoken 2.42) is right, and it is among the highest — but it is not the highest. Moissanite (silicon carbide, a common gem and industrial material) sits at 2.648–2.691, and rutile (TiO₂) at 2.616–2.903; both are transparent and both exceed diamond. Authoritative tables phrase diamond as "one of the highest of any natural transparent material," not the highest outright.
- Correct fact / source: diamond-simulant property table at 589.3 nm — diamond 2.417, moissanite 2.648–2.691, rutile 2.62–2.9 (https://en.wikipedia.org/wiki/Diamond_simulant); "the refractive index of diamond (2.417) is one of the highest of any natural transparent material" (https://calculatorjunction.com/snells-law-calculator).
- Proposed line (proposal only): "And diamond at two point four two, one of the highest indices of any common transparent material."

#### Ep33-11 — IMPRECISE — the wavelength squeezes only in one direction; it stretches in the other
- Verbatim: "One thing never changes at the boundary: the wave's frequency, set by its source, survives the crossing untouched; only its wavelength squeezes, to match the slower speed." (On-screen band repeats: "The frequency survives the crossing — only the wavelength squeezes.")
- Problem: the frequency claim is exactly right, and the wavelength does squeeze when entering a slower (higher-index) material — λ = λ₀/n. But stated as a property of "the boundary" in general it is one-directional: entering a faster material the wavelength stretches by the same ratio (λ scales with the speed, v = fλ at fixed f). The beat's running example is air→glass, so the sentence is locally true and globally incomplete.
- Correct fact / source: f unchanged at a stationary boundary; λ = λ₀/n in a medium, i.e. wavelength scales with phase speed in whichever direction it changes (OpenStax-based treatment, https://stempylab.com/courses/physics/grade11-12/wavefronts-interference-and-young-s-experiment/wavefronts-and-huygens-principle).
- Proposed line (proposal only): "only its wavelength gives — squeezing to match a slower speed, stretching to match a faster one."

### CORRECT claims — compact list (Ep33)

1. "Reflection kept a few percent of the light; the rest crosses the surface" — consistent with Ep32's verified 2–4% per-surface figures.
2. Crossing costs speed; light runs slower inside a material than in vacuum — phase speed v = c/n ≤ c for the normal transparent materials in scope (n ≥ 1; source.md scopes the episode to these), OpenStax College Physics 25.3 (https://openstax.org/books/college-physics/pages/25-3-the-law-of-refraction).
3. Refractive index = speed in vacuum ÷ speed in material (n = c/v) — definition, same source; on-screen chip "Refractive index — Vacuum speed ÷ speed in the material" correct.
4. Air's index is almost exactly one — 1.000293 at 0 °C, 1 atm (OpenStax Table 25.1, same source). On-screen chip "Air — Index almost exactly 1.00" correct.
5. Diamond "slows it to two point four two, well under half speed" — the 2.42 is the index (parallel to the air sentence), and the speed claim verifies: c/2.42 = 0.413c. On-screen chip "Diamond — Index 2.42 — under half speed" correct.
6. Wavefront mechanism: the part that crosses first slows first and the front slews around (cart-with-one-wheel-in-mud analogy) — the standard Huygens wavefront construction of refraction (https://stempylab.com/courses/physics/grade11-12/wavefronts-interference-and-young-s-experiment/wavefronts-and-huygens-principle).
7. Entering a slower material the ray bends toward the normal; entering a faster one, away from it — Snell's law consequence, OpenStax 25.3.
8. Snell's law as stated: "the index times the sine of the angle is the same on both sides" — n₁ sinθ₁ = n₂ sinθ₂, angles from the normal; on-screen chip "Index × sine of the angle — equal on both sides" correct (same source).
9. Frequency survives the crossing untouched — correct (the wavelength half of the sentence is Ep33-11).
10. Ladder, air 1.00 — see #4.
11. Ladder, water 1.33 — 1.333 at 20 °C (OpenStax Table 25.1).
12. Ladder, crown glass about 1.52 — OpenStax lists crown glass 1.52; SCHOTT N-BK7 crown is n_d = 1.5168, which "about 1.52" covers (https://ndispers.readthedocs.io/en/latest/api/glasses/).
13. Ladder, flint glass "loaded with lead, nearer one point six two" — traditional flint is lead-silicate glass, and SCHOTT F2 flint is exactly n_d = 1.620 (maker's data via https://cv.cm/en/learn/knowledge/refractive-index-table/). Caveat noted, not a defect: flint is a family (≈1.57 light flint to ≈1.73+ dense flint, and modern lead-free variants exist); the hedged "nearer 1.62" with "classic lenses" framing in the beat is a fair conventional rung.
14. Ladder, diamond 2.42 — 2.417 at 589 nm rounds to 2.42 (OpenStax Table 1.2 values via LibreTexts, https://phys.libretexts.org/Courses/Georgia_State_University/GSU-TM-Physics_II_(2212)/10%3A_Geometrical_Optics/10.04%3A_Refraction). (The superlative attached to it is Ep33-17.)
15. Rays leaving the pool bottom bend away from the normal as they exit into air — lower index on exit, Snell's law (OpenStax 25.3).
16. The eye assumes straight travel and reads the floor along the unbent line, raised — standard apparent-depth geometry (https://stempylab.com/courses/physics/grade11-12/reflection-and-refraction-of-light/refraction-and-total-internal-reflection).
17. Apparent depth = real depth ÷ index, looked at from straight above — correct near-normal formula, and the narration correctly scopes it to "straight above" (same source; at oblique angles the apparent depth is smaller still, which the episode does not claim otherwise).
18. A 2 m pool presents as about 1.5 m — 2/1.333 = 1.50 m (auditor's computation; same worked figure at https://calculatorjunction.com/snells-law-calculator). On-screen band "Apparent depth = real depth ÷ index — a 2 m pool presents as about 1.5 m" correct.
19. On-screen Snell worked example (production geometry, beat 1): crown glass n=1.52, 45.0° incidence → 27.7° in glass — auditor recomputed 27.72°. Correct.
20. On-screen ladder speed readouts 1.00c / 0.75c / 0.66c / 0.62c / 0.41c — exactly 1/n for the five ladder indices, rounded to two decimals (auditor's computation in the header).
21. On-screen ladder slab labels (Air 1.00, Water 1.33, Crown glass "About 1.52", Flint glass "Nearer 1.62", Diamond 2.42) — match narration values, verdicts as #10–#14.
22. Beat-1 on-screen labels "Air — faster" / "Glass — slower" / "Bent toward the normal" — correct for the air→glass crossing drawn.

---

## Summary

| Episode | Claims | CORRECT | IMPRECISE | WRONG |
|---|---|---|---|---|
| Ep32 Fresnel Effect | 26 | 19 | 7 | 0 |
| Ep33 Refraction: Snell's Law | 26 | 22 | 3 | 1 |
| **Total** | **52** | **41** | **10** | **1** |

The single WRONG claim is Ep33's reversed pool sentence (Ep33-19), which also
appears verbatim as an on-screen heading in the refraction `make_clips.py`.
All headline numbers in both episodes — 4% / 2% Fresnel values, the grazing
limit, the full index ladder, the 45.0°→27.7° Snell example, the 1/n speed
readouts, and the 2 m → 1.5 m apparent depth — recompute exactly as produced.
No scripts, builds, or uploads were touched; every corrected line above is a
proposal only.

---

# Fact-check — Ep34 & Ep35 (Light and Perception)

Audited 2026-12-27. Scope ONLY:
- Ep34 `episodes/dispersion-and-critical-angle/script.md` + `source.md`
  ("What is Refraction: Dispersion and Critical Angle?")
- Ep35 `episodes/diffraction/script.md` + `source.md`
  ("What is Diffraction?")

On-screen text was cross-checked in `panels.py` / `make_clips.py` for the
numeric chips/bands that carry claims (Ep34: "Crown glass — Index about
1.52", "Glass — Critical angle about 42° / Water — about 49° / Diamond —
A mere 24°", "One focus again"; Ep35: "First dark ring at about
1.22 × wavelength ÷ aperture diameter", "About 84% of the light lands
inside the central disk"). No scripts were edited — proposals only.

Method: every checkable claim extracted, verified against web sources
(cited per claim), critical angles recomputed independently as
θc = arcsin(1/n). Verdicts: CORRECT / IMPRECISE / WRONG.

Recomputation (own, arcsin(1/n)):
- glass n=1.50 → 41.81°; crown BK7 n=1.517–1.52 → 41.26–41.14°
- water n=1.333 → 48.61°
- diamond n=2.417 → 24.44°; n=2.42 → 24.41°

Note on the achromatic-doublet production numbers in the audit brief
(BK7 crown + SF10 flint, singlet F–C spread −1.41% of f, doublet residual
~0.00–0.12%): **no such numbers appear in the Ep34 narration, in
source.md, or on screen.** There is therefore nothing in the episode to
check them against. For reference, the textbook BK7 singlet figure is
Δf/f ≈ 1/Vd = 1/64.17 ≈ 1.56% (nF−nC = 0.00806, nd−1 = 0.5168), and a
two-glass achromat by construction brings the F and C lines to a common
focus, leaving a secondary spectrum of order f/2200 for other
wavelengths — see claim 34-7 below.

---

## Ep34 — What is Refraction: Dispersion and Critical Angle?

**Claim count: 20 — CORRECT 15, IMPRECISE 3, WRONG 2**

### Non-CORRECT claims (full detail)

#### 34-7 — IMPRECISE — the doublet "bends the fan shut" / on screen "One focus again"

- Verbatim (narration): "Glassmakers fight it by pairing glasses of
  different dispersive strength — a crown element and a flint element,
  bending the fan shut together."
- Verbatim (on screen, make_clips.py): "One focus again"
- Correct fact: an achromatic doublet does not restore one focus for
  all colors. By construction it brings **two** chosen wavelengths
  (conventionally the blue F line, 486 nm, and the red C line, 656 nm)
  to a common focus; wavelengths between/around them still focus
  slightly off — the residual **secondary spectrum** (≈ f/2200 for a
  BK7/F2-type pair). Removing that needs a third glass / anomalous-
  dispersion glass (apochromat). The narration's "bending the fan
  shut" is defensible as a summary of the F–C correction; the
  on-screen absolute "One focus again" is not.
- Sources: achromat condition φ1/V1 + φ2/V2 = 0 "brings two chosen
  wavelengths to a common focus, collapsing the color error to a small
  residual" — https://beta.fermi.ai/wiki/aq-optics-chromatic-aberration-achromats ;
  "only guarantees that two specific wavelengths (typically F and C)
  come to exactly the same focus… residual chromatic error, known as
  the secondary spectrum" — https://protonoptics.com/pages/achromatic-correction-in-cemented-doublet-lenses-principles-and-an-open-source-simulation-example ;
  BK7 (Vd 64.17) + F2 worked example, residual ≈ f/2200 —
  https://giophysics.com/university-physics/topics/dispersion-aberrations-ray-limits/
- Proposed line (proposal only): "Glassmakers fight it by pairing
  glasses of different dispersive strength — a crown element and a
  flint element — bringing two colors back to one focus and shrinking
  the rest of the fan almost shut."
  On-screen proposal: "Two colors, one focus again"

#### 34-15 — IMPRECISE — "nothing is absorbed, nothing leaks"

- Verbatim: "No silvered mirror is this good; nothing is absorbed,
  nothing leaks."
- Correct fact: the comparison is right in net-power terms — TIR at an
  isolated boundary is 100% reflective, while a silvered mirror
  reflects ≈95–98% in the visible. But "nothing leaks" is not
  literally true at the boundary: an **evanescent field** exists in the
  rarer medium (decaying over ~a fraction of a wavelength, carrying no
  net power away), and if a second dense medium is brought within
  about a wavelength, power crosses — **frustrated total internal
  reflection**. Light travelling inside real glass is also absorbed/
  scattered along its path (not at the reflection itself). source.md
  itself flags this ("Withheld: the evanescent wave — TIR's 'nothing
  leaks' is the far-field scope"), so the narration is a known
  simplification stated as an absolute.
- Sources: "a thin sliver of electromagnetic field leaks into the
  rarer medium… carries no power away on average, but it can be…
  'frustrated'"; reflectance exactly 1 for the isolated boundary —
  https://signalpath.in/t/evanescent-waves ;
  silver mirror ≈95–98% vs TIR 100% —
  https://en.wikipedia.org/wiki/Binocular_telescope (mirror-coating
  reflectivities) and https://sphericalcow.co.uk/topics/optical-fibres/
- Proposed line (proposal only): "No silvered mirror is this good:
  at the boundary itself nothing is absorbed and no power escapes —
  every bit of the light reflects back inside."

#### 34-16 — WRONG (as stated) — the optical fiber

- Verbatim: "An optical fiber is a glass thread whose walls light can
  never escape, bouncing it around bends for kilometers."
  On screen: "An optical fiber — walls light can never escape"
- Correct fact: (1) The reflection does not happen at the fiber's
  outer "walls": a fiber is a higher-index **core** surrounded by
  lower-index **cladding**, and light is totally internally reflected
  at the **core–cladding boundary** (critical angle there ≈81° from
  the normal for typical silica core/cladding). (2) "Can never escape"
  is false: light entering too steeply, or meeting a **too-sharp
  bend**, strikes the boundary below the critical angle and leaks out
  (bend loss) — installers observe a minimum bend radius for exactly
  this reason. (3) "For kilometers" is correct — attenuation in modern
  silica fiber is ≈0.2 dB/km at 1.55 µm, so guided light does travel
  kilometers to tens of kilometers between amplifiers, with loss from
  absorption/scattering in the glass, not from the reflections.
- Sources: "Light stays in the core by total internal reflection at
  the core–cladding boundary… Light entering… too steeply, or meeting
  a tight bend, hits the boundary below the critical angle and leaks
  out" — https://sphericalcow.co.uk/topics/optical-fibres/ ;
  core ≈1.460 / cladding ≈1.444, θc ≈81.5°, attenuation ≈0.2 dB/km —
  http://andradepsa.github.io/dragonfly-physics/articles/fibre-optic-cable-light-bending-total-internal-reflection-critical-angle/
- Proposed line (proposal only): "An optical fiber is a glass thread
  with a core wrapped in lower-index glass: light reflects totally at
  that inner boundary and follows the fiber around its bends for
  kilometers."

#### 34-17 — WRONG (as a universal) — binocular prisms "replacing mirrors outright"

- Verbatim: "The prisms inside binoculars fold the light path with
  faces set past the critical angle, replacing mirrors outright."
  On screen: "Binocular prisms fold the light path past the critical
  angle — mirrors replaced outright"
- Correct fact: true for Porro prisms and Abbe–Koenig roof prisms,
  whose reflecting faces are all past the critical angle and need no
  mirror coating (100% TIR). It is **false for Schmidt–Pechan and
  Uppendahl roof prisms** — Schmidt–Pechan is the dominant modern
  roof-prism design — where one face is struck at **less** than the
  critical angle (≈22.5°), TIR does not occur there, and a mirror
  coating (aluminum 87–93%, silver 95–98%, or dielectric >99%) is
  required on that face.
- Sources: "In binoculars with Schmidt–Pechan or Uppendahl roof
  prisms, mirror coatings are added… because the light is incident at
  one of the prism's glass-air boundaries at an angle less than the
  critical angle so total internal reflection does not occur" vs
  "Porro prism and… Abbe–Koenig… do not use mirror coatings because
  these prisms reflect with 100% reflectivity using total internal
  reflection" — https://en.wikipedia.org/wiki/Binocular_telescope ;
  Schmidt–Pechan second reflection "happens at less than the critical
  angle, therefore the Schmidt–Pechan prism requires a reflective
  coating" — https://en.wikipedia.org/wiki/Schmidt%E2%80%93Pechan_prism
- Proposed line (proposal only): "The Porro prisms inside classic
  binoculars fold the light path with faces set past the critical
  angle, replacing mirrors outright."

#### 34-18 — IMPRECISE — diamond sparkle as pure trapping

- Verbatim: "And the diamond's tiny critical angle is its sparkle:
  light that gets in is trapped, bounced from facet to facet, and
  returned to your eye in flashes."
- Correct fact: the mechanism is real for a **well-cut** stone — rays
  meeting pavilion facets past 24.4° are totally reflected (typically
  twice) and leave through the crown. But not all light that gets in
  is trapped: ≈17% is Fresnel-reflected at entry at normal incidence
  ((2.417−1)/(2.417+1))², and in a too-shallow or too-deep pavilion
  rays meet facets below the critical angle and **leak out of the
  bottom**. Sparkle is also not the critical angle alone: brilliance
  (white return), **fire** (dispersion — beat 1's subject) and
  scintillation together make it.
- Sources: Tolkowsky geometry, pavilion 40.75° / crown 34.5°, two TIRs
  then exit at ≈17° (< θc); shallow/deep stones leak —
  https://www.illustrated-physics.com/essays/the-window-a-diamond-is-cut-inside/ ;
  "If the pavilion is too shallow, rays… leak out of the bottom… too
  deep… also escape"; entry Fresnel ≈17%; brilliance/fire/
  scintillation distinction —
  https://www.3diamondsnet.com/diamond-refractive-index-light-performance/
- Proposed line (proposal only): "And the diamond's tiny critical
  angle is the heart of its sparkle: in a well-cut stone, light that
  gets in is trapped, bounced from facet to facet, and returned to
  your eye in flashes."

### CORRECT claims (compact, with sources)

1. **34-1** Refractive index measures how much a material slows light
   (n = c/v). — https://www.3diamondsnet.com/diamond-refractive-index-light-performance/ (n = c/v stated for diamond; general definition standard)
2. **34-2** The index depends slightly on wavelength. —
   https://giophysics.com/university-physics/topics/dispersion-aberrations-ray-limits/ (BK7: n = 1.52238 @486 nm → 1.51432 @656 nm, spread 0.00806)
3. **34-3** In ordinary glass blue has a higher index than red, slows
   more, bends harder (normal dispersion, dn/dλ < 0). —
   https://www.edgepedia.org/normal-dispersion
4. **34-4** Prism: the difference compounds at the two slanted faces;
   colors fan out, red least, violet most. —
   https://nebians.consica.com.np/app/syllabus/11/physics/unit-18/ ("red deviated least and violet most"; prism faces push the same way)
5. **34-5** A raindrop does the same thing to sunlight → rainbow
   (refraction + dispersion at entry/exit, one internal reflection;
   red ≈42°, violet ≈40° from the antisolar point). —
   https://en.wikipedia.org/wiki/Rainbow
6. **34-6** In a lens the fan is a defect: colors cannot all share one
   focus; edges grow colored fringes (axial + lateral chromatic
   aberration). — https://beta.fermi.ai/wiki/aq-optics-chromatic-aberration-achromats
7. **34-8** White (sun)light is composite — every color travelling
   together, sorted by a bend. Correct for the spectral white light
   (sunlight / prism demonstration) the episode is about. —
   https://en.wikipedia.org/wiki/Rainbow ; prism sources under 34-4.
8. **34-9** Critical-angle geometry: exiting ray bends away from the
   normal until at θc it would leave along the surface at 90°. —
   sin θc = n2/n1 derivation, https://formula.expert/solvers/critical-angle
9. **34-10** Glass critical angle "about forty-two degrees" —
   CORRECT for generic glass n = 1.50: recomputed 41.81°, standard
   table value 41.8°. Caveat (not a verdict change): if "glass" is
   read as the BK7 crown of beat 1's 1.52 chip, θc = 41.1–41.3°;
   source.md's own basis is n = 1.5 and it deliberately keeps the
   rounded spoken form. — recomputation above; https://iucalc.com/physics/critical-angle-calculator/ (BK7 41.26°)
10. **34-11** Water "about forty-nine" — recomputed 48.61° (n=1.333);
    standard 48.6°. — recomputation; https://edukalc.com/physics-formulas/critical-angle-and-total-internal-reflection/
11. **34-12** Diamond "a mere twenty-four" — recomputed 24.44°
    (n=2.417) / 24.41° (n=2.42); standard 24.4°. — recomputation;
    https://www.3diamondsnet.com/diamond-refractive-index-light-performance/
12. **34-13** Steeper than θc, Snell's law has no (real) answer —
    it would require sin θ2 > 1. — https://giophysics.com/university-physics/topics/total-internal-reflection/
13. **34-14** Past θc the light does not leave at all; every bit
    reflects back inside (TIR, reflectance 1 at an isolated
    boundary). — https://signalpath.in/t/evanescent-waves
    (see 34-15 for the absolute-wording caveat)
14. **34-19** source.md index table: air ≈1.00, water 1.333, crown
    ≈1.52, flint ≈1.62 (the conventional F2 partner, nd = 1.620),
    diamond 2.417. — https://protonoptics.com/pages/achromatic-correction-in-cemented-doublet-lenses-principles-and-an-open-source-simulation-example (N-BK7 1.5168, F2 1.6200); diamond/water sources above.
15. **34-20** On-screen chips: crown glass "Index about 1.52"
    (BK7 nd = 1.5168 → 1.52 ✓); critical-angle chips 42°/49°/24°
    repeat claims 34-10/11/12 with the same verdicts and the same
    n = 1.5 caveat for glass. — sources above.

**Ep34 tally: 20 claims — 15 CORRECT, 3 IMPRECISE (34-7, 34-15,
34-18), 2 WRONG (34-16 fiber, 34-17 binocular prisms, both as
universally/ absolutely stated).**

---

## Ep35 — What is Diffraction?

**Claim count: 19 — CORRECT 16, IMPRECISE 3, WRONG 0**

### Non-CORRECT claims (full detail)

#### 35-2 — IMPRECISE — wavelets "radiating in all directions"

- Verbatim: "Pass a wave through a gap and it fans out on the far
  side, as if every point of the opening had become a small source of
  its own, radiating in all directions."
- Correct fact: this is the Huygens picture, but in the
  Huygens–Fresnel/Kirchhoff form that actually predicts the patterns
  in this episode, each secondary wavelet is weighted by an
  **obliquity factor** K(χ) = ½(1 + cos χ): full strength straight
  ahead, fading with angle, and **zero straight backward** — which is
  why there is no backward wave. "In all directions" without the
  weighting implies equal radiation everywhere, including backwards.
- Sources: "an obliquity weight that fades to zero backward… K(0)=1
  full forward, K(π)=0 zero backward" —
  https://beta.fermi.ai/wiki/aq-optics-huygens-fresnel-principle ;
  https://nebians.consica.com.np/app/syllabus/12/physics/unit-10/
- Proposed line (proposal only): "Pass a wave through a gap and it
  fans out on the far side, as if every point of the opening had
  become a small source of its own, radiating forward in every
  direction."

#### 35-9 — IMPRECISE — "the angle… is about 1.22 × wavelength ÷ diameter"

- Verbatim: "the angle to the first dark ring is about one point two
  two times the wavelength, divided by the aperture's diameter."
  On screen: "First dark ring at about 1.22 × wavelength ÷ aperture
  diameter"
- Correct fact: the exact statement is about the **sine** of the
  angle: sin θ ≈ 1.22 λ/D (first zero of J1, 3.8317/π = 1.2197).
  θ ≈ 1.22 λ/D holds only as a small-angle approximation and only
  **in radians** — neither qualifier is given. The "about" covers the
  rounding of 1.2197, not the missing sin/radian conditions. In
  practice D ≫ λ in the episode's examples, so the numerical error
  is negligible; this is a precision-of-statement flag, not a wrong
  number.
- Sources: "sin θ ≈ 1.22 λ/d… or, for small angles, θ ≈ 1.22 λ/d,
  where θ is in radians" — https://en.wikipedia.org/wiki/Airy_disc ;
  https://www.edgepedia.org/airy-disk
- Proposed line (proposal only): "the sine of the angle to the first
  dark ring is about one point two two times the wavelength, divided
  by the aperture's diameter — for the small angles here, the angle
  itself, in radians."

#### 35-14 — IMPRECISE — grating fan "in order, red to violet"

- Verbatim: "White light goes in; separated colors come out, fanned
  in order, red to violet — a spectrum with no prism and no glass,
  sorted by pure geometry."
- Correct fact: a grating does fan white light into an ordered
  spectrum with no prism, but in each non-zero order the spatial
  order is the **reverse of a prism's**: from the undeviated center
  outward it runs **violet first, red last**, because the grating
  equation d sin θ = mλ deflects **longer** wavelengths **more**
  (for a CD, first order: violet 400 nm at 14.5°, red 650 nm at
  24.0°). Read as a spatial sequence — the natural reading after
  beat 1 of Ep34 spelled out the prism's "red least, violet most" —
  "red to violet" points the fan the wrong way and hides the
  prism/grating contrast.
- Sources: "red always deflected more than blue — the opposite of a
  prism"; CD example red 23.97° vs blue 16.33° —
  https://calcvip.com/diffraction-grating-calculator/ ;
  "in every order, red is bent furthest and violet least… Violet
  nearest the middle means a grating" —
  https://www.scifunlab.com/blog/diffraction-grating-cd-rainbow
- Proposed line (proposal only): "White light goes in; separated
  colors come out, fanned in order — violet nearest the center, red
  thrown widest, the prism's fan reversed — a spectrum with no prism
  and no glass, sorted by pure geometry."

### CORRECT claims (compact, with sources)

1. **35-1** Light is a wave and spreads past an opening — diffraction
   as deviation from straight-line propagation. —
   https://phys.libretexts.org/Courses/Fresno_City_College/Physics%3A_A_Foundation_for_Scientists_and_Engineers/34%3A_Diffraction/34.01%3A_Single-Slit_Diffraction
2. **35-3** Doors/windows are millions of wavelengths wide, so the fan
   is a sliver dead ahead. Own check: 1 m ÷ 550 nm ≈ 1.8 × 10⁶
   wavelengths; spread angle ~λ/a ≈ 5 × 10⁻⁷ rad. —
   visible-range source under 35-4.
3. **35-4** The wavelength of light is "a few hundred nanometres" —
   visible ≈380–750 nm. — https://spacesuits.si/what-are-the-qualities-of-light/
4. **35-5** Shrinking the opening toward λ makes the spread take over;
   a near-λ pinhole gives a broad structured glow, not a small dot. —
   single-slit/Airy sources below (pattern width ~λ/a).
5. **35-6** Narrow slit: bright central band flanked by dimmer bands
   fading in steps, from wavelets reinforcing/cancelling —
   sinc² intensity I = I₀(sin β/β)², minima a sin θ = mλ, central
   maximum twice the width of the side bands. —
   https://giophysics.com/university-physics/topics/single-slit-fraunhofer-diffraction/
6. **35-7** Round hole: bright central disk ringed by faint concentric
   circles — the Airy pattern. — https://en.wikipedia.org/wiki/Airy_disc
7. **35-8** Named for the astronomer (George Biddell Airy) who first
   worked it out in 1835 ("On the Diffraction of an Object-glass with
   Circular Aperture"). source.md's nuance is right: Herschel
   described the appearance in 1828; the first full theoretical
   treatment is Airy's 1835 paper. — https://en.wikipedia.org/wiki/Airy_disc
8. **35-10** Bigger hole → tighter spot; longer wavelength → wider
   spot; red spreads more than blue (θ ∝ λ/D; red ≈650 nm > blue
   ≈450 nm). — https://www.edgepedia.org/airy-disk
9. **35-11** "About eighty-four percent of the light lands inside"
   the central disk — verified: encircled energy inside the first
   dark ring = 1 − J₀² − J₁² = **83.8%** for an unobstructed circular
   aperture. On-screen band repeats it correctly. —
   https://www.edgepedia.org/airy-disk ; https://vectree.io/c/airy-disk-mathematical-physics
10. **35-12** A perfect lens imaging a point/star gives exactly this
    disk and rings; the disk is not a lens flaw. —
    https://openbooks.lib.msu.edu/collegephysics2/chapter/limits-of-resolution-the-rayleigh-criterion-2/
11. **35-13** Grating: thousands of fine evenly spaced grooves; each
    diffracts, together they reinforce only at specific angles,
    different for every wavelength (d sin θ = mλ). —
    https://calcvip.com/diffraction-grating-calculator/
12. **35-15** A CD's spiral track acts as a grating and flashes
    rainbows — track pitch 1.6 µm ≈ 625 lines/mm. (No pitch figure
    is spoken/printed, per source.md — nothing numeric to check.) —
    https://portia.astrophysik.uni-kiel.de/~koeppen/spectro/experimtse.html
13. **35-16** Grating spectrographs read which elements are glowing
    in a distant star from the bright/dark lines. —
    https://calcvip.com/diffraction-grating-calculator/ ("astronomers read the composition of stars from grating spectra")
14. **35-17** Two points whose disks overlap too much merge into one
    smudge, and no focus adjustment separates them — Rayleigh
    criterion: just resolved when one center falls on the other's
    first dark ring (θ = 1.22 λ/D); the limit is a conventional
    far-field/incoherent-imaging criterion, and focusing indeed
    cannot move it. — https://openbooks.lib.msu.edu/collegephysics2/chapter/limits-of-resolution-the-rayleigh-criterion-2/
15. **35-18** The diffraction limit is set by the wave itself, not by
    bad glass or bad focus; sharpness has a wave ceiling. —
    same Rayleigh/Airy sources ("this limitation is unavoidable
    because it arises from the wave nature of light rather than
    imperfections in the optical system").
16. **35-19** "Refraction sorted colors as a side effect, and lens
    makers called it a defect. Diffraction sorts them on purpose" —
    fair summary: chromatic aberration is dispersion as a lens defect
    (Ep34, claim 34-6); grating spectroscopy is deliberate wavelength
    sorting (35-13/35-16). — sources above.

Scope note — source.md Ep35 still carries the pre-trim f/16 anchor
(Airy diameter 2.44 λN; λ = 550 nm, N = 16 → 21.47 µm, "more than
twenty micrometres"; small-pixel pitches ≈2–4 µm). The arithmetic
verifies (own check: 2.44 × 550 nm × 16 = 21.5 µm), but the figure is
**not in the current narration and not on screen** (beat 4 was rebuilt
in the Dec 26, 2026 trim), so it is not counted above.

**Ep35 tally: 19 claims — 16 CORRECT, 3 IMPRECISE (35-2 Huygens
"all directions", 35-9 1.22 λ/D without sin/radians, 35-14 grating
fan order), 0 WRONG.**

---

## Combined tally

| Episode | Claims | CORRECT | IMPRECISE | WRONG |
|---|---|---|---|---|
| Ep34 Dispersion & Critical Angle | 20 | 15 | 3 | 2 |
| Ep35 Diffraction | 19 | 16 | 3 | 0 |
| **Total** | **39** | **31** | **6** | **2** |

Both WRONG claims are in Ep34 beat 2 and are absolutes/universals:
the fiber's "walls light can never escape" (34-16) and binocular
prisms "replacing mirrors outright" (34-17). All headline numbers in
both episodes check out: critical angles 42°/49°/24° (41.8°/48.6°/
24.4° recomputed), crown index 1.52, Airy 1.22 λ/D (modulo the
sin/radian statement, 35-9), and 84% Airy encircled energy (83.8%).

---

# Fact-check — Light and Perception: Ep36 "What is Interference?" and Ep37 "What is Iridescence?"

Audited Dec 27, 2026. Scope: `episodes/interference/script.md` + `source.md` (Ep36) and
`episodes/thin-film-interference/script.md` + `source.md` (Ep37), read in full as written on disk —
including Ep37 beat 1's Dec 27 re-recorded text. On-screen text check: `panels.py` in both folders
carries the narration verbatim (no separate factual claims), and the numeric labels in
`make_clips.py` ("About 4% reflected per surface", "Reflection falls to about 1%",
"spaced about 180 nm", "returns around 70% of the blue light") repeat the narration figures and
inherit the verdicts below. Method: every checkable claim extracted and verified against primary
or authoritative sources. Verdicts: CORRECT / IMPRECISE / WRONG. Proposed lines are PROPOSALS
only — no script was edited.

**Headline: no WRONG claims in either episode. Ep37's new both-flip beat-1 sentence is verified
CORRECT in full (detail in §2.1).**

Tallies:
- **Ep36 — 20 claims: 17 CORRECT, 3 IMPRECISE, 0 WRONG**
- **Ep37 — 19 claims: 15 CORRECT, 4 IMPRECISE, 0 WRONG**

---

## 1. Ep36 — "What is Interference?" (`episodes/interference/`)

### 1.1 Non-CORRECT claims (full detail)

**Claim 11 — IMPRECISE (the number is right; its gloss overstates it ~2–4×)**
- Verbatim: "Start with the soap bubble, whose wall is a film of soapy water a few hundred
  nanometres thick — the thickness of a few wavelengths of light."
- Correct fact: A few hundred nanometres is roughly **one** visible wavelength, not a few.
  Visible light runs ~400–700 nm, and soap-film references describe the colorful film as
  "a few hundred nanometers… about the same as the film's thickness" as the wavelength, and
  "about as thin as the wavelength of light." A film a few wavelengths thick (~1 µm, the
  just-blown state) shows washed-out, overlapping high-order colors. The "few hundred
  nanometres" figure itself is correct.
- Sources: https://mybreathtaking.com/en/blog/soap-bubbles/ ("at its most colorful, only a few
  hundred nanometers"; "Visible light has wavelengths between 400 and 700 nanometers, about
  the same as the film's thickness"); https://www.hobab.ink/posts/how-a-bubble-holds/ ("A soap
  film is a few hundred nanometers thick, about the same as a wavelength of visible light").
- Proposed line: "Start with the soap bubble, whose wall is a film of soapy water a few hundred
  nanometres thick — roughly a single wavelength of light."

**Claim 13 — IMPRECISE (minor; omits a factor the episode's own source.md lists)**
- Verbatim: "Those two reflections are the two waves, and their path difference is set by the
  film's thickness."
- Correct fact: The (optical) path difference is 2nt·cosθ — it is set by the thickness **and**
  the film's refractive index (and, off-normal, the angle). Thickness is the variable that
  changes as the bubble drains, but it is not the only factor; the episode's own source.md
  anchor reads "the condition depends on thickness, index and wavelength."
- Sources: OpenStax, *University Physics III* §3.5, via LibreTexts ("Thin-film interference
  thus depends on film thickness, the wavelength of light, and the refractive indices") —
  https://phys.libretexts.org/Courses/Bowdoin_College/Phys1140:_Introductory_Physics_II:_Part_2/03:_Interference/3.05:_Interference_in_Thin_Films
- Proposed line: "Those two reflections are the two waves, and their path difference is set by
  the film's thickness and its refractive index."

**Claim 18 — IMPRECISE (magenta is not a wavelength that gets reinforced)**
- Verbatim: "Slightly thicker, and the arithmetic favors one wavelength: green reinforces
  here, magenta there, the colors sliding across the surface as the film drains and thins."
- Correct fact: Magenta is a non-spectral color; no wavelength is "favored" to produce it.
  A spot looks magenta where **green is the wavelength that cancels** — white minus green
  leaves red + blue, perceived as magenta (in the worked textbook example, a film that
  reinforces red and violet and removes green "looks magenta"). As written, the sentence
  puts magenta in the same slot as a reinforced spectral wavelength.
- Sources: Exploratorium, soap-film interference colors ("white – green = red + blue =
  magenta… where you see magenta, the green light has been removed") —
  http://www.exploratorium.edu/people/richard-gagnon
- Proposed line: "Slightly thicker, and the arithmetic favors one wavelength: green reinforces
  here, and where green is the one that cancels, magenta appears there — the colors sliding
  across the surface as the film drains and thins."

### 1.2 CORRECT claims (compact, with sources)

1. Diffraction is one wave interfering with itself across an opening (single-slit pattern =
   interference between parts of the same wavefront). — OpenStax, *Physics* §17.1:
   https://openstax.org/books/physics/pages/17-1-understanding-diffraction-and-interference
2. Interference is waves meeting and adding (superposition). — OpenStax/LibreTexts,
   *University Physics III* §3.2:
   https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_III_-_Optics_and_Modern_Physics_(OpenStax)/03:_Interference/3.02:_Young's_Double-Slit_Interference
3. Crest on crest → combined wave taller than either, light brighter (equal waves: amplitude
   doubles). — Same source as 2.
4. Crest on trough → cancellation; light "gone from that direction: not absorbed, not
   blocked" — stands, because destructive interference redistributes energy rather than
   destroying it, and the script limits the claim to "that direction." — OpenStax,
   *University Physics I* §17.5 (path-difference discussion: "Destructive interference does
   not destroy energy; it redistributes it"):
   https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/Book:_University_Physics_I_-_Mechanics_Sound_Oscillations_and_Waves_(OpenStax)/17:_Sound/17.05:_Normal_Modes_of_a_Standing_Sound_Wave
5. Which outcome occurs is decided by the path difference, counted in wavelengths (given the
   waves start in step — true in every device the episode uses; see claim 9 note). — §3.2
   above.
6. A whole number of wavelengths of difference → waves arrive in step, reinforcing
   (Δ = mλ). — §3.2 above; also OpenStax *Physics* §17.1.
7. "Half a wavelength more or less" → waves arrive opposed, cancelling. Stands: read against
   the preceding sentence it means a whole number ± ½λ, i.e. the half-integer condition
   Δ = (m + ½)λ, the textbook destructive condition. — §3.2 above; OpenStax *Physics* §17.1.
8. Wavelengths differ by color (the counting unit is color-dependent). — General; visible
   range ~380–760 nm per OpenStax *Physics* §17.1.
9. A device whose path differences sit near the scale of a wavelength reinforces some colors
   and erases others, making color from white light by geometry alone. Stands. Coherence
   note: the script makes no separate coherence claim, and none is needed here — the two
   film reflections are amplitude-split copies of the same incident wave, hence mutually
   coherent, and wavelength-scale path differences are well inside white light's short
   coherence length (which is also why thick films wash out). — OpenStax, *College Physics*
   §27.7: https://phys.libretexts.org/Bookshelves/College_Physics/College_Physics_1e_(OpenStax)/27%3A_Wave_Optics/27.07%3A_Thin_Film_Interference
10. A soap bubble's wall is a film of soapy water a few hundred nanometres thick (the
    figure; its gloss is claim 11). — https://mybreathtaking.com/en/blog/soap-bubbles/
12. Light reflects twice off a soap film — front surface, and back surface after crossing
    the film twice. — OpenStax §27.7 and §3.5 above.
14. A wave reflecting off a higher-refractive-index material flips, crest for trough, as if
    it had travelled an extra half wavelength (180° / λ/2 phase change). — OpenStax §3.5:
    "Light waves undergo a 180° or π radians phase change upon reflection at an interface
    beyond which is a medium of higher index of refraction."
15. The soap film's front reflection flips; the back one, reflecting inside the film off
    lower-index air, does not. — OpenStax §27.7: "a λ/2 shift for ray 1 and none for ray 2"
    (soap bubble, air on both sides).
16. At the film's thinnest the two reflections are already opposed, so a draining bubble
    grows a black spot at its thinnest point just before bursting, every color cancelling
    at once. — OpenStax §27.7: bubbles "are darkest where they are thinnest… it gets dark
    at the point where it breaks… destructive interference will occur at all wavelengths."
    (Measured black films are ~5–50 nm, far below any visible wavelength, so the
    near-zero-path-difference limit holds.)
17. Slightly thicker, the arithmetic favors one wavelength (constructive condition
    2nt = (m + ½)λ for the one-flip soap film), and the colors slide as the film drains and
    thins. — OpenStax §3.5, worked soap-bubble example; §27.7.
19. An oil slick on wet pavement runs the same display with a different film (thin-film
    interference; oil-on-water is likewise a one-flip system). — OpenStax §27.7 (oil slicks
    named as the same effect).
20. No pigment anywhere — the color is written by the thickness (structural/thin-film
    color, not absorption by a colorant). — OpenStax §27.7; Exploratorium (above).

### 1.3 source.md anchors (Ep36) — checked

The Ep36 source.md carries the coating/Morpho anchors inherited by Ep37; all verified under
§2.3 below. Its superposition and one-flip/black-spot anchors match claims 5–7 and 14–16.

---

## 2. Ep37 — "What is Iridescence?" (`episodes/thin-film-interference/`)

### 2.1 Special verification — the NEW beat-1 sentence (owner-approved, re-recorded Dec 27)

Verbatim: "Light now reflects twice — off the coating's front and off the glass beneath —
and each reflection flips its wave, crest for trough, off the denser material. The flips
match, so what opposes the two is the journey: the quarter-wave round trip is exactly half
a wavelength, and the reflections arrive opposed and cancel."

**Verdict: CORRECT — the sentence stands for the stack air (n = 1.00) → MgF₂ (n ≈ 1.38) →
glass (n ≈ 1.52).** Step by step:
- Front reflection (air → MgF₂): reflection off a higher-index medium → π (λ/2) phase flip. ✔
- Back reflection (MgF₂ → glass): glass (1.52) is denser than MgF₂ (1.38), so this
  reflection **also** flips. The two flips are equal, so they contribute **zero** relative
  phase — "the flips match." ✔
- The round trip through a quarter-wave layer (optical thickness n·d = λ/4) is 2 × λ/4 =
  λ/2 of optical path — "exactly half a wavelength" — which puts the two reflected waves in
  opposition, and they cancel (to the extent their amplitudes match; with MgF₂'s non-ideal
  index a ~1.3% residue remains — the episode's "about one" percent, claim 7). ✔
- Textbook confirmation with these exact indices: OpenStax's non-reflective-coating
  example uses n₁ = 1.00 (air), n₂ = 1.38, n₃ = 1.52 and states "Both ray 1 and ray 2 will
  have a λ/2 shift upon reflection. Thus, to obtain destructive interference, ray 2 will
  need [a half-wavelength path difference]" — OpenStax, *College Physics* §27.7 (URL in
  §1.2, claim 9). Edmund Optics states the same design rule: optical thickness an odd
  multiple of λ/4 "to achieve the desired path difference of λ/2 between the reflected
  beams," giving a 180° relative phase shift and cancellation —
  https://www.edmundoptics.com/knowledge-center/application-notes/lasers/anti-reflection-coatings

### 2.2 Non-CORRECT claims (full detail)

**Claim 4 — IMPRECISE (minor / terminology; the standard shorthand, strictly optical)**
- Verbatim: "Coat the glass with a transparent layer exactly a quarter of a wavelength
  thick, of a material whose index sits between air's and glass's."
- Correct fact: What is a quarter wavelength is the layer's **optical** thickness,
  n·d = λ/4. The physical thickness is λ₀/(4n) — for MgF₂ at a 550 nm design wavelength,
  ≈ 99.6 nm of material, not 550/4 ≈ 137 nm. (The companion sentence 5b, "the quarter-wave
  round trip is exactly half a wavelength," is correct in the same optical-path sense.)
  Edmund Optics phrases the rule exactly this way: "The optical thickness of the optical
  coating must be an odd integer multiple of λ/4."
- Source: Edmund Optics, Anti-Reflection (AR) Coatings (URL in §2.1).
- Proposed line: "Coat the glass with a transparent layer whose optical thickness is
  exactly a quarter of a wavelength, of a material whose index sits between air's and
  glass's."

**Claim 8 — IMPRECISE (minor; MgF₂ is the closest *workable* index, not a close one)**
- Verbatim: "The classic coating material is magnesium fluoride, durable and close to the
  ideal index…"
- Correct fact: The ideal single-layer index for air on crown glass is √(1.00 × 1.52) ≈
  **1.23**; MgF₂ is **1.38** — a substantial gap, and exactly why the residue is ~1.3%
  rather than zero. MgF₂'s real distinction is that it is the lowest-index **durable,
  depositable** coating material in common use — the closest practical option, since no
  durable solid reaches 1.23. "Durable" and "classic material" are correct; "close to the
  ideal index" overstates the match.
- Sources: Edmund Optics (λ/4 MgF₂, "index of refraction of 1.38 at 550 nm"; ideal-index
  formula n_f = √(n₀·n_s)); residual-reflectance computation R = ((1.38² − 1.52)/(1.38² +
  1.52))² ≈ 1.3%, as worked in https://www.photonica.io/glossary/anti-reflection-coating
- Proposed line: "The classic coating material is magnesium fluoride — durable, and the
  closest to the ideal index that a hard coating gets."

**Claim 13 — IMPRECISE (outcome right; the brown is misattributed to chitin)**
- Verbatim: "Grind a Morpho wing to powder and the blue dies with the grinding — what is
  left is dull brown chitin, the wing's actual material."
- Correct fact: Grinding does destroy the nanostructure and the blue with it, and the
  residue is dull brown — that part is widely reported and stands. But chitin itself is
  **transparent** (the ridge lamellae are described in the primary literature coverage as
  "thin branches of transparent chitin," and the scales are "made of transparent chitin").
  The brown of the ground wing comes from the scales' own dark **melanin** pigment —
  present in the ground scales, where it normally serves as a contrast-enhancing absorber
  under the blue structure. "Dull brown chitin" credits the color to the wrong ingredient —
  in an episode whose closing point is "distances, not ingredients."
- Sources: Stavenga et al., "Brilliant iridescence of Morpho butterfly wing scales…,"
  *J. Comp. Physiol. A* (2016) — scales consist of two chitin layers; "Melanin pigment has
  a contrast-enhancing function in a sub-class of ground scales":
  https://pmc.ncbi.nlm.nih.gov/articles/PMC4841846/ ; New Scientist, "Sheer brilliance"
  (1999), reporting Vukusic & Sambles (Exeter): "thin branches of transparent chitin":
  https://www.newscientist.com/article/1854771-sheer-brilliance/
- Proposed line: "Grind a Morpho wing to powder and the blue dies with the grinding — what
  is left is dull brown: chitin and the scales' own dark pigment, with the structure gone."

**Claim 17 — IMPRECISE (true of a plain stack; Morpho is the famous exception)**
- Verbatim: "And because the reinforcement depends on the angle, the blue moves as you
  move — iridescence, color that will not sit still, the signature of a color made by
  structure rather than by stuff."
- Correct fact: A plain multilayer's reinforced wavelength is angle-dependent, and the
  Morpho's hue does shift — slightly, blue toward violet at a slant. But the Morpho is
  the textbook **exception** to "color that will not sit still": ridge disorder and
  diffraction spread its blue over a ~100°+ viewing range and keep the hue unusually
  stable — the literature describes Morpho blue as "remaining relatively stable over a
  wide range of viewing angles, contrary to the very definition of iridescence." As
  written, the line assigns the butterfly the generic behavior its structure evolved to
  defeat.
- Sources: Chung & Mazur et al., "Reproducing the hierarchy of disorder for
  Morpho-inspired, broad-angle color reflection," *Scientific Reports* 7:46023 (2017) —
  "a bright, blue reflection that remains stable across wide viewing angles… famous for
  remaining relatively stable over a wide range of viewing angles, contrary to the very
  definition of iridescence": https://pmc.ncbi.nlm.nih.gov/articles/PMC5384085/ ;
  New Scientist (above): "Morpho's colour does shift slightly with viewing angle, from
  bright blue to violet… However, Morpho's blue reflects across an angle of around 100°,
  a huge spread for an iridescent colour."
- Proposed line: "And because the reinforcement depends on the angle, the blue shifts as
  you move — toward violet at a slant, even though the butterfly spreads it over a far
  wider angle than any plain stack — iridescence, color that will not sit still, the
  signature of a color made by structure rather than by stuff."

### 2.3 CORRECT claims (compact, with sources)

1. Every bare glass surface reflects about four percent of the light (near-normal
   incidence; the Fresnel figure for air→glass, n ≈ 1.52, is 4.26%). — Edmund Optics:
   "approximately 4% of the light will be reflected at each interface" (URL in §2.1).
2. A zoom lens may present a dozen surfaces. Stands, and conservatively — a 10-element
   lens has 20 air–glass interfaces (episode source.md's own note). — Edmund Optics
   (Fresnel reflections at every interface; multi-element systems).
3. The reflections compound into lost brightness and ghost images. — Edmund Optics: AR
   coatings "increase transmission, enhancing contrast, and eliminating ghost images"; an
   uncoated substrate passes only ~92% per element.
4. (Index-between-media half of claim 4: a coating index between air's and glass's is
   required; ideal = geometric mean √(n₀n_s) ≈ 1.23.) — Edmund Optics, eq. (1).
5. Light reflects twice — off the coating's front and off the glass beneath. — OpenStax
   §27.7 coating example; Edmund Optics Fig. 2.
6. **The new both-flip / quarter-wave round-trip sentence — CORRECT; full verification in
   §2.1.**
7. Reflection falls from four percent to about one. Stands as narration rounding: the
   exact single-layer MgF₂-on-crown residue at the design wavelength is ≈ 1.26–1.3%
   (computed from the Fresnel coefficients; Edmund's λ/4 MgF₂ broadband average is
   R_avg ≤ 1.75% over 400–700 nm), inside the source.md anchor's "≈1%–1.3% per surface."
   — Edmund Optics Table 2; computation in §2.2 claim 8 source.
8. (First half of claim 8: magnesium fluoride is the classic single-layer coating
   material, and it is durable.) — Edmund Optics (§λ/4 MgF₂ standard coating).
9. Stacking several layers tuned to different wavelengths broadens the cancellation until
   the surface reflects almost nothing (broadband multilayer AR: average reflectance
   ≤ 0.4–0.5% across the visible in standard commercial coatings). — Edmund Optics
   Table 2 (VIS 0°: R_avg ≤ 0.4% @ 425–675 nm).
10. The faint purple and green bloom seen tilting a good lens is the coating's small
    residue. — Standard descriptions of coated optics: single-layer residue reads
    magenta/purple (green nulled, red + blue leak); multilayer residue shifts toward
    green — the familiar "purple-green sheen" of coated lenses:
    https://semenklenov.com/journal/lens-coatings-and-optical-aberrations/ ("The faint
    green, purple or amber reflections that remain…"); Edmund Optics (residual
    reflectance rises away from the design wavelength).
11. The saved light is not destroyed — denied its reflection, it goes through, and the
    lens is brighter (negligible coating absorption; AR coatings work by raising
    transmission). — Edmund Optics (above).
12. The blue of a Morpho has no blue in it — no blue pigment; the color is structural. —
    Vukusic & Sambles, via New Scientist: the metallic blue "is a 'structural colour'… not
    to pigments but to the way the millions of tiny scales… interfere with light."
14. The scales' ridges carry shelves (lamellae) of chitin separated by air, spaced about
    180 nanometres apart. Stands as the stack's repeat distance for blue Morpho species:
    chitin lamellae ≈ 70 nm thick separated by ≈ 100 nm of air give a ≈ 170 nm period,
    and the episode source.md anchor gives ≈ 170–180 nm. — New Scientist (above):
    "the layers of chitin are about 70 nanometres thick and are separated by an air space
    around 100 nanometres wide."
15. Each interface reflects a little; the whole stack reinforces one wavelength and
    cancels the rest (multilayer interference; branch count sets brightness — 10–12
    lamellae in M. rhetenor vs 6–8 in M. didius). — New Scientist (above). (Refinement,
    not a defect: Stavenga et al. 2016 show the scale's lower lamina also acts as a thin-
    film reflector contributing to the blue; the script does not claim the ridges act
    alone.)
16. The stack is a far better mirror than one film and can return around seventy percent
    of the blue light that strikes it. Stands with "can": measured on single scales of
    *M. rhetenor*, which reflects 70% of incident blue light (Vukusic & Sambles, Exeter);
    *M. didius* measures ≈ 40%. — New Scientist (above): "M. rhetenor's scale reflects
    70 per cent of the blue light reaching it… The scale from M. didius reflected 40 per
    cent."
18. Peacock feathers, opals and beetle shells run the same machinery in different
    geometries. Stands as a family claim, with the geometries genuinely different: jewel
    beetles use a 1D multilayer stack; peacock barbules a 2D photonic-crystal lattice of
    melanin rods in keratin (~140 nm periodicity); opal a 3D face-centred-cubic array of
    silica spheres producing Bragg diffraction — all periodic nanostructures selecting
    wavelengths by constructive/destructive interference, as the script's "different
    geometries" signals. (Opal's variant is Bragg diffraction from a 3D lattice rather
    than a film stack — same coherent-interference family, not a literal stack of films.)
    — Liu et al., "Bioinspired micro-nano photonic materials," *Chem. Soc. Rev.* 54
    (2025) 8434–8468:
    https://pubs.rsc.org/cs/article/54/18/8434/888207/Bioinspired-micro-nano-photonic-materials
19. Closing framing — interference makes color from how a material is arranged, from
    distances, not ingredients (the definition of structural coloration; the blue itself
    is structural even though Morpho ground scales also carry melanin as a contrast
    absorber). — Vukusic & Sambles (2003), *Nature* 424:852–855, via the sources above.

### 2.4 source.md anchors (Ep37; shared with Ep36) — checked

- MgF₂ n ≈ 1.38 — CORRECT (Edmund Optics: 1.38 at 550 nm).
- Ideal index ≈ 1.23 for crown glass — CORRECT (√(1.00 × 1.52) = 1.233).
- Single-layer MgF₂ residue ≈ 1%–1.3% per surface — CORRECT (1.26% computed at the design
  wavelength).
- Morpho lamellae spacing ≈ 170–180 nm for blue species — CORRECT (see claim 14).
- Measured blue reflectance ≈ 70% for *M. rhetenor*, ≈ 40% for *M. didius* (Vukusic &
  Sambles) — CORRECT (New Scientist report, §2.3 claim 16). The anchor's caution against
  the popular "up to 75%" figure is defensible: 70% is the figure reported for the Exeter
  single-scale laser measurement.
- "A 10-element lens has 20 interfaces" — CORRECT arithmetic (2 surfaces per element).

---

## 3. Notes (not claim verdicts)

- Internal headers are stale by renumbering, not narration: `interference/script.md` calls
  itself "Episode 37," its source.md "(Ep39)," and `thin-film-interference/script.md`
  "Episode 38." This audit follows the assigned numbering (Ep36/Ep37). No factual claim in
  either narration depends on these numbers.
- No claim in either episode was found WRONG. All seven non-CORRECT items are IMPRECISE —
  three minor/terminology-level (Ep36 #13; Ep37 #4, #8) and four worth an owner's eye if a
  re-record ever happens anyway (Ep36 #11 "a few wavelengths," Ep36 #18 magenta, Ep37 #13
  brown chitin, Ep37 #17 Morpho angle stability). All proposed lines are proposals only.

---

# Fact-check — Light and Perception: Ep38 Polarization, Ep39 Scattering

Date: 2026-12-27. Scope: `episodes/polarization/script.md` + `source.md` + on-screen text in
`panels.py` (titles + caption narration, which reproduces the script verbatim), and the same
three files for `episodes/scattering/`. Method: every checkable factual claim (numbers,
angles, percentages, size thresholds, named laws/effects, mechanisms) extracted and verified
against primary/authoritative web sources, cited per claim. Verdicts: CORRECT / IMPRECISE /
WRONG. Corrected lines are PROPOSALS only — no script was edited.

Scope notes:
- No Henyey–Greenstein (or any phase-function formula) claim appears in Ep39's script,
  source.md or panels.py — nothing to verify there.
- No percentage figure is spoken in either episode; all quantities are in words
  ("about half", "fifty-three", "one part in a hundred thousand").
- Ep38 Beat 2's "Episode Seventy-Two" Fresnel reference is **excluded from the tally**:
  script.md's own header records it as a known inaccuracy retained by the owner's
  Dec 26, 2026 veto (Fresnel material is Ep31/Ep32 in the current order). Not re-raised.
- File-header episode numbers in script.md/source.md (Ep39/Ep40/Ep41) are stale
  pre-renumber metadata, not narration or on-screen text — not counted.

---

## Ep38 — "What is Polarization?" (polarization)

**Claim count: 24 — CORRECT 19, IMPRECISE 4, WRONG 1**

### Non-CORRECT claims (full detail)

#### 38-1 — WRONG — glare off a showroom window "lying flat"
- Verbatim (Beat 2): "The shine off a lake, a wet road, a showroom window is not just bright
  light; it is organized light, its swings lying flat."
- Correct fact: reflection polarizes light **parallel to the reflecting surface** (the
  s-component, electric field perpendicular to the plane of incidence). That is horizontal
  only when the surface is horizontal (lake, wet road). A showroom window is a **vertical**
  surface, so its reflected glare is polarized within the vertical plane of the glass —
  roughly vertical, not lying flat — and a vertical-axis sunglass lens would not block it
  the way the surrounding passage implies.
  Sources: Photonica, "s- and p-Polarization" — s field is perpendicular to the plane of
  incidence "and so parallel to the surface," s reflects more at every oblique angle:
  https://www.photonica.io/glossary/s-and-p-polarization ; MIT Computational Photography
  book — reflection off a non-metallic surface partially polarizes "parallel to the surface":
  https://people.csail.mit.edu/fredo/comp-photo-book/02-fundamentals-01-light-and-physics.html
- Proposed line (proposal only): "The shine off a lake, a wet road is not just bright light;
  it is organized light, its swings lying flat." (Drop "a showroom window" from this
  sentence; the shop window in Beat 3 still works, because there the filter is *rotated*
  to match whatever direction the glass polarizes.)

#### 38-2 — IMPRECISE — reflected swings "herded toward the horizontal" (unqualified)
- Verbatim (Beat 2): "The swing that lies in the surface reflects more strongly than the
  swing against it — so reflected light leaves already partly polarized, its swings herded
  toward the horizontal."
- Correct fact: the first clause is right (s, the in-surface swing, reflects more strongly
  than p at every oblique angle). But the surviving direction is **parallel to the surface**,
  not "toward the horizontal" in general — horizontal follows only for the horizontal
  surfaces the episode then discusses. As a general statement about "a slanted surface"
  it over-generalizes (see 38-1 for where it breaks).
  Sources: https://www.photonica.io/glossary/s-and-p-polarization ;
  https://www.photonica.io/glossary/fresnel-equations ("The s reflectance is the larger at
  every angle")
- Proposed line: "…so reflected light leaves already partly polarized, its swings herded
  along the surface — lying flat and horizontal on a lake or a road."

#### 38-3 — IMPRECISE — phone screen presented as *the* LCD mechanism
- Verbatim (Beat 4): "One more gate rides in your pocket: a phone screen's light passes a
  polarizer, then a liquid crystal that twists its swing through a second, crossed
  polarizer — the pixel is lit. A voltage untwists the crystal, the crossed gate refuses
  the light, and the pixel dims to black. Brightness there is a polarization angle set
  by a voltage."
- Correct fact: the mechanism described is exactly the classic **normally-white twisted-
  nematic (TN) LCD**: no voltage → the 90° twist rotates the polarization through the
  crossed analyzer → bright; voltage → molecules untwist → blocked → black, with grays in
  between. But it is not how every phone screen works: many phones are OLED/AMOLED, whose
  pixels emit their own light with **no liquid crystal and no backlight shutter at all**,
  and other LCD modes (IPS/VA) move the crystal differently. source.md itself flags this
  ("if a qualifier is wanted, 'in the classic arrangement' is the two-word fix").
  Sources: Measurement, Instrumentation and Sensors Handbook, ch. 92 (TN off-state passes
  the crossed exit polarizer; applied voltage removes the rotation and the light is blocked):
  https://pro-instcontrol.github.io/books/read/the-measurement-instrumentation-and-sensors-handbook/ch92-liquid-crystal-displays/ ;
  Orient Display (OLED pixel emits its own light; "no backlight, no liquid crystal"):
  https://orientdisplay.com/knowledge-base/display-technologies/oled-pmoled-vs-amoled/
- Proposed line: "One more gate rides in your pocket — in a classic liquid-crystal screen:
  its light passes a polarizer, then a liquid crystal that twists its swing through a
  second, crossed polarizer — the pixel is lit. A voltage untwists the crystal, the crossed
  gate refuses the light, and the pixel dims to black. Brightness there is a polarization
  angle set by a voltage."

#### 38-4 — IMPRECISE — clouds' light called flatly "unpolarized"
- Verbatim (Beat 3): "…so the filter darkens that region while the clouds, whose light is
  unpolarized, stay bright against it."
- Correct fact: cloud light is **hardly / only weakly polarized**, not strictly unpolarized:
  single Mie scattering by droplets can polarize, and it is chiefly multiple scattering
  inside the cloud that depolarizes the light to a low degree of polarization. The visual
  conclusion (filter darkens sky, clouds stay comparatively bright) is right.
  Sources: LibreTexts, Practical Meteorology §22.4 (cloud-droplet scattering regime;
  sky polarization maximum on the 90° arc):
  https://geo.libretexts.org/@api/deki/pages/10197/pdf/22.4%253A%2bScattering.pdf?stylesheet=default ;
  standard polarizer references state the contrast effect as clouds being "hardly polarized"
  rather than unpolarized (see e.g. the Rayleigh-sky treatment at
  https://en.wikipedia.org/wiki/Rayleigh_sky_model , multiple scattering keeps skylight
  itself below full polarization).
- Proposed line: "…so the filter darkens that region while the clouds, whose light is
  barely polarized, stay bright against it."

#### 38-5 — IMPRECISE (minor) — "Two clear sheets of plastic"
- Verbatim (Beat 1): "Two clear sheets of plastic, and between them, darkness on demand."
- Correct fact: polarizing sheet is not clear like glass — a single real sheet transmits
  only ≈38–42% of unpolarized light (source.md's own production note) and looks gray-tinted;
  the 50% figure is the *ideal* polarizer. The crossed-pair darkness itself is correct.
  Sources: source.md (in-project fact record: real sheet polarizers pass ≈38–42%, do not
  print 50%); ideal-polarizer half rule:
  https://www.chathonu.com/learn/topic-physics-polarization.html
- Proposed line: "Two tinted sheets of plastic, and between them, darkness on demand."

### CORRECT claims (compact, with sources)

1. Light is a transverse wave; its electric field swings perpendicular ("square") to the
   direction of travel, and which way it swings is the polarization. — MIT Comp Photo;
   Honu/OpenStax-based polarization notes.
   https://people.csail.mit.edu/fredo/comp-photo-book/02-fundamentals-01-light-and-physics.html ;
   https://www.chathonu.com/learn/topic-physics-polarization.html
2. Sunlight and lamplight are unpolarized — field direction a rapidly varying jumble, no
   preferred orientation. — Same sources as 1.
3. A (dichroic sheet) polarizer passes the field component along its axis and absorbs the
   rest. — Honu notes (component along transmission axis passes, perpendicular absorbed).
4. **"About half gets through" an ideal polarizer for unpolarized light, and the emergent
   light is polarized** — CORRECT as worded. Ideal value is exactly 1/2 (average of cos²θ
   over all orientations); narration says "about half," which also covers real sheets.
   https://www.chathonu.com/learn/topic-physics-polarization.html
5. Malus's law: through a second, turned polarizer the intensity falls as the square of the
   cosine of the angle; at 45° half, at 90° (crossed) ideally zero — narration's "essentially
   nothing" correctly covers real-sheet leakage. — Same source as 4 (I = I₀cos²θ table).
6. At a slanted dielectric surface the two polarizations reflect unequally (Fresnel).
   https://www.photonica.io/glossary/fresnel-equations
7. The in-surface swing (s) reflects more strongly than the in-plane swing (p) at every
   oblique angle. — https://www.photonica.io/glossary/s-and-p-polarization
8. **Brewster's angle ≈ 53° on water** — arctan(1.33) = 53.06°. —
   https://www.photonica.io/glossary/brewster-angle
9. **Brewster's angle ≈ 56° on glass** — arctan(1.5) = 56.31° (56.7° at n = 1.52; "about
   fifty-six" is the right rounding for ordinary glass). — Same source as 8;
   https://en.wikipedia.org/wiki/Brewster's_angle
10. At Brewster's angle the weaker (p) reflection falls to exactly zero and the reflected
    light is completely polarized (pure s). — Same sources as 8–9.
11. A vertical-axis polarizer passes ordinary unpolarized scene light at (about) its usual
    half while blocking horizontally polarized glare almost entirely; that — not mere dark
    glass — is the mechanism of polarized sunglasses (vertical transmission axis, glare from
    horizontal surfaces horizontal). —
    https://www.chathonu.com/learn/topic-physics-polarization.html (sunglasses passage);
    https://www.photonica.io/glossary/s-and-p-polarization (glare from water/roads is
    s-polarized, horizontal for horizontal surfaces; sunglasses use vertical polarizers).
12. A polarizing filter is the one filter software still cannot fake: a photograph does not
    record polarization, so controlling it at exposure (esp. removing reflections) cannot
    be replicated in post. — https://en.wikipedia.org/wiki/Polarizing_filter_(photography)
13. Rotating the filter can dial water/glass reflections down until the surface goes
    effectively transparent (fish under a stream, goods behind a shop window). — Same
    source as 12; reflection-polarization sources in 11.
14. **Skylight 90° from the sun is strongly polarized**, so a polarizer darkens that band
    most — CORRECT: degree of polarization is maximal on the 90° band (≈80% in a clear
    Rayleigh sky). — https://en.wikipedia.org/wiki/Rayleigh_sky_model ;
    https://link.springer.com/article/10.1007/s00359-022-01545-2 (DoP highest at 90°,
    0.75 under optimal conditions).
15. Circular polarizer = linear polarizer + a layer (quarter-wave plate) that sets the
    transmitted light rotating (circularly polarized). —
    https://www.grainmag.com/blog/posts/linear-vs-circular-polarizer-metering/
16. A plain linear polarizer can confuse AF and metering in cameras that split the beam
    internally (polarization-sensitive semi-silvered/beam-splitter mirror feeds AF and
    metering sensors) — the standard reason circular polarizers exist for SLRs. —
    Same source as 15.
17. Beat titles / on-screen headings ("The Wave Has a Direction", "Reflection Polarizes",
    "The Photographer's Filter", "The Screen in Your Pocket") contain no further checkable
    factual claims.

*Non-factual observation (not in tally): Beat 3 (script.md and panels.py) spells
"dialled" — British spelling, against the series' American-spelling rule for show text.*

---

## Ep39 — "What is Scattering?" (scattering)

**Claim count: 24 — CORRECT 22, IMPRECISE 2, WRONG 0**

### Non-CORRECT claims (full detail)

#### 39-1 — IMPRECISE — scattering defined as leaving the photon wholly unchanged
- Verbatim (Beat 1): "That is scattering: light redirected. The photon is not used up, and
  it is not changed. It leaves with exactly the color it arrived with; it just leaves in a
  new direction." (Restated in Beat 4: "Scattering does not destroy light; it moves it.")
- Correct fact: this is exactly true for the **elastic** scattering this episode covers —
  Rayleigh and Mie scattering keep the photon's energy/frequency/color. Stated as the
  definition of scattering *in general* it is too broad: **Raman scattering is inelastic**
  scattering in which the photon gains or loses energy and leaves at a different color
  (≈1 in a million scattered photons in the classic account). source.md records Raman as
  deliberately withheld; the fix is a scope word, not a mechanism change.
  Sources: https://en.wikipedia.org/wiki/Raman_scattering ("most photons are elastically
  scattered (Rayleigh)… the scattered photons have the same energy… a smaller fraction can
  be scattered inelastically"); LibreTexts, Raman Scattering §19.2 (Rayleigh elastic, same
  wavelength; Raman inelastic, wavelength increases/decreases):
  https://eng.libretexts.org/@api/deki/pages/8291/pdf/19.2%253A%2bRaman%2bScattering.pdf
- Proposed line: "That is scattering: light redirected. In the kinds this episode covers,
  the photon is not used up, and it is not changed. It leaves with exactly the color it
  arrived with; it just leaves in a new direction." (Beat 4's restatement then reads true
  in the same scope.)

#### 39-2 — IMPRECISE — milk's whiteness: "particles the size of a wavelength"
- Verbatim (Beat 3): "Milk is white for the same reason a cloud is: droplets and particles
  the size of a wavelength, scattering every color alike."
- Correct fact: the family resemblance is right (wavelength-independent scattering +
  no selective absorption → white), but milk's scatterers are not uniformly
  wavelength-sized, and the mechanism leans on **multiple** scattering: fat globules run
  0.1–20 µm, average ≈3–4 µm — several wavelengths across (Mie, like cloud droplets) —
  while casein micelles average ≈150 nm (0.15 µm), *smaller* than any visible wavelength
  and slightly blue-favoring on their own. Milk's white is owed to multiple light scattering
  from the fat globules **and** the casein micelles together (a photon is scattered
  thousands of times before escaping).
  Sources: Colloids in Milk Products, Chimia 62 (2008) 783–788 — fat droplets 3–5 µm,
  casein micelles ≈0.2 µm, "white color to multiple light scattering mainly from the
  colloidal fat globules and the casein micelles":
  https://www.chimia.ch/chimia/article/download/2008_783/3851 ; Tetra Pak Dairy Processing
  Handbook figures via https://news.fermi.ai/academic-success/why-milk-looks-white
  (fat 0.1–20 µm, avg 3–4 µm; micelles avg ≈150 nm).
- Proposed line: "Milk is white for a cousin of the same reason: fat droplets micrometers
  across scatter every color alike, and light bounced again and again through them and
  the smaller protein particles comes back out white."

### CORRECT claims (compact, with sources)

1. Scattering = light redirected when it meets a molecule, droplet or dust grain; size of
   the scatterer vs wavelength decides how strongly each color is scattered and where the
   light goes. — https://www.photonica.io/glossary/rayleigh-scattering ;
   https://www.photonica.io/glossary/mie-scattering
2. A beam in a dark room is visible from the side only because light is scattered toward
   the eye along the way; with no scattering it would be invisible until it hit something.
   — Standard Tyndall/beam account; consistent with sources in 1.
3. Visible light runs about 400–700 nm. — NASA:
   https://science.nasa.gov/earth/earth-observatory/how-to-interpret-a-false-color-satellite-image
   ("Visible light comes in wavelengths of 400 to 700 nanometers")
4. **Rayleigh regime: scatterers far smaller than the wavelength — smaller than about a
   tenth of it** — CORRECT: Rayleigh applies for particle size < 1/10 of the wavelength
   (size parameter x ≪ 1). Air molecules (≈0.3 nm) qualify by three orders of magnitude. —
   https://en.wikipedia.org/wiki/Rayleigh_scattering ("particle size < 1/10 of wavelength")
5. Rayleigh scattering is named for Lord Rayleigh, who worked out the mathematics of
   skylight in the 1870s (1871 sky paper; molecular form 1899). — Same source as 4.
6. **λ⁻⁴ law**: scattering strength ∝ inverse fourth power of wavelength; **halving the
   wavelength multiplies scattering 16×** (2⁴). — Same source as 4.
7. **Blue is scattered several times more than red** — CORRECT and well-hedged:
   (700/450)⁴ ≈ 5.9× for blue 450 nm vs red 700 nm. — Same source as 4.
8. Scattered blue arriving from all over the sky is why the sky is blue; violet is
   scattered even more, but sunlight contains less violet and the eye is far less
   sensitive to it, so the sky reads blue, not violet. — Same source as 4 (article's own
   three-factor account: solar spectrum, λ⁻⁴ scattering, human visual response).
9. **Per-meter fraction ≈ one part in a hundred thousand** — CORRECT as worded ("about"):
   at atmospheric pressure, ≈10⁻⁵ of the light is scattered per meter of travel (derived
   in the source at 532 nm green; the figure is wavelength-dependent, which "about"
   carries — flagged in source.md). — Same source as 4.
10. Mie regime: at about the wavelength or larger the fourth-power rule lets go. Mie
    worked it out in **1908**, solving the full (Maxwell) equations for a single sphere. —
    https://www.photonica.io/glossary/mie-scattering ("solved exactly by Gustav Mie in
    1908 from Maxwell's equations… particle radius comparable to or larger than the
    wavelength")
11. Cloud/fog droplets are micrometers across (typical ≈10 µm; AMS: cloud drops "a few
    micrometers to a few tens of micrometers") against light's fraction of a micrometer
    (0.4–0.7 µm). — https://glossary.ametsoc.org/wiki/fog-drop/ ;
    https://www.photonica.io/glossary/mie-scattering (fog/cloud droplets 1–20 µm)
12. Mie-regime scattering depends only weakly on wavelength: red, green and blue scatter
    about equally, scattered light keeps the incident color, and clouds are white
    (gray when thick/shadowed). Fog is the same physics at ground level — all colors
    scattered, view cut short. — Same source as 10.
13. Mie scattering throws more light forward than backward, and the forward bias grows
    with particle size. — Same source as 10 ("concentrated in the forward direction").
14. Forward throw explains headlight bloom in fog and the whitening of the sky near the
    sun even on a clear day — circumsolar whitening is documented as forward scattering
    by aerosols/haze. — Long (2010), Open Atmospheric Science Journal, via PNNL:
    https://www.pnnl.gov/publications/correcting-circumsolar-and-near-horizon-errors-sky-cover-retrievals-sky-images
15. Sunset: with the sun low the direct beam takes a long path, Rayleigh scattering
    removes its blue along the way, and the sun itself goes yellow → orange → red while
    the sky away from it keeps the scattered-out blue. — 
    https://en.wikipedia.org/wiki/Rayleigh_scattering (twilight: direct sunlight missing
    its scattered blue takes "a yellowish to reddish hue")
16. Beat titles / on-screen headings ("Light, Sent Elsewhere", "The Small End: Rayleigh",
    "The Large End: Mie", "The Sunset") contain no further checkable factual claims.

---

## Totals for this scope

| Episode | Claims | CORRECT | IMPRECISE | WRONG |
|---|---|---|---|---|
| Ep38 Polarization | 24 | 19 | 4 | 1 |
| Ep39 Scattering | 24 | 22 | 2 | 0 |
| **Both** | **48** | **41** | **6** | **1** |

Headline traps all verified CORRECT as worded: Ep38's "about half" through an ideal
polarizer (exactly 1/2, hedged), Malus's cos² law, Brewster ≈53° water / ≈56° glass with
p-reflection exactly zero, skylight strongly polarized 90° from the sun; Ep39's
Rayleigh threshold (≈1/10 of the wavelength), λ⁻⁴ with the 16× halving, blue ≈6× red
("several times"), ≈10⁻⁵ scattered per meter, cloud/fog droplets in micrometers vs
light's fraction of a micrometer, Mie wavelength-independence and forward throw, and the
sunset reddening mechanism. The single WRONG claim is Ep38's showroom-window glare
"lying flat" (38-1).

---

# Fact-Check — Light and Perception, Ep40 Absorption & Ep41 Rainbow

Auditor scope: ONLY Ep40 "What is Absorption?" (`episodes/absorption/`) and Ep41 "What is a Rainbow?" (`episodes/rainbow/`).
Material read in full: each episode's `script.md` and `source.md`, plus on-screen text — the subtitle panels (`panels/*.ass`, which carry lines the condensed `script.md` omits, e.g. the named Beer–Lambert history and the Kubelka–Munk line) and the graphic chips in `make_clips.py` (e.g. "42 Degrees — Red", "40 Degrees — Violet", "51 Degrees", "Red + Green = Yellow"). Panel-only claims are flagged [panels]; chip claims duplicate narration claims and are not double-counted.
Method: every checkable factual claim extracted and verified against primary/authoritative web sources, cited per claim. Verdicts: CORRECT / IMPRECISE / WRONG. Corrected lines are PROPOSALS only, in the episode's voice, American "color". No scripts were edited.

**Headline: no WRONG claims in either episode.** All traps named in the brief (Beer–Lambert halving, Bouguer starlight origin, 42°/40° primary, ~51° secondary with red innermost, Alexander's band mechanism, water index range) check out. The findings are precision issues only.

---

## Ep40 — "What is Absorption?" (episodes/absorption)

**Claim count: 23 — CORRECT 17 · IMPRECISE 6 · WRONG 0**

### Non-CORRECT claims (full detail)

#### A5 — IMPRECISE — the "miss" photon's fate is stated as a strict binary
- Quote (Beat 1): "Match, and the photon is gone. Miss, and the light passes through or bounces off untouched."
- Correct fact: The match/miss picture is the textbook resonance account, but in real materials absorption is *probabilistic*, not pass/fail per photon: molecules absorb across broad bands around each energy gap (each electronic level carries many vibrational/rotational sub-levels), so a photon inside a band has a probability of being absorbed per unit path — which is exactly why Beat 3's halving-per-slice works. A non-absorbed photon can also be *scattered* (redirected), a third fate the sentence omits, and scattering is this section's own preceding topic. LibreTexts states the source account the script follows ("photons that match the energy gap… are absorbed… Other photons transmit unaffected") but also, in the spectroscopy literature generally, molecular absorption is a broad band, not a line.
- Sources: LibreTexts, "Different types of Spectroscopy" — https://chem.libretexts.org/@api/deki/pages/545439/pdf/1.3%253A%2bDifferent%2btypes%2bof%2bSpectroscopy.pdf ; Scholr, "Beer-Lambert law and absorbance" (broad-band absorption in molecules) — https://scholr.com/mcat/organic-chemistry/absorption-spectra/absorption-spectroscopy
- Proposed line: "Match, and the photon can be gone. Miss, and the light is not kept: it passes through, bounces off, or is scattered on its way, its color untouched."

#### A9 — IMPRECISE — chlorophyll absorbs green "only weakly" overstates the weakness
- Quote (Beat 2): "it takes in blue and red light strongly, harvesting their energy to power photosynthesis, and absorbs the green in between only weakly." (Also: "green is what it keeps least.")
- Correct fact: The *relative* claim is right — green is absorbed least, and that is why leaves look green. But in absolute terms a real leaf absorbs a *substantial* share of its green light (green absorptance is high, just lower than the near-total absorption of blue and red); green photons penetrate deeper into the leaf and still drive photosynthesis. "Only weakly" invites the common misconception that leaves barely absorb green at all. (Peaks, for the record: chlorophyll a ≈430/662 nm, b ≈453/642 nm in solvent — matching source.md.)
- Sources: "Why a leaf looks green" (green is the valley, but "a real leaf absorbs a substantial fraction of green wavelengths") — https://phloempath.com/essays/green-leaf.html ; ScienceInsights, "How Does Light Wavelength Affect Photosynthesis?" ("a leaf actually absorbs most of the green light that hits it, just less than red or blue") — https://scienceinsights.org/how-does-light-wavelength-affect-photosynthesis/
- Proposed line: "it takes in blue and red light strongly, harvesting their energy to power photosynthesis, and absorbs the green in between less — less, not little: a leaf still keeps much of its green, just less than the rest."

#### A11 — IMPRECISE — the lemon account omits violet absorption and the reflected yellow wavelengths
- Quote (Beat 2): "its skin absorbs the blue and lets the red and green go, and red with green is the mixture your visual system reads as yellow."
- Correct fact: A yellow pigment absorbs blue **and violet**, and reflects yellow, green **and** red light. The lemon therefore also reflects actual yellow wavelengths (~570–590 nm); its color is not produced *only* by a red+green mixture. The red+green→yellow perception claim itself is correct, and the chip "Red + Green = Yellow" is correct as additive mixing — the narration's absorption list is simply incomplete.
- Sources: Britannica, "Why do pigments that absorb blue and violet light appear yellow or orange?" (yellow pigment "absorbs blue and violet light… while reflecting yellow, green, and red light. The reflected green and red light additively combine to produce the perception of yellow") — https://mendel-preview.dev-ext.britannica.com/science/Why-do-pigments-that-absorb-blue-and-violet-light-appear-yellow-or-orange ; PaintSwirl, "Why Blue and Yellow Make Green" (yellow pigment "mainly absorbs blue and violet") — https://www.paintswirl.com/blog/why-blue-and-yellow-make-green
- Proposed line: "its skin absorbs the blue and violet and lets the rest go — red, green, and the yellow light itself — and red with green is the mixture your visual system reads as yellow."

#### A15 — IMPRECISE — "two knobs" omits the material's own absorptivity
- Quote (Beat 3): "Two knobs set the rate: thickness — how far the light travels — and concentration — how much absorbing stuff is in the way."
- Correct fact: The Beer–Lambert law is A = εcl: absorbance depends on **three** factors — the substance's own molar absorptivity (ε, how greedy the material is per unit concentration), concentration (c), and path length (l). Thickness and concentration are the two knobs you can turn *for a given liquid*; ε is fixed by the choice of absorbing substance and wavelength. As written, a listener could conclude any two liquids at equal thickness/concentration absorb equally.
- Source: LibreTexts, "Different types of Spectroscopy" (A = εlc, ε "a property of the substance at that wavelength") — https://chem.libretexts.org/@api/deki/pages/545439/pdf/1.3%253A%2bDifferent%2btypes%2bof%2bSpectroscopy.pdf
- Proposed line: "For any one liquid, two knobs set the rate: thickness — how far the light travels — and concentration — how much absorbing stuff is in the way."

#### A22 — IMPRECISE — a renderer's surface color is not *only* its absorption list
- Quote (Beat 4): "In a simulation, a surface's color is nothing but its absorption list written per wavelength: reflect what you do not absorb, and the reflected remainder is the color."
- Correct fact: "Reflect what you do not absorb" holds only for an opaque surface with no transmission. In general the unabsorbed remainder can be reflected, **transmitted**, or scattered back after traveling inside the material — and how much comes back, and in which directions, is set by scattering as well as absorption. That is precisely why the paint model the same beat cites, Kubelka–Munk, needs **two** per-wavelength constants per pigment — an absorption coefficient K *and* a scattering coefficient S — to predict reflectance. Absorption alone does not determine the reflected remainder.
- Source: Wikipedia, "Kubelka–Munk theory" (two-stream model built on a coating's "absorption and remission (back-scattering) coefficients"; remission is a function of the ratio a₀/r₀) — https://en.wikipedia.org/wiki/Kubelka-Munk_theory
- Proposed line: "In a simulation, a surface's color starts from its absorption list written per wavelength, folded with how it scatters: reflect what you do not absorb or pass through, and the reflected remainder is the color."

#### A23 — IMPRECISE — absorbed energy does not *always* leave as heat; "whole fate" overclaims
- Quotes: [panels, Beat 4] "What is absorbed leaves the light's story as heat, and the program stops tracking it." And (Beat 4): "Scattering redirects, absorption retires — together they are the whole fate of light in matter."
- Correct fact: Beat 1's version is properly hedged ("most often as plain heat" — CORRECT, see A2), but the Beat 4 panel line drops the hedge. Absorbed energy can also be re-emitted as new light (fluorescence/phosphorescence, at a longer wavelength) or stored chemically — the episode itself uses the chemical case in Beat 2 (photosynthesis). Likewise scattering + absorption are not literally the *whole* fate of light in matter: re-emission (fluorescence, and thermal emission) is a third outcome. In a renderer the simplification is standard practice, but as a physics statement it needs the hedge Beat 1 already has.
- Source: Wikipedia, "Fluorescence" ("a photon… is absorbed by a molecule, exciting it to a higher energy level, followed by the emission of light… The emitted light may have a longer wavelength") — https://en.wikipedia.org/wiki/Fluorescence
- Proposed lines: "What is absorbed mostly leaves the light's story as heat — a little can come back out as new, longer-wavelength light — and the program stops tracking it." / "Scattering redirects, absorption retires — together they govern almost the whole fate of light in matter."

### CORRECT claims (compact, with sources)

- **A1** Absorption = matter takes up a photon's energy and keeps it as internal energy. — LibreTexts spectroscopy (energy-gap absorption/excitation): https://chem.libretexts.org/@api/deki/pages/545439/pdf/1.3%253A%2bDifferent%2btypes%2bof%2bSpectroscopy.pdf
- **A2** Absorbed energy becomes internal energy, "most often plain heat" (hedge saves it; photochemistry/fluorescence are the minority fates). — Same LibreTexts source; fluorescence as the exception: https://en.wikipedia.org/wiki/Fluorescence
- **A3** A black car roof in summer sun heats up by absorption (dark surfaces absorb most visible light and convert it to heat). — Standard consequence of A1/A2; no source disputes it.
- **A4** A photon is absorbed when its energy matches a step the material can make — an electron jump (UV/visible) or a vibration (infrared). — LibreTexts: "photons that match the energy gap of the molecules present… are absorbed in order to excite the molecule"; Scholr (UV–vis promotes electrons, IR excites vibrations): https://scholr.com/mcat/organic-chemistry/absorption-spectra/absorption-spectroscopy
- **A6** The absorption spectrum is a substance's fingerprint; measuring which wavelengths it absorbs identifies it (absorption spectroscopy). — LibreTexts (absorption spectrum obtained from attenuation; characteristic patterns identify substances): https://chem.libretexts.org/@api/deki/pages/545439/pdf/1.3%253A%2bDifferent%2btypes%2bof%2bSpectroscopy.pdf
- **A7** You see the wavelengths a thing did *not* absorb ("the ones it refused"); transmitted/reflected color is complementary to the absorbed color. — LibreTexts worked example (absorbed green → sample appears the complementary color): same URL as A6.
- **A8** Chlorophyll absorbs blue and red strongly and harvests that energy for photosynthesis. — Phloem Path (chlorophyll a ≈430/662 nm, b ≈453/642 nm; blue/red kept, energy is "the point of the molecule"): https://phloempath.com/essays/green-leaf.html
- **A10** The leaf looks green because green escapes (reflected and transmitted), not because the leaf makes green light. — Phloem Path ("The green you see is the light the leaf did not keep"): https://phloempath.com/essays/green-leaf.html
- **A12** Sunglasses, dyes, inks and colored filters are manufactured absorption, chosen for the wavelengths they remove [partly panels]. — LibreTexts (sunglasses/filters/dyes as designed absorbers is the standard optics application; absorption determines transmitted color): https://chem.libretexts.org/@api/deki/pages/545439/pdf/1.3%253A%2bDifferent%2btypes%2bof%2bSpectroscopy.pdf
- **A13** [panels] Absorption does not bend or redirect light; the absorbed photon does not come back in another direction the way scattered light does. — True of the absorbed photon itself (fluorescence emits a *new* photon; see A23); consistent with the absorption/scattering distinction in Wikipedia, "Attenuation coefficient": https://en.wikipedia.org/wiki/Attenuation_coefficient
- **A14** Halving per equal slice — ½, ¼, ⅛ — each equal slice removes the same fraction, so intensity dies away exponentially. — Wikipedia, "Beer–Lambert law" (exponential dependence / geometric progression; equal thicknesses remove equal fractions): https://en.wikipedia.org/wiki/Beer-Lambert_Law
- **A16** Double the thickness has the same effect as double the concentration (absorbance ∝ c·l; both double the exponent). — Wikipedia, "Beer–Lambert law": https://en.wikipedia.org/wiki/Beer-Lambert_Law ; LibreTexts (A = εlc): https://chem.libretexts.org/@api/deki/pages/545439/pdf/1.3%253A%2bDifferent%2btypes%2bof%2bSpectroscopy.pdf
- **A17** This combined law is the Beer–Lambert law. — Wikipedia, "Beer–Lambert law": https://en.wikipedia.org/wiki/Beer-Lambert_Law
- **A18** History [script + panels]: found first in starlight dimming through the atmosphere (Bouguer, 1729, *Essai d'optique* — he used variations in the observed intensity of known stars and found exponential/geometric-progression attenuation), Lambert gave it mathematical form (*Photometria*, 1760), Beer found the concentration term in colored solutions (1852). The "starlight" wording in the brief's trap list is CORRECT, not an error. — Wikipedia, "Beer–Lambert law", History section: https://en.wikipedia.org/wiki/Beer-Lambert_Law
- **A19** [panels] A single extinction coefficient adds what scattering removes to what absorption removes; to the beam, both losses look the same. — Wikipedia, "Attenuation coefficient" ("The attenuation coefficient of a volume is the sum of absorption coefficient and scattering coefficients… Just looking at the narrow beam itself, the two processes cannot be distinguished"): https://en.wikipedia.org/wiki/Attenuation_coefficient
- **A20** Subtractive mixing is absorption: layer pigments and the returning light is what neither absorbed, so mixed paints darken. — PaintSwirl ("The mixture absorbs everything the first paint absorbs *and* everything the second one absorbs… That is subtractive mixing, and it is the reason paint mixtures tend to get darker"): https://www.paintswirl.com/blog/why-blue-and-yellow-make-green
- **A21** [panels] The Kubelka–Munk model exists to predict the result of pigment mixing. — Wikipedia, "Kubelka–Munk theory" (models "the appearance of paint films… how the color of a substrate is changed by the application of a coat of paint"): https://en.wikipedia.org/wiki/Kubelka-Munk_theory

---

## Ep41 — "What is a Rainbow?" (episodes/rainbow)

**Claim count: 25 — CORRECT 22 · IMPRECISE 3 · WRONG 0**

Angle cross-check against production's traced values (brief: R/G/B traced at 42.32°/41.78°/41.35° primary; secondary red innermost 50.46°): narration's rounded "about forty-two" (red), "about forty" (violet) and "about fifty-one" (secondary) are all within the standard published ranges — primary red 42.4°, violet 40.6°; secondary red 50.4°, violet 53.6° — so all three narration angles are CORRECT as spoken. Water index in source.md (n ≈ 1.331 red → 1.343 violet) also matches published tables (1.3311 @656 nm, 1.3435 @405 nm).

### Non-CORRECT claims (full detail)

#### R4 — IMPRECISE — "round as a marble" is true only of small drops
- Quote (Beat 2): "So take one raindrop — round as a marble — and one ray of sunlight arriving from behind you."
- Correct fact: Only small raindrops are spherical: drops under ~1 mm radius keep a roughly round shape because surface tension wins. Larger falling drops (2–3 mm and up) are flattened by air pressure on their underside into a hamburger-bun shape — round on top, flat on the bottom — and drops beyond ~4.5 mm distort and break up. The spherical-drop model is the right idealization for the ray trace that follows (and the drops that dominate a bow are small), but as a flat statement about "one raindrop" it is size-dependent.
- Sources: NASA GPM, "The Anatomy of a Raindrop" ("Small raindrops, less than 1 millimeter… retain a roughly rounded shape… Drops that are 2 to 3 millimeters… its shape becomes flattened, like a sandwich bun"): https://gpm.nasa.gov/education/node/198 ; USGS, "Raindrop shape is determined by drop size, and air resistance" ("Small raindrops (radius < 1 millimeter) are spherical; larger ones assume a shape more like that of a hamburger bun"): https://www.usgs.gov/media/images/raindrop-shape-determined-drop-size-and-air-resistance
- Proposed line: "So take one raindrop — nearly round, the small ones round as a marble — and one ray of sunlight arriving from behind you."

#### R16 — IMPRECISE — "sun higher than 42° → no bow at all" needs the ground-level qualifier
- Quote (Beat 3): "And the sun has to be low: lift it higher than forty-two degrees, and the whole circle sinks below the horizon. No bow at all."
- Correct fact: True **from level ground**: with the sun above ~42°, the antisolar point sits more than 42° below the horizon and the entire primary circle is below it. But the same beat has just said the full circle shows from a plane — and from altitude, with sunlit drops below eye level, a bow (even a full circle) can still appear with the sun higher than 42°, because the "horizon" that cuts the circle is no longer at eye level. Standard references state the 42° rule with the explicit condition "assuming that we are on level ground." As spoken, the two claims sit in unresolved tension.
- Sources: Lee & Fraser, *The Rainbow Bridge* field guide ("we cannot see a rainbow in a distant shower if the sun is higher than 42 degrees above the horizon (**assuming that we are on level ground**)"; full circle visible "from atop a mountain… or an airplane in flight"): https://www.psupress.org/books/titles/0-271-01977-8.html ; TheScienceBeat, "Full Circle Rainbow" (no rainbow "from level ground" once the sun exceeds ~42°; complete circle from an airplane above the drops): https://thesciencebeat.com/weather/full-circle-rainbow-and-upside-down-rainbow-rare-types-explained/
- Proposed line: "And the sun has to be low: from the ground, lift it higher than forty-two degrees, and the whole circle sinks below the horizon. No bow at all."

#### R17 — IMPRECISE — violet-cone drops are "a little lower" only at the top of the bow
- Quote (Beat 3): "Millions of drops hang in the rain ahead, and each drop on the red cone sends red to your eye; the drops a little lower, on the violet cone, send violet."
- Correct fact: The geometry underneath is right — red-cone drops sit at ~42° from the antisolar point, violet-cone drops at ~40°, i.e. on a cone *closer to the antisolar point* (the inner edge of the bow). "A little lower" describes that correctly only near the top of the arc; around the sides of the circle the violet drops are not lower, they are inward — closer to the antisolar point, which is the direction-independent statement. (The companion simplification — each drop sends the full spectrum out and the observer receives one color per drop, set by the drop's angular position — is recorded in source.md and is fine.)
- Source: Clouds Online, "Optical phenomena in clouds," §19.1 rainbow table (red 42.4° vs violet 40.6° angular radius around the antisolar point — an angular-distance, not a height, relation): https://www.clouds-online.com/glossary/cloud-physics/optics
- Proposed line: "Millions of drops hang in the rain ahead, and each drop on the red cone sends red to your eye; the drops a little closer in, on the violet cone, send violet."

### CORRECT claims (compact, with sources)

- **R1** A rainbow is not a thing or a place; you cannot walk to its end — it is light arranged by geometry, an observer-dependent pattern. — Lee & Fraser ("a rainbow is not an object in space but an optical effect that depends on the observer," via full-circle geometry): https://www.psupress.org/books/titles/0-271-01977-8.html
- **R2** It needs the sun low and behind the observer, with rain ahead. — Clouds Online §19.1 (bow seen opposite the sun around the antisolar point): https://www.clouds-online.com/glossary/cloud-physics/optics
- **R3** Every observer sees a different bow made by different drops; move, and your bow moves with you. — Lee & Fraser (each observer has their own 42° cone; "the rainbow the person beside you sees is actually a different one"): https://www.psupress.org/books/titles/0-271-01977-8.html
- **R5** The ray refracts on entering because light travels slower in water than in air. — Standard Snell's-law account; Clouds Online §19.1 (refraction + dispersion in the drop): https://www.clouds-online.com/glossary/cloud-physics/optics
- **R6** Dispersion: water bends violet most, red least, colors fan out in order inside the drop; same effect that fringes a lens with color (chromatic aberration). — Clouds Online table (n = 1.3311 red → 1.3435 violet): https://www.clouds-online.com/glossary/cloud-physics/optics
- **R7** Part of the light reflects off the inside of the back surface — one internal reflection (correctly "part of it": the rainbow ray strikes the back surface below the critical angle, so the reflection is partial, not total). — Clouds Online §19.1 (primary = one internal reflection): https://www.clouds-online.com/glossary/cloud-physics/optics
- **R8** On exit the ray refracts a second time, spreading the fan a little wider. — Clouds Online §19.1 (two refractions + one reflection for the primary): https://www.clouds-online.com/glossary/cloud-physics/optics
- **R9** "In, split, bounce, out. Three events" — entry refraction, one internal reflection, exit refraction = three events; dispersion is part of the refractions, not a fourth. — Same source as R8.
- **R10** A drop sends light in many directions, but the rainbow light piles up at one special angle (minimum deviation / Descartes ray concentration). — Lee & Fraser ("only those drops… on a 42 degrees circle… can send you the concentrated rainbow light"; non-rainbow rays "add to the general brightness within" the circle): https://www.psupress.org/books/titles/0-271-01977-8.html
- **R11** Red light exits on a cone of about 42° from the antisolar direction (published: 42.4°; production traced 42.32°). — Clouds Online table (red 656 nm → 42.4°): https://www.clouds-online.com/glossary/cloud-physics/optics
- **R12** Violet exits at about 40° (published: 40.6° — "about forty" is the standard textbook rounding; every color between takes its own cone in between, 40.6°–42.4°). — Clouds Online table (violet 405 nm → 40.6°): https://www.clouds-online.com/glossary/cloud-physics/optics
- **R13** The antisolar point is the point exactly opposite the sun, and the shadow of your head marks it. — Lee & Fraser ("The shadow of your head thus covers the antisolar point, the point directly opposite the sun"): https://www.psupress.org/books/titles/0-271-01977-8.html
- **R14** The bow is a circle of light around the antisolar point; the ground normally cuts it into an arc — nothing hides the rest but the earth. — TheScienceBeat ("A rainbow is a full circle every time. The ground cuts off the lower part"): https://thesciencebeat.com/weather/full-circle-rainbow-and-upside-down-rainbow-rare-types-explained/
- **R15** From a plane, with rain below you, the full circle shows. — Lee & Fraser (complete circle "from… an airplane in flight," given sunlit drops in all directions from the antisolar point): https://www.psupress.org/books/titles/0-271-01977-8.html
- **R18** The secondary bow's light takes the longer road: in, split, bounce, bounce again, out — two internal reflections. — Clouds Online §19.1 ("The secondary rainbow is produced by two reflections inside the drop"): https://www.clouds-online.com/glossary/cloud-physics/optics
- **R19** The secondary sits wider, at about 51° (published span 50.4° red → 53.6° violet; production traced red innermost at 50.46°). — Clouds Online table (secondary: red 50.4°, violet 53.6°; "lies at about 51°"): https://www.clouds-online.com/glossary/cloud-physics/optics
- **R20** The extra reflection flips the colors: secondary runs red on its inner edge, violet on its outer edge — the mirror image of the primary. — Clouds Online §19.1 ("is fainter and has the reverse order of colours"): https://www.clouds-online.com/glossary/cloud-physics/optics
- **R21** The extra bounce costs light, so the secondary is always the fainter bow. — Clouds Online §19.1 (secondary "is fainter"); each internal reflection is partial, so a second one necessarily passes less light: https://www.clouds-online.com/glossary/cloud-physics/optics
- **R22** The sky between the bows is darker than the sky inside the first bow or outside the second. — Clouds Online §19.1 ("Inside the primary bow, by contrast, the sky is brightened" — and secondary light brightens the region outside it): https://www.clouds-online.com/glossary/cloud-physics/optics
- **R23** Alexander's dark band mechanism: no drop sends once- or twice-reflected light into the in-between band of angles (~42°–51°), so the band stays dark. The narration's "once-bounced or twice" qualifier makes this exactly right — other, weaker light (diffuse sky light) still reaches the band, which is why it is darker, not black. — Clouds Online §19.1 ("Between the two bows no once- or twice-reflected light reaches the observer: Alexander's dark band"): https://www.clouds-online.com/glossary/cloud-physics/optics
- **R24** The band is named for Alexander of Aphrodisias, the Greek philosopher who first described it almost two thousand years ago (described c. 200 AD — ≈1,800 years before this episode; "almost two thousand" is fair). — Clouds Online / rainbow references (named after Alexander of Aphrodisias, described in the third century AD): https://www.clouds-online.com/glossary/cloud-physics/optics
- **R25** [source.md bookkeeping, not spoken] Water's refractive index runs about 1.331 (red) to about 1.343 (violet); secondary red ≈50.6°, violet ≈53.5°. — Clouds Online table (1.3311 @656 nm → primary 42.4°/secondary 50.4°; 1.3435 @405 nm → 40.6°/53.6°): https://www.clouds-online.com/glossary/cloud-physics/optics

---

## Totals

| Episode | Claims | CORRECT | IMPRECISE | WRONG |
|---|---|---|---|---|
| Ep40 Absorption | 23 | 17 | 6 | 0 |
| Ep41 Rainbow | 25 | 22 | 3 | 0 |
| **Combined** | **48** | **39** | **9** | **0** |

Notes for the parent audit:
- Every trap named in the brief was specifically checked and **passed**: Beer–Lambert halving/exponential wording, the thickness↔concentration trade-off, the Bouguer starlight origin (1729, known stars — the script's "starlight dimming" is historically right), the lemon's red+green→yellow logic (correct but incomplete — A11), the photon energy-match account (correct as far as it goes — A5), primary 42°/40°, secondary ~51° with red innermost and reversed order, Alexander's band and its explanation, the one- vs two-reflection paths, the full-circle-from-altitude claim, the antisolar point, and water n ≈ 1.331–1.343.
- All 9 non-CORRECT findings are IMPRECISE (missing qualifier, missing factor, or over-absolute wording), each with a minimal proposed line above. None requires re-structuring a beat.
- Two findings involve the subtitle panels rather than `script.md`'s condensed text (A19/A21 CORRECT; A23 IMPRECISE) — flagged [panels] in place.
