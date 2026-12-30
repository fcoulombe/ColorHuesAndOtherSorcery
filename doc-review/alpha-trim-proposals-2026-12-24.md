# Alpha Compositing trim proposals — Ep23, Ep25, Ep27 (Dec 24, 2026)

**Status: PROPOSAL ONLY.** No production files changed, nothing re-recorded. Prepared under the
owner's Dec 24, 2026 decision (publishing chat): Ep23, Ep25 and Ep27 must be under 5 minutes
before anything from the Alpha Compositing section publishes.

**Counting method:** narration only — the quoted beat text in each episode's `script.md`,
counted word by word. **Runtime method:** each episode's own measured pace, taken from its
current final (final duration minus the standard 17 s intro/outro, divided by current word
count): Ep23 = 2.34 words/s (140.6 wpm) · Ep25 = 2.23 words/s (133.6 wpm) · Ep27 = 2.28
words/s (136.5 wpm). Estimates assume the re-recorded takes run at the same pace as the
current ones.

**An explicit flag, up front:** none of the three episodes can reach the ~530-word
complex-topic target without deleting material the owner approved on Dec 23, 2026 or a
demonstration that carries the episode's argument. Each plan below therefore proposes the
tightest defensible count under the 660-word hard cap, says exactly why 530 fails for that
episode, and lands under 5:00 at the episode's measured pace. If the owner wants 530 anyway,
the additional passage that would have to go is named in each plan so the trade is his to make.

All Dec 23, 2026 rework decisions are preserved: Ep23 beat 4 stays "Alpha Still Needs the
Painter"; Ep25's tally opening and blue-surround filtering demo stay intact as arguments;
Ep27's seam demo, checkerboard/squint/melt, and closing line stay — the closing line is
untouched, word for word.

---

## Ep23 — Painter's Algorithm (painters-algorithm)

**Current: 841 words** (beat 1: 185 · beat 2: 193 · beat 3: 208 · beat 4: 255) — final 375.80 s.
**Proposed: 622 words** (−219) → **expected final ≈ 4:42**.

**Why not 530:** beat 4 (255 words) is the owner-approved Dec 23 argument and compresses only
to ~222 without losing a step of the glass-over-interior logic; beat 1 must answer Ep22's
closing stack-order question; beat 3 needs both failure cases (ring + piercing) plus the
cutting rescue. Reaching 530 would require deleting either the piercing-polygons case or
beat 2's wasted-paint passage — both are core teaching content. 622 is the floor that keeps
every argument.

### Cut plan

**Beat 1 — 185 → 132 (−53)**
- COMPRESS "Where a nearer thing belongs, it simply covers what is already there…" — drop the
  tail "because every layer lands on top of the last" → "…it simply covers what is already
  there — the painter never has to erase." **−10**
- COMPRESS "In nineteen seventy-two, Martin Newell, Richard Newell and Tom Sancha proposed
  the same method for computers, as a way to solve the hidden-surface problem: deciding which
  parts…" — drop the gloss after the colon → "…proposed the same method for computers, to
  solve the hidden-surface problem." **−15**
- COMPRESS "Their algorithm sorts everything in the scene by depth, then draws it back to
  front…" → "Their algorithm sorts the scene by depth and draws it back to front, farthest
  first, nearest last." **−2**
- CUT "Whatever a nearer polygon covers, it covers by painting over — visibility is not
  calculated, it is buried." — restates the covering point in polygon terms one sentence
  after the painter version; the draw-order sentence already carries it. **−18**
- COMPRESS "It is also called depth sorting, and it is the first real answer this series has
  to the question the last episode set up…" → "It is also called depth sorting, and it
  answers the question the last episode set up: given layers that overlap, in what order do
  you draw them?" The Ep22 answer function is preserved. **−8**

**Beat 2 — 193 → 126 (−67)**
- CUT "The algorithm never asks how far away anything is, in meters." — the preceding
  sentence ("The sorting sounds like it needs exact distances, and it does not") already
  makes the point. **−11**
- COMPRESS "The order that results is called a depth order, and it only has to respect
  occlusion — mountains before meadows before trees works even though some trees stand
  farther away than some meadow grass, because…" — drop the meadow-grass aside → "…works,
  because no meadow ever hides a tree." **−12**
- CUT "Any order that never paints a covering object before the things it covers is a valid
  one." — formal restatement of the depth-order definition just given. **−17**
- CUT "The method is cheap in exactly the currency the early nineteen seventies were short
  of: memory." — period colour; the next sentence carries the substance (no per-pixel
  bookkeeping). **−16**
