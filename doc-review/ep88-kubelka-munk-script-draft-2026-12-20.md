# Episode 88 — What is Kubelka-Munk? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as part of the Paint section expansion (plan:
paint-section-plan-2026-12-20.md, decision N, Dec 20, 2026).

Placement: Episode 88, closing episode of the Paint section
(Episodes 83–88), following "What is RYB?" (Episode 87). The
Measurement section follows in the series order; this episode
closes the Paint section on its own terms and promises nothing
about what comes next.

Continuity: Episode 83's beat 4 named Kubelka–Munk in three
sentences — the ideal model cannot predict realistic mixtures;
predicting a real mixture's reflectance takes the more complex
model; mixing is "not just multiplying spectra." This episode
is that beat, opened up: the 1931 paper, the two fluxes, the
one ratio, and the paint-store computer that runs on them. It
is the section's math close and the graphics-engineer ending
the plan prescribed: the first model in the series that treats
a material the way a renderer treats light transport — as
something to simulate, in the cheapest approximation that
works.

Spoken-text rules applied: plain speakable narration, series
tone. The name is spoken "Kubelka Munk"; the coefficients are
spoken as the letters "K" and "S", the ratio as "K over S", and
the remission function is described, never typeset, in the
narration — the formula itself is reserved for the screen and
the Draft facts. Numbers are written the way the narrator says
them ("nineteen thirty-one", "nineteen forty-eight").
Narration as drafted: 792 words, ≈5:20 at the series' measured
pace. Beat headers below are planning aids for this draft only —
they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Kubelka–Munk theory" (fetched Dec 20, 2026)
as the base, with the governing primary Kubelka & Munk (1931)
as the article presents it, and "Subtractive color" for the
naive model this one replaces. The article's title uses an en
dash (Kubelka–Munk); the episode title follows the series'
plain form.

## Beat 1 — The Question from 1931 (clip: beat1.mp4)
"The opener of this section ended its mixing story with a confession: multiply the spectra, the way the ideal model says, and real paint refuses to agree — blue and yellow come out gray on paper and green on the wall. In nineteen thirty-one, Paul Kubelka and Franz Munk published the model that agrees. They were not asking an abstract question. Their paper asks a coater's question: if I know what a paint is made of and how thick I spread it, what color will the covered surface show — and how thick must the coat be before what is underneath stops showing through? That second half has a name in the trade: hiding power, the paint's ability to obscure a background of contrasting color, and the nineteen thirty-one paper defines it on the way to answering. Everything a paint store's computer does today, when it promises to match the color of your curtain fabric, is this paper's question, answered at industrial speed."

## Beat 2 — Two Rivers of Light (clip: beat2.mp4)
"The ideal model failed for a physical reason: it treats a paint layer like a stack of filters, light passing straight through each one. Inside a real paint film, light does nothing of the kind. The film is crowded with pigment particles, and every particle is an obstacle course — light is absorbed a little, scattered a lot, bounced in every direction until the film glows diffusely, like fog at noon. Kubelka and Munk modeled that fog with the cheapest picture that could work: two fluxes. One diffuse stream of light traveling downward through the layer, one traveling upward, each feeding the other — the downward stream loses light to absorption and to back-scattering, which is exactly what feeds the upward stream. And every pigment in the film is summarized, wavelength by wavelength, by just two numbers: K, how strongly it absorbs, and S, how strongly it scatters. Two fluxes, two constants. That is the whole machine — the rest of the episode is what falls out of it."

## Beat 3 — One Ratio Runs the Film (clip: beat3.mp4)
"Ask the machine about a coat thick enough to hide — thick enough that the surface below no longer matters — and the answer simplifies beautifully. The reflectance of that opaque layer does not depend on K and S separately. It depends only on their ratio, K over S. There is even a tidy function of the measured reflectance, one minus R squared over two R, that hands you the ratio back — measure how much light an opaque coat returns, and you can read its K over S straight off. Now mix. In a mixture, the absorptions of the ingredients add up in proportion to their concentrations, and so do the scatterings — the mixture's K over S is the sum of each pigment's K, weighted by how much is present, over the sum of each pigment's S, weighted the same way. And in the case that runs the paint industry — small amounts of pigment stirred into a white base — the white does nearly all the scattering, so the denominator barely moves, and the result becomes simply proportional to how much pigment you added. Prediction, at last: from each ingredient's two numbers, the color of any blend, before a single can is opened."

