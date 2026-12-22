# Episode 64 — What is OpenColorIO? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as the opener of the Color in Software section (Episodes
64–69), commissioned the same day. (The section plan file,
software-color-section-plan-2026-12-20.md, carries the older
43–48 numbering; the final order places this section at 55–60,
immediately after Alpha Compositing at 49–54.)

Placement: Episode 64, opening Color in Software. It follows the
Alpha Compositing section by topic — compositing in linear light
only works if every tool agrees what the numbers mean — and it
sets up Episode 65: this episode is the machinery, the next one
is the system the machinery mostly carries.

Continuity: this episode teaches the framework, not any one
color pipeline. It names Aces only as cargo (the full treatment
is Episode 65) and names Blender and Unreal Engine only as
applications that embed the library (their own episodes are 56
and 57). It does NOT name DaVinci Resolve as an Open Color I O
application — Resolve built its own management instead, which is
Episode 66's point. It references nothing from after Episode 69.

Spoken-text rules applied: plain speakable narration, series
tone. OpenColorIO is spoken "Open Color I O" throughout, per the
commissioning brief. Aces is written "Aces" because the series
says it as a word. Letter acronyms are spaced for the TTS voice
("C P U", "G P U", "Open E X R", "L U T"). Numbers are written
the way the narrator says them ("two thousand and three",
"twenty twenty-one"). The config file's name is spoken once as
"config dot O C I O" — flagged in the Draft facts for the
owner's ear. Narration as drafted: 798 words. Beat headers below
are planning aids for this draft only — they never reach the
screen.

Factual base (per the owner's standing direction): there is NO
Wikipedia article on OpenColorIO — the episode is grounded
instead in the official OpenColorIO documentation
(opencolorio.readthedocs.io: the project overview and the
configuration-authoring guide), the Academy Software
Foundation / Linux Foundation press release of Feb 8, 2019
announcing OCIO as the Foundation's second hosted project, and
the OCIO 2.2 release notes for the built-in configurations.
Every hard claim below is traced to one of those in the Draft
facts; the two places where sources disagree are flagged there,
not silently resolved.

## Beat 1 — Every Tool for Itself (clip: beat1.mp4)
"Compositing in linear light only works if every program in the chain agrees on what the numbers mean — and for years, they did not. A render left the renderer and passed through the compositor, the paint tool, the grading suite, and every application carried its own private idea of color: its own lookup tables, its own assumptions, its own math. The same frame could look right in one window and wrong in the next, and nobody could say which window was lying. A sky matched in the morning's review could be a slightly different sky by the afternoon's — and the difference would only surface on the final screen, in front of the client, where it was most expensive. A texture painted on one machine arrived on another with its colors quietly shifted, and the fix was always local — an artist, a L U T, a note in an email. Each studio patched the gaps with its own glue, and the glue never traveled: send the shot to another facility, and the argument started over. What the industry needed was not another color space. It needed one shared piece of machinery — one library that every application could embed, so the conversions would be identical everywhere. That machinery is Open Color I O."

## Beat 2 — One Config to Carry the Answers (clip: beat2.mp4)
"The heart of Open Color I O is a single plain-text file: the config — config dot O C I O. A config writes down everything a production has decided about color. It lists the color spaces in play — the camera spaces, the working space, the display spaces — and for each one, the transform that connects it to a common reference. It assigns roles: this space is the scene-linear space, that one is for picking colors, this other one is data — masks, mattes, anything that is not color — and must never be converted at all. It describes the displays the studio owns and the views each display offers: the film-style rendering for the review screen, the plain log view for checking the shadows, the raw numbers for diagnostics. It can carry looks — named creative transforms that belong to the show, not to one shot. And it holds rules for guessing a file's space from its name, so a texture that arrives labeled is read correctly without asking. An application loads the config — usually pointed to it by a single environment variable — and from then on, every conversion it performs comes out of that one document. Ask Open Color I O to turn this space into that one, and it compiles the chain of transforms on the spot, optimized for the C P U or the G P U. Change the show, and you change the config. Not the software."

## Beat 3 — Born at a Studio, Given to the Industry (clip: beat3.mp4)
"Open Color I O began in two thousand and three, inside Sony Pictures Imageworks, as that studio's own answer to the problem. It earned its keep on the studio's films — Spider-Man Two, Surf's Up, Cloudy with a Chance of Meatballs, Alice in Wonderland — and in two thousand and eleven it was released openly, as version one. The work picked up an Academy Award for scientific and technical achievement, and the rest of the industry adopted it: compositors, renderers, paint tools, animation packages and game engines all embedded the same library, until the list of supporting applications ran from Nuke and Maya to Blender and Unreal Engine. In two thousand and nineteen the project moved to neutral ground, becoming the second project of the Academy Software Foundation — the same foundation that looks after Open E X R. No single studio owns the machinery anymore; the developers and companies who use it every day steer where it goes."

## Beat 4 — Version Two, and the Cargo (clip: beat4.mp4)
"Version two, released in twenty twenty-one, rebuilt the engine room: faster processing on the G P U, transforms described mathematically instead of only as lookup tables, and a proper system of displays and views, so the rendering an artist sees is declared in the config rather than left as a habit of one application. It is indifferent to L U T formats — whatever tables a studio already owns, it can read. And it did something quietly radical: it shipped finished configs inside the library itself. A studio still writes its own config for its own show — but a small team can now start from the built-in configurations, including the Academy's own Aces configurations, in two flavors: a compact one for computer graphics, and a fuller studio one that knows the cinema cameras. That last part matters, because a config is a vehicle, and its most important cargo deserves an episode of its own. Open Color I O is the plumbing. What flows through it, on most film productions today, is Aces — and Aces is next."

---

Draft facts, for the record: NO Wikipedia base exists for this
episode (the series' mapping, verified Dec 20, 2026: no English
Wikipedia article; the Wikidata item has zero Wikipedia
sitelinks). Primary sources, and what each anchors:

- OpenColorIO documentation, project overview
  (opencolorio.readthedocs.io): "a complete color management
  solution geared towards motion picture production with an
  emphasis on visual effects and computer animation"; "provides
  a straightforward and consistent user experience across all
  supporting applications"; "compatible with the Academy Color
  Encoding Specification (ACES) and is LUT-format agnostic,
  supporting many popular formats" — beat 4's L U T line.
  "OpenColorIO version 1.0 was released in 2011, having been in
  development since 2003"; the v1 films list (Spider-Man 2
  (2004), Surf's Up (2007), Cloudy with a Chance of Meatballs
  (2009), Alice in Wonderland (2010)) — beat 3. "OpenColorIO v2
  was in development from 2017 to 2020… released in January of
  2021" — beat 4's date, spoken only as the year.
