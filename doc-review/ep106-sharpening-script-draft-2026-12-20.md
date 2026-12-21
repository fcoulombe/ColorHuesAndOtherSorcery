# Episode 106 — What is Sharpening? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Drafted Dec 20,
2026 on commission, as the third episode of the Convolution
section.

Placement: Episode 106, in the Convolution section (Episodes
104–108), between "What is Gaussian Blur?" (Episode 105) and
"What is Edge Detection?" (Episode 107). The owner's seed for
the whole section — "We should also talk about sharpening?" —
lands here. Sharpening's canonical technique is unsharp
masking, and the episode teaches it under both names: the
title's word for the effect, the technique's name for the
machine.

Continuity: the episode spends Episode 105's Gaussian blur
(it is the blur inside the recipe) and Episode 104's canned
sharpen kernel (beat 3's [0 −1 0 / −1 5 −1 / 0 −1 0] returns
in beat 2 as unsharp masking with the arithmetic folded in).
It does not teach edge detection; it borrows the idea once, in
beat 4, as the "smart sharpen" mask, and hands the subject to
Episode 107 in its last line. It stays clear of deconvolution
beyond the one-paragraph contrast in beat 4 — that is a
different, inverse problem, and the episode says so.

Spoken-text rules applied: plain speakable narration, series
tone. Numbers are written the way the narrator says them
("fifty to a hundred and fifty percent", "half a pixel to two
pixels"). The one formula is spoken as a sentence: "sharpened
equals original, plus original minus blurred, times amount."
Narration as drafted: 780 words, ≈5:15 at the
series' measured pace. Beat headers below are planning aids
for this draft only — they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Unsharp masking" (fetched Dec 20, 2026) —
sharpening's canonical Wikipedia home per the Dec 20, 2026
mapping — with the 5×5 unsharp kernel and the sharpen kernel
traced to the worked table in "Kernel (image processing)".
The article's parameter recommendations rest on Cambridge in
Colour's sharpening guide; its darkroom account is the
article's own history section.

## Beat 1 — The Unsharp Idea (clip: beat1.mp4)
"Sharpening has a backwards name, and the name is a fossil. The technique is called unsharp masking, and it descends from the darkroom: a photographer contact-copied a negative into a blurred — unsharp — positive, then sandwiched the two back together and printed through the stack. The blurred positive cancels the negative's broad, slow information and leaves the fine detail standing, so the print comes out crisper — its edge contrast, its acutance, increased. No detail is created. That is the first thing to understand about sharpening, in any era: it recovers nothing that was not captured. What it does is exaggerate the differences that are already there, at the places where brightness changes — the edges — until the picture reads as sharper to an eye that judges sharpness exactly there. The digital version keeps the darkroom's recipe and drops the glass plates: blur a copy of the picture, compare it with the original, and let the difference do the work. The comparison is arithmetic, and it fits in one line."

## Beat 2 — The Recipe (clip: beat2.mp4)
"Here is the whole computation. Take the original pixel, and subtract its blurred twin. What remains is a detail layer: zero wherever the picture is flat, because there the blur changed nothing — and large exactly where the original holds fine structure that the blur removed. Multiply that difference by a strength, and add it back to the original. Sharpened equals original, plus original minus blurred, times amount. On flat ground, nothing happens. Straddling an edge, the recipe overshoots on purpose: the bright side is pushed brighter, the dark side darker, and the step between them steepens — which is precisely what the eye reads as sharpness. Seen through this section's lens, unsharp masking is still a kernel: the recipe collapses into a single grid, an identity minus a Gaussian. The little canned sharpen grid from the kernel episode — five in the center, minus ones around it — is exactly this recipe, with a small cross-shaped blur and the strength folded into the numbers. And the blur inside the real tool is last episode's Gaussian, whose width turns out to matter as much as the strength. That is what the dials are for."

## Beat 3 — Three Dials (clip: beat3.mp4)
"Every unsharp mask tool offers the same three dials, and each guards against a different failure. Amount is the strength of the overshoot — how much darker and lighter the two sides of an edge get pushed. It is quoted as a percentage, and fifty to a hundred and fifty percent is the usual working range. Amount changes the size of the effect, not its width. Radius is the width: it sets the blur's scale, which decides how wide the bright and dark rims beside an edge become. Half a pixel to two pixels suits fine detail. Push the radius up and the rims fatten into halos — the faint glowing outline that gives over-sharpened photographs away. Threshold is the gatekeeper: the minimum brightness difference that gets sharpened at all. Set it above zero and gentle variations — skin, sky, smooth gradients — are left alone, while real edges, which differ by more, still qualify. Threshold exists because the recipe cannot tell detail from noise, and without a gate it sharpens both, happily. The dials interact — a bigger radius buys room for a bigger amount — but the logic never changes: how much, how wide, and where not to."

## Beat 4 — The Cost, and the Same Tool at Another Scale (clip: beat4.mp4)
"The overshoot is the effect and the artifact in one. Mild, it reads as crispness. Strong, it draws a light rim down one side of every edge and a dark rim down the other — halos — and it amplifies whatever noise survived, speckling skies and shadows. The defenses are the dials themselves, plus two refinements: sharpen only the brightness channel and leave the color alone, so edges do not grow colored fringes; or build a mask from an edge-detection pass and sharpen only where edges actually are — a trick tools call smart sharpening, and the next episode's whole subject. One contrast is worth drawing. Unsharp masking sharpens blind: it assumes nothing about how the picture was blurred. Deconvolution instead tries to invert a known blur — a modeled lens, a measured point spread function — and can genuinely recover detail, at the price of a far harder problem; it earned its fame repairing the Hubble telescope's flawed early images. And the unsharp recipe itself stretches. Turn the radius up to tens of pixels and the amount down low, and the same arithmetic stops being sharpness and becomes local contrast — broad tonal separation instead of fine detail. One kernel idea, two scales. Next, the kernels stop polishing edges and start reporting them."

---

Draft facts, for the record: Wikipedia base — "Unsharp
masking": an image sharpening technique "first implemented in
darkroom photography," whose name "derives from the fact that
the technique uses a blurred, or 'unsharp', negative image to
create a mask of the original image"; in signal-processing
terms it "amplifies the high-frequency components of a
signal." The darkroom account (glass plate negative
contact-copied with the copy material against the back of the
original, hence blurred; the sandwich printed through; "only
the low-frequency (blurred) information is cancelled"; the
mask "effectively reduces the dynamic range"; on contrasty
paper "the partial cancellation emphasizes the
high-spatial-frequency information… its acutance is
increased") is the article's Photographic darkroom section —
beat 1, compressed. The digital form is the article's: the
software "applies a Gaussian blur to a copy of the original
image and then compares it to the original"; the typical
blending formula, quoted exactly, is "sharpened = original +
(original − blurred) × amount" — beat 2's spoken formula. The
three controls are the article's: Amount ("controls the
magnitude of each overshoot… does not affect the width of the
edge rims"), Radius ("affects the size of the edges to be
enhanced or how wide the edge rims become… Higher radius
values can cause halos"), Threshold ("controls the minimal
brightness change that will be sharpened… important to prevent
smooth areas from becoming speckled"); "Generally a radius of
0.5 to 2 pixels and an amount of 50–150% is recommended" — beat
3's numbers. The single-channel refinement is the article's
("if a single channel of an RGB or Lab image is sharpened");
the edge-detection mask is the article's "smart sharpen"
passage. Local contrast enhancement is the article's section:
large radius, small amount — "30–100 pixel radius and 5–20%
amount" — yielding increased local contrast; beat 4 keeps the
ranges qualitative ("tens of pixels… down low") and the exact
figures live here. Deconvolution is the article's Comparison
section: USM is "a convolution by a kernel that is the Dirac
delta minus a gaussian blur kernel" (beat 2's "an identity
minus a Gaussian" — the delta function is the identity kernel
of Episode 104), while deconvolution is "an ill-posed inverse
problem," applied "in microscopy and astronomical imaging,"
with the Hubble early-images case (citing Krist 1992) —
beat 4's contrast. The canned sharpen kernel is the worked
table in "Kernel (image processing)"; the same article in
"Unsharp masking" derives that exact kernel from the formula
with a five-cell cross-shaped uniform blur ([0 1 0 / 1 1 1 /
0 1 0] ÷ 5) and amount 5 — beat 2's "small cross-shaped blur
and the strength folded in" is that derivation in plain words.

