# Episode 59 — What is Painter's Algorithm? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as the second episode of the Alpha Compositing section
(Episodes 58–63), commissioned the same day.

Placement: Episode 59, second in the Alpha Compositing
section. It takes Episode 58's closing question — in what
order do you stack the layers? — and answers it with the
oldest method in computer graphics, before Episode 60 turns
the same stacking into algebra.

Continuity: per the Dec 20, 2026 alpha-compositing mapping,
draw order and sorting are entirely uncovered elsewhere in
the series — this is the section's one foundation-free
episode, building only on Episode 58's coverage. It agrees
with the mapping's caution about OpenEXR: deep data is the
modern escape from painter's sorting failures, but in the
final order the OpenEXR episode sits after this section, so
deep data is not referenced here at all, even as a payoff.
The Z buffer is introduced only as painter's successor for
opaque geometry; its own mechanics are not taught (no
earlier episode covers them either). Beat 4's closing claim
— that transparent material is still sorted back to front
and blended in that order — is scoped to compositing and
layered rendering, which is what the sources support.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("Z"
buffer is spoken as written, "Z buffer"). Numbers are
written the way the narrator says them ("nineteen
seventy-two"). Narration as drafted: 779 words, ≈5:15 at
the series' measured pace. Beat headers below are planning
aids for this draft only — they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Painter's algorithm" (fetched Dec 20,
2026) as the base — the 1972 Newell, Newell and Sancha
proposal, the depth-order definition, the memory and
overdraw trade-offs, the cyclic-overlap and piercing
failures, Newell's extended algorithm, the reverse variant,
and the Z buffer as its development — with the "Alpha
compositing" article for the bridge claim that the over
operator is the normal painting operation.

## Beat 1 — Paint the Far Things First (clip: beat1.mp4)
"Ask a painter how to put a landscape on canvas and the method is older than oil paint. Paint the sky and the distant mountains first. Then the meadows in front of them. Then the trees in front of that. Where a nearer thing belongs, it simply covers what is already there — the painter never has to erase, because every layer lands on top of the last. In nineteen seventy-two, Martin Newell, Richard Newell and Tom Sancha proposed the same method for computers, as a way to solve the hidden-surface problem: deciding which parts of a three-dimensional scene the viewer should actually see. Their algorithm sorts everything in the scene by depth, then draws it back to front, farthest first, nearest last. Whatever a nearer polygon covers, it covers by painting over — visibility is not calculated, it is buried. The method took the painter's name: the painter's algorithm. It is also called depth sorting, and it is the first real answer this series has to the question the last episode set up: given layers that overlap, in what order do you draw them?"

## Beat 2 — An Order, Not a Measurement (clip: beat2.mp4)
"The sorting sounds like it needs exact distances, and it does not. The algorithm never asks how far away anything is, in meters. It asks a simpler question, over and over: does this object hide part of that one? If it does, the hiding object must be painted later. The order that results is called a depth order, and it only has to respect occlusion — mountains before meadows before trees works even though some trees stand farther away than some meadow grass, because no meadow ever hides a tree. Any order that never paints a covering object before the things it covers is a valid one. The method is cheap in exactly the currency the early nineteen seventies were short of: memory. There is no per-pixel bookkeeping, no depth stored for every point on the screen — just a sorted list and a canvas. The price is paid in work instead. The algorithm paints every part of every polygon, including the parts that will end up buried. In a dense scene, most of what gets drawn is drawn only to be covered — wasted paint, spent on pixels nobody will ever see."

## Beat 3 — The Cycles That Break It (clip: beat3.mp4)
"Back-to-front order has a quiet assumption inside it: that a valid order exists. Sometimes it does not. Three long polygons can overlap in a ring — the first covers the second, the second covers the third, and the third, reaching around, covers the first. Ask which one is painted last and every answer is wrong; the ring has no back and no front. Two polygons can also pierce each other, crossing like two cards pushed through one another, so that each is in front along part of their overlap and behind along the rest. No sorting fixes either case, because the problem is not the order — it is the pieces. The standard rescue is to cut: split the offending polygons along their intersections until every piece has an unambiguous place in the order. Newell's own extended version of the algorithm does exactly this, testing and cutting as it goes. There is also a mirror-image variant, the reverse painter's algorithm, which paints nearest first and forbids painting anywhere already painted. It skips the buried work entirely — but the moment a layer is partly transparent, the rule collapses: what is behind a transparent surface still has to be drawn, in order, or there is nothing to blend with."

