# Episode 107 — What is Edge Detection? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Drafted Dec 20,
2026 on commission, as the fourth episode of the Convolution
section.

Placement: Episode 107, in the Convolution section (Episodes
104–108), between "What is Sharpening?" (Episode 106) and "What
is a Bilateral Filter?" (Episode 108). This is the episode the
whole section grew from: the owner's founding question was
"Is sobel a filter?" Beat 1 answers it head-on — yes, in the
convolution sense, and the answer restates Episode 104's
founding distinction one last time: the sampling filters of
the filtering episodes (Episodes 94–98) reconstruct a signal
from its samples; a convolution kernel combines a neighborhood
that is already there, and Sobel's kernels combine it into a
measurement. The headline operator is Sobel, per the section
plan, with Prewitt and central differences in support and
Canny and Marr–Hildreth as the assembled and rival pipelines.

Continuity: the episode spends Episode 104's machine (the
weighted sum, negative weights summing to zero on flat ground)
and Episode 105's Gaussian (the standard pre-smoothing, and the
1-2-1 smoothing inside Sobel itself). It picks up Episode 106's
parting thread — the edge-detection mask behind smart
sharpening — in beat 4's account of what edge maps are for.
It does not explain the bilateral filter; its last line sets
up Episode 108's contrast (fixed weights vs. computed weights)
without naming the filter.

Spoken-text rules applied: plain speakable narration, series
tone. Numbers are written the way the narrator says them
("three by three", "one, two, one", "nineteen eighty-six").
The operators are spoken as "G x" and "G y"; the magnitude
formula is spoken as a sentence ("the square root of G x
squared plus G y squared"). "Sobel" is pronounced SOH-bel, the
standard English pronunciation of the name. Narration as
drafted: 795 words, ≈5:21 at the series' measured
pace. Beat headers below are planning aids for this draft only —
they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Edge detection" (fetched Dec 20, 2026) as
the base — it carries the first-order operator family, the
Sobel masks, the gradient magnitude and orientation formulas,
thresholding, and the Canny and Marr–Hildreth context. The
"Sobel operator" article itself could not be opened in this
session (the fetch failed); every Sobel-specific claim was
therefore cross-checked against the masks and formulas printed
in "Edge detection" and against secondary course and reference
material, and that gap is flagged first in the Draft facts.

## Beat 1 — Is Sobel a Filter? (clip: beat1.mp4)
"This section exists because of a fair question: is Sobel a filter? Yes — and the answer is the section in miniature. Sobel is a filter in the convolution sense: two small grids of weights, slid across the image, every output a weighted sum of a neighborhood — the machine from the kernel episode. It is not a filter in the sampling sense of the filtering episodes: those rebuild a signal that exists between its samples, reconstructing what a stretched or shrunken texture should show. Sobel rebuilds nothing. It measures. Its output at each pixel is not a better picture but a report: how fast is brightness changing here, and in which direction? That report is what edge detection is made of. An edge, for these purposes, is a place where brightness changes sharply — and sharp brightness changes are rarely accidents. They tend to mark the real structure of a scene: where one object ends and another begins, a fold in a surface, a change of material, the border of a shadow. Find the changes, and you have the skeleton of the picture."

## Beat 2 — Measuring Change (clip: beat2.mp4)
"Measuring change means taking a derivative, and the simplest derivative kernel is three cells long: minus one, zero, one — subtract the left neighbor from the right one. Flat ground gives zero; a ramp gives its slope. But a bare difference is a noise amplifier: one hot pixel, and the derivative shouts. So practical operators smooth while they differentiate — averaging across the direction of measurement, differencing along it. The family is a row of small variations on that idea. Central differences use the bare three cells. The Prewitt operator widens the smoothing to three equal votes. The Sobel operator weights the middle vote double — one, two, one — the same little bell shape the Gaussian episode built its smallest grid from. That weighting makes Sobel's answer steadier, and its sense of direction more even-handed, than its plainer cousins. Each operator runs as two convolutions, one per axis: how fast does brightness change left-to-right, and how fast top-to-bottom. Two numbers per pixel — and two numbers are enough to describe change completely, as the next beat shows."

## Beat 3 — Sobel's Two Grids (clip: beat3.mp4)
"The Sobel operator comes from a nineteen sixty-eight talk by Irwin Sobel and Gary Feldman, at Stanford's artificial intelligence laboratory — an operator that ended up everywhere, from a paper that was never formally published. It is two three-by-three grids. The first, call it G x, subtracts the left column of the neighborhood from the right column, with the middle row counted twice and the center column zeroed out: it answers how fast brightness changes horizontally, so it lights up on vertical edges. The second, G y, is the same grid turned on its side, answering for vertical change and lighting up on horizontal edges. Each grid factors in two — a one-two-one smoothing in one direction, times a minus-one-zero-one difference in the other — which makes the pair separable, and cheap: the kernel episode's two-pass trick, built into the operator from birth. Purists divide the answers by eight to restore true derivative units; most software skips the division, since a uniform scale changes no conclusion. From the two answers, two more numbers follow. The gradient magnitude — the square root of G x squared plus G y squared — is the strength of the change, blind to direction. The gradient direction says which way brightness climbs fastest — always square across the edge itself."

## Beat 4 — From Numbers to Edges (clip: beat4.mp4)
"A magnitude at every pixel is not yet an edge map; two decisions remain. The first is a threshold: how strong must a change be to count as an edge? Set it low, and noise and texture flood in as false edges. Set it high, and real edges break into fragments. The second is thinning: a strong change usually spans several pixels, so detectors keep only the local peak along the gradient's direction and suppress the rest, cutting edges down to single-pixel curves. Assemble the whole pipeline — Gaussian smoothing first, gradient measurement, thinning, and a two-level threshold that lets strong edges vouch for their faint continuations — and you have the Canny detector, published in nineteen eighty-six, and still the reference implementation of the idea. A rival family works from the second derivative instead: the zero crossings of the Laplacian, wrapped around a Gaussian in the Marr–Hildreth operator — elegant, and today mostly of historical interest. What the finished map feeds is everything downstream that needs structure more than surface: finding shapes, cutting objects out of backgrounds, reading scenes. One thread is left loose. Every kernel so far has been fixed — the same weights at every pixel. The last filter of this section computes its weights fresh, at every pixel it touches."

---

Draft facts, for the record: Wikipedia base — "Edge
detection": edges are "curves in a digital image at which the
image brightness changes sharply or, more formally, has
discontinuities," and under general assumptions such
discontinuities "are likely to correspond to discontinuities
in depth, discontinuities in surface orientation, changes in
material properties, and variations in scene illumination" —
beat 1's list, in the same order. The two families of methods
are the article's: search-based (first-order, gradient
magnitude) and zero-crossing based (second-order), with "a
smoothing stage, typically Gaussian smoothing… almost always
applied" as pre-processing. The first-order operators are the
article's Other first-order methods section: central
differences (Lx = −½L(x−1) + ½L(x+1)), the Sobel masks
(printed in the article as Ly = [+1 0 −1 / +2 0 −2 / +1 0 −1]
and Lx = [+1 +2 +1 / 0 0 0 / −1 −2 −1] under the article's
axis convention), and Prewitt, Roberts cross, Kayyali and
Frei–Chen named as fellow operators. Gradient magnitude
|∇L| = √(Lx² + Ly²) and orientation θ = atan2(Ly, Lx) are the
article's formulas — beat 3's close, with the orientation
spoken as "which way brightness climbs fastest," which is the
gradient's definition, and the perpendicularity to the edge
is the standard consequence. Thresholding's failure modes are
the article's ("the lower the threshold… increasingly
susceptible to noise… a high threshold may miss subtle edges,
or result in fragmented edges"); thinning by non-maximum
suppression and hysteresis thresholding (the two-level scheme
of beat 4) are the article's Thresholding and linking
section, with non-maximum suppression credited there to
Canny's formulation. Canny is the article's: John Canny's
1986 paper, the detector "still a state-of-the-art edge
detector" despite its age — the narration's "reference
implementation" is a softening of that claim, flagged below.
Marr–Hildreth is the article's Second-order section: zero
crossings of the Laplacian of a Gaussian-smoothed image
(Marr & Hildreth, 1980), "today mainly of historical
interest," with the false-edge and curved-edge localization
caveats recorded in the article and withheld from the
narration. Sobel-specific facts — the kernels as a [1 2 1]
smoothing times a [−1 0 1] central difference (hence
separable), the factor of 8 (the operator estimates 8·∂I/∂x;
libraries usually omit the 1/8), the middle-row-doubled
reading of Gx, and the 1968 Sobel & Feldman attribution
(a talk at the Stanford Artificial Intelligence Project,
never a formally published paper) — are as printed in
"Edge detection" where applicable and otherwise from
secondary sources (university course notes and reference
implementations) consulted for this draft, per the flag
below.

