# Episode 60 — What is Porter-Duff? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as the third episode of the Alpha Compositing section
(Episodes 58–63), commissioned the same day.

Placement: Episode 60, third in the Alpha Compositing
section. It formalises Episode 59's drawing order into the
operator algebra, and it sets up both specialisations that
follow: Episode 61 (the algebra's simple form needs
premultiplied storage) and Episode 62 (its plus operator,
generalised into blend modes).

Continuity: builds on Episode 58 (coverage) and Episode 59
(painter's order) only. Per the Dec 20, 2026 mapping, the
OpenEXR episode's layers and mattes are the substrate these
operators run on in production — but in the final order
that episode sits after this section, so no narration here
cites it; the algebra is taught on two pixels alone. The
float buffers the operators run in are Episode 21's
(R G B A sixteen F, "sampled, filtered and blended natively
by the hardware"), a legitimate backward reference, made
once in the Draft facts rather than the narration — the
narration keeps its eyes on the two pixels. No operator
beyond the paper's family is introduced.

Spoken-text rules applied: plain speakable narration, series
tone; formulas are carried in words, never in symbols, per
the series' spoken-text practice. Letter acronyms are
spaced for the TTS voice ("G P U"). Numbers are written the
way the narrator says them ("nineteen eighty-four").
Narration as drafted: 792 words, ≈5:20 at the series'
measured pace. Beat headers below are planning aids for
this draft only — they never reach the screen.

Factual base (per the owner's standing direction): there is
no standalone Wikipedia article for this episode — the
operators live in "Alpha compositing", § Description
(fetched Dec 20, 2026) — and the governing primary is
Porter & Duff 1984, "Compositing Digital Images", SIGGRAPH
'84, doi:10.1145/800031.808606, exactly as the Dec 20, 2026
Wikipedia mapping prescribes.

## Beat 1 — Two Pixels, Laid on Top of Each Other (clip: beat1.mp4)
"In nineteen eighty-four, Thomas Porter and Tom Duff published a short paper with a long shadow: Compositing Digital Images. It asked a deceptively simple question. Take two pixels, each with a color and an alpha — each covering part of its square. Lay them on top of each other. What are all the sensible ways to combine them? Their approach was geometric. Where the two pixels overlap on the page, there are only four regions to think about: the part covered only by the front pixel, the part covered only by the back pixel, the part covered by both, and the part covered by neither. Every compositing operation is a decision about those regions — which ones survive into the result, and whose color fills the ones that do. Answer for all four regions and you have an operator. Answer differently and you have another. Porter and Duff worked through the family, and their names for its members — over, in, out, atop, xor, plus — are still the vocabulary of every compositor, graphics library and G P U blend unit that followed."

## Beat 2 — Over: The Painter, as Algebra (clip: beat2.mp4)
"The family's head is over, the operator the last two episodes kept circling. Front over back. Its coverage arithmetic can be said in one breath: the result's alpha is the front pixel's coverage, plus the back pixel's coverage scaled by the fraction the front leaves uncovered — everything the front does not hide, the back still shows through. The color follows the same shape. The front contributes its color weighted by its coverage; the back contributes its color weighted by its coverage and by that same uncovered fraction; and the total is divided by the result's alpha to turn the accumulated light back into a color. The shortest summary on record is that over is, in effect, the normal painting operation. The painter's algorithm was a drawing order; Porter and Duff turned it into arithmetic that works per pixel, for partial coverage, in whatever order the layers are given. And over chains. Stack three layers and the top pair combine into a single result, which then goes over the third. That chaining is what a compositor does all day — and the arithmetic only stays this simple because of how the color is stored, a thread the next episode picks up."

## Beat 3 — In, Out, Atop, Xor: The Cookie Cutters (clip: beat3.mp4)
"The other operators treat one pixel's coverage as a stencil for the other. In keeps the front pixel only where the back pixel covers: front in back shows the foreground clipped to the background's shape — the alpha equivalent of a cookie cutter — and the back pixel's own color never appears at all. Out is the stencil inverted: front out back keeps the front only where the back is absent. The background punches a hole in the foreground, which is why its full name is held out by, a phrase borrowed from holdout mattes in film work. Atop puts the front over the back, but only inside the back's coverage: the result has exactly the back pixel's alpha — its silhouette — with the front's appearance laid into it. Recoloring a shape without touching its edges is atop. Xor keeps each pixel only where the other is absent: where the two overlap, both are cancelled and the result is transparent — an exclusive-or, run on coverage. Each operator also has a reverse twin — rover, rin, rout, ratop — with the two pixels' roles exchanged. None of this is exotic. In and out are how mattes cut, atop is how a texture is fitted inside a shape, and every one of them is computed from the same four regions as over."

## Beat 4 — Plus, and the Shape of the Whole Family (clip: beat4.mp4)
"One member of the family breaks its pattern. Plus does not divide the pixel between front and back at all: it adds them — color to color, coverage to coverage. Where over asks who is in front, plus asks what happens when two lights occupy the same pixel, and it is the family's bridge to additive blending — the whole subject of the next episode. Step back, and the family's shape is the real point. Porter and Duff did not publish a list of effects. They published an algebra: a small set of operators, each defined for every pixel from the same coverage geometry, which can be chained and combined to build any stacking a compositor needs. When a photo editor stacks its layers, when an operating system draws one window over another, when a game engine blends a particle into the scene, the arithmetic underneath is this paper's. Nineteen eighty-four is also the year the algebra quietly assumed something about how color should be stored — multiplied by its alpha in advance. That assumption has a name, and it is the next episode: premultiplied alpha."

---

Draft facts, for the record: no standalone Wikipedia
article exists for this episode (Dec 20, 2026 Wikipedia
mapping, gap 3). The base text is "Alpha compositing",
§ Description: given two images A and B, the most common
compositing operation is A over B; "in addition to over,
Porter and Duff defined the compositing operators in, held
out by (the phrase refers to holdout matting and is usually
abbreviated out), atop, and xor (and the reverse operators
rover, rin, rout, and ratop) from a consideration of choices
in blending the colors of two pixels when their coverage
is, conceptually, overlaid"; "The over operator is, in
effect, the normal painting operation (see Painter's
algorithm). The in and out operators are the alpha
compositing equivalent of clipping. The two use only the
alpha channel of the second image and ignore the color
components. In addition, plus defines additive blending."
Governing primary:

- Porter, Thomas; Duff, Tom (July 1984). "Compositing
  digital images", SIGGRAPH '84, pp. 253–259,
  doi:10.1145/800031.808606 — the four-region geometric
  construction of beat 1 (two pixels' coverages overlaid
  orthogonally, in the article's paraphrase), the operator
  definitions of beats 2 and 3, and plus in beat 4. Beat
  2's spoken formula is the article's over formula in
  words: αo = αa + αb(1−αa), with the color accumulated as
  Ca·αa + Cb·αb(1−αa) and divided by αo — the division
  step is stated in the narration ("divided by the
  result's alpha to turn the accumulated light back into
  a color") because it is what makes the straight-alpha
  form of over work, and it is the step Episode 61 shows
  disappearing under premultiplication.
- Wallace, Bruce A. (1981), doi:10.1145/800224.806813 —
  the same over operator from a physical
  reflectance/transmittance model; recorded in Episode
  58's facts and not re-argued here.

Disagreements and loose ends, flagged rather than resolved:
(1) **The operator count is withheld.** The fetched article
names ten operators (over, in, out, atop, xor, plus, and
the four reverses rover, rin, rout, ratop); the often-quoted
total of twelve for the 1984 paper counts trivial members
(the source, destination and clear operations of the
paper's full table). The narration says "a small set of
operators" and names only the substantive ones, so the
discrepancy never reaches the spoken text. (2) **"Xor"
spoken form.** The operator's name is written "xor" in the
sources; the draft spells it as the word in beat headers
and speaks it as "exclusive-or" expanded in the narration
("an exclusive-or, run on coverage") on first use, since
the TTS voice's reading of the bare coinage is untested —
production should confirm against the owner's ear, as with
SMPTE's deliberate spelling elsewhere in the series.
(3) **Plus and coverage.** Beat 4 says plus adds "coverage
to coverage" — the operator's alpha is αa + αb (clamped in
eight-bit practice, unclamped in float), per the paper's
definition as carried by the article's "plus defines
additive blending"; the clamping behaviour is production
bookkeeping and stays out of the narration. (4) No other
claim was withheld; the four-region construction, the
holdout-matte etymology of "out", and the
clipping-equivalence of in and out are all in the fetched
text.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 36 to Episode 49; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 49 to Episode 51; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 51 to Episode 60; in-text references updated by topic. No teaching content, facts or hedges changed.
