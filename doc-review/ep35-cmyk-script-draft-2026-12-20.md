# Episode 84 — What is CMYK? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as part of the Paint section expansion (plan:
paint-section-plan-2026-12-20.md, decision N, Dec 20, 2026).

Placement: Episode 84, second episode of the Paint section
(Episodes 83–88), following the produced opener "How does paint
work?" (Episode 83) and preceding "What is the Difference
Between Ink and Paint?" (Episode 85).

Continuity — how this episode avoids repeating what the series
already taught: Episode 2, "What is a Color Model?", named
C M Y K as one of the color models, a subtractive system beside
additive R G B; this episode never re-explains what a color
model is. Episode 83, the section opener, taught the subtractive
mechanism itself — layers of absorbing media multiplying, the
three filters and the bands each one absorbs, and black ink's
reasons in one compressed beat ("costly, and muddy"). This
episode takes C M Y K out of the model chart and into the print
shop: it is the print pipeline deepening. What is new here is
everything Episode 83 had no room for — halftoning, rich black,
under color removal and gray component replacement, the
photographic counterexample, and the conversion problem. Black's
reasons return in beat 3 only in their industrial form (drying,
registration, separations), not as a repeat of the opener's list.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("C M Y K",
"I C C"). Numbers are written the way the narrator says them
("eighteen nineties", "twenty percent"). Narration as drafted:
774 words, ≈5:12 at the series' measured pace. Beat headers
below are planning aids for this draft only — they never reach
the screen.

Factual base (per the owner's standing direction): the Wikipedia
article "CMYK color model" (fetched Dec 20, 2026) as the base,
with "Subtractive color" for the process-color history of the
K plate, and "Primary color" for the CMYK standards bodies. The
load-bearing claims are traced in the Draft facts; no claim in
the narration rests on an untraced source.

## Beat 1 — Four Inks on White Paper (clip: beat1.mp4)
"The section opener gave you paint as a filter: a layer that takes light away. Printing is that idea, industrialized. C M Y K is the subtractive model turned into a production process — four inks, cyan, magenta, yellow and black, laid onto white paper one pass at a time, each pass printing only where its color belongs. The paper does half the work: white is not an ink, it is the starting light, and every ink on the sheet is there to remove part of it. The process is older than the acronym. Four-color printing was working in the eighteen nineties, in newspaper illustrations and comic strips, and the arrangement has barely changed since: separate the picture into four single-color images, print them in register, and let the reader's eye reassemble the whole. Everything else in this episode is what a century of running that process taught the printers."

## Beat 2 — Dots, Not Washes (clip: beat2.mp4)
"A press cannot lay down a little ink. At any given spot it prints a dot, or it prints nothing — the ink itself only comes in full strength. So how does a full-strength ink make a pale pink? By covering less of the paper. Halftoning breaks the picture into tiny dots and varies their size: twenty percent coverage of magenta over white paper reads, from any normal distance, as pink. Without it, four inks could make only a handful of flat colors — cyan, magenta, yellow, their pairwise overlaps red, green and blue, white, and a near-black. With it, dot size becomes a continuous dial for every ink at once. Look closer, under magnification, and the illusion dissolves into rosettes: neat patterns of cyan, magenta, yellow and black dots, some overlapping and mixing subtractively, some sitting side by side so the light they reflect blends in the eye. A printed photograph is both kinds of mixing at once, printed in dots and finished by your visual system."

## Beat 3 — Why Black Gets Its Own Plate (clip: beat3.mp4)
"In theory, cyan, magenta and yellow together should reach black. In the pressroom they reach a dark, muddy brown — real inks are imperfect filters, and each one leaks a little of the light it should absorb. The opener called a built black costly and muddy; the press adds three more charges. Three inks stacked wet on wet soak the paper, slow the drying, and can warp or tear the sheet. Fine black text printed in three colors blurs the moment the passes drift a hair out of register. And paying for three colored inks to do one ink's job is waste. So black — the K, from the key plate — carries the darks and the detail on its own. Printers still keep both options and choose per picture: a shadow area printed with black over a bed of the three colors, called rich black, goes deeper than black ink alone, while techniques with names like under color removal and gray component replacement decide, region by region, how much of a gray should be built from the three colors and how much swapped for black — and under color addition runs the same dial in reverse, putting color back beneath a black where the picture wants the richness. And the K plate is a printing answer, not a law of color: photographic processes, whose C M Y dyes are far more transparent, manage without one."

## Beat 4 — The Conversion That Loses Colors (clip: beat4.mp4)
"Which raises the problem everyone meets the first time a screen design goes to press. R G B and C M Y K do not cover the same territory. Each model is device-dependent — its numbers mean whatever a particular screen emits or a particular press lays down — so there is no universal formula that converts between them. A conversion is a negotiation, run by color management software through I C C profiles: measured descriptions of the source device and the destination press, plus a chosen strategy for the colors that cannot make the trip. Because some cannot. A saturated screen green or a deep electric blue may simply have no equivalent in ink on paper; the conversion must clip it or slide it to the nearest printable neighbor, and different strategies make visibly different choices. The industry even publishes shared definitions of its four inks — standards bodies issue colorimetric C M Y K standards, so one shop's separation can be another shop's match. Printers who need more colors cheat the model itself — extended-gamut systems add orange and green inks to the four, widening the territory. The lesson the press learned early, and screens learned later, is the same one this series keeps meeting: a color you can name is not always a color you can make."

---

Draft facts, for the record: Wikipedia base — "CMYK color
model" (the subtractive printing model and the process itself;
the four inks; halftoning/screening; the CMY comparison and the
K plate's reasons; rich black; under color removal, under color
addition and gray component replacement as the techniques that
set the black level; RGB comparison and gamut mismatch;
conversion as device-dependent, requiring ICC profiles, with
dot gain and Neugebauer primaries among the factors; extended
gamut systems such as CMYKOG Hexachrome; the process first
implemented in the 1890s for color newspaper illustrations and
comic strips). Anchors for the load-bearing claims:

