# Episode 9 — What is a LUT? — SCRIPT DRAFT (Dec 3, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 3, 2026 to the owner's
direction of the same day:

- NEW episode, inserted immediately AFTER "What is an sRGB texture?"
  (Episode 8), so this is Episode 9 in the 27-episode order settled
  Dec 3, 2026. Everything from the old Episode 9 on shifted +1 in the
  rename pass that rode with this insertion. The owner flagged LUTs
  as a missing episode: lookup tables for color are used everywhere
  the series has been — transfer functions, grading, calibration,
  game color — and were never taken apart.
- The manuscript has NO LUT coverage at all (verified Dec 3, 2026),
  so a book-section draft for the SDR tab rides with this script:
  doc-review/ep9-lut-book-section-draft-2026-12-03.md. The Google Doc
  is untouched; both drafts await the owner's approval.
- Owner content directions folded in: (1) the trade-off between a
  lookup table and evaluating the transform by math is an explicit,
  named thread — it is beat 3, not an implication; (2) the artistic
  uses are a first-class theme, not an application list — beat 4
  lands the duality: the same mechanism serves engineering (an
  accurate mapping) and art (a look someone authored).
- Terminology anchored on the owner's reference, the Wikipedia "3D
  lookup table" article: a 3D LUT is a lattice of output RGB values
  indexed by input RGB, the input color a point inside the lattice;
  TRILINEAR is the interpolation most products use, tetrahedral the
  alternative some grading tools prefer; 33×33×33 is the canonical
  cube size in practice; the classic feed is a 10-bit-per-component
  LOG image, with the output written unchanged into the display
  buffer; modern GPUs have direct 3D LUT support (full HD frames
  graded at 60 fps and up) and monitor display controllers carry 3D
  LUTs too; the film digital-intermediate chain is the idea's
  historical home.

Continuity: Episode 7 taught the transfer functions (gamma, the sRGB
curve) and Episode 8 the sRGB texture — where the hardware performs
one fixed conversion for free. This episode generalises that: a LUT
is how ANY transform gets baked into something the hardware can apply
at sampling speed. It re-teaches none of Episodes 7–8; beat 1 carries
the pointers. Later episodes lean on it quietly (PQ's hand-written
encode in Episode 16 is the road not taken; the swapchain's declared
meanings in Episode 15 are labels, not tables).

