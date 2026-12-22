# Episode 108 — What is a Bilateral Filter? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Drafted Dec 20,
2026 on commission, as the closing episode of the Convolution
section.

Placement: Episode 108, closing the Convolution section
(Episodes 104–108). It follows "What
is Edge Detection?" (Episode 107), whose last line left the
thread this episode picks up: every kernel so far has been
fixed. The bilateral filter is the section's closing contrast,
per the section plan and the Dec 20, 2026 Wikipedia mapping:
it is NOT a fixed convolution kernel — it computes its weights
per pixel, from the image itself. Nothing follows it: this
episode is the last of the series, and its close is a series
close. (Revised twice: as drafted, this episode closed the
series; the Dec 20, 2026 consistency pass rewrote the close
as a plain section close with a generic handoff when the
Light section was placed after Convolution; the Dec 21, 2026
final pass moved the whole Light section up beside Displays
and Projectors, restoring the finale — beat 4's close carries
the series close again, recorded in Draft facts item 5.)

Continuity: the episode spends Episode 105's Gaussian twice
over (the spatial weight is that episode's bell; the
range-sigma limit in beat 3 collapses the filter back into
that episode's blur) and Episode 104's founding definition
(the weighted neighborhood sum — kept — and the fixed weights
— broken). It also cashes the series' own history: the fast
bilateral's famous use is splitting an HDR photograph for
tone mapping, which ties the section's close back to the
series' HDR core without re-teaching any of it.

Spoken-text rules applied: plain speakable narration, series
tone. Numbers are written the way the narrator says them
("nineteen ninety-eight", "two thousand and two"). The two
sigmas are spoken as "the spatial sigma" and "the range
sigma," never as symbols. The authors are named in full at
first mention: Carlo Tomasi and Roberto Manduchi.
Narration as drafted: 783 words, ≈5:16 at the
series' measured pace. Beat headers below are planning aids
for this draft only — they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Bilateral filter" (fetched Dec 20, 2026)
as the base, governed by the primary it cites: Tomasi &
Manduchi, "Bilateral Filtering for Gray and Color Images,"
ICCV 1998, pp. 839–846, doi:10.1109/ICCV.1998.710815. The
article's definition, parameter behavior, limitations and
implementations sections anchor beats 2–4; Durand & Dorsey
2002 (in the article's references) anchors the HDR use.

## Beat 1 — The Blur That Stops at Edges (clip: beat1.mp4)
"Every blur in this section has the same flaw, and it is built into the machine: a fixed kernel cannot tell a noisy flat wall from the edge of a door. It averages whatever sits under the grid — so cleaning noise out of a flat region means smearing every edge the grid crosses, and keeping the edges sharp means keeping the noise. The bilateral filter, published by Carlo Tomasi and Roberto Manduchi in nineteen ninety-eight, breaks the trade by breaking the section's founding rule. The grid is still there, and so is the weighted average. But the weights are no longer fixed numbers printed in a table. They are computed, at every pixel, from the image itself — from two questions asked about each neighbor. How far away is it? And how different is it? A neighbor earns its say by being close, and by being similar. At the edge of the door, the pixels across the boundary are close but very different — so their votes are discounted to nearly nothing, the average is taken from the near side only, and the edge comes through the blur untouched."

## Beat 2 — Two Gaussians, One Weight (clip: beat2.mp4)
"The machinery is two Gaussians multiplied. The first is an old friend: the spatial Gaussian from the blur episode, falling off with distance. The second is new: a Gaussian over difference itself. It compares the neighbor's brightness — or its color — with the center pixel's, and its weight falls as the difference grows, on its own scale, with its own sigma. A neighbor's final weight is the product of the two. Near and similar: full weight. Near but different: strangled by the difference term. Far but identical: faded by the distance term. On a color picture the difference is measured across all three channels together, so a neighbor that matches in brightness but clashes in hue is discounted too. Then the average is taken — and here the per-pixel bookkeeping shows. A fixed kernel's weights are normalized in advance, arranged to sum to one by construction. The bilateral filter's weights are different at every pixel, so they are re-normalized at every pixel: each output is the weighted sum, divided by the sum of that pixel's own weights. That is also why this is not, strictly, a convolution at all. There is no single kernel to slide. The filter carries a recipe for inventing a kernel — and invents a new one millions of times per picture."

## Beat 3 — Two Sigmas, and the Price (clip: beat3.mp4)
"Two dials steer it, one for each Gaussian. The spatial sigma sets the size of the neighborhood that gets smoothed; turn it up, and larger features flatten. The range sigma sets what counts as an edge: differences smaller than it are treated as noise and averaged away, differences larger are treated as structure and preserved. Slide the range sigma toward the infinite and the difference term stops discriminating — every neighbor counts by distance alone, and the bilateral filter quietly becomes the plain Gaussian blur from three episodes ago. The special case was inside it all along. The costs are real. In its direct form the filter is slow: no fixed kernel means no separability shortcut, so fast approximations became a research industry of their own. One famous product of that work, from two thousand and two, splits a high-dynamic-range photograph into a smooth base layer and a detail layer, so the base can be compressed for tone mapping while the detail rides along untouched. And pushed hard, the filter leaves artifacts of its own: flat, cartoon-like plateaus — the staircase effect — and, occasionally, false edges where gradients reverse. Restraint, as with sharpening, is the operating instruction."

## Beat 4 — The End of the Kernel (clip: beat4.mp4)
"The family did not stop there: guided filters, domain transforms, and other edge-aware smoothers followed, and the same idea now sits inside phone cameras and renderers, wherever noise must die and edges must live. But the bilateral filter is where this section's story turns. The convolution section began with the humblest machine in image processing: a small grid of fixed numbers, slid across a picture, asking each neighborhood to vote. It blurred; it sharpened; it learned to report the edges it used to smear. And it ends with a filter that looks at the picture before deciding what its weights should be — the kernel that writes itself, one pixel at a time. That closes the convolution section: five episodes of small grids moving over pixels, each one somebody's answer to a picture that did not look right. And that is where the series ends. It began with the admission that colors are complicated; it ends with a filter that looks at the picture before it decides — which is what every episode along the way has really been about. That is the end of Color, Hues, And Other Sorcery. Thank you for watching."

---

Draft facts, for the record: Wikipedia base — "Bilateral
filter": "a non-linear, edge-preserving, and noise-reducing
smoothing filter for images. It replaces the intensity of
each pixel with a weighted average of intensity values from
nearby pixels… the weights depend not only on Euclidean
distance of pixels, but also on the radiometric differences
(e.g., variations in color intensity or depth). This dual
dependency preserves sharp edges while suppressing noise" —
beat 1, in plain words. The definition is the article's: the
filtered value is (1/Wp)·Σ I(xi)·fr(‖I(xi) − I(x)‖)·gs(‖xi − x‖),
with Wp the sum of the same products — beat 2's product of a
spatial (domain) kernel gs and a range kernel fr, each
"can be a Gaussian function," and beat 2's per-pixel
re-normalization (the article's worked form: w(i,j,k,l) =
exp(−(distance²)/(2σd²) − (intensity difference²)/(2σr²)),
then ID = Σ I·w / Σ w). The governing primary is the
article's reference 2: Tomasi, C.; Manduchi, R. (1998),
"Bilateral Filtering for Gray and Color Images," Sixth
International Conference on Computer Vision, Bombay,
pp. 839–846, doi:10.1109/ICCV.1998.710815 — beat 1's
attribution and date. Parameters are the article's: "As the
range parameter σr increases, the bilateral filter becomes
gradually equivalent to Gaussian blur" and "As the spatial
parameter σd increases, the larger features get smoothened" —
beat 3's two dials and its limit argument (the narration's
"toward the infinite" is the article's "gradually equivalent"
taken to its endpoint; flagged below). Limitations are the
article's: "Staircase effect — intensity plateaus that lead
to images appearing like cartoons" and "Gradient reversal —
introduction of false edges in the image" — beat 3's close,
with the article's remedies (scaled bilateral filter; the
guided filter as an alternative "without these limitations")
recorded here and in beat 4's family list. The HDR use is
the article's reference: Durand & Dorsey, "Fast Bilateral
Filtering for the Display of High-Dynamic-Range Images,"
ACM Transactions on Graphics 21(3), 2002, pp. 257–266 — the
base/detail decomposition for tone mapping that the paper
introduces; the narration dates it (2002) without naming the
authors, who are recorded here. Implementations in the
article (Photoshop's Surface Blur; GIMP's Selective Gaussian
Blur; OpenCV's bilateralFilter) are withheld from the
narration — the episode is about the idea, not the shelf —
and recorded here for production's possible use. Guided
filter and domain transform, named in beat 4's family
sentence, are the article's Related models list (He, Sun &
Tang 2010; Gastal & Oliveira 2011).

