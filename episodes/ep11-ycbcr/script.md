# Episode 10 — What is Y'CbCr / YUV?

Color Fundamental arc, Episode 10. Source: source.md in this folder (the Doc's
"Y'CbCr" tab), paraphrased into spoken narration — never read verbatim. Two
beats are grounded in the tab's linked Wikipedia articles (YCbCr and its
Conversions section) because the tab holds only author instruction notes
there — see manifest.md, SOURCE-QUALITY note.
Voice: Helio (avocado_v2:MAI_03), assembled at atempo 0.92 like Episodes 1–13.
Acronyms are written spaced or spelled out for the TTS voice ("Y C b C r",
"B T six oh one"); panels.py carries the display version (Y′CbCr) for captions.
Narration: ~527 words, 6 beats. (Beat 5 gained the chroma-sample-offset
passage on Dec 4, 2026 — owner-approved addition; see manifest.md.)

## Beat 1 — Why Y'CbCr exists (clip: beat1.mp4)
"R G B stores brightness three times, once in every channel. For video, that is wasteful. Y C b C r is a family of color spaces used across video and photo pipelines, in jay-peg, em-peg, D V B, and Blu-ray. It separates brightness from color, into one brightness channel and two color channels. Once they are separate, the color can be stored more cheaply, and the picture still looks right."

## Beat 2 — Luma and colour difference (clip: beat2.mp4)
"That brightness channel is called luma, and the prime matters. The Y in Y C b C r is a primed Y, and a primed Y is not plain Y. Plain Y is luminance, a linear measure of light. The primed Y is gamma-encoded brightness, computed from gamma-corrected R G B. In B T six oh one, it is a weighted sum: zero point two nine nine times red, plus zero point five eight seven times green, plus zero point one one four times blue. C b is the blue-difference signal, and C r is the red-difference signal. Green is never stored. It comes back by subtraction."

## Beat 3 — Conversion sRGB to Y'CbCr (clip: beat3.mp4)
"So the conversion is just a matrix. Multiply the R G B pixel by a three by three matrix, and out come Y, C b, and C r. The first row is those luma weights: zero point two nine nine, zero point five eight seven, zero point one one four. The other rows mix the channels into the two difference signals. Going back uses the inverse matrix. But the coefficients come from the primaries of the standard, six oh one, seven oh nine, or twenty twenty. Decode with the wrong one, and every color shifts."

## Beat 4 — Range — full vs TV (clip: beat4.mp4)
"Next, range. In limited range, also called T V range, eight-bit luma uses only code values sixteen to two hundred thirty-five, and chroma uses sixteen to two hundred forty. The values below and above are headroom and footroom, a broadcast-era convention that left room for overshoot. Full range uses everything, from zero to two hundred fifty-five. If a player reads limited as full, or the reverse, the image looks washed out, or its shadows crush to black."

## Beat 5 — Chroma subsampling (clip: beat5.mp4)
"Here is where the real saving happens: chroma subsampling. Your eyes resolve brightness detail far better than color detail, so color can be sampled at a lower resolution than luma. The notation counts samples in a four by two block. Four four four keeps full color at every pixel. Four two two keeps half the horizontal color resolution. Four two zero keeps only a quarter of the color samples. But the ratio does not say where the kept sample sits. In video, it sits on the left edge of its block, halfway down. In a jay-peg still, it sits dead center. Half a sample apart. Rebuild the picture with the wrong position, and the color shifts off the edges it belongs to. That is color fringing. The edges stay sharp, because luma never drops."

## Beat 6 — Plane layout (clip: beat6.mp4)
"Finally, how it is stored. In packed formats, all the components sit together in one array, pixel after pixel. In planar formats, each component gets its own array: all the luma first, then all the chroma. Y U V four two zero planar is the most common video layout of all. Strictly, Y U V means the old analog P A L encoding. Digital Y C b C r gets called Y U V anyway, and Four C C codes exist to kill that ambiguity."
