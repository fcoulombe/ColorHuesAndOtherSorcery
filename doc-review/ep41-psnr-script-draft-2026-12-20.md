# Episode 90 — What is PSNR? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 as the second
episode of the Measurement section (Episodes 89–93).

Placement: Episode 90 in the Measurement section, immediately after
Episode 89 (What is Measurement?) and immediately before Episode 91
(What is Delta E?). Nothing in the narration depends on the number —
references to other episodes are by topic, never by position: the
codec block is the standing example throughout, referred to as "the
codec episodes", and the Delta E episode is handed off to by subject
in the closing sentence only.

Continuity: the episode assumes the Measurement opener's frame — a
metric is a measurement with conditions attached — and applies it to
the number the codec episodes quietly relied on whenever they said
one codec beat another at the same quality. It does not teach Delta
E; it ends by naming the question Delta E answers (how different do
two colors look) as the thing PSNR never asks.

Spoken-text rules applied: plain speakable narration, series tone.
PSNR is expanded in words at first use ("peak signal to noise
ratio") and spoken "P S N R" afterwards; SSIM is spoken "S S I M";
MSE is expanded ("mean squared error") and never abbreviated aloud.
Letter acronyms are spaced for the TTS voice ("J P E G" is spoken
"jay-peg" per the series rule). Numbers are written the way the
narrator says them ("thirty to fifty decibels", "two thousand and
four"). The formula itself lives in the draft facts, not the spoken
text. Narration as drafted: 800 words. Beat headers below are
planning aids for this draft only — they never reach the screen.

Sources the facts rest on: Wikipedia, "Peak signal-to-noise ratio"
(the factual base per the owner's direction: the definition through
mean squared error, the decibel form, the typical 30–50 dB range
for lossy compression, and the article's own caveat that PSNR "may
not align well with human perception"), traced to the primary the
topic turns on: Wang, Bovik, Sheikh and Simoncelli, "Image Quality
Assessment: From Error Visibility to Structural Similarity", IEEE
Transactions on Image Processing, vol. 13, no. 4, pp. 600–612,
April 2004 — the SSIM paper, whose opening experiment (five
distortions of one photograph at identical mean squared error) is
beat 3's story.

## Beat 1 — The Number Behind Every Codec Claim (clip: beat1.mp4)
"Every codec episode in this series made the same promise in different words: the same picture, for fewer bits. Fewer bits is easy to count. The same picture is not — and the number the industry reaches for, first and usually last, is peak signal to noise ratio: P S N R. It needs two pictures, the original and the processed copy, and it asks the simplest question that can be asked of them. Pixel by pixel, how far apart are they? Square each difference, so positive and negative errors cannot cancel, and average them over the whole picture: that is the mean squared error. Then P S N R dresses it for presentation. It compares that error against the largest signal the format can hold — two hundred and fifty-five, for an eight-bit picture — and reports the ratio in decibels. No error at all, and the score is infinite. Real lossy compression of eight-bit pictures lands, typically, between thirty and fifty decibels. Higher is closer. That is the entire metric. No model of the eye, no notion of content — arithmetic."

## Beat 2 — Why a Dumb Number Won (clip: beat2.mp4)
"It is worth asking why so blunt an instrument runs an industry, because the reasons are real. P S N R is cheap: it costs almost nothing to compute, on any hardware, in any decade. It is unambiguous: two laboratories, given the same two pictures, get the same number to the last decimal, forever — no panels of viewers, no viewing conditions, no arguments. It is smooth: make the picture a little worse and the number slides a little, which makes it a perfect dial for an encoder to optimise against. Inside a single encoder, on a single piece of content, comparing two settings of the same machine, error really is the question, and P S N R answers it exactly. Standards were tuned against it, papers report it, contracts specify it. The trouble is not that the metric lies. The trouble is the step everyone takes after computing it: reading a fidelity score — how far apart the numbers are — as a quality score. How good it looks. Those are different questions, and the gap between them is where P S N R falls apart."

## Beat 3 — Five Pictures, One Score (clip: beat3.mp4)
"In two thousand and four, four researchers — Wang, Bovik, Sheikh and Simoncelli — published the cleanest demonstration of the gap. They took one photograph, of a boat, and damaged it five ways, carefully tuned so all five carried exactly the same mean squared error. One was brightened slightly. One had its contrast stretched. One was blurred. One was compressed as jay-peg. One was sprinkled with specks of noise. To P S N R, the five are identical — the same error, the same score, interchangeable. To anyone looking at them, they are not remotely alike. The brightened boat looks almost untouched. The blurred and jay-peg boats are visibly damaged goods. The metric cannot tell them apart because the error it counts has no address: it knows how much the numbers moved, but not where, not in what pattern, not whether the damage sits in flat sky, where any speck shouts, or in busy texture, where the eye forgives almost anything. Human vision is not a pixel comparator. It is a structure extractor — it reads edges, shapes and patterns, and judges damage by what it does to them. A metric that never looks at structure will keep scoring a ruined picture and a retouched one as twins."

## Beat 4 — SSIM, and What PSNR Is Still For (clip: beat4.mp4)
"Their answer was the structural similarity index — S S I M. Instead of comparing pixels, it compares small windows of the two pictures, three ways at once: their average brightness, their contrast, and whether their patterns rise and fall together — the structure. Multiply the three judgements and slide the window across the whole picture; the average is a score between zero and one, where one means identical. On the five boats, S S I M separates what P S N R merged: the merely brightened picture scores near the top, the blurred and compressed ones fall away. It is still not an eye — later metrics, learned from real viewers, do better again — but it was the proof that a metric has to model something about vision before its numbers track what vision reports. So what is P S N R still for? Exactly the job described earlier: a fast, repeatable fidelity check, inside one system, on one content set, where the question really is 'how much did the numbers move'. Read it as that, and it is a fine instrument. Read it as 'how good does it look', and it will certify damage it cannot see. The next question is the color one: not how far apart two pictures are, but how different two colors look. That difference has a metric of its own — and a fifty-year argument about how to compute it."

---

Draft facts, for the record: the definition is Wikipedia, "Peak
signal-to-noise ratio": PSNR is defined through the mean squared
error between reference and distorted images, as ten times the
base-ten logarithm of the peak value squared divided by the MSE;
for 8-bit data the peak is 255; identical images have zero MSE and
therefore infinite PSNR. Typical values are the article's: "Typical
values for the PSNR in lossy image and video compression are
between 30 and 50 dB, provided the bit depth is 8 bits, where
higher is better." The article's caveat is also the episode's
thesis, in the article's own words: "Although a higher PSNR
generally correlates with higher quality, in many cases it may not
align well with human perception." The five-boats demonstration is
the SSIM paper's Figure 1 (Wang, Bovik, Sheikh, Simoncelli, IEEE
Transactions on Image Processing 13(4):600–612, 2004): five
distorted versions of the "Boats" image, all with MSE = 210 —
mean-shifted, contrast-stretched, blurred, JPEG-compressed and
impulse-noised. Their mean SSIM scores separate the set exactly as
the narration describes in words (mean shift 0.9900 and contrast
stretch 0.9168 near the top; JPEG 0.6949 and blur 0.7052 far below);
the individual SSIM numbers are recorded here and deliberately not
spoken, and the impulse-noise version's score is not quoted
anywhere because the figure's exact value for it could not be
re-verified against the paper in this pass — the narration makes
no claim about it. SSIM's mechanics in beat 4 are the paper's: the
index multiplies luminance, contrast and structure comparison
functions computed over local windows (the reference implementation
uses an 11×11 Gaussian window, σ = 1.5, with stabilising constants
K1 = 0.01, K2 = 0.03 — implementation detail, bookkeeping only),
and the reported score is the mean over windows (MSSIM). The claim
that later learned metrics outperform SSIM is general field
knowledge (VMAF and its successors), stated at that level and no
stronger. No disagreement between Wikipedia and the 2004 paper was
found; where Wikipedia's typical-range figure is sometimes quoted
as 30–50 dB for video and slightly differently for stills, the
narration uses the article's single range for lossy image and
video compression, as written.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 66 to Episode 79; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 79 to Episode 81; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 81 to Episode 90; in-text references updated by topic. No teaching content, facts or hedges changed.
