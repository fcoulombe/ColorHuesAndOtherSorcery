# Episode 69 — What are ICC Profiles? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as the closing episode of the Color in Software section
(Episodes 64–69), commissioned the same day.

Placement: Episode 69, closing Color in Software. The episode
is the section's counterweight and its closing contrast: the
stills / print / desktop color-management world (ICC profiles,
a profile connection space at D50, device-by-device conversion)
set explicitly against the scene-referred pipeline world of
Episodes 64–68 (Open Color I O configs). The close is written
to end the section, not to promise what follows it.

Continuity: backward references only — C I E Lab and C I E
X Y Z are the fundamentals section's colorimetry; the Bradford
adaptation is named, not re-taught. The contrast with Open
Color I O is drawn from Episode 64, inside the same section.
Nothing from after Episode 69 is referenced, promised, or
treated as covered.

Spoken-text rules applied: plain speakable narration, series
tone. The consortium and its profiles are spoken "I C C";
the white point is spoken "D fifty"; the connection space is
introduced in full ("profile connection space") before any
shortening. Letter acronyms are spaced for the TTS voice
("C I E"). Numbers are written the way the narrator says them
("nineteen ninety-three", "a hundred and twenty-eight").
Narration as drafted: 798 words. Beat headers below are
planning aids for this draft only — they never reach the
screen.

Factual base (per the owner's standing direction): the
Wikipedia article "ICC profile" (fetched Dec 20, 2026), with
the companion article "Color management", behind both of them
the governing specification ICC.1:2022 (profile version 4.4),
which is also ISO 15076-1. The consortium's own published
material anchors the founding record. Every load-bearing claim
is traced below; the version-naming tangle in the sources is
flagged, not silently resolved.

## Beat 1 — The Desktop's Color Problem (clip: beat1.mp4)
"There is an older color-management world than the film one, and you have lived in it for years. In the early nineteen nineties, desktop publishing put a scanner, a monitor and a printer on every desk — and no two of them agreed about color. The red on the screen was not the red on the paper, and every vendor's fix was private. In nineteen ninety-three, eight companies — Adobe, Agfa, Apple, Kodak, Microsoft, Silicon Graphics, Sun and Taligent — founded the International Color Consortium to build one open answer: the I C C profile. A profile is a small file that writes down how one device, or one color space, actually behaves: which red its red is, how its tones ramp, where its gamut ends. The first profiles arrived in nineteen ninety-four, built on the profile format Apple had designed for its ColorSync system — and ColorSync adopted the shared format in return, which is how a consortium's file format became the desktop's common tongue."

## Beat 2 — The Profile Connection Space (clip: beat2.mp4)
"A profile never describes its device in the device's own terms alone. Every profile maps between its device's space and one shared reference: the profile connection space. The connection space is C I E Lab or C I E X Y Z — the colorimetry from the fundamentals of this series — anchored to a single reference white, D fifty, the graphic arts' standard daylight. So a conversion is never a direct leap from scanner to printer: the scanner's profile carries the image into the connection space, and the printer's profile carries it out the other side. Any two profiled devices can meet, because both have agreed to meet in the middle. Where the two ends were lit by different whites, a chromatic adaptation transform — the Bradford transform — translates between them. And the software that does this work, the color management module, is everywhere by now: ColorSync inside Apple's systems, Adobe's own engine inside Photoshop, and an open-source module called Little C M S carrying the same ideas onto every other platform. Profiles travel with the work, too: a jay-peg, a P N G or a P D F can carry its profile embedded in the file, so the image arrives with its own description attached."

## Beat 3 — Intents: Deciding How to Be Wrong (clip: beat3.mp4)
"No conversion between real devices can be perfect. The printer's gamut is smaller than the monitor's, and something has to give — so a profile carries not one mapping but several, one for each rendering intent: a declared policy for how to be wrong. Perceptual squeezes the whole gamut to fit, keeping the relationships between colors intact — the photograph's choice. Relative colorimetric keeps every color that fits exactly as it is, and clips the ones that cannot come along. Absolute colorimetric refuses even to adapt the white point, so one device can proof another, paper tint and all. Saturation protects vividness over accuracy, for charts and graphics that need to shout. The profile itself is a tidy binary object: a fixed header of a hundred and twenty-eight bytes, then a table of contents, then the tagged data — curves and lookup tables — with the letters A C S P written inside it as a signature, so software knows what it is holding. The format is still maintained today: the current specification, from twenty twenty-two, is profile version four point four — and the same text is published as an I S O standard."

## Beat 4 — Two Philosophies (clip: beat4.mp4)
"Set the two worlds of this section side by side, and the philosophies face opposite directions. An I C C profile describes a device — this scanner, that printer, your monitor — in the language of the connection space, at D fifty. It manages finished images: one conversion at a time, between two known ends. Its home is the still image — the photograph, the proof, the printed page. Open Color I O describes a pipeline instead: a configuration of scene-referred spaces, where the image is not finished at all — it is still light from a scene, passing through a dozen tools on its way to a rendering that happens once, at the very end. I C C asks: what is this device? Open Color I O asks: what is this production? Neither replaced the other, because they were never the same question. Your photo editor still converts through profiles while a film pipeline runs on configs, and a working artist crosses between the two worlds every day, usually without noticing. That is the real subject of this section: color in software is never automatic. Somewhere, somebody wrote down what the numbers mean — in a profile, in a config, in a settings page — and every tool downstream agreed to read it. When the colors are wrong, it is almost always because that agreement was never made."

---

Draft facts, for the record: Wikipedia base — "ICC profile"
(a profile "characterizes a color input or output device, or a
color space, according to standards promulgated by the
International Color Consortium"; mappings defined between the
device space and a profile connection space, "either CIELAB or
CIEXYZ"; the PCS reference illuminant "is a 16-bit fractional
approximation of D50", white point XYZ = (0.9642, 1.000,
0.8249); "Different source/destination white points are adapted
using the Bradford transformation"; initial release 1994;
latest release 4.4.0.0, May 2022; the specification is also
ISO 15076-1; profiles embed in JPEG, PNG, TIFF, PDF workflows
via the standards that reference them). Companion article:
"Color management". Governing specification: ICC.1:2022 =
profile v4.4 = ISO 15076-1 (per the series' mapping). Primary
and consortium sources, and what each anchors:

- International Color Consortium, published consortium
  material: "An industry consortium established in 1993 by
  eight industry vendors… Founders: Adobe Systems Incorporated,
  Agfa-Gevaert, Kodak Company, Microsoft Corporation, Silicon
  Graphics, Sun Microsystems, Inc., Taligent" (with Apple,
  named in the consortium's own history and every corroborating
  account — the eight are listed in full in beat 1); "The ICC
  Profile Specification is based on the Apple ColorSync profile
  format" — beat 1's heritage line, with ColorSync 2.0 adopting
  the ICC format as its own profile format (corroborated by
  the consortium's history and Apple's record).
