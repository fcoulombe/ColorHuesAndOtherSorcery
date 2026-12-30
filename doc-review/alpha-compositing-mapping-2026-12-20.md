# Alpha Compositing section — mapping against the current series structure

Mapping pass, Dec 20, 2026. Planning only: no script drafts, no
sections.json or records changes. Maps the parked 6-episode Alpha
Compositing section (plan: `alpha-compositing-section-plan-2026-12-20.md`)
against the series as it now stands.

**Structure used for this mapping** (owner Decisions F/H, Dec 20, 2026;
the Ep21 split production and its combined renumber pass are in flight
as this is written, so `build-tools/sections.json` on disk still shows
the pre-split combined-Codecs layout — the mapping uses the decided
41-episode structure): Fundamentals 1–6 · SDR 7–14 · HDR 15–21 (Ep21 =
HDR Color Data, the half-float half of the split) · Image Codecs 22–28
(22 Fundamentals, 23 TGA/JPEG/PNG, 24 Hardware Image Codecs, 25 BC7,
26 RGBM, 27 OpenEXR, 28 BC6H) · Video Codecs 29–34 (34 = H.273/CICP,
last) · Light, Optics and Perception 35–37 (Rainbow last) · Displays
and Projectors 38–40 · Paint 41. Produced today: 31 of 41 (the 9 codec
episodes at 22–25 and 29–33 are script-drafted only; Rainbow is
script-drafted only).

## Headline findings from the script audit

Three things the parked plan could not have known, because the scripts
did not exist yet when it was written:

1. **Alpha already exists in the series — as storage, never as
   behaviour.** PNG's draft beat 2: "P N G carries a full alpha
   channel: an opacity value for every pixel, beside the color." The
   Hardware Image Codecs draft: BC2/BC3 "spend the extra on
   transparency." The BC7 draft gives alpha a whole beat (Beat 4 —
   "Alpha, and the Family": three alpha treatments). RGBM (produced)
   uses alpha as the carrier for its multiplier — "the one channel you
   were not using: alpha." And BC6H (produced) defers the topic in so
   many words: "There is no alpha channel. B C six H is color only.
   Alpha belongs to B C seven… and HDR data that truly needs an alpha
   channel goes elsewhere — usually plain half float." No produced or
   drafted episode anywhere covers transparency, draw order, sorting,
   or Porter-Duff (grep across all scripts and drafts: zero hits).
   The section is not filling a gap in coverage of the *channel*; it
   is the missing payoff for at least five episodes that already
   store, spend, or defer alpha.

2. **Linear vs Gamma Blending is already half-taught.** Ep8 (sRGB
   Texture) Beat 3 is literally titled "sRGB Framebuffer Blending"
   and teaches the core lesson in full: the GPU "decodes the stored
   pixel back to linear, blends it with the incoming color, and
   re-encodes the result on store… Blend in encoded space instead,
   and translucent overlaps come out too dark, with a visible fringe
   where they meet." Ep7's production header cross-references the
   same material. Episode A6 therefore cannot be the introductory
   treatment the parked plan scoped — it has to be the
   compositing-specific deepening (src-over weighted by coverage in
   gamma space, why the fringe is worse with alpha than with opaque
   blending, why editors and UI toolkits still do it), explicitly
   framed as returning to Ep8. Ep13 (Y′CbCr Texture) even leaves a
   spoken hook hanging: plug a frame into a linear pipeline — "light
   it, blend it, composite it — and you owe one more step."

3. **OpenEXR (Ep27) covers the substrate, not the concept.** Its
   Beat 2 covers arbitrary named channels — "depth, motion vectors,
   mattes" — grouped into layers "a compositor can reach in and
   rebalance," and Beat 3 covers deep data: "Composite deep images,
   and the layers settle in depth order on their own — no hand-drawn
   mattes, no fringes where transparent things overlap." But the word
   "alpha" appears exactly once in the episode (Beat 4, as RGBM's
   carrier channel). EXR never names alpha as a channel or explains
   coverage. So the dependency runs the other way from what one might
   assume: the alpha episodes build on EXR's channel/layer/deep
   material, and EXR's deep-compositing beat is a forward payoff that
   only fully lands once Painter's Algorithm exists. (One correction
   to a natural assumption: Ep27 does **not** state OpenEXR's
   premultiplied-alpha convention — Premultiplied Alpha cannot lean
   on it as aired material, only on the channel model. Likewise
   Ep20 Swapchain contains no composite-alpha content at all —
   `VkCompositeAlpha` and its pre-multiplied mode are a gap in the
   series, not a foundation A4 can cite.)

