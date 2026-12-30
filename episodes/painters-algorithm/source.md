# Source anchors — What is Painter's Algorithm? (Ep23)

Carried from the approved draft's fact record
(files/doc-review/ep59-painters-algorithm-script-draft-2026-12-20.md).
Wikipedia base: "Painter's algorithm" (fetched Dec 20, 2026),
with "Alpha compositing" for the over-operator bridge.

- Proposed by Martin Newell, Richard Newell and Tom Sancha
  in 1972 (ACM '72, doi:10.1145/800193.569954) as a basic
  method for the hidden-surface problem: sort all polygons
  by depth, paint farthest to closest, painting over.
- Depth order: the essential property is occlusion — if one
  object obscures part of another, the obscuring object is
  painted after the obscured one (a topological ordering of
  the occlusion graph). The mountains–meadows–trees example
  is the article's own. The method prioritizes memory
  efficiency (no per-pixel depth storage) at the expense of
  processing (all parts of all polygons are rendered,
  including parts that end up buried).
- Failures (§ Limitations): cyclic overlap (A over B over C
  over A — no valid order) and piercing polygons; the rescue
  is cutting along intersections (Newell's extended
  algorithm). Reverse painter's algorithm (§ Variants):
  nearest first, never paint where already painted — unless
  partially transparent.
- Beat 4 anchor (reworked Dec 23, 2026 — the
  alpha-requires-the-painter framing): the beat is anchored
  in "Alpha compositing," not in the Z-buffer succession.
  Over is defined on the front/back pair: the front's color
  and coverage combine with the color already accumulated
  behind it, so the back color is an INPUT to the arithmetic
  — a transparent layer cannot be composited before what is
  behind it exists. Over is not commutative (by construction
  from its formula in "Alpha compositing"); "the over
  operator is, in effect, the normal painting operation."
- Succession (§ Other computer graphics algorithms): the
  flaws led to Z-buffer techniques, resolving depth per
  pixel. That remains factually true, but as of the Dec 23,
  2026 rework it is no longer Beat 4's frame: the Z buffer
  is named exactly once in the beat, in a subordinate
  clause about the opaque world only (sentence 11), and
  its mechanics are not explained anywhere in the episode.
  The Dec 23 front-to-back sentence ("For opaque surfaces
  the order stops mattering entirely…") was removed as a
  standalone; its kernel — opaque surfaces can be drawn in
  any order — survives only as a contrast clause in the
  new sentence 3.
- PRODUCTION RULES from the draft's flags: attribution is
  "proposed", never "invented" (wider credits exist in
  secondary literature). Beat 4's survival claim is scoped
  to compositing and layered rendering — transparent things
  are sorted back to front and blended in that order;
  order-independent transparency is deliberately not
  mentioned. Time-complexity figures stay off screen.
  OpenEXR deep data (the modern escape from sorting
  failures) is NOT referenced — that episode sits after
  this section.