Disagreements and loose ends, flagged rather than resolved:
(1) **"Not a convolution" is a position, not a consensus.**
The mapping and the section plan frame the bilateral filter
as the closing contrast — not a fixed kernel — and the
narration takes that line ("not, strictly, a convolution at
all"). Some literature describes it as a data-dependent or
adaptive convolution, since the computation at each pixel is
still a normalized weighted sum over a window. Both framings
are defensible; the episode's is the one the section was
built on, and this note records the other so the choice is
visible. (2) **Antecedents.** The article's Related models
section notes the bilateral filter "has been shown to be an
application of the short time kernel of the Beltrami flow,"
introduced as an edge-preserving smoothing mechanism before
1998, and lists anisotropic diffusion (Perona–Malik) among
the edge-preserving family. The narration credits Tomasi &
Manduchi with the bilateral filter as defined and named —
which is the standard attribution and the primary's own
claim — without asserting that edge-preserving smoothing
itself began in 1998. (3) **The σr limit:** the article says
"gradually equivalent" as σr grows; the narration's "slide
toward the infinite… quietly becomes the plain Gaussian blur"
is the limiting statement of the same fact, not a claim that
any finite setting is exactly Gaussian. (4) Withheld: the
Poisson-disk subsampling trick for fast implementation
(Banterle et al. 2011, the article's reference 1); the exact
weight formula in symbols; and the filter's extension to
meshes and volumes. (5) **The close** (beat 4's last
sentences) is deliberately plain — a section close with a
generic handoff, not a finale set-piece — per the owner's
direction for this episode. CONSISTENCY-PASS CHANGE
(Dec 20, 2026): as drafted, this episode closed the series
("That is the end of Color, Hues, And Other Sorcery. Thank
you for watching."); in the final 108-episode order the Light
section (Episodes 100–108) follows Convolution, so beat 4's
ending was rewritten as a section close with at most a
generic handoff — no Light content is promised — and the
header/placement notes above were adjusted to match. The
series itself now closes with Episode 108 (Rainbow). If the
owner wants a fuller section sign-off, beat 4's final
paragraph is the place to expand it, and nothing earlier in
the episode depends on its current length.

Positional correction (Dec 20, 2026, applying the cross-section
consistency pass; separate from the closing-line fix recorded
above): beat 3's narration called the plain Gaussian blur
"from two episodes ago" — Gaussian Blur is Episode 96, three
episodes before this one; the line now reads "from three
episodes ago". Nothing else was changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 84 to Episode 97; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 97 to Episode 99; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 99 to Episode 108, and the finale is RESTORED: the owner's fifth ruling moved the whole Light section up beside Displays and Projectors, so Convolution is again the last section and this episode closes the series. Beat 4's generic handoff ("One stretch of the series remains — the light itself... That is where we go next.") is replaced by a series close ending on the as-drafted line, verbatim: "That is the end of Color, Hues, And Other Sorcery. Thank you for watching." Draft facts item (5)'s closing statement ("The series itself now closes with Episode 108 (Rainbow)") is superseded by this note. The replacement wording is recorded in the pass report.
