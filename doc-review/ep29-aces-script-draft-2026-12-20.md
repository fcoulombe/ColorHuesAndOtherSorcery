# Episode 65 — What is ACES? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 for the Color in Software section (Episodes 64–69),
commissioned the same day. This is the series' first full
treatment of Aces — the HDR block pronounced the name and never
gave it an episode; the section plan calls it the keystone,
because Open Color I O is mostly the plumbing that carries it.

Placement: Episode 65, second in Color in Software, immediately
after "What is OpenColorIO?" (Episode 64). The interlock is
deliberate: Episode 64 built the machinery (configs, spaces,
transforms); this episode is the system that machinery carries.
The three application episodes that follow (66–68) each show
this system — or a home-grown equivalent — inside a real tool.

Continuity: backward references only — the spectral locus and
scene-referred light are established series material, and the
compositing behavior cited in beat 3 is the Alpha Compositing
section's (Episodes 58–63). The Aces container being an Open
E X R profile is stated as a plain fact; the OpenEXR episode
sits later in the series (Image Codecs) and is not referenced.
Nothing from after Episode 69 is treated as covered.

Spoken-text rules applied: plain speakable narration, series
tone. Aces is written "Aces" because the series says it as a
word (the Academy's own pronunciation). Letter acronyms are
spaced for the TTS voice ("S M P T E", "H D R", "S D R",
"Open E X R"). The core space's name is spoken once in full —
"Aces two zero six five dash one" — and thereafter as "the core
space"; the working spaces are spoken "Aces C G", "Aces C C",
"Aces C C T" (letter-spaced in the text below as Acescg-style
names would be misread by the voice; see the Draft facts).
Numbers are written the way the narrator says them ("two
thousand and four", "twenty twenty-five"). Narration as
drafted: 799 words. Beat headers below are planning aids for
this draft only — they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Academy Color Encoding System" (fetched
Dec 20, 2026) as the base, with the governing specification
SMPTE ST 2065-1 behind the core space, and the ACES 2.0 changes
traced to Autodesk's official Flame documentation and the
Academy release record, since the Wikipedia article's body
still describes the 1.x architecture in the present tense. The
one place where the sources pull apart is flagged in the Draft
facts, not silently resolved.

## Beat 1 — Every Production Inventing Its Own Pipeline (clip: beat1.mp4)
"By the early two thousands, a single film might shoot on three different digital cameras and a film scanner, and every one of them encoded color its own way. Each production invented its own pipeline to tame them — and the pipeline died with the production, its knowledge scattered with the crew. The digital intermediate had taught the industry to finish films entirely in the computer, but every facility finished them differently, and a film's color could not move between two houses without a negotiation. The Academy of Motion Picture Arts and Sciences decided the industry needed one system, designed once, in the open, that everyone could share. Work began in two thousand and four, with some fifty industry technologists at the table. The result is Aces — the Academy Color Encoding System. Its promise is simple to state and hard to keep: any image, from any source, enters one common encoding, is worked on in one common space, and can be rendered for any screen — including screens that do not exist yet. The system picked up a Primetime Engineering Emmy in two thousand and twelve, two years before version one shipped, in December twenty fourteen."

## Beat 2 — In Through the Input Transform (clip: beat2.mp4)
"An image enters Aces through an input transform: one per camera, usually written by the camera's manufacturer to the Academy's guidelines. A daylight shot and a tungsten shot from the same camera may even take different transforms, because the goal is not to preserve the camera's numbers — it is to recover the scene: what the light actually was. Everything lands in the system's core space, Aces two zero six five dash one, written down as an S M P T E standard. Its primaries are imaginary — they enclose the entire spectral locus, every color a standard observer can see — so no real color can fall outside and be clipped away. The values are scene-referred and linear: an eighteen percent gray card sits at zero point one eight, a perfect white diffuser at one, and highlights run far above one, across a design range of some thirty stops, stored as sixteen-bit half floats, usually in Open E X R files — the Aces container is that format, wearing a name tag. The camera file is gone. What remains is a measurement of the set."

## Beat 3 — Room to Work (clip: beat3.mp4)
"The core space is for interchange and for the archive — deliberately too wide to work in comfortably, its primaries too strange for everyday tools. So Aces defines working spaces on a second, friendlier set of primaries, still wider than Rec. twenty twenty. For rendering and compositing there is Aces C G: linear, like the core, and the space where the compositing mathematics from the last section behaves — light adds to light, mattes stay honest, and nothing clips. For grading there are Aces C C and Aces C C T, which encode the same colors logarithmically, the way film negative responded to light, so a colorist's wheels feel the way they have always felt; the T version adds a toe near black, borrowed from the old Cineon encoding, so shadows lift instead of snapping. And over any of it, a production can hang a look: a look modification transform, a systematic creative adjustment — a film stock's character, a show's signature contrast — applied the same way to every shot, as part of the pipeline rather than painted on frame by frame."

## Beat 4 — Out Through the Rendering (clip: beat4.mp4)
"Nothing in Aces is ever shown raw. To be seen, the scene passes through the rendering. In Aces one, a reference rendering transform gives the picture its film-like character — an S-shaped curve, gentle in the highlights, gentle in the shadows — and an output device transform then fits that rendering to one real screen: this one for a Rec. seven oh nine television, that one for a cinema projector, another for an H D R screen. The master underneath never changes; only the rendering does. That is why an Aces archive can be re-rendered, decades later, for a display nobody has invented yet. In April twenty twenty-five, Aces two rebuilt that exit: the two stages merged into a single output transform, built on a color appearance model, so fiercely saturated colors — neon signs, emergency lights — roll toward white smoothly instead of shifting hue, and the S D R and H D R versions of a film are designed together, to look like the same film. The encodings did not change; the archive is safe. Only the rendering grew up. And the system is maintained in the open — its transforms reach most productions inside Open Color I O's built-in configs, the last episode's plumbing delivering this episode's cargo. Next, the grading tool that runs all of this — or its own version of it — from a single settings page."

---

Draft facts, for the record: Wikipedia base — "Academy Color
Encoding System" (system created under the auspices of AMPAS;
ACES 1.0 released December 2014; project begun 2004 "in
collaboration with 50 industry technologists"; Primetime
Engineering Emmy Award 2012; input transform formerly "Input
Device Transform", renamed in 1.0; output transform = RRT + ODT
as the 1.0 naming convention; ACES2065-1 standardized as SMPTE
ST 2065-1; spaces ACES2065-1 / ACEScg / ACEScc / ACEScct /
ACESproxy). Primary and vendor sources, and what each anchors:

