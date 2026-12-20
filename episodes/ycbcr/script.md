# Episode 11 — What is YCbCr?

Color Fundamental arc, Episode 11. Source: source.md in this folder (the Doc's
"Y'CbCr" tab), paraphrased into spoken narration — never read verbatim.
Voice: Rueful Umbrella (avocado_v2:vd2_somber_umbrella); panels.py carries
the display version (Y′CbCr) for captions.
Narration: ~325 words, 3 beats.

Split (Dec 4, 2026, owner decision): this episode is part 1 of the former
combined "What is Y'CbCr / YUV?" episode — the model and where it comes
from. Its beats 3–6 (conversion matrix, range, chroma subsampling, plane
layout) became Episode 12, "What is YCbCr matrix?" (ep12-ycbcr-matrix).
Beat 2 below is NEW (written and recorded for the split): the analog-TV
origins the combined episode never covered.
Restructure (Dec 4, 2026, owner decision): the split's beat 3 (the
weighted-sum / luma-vs-luminance beat) LEFT this episode — its "why the
weights" material folded into Episode 12's matrix beat opening; its take
and clips are preserved as beat3-weighted-sum.bak.* / beat3-weighted-sum
.bak.mp4. Beat 3 below is NEW: the remap-saving close, written and
recorded for this restructure.

## Beat 1 — Why Y'CbCr exists (clip: beat1.mp4)
"R G B stores brightness three times, once in every channel. For video, that is wasteful. Y C b C r is a family of color spaces used across video and photo pipelines, in jay-peg, em-peg, D V B, and Blu-ray. It separates brightness from color, into one brightness channel and two color channels. Once they are separate, the color can be stored more cheaply, and the picture still looks right."

## Beat 2 — Television roots (clip: beat2.mp4)
"Y C b C r was not invented for computers. It was invented for television, and television had a problem. Millions of black-and-white sets were already in people's homes, and colour broadcasts still had to work on them. So engineers split the picture in two: one signal carrying brightness alone, which the old sets could show, and a second, much narrower signal carrying only the colour. Airwaves were precious, and the eye cares far more about brightness detail than colour detail, so colour got the scraps. P A L called its split Y U V. N T S C called its Y I Q. When video went digital, that same split was digitised. That is Y C b C r."

## Beat 3 — The remap is the saving (clip: beat3.mp4)
"So why does the remap save anything? In R G B, the three channels are strongly correlated: most of what green says, red and blue are already saying. Brightness is stored three times, and that repetition is the redundancy. The remap spends the bits unevenly. Brightness is concentrated into the primed Y once, at full precision, and C b and C r carry only what is left: the colour differences. Colour detail is where the savings hide. The eye cannot separate fine colour detail, or the extreme saturated corners R G B was spending codes on. Convert back to R G B, and the round trip shows its cost in one place only: the edges between colours. Twenty-four bits per pixel become about twelve. Next time, we take the conversion itself apart."
