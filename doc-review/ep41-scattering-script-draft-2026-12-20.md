# Episode 41 — What is Scattering? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 under the optics/light split decisions of the same day
(plan: optics-light-split-plan-2026-12-20.md). François's seeds
for the new phenomena episodes were Reflection, Refraction and
Diffraction; Scattering and Absorption were added on Muse's
recommendation and accepted, and placed in the Light section
because they are what light simulation computes.

Placement: Episode 41, seventh episode of the Light and Perception section
(Episodes 35–43), which follows Displays and Projectors. It follows
Episode 40, "What is Polarization?", and precedes Episode
42, "What is Absorption?", and Episode 43, "What is a
rainbow?", the section finale. The Light and Perception section's
role, per the owner's direction, is the bridge into 3D rendering
and light simulation; this episode builds that bridge in its
last beat, as a gesture, without promising any rendering
content — there is no rendering section.

Continuity: the episode builds on Episode 35 without
repeating it: the eye and the cones are not re-taught, and
the one fact carried forward is the visible band itself,
four hundred to seven hundred nanometers, named in beat 1 as
set out by that episode. The optics-side phenomena —
reflection, refraction, diffraction, interference,
polarization — now live in this same Light section
(Episodes 36–40), immediately before this episode, and are
NOT taught here; none of them is needed for this episode's
argument, and none is named in the narration. The episode
sets up Episode 43 only by sorting light by wavelength in
open air; the rainbow's own mechanism (refraction and
dispersion inside drops, taught at Episode 37) is not
touched.

Spoken-text rules applied: plain speakable narration, series
tone. Numbers are written the way the narrator says them
("nineteen oh eight", "one part in a hundred thousand").
"Rayleigh" is spoken "Ray-lee" and "Mie" is spoken "Mee", per
the pronunciations recorded in the Draft facts — flagged for
the owner's ear. No formula is read aloud: the fourth-power
law is carried entirely by its plain consequence, "half the
wavelength, sixteen times the scatter". Narration as drafted:
786 words, ≈5:17 at the series' measured pace. Beat headers
below are planning aids for this draft only — they never reach
the screen.

