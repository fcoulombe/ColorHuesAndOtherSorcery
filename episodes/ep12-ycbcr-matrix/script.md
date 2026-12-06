# Episode 12 — What is Y′CbCr Matrix?

Color Fundamental arc, Episode 12. Source: source.md in this folder (the Doc's
"Y'CbCr" tab), paraphrased into spoken narration — never read verbatim. Two
beats are grounded in the tab's linked Wikipedia articles (YCbCr and its
Conversions section) because the tab holds only author instruction notes
there — see manifest.md, SOURCE-QUALITY note.
Voice: Rueful Umbrella (avocado_v2:vd2_somber_umbrella); panels.py carries
the display version (Y′CbCr) for captions.
Narration: ~578 words, 5 beats.

Intro beat (Dec 5, 2026, owner direction): the episode opened
mid-derivation — "Start with the top row" pointed at a matrix that
was never presented. A new beat 1 now presents the conversion first
(the split recalled, the matrix and its three formulas, the BT.601
grid), and the four beats below follow as beats 2–5, takes and
timings intact. Script draft:
files/doc-review/ep12-intro-beat-script-draft-2026-12-05.md.
Beat 2's mid-beat "So the conversion is just a matrix…" line stays
as-is; with the intro in front of it, it reads as a recap (flagged,
owner's call).

Split (Dec 4, 2026, owner decision): this episode is part 2 of the former
combined "What is Y'CbCr / YUV?" episode — the conversion matrix and all
the variations (range, subsampling, plane layout). The model and its
origins are Episode 11, "What is YCbCr?" (ep11-ycbcr); the texture
episode follows as Episode 13. The four beats below are the combined
episode's beats 3–6, renumbered, with their takes and timings intact.
Fold (Dec 4, 2026, owner decision): beat 1 gained a NEW opening passage
— the weighted-sum "why" that was Episode 11's standalone beat (why the
Y-row weights follow the eye's sensitivity) — and the whole extended
beat was re-recorded as one take (the pre-fold take is preserved as
audio-umbrella/beat1-pre-fold.bak.mp3).

## Beat 1 — The conversion is a matrix (clip: beat1.mp4)
"Last time, we split the picture: one brightness channel, and two colour channels carrying only the differences. But how do you actually compute Y C b C r from an R G B pixel? You multiply the pixel by a matrix: three formulas, one for each output. The top one adds the three channels in proportion, and that gives luma. The other two take one channel, subtract the luma, and scale what is left: blue minus brightness gives C b, red minus brightness gives C r. Two constants from the standard's primaries set every number in the grid. For six oh one, it looks like this. Nine numbers: that is the whole conversion."

## Beat 2 — Conversion sRGB to Y'CbCr (clip: beat2.mp4)
"Start with the top row, because it is the one your eye wrote. The weights are zero point two nine nine for red, zero point five eight seven for green, zero point one one four for blue. They are not arbitrary: they follow the eye's sensitivity. Green dominates because human vision is most sensitive to green. Blue barely registers, so it gets the smallest share. Add the weighted channels together, and you get luma. So the conversion is just a matrix. Multiply the R G B pixel by a three by three matrix, and out come Y, C b, and C r. The first row is those luma weights: zero point two nine nine, zero point five eight seven, zero point one one four. The other rows mix the channels into the two difference signals. Going back uses the inverse matrix. But the coefficients come from the primaries of the standard, six oh one, seven oh nine, or twenty twenty. Decode with the wrong one, and every color shifts."

## Beat 3 — Range — full vs TV (clip: beat3.mp4)
"Next, range. In limited range, also called T V range, eight-bit luma uses only code values sixteen to two hundred thirty-five, and chroma uses sixteen to two hundred forty. The values below and above are headroom and footroom, a broadcast-era convention that left room for overshoot. Full range uses everything, from zero to two hundred fifty-five. If a player reads limited as full, or the reverse, the image looks washed out, or its shadows crush to black."

## Beat 4 — Chroma subsampling (clip: beat4.mp4)
"Here is where the real saving happens: chroma subsampling. Your eyes resolve brightness detail far better than color detail, so color can be sampled at a lower resolution than luma. The notation counts samples in a four by two block. Four four four keeps full color at every pixel. Four two two keeps half the horizontal color resolution. Four two zero keeps only a quarter of the color samples. But the ratio does not say where the kept sample sits. In video, it sits on the left edge of its block, halfway down. In a jay-peg still, it sits dead center. Half a sample apart. Rebuild the picture with the wrong position, and the color shifts off the edges it belongs to. That is color fringing. The edges stay sharp, because luma never drops."

## Beat 5 — Plane layout (clip: beat5.mp4)
"Finally, how it is stored. In packed formats, all the components sit together in one array, pixel after pixel. In planar formats, each component gets its own array: all the luma first, then all the chroma. Y U V four two zero planar is the most common video layout of all. Strictly, Y U V means the old analog P A L encoding. Digital Y C b C r gets called Y U V anyway, and Four C C codes exist to kill that ambiguity."
