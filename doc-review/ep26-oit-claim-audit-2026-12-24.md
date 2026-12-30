# Ep26 — What is Order-Independent Transparency? — Pre-Recording Claim Audit

Dec 24, 2026. Owner's standing rule: audit the narration's load-bearing
claims against primary sources BEFORE recording. Sources read for this
audit (not summaries of summaries):

- McGuire & Bavoil, "Weighted Blended Order-Independent Transparency,"
  Journal of Computer Graphics Techniques (JCGT) 2(2), 122–141, 2013 —
  full text read (jcgt.org/published/0002/02/09/paper.pdf).
- Everitt, "Interactive Order-Independent Transparency," NVIDIA
  technical report, 2001 — text read via the University of Utah course
  mirror of the paper.
- Yang, Hensley, Grün & Thibieroz, "Real-Time Concurrent Linked List
  Construction on the GPU," Computer Graphics Forum 29(4), 1297–1304,
  2010 (EGSR 2010) — abstract + algorithm descriptions verified
  (GBIB record CGF:CGF1725 and secondary technical summaries).

## Beat 1 — the unsortable problem

1. "A renderer sorts objects — one depth per object" / sorting is
   per-object, correctness is per-pixel. CORRECT as the standard
   practice the episode addresses: painter's-algorithm transparency
   sorts primitives/objects by a single representative depth; the
   correct composite order is defined per pixel (McGuire & Bavoil §1:
   "the value of [a] pixel partly covered by multiple surfaces depends
   on the depth order of the surfaces"; per-pixel methods exist
   precisely because "primitive sorting without splitting is itself
   not correct in all cases," §3.4).
2. Intersecting surfaces have no valid per-object order: each surface
   is in front of the other somewhere along the intersection. CORRECT
   (the standard motivation for fragment-level methods; a single
   object order cannot match both regions).
3. Cyclic overlaps (A over B, B over C, C over A in different regions)
   admit no total order at all. CORRECT — the classic cyclic-overlap
   configuration; no back-to-front sequence exists even in principle.
4. Particles inside a transparent volume interleave in depth with the
   volume's faces, so per-object sorting cannot interleave them.
   CORRECT (particle systems and hair are the paper's own motivating
   cases, abstract and §2).

## Beat 2 — the exact answers

5. Depth peeling: each pass extracts exactly one more layer (the
   nearest surface not yet taken); the layers are then composited in
   depth order, giving the correctly sorted result. CORRECT per
   Everitt 2001: "with n passes over a scene, we can get n layers
   deeper into the scene"; "the layers are composited in
   depth-sorted order to produce the correctly blended final image."
   Priority note (not in narration): the layer-extraction idea was
   described by Mammen (1989); Everitt's 2001 report is the
   interactive GPU formulation. Narration names no inventor for
   peeling, so no correction is needed.
6. Peeling's price: one full pass over the scene per layer. CORRECT
   (Everitt: "The peeling of a layer requires a single
   order-independent pass over the scene").
7. Per-pixel linked lists: ONE geometry pass stores every fragment
   (color, alpha, depth) in a node taken from a shared pool by atomic
   counter, linked onto its pixel's list via atomic exchange of the
   head pointer; a second pass gathers each pixel's list, sorts it
   by depth, and composites back-to-front with over. CORRECT per
   Yang et al. 2010 (abstract: lists built with generic atomics;
   OIT application resolves "by sorting and traversing for alpha
   blending").
8. Linked lists are exact ONLY while the pool lasts: if the pool
   fills, later fragments are dropped; memory grows with the total
   fragment count (unbounded in principle — a fixed pool must be
   sized in advance). CORRECT (the method's documented disadvantage;
   the algorithm drops fragments once the allocation counter exceeds
   pool capacity).
9. "Games rarely ship them" (peeling / lists): an assessment, kept
   as the episode's framing, grounded in 5–8: cost scales with depth
   complexity (peeling) or with worst-case fragment count (lists).
   Narration states the costs themselves, so the assessment is
   argued, not merely asserted.

## Beat 3 — weighted blended OIT (McGuire & Bavoil 2013)

10. Formulation (paper eq. 6, with C_i premultiplied color):
    C_f = [ Σ C_i·w(z_i, α_i) / Σ α_i·w(z_i, α_i) ] · (1 − Π(1 − α_i))
          + C_0 · Π(1 − α_i).
    Implementation (paper Listing 3): an accumulation target cleared
    to 0, blended ONE/ONE, receives vec4(C_i, α_i)·w(z_i, α_i) — so
    rgb accumulates Σ C_i·w and alpha accumulates Σ α_i·w; a
    revealage target cleared to 1, blended ZERO/ONE_MINUS_SRC_ALPHA,
    accumulates Π(1 − α_i); the resolve pass outputs
    accum.rgb / clamp(accum.a, 1e-4, 5e4) with alpha = revealage,
    blended over the background as avg·(1 − R) + C_0·R. Narration's
    "premultiplied color scaled by a weight," "weighted alpha
    alongside," "share of the background still showing through,"
    and the divide-and-composite resolve all match. CORRECT.
11. "Revealage" is the paper's own term: "the 'revealage' (as
    opposed to 'coverage') texture tracks the amount of background
    revealed." CORRECT.
12. The recommended generic weight (paper eq. 7):
    w(z, α) = α · max(1e-2, min(3e3, 10 / (1e-5 + (|z|/5)^2 +
    (|z|/200)^6))), tuned for 0.1 ≤ |z| ≤ 500 and half-float
    accumulation. The episode's visuals use this function verbatim.
    Narration says only "a weight that shrinks with depth" — CORRECT
    and deliberately non-specific.
13. Commutativity, stated precisely: the accumulation is a sum and
    the revealage a product; addition and multiplication commute,
    so the accumulated values — and therefore the resolved image —
    do not depend on fragment arrival order. CORRECT in exact
    arithmetic. Floating-point caveat (audit note, not narration):
    float addition is not exactly associative, so different orders
    can differ in the last bits; the resolved image is visually
    identical. Narration's "swap any two and the sums stand" is the
    precise claim (a swap is exact even in floating point for the
    pairwise exchange argument as presented).
14. Over, by contrast, is NOT commutative (paper §1: "Because the
    OVER operator is not commutative, to evaluate it one must
    either…"). Over IS associative — regrouping is safe, swapping
    is not. Narration never claims otherwise. CORRECT.
15. Exactness cases: background coverage is EXACT — "Both new
    methods guarantee correct coverage of background" (abstract);
    "The net coverage of the background is that of Porter and
    Duff" (§3.3). The color term is a weighted average: "the color
    will always be an interpolation of colors from the transparent
    surfaces — it never extrapolates beyond them, so the result is
    always plausible" (§3.4). Exact outright for a single layer,
    and when all layers share one color. Narration's "The
    background's share, at least, is exact" matches. CORRECT.
16. The honest limit: transparent-on-transparent occlusion is only
    approximated. In exact over, a far fragment is multiplied by
    (1 − α) of EVERY layer in front of it; in weighted blended, a
    far fragment enters through its weight share of the average —
    nothing ever multiplies it by the near layer's (1 − α). The
    paper's own failure language: without/with poorly tuned weights
    a distant object can be "insufficiently occluded by the nearby
    glass" (Fig. 5 discussion); worst case is "large depth ranges
    that contain tight clusters of differently-colored transparent
    surfaces" (§3.4.1 Limitations). Narration's "a faint far layer
    can bleed through a near, nearly opaque one, because nothing
    ever multiplied it by one minus the near layer's alpha" is the
    faithful plain-language form. CORRECT.

## Beat 4 — where it lives, and the bridge

17. Content categories: the paper's abstract names "particle
    systems and hair" as the attractive cases (plus flames, smoke,
    clouds, non-refractive glass in §1); hair cards and glass are
    the production forms of the same geometry (self-intersecting,
    unsortable). Narration names content types, NOT specific
    engines — no shipped-engine claim is made about any named
    product. (The paper's Fig. 8 scene happens to be rendered in
    Unreal Engine 3, but that is the test scene, not evidence the
    method shipped in it; narration therefore stays generic:
    "drawn this way in real engines" for particle systems, the
    paper's home ground.) CORRECT as hedged.
18. No-popping: blended OIT's smooth transitions when surfaces pass
    through each other are a documented advantage (paper §2 point 3,
    §3.4: "smoothly transitioning when transparent surfaces pass
    through each other"), versus the discrete re-ordering pops of
    sorted methods. Narration's "sorting them pops as they trade
    places" matches. CORRECT.
19. The bridge: "the over operator (Ep24) is what every method here
    is trying to reproduce without sorting" — exact methods
    reproduce sorted over by construction; weighted blended
    approximates it (its deviations from sorted over are the
    paper's own evaluation metric). Narration's verb is "chasing."
    CORRECT.
20. Additive close: addition commutes, so plus needs no order —
    Ep27's own beat 2 claim ("it commutes… there is no front and
    no back, no order to get right"). "That is the next episode"
    is positionally true: Additive Blending is Ep27. CORRECT.

## Corrections applied to the script from this audit

- Beat 3 does NOT say the weight sum is "the weight": the second
  accumulated quantity is Σα·w (paper Listing 3); narration says
  "its weighted alpha alongside" and the resolve "divides the
  accumulated color by the accumulated weight" — kept loose as
  "accumulated weight" only where the divisor Σαw is meant; the
  on-screen formula chip shows the exact eq. 6 form.
- No inventor is named for depth peeling (Mammen/Everitt priority
  is two-sided); McGuire & Bavoil ARE named for weighted blended,
  with the year spoken ("twenty thirteen" = 2013, JCGT).
- No engine is named anywhere in the episode.
- "Revealage" is introduced as the authors' own name for the
  product term, at its first use.

## Verdict

20 claims checked: 20 correct as written in the final script
(after the wording corrections above, which were applied at draft
time). No claim required hedging beyond what the script already
carries (claim 9's assessment is argued from stated costs; claim
17 stays generic about engines).