Factual base (per the owner's standing direction): the
Wikipedia articles "Rayleigh scattering" and "Mie scattering"
(fetched Dec 20, 2026), with the history points checked against
"Gustav Mie" the same day. Every load-bearing claim in the
narration traces to those articles; the rendering beat is
standard participating-media practice, framed in plain words
and flagged as such in the Draft facts.

## Beat 1 — Light, Sent Elsewhere (clip: beat1.mp4)
"So far this section has followed light on a straight line: into the eye, onto the retina. But in the world outside the eye, light rarely gets to travel straight for long. Sooner or later it meets something — a molecule, a droplet, a grain of dust — and gets knocked off its path. That is scattering: light redirected. The photon is not used up, and it is not changed. It leaves with exactly the color it arrived with; it just leaves in a new direction. A beam shining into a dark room looks solid from the side only because some of its light is being scattered toward your eyes along the way. Take the scattering away, and the beam would be invisible until it hit something. Everything in this episode hangs on one question: how big is the thing the light runs into, compared with the wavelength of the light itself? Visible light runs from about four hundred to seven hundred nanometers, as the Light and Perception episode set out. Scatterers come in every size around that scale, and the size decides everything: how strongly each color is scattered, and where the scattered light goes."

## Beat 2 — The Small End: Rayleigh (clip: beat2.mp4)
"Start at the small end, with scatterers far smaller than the wavelength — smaller than about a tenth of it. The air itself qualifies: its molecules are tiny next to a wavelength of light. This is Rayleigh scattering, named for Lord Rayleigh, who worked out the mathematics of skylight in the eighteen seventies. And the mathematics has a sting. The strength of the scattering climbs with the inverse fourth power of the wavelength. In plain terms: halve the wavelength, and the scattering does not double, or quadruple — it multiplies sixteen times. So the short end of the spectrum is scattered far more strongly than the long end. Blue light is scattered several times more than red as sunlight crosses the air. That scattered blue arrives at your eye from every part of the sky, and that is why the sky is blue. Violet is scattered even more, but sunlight carries less of it, and your eyes are less sensitive to it, so the sky reads blue and not violet. Only a tiny share of the light is scattered in each meter of air — about one part in a hundred thousand — but sunlight crosses kilometers of air, and the small shares add up to a sky."

## Beat 3 — The Large End: Mie (clip: beat3.mp4)
"Now grow the scatterer. When the particles are about the size of the wavelength itself — or larger — the fourth-power rule lets go. This is the regime Gustav Mie worked out in nineteen oh eight, solving the full equations of light for a single sphere. Droplets of water in cloud and fog live here: micrometers across, against light's fraction of a micrometer. And in this regime the scattering barely cares about wavelength at all. Red, green and blue are scattered about equally — so scattered light keeps the color of the light that arrived, and clouds are white. Fog is the same physics at ground level: every color scattered every which way, the world washed to grey-white and the view cut short. Mie scattering also throws more of the light forward than backward, and the bigger the particle, the stronger that forward throw. It is why oncoming headlights bloom in fog, and why the sky near the sun whitens even on a clear day. Milk is white for the same reason a cloud is: droplets and particles the size of a wavelength, scattering every color alike."

## Beat 4 — The Sunset, and the Simulator (clip: beat4.mp4)
"Watch the two regimes share one sky at sunset. With the sun low, its light takes a long road through the air, and Rayleigh scattering skims the blue off the beam the whole way. What reaches your eye directly has been filtered by subtraction: the sun itself goes yellow, then orange, then red, while the sky away from it stays blue with the light that was scattered out. One beam, two fates — and both of them are scattering. This is also, exactly, the bookkeeping a light simulator does. Send a ray through fog, smoke or water in a renderer, and at every step the program asks the questions this episode has been asking. How much light is scattered out of the ray, and lost to it? How much light from elsewhere is scattered into the ray — which is why a shaft of sun in a dusty room glows from the side? The answers depend on the same things nature uses: what the scatterers are, how big, how many, and which wavelength is asking. Scattering does not destroy light; it moves it. The next episode is about the light that does not come back at all."

---

Draft facts, for the record: Wikipedia bases — "Rayleigh
scattering" (scattering of light by particles much smaller
than the wavelength; amount of scattering inversely
proportional to the fourth power of the wavelength; named
after Lord Rayleigh, John William Strutt, whose skylight
papers date to 1871, with the molecular form in 1899; the
scattering particle re-radiates as a small dipole, so the
scattered light keeps the incident frequency — beat 1's "not
changed… exactly the color it arrived with" is the article's
elastic-scattering account in plain words) and "Mie
scattering" (the solution of Maxwell's equations for a
homogeneous sphere, named after Gustav Mie; most useful when
particle size is comparable to the wavelength; scattering in
this regime is roughly independent of wavelength and larger
in the forward direction than the reverse, the forward bias
growing with particle size; water droplets in clouds are the
article's worked example — all wavelengths scattered
approximately identically, so clouds appear white or grey).
What each anchors:

- "Rayleigh scattering": the small-size regime (particle
  below about a tenth of the wavelength — the article's size
  parameter discussion), the inverse-fourth-power law and its
  plain consequence in beat 2 (halving the wavelength
  multiplies the scattering by two to the fourth power,
  sixteen — arithmetic, not a quoted figure). The blue-sky
  account is the article's own three-factor explanation —
  the spectrum of sunlight, Rayleigh scattering off oxygen
  and nitrogen molecules, and the response of the human
  visual system; beat 2's "sunlight carries less of it, and
  your eyes are less sensitive to it" is the article's
  statement that violet is scattered more than blue yet the
  sky is perceived blue because sunlight contains less violet
  and human vision is less sensitive to violet wavelengths.
  The per-meter figure is the article's: for air at
  atmospheric pressure the fraction of light scattered is
  about ten to the minus five per meter of travel — beat 2's
  "about one part in a hundred thousand". The sunset
  account in beat 4 is the article's: at twilight the direct
  sunlight has lost its blue component to scattering along
  the long path and takes a yellowish to reddish hue.