- ICC.1 (the profile format specification): a profile opens
  with a fixed 128-byte header, followed by a tag table and
  tagged element data; the header carries the 'acsp'
  signature at a fixed offset; profiles hold separate
  transforms (AToB / BToA tags) per rendering intent, the four
  intents being perceptual, media-relative colorimetric,
  saturation and ICC-absolute colorimetric — beat 3 entire,
  in plain words. The narration's intent descriptions follow
  the specification's definitions (perceptual = gamut
  compression preserving relationships; relative colorimetric
  = in-gamut colors exact after white-point scaling,
  out-of-gamut clipped; absolute = no white adaptation, used
  for proofing; saturation = vividness prioritized).
- The article's standards list (JPEG / ISO/IEC 10918-1, PNG /
  ISO/IEC 15948, PDF / ISO 32000-2, TIFF/EP all reference the
  ICC profile specification) — beat 2's closing line: profiles
  are embedded in those file formats so the description
  travels with the image.
- Little CMS (lcms): the open-source color management engine
  implementing the ICC specification, distributed across
  platforms and embedded in a wide range of applications —
  beat 2's third engine, named without a project count (the
  project's own "used in hundreds of projects" phrasing was
  not relied on; see withheld claims).

Disagreements and loose ends, flagged rather than resolved:
(1) **The 1994 generation's name is a tangle.** Wikipedia's
infobox calls the initial release "1994 (ICCv2 'version
3.0')"; other records call the 1994 format version 1, with v2
following later in the decade. The narration says only "the
first profiles arrived in nineteen ninety-four" and assigns
no generation label to them. (2) **Version 4's date** is given
as December 2001 in Wikipedia ("the December 2001 ICCv4")
while some secondary sources date v4 to 2004 (its ISO
publication window); the narration does not date v4 at all —
it dates only the current specification (ICC.1:2022, v4.4),
on which the sources agree. (3) **The PCS white**: the
narration calls D50 "the graphic arts' standard daylight" —
D50 is a CIE standard illuminant approximating daylight,
adopted as the graphic arts viewing standard; the phrase is a
plain-words rendering, flagged here for precision. (4)
**Beat 4's contrast is the section's editorial frame**, built
from the two systems' documented designs (ICC: device
profiles, PCS at D50, output-referred stills workflows; OCIO:
scene-referred pipeline configs per Episode 64's sources) —
it is analysis, not a quoted claim, and no source is cited as
stating it in this form. Withheld from the narration entirely:
iccMAX (ICC.2), the next-generation architecture — a
preliminary specification, not the shipping standard this
episode teaches; device-link profiles (named in the article;
a specialization the stills/print story does not need);
profile classes beyond the device story (abstract, named-color
profiles); and the 'acsp' signature's historical expansion.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 45 to Episode 58; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 58 to Episode 60; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 60 to Episode 69; in-text references updated by topic. No teaching content, facts or hedges changed.