- COMPRESS "There is no per-pixel bookkeeping, no depth stored for every point on the
  screen — just a sorted list and a canvas." → "No per-pixel bookkeeping, no depth stored
  for every point on the screen — just a sorted list and a canvas." **−3**
- COMPRESS "In a dense scene, most of what gets drawn is drawn only to be covered — wasted
  paint, spent on pixels nobody will ever see." → "…drawn only to be covered — wasted
  paint." **−8**

**Beat 3 — 208 → 142 (−66)**
- COMPRESS "Two polygons can also pierce each other, crossing like two cards pushed through
  one another, so that each is in front along part of their overlap and behind along the
  rest." → "Two polygons can also pierce each other, like two cards pushed through one
  another — each in front along part of the overlap, behind along the rest." **−5**
- COMPRESS "The standard rescue is to cut: split the offending polygons along their
  intersections until every piece has an unambiguous place in the order." → "…until every
  piece has an unambiguous place." **−3**
- CUT the reverse painter's algorithm passage, both sentences: "There is also a mirror-image
  variant, the reverse painter's algorithm, which paints nearest first and forbids painting
  anywhere already painted." + "It skips the buried work entirely — but the moment a layer is
  partly transparent, the rule collapses…" — a side-excursion: the beat's argument (no valid
  order → cut the pieces) is complete without it, and beat 4 makes the transparency point
  itself, in full. **This is the episode's biggest single cut: −58.**

**Beat 4 — 255 → 222 (−33)** *(protected beat; compressions only, no argument step removed)*
- COMPRESS "For an opaque surface the nearest color is the whole answer, in any order —
  hardware settles that pixel by pixel, no sequence required." → "…in any order — no
  sequence required." This also leaves the beat-4 close ("Renderers settle the opaque world
  with the Z buffer, pixel by pixel…") as the beat's single Z-buffer reference, matching the
  Dec 23 decision that the Z-buffer is named once, subordinate. **−7**
- COMPRESS "Paint the glass first and it has nothing to blend with — the pixel cannot be
  finished; paint the interior after, and the opaque paint buries the glass outright." →
  drop "the pixel cannot be finished;" **−6**
- COMPRESS "So wherever alpha is involved — glass, smoke, sprites, windows, every layer of a
  photo editor — the order is forced: back to front, then blend." → "So wherever alpha is
  involved — glass, smoke, sprites — the order is forced: back to front, then blend." **−9**
- COMPRESS "The algorithm from nineteen seventy-two survives wherever pictures are stacked
  instead of carved — which is to say, everywhere alpha is used at all." → "The algorithm
  from nineteen seventy-two survives wherever pictures are stacked instead of carved."
  **−11**

**Survives untouched:** the painter opening sequence (sky / meadows / trees), the title
landing ("The method took the painter's name"), the hide-question pair in beat 2, the wasted-
paint mechanism sentence, the ring passage and "Ask which one is painted last…", Newell's
cutting attribution, and in beat 4 the thesis sentence, the mix definition, the glass-over-
interior passage, "The back color is an input to the arithmetic, not a backdrop," the
correct-order arm ("Paint the interior first…"), the non-commutativity sentence, the Z-buffer
close, in full.