Disagreements and loose ends, flagged rather than resolved:
(1) **The "Sobel operator" article could not be fetched in
this session.** The mapping designates it a verified source,
and its content is well attested elsewhere, but this draft
was written against "Edge detection" plus secondaries, not
against the article itself. Production should re-verify the
Sobel-specific claims (kernels, the 1/8 factor, the 1968
attribution) against "Sobel operator" before recording.
(2) **Sign and axis conventions differ across sources.** "Edge
detection" prints the masks with +1 on the left under its
convention; most textbooks print Gx with +1 on the right.
This is the convolution flip of Episode 104 surfacing in print:
the magnitude is identical, the sign of each component
flips, and the narration — which describes the grids as
"subtracts the left column from the right column" — follows
the common textbook form. Flagged so production's on-screen
grids match the narration's description, whichever sign the
diagram adopts. (3) **The |Gx| + |Gy| magnitude shortcut**
(cheaper than the square root; overstates diagonal edges by
up to √2) is standard practice and deliberately withheld from
the narration — four beats were already full; it is recorded
here for the book. (4) **Prewitt's date and Roberts cross**
(the 1963 2×2 operator) are named in the article's family
list; the narration keeps Prewitt undated and drops Roberts
entirely, since the episode's spine is Sobel. (5) The
article's "still state-of-the-art" verdict on Canny is a
survey judgment, not a measurement; the narration's softer
"reference implementation" is the draft's choice, and
production may restore the stronger claim with attribution
if the owner prefers. (6) Beat 2's "more even-handed" for
Sobel's direction sense renders the standard isotropy
comparison (Sobel's weighting gives a more rotationally
uniform magnitude than Prewitt's) in plain words; the Scharr
operator, which improves on Sobel by the same criterion, is
withheld from the narration and recorded here.

Positional correction (Dec 20, 2026, applying the cross-section
consistency pass): beat 4's narration called the bilateral
filter "The last filter of this section, and of this series" —
it is the last of Convolution only; the Light section follows.
The line now reads "The last filter of this section". Nothing
else was changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 83 to Episode 96; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 96 to Episode 98; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 98 to Episode 107; in-text references updated by topic. No teaching content, facts or hedges changed.
