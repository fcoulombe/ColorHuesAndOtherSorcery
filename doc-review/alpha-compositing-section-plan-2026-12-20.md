# Alpha Compositing section — planned expansion (PARKED)

Directed by François, Dec 20, 2026 ("we're gonna need a section on alpha
composition"), and parked the same day as the NEXT expansion — after the
40-episode sections pass lands. Not part of the current pass; no drafts
commissioned yet.

## Scoped episode list (6)

1. **What is Alpha?** — coverage vs opacity, the fourth channel, and the
   straight-vs-premultiplied fork everything else hangs on.
2. **Painter's Algorithm** — draw order, back-to-front, why sorting is the
   whole game and where it breaks.
3. **Porter-Duff: Src-Over and Friends** — over, atop, in, out, xor: the
   operator family as one idea.
4. **Premultiplied Alpha** — why filtering and hardware want color already
   multiplied, and the fringing it prevents.
5. **Additive and Blend Modes** — additive for light and glow, and the
   multiply/screen family.
6. **Linear vs Gamma Blending** — the classic bug: blending in encoded space
   vs linear, and why it looked wrong for years (ties back to the sRGB
   texture episode; series rule already on record: say "blend in gamma
   space," not "blend in encoded space").

## Placement

RULED Dec 20, 2026: first placed immediately after HDR (the mapping
had recommended post-Codecs instead; François overruled — his
reason: HDR is already published), then MOVED by his final order
ruling the same day (publishing chat): Light/Optics/Perception and
Displays and Projectors take the slots immediately after HDR, and
Alpha Compositing runs at **Episodes 28–33**, ahead of Color in
Software and the codec sections. Compositing is what the linear
float data is for. The section's structure is folded into
sections.json; its script drafts are NOT commissioned — they wait
for his word.

## Status

Parked Dec 20, 2026. Next step when unparked: script drafts in doc-review,
Wikipedia + primary sources (Porter & Duff 1984) as the factual base, for
François's read before production — same pattern as the codec drafts.

**Superseded by the mapping of Dec 20, 2026** — placement and dependency
analysis for this section now lives in
`alpha-compositing-mapping-2026-12-20.md` (same folder), done against the
41-episode post-split structure. Its recommendation (insert after Video
Codecs, at Ep35) supersedes the "after the HDR block" proposal above;
this plan file remains the record of the original scope.