## Beat 4 — The Computer at the Paint Counter (clip: beat4.mp4)
"That additivity is why the model left the paper and went to work. Measure every pigment in the catalog once — its K and its S at each wavelength — store the numbers, and a computer can run the arithmetic backward: given a target color, solve for the concentrations that produce it. That is computer color matching, and it has been the paint and paper industries' everyday tool for decades: the match computed before the mix is made, reformulated on the spot when a pigment is discontinued or a cheaper one must do. The paper mill runs the same arithmetic from the other side: know the optical numbers of every pulp, filler and dye in the vat, and the finished sheet's reflectance and opacity are predicted before the batch is ever made — trial and error replaced by bookkeeping. Honesty requires the limits, and the model has them. It is a two-flux approximation of a three-dimensional mess; its constants are assumed independent and well-behaved, and in strongly absorbing materials they stop behaving — the theory is known to fail there, and a shelf of extensions and more general mathematics exists because of it. But the extensions mostly stayed on the shelf. Simplicity, and accuracy good enough for industry, kept the two-flux model the default for ninety years. Which is the right note for this section to end on: paint began, six episodes ago, as light being taken away. It ends as light being accounted for — two numbers per pigment, and the accounts balance."

---

Draft facts, for the record: Wikipedia base — "Kubelka–Munk
theory" (the two-flux model; the 1931 paper; the K/S relation;
paint and paper applications; the model's limits). Governing
primary: Kubelka & Munk, "Ein Beitrag zur Optik der
Farbanstriche", *Zeitschrift für technische Physik* 12 (1931),
as presented and quoted by the article. Anchors:

- The 1931 question, beat 1: the article's lead — the theory
  "addresses 'the question of how the color of a substrate is
  changed by the application of a coat of paint of specified
  composition and thickness, and especially the thickness of
  paint needed to obscure the substrate'" (quoting the paper);
  "The mathematical relationship involves just two
  paint-dependent constants." § Paint colors: the original
  article gives "a mathematical definition of hiding power (an
  ability to hide the surface of an object)"; hiding power "is
  also known as opacity or covering power." Beat 1's trade
  definition follows this wording.
- The failure of the naive model, beat 1: "Subtractive color"
  lead — predicting realistic results "such as blue and yellow
  mixing to produce green instead of gray requires more
  complex models such as Kubelka–Munk theory"; and its
  § Painting — in mixed paint, "incident light interacts with
  many different pigment particles at various depths inside the
  paint layer before emerging." Beat 2's fog is this passage in
  the series' voice. (Episode 83's produced beat 4 makes the
  same handoff; the wording here is consistent with it.)
- The two fluxes, beat 2: the article's lead — differential
  equations "using a two-stream approximation for light
  diffusing through a coating whose absorption and remission
  (back-scattering) coefficients are known"; "two diffuse light
  fluxes moving through semi-infinite plane-parallel layers,
  with one flux proceeding 'downward', and the other
  simultaneously 'upward'." The narration says "back-scattering"
  where the article says "remission"; S's standard gloss as the
  scattering coefficient is the article's § Colors usage ("We
  may define K and S as absorption and back-scattering
  coefficients").
- The ratio and the remission function, beat 3: the article's
  lead on the infinitely thick coating — the remission "is
  'solely a function of the ratio of the absorption and
  back-scatter (remission) constants a₀/r₀, but not in any way
  on the absolute numerical values of these constants'," with
  R∞ = 1 + K/S − √((K/S)² + 2K/S). § Colors gives the remission
  function in the form the narration describes: F(R∞) ≡
  (1−R∞)²/(2R∞) = K/S — spoken as "one minus R squared over
  two R," with R named as the opaque layer's reflectance; the
  formula is deliberately kept off the narration's tongue in
  full symbolic form and recorded here for the on-screen
  treatment. (The article's early notation a₀/r₀ and its later
  K/S are the same pair of constants; the narration uses K/S
  throughout, as the § Colors treatment does.)
