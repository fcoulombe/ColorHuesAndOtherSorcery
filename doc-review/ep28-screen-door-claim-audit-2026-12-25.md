# Ep28 — What is Screen-Door Transparency? — Pre-Recording Claim Audit

Dec 25, 2026. Owner's standing rule: audit the narration's load-bearing
claims against primary sources BEFORE recording. Sources read for this
audit (full texts, not summaries of summaries):

- Wyman & McGuire, "Hashed Alpha Testing," I3D 2017 (JCGT version) —
  full text read (cwyman.org/papers/i3d17_hashedAlpha.pdf).
- Enderton, Sintorn, Shirley & Luebke, "Stochastic Transparency,"
  I3D 2010 — full text read (cse.chalmers.se/~d00sint/
  StochasticTransparency_I3D2010.pdf).
- OpenGL Advanced Programming course notes, "Screen-Door
  Transparency" (OpenGL.org archive, advanced97) — the period
  statement of the technique.
- Mark J. Kilgard, `screendoor.c` (1996) — the canonical OpenGL
  example program, header and masks read.

## Beat 1 — the technique

1. "Do not blend the surface at all" / kept fragments are drawn
   "as fully opaque," the rest discarded. CORRECT — the defining
   property: Enderton et al. §2, "Screen-door transparency replaces
   transparent surfaces with a set of pixels that are fully on or
   off"; the OpenGL notes describe a bit mask causing "certain
   pixels not be rasterized."
