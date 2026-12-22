# Episode 30 — What is Display Calibration? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as the closing episode of the Displays and Projectors
section, commissioned the same evening the section was
expanded (decisions R and S, Dec 20, 2026).

Placement: Episode 30, closing the Screens
section (Episodes 22–30): Display Fundamentals (22), the
Screens survey (23), the C R T episode (24), L C D and
Mini L E D (25), Q L E D (26), O L E D (27), Plasma (28) and
Micro L E D (29) precede it. The Projectors section
(Episodes 31–34) follows, and the Light and Perception section
opens at Episode 35. Every technology in the
section describes a way of making light; this episode is
what you DO with any of them: make it tell the truth, and
prove it did.

What survives from earlier episodes: nothing verbatim. The
section's own facts are gathered, not repeated: the contrast
ratio and the no-free-lunch trade from Display Fundamentals
(Episode 22), the white-brightness lesson from 3 L C D
(Episode 33), the narrow emission spectra from Q L E D and
O L E D (Episodes 26–27), and the brightness limiter from
O L E D (Episode 27) are each recalled in a clause at most.
The lookup table is recalled from Episode 9 by topic, not
re-taught.

Continuity: this episode teaches a practice, not a device.
The calibration / profiling distinction is its spine:
calibration changes the display's behavior to reach a chosen
state; profiling describes the behavior that results. The
I C C profile is NAME-CHECKED ONLY — what a profile is and
how color management spends it belongs to the I C C Profiles
episode in Color in Software, and nothing of its mechanics
is taught here. Delta E is likewise NAMED ONLY, as the score
verification reads, with a one-line forward handoff to its
own episode in the Measurement section; no Delta E math, no
thresholds. White point, gamuts and the P Q curve are
backward references to material the series has already
taught (Fundamentals, S D R and H D R blocks). It
front-runs nothing from Cameras (Episode 52 onward):
no capture, no exposure, no print proofing workflow.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("I C C",
"L U T", "P Q", "H D R", "O L E D", "L C D", "D L P");
illuminants and standards are spoken as "D sixty-five",
"B T eighteen eighty-six", "Rec. seven oh nine" and
"D C I P three", following the series' established forms.
Numbers are written the way the narrator says them ("a
hundred candelas per square meter"). Narration as drafted:
804 words, ≈5:25 at the series' measured pace. Beat headers
below are planning aids for this draft only — they never
reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Color calibration" (fetched Dec 20,
2026) as the base — its Display section carries the monitor
material (the standalone "Computer monitor calibration"
title named in the commission did not resolve as its own
article in this pass; see the Draft facts) — with the
calibration-versus-characterization distinction governed by
Graeme Gill's "Calibration vs. Characterization" (the
ArgyllCMS note Wikipedia itself cites for it), the
colorimeter-correction practice governed by the DisplayCAL
/ ArgyllCMS documentation, the tone-curve targets governed
by I T U-R B T eighteen eighty-six (the reference E O T F
for Rec. seven oh nine) and S M P T E S T twenty eighty-four
(P Q), and the D sixty-five figures by the C I E illuminant
record. Where the sources disagree, the Draft facts flag it
rather than silently resolving it.

## Beat 1 — Calibration Changes the Display; a Profile Describes It (clip: beat1.mp4)
"Twelve episodes of displays, and every technology in them shares one quiet flaw: no two units come off the line alike, and none is exactly right. One panel's white leans warm; the next leans cool. Midtones sit a little dark, one primary overshoots, and the tube, the mirrors, the panels, the dots and the diodes drift as they age. The numbers on the box describe the technology. They do not describe your unit, in your room, today. Calibration is the fix, and the word has a precise meaning: adjusting the display until its output matches a chosen target — then measuring again, to prove it did. Its partner is profiling: measuring what the display does, and writing that behavior down in a file called an I C C profile, so software can translate for it. Calibration changes the display. A profile describes it. Confuse the two, and you get the commonest failure in the subject: a perfect description of a display never set right. The profile gets its own episode later in the series. This one is about the setting — and the proving."

