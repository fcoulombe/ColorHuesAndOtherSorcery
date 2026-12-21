# Episode 92 — What is Metamerism? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 as the fourth
episode of the Measurement section (Episodes 89–93).

Placement: Episode 92 in the Measurement section, immediately after
Episode 91 (What is Delta E?) and immediately before Episode 93
(What is Gamut Coverage?). Nothing in the narration depends on the
number — references to other episodes are by topic, never by
position: the standard observer is "the measurement episode's"
material, Delta E is named as the previous topic's ruler, and the
series' own Paint episode is the closing callback, reached by
subject.

Continuity: the episode is the failure mode the section has been
assuming away — the Measurement opener fixed one light and one
observer, and Delta E compared colors measured under them. This
episode changes the light, then changes the observer, and watches
matches dissolve. It may assume the LMS and standard-observer
material from early in the series; it does not re-teach color
matching, only leans on it.

Spoken-text rules applied: plain speakable narration, series tone.
"Metamerism" and "metamers" are spoken as words; letter acronyms
are spaced for the TTS voice ("C I E", "L E D"); numbers are
written the way the narrator says them ("nineteen thirty-one").
Narration as drafted: 766 words. Beat headers below are planning
aids for this draft only — they never reach the screen.

Sources the facts rest on: Wikipedia, "Metamerism (color)" (the
factual base per the owner's direction: the definition, illuminant
and observer metameric failure, the CIE metamerism index), traced
to the primaries it stands on: CIE 15:2018, Colorimetry, 4th
edition (metamers defined as spectrally different stimuli with
identical tristimulus values for a specified observer and
illuminant; the special metamerism indices for change of illuminant
and change of observer), and the standard-observer data of the
Measurement episode (Wright and Guild's matches behind the 1931
observer; the 1964 supplementary observer).

## Beat 1 — The Match That Wasn't (clip: beat1.mp4)
"Two fabric swatches leave the dye works as a matched pair. Under the shop's daylight lamp they are the same color — measured the same, delta E of zero, a perfect match. The customer takes them home, walks under the warm light of a hallway bulb, and one swatch is visibly greener than the other. Nothing faded. Nothing changed hands. The match itself was conditional, and the condition expired. The pair are metamers: two colors with different physical spectra — different fingerprints of light, wavelength by wavelength — that produce exactly the same response in the eye and exactly the same three numbers on the measurement sheet. They were never the same color in the physical sense. They were the same answer to one question, asked under one light, by one observer. This episode is about why that can happen at all — it is built into the machinery of vision — and about the two ways such a match falls apart: change the light, or change the eyes."

## Beat 2 — Three Numbers Cannot Hold a Spectrum (clip: beat2.mp4)
"The root of it is arithmetic the series met at the very beginning. A spectrum is a long list: the energy at every wavelength, hundreds of values, endlessly variable. An eye — and every color measurement that imitates one — crushes that list into three numbers. Three cone types, three weighted sums, three tristimulus values. And a crush like that cannot be reversed or made unique: infinitely many different spectra land on the same three sums, the way infinitely many shopping lists can come to the same total. Metamers are those collisions. They are not rare defects; they are the guaranteed by-product of seeing the world in three channels, and color reproduction is built entirely on top of them. A screen never reproduces the spectrum of the sunset it shows you — it cannot. It manufactures a metamer: three lamps, red, green and blue, mixed until their three numbers match the sunset's, and your eye, which only ever reads the three numbers, accepts the forgery completely. Every photograph, every display, every print is a metameric match to its original. The system works — as long as nobody changes the question."

## Beat 3 — Change the Light (clip: beat3.mp4)
"The first way the forgery fails is the swatches. A surface's color is its reflectance curve multiplied by the spectrum of the light falling on it. Two surfaces with different reflectance curves can give the same three numbers under one lamp, because the lamp's spectrum weights the wavelengths in a way that hides their differences. Change the lamp — daylight for tungsten, sunlight for a cheap L E D with gaps in its spectrum — and the weighting changes; the hidden differences are suddenly multiplied by light that is actually there, and the match splits. This is illuminant metamerism, and it is the daily enemy of anyone who matches materials: the paint that matched at the factory, the fabric that matched in the shop. It can be measured before it bites. The C I E defines a special metamerism index: take the pair that matches under the reference light, recompute it under a test light, and report the color difference that appears — the delta E the match was hiding. A low index is a match with margin. A high one is a match on parole. And there is a second condition no index on the box can fix, because it is not in the light. It is in the viewer."

