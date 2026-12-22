# Episode 67 — What is Color in Blender? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 for the Color in Software section (Episodes 64–69),
commissioned the same day. Second of the three application
episodes (66–68).

Placement: Episode 67, after "What is Color in DaVinci
Resolve?" (Episode 66). The differentiation is deliberate:
Resolve (66) is a grading tool with management built in as a
settings page; Blender is a general 3D tool whose color
management is literally Episode 64's library with a shipped
config — and its drama is not the pipeline's shape but its view
transform, the filmic rendering that taught a generation of
hobbyists what scene-referred means. Unreal (68) then shows the
same ideas inside a real-time renderer.

Continuity: backward references only — Open Color I O and its
config are Episode 64's, named as "the library from two
episodes ago"; Open E X R intermediates and the handoff to "the
previous episode's tool" for grading are plain facts, not
promises about later episodes. Nothing from after Episode 69
is treated as covered.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("H D R",
"Open E X R", "P N G"). "AgX" is spoken "Ag X" — flagged in
the Draft facts as a proposed spoken form. "sRGB" is spoken
"s R G B". Numbers are written the way the narrator says them
("twenty seventeen", "twenty twenty-three"). Narration as
drafted: 778 words. Beat headers below are planning aids for
this draft only — they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Blender (software)" is a general software
article and thin for this topic (per the series' mapping); the
color substance is grounded in the Blender Manual's "Color
Management" chapter (the vendor primary), the Blender 4.0
release notes for the AgX change, and Blender's own source
history for Filmic's 2017 arrival. Every load-bearing claim is
traced below.

## Beat 1 — The Pipeline Hiding in the Free Tool (clip: beat1.mp4)
"Blender is free, open source, and — this surprises people — color managed by the same machinery as the film industry. Blender's color management is built on Open Color I O: the library from two episodes ago ships inside it, together with a configuration that plays the config's usual roles. Images enter through named color spaces. Rendering and compositing happen in a scene-linear space. And what you see on the monitor is a view — a rendering of the scene, not the scene itself. Blender's working space is linear Rec. seven oh nine: the primaries of ordinary television, with the encoding curve removed, so that light in a render behaves like light in the world. Double the photons, and the values double. Add two renders of one lamp each, and you get the render of both lamps. Everything in this episode is that one design, wearing a friendly interface — the same architecture the last three episodes built, running on a laptop, at no charge. None of it is a plug-in or an afterthought, either: it is how the program handles every pixel of every render, whether the artist has ever asked a question about color or not."

## Beat 2 — Textures In, Renders Out (clip: beat2.mp4)
"The everyday discipline is the studio discipline. A color texture — a photograph wrapped around a model — arrives encoded for display, in s R G B, and Blender converts it into the linear working space before a single ray is traced; leave it unconverted and the render is quietly, mathematically wrong. Data that is not color at all — a normal map, a roughness map, a mask — is flagged non-color, so no transform ever touches it: managing color also means knowing what is not color. The render itself is kept in floating point, in the scene-linear space, and the intermediate file the manual recommends is Open E X R, which stores that scene exactly, with nothing rendered away. The artist also declares the display the view is computed for: most monitors are s R G B, an Apple display is Display P three, and the rendering is made for the screen actually in front of them. Save a P N G for the web, and the view is applied on the way out. Keep the E X R, and the scene survives intact — ready to be composited, or graded in the previous episode's tool, or rendered again for a screen that has not been invented yet. The file outlives the display."

## Beat 3 — Filmic: Teaching the View Manners (clip: beat3.mp4)
"For years, Blender's standard view was a plain conversion — and it showed. A scene-linear render holds far more brightness than any monitor, and the plain conversion clipped it flat: bright skies went white and featureless, lamps blew out into blobs, saturated colors skewed as they piled against the ceiling. In twenty seventeen, a contributor named Troy Sobotka gave Blender a different view transform: Filmic. Filmic treats the scene the way film treats light — a response that rolls highlights off gently instead of amputating them, keeps pleasing contrast through the middle tones, and lets bright colors desaturate the way cameras watch them desaturate. It became the default view, and a generation of Blender artists learned the lesson the film industry had learned before them, usually by wondering why their renders suddenly looked like photographs. The renderer had not changed. The view had. The render is not the picture. The picture is the render, rendered — through a transform somebody chose on purpose."

## Beat 4 — AgX, and Borrowing a Studio's Config (clip: beat4.mp4)
"Filmic kept one famous flaw: push a color hard enough — a neon sign, a saturated sunset — and on its way to white it would wander through hues that were never in the scene. In twenty twenty-three, Blender four replaced it as the default with Ag X, Sobotka's successor: some sixteen and a half stops of range, with overexposed colors heading toward white the way film and real cameras behave. Filmic remains in the list, marked deprecated, kept so old files still match themselves — an old file opens under the view it was made with, and still looks like itself. There is also a neutral view transform from the Khronos Group, built for product work, so a rendered material matches the s R G B color it was fed. And the film pipeline is one setting away: point Blender at a different Open Color I O config — through the standard environment variable — and it runs that configuration instead of its own, Aces configurations included, with the studio's spaces and views in its menus. The free tool was never outside the pipeline. It was the pipeline, with the price tag removed. Next, the same machinery at sixty frames per second."

---

Draft facts, for the record: Wikipedia base — "Blender
(software)" (general software article) — orientation only, per
the series' mapping, which directs this episode to the Blender
Manual. Primary sources, and what each anchors:

- Blender Manual, "Color Management" chapter (fetched Dec 20,
  2026): "Blender's color management is based on the
  OpenColorIO library. By using the same OpenColorIO
  configuration in multiple applications, the same color spaces
  and transforms will be available for consistent results."
  "Rendering and compositing is best done in scene linear color
  space… if we double the number of photons, the color values
  are also doubled" — beat 1. "The reference linear Color Space
  used is the linear color space with Rec. 709 chromaticities
  and D65 white point" — beat 1's working space. Textures:
  display-encoded formats "need to be converted to linear
  first"; "Images can also contain data that is not actually a
  color… should be marked as Non-Color Data" — beat 2. The
  Display Device setting ("sRGB: used by most displays…
  Display P3: used by most Apple devices") — beat 2's display
  line.
  "For intermediate files in production, it is recommended to
  use OpenEXR files. These are always stored in scene linear
  color spaces" — beat 2. View transforms: "AgX: A tone mapping
  transform that improves on Filmic… AgX offers 16.5 stops of
  dynamic range and desaturates highly exposed colors to mimic
  film's natural response to light"; "Filmic: …deprecated and
  is superseded by AgX which improves handling of saturated
  colors" — beat 4. "Khronos PBR Neutral: A tone mapping
  transform designed specifically for PBR color accuracy, to
  get sRGB colors in the output render that match as faithfully
  as possible the input sRGB base color" — beat 4. "Blender
  will use the standard OCIO environment variable to read an
  OpenColorIO configuration other than the default Blender one"
  — beat 4's config swap. The default config's color spaces
  include ACEScg — the narration's "Aces configurations
  included" refers to running an OCIO ACES config, the manual's
  own pointer ("OpenColorIO provides an ACES configuration
  file").
- Blender 4.0 release notes, Color Management (Blender
  Developer Documentation): "The AgX view transform has been
  added, and replaces Filmic as the default in new files. This
  view transform provides better color handling in
  over-exposed areas compared to Filmic. In particular bright
  colors go towards white, similar to real cameras." — beat
  4's change and date (Blender 4.0, November 2023; the
  narration speaks only the year).
- Blender source history: commit of June 10, 2017, "Color
  management: add Filmic view transform to Blender
  configuration" (Differential D2659), whose LUT configuration
  header reads "Filmic Dynamic Range LUT configuration created
  by Troy James Sobotka"; Filmic shipped in Blender 2.79
  (September 2017) — beat 3's arrival and author.

Disagreements and loose ends, flagged rather than resolved:
(1) **When Filmic became the default** is told two ways in
secondary sources — it arrived as an option in 2.79 (2017),
while the pre-4.0 default status is usually dated to the 2.80
generation. The narration dates only the arrival ("in twenty
seventeen… gave Blender a different view transform") and says
"it became the default view" without a version, which both
accounts support. (2) **AgX's authorship**: the transform is
Sobotka's design (his published work and the Blender pull
request record); the manual itself does not name an author.
The narration's "Sobotka's successor" follows the design
record, flagged here because the vendor manual is silent.
(3) **"Sixteen and a half stops"** is the manual's figure for
AgX's range; it describes the transform's designed latitude,
not a measurement of any scene — the narration keeps the
manual's hedge ("some sixteen and a half stops"). (4) **Spoken
form** — "Ag X" for AgX (the name is the chemical symbol for
silver, Ag, plus X) is this draft's proposal; production
should confirm it against the owner's ear. Withheld from the
narration: the Sequencer's separate color space setting, the
False Color diagnostic view, per-image "View as Render / Save
as Render" options, and the default config's full color-space
list — interface detail, not architecture.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 43 to Episode 56; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 56 to Episode 58; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 58 to Episode 67; in-text references updated by topic. No teaching content, facts or hedges changed.
