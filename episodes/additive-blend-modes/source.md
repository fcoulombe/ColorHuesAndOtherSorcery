# Source anchors — What is Additive Blending? (Ep26)

REFOCUS Dec 23, 2026 (owner-approved full package: retitle +
refocus, proposal doc-review/ep26-retitle-and-opening-proposal-
2026-12-23.md §4). The episode is now purely additive blending:
Beat 1 survives from the Dec 20, 2026 approved draft with ONE
successor sentence (§4.1); Beats 2–4 are the proposal's new text.
Wikipedia base: "Blend modes" and "Alpha compositing" (plus as
a Porter-Duff operator), per the Dec 20, 2026 Wikipedia mapping.

## Anchors for the CURRENT script

- Plus / Linear Dodge: "The Linear Dodge blend mode simply
  sums the values in the two layers (also known as additive
  blending). Blending with white gives white. Blending with
  black does not change the image." In half-float buffers
  the sums pile past one with headroom (the HDR block's
  established material) and wait for tone mapping.
  (Beat 1, carried from the original draft anchors.)
- Superposition (Beat 2: "Where two beams cross, the wall
  receives the sum of both — photon for photon. Physicists
  call that superposition."): the superposition principle —
  when two or more waves overlap, the resulting disturbance
  at each point is the SUM of the individual disturbances;
  it follows from the linearity of Maxwell's equations.
  For mutually incoherent sources (two ordinary lamps) the
  phase term averages away and the INTENSITIES add: I =
  I1 + I2. That is exactly the two-lamps case Beat 1 stages.
  (Physics references: standard wave-optics treatments of
  the superposition principle, e.g. Berkeley Physics Course
  Vol. 3, Crawford, Waves, 1968; Young 1804.)
- Commutativity / any-order accumulation (Beat 2): addition
  is commutative and associative — a + b = b + a, and a sum
  built in any order or any number of passes arrives at the
  same total. No source needed beyond arithmetic itself;
  the contrast with over is anchored in Ep24's Porter-Duff
  material: over is NOT commutative, because the front
  layer's coverage is spent first (result = front + back ×
  (1 − alpha-front); the back's contribution is attenuated
  by the front's coverage — Beat 2's "over spends the
  background").
- Fire / particles / glow (Beat 3: "A game engine's fire is
  plus: every particle adds its color to whatever is
  already in the buffer"): additive blending is the
  standard blend for fire, sparks, glow and light-shaft
  effects in real-time engines (Unreal Engine's Additive
  material blend mode / Translucency; Unity's additive
  particle shaders) — each particle's color is ADDED to the
  framebuffer, so overlapping particles accumulate toward
  white and the background shows through the sum. HDR
  accumulation in float with tone mapping deciding the
  display white is the HDR block's established material.
- Star-trail stacking (Beat 3: "stack a night's exposures
  in one buffer and star trails write themselves, frame
  added to frame, nothing but sums"): star-trail
  photography is made by accumulating many sequential
  night exposures into one image; the trails are the
  accumulated positions of the stars across the frames.
  AUDIT NUANCE (documented, claim stands): dedicated
  stackers (StarStaX, Sequator) default to a Lighten
  (per-pixel maximum) blend for noise reasons, but pure
  summation is the same accumulation a single long
  exposure performs on the sensor and is a used stacking
  method; the narration's claim — exposures accumulated
  into one buffer write the trails — is true of the sum.
- Premultiplied plus (Beat 3 close: "A premultiplied pixel
  is already its own contribution — color scaled by
  coverage — so plus needs no weighting and no order: front
  plus back, color and coverage together, exactly as
  stored"): in premultiplied form the Porter-Duff plus
  operator is plain componentwise addition of the stored
  values — color adds to color AND coverage (alpha) adds
  to coverage, with no weighting term, because the stored
  color is already scaled by its alpha. Anchored via
  Ep24 (Porter-Duff: plus "adds them — color to color,
  coverage to coverage") and Ep25 (premultiplied storage),
  Porter & Duff 1984 via "Alpha compositing".
- Beat 4 coda one-line characterizations (short forms of the
  retired catalogue anchors below — the full treatments are
  gone, the characterizations stay true): Multiply "can
  only darken" (f(a,b) = ab on 0–1 values); Screen is its
  "brightening mirror" (f(a,b) = 1−(1−a)(1−b)); the
  contrast family (Overlay / Hard Light / Soft Light)
  "bends the middle of the range" (multiply below mid,
  screen above, mid grey neutral). The five modes' full
  treatments move to the Blend Modes atlas (Ep147–151,
  setup pass Dec 23, 2026).
- Encoded-space warning (Beat 4): blend formulas are
  defined on encoded 0.0–1.0 values; adding encoded values
  is "easy to compute and quietly wrong" as physics — the
  bridge into Ep27 (Linear vs Gamma Blending), whose
  episode carries the full treatment.

## CLAIM AUDIT (Dec 23, 2026, before recording — standing rule)

Every new claim in the §4 draft text was audited against the
anchors above BEFORE the takes were recorded: superposition
as the physicists' term (PASS — it is the standard term,
and incoherent intensities add); commutativity and
any-order accumulation (PASS — arithmetic); over spending
the background (PASS — the (1 − alpha) attenuation in
over's own formula); engine fire/particles/glow as plus
(PASS — documented engine practice); star-trail stacking
(PASS with the nuance documented above); premultiplied
plus needing no weighting (PASS — Porter-Duff in
premultiplied form). No claim failed; no owner-approved
sentence was altered.

## RETIRED anchors — the catalogue beats (removed Dec 23, 2026)

The original Beats 2–3 gave full treatments of Multiply,
Screen, Overlay, Hard Light and Soft Light. The refocus cut
them (the modes are covered one at a time in the Blend
Modes atlas, Ep127–146 + the appended Ep147–151); their
anchors are kept here for the record, and the production
rules still bind any future use (notably: Soft Light has
NO governing formula — never print one canonical formula
for it).

- Multiply: f(a,b) = ab — "the composite is darker, unless
  the pixel is white in either layer or black in both
  layers. Where either layer is white, the composite is
  the same as the other layer"; commutative. White is its
  neutral element, black its floor.
- Screen: f(a,b) = 1−(1−a)(1−b) — "the opposite of
  Multiply: wherever either layer was darker than white,
  the composite is brighter"; commutative. Black is its
  neutral element, white its ceiling. The absorber/light
  reading of the pair (multiply = stacked transmittances,
  screen = combined lights) is the standard physical
  interpretation.
- Overlay: combines Multiply and Screen — where the base
  is light, the top lightens; where the base is dark, the
  top darkens; mid grey leaves the top unaffected; an image
  overlaid with itself looks like an S-curve; NOT
  commutative. Hard Light is the same combination with the
  roles exchanged ("commuted blend modes" — the test is
  applied to the top layer).
- Soft Light: "there are a variety of different methods of
  applying a soft light blend… All the flavors produce the
  same result when the top layer is pure black; same for
  when the top layer is pure neutral gray" (Photoshop,
  Pegtop, illusions.hu and W3C formulas all differ between
  those fixed points).
- Normal: f(a,b) = b, and "the result is most typically
  merged into the bottom layer using 'simple' (b over a)
  alpha compositing" — blend modes compute a color;
  Porter-Duff over, weighted by the top layer's alpha, is
  what puts it into the picture. (This anchored the old
  Beat 4's "modes still end in over" apparatus, cut with
  the beat; the division of work now lives in Ep24/Ep27.)
- PRODUCTION RULES carried from the original draft's flags:
  Dissolve and the hue-family modes (hue, saturation,
  color, luminosity) are deliberately omitted from Ep26 —
  do not add them on screen. The "stacked filters" analogy
  was the one interpretive (not quoted) sentence of the old
  Beat 2; it is cut with the beat.