- "Mie scattering": the regime boundary (the Rayleigh model
  breaks down when particle size exceeds around ten percent
  of the wavelength), the wavelength independence and
  forward bias of beat 3, and the cloud example. The
  article's list of systems needing the detailed treatment —
  water droplets in the atmosphere, latex particles in
  paint, droplets in emulsions including milk, biological
  cells — anchors beat 3's closing milk line. The history
  point (Mie, nineteen oh eight) is checked against
  "Gustav Mie": his solution was published in 1908 in
  Annalen der Physik, "Contributions to the optics of
  turbid media, particularly of colloidal metal solutions".
- Beat 4's simulator passage is NOT from the Wikipedia
  articles; it is the standard account of participating
  media in rendering (a ray through a volume loses light to
  out-scattering and gains light scattered in from other
  directions, evaluated step by step along the ray),
  deliberately kept in plain words — the terms
  "in-scattering" and "out-scattering" are not spoken. It is
  a gesture toward light simulation, the Light section's
  stated role, and promises no technique, tool or episode.

Disagreements and loose ends, flagged rather than resolved:
(1) **"Several times more" is deliberately not a number.**
The Rayleigh ratio between two wavelengths depends on the
pair chosen: blue at 450 nanometers against red at 700
gives about sixfold; violet at 400 against red at 700 gives
about ninefold. The narration keeps the exact fourth-power
rule (where a clean number exists — sixteen for a halving)
and says only "several times" for the blue-red comparison;
production should not sharpen it to a single figure.
(2) **Mie was not alone.** The Mie article records that
Ludvig Lorenz and others independently developed the theory
of plane-wave scattering by a dielectric sphere; the
solution is also called the Lorenz–Mie solution. The
narration credits Mie, as the phenomenon's name does, and
the shared credit is recorded here. (3) **The per-meter
figure is wavelength-dependent.** The article derives ten
to the minus five per meter from nitrogen's cross-section
at 532 nanometers (green light); blue light scatters more
per meter, red less. The narration's "about" carries this;
no per-color figure is spoken. (4) **Pronunciations** —
"Rayleigh" is given as RAY-lee by its article; "Mie" is
pronounced "Mee" (the German pronunciation recorded in the
"Gustav Mie" article). Both are proposals for the series'
voice and should be confirmed against the owner's ear, as
with SMPTE's deliberate spelling elsewhere in the series.
Withheld from the narration: the size parameter and
cross-section formalism, Rayleigh scattering in optical
fibers and amorphous solids, the polarization of scattered
skylight (polarization is Episode 40's topic, earlier in
this section — deliberately not borrowed here), Raman (inelastic) scattering, and Mie's resonance
structure. None of the cross-sections, indices or series
expansions above are in the spoken text; they are
bookkeeping for production.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 86 to Episode 99; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 99 to Episode 106; the Light section now runs 100–108 with the five phenomena episodes (101–105) as its new section-mates; placement prose rewritten and in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 106 to Episode 41; the Light section now sits at Episodes 35–43, after Displays and Projectors — the Placement note's "which closes the series" and "the series finale" (of Rainbow) now read "which follows Displays and Projectors" and "the section finale". In-text references updated by topic. No teaching content, facts or hedges changed.

Section rename (Dec 21, 2026, 04:46 EST rulings): the Light section is renamed "Light and Perception"; current-state references in this draft updated. Episode numbers unchanged. No teaching content, facts or hedges changed.
