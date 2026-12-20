# Episode 4 — What is a Color Model? LMS, Pantones, LUV, XYZ

Fourth episode; third of the Color Fundamental arc. Source: the Doc's
"Color Fundamental" tab (LMS, CIE 1931 XYZ, Pantone sections; the Doc has no
separate LUV section — LUV is covered inside the XYZ beat, where it belongs).
Narration below paraphrases the source into spoken explanation (never read
verbatim). Spaced spellings ("L M S", "X Y Z", "C I E") are for the TTS
voice; the display version in panels.py restores the compact forms.
Voice: Helio (avocado_v2:MAI_03), assembled at atempo 0.92 like Episodes 1–2.

## Beat 1 — LMS: a model built from the eye itself (clip: beat1.mp4)
"Start with the eye itself. The L M S color model describes color the way your retina detects it. Inside your eye sit three types of cone cells, and each type responds most strongly to a different part of the spectrum. One peaks at long wavelengths, one at medium, and one at short — L, M, and S. So in this model, any color is just three numbers: how hard each of your three cone types is firing."

## Beat 2 — LMS at work: adaptation and color blindness (clip: beat2.mp4)
"Why model the eye directly? Because it predicts things that numbers on a screen cannot. First: chromatic adaptation. Change the light in a room, and your visual system rescales those cone signals, so a white sheet of paper still looks white. Working in L M S, you can estimate how a sample will appear under a completely different light. Second: color blindness. When one cone type is defective, the model shows exactly which color distinctions collapse."

## Beat 3 — CIE 1931 XYZ: the standard observer (clip: beat3.mp4)
"In 1931, the C I E — the International Commission on Illumination — went one step further. Instead of your eye or my eye, they defined a standard observer: an idealized average of human color vision, built from matching experiments. The result is the X Y Z color space. Every color a person can see becomes three numbers. Y carries the brightness; X and Z carry the color. For the first time, color had a universal mathematical definition, independent of any one person's eyes."

## Beat 4 — Straight-line mixing, and XYZ's flaw (clip: beat4.mp4)
"X Y Z has a beautiful property: mix two colors in any proportion, and the result lies exactly on the straight line between them. Mixing becomes geometry. But it has a flaw. X Y Z is not perceptually uniform — equal steps in the numbers do not look like equal steps to your eye. So later models, C I E L U V and C I E L A B, were built on top of X Y Z, stretching the space until distances matched perception."

## Beat 5 — Pantone: the physical library (clip: beat5.mp4)
"Pantone takes the opposite approach: no math at all. The Pantone Matching System is a physical library — books of swatches, each one a standardized ink formula. It currently holds two thousand, three hundred ninety colors. A designer in one country picks a swatch; a manufacturer on another continent prints from the same formula. They never meet, never share a screen — and the colors match, because the standard is not a number. It is the ink itself."

## Beat 6 — Recap: eye, math, ink (clip: beat6.mp4)
"So, three philosophies of color models. L M S models the eye: color as biology. X Y Z models the average observer: color as mathematics — and the foundation almost everything since is built on. And Pantone models the ink: color as a physical standard you can hold in your hand. Three different answers to the same question: how do you pin a color down so precisely that someone else gets exactly the same one?"

Note on clip assignment: identity mapping, beatN narration over clips/beatN.mp4.
Beats 1, 3, 4, 5 visuals are programmatic diagrams drawn with PIL (cone
sensitivity curves, the real CIE 1931 chromaticity shoehorn, the mixing
line, a swatch fan) turned into slow-zoom clips with ffmpeg — generated
video cannot draw accurate diagrams. Beats 2 and 6 are generated clips
(chromatic-adaptation room; prism spectrum). All clips are text-free.