## Beat 2 — Pick the Target Before You Touch Anything (clip: beat2.mp4)
"A target is three choices and a brightness. First, the white point: D sixty-five, the anchor every neutral hangs from — the white the series has assumed since its color space episodes. Second, the tone curve, the E O T F: how code values become light. For most screens that is the s R G B curve, a close kin to gamma two point two; for broadcast it is B T eighteen eighty-six; for H D R it is P Q — and P Q is absolute, written in candelas, not relative to your panel. Third, the gamut: s R G B for the web, Rec. seven oh nine for television, D C I P three for cinema and H D R. And the brightness: about a hundred candelas per square meter for work in a dim room, more in a bright one. The target belongs to the work, not to taste. Then the first pass costs nothing: the display's own controls. Brightness sets the black level, contrast sets the white level, and the color controls walk the white point toward the target. Get those close by hand first: every correction software can skip is precision it keeps for later."

## Beat 3 — Two Ways to Measure Light (clip: beat3.mp4)
"None of this can be judged by eye, so calibration needs a meter, and meters come in two kinds. A colorimeter reads the light through three filters, shaped to imitate the eye's own three responses. It never learns the spectrum; it learns three sums. That makes it fast, cheap, and strong in near darkness — exactly where displays are hardest to judge. But its filters were tuned on assumptions about what display light looks like. Show it the narrow spikes of a quantum dot or an O L E D primary — the spectra of episodes just past — and its sums can land wrong while it reports total confidence. The repair is a correction: a measured spectrum of that display family, used to retune the colorimeter's math. The second kind of meter makes that measurement. A spectrophotometer splits light into thin wavelength slices and reports the spectrum itself: slower, pricier, and the reference the first kind gets corrected against. A careful shop even corrects its own colorimeter against one, on its own panel. And both kinds age. Filters fade, references drift — so the meter gets checked, or its readings become the error."

## Beat 4 — Measure, Correct, Measure Again (clip: beat4.mp4)
"Target chosen, meter trusted, the loop is simple: show a patch of known color, measure what the display made, nudge, repeat — hundreds of patches, until the error is small. Software runs that loop and stores the outcome two ways: a profile that describes the display as calibrated, and a correction in a lookup table — in the graphics card's table, where it costs precision on the way through, or, better, inside the display: a three D L U T in a grading monitor, correcting color in volume instead of along three curves. The lookup table from early in this series earns its keep here. Then comes the step people skip: verification. Measure again, fresh patches, and read the error as a number. That number is delta E — and it gets an episode of its own, when measurement gets its turn. Two honest limits close the section. H D R calibration can make a display track P Q only up to the light it has; past its peak something must give, and calibration chooses accuracy over brightness. And a factory report, however genuine, describes one unit, on one day, in one mode — before the truck, the shelf, and a year of backlight hours. Calibration is not a ceremony. It is maintenance. Next, the light itself: what it is, and what the eye makes of it."

---

Draft facts, for the record: Wikipedia base — "Color
calibration" (the aim of color calibration is to measure
and/or adjust the color response of a device to a known
state; in I C C terms this is the basis for an additional
characterization of the device and later profiling; the
Display section: for calibrating a monitor a colorimeter is
attached flat to the display's surface, shielded from
ambient light, the calibration software sends a series of
color signals and compares the values sent against the
readings from the calibration device, establishing the
current offsets; depending on the software and monitor, the
software either creates a correction for color values before
being sent to the display or gives instructions for altering
the display's brightness / contrast and R G B values through
the O S D; this tunes the display to reproduce fairly
accurately the in-gamut part of a desired color space;
targets named: s R G B and D C I P three; DisplayCAL named
as the cross-platform example; the article's own caveats:
color perception depends on ambient conditions, so
calibration holds for controlled, predefined viewing
conditions, and "if the color measuring source does not
match the display's capabilities, the calibration will be
ineffective and give false readings" — beat 3's narrow-band
warning in the article's own logic). Primary and governing
sources, and what each anchors:

- Graeme Gill, "Calibration vs. Characterization"
  (ArgyllCMS documentation; cited by Wikipedia's article as
  its reference 2 for the I C C framing): calibration is
  the process of altering a device's behavior to a desired
  state; characterization measures and records the device's
  response in that state, and a profile is built from the
  characterization. Beat 1's spine — "calibration changes
  the display; a profile describes it" — is this note in
  plain words.