Disagreements and loose ends, flagged rather than resolved:
(1) **Threshold's mechanism is described two ways.** The
article's digital section says the images are compared and
"if the difference is greater than a user-specified threshold
setting, the images are (in effect) subtracted" — a
compare-then-act account — while its parameter list describes
threshold as the minimum brightness change that will be
sharpened, and real implementations (Photoshop's is the
reference) gate per pixel on the local difference. The
narration follows the parameter-list account (a gate on
difference), which matches the tools the audience uses; the
looser sentence is not quoted. (2) **"The meaning may differ
between implementations"** — the article's own caveat about
amount/radius/threshold; the narration presents the three
dials as universal, which is true of their roles, not of
their exact scales. Flagged here; production should not print
the 50–150% / 0.5–2 px ranges on screen as if standardized.
(3) The article calls the darkroom mask a blurred image of
the **negative** in one sentence and describes the
contact-copy producing a blurred **positive** in the next;
the narration follows the procedural account (blurred
positive sandwiched with the negative), which is the
physically correct one and the one the article's own diagram
shows. (4) Withheld: the 5×5 unsharp masking kernel from the
hub article's table (the ( −1/256 ) grid with −476 at its
center, "amount as 1 and threshold as 0") — exact but
unspeakable; the Cornsweet illusion (the article's See also)
as the perceptual cousin of the overshoot; and USM's use on
monochrome darkroom materials and transparency masking, cut
for length.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 82 to Episode 95; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 95 to Episode 97; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 97 to Episode 106; in-text references updated by topic. No teaching content, facts or hedges changed.
