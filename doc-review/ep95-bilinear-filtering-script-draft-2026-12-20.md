# Episode 95 — What is Bilinear Filtering? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 for the Filtering section (Episodes 94–98), commissioned
the same day the section was scoped
(filtering-section-plan-2026-12-20.md).

Placement: Episode 95, second in the Filtering section. It
follows Episode 94 (What is Point Sampling?) directly — the
close-end fix for the failure that episode ended on — and it
is deliberately placed BEFORE Episode 96 (What is
Mipmapping?): François's ruling when the section was split.
Bilinear is a single-level lookup; the pyramid it later
samples has to be taught after the lookup itself.

Continuity: builds on Episode 94's question (which texels, in
what proportion) and its magnification / minification split.
One backward reach to Episode 8: the weighted average is
computed on linear values, because the sRGB hardware decode
happens before filtering — Episode 8's established rule,
invoked in one line, not re-taught. The episode ends by
reframing minification as a problem no lookup can solve,
which is Episode 96's entire subject. Nothing from the
Anti-Aliasing section is taught or promised.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("A P I").
Numbers are written the way the narrator says them ("two by
two", "three quarter"). Narration as drafted: 798 words,
≈5:22 at the series' measured pace. Beat headers below are
planning aids for this draft only — they never reach the
screen.

Factual base (per the owner's standing direction): "Texture
filtering", § Bilinear filtering (fetched Dec 20, 2026) as
the base — bilinear has no standalone Wikipedia article; its
coverage lives there — with "Bilinear interpolation" for the
mathematics, which states the alias outright: in image
processing the operation "is also called bilinear filtering
or bilinear texture mapping". Every hard claim is traced in
the Draft facts.

## Beat 1 — Four Texels and a Set of Weights (clip: beat1.mp4)
"Bilinear filtering answers the lookup question with a committee of four. Take the four texels around the landing point — the two by two block it falls inside — and average them, but not evenly: each texel is weighted by how close the point sits to it. The rule is geometric. A texel's weight is the area of the rectangle on the far side of the point: sit almost on top of one texel and it takes nearly all the weight; sit dead center and all four share equally. The arithmetic is three linear blends — blend the top pair along one axis, blend the bottom pair, then blend the two results along the other axis. Do the axes in the other order and the answer is the same; the mathematics guarantees the two paths meet. Put the point a quarter of the way across the block and halfway down: the near texel takes the largest share, the far corner the least, and the four weights always sum to one — nothing created, nothing lost, the color only redistributed. In image processing this operation is called bilinear interpolation; on a texture, it is bilinear filtering. And one property matters for color: the average is computed on the values the sampler hands over, which — as Episode 8 established — are linear values, decoded from s R G B before filtering, because averages only mean anything in linear light."

## Beat 2 — Magnification, Fixed (clip: beat2.mp4)
"This is the filter that makes textures presentable up close. Where point sampling steps from one flat texel to the next, bilinear crosses the border gradually: as the landing point moves, the weights shift, and the color glides from one texel's value toward its neighbor's. The blocks dissolve into gradients. Terraces become slopes. A magnified photograph looks like a photograph again — soft, inevitably, because no filter can invent detail the texture does not hold, but smooth: no staircase edges, no hard seams. What it cannot do is sharpen: a crisp edge painted inside the texture — a printed letter, a ruled line — comes out softened, its contrast spread across the border it was meant to stop at. The price is four texels read instead of one, and graphics hardware has done this in fixed function for decades, so in practice it is simply the default. When a graphics A P I asks for a magnification filter, the sane answer, then and now, is linear. Point sampling survives beside it as a deliberate choice — pixel art, data, a stylistic edge — not as the default."

## Beat 3 — One Level Is Not Enough (clip: beat3.mp4)
"But notice what bilinear never does: it never looks beyond its two by two block, and it works on one copy of the texture, at full resolution. Minify that texture — shrink it until one pixel covers ten texels, a hundred — and the four samples bilinear takes are four voices out of a crowd of hundreds, chosen by where the point happens to land. The shimmer comes back: the same crawling, sparkling noise point sampling gave us, barely softened. For gentle minification the story is kinder. A surface a little too far away, a texture shown at three quarter size: there, the four weighted samples behave like a tiny weighted average of the neighborhood, a cheap stand-in for the true average, and the picture holds up. Push the ratio further and the stand-in is exposed. The true average would visit every texel the pixel covers — four hundred fetches for one pixel, millions for one floor — and no frame budget survives arithmetic like that. The problem was never the shape of the average. It is that the average is taken over the wrong set — four texels, when the pixel covers four hundred."

## Beat 4 — The Fix Is a Smaller Texture (clip: beat4.mp4)
"One famous machine shows how deep the four-texel habit ran: the Nintendo 64 filtered with only three texels instead of four, a hardware shortcut whose lopsided weights skew the texture visibly — a quirk known as triangulation bias. Three, four: the count was never the point. No lookup, however clever, can summarize hundreds of texels by visiting four of them, for every pixel, every frame. So the industry stopped trying to summarize on the fly. The A P Is keep the two ends separate anyway — magnification and minification take different filter settings, and nothing forces the same answer at both ends of the zoom. It is the far end that needs a new idea. If a surface will be seen small, average the texture in advance, once, and keep the smaller copy beside the original; when the surface is far away, sample the copy. Precompute the average, and pay for it once, in memory, instead of forever, in fetches. That pre-averaged family of copies is the mip chain — and it gets the next episode to itself."

---

Draft facts, for the record: Wikipedia base — "Texture
filtering", § Bilinear filtering (the four nearest texels to
the pixel center are sampled at the closest mipmap level and
combined by weighted average according to distance; this
removes the blockiness seen during magnification, giving a
smooth gradient of color change from one texel to the next
instead of an abrupt jump as the pixel center crosses the
texel boundary; bilinear filtering for magnification is
common; used for minification without mipmapping it suffers
the same aliasing and shimmering as nearest-neighbor, but
"for modest minification ratios it can be used as an
inexpensive hardware accelerated weighted texture
supersample" — beat 3's "tiny weighted average" and "cheap
stand-in", in the article's own framing) and "Bilinear
interpolation" (repeated linear interpolation, first in one
direction, then the other; the result is independent of
which axis is interpolated first; as a weighted mean, each
weight is the product form whose geometric reading is the
opposite sub-rectangle's area — beat 1's weight rule is the
article's weighted-mean visualisation stated in words).
Primary and episode sources, and what each anchors:

- "Texture filtering", § Bilinear filtering, on the Nintendo
  64: an unusual version using only three pixels, "known as
  3-point texture filtering", adopted "due to hardware
  optimization concerns", introducing "a noticeable
  'triangulation bias'" — beat 4's anecdote, with the
  article's patent reference left in the fine print.
- Episode 8 (produced script): "That decode is also what
  makes filtering correct. Bilinear, trilinear, and
  anisotropic filtering average neighboring texels, and
  averaging only works in linear light" — beat 1's closing
  line is this established series claim applied, not a new
  one; this episode is where the promise Episode 8 made
  ("filtering" as a named trio) starts being cashed.

Disagreements and loose ends, flagged rather than resolved:
(1) **The name overpromises, slightly.** "Bilinear
interpolation" is careful that the interpolant as a whole
"is not linear but rather quadratic in the sample location"
— it is linear along either axis, quadratic along a
diagonal. The narration says "linear blends" and "linear
along the axes" only, which is exactly the defensible claim;
the diagonal subtlety is withheld from the narration and
recorded here. (2) **"At the closest mipmap level."** The
Texture filtering section describes bilinear as sampling at
the closest mipmap level — the combined sampler state. This
episode, per François's ordering, teaches bilinear as a
single-level operation and defers levels to Episode 96;
nothing in the narration denies levels exist (beat 4
introduces them as the next step), but a viewer cross-reading
the article will find the two presented in the other order.
Flagged as a deliberate pedagogical inversion, ruled by the
owner. (3) **The tent shape.** The weighted average here is
the two-dimensional tent (triangle) filter; the narration
never names the tent, because the section's vocabulary stays
at the API level (nearest / linear). Recorded here in case
production wants the chip. None of the interpolation
formulae, the unit-square algebra, or the barycentric form
in the mathematics article are in the spoken text; they are
bookkeeping for production.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 71 to Episode 84; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 84 to Episode 86; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 86 to Episode 95; in-text references updated by topic. No teaching content, facts or hedges changed.
