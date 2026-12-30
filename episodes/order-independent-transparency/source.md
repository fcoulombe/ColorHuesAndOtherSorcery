# Source anchors — What is Order-Independent Transparency? (Ep26)

Full audit: files/doc-review/ep26-oit-claim-audit-2026-12-24.md
(20 claims checked against primary sources before recording,
Dec 24, 2026). Governing primaries:

- McGuire & Bavoil, "Weighted Blended Order-Independent
  Transparency," JCGT 2(2), 122–141, 2013.
- Everitt, "Interactive Order-Independent Transparency," NVIDIA
  technical report, 2001.
- Yang, Hensley, Grün & Thibieroz, "Real-Time Concurrent Linked
  List Construction on the GPU," Computer Graphics Forum 29(4),
  1297–1304, 2010.

## Anchors

- Over is NOT commutative (McGuire & Bavoil §1, verbatim: "Because
  the OVER operator is not commutative, to evaluate it one must
  either…"). Over IS associative; narration never claims otherwise.
- Sorting is per-object (one representative depth); the correct
  composite order is per-pixel. Intersecting surfaces and cyclic
  overlaps admit no valid per-object order (paper §1, §3.4:
  "primitive sorting without splitting is itself not correct in
  all cases").
- Depth peeling (Everitt 2001): "with n passes over a scene, we
  can get n layers deeper into the scene"; each pass extracts the
  nearest remaining layer; layers composite in depth-sorted order
  — exact, at one full scene pass per layer. (Layer extraction
  itself was described by Mammen 1989; narration names no
  inventor for peeling.)
- Per-pixel linked lists (Yang et al. 2010): one pass appends
  every fragment (color, alpha, depth) to a shared node pool via
  an atomic counter and links it onto its pixel's list by atomic
  exchange of the head pointer; a second pass sorts each list by
  depth and composites back-to-front. Exact while the pool lasts;
  a full pool drops later fragments; memory grows with the
  fragment count.
- Weighted blended (McGuire & Bavoil 2013), eq. 6 with C_i
  premultiplied: C_f = [Σ C_i·w(z_i, α_i) / Σ α_i·w(z_i, α_i)]
  · (1 − Π(1 − α_i)) + C_0 · Π(1 − α_i). Implementation
  (Listing 3): accum target (cleared 0, ONE/ONE) receives
  vec4(C_i, α_i)·w; revealage target (cleared 1,
  ZERO/ONE_MINUS_SRC_ALPHA) accumulates the product Π(1 − α_i);
  resolve divides accum.rgb by clamp(accum.a, 1e-4, 5e4) and
  blends over the background with alpha = revealage.
- "Revealage" is the paper's own word: the texture "tracks the
  amount of background revealed."
- Recommended generic weight (eq. 7), used verbatim in this
  episode's visuals: w(z, α) = α · max(1e-2, min(3e3,
  10 / (1e-5 + (|z|/5)^2 + (|z|/200)^6))), tuned for
  0.1 ≤ |z| ≤ 500 in half-float buffers.
- Exactness: background coverage is EXACT ("guarantee correct
  coverage of background," abstract; "The net coverage of the
  background is that of Porter and Duff," §3.3). The color term
  is a weighted average that "never extrapolates" beyond the
  surfaces' colors (§3.4) — exact for one layer, or when all
  layers share a color.
- The limit (beat 3's closing claim): a far fragment in weighted
  blended is never multiplied by a near layer's (1 − α) the way
  over multiplies it; occlusion between transparent surfaces is
  approximated by the depth weight only. Paper's own failure
  language: a distant object "insufficiently occluded by the
  nearby glass" (Fig. 5); worst case "large depth ranges that
  contain tight clusters of differently-colored transparent
  surfaces" (§3.4.1).
- No-popping: blended OIT transitions smoothly when surfaces
  pass through each other (§2, §3.4) — the beat-4 "sorting pops"
  contrast.
- PRODUCTION RULES from the audit: (1) no engine is named
  anywhere — the paper's Unreal Engine 3 figure is a test scene,
  not a shipping claim; beat 4 names content types only.
  (2) McGuire & Bavoil are named (surnames, series style) with
  the year spoken as "twenty thirteen." (3) The commutativity
  claim is stated for sums and products (exact arithmetic);
  the floating-point last-bit caveat lives in the audit, not
  the narration. (4) Beat 4's "That is the next episode" is
  positionally true — Additive Blending is Ep27.