Spoken-text rules applied: plain speakable narration, series tone.
LUT is spoken as the word "lut" (the ACES precedent: an acronym
pronounced as a word is written as a word); "three D" / "one D" are
spoken as written. Lattice sizes, file-format names and the
interpolation terms are carried by the on-screen text listed in the
visual notes; the narration speaks the sizes in words once ("thirty-
three") and lets the screen carry the notation. Narration as drafted:
711 words, ≈4:45–4:50 at the series' measured pace — the same
territory as the swapchain draft; the two owner-mandated threads
(the math-vs-table trade-off and the artistic uses) are each a full
beat, which is what carries the count past the ~600-word drafts. Beat headers below are planning aids for this
draft only — they never reach the screen; the on-screen subsection
titles come from the manuscript (the book draft proposes the section
the titles will be taken from).

## Beat 1 — Compute it once, look it up forever (clip: beat1.mp4)
"Every color transform you have met so far is math. A matrix multiplies the color; a curve bends each channel — and a renderer does that arithmetic for every pixel, every frame. A lookup table — a lut — asks a different question: why compute the same answers forever? Compute the transform once, ahead of time, for a spread of input colors, and write the answers down. After that, a pixel is not calculated. It is looked up. The idea comes from film. In the digital intermediate chain — film scanned, graded on a computer, printed back to film — the lut was how the grade travelled: one table telling every machine in the chain what the colorist's choices did to the picture. The trade is as old as computing itself: memory, spent once, buys back arithmetic spent on every pixel, forever."

Visual: a stream of pixels enters two blocks in turn. First the MATH block: inside it, a matrix grid and a curve visibly work on each pixel, a cost counter climbing per pixel. Then the same stream enters a TABLE block: each pixel touches one cell of a stored grid and leaves instantly, the counter flat, while a "computed once" build animation behind it shows the grid being filled ahead of time. The scene widens into the DI chain — film strip → scanner → grading screen → printer — with one small file travelling the chain and each machine's picture changing to the same graded look as the file arrives. On-screen text: lookup table (LUT); "compute once → read per pixel". On-screen title: "Compute it once, look it up forever".

## Beat 2 — One dimension, then three (clip: beat2.mp4)
"Start with one dimension. A one D lut is a curve stored as a table: one list of output values per channel. The transfer functions from Episode Seven — gamma, the s R G B curve — fit in one exactly, because each channel minds its own business. But the moment channels talk to each other — a matrix mixes them — one list per channel is not enough. So the table grows: a three D lut is a lattice, a cube of stored colors spread over the whole R G B cube. Your pixel's color is a point inside it, and the answer is read from the lattice around that point. Real cubes run seventeen, thirty-three, or sixty-five points per side — thirty-three is the working standard — and your color almost never lands exactly on a point, so the reader interpolates. Most tools blend the eight corners of the little cell your color fell into — trilinear interpolation; some grading tools prefer a tetrahedral blend of four. Classic practice feeds the table a log encoded image, ten bits per channel, and writes the result straight into the display buffer."

Visual: the sRGB curve draws itself, then freezes into a row of stored samples — dots on the curve become a per-channel table (three rows: R, G, B), and a pixel's channel value is shown entering its row and leaving transformed. A matrix block then tries to enter the same rows and visibly cannot (arrows from every input channel to every output). The rows extrude into a cube: the RGB lattice builds up in stages (17³, then 33³, then 65³ ghosted), one input color drops in as a glowing point inside a single cell, its eight corners light up and blend into the output color (labelled TRILINEAR); the cell then re-blends through a tetrahedron (labelled TETRAHEDRAL — the alternative). A log-encoded frame (flat, grey) enters the cube and a graded frame exits into a display frame outline. On-screen text: 17³ / 33³ / 65³; trilinear; tetrahedral; "input: 10-bit log". On-screen title: "One dimension, then three".

## Beat 3 — Table or math? (clip: beat3.mp4)
"So why not lut everything — or nothing? Do the math, and the transform is exact: no interpolation, no rounding between stored points, no banding from a coarse lattice. Do the math, and the transform stays alive: change one number — the exposure, the gamma — and the curve updates everywhere, instantly. And a formula costs no memory at all. The table's answer is speed, and it is not close. A whole chain of transforms — a matrix, two curves, a tone map — is a pile of arithmetic per pixel; baked into a lut, the chain is a single read. Better still, the table is a texture, and the hardware that samples textures interpolates it for free: a modern G P U grades full H D frames through a three D lut at sixty frames a second and beyond; display controllers carry luts of their own. And the table holds what math cannot: a transform nobody has a formula for — measured data, the response of a film stock, a colorist's afternoon of decisions — because the table does not care where its numbers came from."

Visual: a two-column ledger builds in sync with the narration. Left, MATH: the true curve drawn smooth and unbroken; a hand slider changes the gamma value and the whole curve reshapes live; a memory gauge sits at zero. Right, TABLE: a chain of blocks (matrix → curve → tone map) collapses one by one into a single cube with one read arrow; a GPU block samples the cube as a 3D texture, frame counter spinning past 60 fps; a small monitor icon shows its own controller cube. Last, three feeder arrows pour into the table from a measuring chart, a film strip, and a colorist's control panel — each stamped "no formula". On-screen text (the ledger entries, verbatim as spoken): exact · parametric — updates live · no memory | one read · interpolation free in hardware · holds transforms with no formula. On-screen title: "Table or math?".

## Beat 4 — The look in a file (clip: beat4.mp4)
"Which is why a lut is not only plumbing. A colorist's grade, exported as a cube file, is the look itself — in a file you can email. Film stock emulation is a lut; a show's signature grade is one. On set, the camera shoots flat — log encoded, nothing baked in — while the monitor applies the show lut: the director sees the intended final look, and the negative stays flexible. Game studios art-direct whole scenes with one: the mood of a level, carried in a single texture. Photographers call the same file a preset. But know what a lut is not. It is a snapshot, not the transform: change the grade, and you bake a new one. It cannot look at the picture — nothing in it knows where a pixel sits, or what surrounds it. Make the lattice coarse, and the gaps between its points show up as banding. And a color outside the cube's range simply has no answer waiting. A lut freezes a transform so the world can use it at the speed of a memory read — engineering and art, in the same small file."

Visual: one .cube file, drawn as a small labelled cube, travels hand to hand: a colorist's panel exports it; on a film set it plugs into the monitor (the log-flat camera feed on the monitor blooms into the graded look while the recorded feed stays flat — split screen); in a game scene the same cube drops onto a grey-boxed level and the whole scene's mood lands at once; a photographer's still re-grades as the file is applied. Then the limits, in the same visual language: the cube's lattice visibly coarsens and a smooth gradient breaks into bands; a color point flies at the cube from outside its faces and stops, unanswered, at the wall; a hand reaches to adjust the frozen cube and it stays rigid — a second cube bakes beside it. On-screen text: .cube; show LUT; preset. On-screen title: "The look in a file".

---

Draft facts, for the record: a 33×33×33 lattice holds 35,937 entries
(65×65×65 holds 274,625); stored as three 16-bit components per
entry that is ≈210 KB for 33³ and ≈1.6 MB for 65³ — the memory cost
beat 3's "no memory" contrast is measured against. Trilinear
interpolation weights the 8 corners of the containing cell by
fractional distance on each axis; tetrahedral interpolation splits
the cell into tetrahedra and blends the 4 corners of the one
containing the point, which is why some grading tools prefer it
(fewer samples, no axis bias) — the draft presents it as the
alternative, per the owner's reference, not the default. A 1D LUT
cannot express any transform that mixes channels (a matrix, a
primaries change, most saturation moves), which is the beat-2 hinge.
The DI-chain history, the 10-bit log feed, GPU 3D-texture sampling
of LUTs (the table IS a 3D texture; hardware filtering does the
trilinear blend) and display-controller LUTs (calibration) follow
the owner's Wikipedia reference. None of the bookkeeping above is in
the spoken text except where it serves the story.