## 1. Per-episode dependency map

Numbering below is the current 41-episode structure. "Builds on" =
material the episode needs the viewer to already have; "hands off /
referenced by" = existing episodes that point at it, defer to it, or
pay off from it.

### A1 — What is Alpha?
- **Builds on:** Ep2 (color as channels of numbers — though Ep2's
  script never mentions alpha; A1 fills exactly that hole) · Ep23
  TGA/JPEG/PNG draft (alpha as a stored per-pixel opacity value —
  the only place the series defines it today) · Ep26 RGBM (alpha as
  "the channel you were not using," already demystified as a data
  slot) · Ep28 BC6H (the spoken deferral: alpha "belongs to" BC7 /
  plain half float).
- **Hands off to / referenced by:** the BC7 draft's Beat 4 (three
  alpha *treatments* that presuppose the coverage concept A1
  defines) · the Hardware Codecs draft's BC2/BC3 transparency bits ·
  every other alpha episode (A1 carries the straight-vs-
  premultiplied fork the parked plan hangs A4 on).

### A2 — Painter's Algorithm
- **Builds on:** A1 (coverage is what gets sorted and stacked) ·
  nothing else in the series — draw order and sorting are entirely
  uncovered today (verified: zero hits across all scripts/drafts).
  This is the section's one truly foundation-free episode.
- **Hands off to / referenced by:** A3 (src-over is painter's
  algorithm with better maths) · Ep27 OpenEXR Beat 3, backwards —
  deep data ("layers settle in depth order on their own") is the
  modern escape from painter's sorting failures, and only reads as
  an *answer* once A2 has posed the problem.

### A3 — Porter-Duff: Src-Over and Friends
- **Builds on:** A1 + A2 · Ep27 OpenEXR Beat 2 (layers a compositor
  rebalances — Porter-Duff is the algebra those compositors run) ·
  Ep21 HDR Color Data (the float buffers the operators run in:
  RGBA16F, "sampled, filtered and blended natively by the hardware").
- **Hands off to / referenced by:** A4 and A5 (both are
  specialisations of the operator family) · Ep27's deep-compositing
  beat, again backwards (deep compositing *is* repeated src-over
  over depth-sorted samples).

### A4 — Premultiplied Alpha
- **Builds on:** A3 (premultiplication is src-over with the multiply
  done early) · Ep21 HDR Color Data (filtering of float data — the
  filtering argument for premultiplication needs Ep21's "filtered
  natively" material and Ep8's sampling-in-linear treatment) · Ep27
  OpenEXR's channel/layer model (mattes and layers are where
  premultiplied data actually lives in production files) — with the
  caveat above: EXR's own premultiplied convention is *not* stated
  in Ep27, so A4 introduces it rather than recalling it · Ep26 RGBM
  (color already scaled by a value stored in alpha is one step
  from color already multiplied by alpha — the closest existing
  intuition pump).
- **Hands off to / referenced by:** Ep8 Beat 3's fringe (premultiplied
  filtering is the other half of why fringes happen) · Ep20
  Swapchain — not as aired (no composite-alpha content), but A4 is
  the episode that would finally explain the swapchain's
  pre-multiplied composite-alpha mode if a future splice or
  cross-reference ever wants it.