## Beat 4 — Buried, Not Dead (clip: beat4.mp4)
"The painter's algorithm lost its job to a better bookkeeping trick. The Z buffer resolves depth pixel by pixel: every pixel remembers the closest thing drawn to it so far, and anything farther that arrives later is discarded before it is painted. No global sort, no cycles, no cutting — the problem that needed an ordering simply dissolves, and modern graphics hardware is built around it. But notice what the Z buffer cannot do. It decides which single surface wins a pixel. Blending is about two surfaces sharing one — and the over operation is not commutative: swap the two layers and the result changes, because the front layer's coverage is spent first. Something still has to decide the order, and for transparent things — glass, smoke, sprites, windows, every layer of a photo editor — the decision is still the painter's: sort back to front, then blend in that order. Three-dimensional renderers draw their opaque world with the Z buffer and then do exactly this for everything transparent. The algorithm from nineteen seventy-two survives wherever pictures are stacked instead of carved — which is to say, everywhere alpha is used at all."

---

Draft facts, for the record: Wikipedia base — "Painter's
algorithm" (also depth-sort algorithm and priority fill; an
algorithm for visible surface determination that works
polygon-by-polygon; proposed by Martin Newell, Richard
Newell and Tom Sancha in 1972 at CADCentre as a basic method
for the hidden-surface problem; it sorts all the polygons
in a scene by depth and paints them in that order, farthest
to closest, painting over normally invisible parts and so
solving visibility at the cost of having painted invisible
areas; the name refers to painters painting distant parts
of a scene before nearer parts). Primary sources, and what
each anchors:

- Newell, M. E.; Newell, R. G.; Sancha, T. L. (1972). "A
  solution to the hidden surface problem", ACM '72,
  doi:10.1145/800193.569954 — beat 1's proposal and beat 3's
  extended algorithm (Newell's algorithm, the variant that
  provides a method for cutting cyclically overlapping and
  piercing polygons).
- Wikipedia, "Painter's algorithm", § Algorithm and
  Advantages — beat 2's depth order ("the essential
  property of this ordering is that if one object obscures
  part of another, then the first object is painted after
  the object that it obscures"; a valid ordering is a
  topological ordering of the occlusion graph) and the
  mountains–meadows–trees example, which is the article's
  own. The memory point is the article's: in the early
  1970s physical memory was small, and the algorithm
  prioritizes memory efficiency at the expense of
  processing power, since all parts of all images must be
  rendered.
- Wikipedia, "Painter's algorithm", § Limitations — beat
  3's failures verbatim in substance: cyclic overlap
  (polygons A, B and C overlapping so that no above/below
  determination is possible; the offending polygons must be
  cut to allow sorting) and piercing polygons (resolved
  the same way). The reverse painter's algorithm is the
  article's § Variants (paints nearest first, with the rule
  that paint must never be applied to parts already
  painted, unless they are partially transparent).
- Wikipedia, "Painter's algorithm", § Other computer
  graphics algorithms — beat 4's succession: "The flaws of
  painter's algorithm led to the development of Z-buffer
  techniques, which can be viewed as a development of the
  painter's algorithm by resolving depth conflicts on a
  pixel-by-pixel basis, reducing the need for a depth-based
  rendering order." Beat 4's claim that over is not
  commutative is by construction from the operator's
  formula in "Alpha compositing" (the front layer's
  coverage enters asymmetrically); the same article
  supplies the section bridge — "The over operator is, in
  effect, the normal painting operation."

Disagreements and loose ends, flagged rather than resolved:
(1) **Attribution breadth.** Some secondary literature
credits the depth-sort idea more widely (Bouknight 1970 and
others appear in the article's references). The narration
follows the article's own attribution — proposed by
Newell, Newell and Sancha in 1972 — and says "proposed",
not "invented". (2) **Beat 4's survival claim is scoped.**
"Three-dimensional renderers sort transparent objects back
to front" is the standard pipeline practice and follows
from over's order-dependence plus the article's note that
Z-buffer systems still employ painter's variants; it is
stated as practice, not as a quotation, and
order-independent transparency methods (which replace over
with a commutative approximation — noted in "Alpha
compositing") are deliberately left out of the narration as
a later topic the series has not scheduled. (3) No claim
was withheld as untraceable in this episode; the
time-complexity figures in the source (O(n log n + mn)) are
bookkeeping and were kept out of the spoken text.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 35 to Episode 48; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 48 to Episode 50; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 50 to Episode 59; in-text references updated by topic. No teaching content, facts or hedges changed.
