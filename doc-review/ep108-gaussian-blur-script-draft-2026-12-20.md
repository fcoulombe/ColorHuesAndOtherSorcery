# Episode 105 — What is Gaussian Blur? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Drafted Dec 20,
2026 on commission, as the second episode of the Convolution
section.

Placement: Episode 105, in the Convolution section (Episodes
104–108), between "What is a Convolution Kernel?" (Episode 104)
and "What is Sharpening?" (Episode 106). Episode 104 ended on
separability and promised "the most useful kernel of all"; this
episode pays that off. It also sets up two later episodes: the
Gaussian is the blur inside unsharp masking (Episode 106) and
the standard pre-smoothing before edge detection (Episode 107).

Continuity: the mechanics of the slide itself are Episode 104's
and are not re-taught; this episode is about one kernel's
weights — where they come from (the bell curve), why they beat
the box blur's equal weights, and the separable two-pass
computation. The 3×3 integer grid spoken in beat 1 is the same
grid Episode 104's table listed. The bilateral filter is
glanced at once, in beat 2's last line, as "the filter that
refuses to mix" across edges — named only in the Draft facts,
not in the narration, since its episode (108) earns the reveal.

Spoken-text rules applied: plain speakable narration, series
tone. Numbers are written the way the narrator says them
("three sigma", "forty-nine", "twenty-four hundred"). The Greek
letter is spoken as the word "sigma". Kernel grids are
described as row patterns ("one-two-one, two-four-two,
one-two-one") where the pattern is the point. Narration as
drafted: 779 words, ≈5:15 at the series' measured
pace. Beat headers below are planning aids for this draft only —
they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Gaussian blur" (fetched Dec 20, 2026) as the
base, with the kernel grids traced to the worked table in
"Kernel (image processing)" (the section's hub article).
Shapiro & Stockman, Computer Vision (2001), cited by the
article for the two-dimensional Gaussian's product form, is the
textbook anchor for separability.

## Beat 1 — The Bell Over the Pixel (clip: beat1.mp4)
"Last episode's box blur gives every neighbor the same vote. The Gaussian blur weights the vote by distance, using the most famous curve in statistics: the bell curve — the Gaussian function, named for the mathematician Carl Friedrich Gauss. Picture a low hill parked over the pixel being replaced. The center of the hill, the pixel itself, gets the tallest weight. Neighbors one step away get less, two steps away less still, and the fall is smooth, with no cliff anywhere. One number sets the hill's width: sigma. Small sigma, a narrow hill and a gentle blur; large sigma, a wide hill and a heavy one. In practice the hill is cut off where it has faded to almost nothing — beyond about three sigma, a neighbor's pull is too small to matter — and the surviving weights are scaled so they sum to one, which keeps the image's brightness where it was. The smallest useful version fits the three-by-three grid from last episode's table: rows of one-two-one, two-four-two, one-two-one, the whole grid divided by sixteen. That little grid is the bell, sampled."

## Beat 2 — Why the Bell Beats the Box (clip: beat2.mp4)
"Why the trouble, when the box blur is simpler? Because equal weights leave fingerprints. A box gives a pixel two steps away exactly the say of the pixel itself, then cuts to zero at the grid's edge — and that hard cutoff shows up as blocky, directional artifacts in the blur. The bell has no cutoff inside its range: influence fades continuously, so the result looks like what it imitates — the image seen through a translucent screen, detail dissolved rather than diced. There is a deeper reason, and it is this episode's one piece of frequency language. A blur is a low-pass filter: it lets slow changes — broad shading, large shapes — through, and removes fast ones: fine detail, grain, noise. Every blur does this, but the Gaussian's frequency response is another Gaussian — the smoothest possible trade, with no ripples in it. Sharp-edged filters ring, overshooting beside strong edges; the Gaussian never rings, because there is no sharp edge anywhere in its mathematics, in either domain. It even preserves boundaries somewhat better than the uniform blurs do. Better — not perfectly: park the hill across an edge and it still mixes both sides. The filter that refuses to mix them closes this section."

## Beat 3 — Two Passes, Not One (clip: beat3.mp4)
"A wide Gaussian sounds expensive. A sigma of eight wants a grid some forty-nine cells across, and forty-nine squared is twenty-four hundred multiplications per pixel. The rescue is the bell's neatest trick. The two-dimensional Gaussian is exactly the product of two one-dimensional Gaussians, one per axis — so the big grid never has to exist. Blur every row with the one-dimensional bell, then blur every column of the result with the same bell, and the outcome is identical to the full two-dimensional convolution — at forty-nine plus forty-nine multiplications instead of twenty-four hundred. A kernel that splits this way is called separable, and the Gaussian is the showcase for it. Two bookkeeping gifts come with the bell. Blurs compose by a Pythagorean rule: a blur of six followed by a blur of eight equals a single blur of ten, the radii adding as squares — so chaining small blurs is never a shortcut, just the same cost paid in installments. And since the kernel is computed from a formula rather than stored, one dial — sigma — is the entire user interface. Every Gaussian blur control you have ever touched is that one number, wearing a slider."

## Beat 4 — Where the Blur Earns Its Keep (clip: beat4.mp4)
"The Gaussian is the default blur of image software, and its jobs are quiet ones. It is the standard noise reducer: grain is high-frequency, the bell removes high frequencies, and a noisy photograph comes out calmer — at the honest price of the fine detail that lives in the same band. It is the preparation step before measurement: edge detectors, later in this section, are derivative machines, and derivatives amplify noise, so the picture is blurred first and measured second — blur and Laplacian together even travel under one name, the Laplacian of Gaussian. It is also the polite way to shrink an image: blur before downsampling, and the detail the smaller grid cannot hold is removed cleanly, instead of folding back as the shimmering patterns this series met in its aliasing episodes. Phone cameras run it automatically on high-sensitivity shots, trading detail for calm. And it has one more job, the surprising one: it is half of the most used sharpening tool in existence. Sharpening, it turns out, is built out of a blur — out of the difference between a picture and its Gaussian-blurred twin. That difference is the next episode."

---

Draft facts, for the record: Wikipedia base — "Gaussian blur":
a Gaussian blur (Gaussian smoothing) "is the result of blurring
an image by a Gaussian function (named after mathematician and
scientist Carl Friedrich Gauss)"; convolving an image with a
Gaussian is "also known as a two-dimensional Weierstrass
transform"; "Since the Fourier transform of a Gaussian is
another Gaussian, applying a Gaussian blur has the effect of
reducing the image's high-frequency components; a Gaussian blur
is thus a low-pass filter" — beat 2's frequency passage. The
two-dimensional form is "the product of two such Gaussian
functions, one in each dimension" — beat 3's separability,
which the article states directly: the blur "can be applied to
a two-dimensional image as two independent one-dimensional
calculations, and so is termed a separable filter," reducing
the cost from O(w·h of kernel × image) to two 1D passes. The
3σ truncation is the article's: "pixels at a distance of more
than 3σ have a small enough influence to be considered
effectively zero," with a practical matrix of ⌈6σ⌉ × ⌈6σ⌉ —
beat 1's cutoff and beat 3's arithmetic (σ = 8 → a 49-wide
kernel; 49² = 2401 ≈ "twenty-four hundred"; 49 + 49 = 98).
Normalization after discretization is the article's remedy for
the sum differing from 1 ("this will cause a darkening or
brightening of the image"). Successive blurs: "applying
successive Gaussian blurs with radii of 6 and 8 gives the same
results as applying a single Gaussian blur of radius 10, since
6² + 8² = 10²… processing time cannot be saved by simulating a
Gaussian blur with successive, smaller blurs" — beat 3, nearly
verbatim in substance. The translucent-screen image is the
article's own ("a smooth blur resembling that of viewing the
image through a translucent screen"). "Preserves boundaries
and edges better than other, more uniform blurring filters" is
the article's claim, scoped in the narration to "somewhat
better… not perfectly." Downsampling use is the article's
("commonly used when reducing the size of an image… to ensure
that spurious high-frequency information does not appear in
the downsampled image (aliasing)"), with the worked flag
example (moiré) withheld from the narration. Edge-detection
pre-smoothing and the Laplacian of Gaussian are the article's
Edge detection section ("Using a Gaussian Blur filter before
edge detection aims to reduce the level of noise… commonly
referred to as Laplacian of Gaussian, or LoG filtering").
Phone-camera noise use is the article's Cameras section.
The 3×3 grid (1/16)·[1 2 1 / 2 4 2 / 1 2 1] and the 5×5
(1/256) grid are the worked table in "Kernel (image
processing)" — beat 1's spoken grid.

Disagreements and loose ends, flagged rather than resolved:
(1) **The integer 3×3 is an approximation, and the two source
articles show it differently.** "Gaussian blur" gives a sampled
matrix for σ ≈ 0.84 whose center value is 0.2251 (and notes the
center is 1177× the value just outside 3σ); the kernel
article's table rounds the same idea to the binomial grid
(1 2 1 / 2 4 2 / 1 2 1)/16. The narration uses the integer grid
and calls it "the bell, sampled" — accurate for the standard
approximation; production should not present the integer grid
as the exact Gaussian. (2) **Point sampling vs. area
integration:** for very small kernels, point-sampling the
Gaussian "leads to a large error," and accuracy is kept by
integrating over each pixel's area (the article, citing
Reinhard et al., High Dynamic Range Imaging, pp. 233–234).
Withheld from the narration — an implementation refinement,
recorded here for the book. (3) **Fast alternatives at high
sigma** — multiple box blurs, the Deriche IIR filter, stack
blur (the article's Implementation section, citing Getreuer's
2013 survey of Gaussian convolution algorithms) — withheld;
the narration's separability is the only speed claim made.
(4) The **variance-reduction formula** (σr ≈ σX / (σf·√(2π)))
is in the article and deliberately not spoken; "grain comes
out calmer" is as far as the narration quantifies. (5) Beat 2's
"no ripples" phrasing: the article supports it via the
downsampling passage ("Gaussian blurs… do not introduce
ringing into the filtered image") and the Gaussian-in-both-
domains fact; the narration's "smoothest possible trade" is a
fair plain-language rendering, flagged here because "smoothest
possible" is the draft's words, not a quoted superlative.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 81 to Episode 94; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 94 to Episode 96; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 96 to Episode 105; in-text references updated by topic. No teaching content, facts or hedges changed.