## Beat 4 — Change the Eyes (clip: beat4.mp4)
"No two people carry the same three cone sensitivities. The pigments differ slightly from person to person; the lens yellows with age; the balance of cone types varies. So a pair of spectra tuned to collide in one person's three numbers can miss in another's — observer metamerism. The measurement episode introduced the standard observer, and the whole system measures colors for that fictional person. Your eyes are not him. A match certified perfect for the standard observer can be a visible miss for you, and neither of you is wrong — you are different instruments, and the match was only ever made in one of them. Even the standard disagrees with itself: the two-degree observer of nineteen thirty-one and the ten-degree observer of nineteen sixty-four can score the same pair differently, which is field-size metamerism, the same effect wearing a lab coat. The moral is not that color measurement is broken. It is that every match is a three-way contract — spectrum, light, observer — and it holds only while all three signatures stay on it. The Paint section mixed pigments to match. Now you know what a match is worth, and exactly what can void it."

---

Draft facts, for the record: the definition is Wikipedia,
"Metamerism (color)": "In colorimetry, metamerism is a perceived
matching of colors with different (nonmatching) spectral power
distributions. Colors that match this way are called metamers" —
and CIE 15:2018's form: spectrally different stimuli having the
same tristimulus values in a specified colorimetric system, i.e.
for a specified illuminant and observer. The mechanism in beat 2 is
the article's: each cone type responds to the cumulative energy
across a broad range of wavelengths, so different spectral
combinations produce identical receptor responses and identical
tristimulus values; the set of such spectra for any color is
infinite (the projection from a sampled spectrum — e.g. 81 samples
at 5 nm over 380–780 nm — to three values has a large null space;
the dimensions are bookkeeping here, not spoken). The claim that
reproduction is inherently metameric follows from the same account:
a display's three primaries reproduce tristimulus values, not
spectra. Illuminant metameric failure and observer metameric
failure are the article's named categories; field-size metamerism
is its third named category (2° vs 10° fields sampling different
retinal cone proportions), which the narration ties to the two
standard observers of Episode 89. The CIE special metamerism index
(change in illuminant) is defined in CIE 15:2018 as the color
difference of a pair — matched under the reference illuminant —
computed under a test illuminant (with a parallel special index
for change of observer, using the CIE standard deviate observer);
the narration describes the illuminant index in words and does not
quote threshold values, since the index's reading depends on the
ΔE formula chosen, which CIE 15 asks to be stated. The separate CIE
metamerism index MI used to grade daylight simulators (mean color
difference of a set of eight metameric samples, five visible and
three ultraviolet) is a different instrument from the special index
and is deliberately not conflated with it in the narration; it is
recorded here so production does not merge them. One supporting
detail from the textile literature, not spoken: the reflectance
curves of a metameric pair must cross at least three times. No
disagreement between Wikipedia and CIE 15 was found on anything
the narration states; the narration's "delta E of zero" opening is
the limiting case of a certified match and is framed as such.

Positional corrections (Dec 20, 2026, applying the cross-section
consistency pass): beat 4's "The Paint episode ended the craft
block with pigments mixed to match" is corrected — Episode 74
opens the Paint section and ends no block; the line now reads
"The Paint section mixed pigments to match." Also applied,
from the pass's watch list: beat 4's restatement of Episode 80's
standard-observer facts is trimmed — the appositive "the average
of seventeen people from the nineteen twenties" is removed, so
the sentence leans on Episode 80's introduction of the standard
observer without repeating its figures. The 1931/1964
field-size contrast stays: it is this episode's own teaching
(field-size metamerism), not a restatement. No other teaching
content, facts or hedges were changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 68 to Episode 81; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 81 to Episode 83; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 83 to Episode 92; in-text references updated by topic. No teaching content, facts or hedges changed.