- DisplayCAL / ArgyllCMS documentation (displaycal.org,
  fetched Dec 20, 2026): a colorimeter correction (a C C S S
  file, Colorimeter Correction Spectral Sample) is a
  measured spectral power distribution of a particular
  display technology; DisplayCAL combines it with the
  colorimeter's known filter responses to compute a
  correction matrix, removing the systematic error before
  profiling; O L E D and Q D O L E D are the worst case for
  generic corrections, their extremely narrow emission
  peaks making filter-based readings unreliable without a
  panel-matched correction; the gold standard is a
  correction measured on your own panel with a reference
  spectrometer; the bundled and community correction
  databases cover backlight families, plasma and projector
  types, and several O L E D families. Beat 3's correction
  passage and its "on its own panel" line are this record.
- I T U-R B T eighteen eighty-six: the reference E O T F
  for H D T V (Rec. seven oh nine) production and
  international exchange — beat 2's broadcast tone curve.
  The s R G B curve's kinship to gamma two point two: the
  s R G B transfer is a piecewise curve whose effective
  overall gamma is about two point two (the series' own
  s R G B episodes carry this; beat 2 says "close kin" on
  purpose).
- S M P T E S T twenty eighty-four (P Q): an absolute
  E O T F — code values map to absolute luminance in
  candelas per square meter, up to ten thousand — beat 2's
  "written in candelas, not relative to your panel" and
  beat 4's H D R limit (a display tracks P Q only up to
  its own peak; beyond it, tone mapping or clipping must
  intervene, which is the H D R block's own teaching,
  recalled here as a calibration limit, not re-taught).
- C I E illuminant D sixty-five: chromaticity x zero point
  three one two seven, y zero point three two nine zero;
  correlated color temperature about six thousand five
  hundred and four kelvin. Beat 2 speaks only "D
  sixty-five" — no kelvin figure is spoken
  (see disagreements).
- Reference-brightness practice: the Wikipedia article's
  display target example is print stock under D sixty-five
  at a hundred and twenty candelas per square meter;
  video reference practice for S D R sits at a hundred.
  Beat 2's "around a hundred candelas per square meter for
  reference work in a dim room, more in a bright one" is
  the hedged common ground of the two, spoken as a range
  of practice, not a standard's number.
- Graphics-card versus in-display correction: the
  correction loaded into the graphics card's lookup table
  rides an eight- or ten-bit path and can cost levels
  (banding in smooth gradients); hardware-calibration
  monitors (the E I Z O ColorEdge, N E C SpectraView and
  BenQ S W lines are the documented examples) write the
  correction into the monitor's own high-precision
  internal lookup table — in the grading class, a
  three-dimensional one. Beat 4's two-way storage and its
  "costs precision on the way through" are this record,
  stated at the mechanism level with no model names in the
  narration (see withheld claims).

Disagreements and loose ends, flagged rather than resolved:
(1) **"Spectrophotometer" is the trade's word, not the
strict one.** An instrument that measures the spectrum of
light a display emits is, strictly, a spectroradiometer;
the calibration trade — and the commission — calls the
common display instruments (the i1Pro family and its kin)
spectrophotometers, and the narration follows the trade
usage. The distinction is recorded here so production is
not surprised by it. (2) **S D R's tone curve has three
"standard" answers.** Gamma two point two (the desktop
and web habit), the s R G B piecewise curve (the actual
s R G B standard, effective gamma about two point two),
and B T eighteen eighty-six (the broadcast reference,
behaving near gamma two point four in a dark room). Beat
2 assigns each to its domain instead of crowning one;
studios genuinely split on the last two, and the draft
takes no side. (3) **D sixty-five's temperature.** The
C I E record puts D sixty-five's correlated color
temperature at about six thousand five hundred and four
kelvin; the industry rounds it to sixty-five hundred.
Beat 2 speaks neither figure, so the rounding never
reaches the narration; recorded here for completeness.
(4) **The colorimeter's low-light strength is a scoped
claim.** Against the common pairing (a filter colorimeter
versus a handheld spectrophotometer), the colorimeter is
faster and reads deeper into near-black; laboratory
spectroradiometers are excellent in the dark too, at
laboratory prices. Beat 3's "strong in near darkness" is
scoped to the two kinds as the episode frames them, and
the spectro's role is stated as the reference, not the
also-ran. (5) **The commission's named Wikipedia base.**
The brief named "Computer monitor calibration" alongside
"Color calibration"; in this pass the standalone title did
not resolve as its own article, and the monitor material
was taken from the Display section of "Color calibration"
itself, which is where that material lives. Flagged for
the parent: if a separate monitor-calibration article is
expected, it was not found at that title on Dec 20, 2026.
(6) **"Three D L U T" as a spoken form** is this draft's
proposal (the written form is 3D LUT); production should
confirm it against the owner's ear, as with S M P T E's
deliberate spelling elsewhere in the series.

