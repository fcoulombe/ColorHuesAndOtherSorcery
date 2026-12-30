# What is Mitchell Filtering? — script (Ep102, Filtering)

Four beats, 546 narration words (counted from panels.py NARR,
Dec 26, 2026, before recording). Claim audit:
files/doc-review/ep102-mitchell-claim-audit-2026-12-26.md
(17 claims checked against Mitchell & Netravali 1988, the pbrt
source, the ffmpeg and ImageMagick docs, and measurements on this
episode's own plates).

## Beat 1 — Rebuilding the Picture

Every filter in this section lives inside the texture unit, at
hardware speed. But images also get rebuilt off that path —
enlarged for a print, shrunk for a thumbnail, reconstructed inside
a renderer — and the question returns: given the samples, what is
the picture between them? Reconstruction answers with a weighted
sum: each nearby sample votes on the new pixel, its weight falling
as its distance grows. That curve of weights is the filter.
Bilinear's tent is the simplest curve of all — straight lines down
to zero, one sample away — and the straight lines are its
softness: a tent can only round an edge off. In nineteen
eighty-eight, Don Mitchell and Arun Netravali asked what the best
such curve could be, if it were a cubic — and came back not with one answer, but with a family.

## Beat 2 — Two Knobs

The family is every symmetric cubic curve that meets four demands.
It is smooth — value and slope unbroken. It reaches zero exactly
two samples out, so each new pixel reads a four-by-four
neighborhood. And it rebuilds a flat field flat: constant samples
in, the same constant out. Those demands fix all but two of the
eight numbers, and the survivors are the knobs: B and C. Turn B to
one and C to zero: the cubic B-spline — plump, positive
everywhere, gentle. Set B to zero and C to a half, and it is the
Catmull-Rom spline — passing through every sample it rebuilds
from, dipping below zero on each side. And with both knobs at one
third sits the paper's famous setting: the Mitchell filter.

## Beat 3 — Blur or Ring

The knobs trade the two ways a reconstruction can fail. Toward the
B-spline, the curve stays positive — nothing can overshoot — and
nothing stays sharp: on this ivy wall, shrunk to a third, it keeps
barely a fifth of the fine detail. Toward Catmull-Rom, the lobes
deepen, the edge tightens — and the reconstruction dips below the
darkest sample beside the edge: ringing. Mitchell and Netravali
mapped the plane by showing reconstructions to nine expert
observers, until it sorted itself: blur in one region, ringing in
another. One line across the map earned their recommendation — B
plus twice C equals one — where the fit converges quadratically.
Both famous filters sit on that line, and so does the compromise:
at one third, one third, the lobes run half as deep as
Catmull-Rom's, the edge stays as tight as bilinear's, and on this
rooftop edge nothing rings at all.

## Beat 4 — Where It Lives

The family never left. In the renderer pbrt it is a built-in
reconstruction filter, and its parameters default to exactly one
third and one third. The bicubic in ffmpeg's scaler is this family
with the knobs showing: its two parameters are B and C. And
enlarge a photograph in ImageMagick without choosing a filter, and
Mitchell is the filter it reaches for. What it never became is a
texture setting — the texture path still runs its five hardware
filters — and it reads sixteen samples a pixel, against bilinear's
four. There is a rival, though: a filter built not from a cubic at
all, but from the one theoretically perfect curve, cut down to
size. That is the next episode.
