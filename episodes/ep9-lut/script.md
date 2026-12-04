# Episode 9 — What is a LUT?

Displayed as Episode 9. New episode (owner decision, Dec 3, 2026):
inserted immediately after Episode 8 (What is an sRGB texture?) —
LUTs are used everywhere the series has been (transfer functions,
grading, calibration, game colour) and were never taken apart.
Episode 7 taught the transfer functions and Episode 8 the sRGB
texture, where the hardware performs one fixed conversion for free;
this episode generalises that: a LUT is how ANY transform gets
baked into something the hardware can apply at sampling speed.
Script is the owner-approved draft of Dec 3, 2026
(files/doc-review/ep9-lut-script-draft-2026-12-03.md), used
verbatim; production approved by the owner Dec 3, 2026. Narration
711 words, 4 beats, assembled at atempo 0.92. "LUT" is spoken as
the word "lut" (the ACES precedent: an acronym pronounced as a
word is written as a word); "three D" / "one D" are spoken as
written; letter acronyms are written spaced for the TTS voice
("s R G B", "G P U", "H D"); panels.py carries the display
version for captions (LUT / 1D / 3D / sRGB / GPU / HD / RGB).
Lattice sizes, file-format names and the interpolation terms are
carried by the on-screen text in the clips; the narration speaks
the sizes in words once and lets the screen carry the notation.
Terminology anchored on the Wikipedia "3D lookup table" article:
trilinear is the interpolation most products use, tetrahedral the
alternative; 33×33×33 is the canonical cube size; the classic feed
is a 10-bit-per-component log image, output written unchanged
into the display buffer; GPUs sample the table as a 3D texture.

## Beat 1 — Compute it once, look it up forever (clip: beat1.mp4)
"Every colour transform you have met so far is math. A matrix multiplies the colour; a curve bends each channel — and a renderer does that arithmetic for every pixel, every frame. A lookup table — a lut — asks a different question: why compute the same answers forever? Compute the transform once, ahead of time, for a spread of input colours, and write the answers down. After that, a pixel is not calculated. It is looked up. The idea comes from film. In the digital intermediate chain — film scanned, graded on a computer, printed back to film — the lut was how the grade travelled: one table telling every machine in the chain what the colourist's choices did to the picture. The trade is as old as computing itself: memory, spent once, buys back arithmetic spent on every pixel, forever."

## Beat 2 — One dimension, then three (clip: beat2.mp4)
"Start with one dimension. A one D lut is a curve stored as a table: one list of output values per channel. The transfer functions from Episode Seven — gamma, the s R G B curve — fit in one exactly, because each channel minds its own business. But the moment channels talk to each other — a matrix mixes them — one list per channel is not enough. So the table grows: a three D lut is a lattice, a cube of stored colours spread over the whole R G B cube. Your pixel's colour is a point inside it, and the answer is read from the lattice around that point. Real cubes run seventeen, thirty-three, or sixty-five points per side — thirty-three is the working standard — and your colour almost never lands exactly on a point, so the reader interpolates. Most tools blend the eight corners of the little cell your colour fell into — trilinear interpolation; some grading tools prefer a tetrahedral blend of four. Classic practice feeds the table a log encoded image, ten bits per channel, and writes the result straight into the display buffer."

## Beat 3 — Table or math? (clip: beat3.mp4)
"So why not lut everything — or nothing? Do the math, and the transform is exact: no interpolation, no rounding between stored points, no banding from a coarse lattice. Do the math, and the transform stays alive: change one number — the exposure, the gamma — and the curve updates everywhere, instantly. And a formula costs no memory at all. The table's answer is speed, and it is not close. A whole chain of transforms — a matrix, two curves, a tone map — is a pile of arithmetic per pixel; baked into a lut, the chain is a single read. Better still, the table is a texture, and the hardware that samples textures interpolates it for free: a modern G P U grades full H D frames through a three D lut at sixty frames a second and beyond; display controllers carry luts of their own. And the table holds what math cannot: a transform nobody has a formula for — measured data, the response of a film stock, a colourist's afternoon of decisions — because the table does not care where its numbers came from."

## Beat 4 — The look in a file (clip: beat4.mp4)
"Which is why a lut is not only plumbing. A colourist's grade, exported as a cube file, is the look itself — in a file you can email. Film stock emulation is a lut; a show's signature grade is one. On set, the camera shoots flat — log encoded, nothing baked in — while the monitor applies the show lut: the director sees the intended final look, and the negative stays flexible. Game studios art-direct whole scenes with one: the mood of a level, carried in a single texture. Photographers call the same file a preset. But know what a lut is not. It is a snapshot, not the transform: change the grade, and you bake a new one. It cannot look at the picture — nothing in it knows where a pixel sits, or what surrounds it. Make the lattice coarse, and the gaps between its points show up as banding. And a colour outside the cube's range simply has no answer waiting. A lut freezes a transform so the world can use it at the speed of a memory read — engineering and art, in the same small file."