**Clips affected:** all four — `clips/beat1.mp4` through `clips/beat4.mp4` re-render against
the new timings (every beat's narration changes). The cinematic plates
(`plate-canvas.mp4`, `plate-vista.mp4`) carry no narration timing and are unaffected.

**Neighbour-reference check:** beat 1's closing sentence still answers Ep22's stack-order
question (compressed, function intact). No line in Ep23 points at Ep24 or Ep26. Nothing in
this plan falsifies a neighbour.

---

## Ep25 — Premultiplied Alpha (premultiplied-alpha)

**Current: 814 words** (beat 1: 239 · beat 2: 190 · beat 3: 193 · beat 4: 192) — final 382.73 s.
**Proposed: 602 words** (−212) → **expected final ≈ 4:47**.

**Why not 530:** the two protected demonstrations — beat 1's arithmetic tally and beat 2's
filtering/fringe demo — set a floor of ~320 words between them, and the episode's second
argument (what premultiplied storage can say: the zero-alpha emitter, OpenEXR, float) cannot
be deleted without hollowing out the episode the section's finale (Ep27) builds on. 530
would mean cutting either the OpenEXR/float passage or the formats-split passage in beat 4.
Note also that Ep25 has the slowest narration pace of the three (2.23 words/s), so its word
budget buys less time than the others'.

### Cut plan

**Beat 1 — 239 → 175 (−64)** *(tally argument intact: premise, worked example, collapsed
formula, emission/occlusion all survive)*
- COMPRESS "Porter and Duff's paper asked why that multiply should be repeated at every step
  of every composite…" → "…why that multiply should repeat at every step of every composite…"
  **−1**
- COMPRESS "Before the front pixel's color can be blended, it is weighted by its alpha — a
  half-covered green contributes half its green." → "Before a front pixel can blend, its
  color is weighted by its alpha — a half-covered green contributes half its green." **−2**
- COMPRESS "In straight alpha — the representation assumed so far — the color channels hold
  the surface's color at full strength, alpha kept separate beside it." → "In straight alpha,
  the color channels hold the surface's color at full strength, with alpha kept separate."
  **−8**
- COMPRESS the worked example: "Straight alpha stores exactly that: green point seven, alpha
  point five." → "Straight alpha stores green point seven, alpha point five." and
  "Premultiplied alpha stores the product…" → "Premultiplied stores the product…" **−4**
- CUT "The stored R G B is no longer the surface's color." — restates the worked example's
  result; the emission sentence that follows makes the point positively. **−11**
- COMPRESS "The reward shows in the over formula, which collapses: front over back becomes…"
  → "The over formula collapses: front over back becomes…" **−5**
- CUT "It is also cheaper arithmetic: one multiplication per channel, already paid, that no
  composite in the chain has to spend again." — the tally visual already counts this cost on
  screen, and the "done once, in advance" premise is stated in the beat's third sentence.
  **−21**
- CUT "The whole Porter-Duff family takes its simple form only in this representation." —
  the beat's closing sentence ("Premultiplication is not an optimization layered on top of
  the algebra; it is the form the algebra was written in") makes the same claim in stronger
  form and stays. **−12**

**Beat 2 — 190 → 147 (−43)** *(filtering/fringe demonstration intact as an argument)*
- COMPRESS "In straight alpha, a fully transparent pixel still carries a full-strength color
  — the red around a sprite's edge, the black in an empty corner." → drop the second
  example: "…— the red around a sprite's edge." **−7**
- COMPRESS "That color is supposed to be invisible — alpha zero means it contributes nothing
  — but the average does not know that." → "That color is supposed to be invisible, but the
  average does not know that." **−8**
- COMPRESS "Shrink the image and the invisible colors bleed into the visible ones: the
  sprite grows a halo in a color that was never on screen." → "…the sprite grows a halo."
  **−8**
- COMPRESS "Semi-transparent pixels are mis-weighted too: the average treats their color as
  if it were fully there, so faint pixels shout above their coverage." → "Semi-transparent
  pixels are mis-weighted too: their color counts as if fully there, above its coverage."
  **−8**
- COMPRESS "A transparent pixel's stored color is already zero — scaled away by its own
  alpha — so it contributes exactly nothing to any average." → "…so it contributes nothing
  to any average." **−3**
- CUT "This is the second fringe story of the series." — framing label only; the Ep8
  cross-reference sentence that follows carries the substance and stays. **−9**

**Beat 3 — 193 → 136 (−57)**
- COMPRESS "In straight alpha that pixel is close to a contradiction — fully transparent,
  yet colored — and tools routinely discard its color as garbage." → "In straight alpha that
  pixel is a contradiction — fully transparent, yet colored — and tools discard its color."
  **−7**
- COMPRESS the OpenEXR sentence: "Open E X R is built on exactly this reading: by the
  format's own convention, every color channel is stored premultiplied by alpha, so
  foreground plus one-minus-alpha times background is a correct over — and a pixel with
  color but zero alpha is legal there: a flame, stored in a file." → "Open E X R is built on
  exactly this reading: every color channel is stored premultiplied by alpha, and a pixel
  with color but zero alpha is legal there." The over-formula restatement is cut (the
  formula was already derived in beat 1); the flame image survives in the beat's own
  flame/flare/glow triplet. **−22**
- CUT "In film work, premultiplied is simply the norm." — a one-line industry aside; the
  float argument that follows does not depend on it. **−8**
- COMPRESS "And in the float buffers of the H D R episodes, it stops being a preference." →
  "In float buffers, it stops being a preference." **−8**
- COMPRESS "Half-float pixels can hold values in the thousands — a light source, a specular
  highlight — and an alpha of zero sitting on values like that is a loaded leak: filter the
  image, and the invisible thousands average straight into their visible neighbors." →
  "Half-float pixels can hold values in the thousands, and alpha zero on values like that is
  a loaded leak: filter the image, and the invisible thousands average into their visible
  neighbors." **−12**

