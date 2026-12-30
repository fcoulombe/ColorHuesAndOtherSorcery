# Source anchors — What is PSNR? (Ep90)

Carried from the approved draft's fact record (files/doc-review/ep90-psnr-script-draft-2026-12-20.md).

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
