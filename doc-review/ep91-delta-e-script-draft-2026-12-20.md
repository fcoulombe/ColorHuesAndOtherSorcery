# Episode 91 — What is Delta E? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 as the third
episode of the Measurement section (Episodes 89–93).

Placement: Episode 91 in the Measurement section, immediately after
Episode 90 (What is PSNR?) and immediately before Episode 92 (What
is Metamerism?). Nothing in the narration depends on the number —
references to other episodes are by topic, never by position: the
CIELAB material is "the color space episodes", the HDR range is
"the HDR episodes", and the closing hands off to metamerism by
subject.

Continuity: PSNR ended by asking how different two colors look;
this episode is that question, with its fifty-year paper trail. It
may assume CIELAB exists (built early in the series) and that the
viewer has met ICtCp's name in the HDR block — ΔE ITP is presented
as the HDR episodes' color space getting its difference metric,
without re-teaching ICtCp itself.

Spoken-text rules applied: plain speakable narration, series tone.
Delta E is spoken "delta E" throughout; the formulas' names are
spoken in full ("C I E seventy-six", "C I E ninety-four",
"C I E D E two thousand", "delta E I T P"). Letter acronyms are
spaced for the TTS voice ("C I E", "I T U"). Numbers are written
the way the narrator says them ("nineteen seventy-six", "two point
three", "seven hundred and twenty"). The mathematics — weightings,
correction terms, the 720 scaling — is described in words in the
narration and stated precisely only in the draft facts. Narration
as drafted: 767 words. Beat headers below are planning aids for
this draft only — they never reach the screen.

Sources the facts rest on: Wikipedia, "Color difference" (the
factual base per the owner's direction: the CIE76, CIE94 and
CIEDE2000 definitions, the ΔE ITP section, and the just-noticeable
difference discussion), traced to the primaries it cites: CIE
Publication 142-2001, "Improvement to Industrial Color-Difference
Evaluation" (the document that defines CIEDE2000); Luo, Cui and
Rigg, "The development of the CIE 2000 color-difference formula:
CIEDE2000", Color Research & Application 26(5), 2001; Mahy, Van
Eycken and Oosterlinck, "Evaluation of uniform color spaces
developed after the adoption of CIELAB and CIELUV", Color Research
& Application 19(2), 1994 (the source of the 2.3 figure); Sharma,
Wu and Dalal, Color Research & Application 30(1), 2005 (the
implementation notes and test data); and Recommendation ITU-R
BT.2124-0 (January 2019), "Objective metric for the assessment of
the potential visibility of color differences in television" (the
ΔE ITP definition itself).

## Beat 1 — A Ruler for Color Difference (clip: beat1.mp4)
"Two paints leave a factory. One is the standard; the other is supposed to match it. The customer asks the oldest question in color manufacturing: how different are they? Not different in wavelength, not different in recipe — different to look at. Delta E is the family's answer: a single number meant to be the size of a color difference as a person sees it. The letter E is from the German Empfindung — sensation — and the ambition is written into the name. Every delta E formula is designed around one anchor: a value of one should be a just-noticeable difference, the smallest gap a viewer can catch. Below one, a match. A few units, a visible miss. The formulas disagree about everything else — and there are four of them in this story, each built because the one before it measured some colors wrong. They all live downstream of the same idea from the color space episodes: build a space where equal distances mean equal differences, then measure the distance. The whole history of delta E is the history of that space refusing to cooperate."

## Beat 2 — 1976: The Straight Line (clip: beat2.mp4)
"The first attempt is pure geometry. C I E seventy-six, from nineteen seventy-six, takes the two colors' positions in the Lab space — lightness, and the two opponent axes — and measures the straight-line distance between them. Three differences, squared, added, square-rooted. It could not be simpler, and it rests entirely on Lab's promise that its distances are perceptually even. They are not. Lab stretches some regions and squeezes others: a distance of three units among saturated yellows can be nearly invisible, while the same distance among dull greys shouts, and blues are miscounted worst of all. Even the anchor slipped. The formulas were designed so one unit meant just-noticeable — but when Mahy and colleagues re-measured the nineteen seventy-six formula against real discrimination data in nineteen ninety-four, its just-noticeable difference came out nearer two point three. The ruler's first mark was in the wrong place, and the marks were unevenly spaced besides. Industry did not abandon it — it patched it. Twice."

## Beat 3 — 1994 and 2000: Teaching the Ruler Where It Stands (clip: beat3.mp4)
"C I E ninety-four keeps the same space and nearly the same distance, but stops treating every difference alike. It splits the gap into lightness, chroma — how saturated — and hue, and divides each by a weight that grows where the eye is forgiving. A chroma difference between two already-vivid colors counts for less than the same difference between two greys, because that is how discrimination actually behaves. It even ships with two sets of weights: one for the graphic arts, one for textiles, an admission that the viewing job changes the ruler. Then, in two thousand and one, C I E D E two thousand rebuilt the formula around the failure data: five corrections, including separate weights for lightness, chroma and hue, a fix that re-stretches the scale for near-neutral colors, and a special rotation term for the blue region, where every earlier formula had overestimated differences worst. It is no longer a distance in any honest geometric sense — it is a fitted instrument, twenty-some steps of arithmetic tuned until its answers matched thousands of human judgements. And it worked: it is still the reference formula today. But its world is the world of paint chips and print — samples near a hundred candelas per square metre, in ordinary light. The series has been somewhere brighter."

## Beat 4 — ΔE ITP: The Difference Metric Goes HDR (clip: beat4.mp4)
"C I E D E two thousand was never verified below one candela per square metre, and not above a hundred — and it miscounts even ordinary blue at television brightness. High dynamic range lives at a thousand candelas and beyond, in the wide gamuts of the HDR episodes, so in two thousand and nineteen the television world built its own: delta E I T P, Recommendation B T twenty-one twenty-four from the I T U. It abandons Lab entirely. The two colors are converted into I C t C p — the HDR color space built on the P Q curve — rescaled into its I T P form, and the distance is taken there, multiplied by seven hundred and twenty so that, once again, a value of one lands on a just-noticeable difference, under the most critical viewing the standard can define. Same ambition as nineteen seventy-six, new continent: one number, anchored at the edge of visibility, now stretched across the full HDR range. Every formula in this story, though, shares one silent assumption — that the two colors were measured under one light, for one observer. The next episode is about what happens when the light, or the eyes, change: when two colors measure identical, and still are not the same."

---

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

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 67 to Episode 80; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 80 to Episode 82; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 82 to Episode 91; in-text references updated by topic. No teaching content, facts or hedges changed.
