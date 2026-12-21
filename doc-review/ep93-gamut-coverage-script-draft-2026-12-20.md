# Episode 93 — What is Gamut Coverage? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 as the
closing episode of the Measurement section in the 108-episode
series order.

Placement: Episode 93, last episode of the Measurement section,
immediately after Episode 92 (What is Metamerism?) and immediately
before Episode 94 (What is Point Sampling?), which opens the
Filtering section.
Nothing in the narration depends on the number — references to other
episodes are by topic, never by position: the DCI-P3 episode is the
standing callback ("the DCI-P3 episode quoted two percentages"),
and the closing beat widens to the whole series by subject, not by
count.

Continuity: the episode pays off a debt from early in the series —
the DCI-P3 episode quoted gamut coverage percentages (sRGB covering
69.4% and DCI-P3 86.9% of Pointer's gamut) without ever saying what
a coverage percentage measures. This episode defines the term,
separates its three meanings (area, volume, coverage vs overlap),
and returns to those exact figures with the paperwork attached. It
assumes the chromaticity diagram from the color space episodes and
the measurement discipline of Episode 89.

Spoken-text rules applied: plain speakable narration, series tone.
Numbers are written the way the narrator says them ("sixty-nine
point four percent", "nineteen eighty"); letter acronyms are spaced
for the TTS voice ("C I E"). The Pointer's gamut figures are the
series' established ones — sRGB 69.4%, DCI-P3 86.9% of Pointer's
gamut, from TFTCentral's CIE 1931 xy calculations, the attribution
the DCI-P3 episode used — and are spoken exactly so. Narration as
drafted: 801 words. Beat headers below are planning aids for this
draft only — they never reach the screen.

Sources the facts rest on: Wikipedia, "Gamut" and "DCI-P3" (the
factual base per the owner's direction: the gamut concept and the
Pointer's gamut coverage figures as the wider world quotes them),
traced to the primaries: M. R. Pointer, "The Gamut of Real Surface
Colors", Color Research & Application 5(3), 1980 (the dataset and
the gamut itself); and the TFTCentral study, "The Pointer's Gamut —
The Coverage of Real Surface Colors by RGB Color Spaces and Wide
Gamut Displays" (Kid Jansen, 2014), whose program computed the
coverage of Pointer's gamut by each RGB space in the CIE 1931 xy
and CIE 1976 u'v' diagrams — the source of the series' figures.

## Beat 1 — The Percentage on the Box (clip: beat1.mp4)
"A display box says: one hundred percent D C I P three. It sounds like a measurement — a perfect score, one hundred out of one hundred — and it is printed with the confidence of a benchmark. But one hundred percent of what, measured how, and compared against which shape? Gamut coverage is the last measurement in this section, and it is the one most often quoted with the least paperwork attached. A gamut, from the earlier episodes, is the full set of colors a device can produce: on the chromaticity diagram, the triangle whose corners are its red, green and blue primaries. Coverage asks how much of some reference shape that triangle takes in. The reference might be another standard's triangle. It might be the set of colors that actually occur on real surfaces. The answer is a percentage — but as this episode will show, the percentage changes with the diagram you draw it on, with whether you count flat area or three-dimensional volume, and with a quiet confusion between covering a shape and overlapping it. The number on the box is not a lie. It is a summary with the conditions stripped off — and this section exists to put conditions back on."

## Beat 2 — Pointer's Gamut: The Colors That Actually Exist (clip: beat2.mp4)
"The most honest reference shape is not another triangle. In nineteen eighty, Michael Pointer measured the colors of real surfaces — thousands of samples of paint, fabric, skin, foliage, the manufactured and natural world — and plotted the boundary of everything that actually showed up. The result, Pointer's gamut, is not a triangle. It is an irregular blob, wide in the cyans and greens, pinched in the deep reds, because the physical world is not obliged to be triangular. Against that shape, the familiar triangles score like this — calculated in the C I E nineteen thirty-one x y diagram, in the study by T F T Central that this series has used before: s R G B covers sixty-nine point four percent of Pointer's gamut. D C I P three covers eighty-six point nine percent. And Rec. twenty twenty, the widest triangle in the series, covers ninety-nine point nine — nearly every surface color there is. Read them again with the reference named and they become real information: a quarter of the colors the physical world produces sit outside s R G B, not because they are exotic, but because the triangle is small. That is what a coverage figure is for. Now for the three ways it can mislead."

## Beat 3 — Area, Volume, and the Diagram You Choose (clip: beat3.mp4)
"First: the flat diagram lies by omission. The x y chart shows chromaticity only — color with the brightness stripped out. A gamut is really a three-dimensional solid, growing and shrinking with lightness, and two displays with identical triangles can enclose very different volumes. Count volume instead of area and the ranking of real products can shuffle. Second: the diagram itself is not neutral. The x y chart famously stretches the greens and crushes the blues, so an area measured there weights colors unevenly; redraw the same triangles in the more even u prime v prime diagram and every percentage moves — D C I P three's coverage of Pointer's gamut reads eighty-six point nine percent in x y, and eighty-five point five in u prime v prime. Same display, same reference, two honest numbers, differing by the map projection. Third — and this is the one on the box — coverage is not overlap. A triangle can cover ninety percent of a reference gamut while bulging outside it elsewhere, spending colors the reference never asked for; and a claim of one hundred percent coverage says nothing about how much extra territory the triangle carries beyond the reference's edge. Coverage counts what is inside. It is silent about what is outside."

## Beat 4 — Reading the Claim Like a Measurement (clip: beat4.mp4)
"So read 'one hundred percent D C I P three' the way the measurement episode taught: as a claim with paperwork, most of it missing. One hundred percent of the P three triangle's area, in the x y diagram, by the manufacturer's own test — a claim about a triangle, not about the colors of the world; against Pointer's real surfaces, that same perfect score is eighty-six point nine. None of this makes gamut coverage useless. It makes it conditional, like every measurement in this section: a delta E under one light, a P S N R on one picture, a match for one observer. The honest version of the number always travels with its reference, its diagram and its method — and a seller who prints the percentage without them is asking you to trust a summary whose conditions you cannot check. That is where this series leaves measurement: not with better numbers, but with the habit of asking what was measured, in what space, under whose light, for whose eyes. Color is complicated. Measured carefully — and read suspiciously — it is at least honestly complicated."

---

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

Positional corrections (Dec 20, 2026, applying the cross-section
consistency pass): the header and placement note no longer call
this episode the last "of the series" — it is the last of the
Measurement section only; Filtering (Episodes 85–89) follows,
with Anti-Aliasing, Convolution and Light after it. Beat 1's
"the last measurement in this series" now reads "in this
section". Beat 4's "That is where this series leaves measurement"
is unchanged — it closes the subject, not the series. No
teaching content, facts or hedges were changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 69 to Episode 82; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 82 to Episode 84; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 84 to Episode 93; in-text references updated by topic. No teaching content, facts or hedges changed.