### A5 — Additive and Blend Modes
- **Builds on:** A3 (blend modes are the operator family generalised)
  · Ep35 Light and Perception (additive mixing of primaries —
  additive blending is literal light addition, and Ep35 is where
  the series establishes that light adds) · Ep21 HDR Color Data
  (its finishing-chain passage names bloom — additive glow is the
  HDR pipeline's everyday use of the mode).
- **Hands off to / referenced by:** Ep41 Paint, in either direction —
  Paint Beat 3 is layer multiplication in the physical world ("Add
  a second layer, and the absorptions multiply"), the direct cousin
  of the multiply/screen family. Placed before Paint, A5 sets up
  Paint's closing contrast (screen math vs pigment physics); placed
  after it, A5 can cite it backwards. This is the only dependency
  in the section whose direction flips with placement.

### A6 — Linear vs Gamma Blending
- **Builds on:** Ep8 sRGB Texture, Beat 3 above all (see finding 2 —
  the framebuffer version of this lesson is already taught in full;
  A6 is the alpha-weighted treatment and must be scoped that way or
  it duplicates) · Ep7 SDR (transfer functions; its header already
  cross-references linear blending) · Ep13 Y′CbCr Texture (the
  spoken "blend it, composite it" hook) · A4 (gamma-space blending
  and straight-alpha filtering produce the same fringe by different
  routes; A6 closes the section by separating them). Series wording
  rule applies throughout: "blend in gamma space," not "blend in
  encoded space."
- **Hands off to / referenced by:** nothing existing points forward
  to it; it is a capstone that closes the Ep8 thread. If the section
  is placed mid-series, A6 is also the natural bridge out — every
  later episode that says "linear" (Ep21 if alpha precedes it, the
  displays block) inherits its conclusion.

## 2. Placement options, priced

Blast radius counts episodes whose flat number changes (numbers drive
intro/outro card hues, so every renumbered *produced* episode needs
cards regenerated and a rebuild; planned/drafted episodes cost a
records edit only). Live-chain exposure: only Ep1–Ep20 are published
on YouTube; RGBM, BC6H and CICP are staged Unlisted with a re-stage
already pending — no option below touches Ep1–Ep20's numbers, so no
option breaks anything live.

### (a) After HDR — insert at 22 (the parked plan's proposal)
Alpha runs 22–27; Image Codecs shift to 28–34, Video Codecs 35–40,
Light/Optics 41–43, Displays 44–46, Paint 47.
- **Blast radius: 20 episodes renumbered, 10 of them produced**
  (RGBM, OpenEXR, BC6H, CICP, Light, Optics, Displays ×3, Paint) —
  10 card regenerations + rebuilds, plus records edits for the 9
  codec drafts and Rainbow.
- **For:** honours the parked rationale — compositing is what Ep21's
  linear float data is *for*, and A3/A4 sit immediately downstream
  of the float episode they lean on. Alpha arrives while HDR is
  fresh.
- **Against:** the dependency audit kills it. At 22, the section
  precedes *every one* of its storage-side foundations: PNG's alpha
  (23), BC2/BC3's transparency bits (24), BC7's alpha beat (25),
  RGBM's carrier channel (26), BC6H's deferral (28), OpenEXR's
  channels/mattes/deep data (27) all become forward references —
  the section would have to introduce alpha storage cold and then
  have five later episodes re-introduce pieces of it. It also wedges
  six episodes between Ep21 and the codec block, breaking the
  HDR-data → formats through-line the split was just produced to
  create (OpenEXR's produced closing handoff already strains across
  one boundary). The proposal was made before any codec script
  existed; the drafts changed the facts it rested on.

### (b) After Video Codecs — insert at 35
Alpha runs 35–40; Light/Optics shift to 41–43, Displays 44–46,
Paint 47.
- **Blast radius: 7 episodes renumbered, 6 of them produced**
  (Light, Optics, Displays ×3, Paint — all produced but none
  published or staged yet, so the cost is cards + rebuilds only;
  Rainbow is drafted-only).
- **For:** every dependency in §1 is satisfied in order, with the
  heaviest ones (PNG, BC7, RGBM, BC6H, OpenEXR) immediately behind
  it — the section opens while "alpha the stored channel" is fresh
  and converts it into "alpha the behaviour." The series' arc reads
  as one pipeline: what color is → how it's encoded → how it's
  stored → **how it's combined** → how light works → how it's shown
  → how paint does it physically. A5 still lands before Paint, so
  the blend-modes → subtractive-mixing handoff keeps its forward
  direction. The closing movement (Light → Displays → Paint) stays
  intact after it.
- **Against:** it delays the perception/displays tail by six slots
  (see §4), and it separates Ep21's float material from A4 by
  thirteen episodes — the premultiplied-filtering argument has to
  reach back across the codec block rather than across one
  boundary. A real cost, but a recall, not a forward reference.

### (c) At the end — append at 42–47, after Paint
- **Blast radius: zero.** No renumbering, no card regeneration, no
  rebuilds; records gain six planned entries.
- **For:** cheapest by far; A5 can cite Paint's subtractive layer
  multiplication backwards (the one dependency that improves in
  this direction); the section can be produced whenever it is
  ready without touching anything that exists.
- **Against:** it un-ends the series. Paint was deliberately made
  the closer (Decision G) — a physical-world finale after the
  displays block. Six graphics-programming episodes after it read
  as an appendix, not a conclusion, and the new actual finale
  becomes Linear vs Gamma Blending — a (good) bug-fix episode, but
  a strange last word for the series. BC6H's spoken deferral of
  alpha and Ep13's "composite it" hook also hang unresolved for
  twenty episodes. And the mid-series position costs nothing
  narratively that the end position buys back: the section's
  dependencies all point *backwards* from 35 just as well as from
  42.

## 3. Recommendation

**Place the section at (b) — insert at 35, immediately after Video
Codecs (CICP) and before Light, Optics and Perception.**

The reasoning, plainly: the parked plan's after-HDR proposal was
written when the codec episodes were titles on a list. Now that
their scripts exist, the dependency direction is unambiguous — five
episodes store, spend, or explicitly defer alpha (PNG, Hardware
Codecs, BC7, RGBM, BC6H) and one builds the channel/layer/deep
substrate (OpenEXR), and all of them sit in the codec block. An
alpha section placed before them teaches against forward references;
placed after them, it is the payoff the codec block has been
promising. Option (b) buys that with the smallest renumber that
achieves it (6 produced episodes, none of them live or staged, all
already awaiting a re-stage-era rebuild), keeps the Light →
Displays → Paint closing arc intact, and keeps A5 upstream of Paint
so the section's one two-way dependency resolves in the forward
direction. Option (c)'s zero cost is real but buys only scheduling
convenience at the price of the series' designed ending; option
(a)'s cost is the highest *and* its narrative premise no longer
survives the scripts.

One scoping note that any placement inherits: A6 must be drafted as
the compositing-specific return to Ep8's blending beat, not a fresh
introduction to linear blending — that lesson is already in the
series, in those words.

## 4. Effect on the release-calendar tail

Grounding: `publishing/release-calendar.md` runs one feed slot per
Wednesday, keyed by episode number, and its current tail (Dec 20,
2026 addendum derivation) ends at Paint — Wed **Jul 14, 2027** in the
file's 40-episode numbering, with Rainbow holding no feed slot. The
in-flight split renumber (+1 from Ep22) moves that tail one week:
the 41-episode baseline this mapping assumes ends at Paint on Wed
**Jul 21, 2027**. (Phase 2 of the split pass owns the authoritative
re-derivation; the deltas below are relative to that baseline and
are exact under the calendar's own rule — every option adds the
same six Wednesdays to the series' total run; they differ only in
whose slots move.)

- **(a) Insert at 22:** alpha takes the six Wednesdays after Ep21 —
  Mar 17, Mar 24, Mar 31, Apr 7, Apr 14, Apr 21, 2027. Every episode
  from today's 22 onward (all 13 codec episodes, Light, Optics,
  Displays ×3, Paint) shifts six weeks later; Paint's slot moves
  Jul 21 → **Aug 25, 2027**. The feed run's end date moves six
  weeks, and twenty episodes' announced slots move with it.
- **(b) Insert at 35:** Episodes 1–34 keep their slots. Alpha takes
  Jun 16, Jun 23, Jun 30, Jul 7, Jul 14, Jul 21, 2027 (immediately
  after CICP's slot). Light, Optics, Displays ×3 and Paint each
  shift six weeks; Paint moves Jul 21 → **Sep 1, 2027**. Same
  end date as (c) — the six weeks are spent in the middle of the
  tail instead of after it.
- **(c) Append at 42:** nothing existing moves; Paint keeps
  Jul 21, 2027. Alpha runs Jul 28, Aug 4, Aug 11, Aug 18, Aug 25,
  Sep 1, 2027, and the series' feed run ends **Sep 1, 2027** —
  six weeks later than the current tail, with the extension
  entirely after the existing finale.

YouTube is unaffected by slot math in all three options (it
publishes when ready); the dates above are feed-platform dates
(Facebook/LinkedIn cadence), per the calendar's own split.

Decision (Dec 20, 2026): placement ruled — Alpha Compositing sits immediately after HDR, at Episodes 22–27 (the owner overruled the post-Codecs recommendation; his reason: HDR is already published).
Correction (Dec 20, 2026, final order ruling in the publishing chat): the after-HDR adjacency was superseded — Light/Optics/Perception and Displays and Projectors sit immediately after HDR; Alpha Compositing runs at Episodes 28–33.
