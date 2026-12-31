# Source anchors — What is SDR in DaVinci Resolve? (Ep162)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026), per the appendix production prep
sheet (doc-review/appendix-production-prep-2026-12-30.md, Ep162).

## Inheritance

This episode is the SDR half of the PRODUCED source episode
episodes/davinci-resolve-color ("What is Color in DaVinci Resolve?",
produced Dec 21, 2026 from the owner-approved draft). Beats 1–2 are
inherited substantially from that script; beat 4 inherits its close
arc (the grade is never baked; settings page / Aces mode / node
sandwich; "identify the source, work in one honest space, render at
the end"). Beat 3 is re-scoped for this pair episode: the
input→timeline→output mapping discipline only — the source
episode's beat 2 material on per-clip tags, corrected by hand, and
nothing converted twice or silently. The anchors below are carried
from the source episode's source.md, which is the authority for
every inherited claim.

## Substance sources (carried from the source episode)

- **The DaVinci Resolve manual, Color Management chapter**
  (Resolve 20 manual; the source episode was anchored on the
  Resolve 18 manual's color management chapter as recorded in its
  approved draft — written facts only). Resolve Color Management
  (RCM) is the tool's built-in management: from a single settings
  page the colorist declares an input color space, a timeline
  color space and an output color space, and the application
  performs the conversions between them. No external config file
  or embedded library is involved — the machinery is the tool's
  own. → beat 1's three menus; beat 3's declared mapping.
- **The RCM processing chain.** Per the manual's color management
  account: clips are identified by their input color space —
  Resolve reads camera metadata where it can, and the colorist
  can correct the tag per clip by hand — converted once into the
  timeline color space, where all grading operations (nodes,
  wheels, curves, qualifiers, windows) work, and rendered at the
  end through the output color space chosen for the deliverable.
  The grade lives in the timeline space and is not baked to the
  output: changing the output color space re-renders the same
  decisions for the new screen. → beat 2's "timeline cut from
  five cameras behaves like one camera"; beat 3's "nothing is
  converted twice, and nothing is converted silently"; beat 4's
  whole mastering argument and its television / web / phone fan.
- **DaVinci Wide Gamut / DaVinci Intermediate.** The manual's
  account, as carried from the source episode: the default
  timeline space, introduced with Resolve 17 in 2020, is
  Blackmagic's own — a gamut built larger than what cameras can
  capture, paired with DaVinci Intermediate, a log-style encoding
  that holds values inside that container and keeps shadows and
  highlights workable across a wide range; Resolve's tools are
  color-space aware within it. The episode states this at the
  source episode's level: larger than cameras capture, log-style,
  wide range. The source episode's comparative gamut claims
  (larger than Rec. 2020, ARRI Wide Gamut, AP1) are NOT repeated
  here. → beat 2.
- **ACES in Resolve (one sentence only).** The manual documents
  an ACES color-science mode in Resolve: the same input /
  timeline / output structure run through Blackmagic's ACES
  implementation, and the Color Space Transform node sandwich
  (input transform node, grade, output transform node) as the
  manual way to hold the same pipeline by hand. Per the rework
  proposal §6 decision 4, this episode keeps ONE sentence naming
  both as alternatives — no ACES encodings, transforms or depth.
  ACES is named factually as a system Resolve implements; it is
  never presented as an episode of this series. → beat 4's
  fifth sentence.
- **The SDR deliverable.** For SDR work the output color space
  names a Rec. 709 screen — the deliverable of this episode, per
  the prep sheet. The episode claims no specific output-menu
  preset names, gamma variants, or mastering settings beyond
  "a Rec. seven-oh-nine screen". → beat 3's close.

## Deliberately not claimed

- **No Dolby Vision or HDR10+ treatment, and no HDR depth at
  all** — beat 3 is re-scoped to the SDR mapping discipline;
  HDR mastering in Resolve is the pair episode's subject
  (Ep163, "What is HDR in DaVinci Resolve?", named by title in
  beat 4's close only).
- No claim that the node sandwich or the Aces mode is what most
  colorists use — both are presented, as the manual presents
  them, as possibilities.
- No version-specific claims beyond Resolve 17 / 2020 for
  DaVinci Wide Gamut / DaVinci Intermediate (carried from the
  source episode); no Resolve 20 feature claims are made.
- No spoken episode numbers anywhere; the previous episode is
  referenced by topic ("the pipeline from the previous episode")
  and the next by title only.
