# Episode 104 — What is a Convolution Kernel? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Drafted Dec 20,
2026 on commission, as the opener of the Convolution section.

Placement: Episode 104, opening the Convolution section
(Episodes 104–108), the last of the image-processing sections
and the last section of the series; the section closes the
series at Episode 108. It follows the Anti-Aliasing section and precedes
"What is Gaussian Blur?" (Episode 105). The section exists because of the owner's questions
— "Is sobel a filter? We should also talk about sharpening?" —
and this episode's first job is the distinction those questions
exposed: a convolution kernel is not the sampling filter of the
filtering episodes (Episodes 94–98). Those filters reconstruct a
signal that exists between samples. A kernel combines a
neighborhood that is already fully there. The distinction is
drawn in beat 1, in plain terms, before any mechanics, so the
two machines never share a meaning again.

Continuity: this episode teaches the machine only — weighted
neighborhood sum, sliding, normalization, border handling, cost.
It previews the section's later kernels (Gaussian blur,
sharpening, edge detection) as entries in one table, without
teaching any of them; each gets its own episode. It does not
mention the bilateral filter, whose whole point is that it
breaks this episode's rules; that contrast is saved for
Episode 108. Backward references to the filtering episodes are
generic ("the filtering episodes"), since that section is being
drafted in parallel and its exact text is not assumed.

Spoken-text rules applied: plain speakable narration, series
tone. Numbers are written the way the narrator says them
("three by three", "minus one", "five in the center"). Kernel
grids are described as patterns, never recited cell by cell,
except where a row pattern is itself the point. Narration as
drafted: 794 words, ≈5:21 at the series' measured
pace. Beat headers below are planning aids for this draft only —
they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Kernel (image processing)" (fetched Dec 20,
2026) — the section's hub article per the Dec 20, 2026
Wikipedia mapping. Its worked kernel table (identity, ridge/edge
detection, sharpen, box blur, Gaussian blur 3×3 and 5×5, unsharp
masking 5×5) supplies beat 3's examples; its Convolution, Edge
handling, Normalization and Optimization (separable convolution)
sections supply beats 2 and 4. No primary source beyond the hub
article was needed; the claims are definitional.

## Beat 1 — Two Machines Called Filter (clip: beat1.mp4)
"This series has used the word filter before, for a different machine, so the difference goes on the table first. The filtering episodes were about sampling: a signal exists between its samples, and a filter rebuilds it — working out the in-between values when a texture is stretched, shrunk, or turned. A convolution kernel does no rebuilding. The picture is already all there. A kernel is a small grid of numbers — three by three is the common size — and it answers a narrower question: what should this pixel become, given the pixels around it? Park the grid over a pixel, multiply each neighbor by the weight sitting on top of it, and add everything up. That single sum is the new pixel. Then the grid slides one pixel over and does it again — millions of times, once for every pixel in the image. Same grid, same weights, everywhere. That is the whole machine: a weighted sum of a neighborhood, repeated across the picture. The grid is also called a convolution matrix, or a mask. And by choosing the weights, you choose what the machine does — which is where the rest of this section lives."

## Beat 2 — The Slide, Step by Step (clip: beat2.mp4)
"Look closer at one stop of the slide. The kernel has a center, called its origin, and the origin parks on the pixel being replaced. Every weight in the grid now sits on top of one input pixel: the center weight on the pixel itself, the corner weights on the diagonal neighbors. Multiply each pair, add the nine products, and the sum — which can be any number, including a negative one — becomes the output. Then everything repeats at the next pixel. One honesty note, because the name promises more than the tools deliver: in strict mathematics, convolution flips the grid — left for right, top for bottom — before the multiply-and-add. Most image software quietly skips the flip, and computes what mathematicians call a correlation instead. For the symmetric grids in this section the two agree exactly; where they do not — the edge detectors, three episodes from now — the difference is a sign, not a substance. The arithmetic also runs once per color channel: red, green, and blue each take their own pass through the same grid, and the three sums recombine into the output pixel."

## Beat 3 — A Table of Small Grids (clip: beat3.mp4)
"The fastest way to feel the machine is to watch four grids work. First, the identity: a single one in the center, zeros everywhere else. Every neighbor is multiplied by nothing, the pixel itself by one — the output is the input, unchanged. It sounds useless; it is actually the reference point every other kernel is measured against. Second, the box blur: ones in all nine cells — the plain average of the neighborhood, and the crudest blur there is. Third, sharpen: a five in the center, minus ones on the four direct neighbors, zeros in the corners. The center is amplified, the neighbors subtracted — so edges, where a pixel disagrees with its neighbors, get exaggerated. Fourth, an edge kernel: a four in the center, minus ones on the neighbors around it. On flat ground the sum cancels to zero and the output is black; where brightness changes, the cancellation fails and the pixel lights up. Four grids, four behaviors — and the same table they come from also holds the Gaussian blur and the unsharp mask, which are important enough to get episodes of their own."