- Mixture additivity and the white-base case, beat 3: § Colors —
  "assuming separate additivity of the absorption and
  coefficients for each of i components of concentration cᵢ":
  K/S = Σ(cᵢKᵢ)/Σ(cᵢSᵢ); "For the case of small amount of
  pigments, the scatter S is dominated by the base material and
  is assumed to be constant. In such a case, the equation is
  linear in concentration of pigment." Beat 3's final movement
  is this passage. The early-practitioner anchor is the same
  section's note that D. R. Duncan assumed mixture colors could
  be deduced from "two constants for each pigment" measuring
  absorbing power and scattering power — the assumption the
  theory made systematic; Duncan is recorded here and not named
  in the narration, to keep beat 4's history at industry level.
- Color matching, beat 4: § Colors — Kubelka and Munk's work
  "was seen as yielding a useful systematic approach to color
  mixing and matching"; § Paper and paper coatings — if the
  optical properties of each pulp, filler and dye are known,
  "the optical properties of a paper made with any combination
  of the materials can be predicted," the industry avoiding "a
  labor-intensive trial-and-error approach." Beat 4's
  paint-counter scene is the paint-industry form of the same
  documented use; the reformulation-on-discontinuation detail
  is standard industry practice implied by the matching use,
  flagged here as the one claim resting on the application
  rather than a quoted line.
- The limits, beat 4: the article's lead — "in almost every
  application area, the limitations of the model have required
  improvements… extensions of Kubelka–Munk theory… more general
  mathematics of which the Kubelka–Munk equation is a special
  case"; § Failure of continuous models — the theory "does not
  'remain valid in strongly absorbing materials'" and the term
  "failure of the Kubelka–Munk theory" is in use; the paper
  industry section adds that coefficients, "assumed to be
  linear and independent quantities," fail "in regions of
  strong absorption, such as in the case of dyed paper." Beat 4
  compresses these into two sentences without naming the rival
  theories (diffusion theory, the equation of radiative
  transfer, the Dahm equation) — recorded here, withheld from
  the narration as depth this episode does not open.

Disagreements and loose ends, flagged rather than resolved:
(1) **The 1948 factor of two.** The article records that
Kubelka's 1948 spherical-scatter derivation reproduced the 1931
equations "up to a factor of 2" — a genuine wrinkle in the
primary record about how the constants map between the two
pictures. The narration does not raise it (it changes no
conclusion the episode draws); it is recorded here so production
is not surprised by it. (2) **Notation drift in the source.**
The article moves between a₀/r₀ (the 1931 paper's fractions)
and K/S (the modern coefficients) without always signaling the
switch; the narration standardizes on K and S, the form the
matching industry uses, and this note records the equivalence.
(3) **"Ninety years."** 1931 to the present is ninety-five
years; beat 4 says "for ninety years" as a rounded span for the
model's industrial default status — if the owner prefers exact,
"for over ninety years" is the one-word fix, flagged here
rather than silently rounded in the other direction. (4)
**Beat 1's curtain-fabric scene** is the standard retail
color-matching scenario (a customer brings a sample; the store
computer formulates the match) — illustrative framing of the
documented matching use, not a sourced anecdote; no historical
claim rests on it. (5) The single-pigment calibration practice
(measure a pigment alone in the white base, derive K and S per
wavelength, then predict mixtures) is the working method the
article's § Colors additivity describes; the narration's beat 4
presents it at that level and no finer, because the article
presents the formula, not a laboratory protocol.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 64 to Episode 77; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 77 to Episode 79; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 79 to Episode 88; in-text references updated by topic. No teaching content, facts or hedges changed.