- Wikipedia, system overview and color-space sections: the
  input transform recovers scene colorimetry ("transforms the
  content into the ACES color space… specific to each class of
  capture device… a different IT for tungsten versus daylight");
  AP0 "is defined as the smallest set of primaries that
  encloses the entire CIE 1931 standard-observer spectral
  locus"; ACES2065-1 code values — "a perfectly white diffuser
  would map to (1,1,1)… an 18% grey card to (0.18,0.18,0.18)";
  "must be in floating-point arithmetics with at least 16 bits
  per channel"; "capable of holding 30 stops of exposure";
  ACEScg "developed for use in visual effects work" on AP1
  primaries, linear; ACEScc pure log; ACEScct log with "a 'toe'
  near black, to simulate… the legacy DPX or Cineon log curve";
  the RRT "resembles traditional film image rendering with an
  S-shaped curve"; ODTs render "to a physically realized output
  device with limited gamut and dynamic range"; LMT = "a
  specific change in look that is applied systematically".
  Beats 2–4 are these statements in plain words.
- SMPTE ST 2065-1 (cited by the article as the core space's
  standard; ST 2065-4 for the OpenEXR-based container): beat
  2's standard and container lines. The container line also
  agrees with the produced OpenEXR material's audited claim
  (the Aces container is an OpenEXR profile).
- OpenColorIO 2.2 release notes (see Episode 64's Draft
  facts): the ACES transforms ship as OCIO's built-in CG and
  Studio configurations — beat 4's closing distribution line.
  The Academy's reference implementation and documentation are
  published openly (the article's version history is drawn
  from the aces-dev repository).
- Autodesk, Flame documentation, "ACES" (vendor doc, fetched
  Dec 20, 2026): "ACES 1.0 was released in 2014. At NAB 2025,
  the Academy launched ACES 2.0. The main new feature is a
  completely new set of Output Transforms… Better handling of
  extreme colours such as neon lights, emergency vehicle
  lighting… Better invertibility… Improved match between SDR
  and HDR output. Improved gamut mapping… a reduction in
  contrast from middle grey into the highlights." Beat 4's
  ACES 2.0 passage follows this, with the mechanism (a single
  output transform on a color appearance model) as the
  Academy's release describes it and practitioner analyses of
  the v2.0.0 reference implementation (April 4, 2025)
  corroborate.

Disagreements and loose ends, flagged rather than resolved:
(1) **The Wikipedia article's present tense is 1.x.** Its
system overview defines the output transform as "RRT+ODT" per
"ACES version 1.0 naming convention" and never describes the
2.0 architecture in the fetched body, while its own version
list records ACES 2.0 (April 4, 2025). The narration therefore
presents the two-stage rendering explicitly as "in Aces one"
and the merged output transform as the 2.0 rebuild — the
Academy's own framing — rather than letting the article's
present tense blur the two. (2) **The Emmy predates the
system.** Wikipedia records a Primetime Engineering Emmy in
2012, two years before the 1.0 release; the narration states
both dates as given and draws no conclusion from the order.
(3) **"Thirty stops"** is the system's design figure (the
article: files "allow… 30 stops of scene information"; spaces
are "capable of holding 30 stops of exposure"). The narration
hedges it as "a design range of some thirty stops" — it is a
property of the encoding, not a promise about any camera.
(4) **Spoken forms** — the working-space names are the risk in
this draft: written "ACEScg" they would be read letter by
letter or worse. The narration writes them "Aces C G",
"Aces C C", "Aces C C T", and
the core space is spoken once in full ("Aces two zero six five
dash one") then retired to "the core space". Production should
confirm all four against the owner's ear. Withheld from the
narration entirely: the AP0/AP1 chromaticity coordinates, the
white point's derivation (the LAD test-patch experiment), the
ACESproxy integer encoding, APD/ADX film-scanning machinery,
and the per-display nit figures for individual output
transforms (1000/2000-nit paths are attested in Epic's Unreal
documentation, Episode 68's source, not in the ACES material
fetched here) — the narration's H D R output line stays
generic for that reason.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 41 to Episode 54; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 54 to Episode 56; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 56 to Episode 65; in-text references updated by topic. No teaching content, facts or hedges changed.