Withheld claims, with reasons: (1) **Delta E thresholds**
— the familiar ladder (below one, invisible; two to
three, acceptable for professional work; above five,
clearly noticeable) is withheld whole: Delta E is named
as verification's score with its own episode promised in
the Measurement section, and teaching its scale here
would spend that episode's core. (2) **D fifty and print
proofing** — the print world's white point and its
proofing workflow are real calibration targets, but they
belong to print and photography workflows this episode
does not enter; beat 2's target list stays with screen
work, as the section has throughout. (3) **Named
instruments and software** — specific colorimeters,
spectrophotometers and calibration packages (the
i1Display and Spyder lines, DisplayCAL, CalMAN and their
peers) are recorded in the sources above but not named in
the narration: the episode teaches the two kinds and the
loop, and model names date faster than any other line in
the script. (4) **Observer metamerism and alternate white
points** — the DisplayCAL guidance raises matching a
measured white to a visual white on narrow-band displays
by aiming at an adjusted target; it is real practice, but
it needs the observer and metamerism teaching that
belongs to the Measurement and Light material later in
the series, so it is withheld rather than half-taught.
(5) **Recalibration intervals** — vendor guidance ranges
from monthly to a few times a year depending on use and
backlight; beat 4 closes on "maintenance" without a
schedule, because no single sourced interval governs.
(6) **Warm-up time** — calibration guides converge on
letting a panel run before measuring (about half an hour
is the common figure); the narration spends no words on
it, since beat 2's manual-controls pass assumes a display
already in its working state, and the figure is practice
lore rather than a standard's requirement. None of the
chromaticity coordinates, bit depths, or database details
above are in the spoken text beyond what the narration
itself states; they are bookkeeping for production.

Renumbering (Dec 21, 2026, 108-episode map): this episode's number is unchanged (34); the section order in Placement and its in-text references were updated by topic (projector family 23–26, CRT 27, 3LCD now Episode 25, Photography now from Episode 43), and the closing handoff now points to the Optics and Lenses section that follows instead of Reflection. No other teaching content, facts or hedges changed.

Reference update (Dec 21, 2026, FINAL 108-episode map): this episode's number is unchanged (34), but the section that follows Displays and Projectors changed again — the Placement note now opens the Light section at Episode 35 (not Optics and Lenses), and beat 4's closing handoff is rewritten to match: "Next, the light itself: what it is, and what the eye makes of it." (was: the lenses line, written when Optics followed Displays directly). The Cameras reference now reads Episode 52 onward. No teaching content, facts or hedges changed.

Reference update (Dec 21, 2026, 04:46 EST rulings): this episode's number is unchanged (34); the section order in Placement was updated (Screens 23, CRT 24, Projectors 25, DLP 26, 3LCD 27, LCoS 28), the 3LCD reference now reads Episode 27, and the following section is named Light and Perception. No teaching content, facts or hedges changed.

Section split (Dec 21, 2026, 04:56 EST ruling): this episode moved from Episode 34 to Episode 30 — "Displays and Projectors" split into Screens (22–30) and Projectors (31–34), and this episode now closes the SCREENS section. Placement prose and in-text references updated by topic (3LCD is now Episode 33, in the Projectors section; QLED 26, OLED 27). FLAGGED, NOT REWRITTEN: beat 4's closing line — "Next, the light itself: what it is, and what the eye makes of it." — now implies Light and Perception follows immediately, but the Projectors section (Episodes 31–34) comes between this episode and Light and Perception (35). The line was deliberately set in the Dec 21, 2026 final pass; whether to re-point it (e.g. to the projectors) or keep it as a two-section lookahead is the owner's call. No teaching content, facts or hedges changed.