- "CMYK color model", lead and § Comparison to CMY: in
  subtractive models inks reduce the light reflected from a
  white or light background; white is the color of the
  substrate; the addition of black ink reduces ink consumption
  and produces more consistent dark tones; combining 100% C, M
  and Y produces a dark but imperfect black; the key plate
  provides outlines and text with higher precision; black ink
  reduces drying time and prevents paper distortion or tearing;
  black is more cost-effective than three colored inks. Beat 1's
  "white is the starting light" and beat 3's charges are these
  claims in the series' voice.
- "CMYK color model", § Halftoning (citing Kang, *Digital Color
  Halftoning*, SPIE 1999, and Hibit 2022): halftoning produces
  continuous tones by varying the size and spacing of small ink
  dots; 20% coverage of magenta produces a pink tone; without
  halftoning, CMYK inks would produce only eight colors (three
  primaries, three secondaries, white, black). Beat 2's dial and
  its "handful of flat colors" are this section; the eight are
  counted off in prose rather than listed, to keep the beat
  speakable.
- "Primary color", § Subtractive models (citing Waller &
  Wyszecki line of sources in that article): the overlapping
  ink layers mix subtractively while the light reflected from
  the rosettes and the white paper between them mixes in a
  partitive (additive) way — beat 2's closing sentence, "both
  kinds of mixing at once," is this claim.
- "CMYK color model", § Comparison to CMY: "A dark area printed
  with CMY and then overlaid with black is referred to as rich
  black" (citing Hodges, *The Guild Handbook of Scientific
  Illustration*, 2003); UCR/UCA/GCR "determine the amount of
  black ink relative to other inks" (citing Kipphan, *Handbook
  of Print Media*, 2001). Beat 3 names rich black, under color
  removal and gray component replacement, and — in one clause —
  under color addition as the same dial run in reverse.
- "Subtractive color", § CMY and CMYK: the black ink serves to
  cover unwanted tints from the imperfect transparency of
  commercially practical CMY inks, to improve sharpness degraded
  by imperfect registration, and to reduce consumption of the
  more expensive color inks; and the photographic counterexample
  — "Purely photographic color processes almost never include a
  K component, because in all common processes the CMY dyes used
  are much more perfectly transparent" and registration errors
  are absent. Beat 3's final sentence is this passage.
- "CMYK color model", § Conversion and § Comparison with RGB
  displays (citing Sharma, *Digital Color Imaging Handbook*,
  2003; Stone, *A Field Guide to Digital Color*, 2003; Wyszecki
  & Stiles, *Color Science*, 2000): RGB and CMYK are
  device-dependent, no universal formula converts between them,
  color management systems using ICC profiles are required, and
  each model has a distinct gamut — "colors visible on one may
  not be reproducible on the other." Beat 4 is this material;
  the "clip it or slide it" phrasing is the rendering-intent
  choice (clipping vs. relative shift) described without the
  intent names, which production may add as on-screen labels.
- "CMYK color model", § Other printer color models: extended
  gamut systems (e.g., CMYKOG Hexachrome) increase the range of
  reproducible colors beyond standard CMYK — beat 4's orange
  and green inks.
- "Primary color", § Subtractive models: "Organizations such
  as Fogra, European Color Initiative and SWOP publish
  colorimetric CMYK standards for the printing industry" —
  beat 4's standards-bodies sentence (the bodies are named
  generically in the narration; the names are recorded here for
  the on-screen treatment).

Disagreements and loose ends, flagged rather than resolved:
(1) **What K stands for.** The base article glosses K as "the
*key* plate" and gives the precision-of-outlines reason for the
name's survival; a common folk account says K was chosen to
avoid confusion with blue in RGB. The narration follows the
article ("from the key plate") and does not mention the folk
account. (2) **Episode 83's absorption bands are not repeated.**
The opener's beat 6 assigns cyan a reflected band of roughly
490–520 nm and yellow an absorbed band around 575–585 nm; those
figures are the produced episode's own and are not re-derived
here — this draft deliberately speaks of the filters only by
the channel each absorbs, so the two episodes cannot contradict
each other on numbers. (3) **Dot gain and Neugebauer primaries**
are named in the base article's conversion section as conversion
factors; the narration omits both terms (they belong to a
printing-technology depth this episode does not open) and they
are recorded here for production. (4) **The 1890s date** is the
base article's ("first implemented in the 1890s for color
newspaper illustrations and comic strips"), stated in the
narration as the article states it; three-color printing
experiments predate it (the article's own gallery shows a 1902
three-color process), and the narration's "four-color printing
was working in the eighteen nineties" keeps to the article's
claim without backdating the experiments.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 60 to Episode 73; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 73 to Episode 75; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 75 to Episode 84; in-text references updated by topic. No teaching content, facts or hedges changed.
