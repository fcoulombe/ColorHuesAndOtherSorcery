# Source anchors — What is Delta E? (Ep91)

Carried from the approved draft's fact record (files/doc-review/ep91-delta-e-script-draft-2026-12-20.md).

Draft facts, for the record: the family's design anchor is
Wikipedia, "Color difference": "All ΔE formulae are originally
designed to have the difference of 1.0 stand for a JND" — and the
same article records the revision the narration uses: the CIE76
just-noticeable difference was re-evaluated to approximately 2.3
(Mahy, Van Eycken and Oosterlinck, Color Research & Application
19(2):105–121, 1994; the figure is also carried by Sharma and
Trussell 1997). The narration attributes the 2.3 to the 1976
formula only; it must not be carried over to CIEDE2000, whose
working threshold stays near 1 — a distinction the sources insist
on and the draft facts repeat. CIE76 is the Euclidean distance in
CIELAB (ΔE*ab), published with CIELAB in 1976. CIE94 (1994) divides
the lightness, chroma and hue differences by weighting functions
(SL = 1, SC = 1 + 0.045 C, SH = 1 + 0.015 C in the graphic-arts
parameter set) with parametric factors kL = 1 for graphic arts and
kL = 2 for textiles — the narration's "two sets of weights… graphic
arts… textiles". CIEDE2000 is defined by CIE Publication 142-2001
and Luo, Cui and Rigg (Color Research & Application 26(5):340–350,
2001): five correction features over CIE94 — the a*-axis
near-neutral adjustment (the G factor), lightness, chroma and hue
weighting functions, and the rotation term RT acting in the blue
region (hue angles near 275°); Sharma, Wu and Dalal (2005) supply
the canonical implementation notes and the 34-pair test data. The
narration's "twenty-some steps of arithmetic" is a characterisation
of the full computation's length, not a counted constant. The
CIEDE2000 range limits in beat 4 are Wikipedia's "Color difference"
ΔE ITP section, verbatim in substance: "CIEDE2000 is not reliable
below 1 cd/m2 and has not been verified above 100 cd/m2; in
addition, even in BT.709 blue primary CIEDE2000 is underpredicting
the error." ΔE ITP is Recommendation ITU-R BT.2124-0 (01/2019):
ΔEITP = 720 × the Euclidean distance in ITP coordinates, where
I = I, T = 0.5 Ct, P = Cp from display-referred ICtCp, "scaled so
that a value of 1 indicates the potential of a just noticeable
color difference" (Wikipedia; the Recommendation's own framing is
"the potential visibility" under the most critical adaptation state,
and BT.2124 itself notes the metric can overpredict in less critical
conditions — the narration's "under the most critical viewing the
standard can define" follows the Recommendation, not the looser
retellings). One genuine tension is flagged, not resolved: the
anchor "1 = one JND" is a design convention every generation
re-asserts, while the measured CIE76 threshold is 2.3 — the
narration presents both numbers in their own beats rather than
smoothing them into one claim. Etymology: ΔE's E is from the German
"Empfindung" (sensation), as the color-difference literature
records; stated once in beat 1 at that level.
