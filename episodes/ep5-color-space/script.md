# Episode 5 — What is a Color Space?

Color Fundamental arc, Episode 5. Source: source.md in this folder (the Doc's
"Color Fundamental" tab, Color Space section), paraphrased into spoken
narration — never read verbatim. Voice: Helio (avocado_v2:MAI_03), assembled
at atempo 0.92 like Episodes 1–3. RGB / sRGB / Adobe RGB and the transfer
function names are written spaced ("s R G B", "O E T F") for the TTS voice;
panels.py carries the display version for captions.
Narration: ~629 words, 7 beats.

## Beat 1 — Model vs space (clip: beat1.mp4)
"A color model is just an idea: a way to write a color as a tuple of numbers. Three numbers for R G B. But numbers alone do not tell a screen what to show. A color space pins that model down. It defines the exact primaries, and the exact white, so the same numbers mean the same color on a real device, every time. Some spaces are even physical: a book of printed swatches, each with a name and a number, that you match by eye."

## Beat 2 — Gamut: the triangle (clip: beat2.mp4)
"Once a space is defined, it can only reach some colors, not all of them. That reachable set is its gamut. For a three primary system, we draw the gamut as a triangle. Every point inside the triangle is a color the space can reproduce, by mixing its three primaries in different amounts. Every point outside is out of reach. Two coordinates are enough to locate any color the triangle contains: its x and y on the diagram."

## Beat 3 — The chromaticity diagram (clip: beat3.mp4)
"Now meet the map underneath every gamut: the chromaticity diagram. Every color a human eye can see has a place on it, fixed by two coordinates: its x and its y. Plot them all, and they fill that strange shoehorn shape. Its curved edge is the spectral locus: pure spectral light, one wavelength at a time. The straight edge is the line of purples: the two ends mixed, which no single wavelength can make. Every gamut triangle lives inside this shoehorn, and none can ever fill it."

## Beat 4 — Primaries: why Adobe RGB is bigger (clip: beat4.mp4)
"Primaries are the ingredients: the three lights, or colorants, that everything else is mixed from. Change a primary, and you change the whole triangle. s R G B and Adobe R G B use the same R G B model, and share their red and blue primaries. But Adobe R G B chooses a greener, more saturated green primary. That one corner pulls outward, the triangle grows, and the space can reproduce vivid greens and cyans that s R G B simply cannot reach."

## Beat 5 — Remapping is geometry (clip: beat5.mp4)
"Moving a color from one color space to another sounds abstract, but picture it as geometry. A color is a point in a three-dimensional space, and a gamut is a volume — on a chromaticity diagram, its shadow is a triangle. Remapping picks up the whole volume and carries it into the new space: stretched, rotated, sheared. Between two RGB spaces, that move is a three by three matrix. Points that land outside the new volume have no home: they get clipped, or compressed back in. And there is a catch when the new gamut is bigger. Your code values are a grid: at eight bits, two hundred fifty-six steps per axis. Spread that grid over a bigger volume, and each step covers more color. The smaller space's colors end up using only a fraction of the codes — effectively fewer bits per color, coarser quantization, banding closer than you think. That is why wide-gamut conversions belong in sixteen bit, or floating point."

## Beat 6 — White points: white is a definition (clip: beat6.mp4)
"White sounds obvious, until you have to define it. In a color space, white is a chosen point, not a fact of nature. D sixty five means white like average daylight, at six thousand five hundred kelvin. D fifty is warmer, at five thousand kelvin. Those numbers are color temperatures: the color of a black body heated until it glows. Choose daylight as your white, then correct a photo shot under orange indoor light, and the whole image fights you. Wrong white, wrong colors."

## Beat 7 — Transfer function: light to signal and back (clip: beat7.mp4)
"Finally, a space needs a transfer function: how light becomes a signal, and back again. In the camera, the O E T F, the opto electronic transfer function, turns scene light into a picture signal. In the display, the E O T F does the reverse, turning the signal back into light. Put the two together and you get the O O T F, scene light all the way to displayed light, usually non linear by design. Next time, we go deep on transfer functions."
