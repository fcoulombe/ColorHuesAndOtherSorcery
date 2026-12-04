# Episode 9 — source note

There is NO manuscript source for this episode: the book
("Color Science for Computer Graphics", Google Doc) has no LUT
coverage at all (verified Dec 3, 2026). The episode's source is
the owner-approved script draft of Dec 3, 2026
(files/doc-review/ep9-lut-script-draft-2026-12-03.md), used
verbatim as the narration in script.md, with terminology
anchored on the owner's reference:

https://en.wikipedia.org/wiki/3D_lookup_table

Anchor points from that article, as carried by the script: a 3D
LUT is a 3D lattice of output RGB colour values indexed by input
RGB values, the input colour a point inside the lattice;
trilinear interpolation is what most products use (tetrahedral
is the alternative some grading tools prefer); 33×33×33 cubes
are the common working size; the classic input is an RGB
10-bit/component log image, the output written unchanged into a
display device's buffer; modern GPUs have direct 3D LUT support
(entire HD images processed at 60 fps or faster) and modern
monitor display controllers carry 3D LUTs; 3D LUTs are used
extensively in the movie production chain, as part of the
digital intermediate process.

A book-section draft for the manuscript's SDR tab rides with
the script draft (files/doc-review/
ep9-lut-book-section-draft-2026-12-03.md) — the Google Doc is
untouched; the section is inserted only on the owner's separate
approval.

Draft facts, for the record: a 33×33×33 lattice holds 35,937
entries (65×65×65 holds 274,625); stored as three 16-bit
components per entry that is ≈210 KB for 33³ and ≈1.6 MB for
65³. Trilinear interpolation weights the 8 corners of the
containing cell by fractional distance on each axis; tetrahedral
interpolation splits the cell into tetrahedra and blends the 4
corners of the one containing the point. A 1D LUT cannot express
any transform that mixes channels (a matrix, a primaries change,
most saturation moves) — the beat-2 hinge.
