# Source anchors — What is Gamut Coverage? (Ep93)

Carried from the approved draft's fact record (files/doc-review/ep93-gamut-coverage-script-draft-2026-12-20.md).

Draft facts, for the record: Pointer's gamut is M. R. Pointer,
"The Gamut of Real Surface Colors", Color Research & Application
5(3):145–155, 1980 — a boundary derived from measured real surface
colors (the commonly cited sample base is 4,089 samples; that
count could not be traced to the 1980 paper itself in this pass,
so the narration says "thousands of samples" and the exact count is
flagged here as unverified rather than spoken). The coverage
figures are TFTCentral's (Kid Jansen, "The Pointer's Gamut — The
Coverage of Real Surface Colors by RGB Color Spaces and Wide
Gamut Displays", updated February 19, 2014), computed with a
program that calculates the coverage of Pointer's gamut by an RGB
space in both the CIE 1931 xy and CIE 1976 u'v' diagrams. In xy:
sRGB covers 69.4% of Pointer's gamut; DCI-P3 covers 86.9%;
Rec. 2020 covers 99.9%. In u'v': DCI-P3 covers 85.5% and Rec. 2020
99.7% — the narration's diagram-dependence example uses the DCI-P3
pair (86.9 xy vs 85.5 u'v'), both from the same study. These are
the figures and the attribution (TFTCentral, CIE 1931 xy) the
series' DCI-P3 episode already used, and the draft keeps them
identical; Wikipedia's "DCI-P3" article quotes the same pair
(69.4% / 86.9%) citing the same study, and adds that DCI-P3 covers
53.6% of the full CIE 1931 chromaticity diagram — a figure the
narration does not use, recorded here for production. FLAGGED
DISAGREEMENT: an independent open-source library (colour-science)
recomputed Pointer's gamut coverage with a three-dimensional Monte
Carlo method and obtained materially different values (sRGB 82.07%,
DCI-P3 88.30%, Rec. 2020 99.93%) against TFTCentral's (69.4%,
86.9%, 99.9%), a discrepancy its maintainers attribute to method —
TFTCentral's figures are two-dimensional chromaticity-diagram
areas, the library's are volume-based estimates. The narration
follows TFTCentral (the series' established source, and the
figures are explicitly framed in the narration as xy-diagram
calculations), and the disagreement is itself beat 3's area-versus-
volume point; it is flagged here rather than resolved. Display
P3's gamut being roughly 25% larger in area and 50% larger in
volume than sRGB (Wikipedia, "DCI-P3", citing its sources) is
further evidence of the area/volume divergence and is recorded
here, not spoken. The coverage-versus-overlap distinction in beat 3
is the standard one in the gamut literature (a device gamut may
cover a reference while extending outside it; "coverage" counts
only the reference's share enclosed) and is stated at that level.
The closing beat's series callback ("Color is complicated") is the
series' own framing from its first episode's title, used as a
sign-off, not a factual claim.