## Beat 4 — Keeping the Brightness, Minding the Border (clip: beat4.mp4)
"Two housekeeping rules decide whether a kernel behaves. The first is the sum of the weights. Divide every weight by that sum — a step called normalization — and the kernel preserves the image's average brightness: the box blur's nine ones become ninths, and flat areas come out exactly as bright as they went in. Kernels whose weights sum to zero play the opposite game: flat areas cancel to black, and only change survives. Neither is a defect; they are different instruments. The second rule is the border. When the grid parks on an edge pixel, some of its cells hang off the image, over pixels that do not exist. Software answers in a handful of ways: stretch the border pixels outward, wrap around to the opposite side, mirror the image at its edge, or refuse — and crop the output to the region the grid can fully cover. The last housekeeping fact is cost. A grid of width M and height N costs M times N multiplications per pixel, and big grids get expensive fast — unless the grid splits into two one-dimensional passes, one horizontal and one vertical, which costs M plus N instead. A kernel that splits that way is called separable. The most useful kernel of all is separable — and it is next."

---

Draft facts, for the record: Wikipedia base — "Kernel (image
processing)": a kernel (convolution matrix, mask) is "a small
matrix used for blurring, sharpening, embossing, edge detection,
and more," applied by convolution; "when each pixel in the
output image is a function of the nearby pixels (including
itself) in the input image, the kernel is that function." The
general convolution expression, the origin ("the position of
the kernel which is above (conceptually) the current output
pixel… for a symmetric kernel, the origin is usually the center
element"), and the multiply-and-sum algorithm are the article's
Convolution section — beat 2 in plain words. The worked table is
beat 3's source, verbatim: Identity [0 0 0 / 0 1 0 / 0 0 0];
Box blur (normalized) (1/9)·[1 1 1 / 1 1 1 / 1 1 1]; Sharpen
[0 −1 0 / −1 5 −1 / 0 −1 0]; Ridge or edge detection
[0 −1 0 / −1 4 −1 / 0 −1 0] (the table's first edge kernel; a
second, [−1 −1 −1 / −1 8 −1 / −1 −1 −1], is not used in the
narration); Gaussian blur 3×3 (1/16)·[1 2 1 / 2 4 2 / 1 2 1] and
the 5×5 unsharp masking kernel are in the same table and are
named in beat 3 only as table-mates, per the continuity note.
Normalization is the article's definition: "the division of
each element in the kernel by the sum of all kernel elements,
so that the sum of the elements of a normalized kernel is
unity… the average pixel in the modified image is as bright as
the average pixel in the original image" — beat 4's first rule.
Edge handling is the article's list — Extend, Wrap, Mirror,
Crop/Avoid overlap, Kernel Crop, Constant — of which the
narration names the first four; Kernel Crop (drop out-of-image
kernel cells, renormalize) and Constant (pad with a fixed value,
usually black) are recorded here and withheld from the
narration to keep the list speakable. Separable convolution is
the article's Optimization section: an M×N kernel costs M×N
multiplications per sample; separable, M+N — beat 4's close,
and the bridge to Episode 105.

Disagreements and loose ends, flagged rather than resolved:
(1) **Flip vs. no flip.** The hub article presents true
mathematical convolution (kernel flipped on both axes) and
notes that a non-symmetric kernel "has to be flipped" before
the computation; most image-processing practice, and most
libraries, compute the un-flipped correlation and call it
convolution anyway. The narration does not hide this — beat 2
states it outright, scoped correctly: identical for symmetric
kernels, a sign difference for the antisymmetric derivative
kernels of Episode 107. Production should keep the beat-2
wording intact; it is the section's one precision promise.
(2) **"M and N" in the narration** are spoken as letters ("M
times N", "M plus N") — the draft keeps the letters because the
alternative (inventing example sizes) would falsify the general
claim; if the owner's ear prefers, beat 4 can be re-cut around a
concrete 5×5 example (25 vs. 10) at production. (3) The
article's own GLSL appendix lists an **emboss** kernel not
present in its worked table; emboss is not mentioned anywhere
in this section's drafts — a possible future episode, not a
gap. (4) Per-channel application (beat 2's close) is standard
practice and implied by the article's GLSL implementation
(region extracted per color channel), not a stated claim of the
article's prose; it is stated here so production knows the
narration's one un-cited sentence is deliberate and correct.

Positional corrections (Dec 20, 2026, applying the cross-section
consistency pass): the placement note no longer calls
Convolution "the final section of the series" — the Light
section (Episodes 100–108) follows it and closes the series.
Beat 2's narration said the edge detectors come "two episodes
from now"; Edge Detection is Episode 98, three episodes later,
and the line now reads "three episodes from now". No teaching
content, facts or hedges were changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 80 to Episode 93; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 93 to Episode 95; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 95 to Episode 104; Convolution is the last section of the series again (the Light section moved up beside Displays and Projectors), and the Placement note is corrected to say so — the Dec 20, 2026 positional-corrections note above, which recorded the opposite arrangement, is historical. In-text references updated by topic. No teaching content, facts or hedges changed.