- OpenColorIO documentation, "Authoring Configurations": the
  config's sections — header, environment (context variables),
  roles ("which color spaces should be used for common tasks";
  the spi-vfx example's roles include scene_linear, data,
  color_picking, reference), file & viewing rules, displays &
  views ("how color spaces should be viewed"), looks
  ("transforms used to adjust colors, such as to apply a
  creative effect"), colorspaces — beat 2's anatomy, in plain
  words. The config file is "usually named config.ocio".
- Linux Foundation press release, Feb 8, 2019, "Academy
  Scientific and Technical Award Winning OpenColorIO Joins
  Academy Software Foundation": "Initially developed by Sony
  Pictures Imageworks, OCIO… becomes the Foundation's second
  hosted project" (after OpenVDB); "Based on development
  started in 2003"; used on dozens of feature films including
  Spider-Man: Into the Spider-Verse — beat 3's stewardship and
  award lines. The narration's film list follows the OCIO
  documentation's own v1 list rather than the release's longer
  one.
- OpenColorIO 2.2 release notes (official documentation):
  built-in configs — "To use the OCIO CG Config for ACES, use
  this string: ocio://cg-config-v1.0.0_aces-v1.3_ocio-v2.1";
  the Studio Config likewise; "ocio://default… is currently
  the ACES CG Config" — beat 4's two flavors ("a compact one
  for computer graphics, and a fuller studio one"). The
  built-in configs are ACES 1.3-based in the 2.2–2.4 releases;
  the narration does not pin the Aces version inside them.
- The supported-applications grid at opencolorio.org (fetched
  Dec 20, 2026) lists Blender and Unreal Engine among OCIO
  applications — beat 3's "from Nuke and Maya to Blender and
  Unreal Engine". DaVinci Resolve does not appear in that grid,
  consistent with Episode 66's premise.

Disagreements and loose ends, flagged rather than resolved:
(1) **The open-source date is stated two ways.** Autodesk's
account of OCIO's modernization says it "became an open-source
project in 2010"; the official documentation dates the version
1.0 release to 2011. The narration follows the official docs
("released openly, as version one," in 2011) and does not use
the word "open-sourced" with a date. (2) **Version two's
release month.** The documentation overview says "released in
January of 2021"; the Academy Software Foundation announced
OCIO v2's availability on Feb 8, 2021. The narration speaks
only the year. (3) **The Sci-Tech award's year** is given as
2014 in Autodesk's forum account and not dated in the ASWF
press release; the narration names the award without a year.
(4) **Spoken forms** — "config dot O C I O" for the file name
config.ocio is this draft's proposal; production should confirm
it against the owner's ear, as with SMPTE's deliberate spelling
elsewhere in the series. The $OCIO environment variable is
described ("a single environment variable") but not spelled
out in the narration; its name belongs on screen, not in the
voice track. None of the config-syntax details (YAML structure,
transform operators, processor caching) are in the spoken text;
they are bookkeeping for production.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 40 to Episode 53; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 53 to Episode 55; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 55 to Episode 64; in-text references updated by topic. No teaching content, facts or hedges changed.
