# Episode 66 — What is Color in DaVinci Resolve? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 for the Color in Software section (Episodes 64–69),
commissioned the same day. First of the three application
episodes (66–68): each shows the same pipeline — working space,
transforms, display rendering — exposed a different way.

Placement: Episode 66, after "What is ACES?" (Episode 65).
Resolve is the deliberate counterpoint to Episode 64: where the
film world embeds a shared library and trades config files,
Resolve built the management into the application itself, and
offers Aces as one mode among its own. The differentiation from
Episodes 67 and 68 is the interface: here the pipeline is a
project settings page in a grading tool, met by a colorist.

Continuity: backward references only — the input / working /
output transform architecture is Episodes 64–65's, named as
such once ("the previous episode's system") for the Aces mode.
Nothing from after Episode 69 is treated as covered; the close
hands off only to the section's next tool, in general terms.

Spoken-text rules applied: plain speakable narration, series
tone. Aces is written "Aces" (spoken as a word); its spaces are
spoken "Aces C C T". Letter acronyms are spaced for the TTS
voice ("H D R"). Numbers are written the way the narrator says
them ("twenty twenty"). Product and menu names are spoken as
written ("DaVinci Wide Gamut", "DaVinci Intermediate", "Resolve
Color Management") — they are the application's own labels.
Narration as drafted: 794 words. Beat headers below are
planning aids for this draft only — they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "DaVinci Resolve" is a general software
article and thin for this topic (per the series' mapping); the
color substance is grounded in Blackmagic Design's own
material — the DaVinci Resolve 17 press release (Nov 9, 2020)
for the working space, and the DaVinci Resolve Reference
Manual's color management chapter as the governing document,
read through manual-based practitioner sources where the
manual's own PDF was not fetched directly. Every claim the
narration makes is traced below; version-sensitive labels are
flagged where the manual's wording has shifted between
releases.

## Beat 1 — The Grading Tool That Manages Itself (clip: beat1.mp4)
"DaVinci Resolve began life as a color grading system, and grading is where color management stops being a theory. The unmanaged way of grading is a quiet chaos: every clip sits in its own camera's encoding, the colorist grades what the monitor happens to show, and the moment the film is delivered to a different screen — a projector, a television, a phone — the grade becomes a rumor. Resolve's answer is to manage the whole project from a single settings page. Switch on Resolve Color Management, and the application takes over the three conversions every managed pipeline needs: it identifies what comes in, it decides where the grading happens, and it renders for whatever screen the work is going to. No external config file, no library to embed. The machinery is built into the tool itself, and the colorist meets it as three menus — input, timeline, output. It matters here more than anywhere else in this section: grading is the last creative pass, the place where a film's color is finally decided — and a decision is only as good as the numbers underneath it."

## Beat 2 — Three Color Spaces: In, Timeline, Out (clip: beat2.mp4)
"The first menu is the input color space: what each clip actually is. Resolve reads the camera metadata where it can — this clip is an A R R I log encoding, that one is a Sony one — and the colorist corrects the tag by hand where it cannot. The second menu is the timeline color space: the single working space the whole film is graded in, whatever the cameras were. Every node, every wheel and curve works in that space, so a timeline cut from five cameras behaves like one camera. Nothing is converted twice, and nothing is converted silently: for every clip, the colorist can see which space it arrived in and which space it is being graded in — the two facts the unmanaged workflow never wrote down anywhere. The third menu is the output color space: the deliverable — the screen the work is going to. And here is the payoff of the whole design: the grade itself is never baked to a screen. Grade once, in the timeline space. Then change the output from a Rec. seven oh nine television to an H D R master, and Resolve re-renders every one of the colorist's decisions for the new screen. The work survives the deliverable, because the deliverable was never the work."

## Beat 3 — DaVinci Wide Gamut, DaVinci Intermediate (clip: beat3.mp4)
"The default timeline space is Resolve's own, introduced with Resolve seventeen in twenty twenty: DaVinci Wide Gamut, with its companion encoding, DaVinci Intermediate. They are two halves of one design. The gamut is the container: Blackmagic built it larger than what cameras can capture — larger than Rec. twenty twenty, larger than A R R I's wide gamut, larger even than the A P one primaries Aces grades in — so footage from any source fits inside it without clipping. The Intermediate is how values are held inside that container: a log-style encoding, which spreads the code values the way grading tools like to feel them, keeping shadows and highlights workable across an enormous range. And because the space is the application's own, its tools are color-space aware: a qualifier, a window, a set of wheels knows what the numbers mean, and behaves the same way on every camera's footage. It is a space designed the way Aces designed its own — bigger than the work demands, so the work never has to think about the walls. One space, designed by the toolmaker, for the tool."

## Beat 4 — Or Speak Aces Instead (clip: beat4.mp4)
"Resolve also offers the alternative outright. Set the color science to Aces, and the same three menus become the previous episode's system, run by Blackmagic's implementation of it: each clip takes its camera's input transform, the timeline works in Aces C C T — the log grading space with the film-like toe — and the output is an Aces output transform aimed at the chosen screen. And for colorists who want the machinery visible, there is a third way to hold the same pipeline: build it by hand in the node graph. An input color space transform node at the head of the graph, the grade in the middle, an output transform node at the end — the managed pipeline, drawn as the node tree Resolve is famous for. One graded timeline can then be rendered out as a cinema master, a broadcast file and a streaming version, each re-rendered from the same decisions. Settings page, Aces mode, or a sandwich of nodes: the architecture underneath is the one this section keeps meeting. Identify the source. Work in one honest space. Render at the end, for the screen in front of you. Next, the same ideas in the tool that costs nothing at all."

---

Draft facts, for the record: Wikipedia base — "DaVinci
Resolve" (general software article; Blackmagic Design;
originally da Vinci Systems, 2004) — used for orientation only,
per the series' mapping, which directs this episode to the
vendor documentation. Primary and vendor sources, and what each
anchors:

- Blackmagic Design press release, "DaVinci Resolve 17"
  (Nov 9, 2020): "DaVinci Resolve color management adds
  features to simplify their workflow and improve image
  quality. DaVinci wide gamut and DaVinci intermediate are
  timeline color space and gamma settings that provide a
  universal internal working color space. It's larger than what
  cameras can capture, or BT.2020, ARRI wide gamut and even
  ACES AP1. Customers will never lose image data, no matter
  where it comes from." — beat 3 entire: the Resolve 17
  introduction date (spoken "twenty twenty"), the
  gamut/encoding split (Wide Gamut = the timeline color space,
  Intermediate = its gamma/encoding), and the size comparisons,
  which are Blackmagic's own claims and are narrated as such
  ("Blackmagic built it larger than…").
- DaVinci Resolve Reference Manual, color management chapter
  (the governing document; read via the manual's structure as
  reflected in Blackmagic's training material and
  manual-faithful practitioner guides, Dec 2026): Project
  Settings > Color Management offers Color Science choices —
  DaVinci YRGB, DaVinci YRGB Color Managed, ACEScc, ACEScct;
  in the managed mode, Input / Timeline / Output Color Space
  are separate settings; clips carry per-clip Input Color
  Space tags, auto-detected from camera metadata where
  available and overridable in the Media Pool; the Color Space
  Transform effect performs the same conversions as nodes
  (input CST → grade → output CST is the documented manual
  workflow). Beats 1, 2 and 4 are this model in plain words.
  The narration's "three menus" is the manual's input /
  timeline / output structure, not a claim about the settings
  page's literal layout in any one version.
- The same manual tradition: in ACES mode the timeline color
  space is ACEScct and deliverables are produced by choosing
  the ACES output transform (ODT) — beat 4's first half.
  Resolve's implementation historically exposes ACEScc and
  ACEScct color-science options; the narration names ACEScct
  only, as the mode's default timeline space.

Disagreements and loose ends, flagged rather than resolved:
(1) **Resolve Color Management's debut version.** Practitioner
sources state RCM "has existed since version 12"; Blackmagic's
own Resolve 17 release presents the 17-era system as a major
upgrade ("adds features to simplify"), not an introduction.
The narration dates only the DaVinci Wide Gamut / Intermediate
working space (Resolve 17, primary-sourced) and leaves RCM's
first version unspoken. (2) **Which Aces version Resolve
runs** has changed across Resolve releases (recent versions
advertise Aces 2.0 support); the narration pins no version —
beat 4 describes the architecture, which is stable across
them. (3) **Timeline working luminance** (a manual setting,
commonly raised to 10,000 nits in practitioner guides) is
withheld from the narration: it is a settings-page detail, not
architecture. (4) **Menu labels drift between versions**
("DaVinci YRGB Color Managed" vs "Resolve Color Management"
in secondary writing); the narration uses the long-standing
product name "Resolve Color Management" for the feature and
does not quote the dropdown text. (5) The unmanaged-grading
picture in beat 1 is the manual's own motivation for the
feature, stated generally; no specific production is claimed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 42 to Episode 55; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 55 to Episode 57; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 57 to Episode 66; in-text references updated by topic. No teaching content, facts or hedges changed.