**Beat 4 — 192 → 144 (−48)**
- COMPRESS "Squeezing color through a small alpha costs precision: at low alpha the stored
  color is a small number kept in few steps, and if the image is later brightened, or its
  alpha stripped away, the coarseness shows." → "Squeezing color through a small alpha costs
  precision: the stored color is a small number, and if the image is later brightened or its
  alpha stripped, the coarseness shows." **−8**
- COMPRESS "Getting the straight color back means dividing by alpha — and at alpha zero the
  division fails; the transparent pixel's original color is gone, spent." → "Recovering the
  straight color means dividing by alpha — at alpha zero the division fails, and the
  original color is gone." **−5**
- COMPRESS "All of it matters in eight-bit files, which is why the formats split: P N G
  stores straight alpha, Open E X R stores premultiplied, and neither file announces which
  in so many words." → "In eight-bit files the formats split: P N G stores straight, Open
  E X R stores premultiplied, and neither file announces which." **−12**
- CUT "Knowing which representation a file uses is not a detail — it is the difference
  between the right picture and a wrong one." — aphoristic restatement of the preceding
  sentence's concrete consequences (twice-multiplied and too dark / never-multiplied and
  washed out), which stays. **This is the episode's biggest single cut: −23.**

**Survives untouched:** the tally spine ("Every over operation spends a multiplication," the
worked 0.7 × 0.5 = 0.35 example, the emission/occlusion sentence, the collapsed over formula,
the closing "form the algebra was written in"), beat 2's honest-average mechanism and the
full Ep8 cross-reference pair, beat 3's emitter definition and flame/flare/glow triplet and
"In float, premultiplied is close to mandatory," and beat 4's float pivot, the
twice-multiplied/washed-out consequence sentence, and the complete Ep26 handoff ("…turns out
to be a door… That is the next episode").

**Clips affected:** all four — `clips/beat1.mp4` through `clips/beat4.mp4` re-render against
the new timings. The plates (`plate-flame.mp4`, `plate-panes.mp4`) are unaffected.

**⚠ Flag for the owner's ruling (not changed by this plan):** beat 2's cross-reference
sentence — "Episode Eight blamed fringes on blending in **encoded space**…" — uses the phrase
the series rule replaced with "blend in gamma space" (the on-screen text is already correct;
this is the open rulings-pile item on this episode). Since beat 2 must be re-recorded for the
trim anyway, this is the natural moment to fix the wording in the same pass — but the plan
leaves the sentence verbatim as written; the wording change is the owner's call. The next
sentence's forward reference ("the last episode of this section separates them") remains
true: Ep27 is still the section's last episode and still separates the two fringe causes.

---

## Ep27 — Linear vs Gamma Blending (linear-vs-gamma-blending)

**Current: 873 words** (beat 1: 189 · beat 2: 251 · beat 3: 210 · beat 4: 223) — final 400.53 s.
**Proposed: 631 words** (−242) → **expected final ≈ 4:54**.

**Why not 530:** this is the section finale carrying two protected demonstrations — the
checkerboard/squint/melt sequence alone is ~200 words of load-bearing steps where every
sentence is a stage of the measurement (0.5 → 0.22 → 186 → squint → 128 vs 186) — plus the
alpha-aims-the-error argument and the linear-pipeline synthesis. Reaching 530 would require
deleting one of two named teaching passages whole: the "why gamma persisted" history
(beat 3) or the "alpha stays linear" passage (beat 4). Both are load-bearing — the first
explains the world the viewer actually composites in, the second is the pipeline's one
exception and the section's last new fact. 631 keeps both, compressed. **Margin note:**
Ep27's margin under 5:00 is the thinnest of the three (~6 s at measured pace). If the new
takes run slow, the named fallback is beat 2's closing sentence ("The only question is
whether it was computed on the light, or on the codes," −15), which brings the plan to
~616 words / ≈4:50.

### Cut plan

**Beat 1 — 189 → 106 (−83)**
- COMPRESS "Episode Eight ended its blending beat with a warning: blend in the stored,
  encoded values, and translucent overlaps come out too dark…" → "Episode Eight ended with a
  warning: blend in the stored, encoded values, and translucent overlaps come out too dark…"
  **−3**
- CUT "That episode was talking about the framebuffer — a G P U blending one texture into
  the surface behind it." — the next sentence's "in its other home: compositing" carries the
  relocation on its own. **−20**
- COMPRESS "This episode returns to the same bug in its other home: compositing, where
  layers are stacked by hand and the blending is weighted by alpha." → "…where layers are
  stacked and blended by alpha." **−5**
- CUT "The setup is identical at heart." — transition filler. **−6**
- COMPRESS "They are gamma-encoded — compressed by a power curve so that a small number of
  bits is spent where the eye is most sensitive, the bargain this series struck back in the
  S D R episodes." → "They are gamma-encoded — compressed by a power curve that spends a
  small number of bits where the eye is most sensitive." **−15**
- CUT "Arithmetic on encoded values is arithmetic on the compression, not on the light." —
  an aphorism whose content the beat states twice in plain form ("The values in an ordinary
  image are not light" and "Compositing is nothing but arithmetic…"), both of which stay.
  **−13**
- COMPRESS "Run the averaging on the encoded numbers and every translucent edge, every soft
  shadow, every overlap inherits the error." → "…every translucent edge, every soft shadow
  inherits the error." **−2**
- CUT "The fringe Episode Eight found at a texture's border is what this error looks like at
  a layer's edge." — closing restatement of the beat's opening warning; the beat now closes
  on the consequence sentence. **−19**

**Beat 2 — 251 → 202 (−49)** *(the checkerboard/squint/melt demonstration — the owner's
inserted sentences included — survives step for step)*
- CUT "The size of the error is easy to underestimate, because encoded numbers look so
  reasonable." — the demonstration can open directly on the middle code; the underestimation
  point is what the demo itself proves. **−15**
- COMPRESS "Take the middle code: point five, one twenty-eight on an eight-bit dial — the
  value everyone calls fifty percent gray." → "Take the middle code: point five, one
  twenty-eight — the value everyone calls fifty percent gray." **−5**
- COMPRESS "Undo the encoding, with the usual exponent of about two point two, and point
  five becomes roughly point two two: about a fifth of the light, not a half." → "Undo the
  encoding and point five becomes roughly point two two: about a fifth of the light, not a
  half." **−9**
- COMPRESS "Average the encoded codes instead and the answer is one twenty-eight — a blend
  visibly, measurably too dark, darker than the physics it claims to mix." → "Average the
  encoded codes instead and the answer is one twenty-eight — visibly, measurably too dark."
  **−11**
- CUT "Nothing in the example is exotic." — filler between the result and its
  generalization. **−6**
- COMPRESS "Every gradient, every anti-aliased edge, every semi-transparent pixel in every
  composite is this average, computed somewhere." → "Every gradient, every anti-aliased
  edge, every semi-transparent pixel is this average, computed somewhere." **−3**

**Beat 3 — 210 → 172 (−38)**
- COMPRESS "Src-over weights the foreground by its coverage and the background by whatever
  the foreground leaves open — and when both colors are encoded, the weights are applied to
  the wrong quantities, by an amount that changes with the coverage." → "Src-over weights
  the foreground by its coverage and the background by what the foreground leaves open — and
  when both colors are encoded, those weights land on the wrong quantities." (The
  coverage-dependence is then carried by the vanishing/peaking sentences that follow.)
  **−10**
- MERGE "At full coverage the error vanishes. At zero coverage it vanishes." → "At full or
  zero coverage, the error vanishes." **−3**
- COMPRESS "In between — exactly where edges, smoke, glass and soft shadows live — it peaks:
  the overlap comes out too dark, and its hue shifts, because each channel's error depends
  on that channel's own values." → "…and its hue shifts, because each channel errs by its
  own amount." **−4**
- COMPRESS "Premultiplication is pulled in too — multiply color by alpha in gamma space and
  the stored color is wrong before blending even starts, which is why the correct order is
  fixed: premultiply in linear space, then encode." → "Premultiplication is pulled in too:
  multiply by alpha in gamma space and the stored color is wrong before blending starts —
  so premultiply in linear space, then encode." The fixed-order point (the Ep25 link)
  survives. **−10**
- MERGE the three "why gamma persisted" sentences ("Yet gamma-space compositing is
  everywhere, because for decades it was the affordable option." / "Decoding every pixel of
  every layer costs real work, eight-bit pipelines were built around the stored values, and
  the error is polite…" / "Much shipped software blends in gamma space to this day, and its
  soft shadows carry the seam.") → "Yet gamma-space compositing is everywhere, because for
  decades it was the affordable option: eight-bit pipelines were built around the stored
  values, and the error is polite — it darkens and fringes rather than breaking the picture.
  Much shipped software blends in gamma space to this day, and its soft shadows carry the
  seam." **−11**

**Beat 4 — 223 → 151 (−72)**
- CUT "The correct pipeline is by now familiar, because it is the one the H D R episodes
  built for other reasons." — the beat can open on the pipeline itself ("Decode everything
  to linear light on the way in"); the HDR callback is colour, not content. **−21**
- COMPRESS "Composite there — over, in, atop, xor, plus, the Porter-Duff family and every
  blend mode — in values proportional to light, where coverage weighting and
  premultiplication are the operations physics would perform." → "Composite there, in values
  proportional to light." The operator list is Ep24's content recited; the physics claim was
  argued in beats 1–3. **This is the episode's biggest single cut: −25.**
- COMPRESS "Keep the working buffers in float, where nothing clips and nothing is rounded
  mid-flight." → "Keep the working buffers in float, where nothing clips mid-flight." **−4**
- COMPRESS "It is a fraction of coverage — a geometric quantity — and it is carried linearly
  in both worlds, because encoding it would corrupt the weights the pipeline exists to
  protect." → "It is a fraction of coverage — a geometric quantity — carried linearly in
  both worlds, because encoding it would corrupt the weights." **−10**
- COMPRESS "This is why the modern rendering world, which lives in scene-linear float from
  the first light to the final tone map, gets compositing right almost by accident — and why
  the eight-bit editor, compositing in gamma space, has to be taught." → "This is why the
  modern rendering world, living in scene-linear float, gets compositing right by accident —
  and why the eight-bit editor, compositing in gamma space, has to be taught." **−12**

**Survives untouched:** beat 1's thesis pair ("The values in an ordinary image are not
light" / "Compositing is nothing but arithmetic…"); the entire checkerboard sequence — the
construction sentence, "Squint at it," the squint-average, "That gray is not the middle
code," "It is the brighter patch — the one at one eighty-six," the composite test and both
answers (186 linear / 128 encoded), and the closing question ("…computed on the light, or on
the codes"); beat 3's thesis pair ("Opaque blending can sometimes hide this error. Alpha
cannot, because alpha aims it.") and the fringe-signature sentence; beat 4's pipeline steps,
"Alpha is not a brightness," and the closing three sentences in full — including, verbatim:
"What runs this pipeline for a living is where the series goes next: Color in Software — the
color-managed tools of the trade, beginning with the working color space."

**Clips affected:** all four — `clips/beat1.mp4` through `clips/beat4.mp4` re-render against
the new timings (beat 2's clip re-renders for timing even though its demonstration
sentences are untouched — the cuts around them shift every onset). The plates
(`plate-gradient.mp4`, `plate-suite.mp4`) are unaffected.

**Neighbour-reference check:** beat 4's closing line is verbatim, as required; beat 1's Ep8
reference survives (compressed); beat 3's premultiplication passage keeps the Ep25 link
(premultiply in linear) in compressed form. No cut falsifies a neighbour reference. Ep24's
beat-4 forward pointer to Ep26 is outside this episode and untouched, as instructed.

---

## Summary

All three episodes were drafted to the old ~800-word template and then reworked for content
on Dec 23, 2026 without a length pass, which is why they sit at 841 / 814 / 873 words against
finals of 6:16 / 6:23 / 6:41. The plans cut them to **622 (Ep23), 602 (Ep25) and 631 (Ep27)
words**, landing at an expected **≈4:42 / ≈4:47 / ≈4:54** — all under the owner's 5-minute
line and under the 660-word hard cap, but all above the ~530 complex-topic target, in each
case because a protected element sets the floor: Ep23's owner-approved beat-4 argument,
Ep25's twin demonstrations (tally + filtering) compounded by the slowest narration pace of
the three, and Ep27's step-by-step checkerboard measurement plus its protected close. The
cuts concentrate in framing, restatement and side-excursions (the reverse painter's
algorithm, the film-work aside, the framebuffer callback, the operator recital) rather than
in any demonstration or argument step; every beat of every episode still needs a clip
re-render, and one open wording item (Ep25's "encoded space") is flagged for the owner's
ruling rather than silently fixed.

---

## Ep24 — Porter-Duff (porter-duff) — appended Dec 24, 2026

**Status: PROPOSAL ONLY, same terms as above.** Added when the owner extended the trim batch
to Ep24 the same morning (351.03 s final — under 6 minutes, but over the 5-minute ceiling).
Counted and costed by the same method: narration only, the episode's own measured pace —
(351.03 − 17) / 805 = **2.41 words/s (144.6 wpm)**, the fastest pace of the four, so its word
budget buys more time than the others'.

**Current: 805 words** (beat 1: 183 · beat 2: 201 · beat 3: 222 · beat 4: 199) — final 351.03 s.
**Proposed: 633 words** (−172) → **expected final ≈ 4:40**.

**Why not 530:** the episode is definitional end to end — the four-regions geometry (beat 1),
over's two-part arithmetic (beat 2), four operator definitions that are the literal content
of beat 3's owner-approved practical-examples rework (gear-icon BACK + amber wash FRONT for
In / Out / Atop / Xor), and beat 4's protected finale and Ep25 handoff. Reaching 530 needs
another ~103 words beyond this plan, and there is no restatement left of that size: it would
take two of {beat 2's color-arithmetic sentence (39 words — the second half of over's
definition), one whole operator definition (Xor, 26 — the operator whose Dec 23 demo values
were verified pixel by pixel), beat 4's storage-cascade handoff to Ep25 (37), beat 1's
four-regions passage (the foundation every later beat and the beat-3 visuals stand on)}.
633 is the floor that keeps every definition, every demonstration and both handoffs.

### Cut plan

**Beat 1 — 183 → 139 (−44)**
- CUT "It asked a deceptively simple question." — the question itself is posed two sentences
  later ("What are all the sensible ways to combine them?"); the setup line is a duplicate
  frame. **−6**
- COMPRESS "Where the two pixels overlap on the page, there are only four regions to think
  about: the part covered only by the front pixel, the part covered only by the back pixel,
  the part covered by both, and the part covered by neither." → "Where the two pixels
  overlap, there are only four regions: covered only by the front, only by the back, by both,
  and by neither." The four regions themselves — the episode's foundation — are all named.
  **−19**
- COMPRESS "Every compositing operation is a decision about those regions — which ones
  survive into the result, and whose color fills the ones that do." → "Every compositing
  operation is a decision about those regions: which survive, and whose color fills the ones
  that do." **−5**
- COMPRESS "Answer for all four regions and you have an operator. Answer differently and you
  have another." → "Answer for all four and you have an operator; answer differently,
  another." **−4**
- COMPRESS "Porter and Duff worked through the family, and their names for its members —
  over, in, out, atop, xor, plus — are still the vocabulary of every compositor, graphics
  library and G P U blend unit that followed." → "Their names for its members — over, in,
  out, atop, xor, plus — are still the vocabulary of every compositor, graphics library and
  G P U blend unit." The roster is untouched (Plus stays a name in the list, exactly as the
  Dec 23 dedupe left it — its one treatment remains beat 4). **−10**

**Beat 2 — 201 → 149 (−52)**
- COMPRESS "The family's head is over, the operator the last two episodes kept circling." →
  "First, over — the operator the last two episodes kept circling." The Ep22/Ep23 reference
  survives word for word in substance. **−2**
- COMPRESS "Its coverage arithmetic can be said in one breath: the result's alpha is the
  front pixel's coverage, plus the back pixel's coverage scaled by the fraction the front
  leaves uncovered — everything the front does not hide, the back still shows through." →
  "The result's alpha is the front pixel's coverage, plus the back pixel's coverage scaled
  by the fraction the front leaves uncovered." The formula sentence is verbatim; what goes is
  the breath framing and the plain-words gloss, which restates "the fraction the front leaves
  uncovered" — and beat 1's regions already gave the intuition. **This is the episode's
  biggest single cut: −21.**
- COMPRESS "The front contributes its color weighted by its coverage; the back contributes
  its color weighted by its coverage and by that same uncovered fraction; and the total is
  divided by the result's alpha…" → "The front contributes its color weighted by its
  coverage; the back, its color weighted by its coverage and that same uncovered fraction;
  the total is divided by the result's alpha…" **−3**
- CUT "The shortest summary on record is that over is, in effect, the normal painting
  operation." — a quoted-summary flourish; the painter link is made in the episode's own
  words by the next sentence, which stays. **−16**
- COMPRESS "The painter's algorithm was a drawing order; Porter and Duff turned it into
  arithmetic that works per pixel, for partial coverage, in whatever order the layers are
  given." → "…arithmetic that works per pixel, for partial coverage." (The dropped tail was
  also the beat's loosest clause.) **−7**
- COMPRESS "Stack three layers and the top pair combine into a single result, which then
  goes over the third." → "Stack three layers: the top pair combine into a single result,
  which goes over the third." **−2**
- COMPRESS "That chaining is what a compositor does all day — and the arithmetic only stays
  this simple because of how the color is stored, a thread the next episode picks up." →
  "That is what a compositor does all day — and the arithmetic stays this simple only
  because of how the color is stored, a thread the next episode picks up." The Ep25 handoff
  is intact. **−1**

**Beat 3 — 222 → 167 (−55)** *(all four operator definitions survive — they are the Dec 23
practical-examples rework's content; compressions are wording only)*
- COMPRESS "In keeps the front pixel only where the back pixel covers: front in back shows
  the foreground clipped to the background's shape — the alpha equivalent of a cookie
  cutter — and the back pixel's own color never appears at all." → "In keeps the front only
  where the back covers: the foreground clipped to the background's shape — the alpha
  equivalent of a cookie cutter — and the back's own color never appears." **−9**
- COMPRESS "Out is the stencil inverted: front out back keeps the front only where the back
  is absent." → "Out is the stencil inverted: the front kept only where the back is absent."
  **−3**
- COMPRESS "The background punches a hole in the foreground, which is why its full name is
  held out by, a phrase borrowed from holdout mattes in film work." → "The background punches
  a hole in the foreground — hence its full name, held out by, from holdout mattes in film."
  The hole the demo punches is untouched. **−6**
- COMPRESS "Atop puts the front over the back, but only inside the back's coverage: the
  result has exactly the back pixel's alpha — its silhouette — with the front's appearance
  laid into it." → "…the result keeps exactly the back's alpha — its silhouette — with the
  front's appearance laid in." **−2**
- COMPRESS "Xor keeps each pixel only where the other is absent: where the two overlap, both
  are cancelled and the result is transparent — an exclusive-or, run on coverage." → "…where
  they overlap, both are cancelled and the result is transparent — an exclusive-or on
  coverage." **−2**
- CUT "Each operator also has a reverse twin — rover, rin, rout, ratop — with the two pixels'
  roles exchanged." — named once, never used again anywhere in the series, and not part of
  the Dec 23 rework; the four operators the demos actually show are untouched. **−19**
- CUT "None of this is exotic." — the closing sentence makes the same point concretely
  (mattes, textures, the four regions) and stays. **−5**
- COMPRESS "In and out are how mattes cut, atop is how a texture is fitted inside a shape,
  and every one of them is computed from the same four regions as over." → "In and out cut
  mattes; atop fits a texture inside a shape; all are computed from the same four regions as
  over." **−9**

**Beat 4 — 199 → 178 (−21)** *(protected beat: the Plus passage, the verbatim successor
sentence, the finale vignettes and the storage cascade all survive; compressions only)*
- COMPRESS "Plus does not divide the pixel between front and back at all: it adds them —
  color to color, coverage to coverage." → drop "at all". **−2**
- MERGE "Step back, and the family's shape is the real point." + "Porter and Duff did not
  publish a list of effects." → "Step back: Porter and Duff did not publish a list of
  effects." **−9**
- COMPRESS "They published an algebra: a small set of operators, each defined for every pixel
  from the same coverage geometry, which can be chained and combined to build any stacking a
  compositor needs." → "They published an algebra: a small set of operators, each defined
  for every pixel from the same coverage geometry, chainable into any stacking a compositor
  needs." **−6**
- COMPRESS the finale vignette sentence: "…when a game engine blends a particle into the
  scene, the arithmetic underneath is this paper's." → "…when a game engine blends a
  particle, the arithmetic underneath is this paper's." All three vignettes (editor layers /
  OS window / particle burst) and their visuals are untouched. **−3**
- COMPRESS "Nineteen eighty-four is also the year the algebra quietly assumed something about
  how color should be stored — multiplied by its alpha in advance." → drop "quietly". The
  storage cascade and the Ep25 handoff that follows it are otherwise verbatim. **−1**

**Survives untouched:** the 1984 paper opening and title; "Take two pixels…" and "Lay them on
top of each other"; "Their approach was geometric"; "The color follows the same shape"; the
cookie-cutter image and "Recoloring a shape without touching its edges is atop"; the Plus
contrast ("Where over asks who is in front, plus asks what happens when two lights occupy the
same pixel"); and, word for word, the successor sentence: "It is the family's odd one out —
and it comes back two episodes from now as a whole episode of its own, where adding light is
the whole subject." Plus is treated exactly once, as the family's odd one out — the dedupe is
preserved and nothing reintroduces it elsewhere. Beat 4 closes verbatim on the storage
assumption and "That assumption has a name, and it is the next episode: premultiplied alpha."

**Clips affected:** all four — `clips/beat1.mp4` through `clips/beat4.mp4` re-render against
the new timings. The Dec 23 beat-3 gear/amber demonstrations and beat-4 vignette sequences
re-render with unchanged visual content; only their timing shifts. The plate
(`plate-panes.mp4`) carries no narration timing and is unaffected.

**Neighbour-reference check:** beat 2's "the operator the last two episodes kept circling"
stays true (Ep23's own trim plan preserves its circling of over); beat 2's close ("a thread
the next episode picks up") and beat 4's close ("the next episode: premultiplied alpha") both
still land on Ep25, whose trim plan keeps its storage argument; the successor sentence's "two
episodes from now" still lands on Ep26, and Ep26's own position is unchanged by any of the
four plans. No cut in this plan falsifies a neighbour reference, and no line in Ep24 refers to
any episode's duration.
