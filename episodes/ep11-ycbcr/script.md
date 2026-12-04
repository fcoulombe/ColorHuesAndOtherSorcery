# Episode 11 — What is YCbCr?

Color Fundamental arc, Episode 11. Source: source.md in this folder (the Doc's
"Y'CbCr" tab), paraphrased into spoken narration — never read verbatim.
Voice: Rueful Umbrella (avocado_v2:vd2_somber_umbrella); panels.py carries
the display version (Y′CbCr) for captions.
Narration: ~580 words, 3 beats.

Split (Dec 4, 2026, owner decision): this episode is part 1 of the former
combined "What is Y'CbCr / YUV?" episode — the model and where it comes
from. Its beats 3–6 (conversion matrix, range, chroma subsampling, plane
layout) became Episode 12, "What is YCbCr matrix?" (ep12-ycbcr-matrix).
Beat 2 below is NEW (written and recorded for the split): the analog-TV
origins the combined episode never covered.

## Beat 1 — Why Y'CbCr exists (clip: beat1.mp4)
"R G B stores brightness three times, once in every channel. For video, that is wasteful. Y C b C r is a family of color spaces used across video and photo pipelines, in jay-peg, em-peg, D V B, and Blu-ray. It separates brightness from color, into one brightness channel and two color channels. Once they are separate, the color can be stored more cheaply, and the picture still looks right."

## Beat 2 — Television roots (clip: beat2.mp4)
"Y C b C r was not invented for computers. It was invented for television, and television had a problem. Millions of black-and-white sets were already in people's homes, and colour broadcasts still had to work on them. So engineers split the picture in two: one signal carrying brightness alone, which the old sets could show, and a second, much narrower signal carrying only the colour. Airwaves were precious, and the eye cares far more about brightness detail than colour detail, so colour got the scraps. P A L called its split Y U V. N T S C called its Y I Q. When video went digital, that same split was digitised. That is Y C b C r."

## Beat 3 — Luma and colour difference (clip: beat3.mp4)
"That brightness channel is called luma, and the prime matters. The Y in Y C b C r is a primed Y, and a primed Y is not plain Y. Plain Y is luminance, a linear measure of light. The primed Y is gamma-encoded brightness, computed from gamma-corrected R G B. In B T six oh one, it is a weighted sum: zero point two nine nine times red, plus zero point five eight seven times green, plus zero point one one four times blue. C b is the blue-difference signal, and C r is the red-difference signal. Green is never stored. It comes back by subtraction."