2. Threshold comparison: keep iff the surface's alpha is above the
   pixel's pattern threshold. CORRECT as the standard formulation
   (the alpha-test form `if (color.a < alpha_tau) discard` in Wyman
   & McGuire §1/§4, with alpha_tau varying per pixel in screen-door,
   §6.1: "screen-door transparency simply dithers coverage bits
   over multiple pixels").
3. "The surviving fraction matches alpha" — a quarter / half /
   three quarters for alpha 1/4 / 1/2 / 3/4. CORRECT with the
   pattern-quantization caveat the episode itself states in beat 3:
   with thresholds uniformly spread over (0, 1], the kept fraction
   over a full pattern period is the representable step nearest
   alpha. The episode's own demo uses the 8×8 Bayer matrix with
   thresholds (rank + 0.5)/64, for which the three spoken values
   are EXACT (16/64, 32/64, 48/64 — verified from the rendered
   pixels in make_clips.py, see the production manifest).
4. "The kept fragments write depth like ordinary opaque geometry"
   and depth resolves overlapping surfaces in any submission
   order: the nearest kept fragment wins; a farther surface shows
   only through the holes. CORRECT — this is the ordinary z-buffer
   property the technique borrows (Enderton et al. §1, §3.1: each
   sample retains "the depth and color of the front-most fragment
   that has covered it"). The beat-1 demo verifies the order
   claim computationally: two opposite submission orders produce
   identical output (0 differing pixels), because both are the
   same depth test.
5. "There is no sorting pass and no blend equation." CORRECT for
   the technique as defined (the OpenGL notes name the absence of
   sorting as "the biggest advantage of screen-door transparency").
   Narration does not claim the whole renderer needs no sorting
   for other material types.

## Beat 2 — origins and modern forms

6. "By nineteen eighty-five, screen-door transparency was
   replacing a transparent surface with pixels that were fully on
   or fully off." CORRECT — Enderton et al. §2 attributes exactly
   this formulation to Fuchs et al. 1985. Narration claims the
   technique existed by that date, not that Fuchs invented every
   form of stippling.
7. OpenGL polygon stipple: a 32×32 pattern deciding fragment
   survival. CORRECT — OpenGL notes: "glPolygonStipple() defines
   a 32x32 polygon stipple pattern"; a fragment is rejected iff
   its pattern bit is 0. Kilgard's example builds its 17 masks
   from the 4×4 dither matrix of Foley et al. and replicates
   them over the 32×32 pattern.
8. "A shader can run the same test with a Bayer matrix or with a
   hash." CORRECT — the per-pixel threshold test is pattern-
   agnostic; Wyman & McGuire §6.1 treat screen-door as dithered
   coverage over pixels with interleaved thresholds, randomizable
   and decorrelatable exactly like the sub-pixel case. The Bayer
   matrix is the canonical ordered threshold pattern (Kilgard's
   masks derive from the 4×4 dither matrix; the episode's demo
   uses the 8×8 form).
9. Hashed alpha testing: "the threshold procedural and stable,"
   the pattern can "cling to a surface instead of boiling under
   motion." CORRECT for the paper's construction — the hash
   function chooses alpha_tau procedurally with outputs uniform
   in [0, 1) (abstract, §5); hashing discretized OBJECT-space
   coordinates at pixel scale anchors the noise to the surface
   and gives temporal stability (§5.2, §5.4: "noise anchored to
   the surface, for larger motions alpha_tau will also be
   reused"). §6.1 explicitly carries the randomization to
   screen-door transparency.
10. Stochastic transparency: random sample masks, each fragment
    covering a share of a pixel's samples proportional to alpha,
    "correct on average, in one pass, with no sorting." CORRECT —
    the paper's abstract, nearly verbatim: a random sub-pixel
    stipple where each fragment "covers a random subset of pixel
    samples of size proportional to alpha," giving "correct
    alpha-blended colors on average, in a single render pass
    with fixed memory size and no sorting, but introduces
    noise." The one-pass claim is the BASIC form's; the paper's
    refined variants add correction/accumulation passes, which
    is why the narration keeps the claim inside this sentence
    and returns to accumulation in beat 3.

## Beat 3 — the honest costs

11. "The pattern itself becomes texture: dots, grids, and hard
    holes." CORRECT by construction and by the sources (OpenGL
    notes: "the results will not look as smooth as if another
    technique had been used"; Wyman & McGuire §3 on screen-door:
    "repeating dither patterns visible over the screen").
12. "An eight-by-eight Bayer pattern has sixty-four thresholds,
    so coverage moves in coarse steps." CORRECT — arithmetic of
    the demo's own matrix: 64 thresholds, kept fractions in
    multiples of 1/64.
13. "A fine alpha detail can disappear when its filtered alpha
    falls under the local threshold." CORRECT — this is Wyman &
    McGuire's central problem (§2): mip filtering averages alpha
    and reduces its variance, so "a decreasing percentage of
    texels pass the alpha test in coarser mips"; geometry "can
    entirely disappear as alpha mapped polygons recede with
    distance" (abstract).
14. "Randomize the mask every frame and the surface shimmers;
    anchor it to the screen and moving geometry crawls through
    it." CORRECT — Enderton et al. §5 (Temporal coherence):
    depth-seeded masks make "the noise pattern of moving
    objects change completely each frame"; with a screen-fixed
    field, "primitives appear to move through a noise field
    fixed in screen space." Wyman & McGuire §4 say the same of
    stochastic thresholds: high-frequency temporal noise /
    "continuous twinkle."
15. "For stochastic forms, the cure is accumulation. More
    samples … push the census toward the blended answer."
    CORRECT — Enderton et al. §3.1: expected coverage equals
    alpha when subsets are uncorrelated; variance falls as the
    sample count grows (with Monte Carlo diminishing returns);
    Wyman & McGuire §7: with more tests per pixel, stochastic
    alpha testing "converges to ground truth." Temporal
    antialiasing specifically: the paper uses sub-pixel-scale
    hashed noise because it "allows for temporal averaging"
    (§5.4) and shows the temporally antialiased result in Fig. 7.
    The beat's closing caveat (motion and disocclusion removing
    valid history samples) is the standard limitation of
    temporal accumulation and is stated as a limitation, not a
    measured figure.

## Beat 4 — where it lives

16. "Games alpha-test foliage, fences, and decals" and the
    deferred-renderer claim. CORRECT — Wyman & McGuire §1,
    near-verbatim: alpha testing "is particularly common in
    engines using deferred rendering … as it provides a correct
    and consistent depth buffer for subsequent passes. Today,
    games widely alpha test for foliage, fences, decals, and
    other small-scale details." The narration's "geometry stage"
    is the deferred pipeline's G-buffer pass, the stage those
    subsequent passes read depth from.
17. "Dithered fades borrow the same census for objects
    appearing, disappearing, or changing level of detail."
    CORRECT as a production practice documented by the engine
    itself: Unreal's material documentation describes
    BLEND_DitheredTranslucent as evaluating the opacity mask
    with "a dithered pattern that makes it look like
    transparency, even though the material is actually
    masked," and its foliage documentation recommends Screen
    Door Fading for LOD transitions.
18. "Provided its layers use decorrelated masks." CORRECT and
    load-bearing: the OpenGL notes require different patterns
    for overlapping objects even at equal transparency ("Were
    the same stipple pattern to be used, the same pixels in
    the frame buffer would be drawn for each object"); Wyman
    & McGuire §5.3 recommend decorrelating thresholds between
    layers, and §6.1 carries that requirement to screen-door.
    Beat 1's demo obeys it (different Bayer orientations per
    surface).
19. The closing hand-off: "Next, additive blending." Additive
    Blending is Ep29, immediately after this episode in the
    final order — positionally true, and the only positional
    statement in the episode. No numbered episode citations
    appear anywhere in the narration.

## Corrections applied to the script from this audit

- The one-pass claim was fenced to stochastic transparency's
  basic form (claim 10): an earlier draft phrasing let it read
  as a property of every stochastic variant.
- Temporal accumulation is claimed only "for stochastic
  forms" (claim 15): a fixed Bayer frame has nothing temporal
  to average, and an earlier draft let the cure float over the
  whole technique.
- Beat 4 says "descendants," never that classic screen-door
  itself is common in current engines — Wyman & McGuire §3
  call it "while uncommon today."
- No inventor is named for screen-door transparency itself:
  the sources credit a 1985 formulation (Fuchs et al.), not a
  single inventor, and the narration keeps to the date.

## Verdict

19 claims checked: 19 correct as written in the final script
(after the wording corrections above, which were applied at
draft time). No claim required hedging beyond what the script
already carries (claims 3, 10 and 15 carry their conditions in
the narration itself).
