# Episode 32 — What is DLP? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as the first of the Displays and Projectors deep-dives
commissioned with the section expansion (decision R, Dec 20,
2026): the produced survey episodes stay as introductions, and
each technology then gets its own episode.

Placement: Episode 32, in the Projectors section
(Episodes 31–34), immediately after the Projectors survey
(Episode 31, produced) and immediately before
"What is 3LCD?" (Episode 33). It is the deep-dive the survey's
second beat promised: that beat lined DLP up in a few lines;
this episode takes the same machine apart.

What survives from the produced episode: almost nothing
verbatim, by design. The survey's beat 2 already spent its
lines — one chip, millions of mirrors, a spinning color wheel,
sequential color, rainbow fringes, three cinema chips — and
this draft recalls that lineup in one breath in beat 1 and
then goes well beyond it: the hinge and the light dump, the
weighted bit planes, the white segment's honest cost, pixel
shifting, and the light sources as DLP actually uses them.
The survey's beat 6 white-brightness warning is NOT repeated
here: beat 3 sets the white segment up and stops, because
Episode 33 teaches color brightness in full.

Continuity: this episode teaches one imaging technology. It
does NOT teach Color Light Output, the color-brightness
measure, or 3LCD's mechanism — Episode 33 owns all three, and
beat 3 hands the white segment to it deliberately unfinished.
It does not teach LCoS (Episode 34's subject, with its own
deep-dive later in the section), and it teaches no optics
or lens material: the lens is named only as the light's exit,
never explained — the Optics and Lenses section does not
start until Episode 44. It agrees with Episode 31 throughout:
chip
first, lamp second; lamp, LED and laser as the source family;
and the survey's laser-phosphor gamut and speckle lines are
left where they stand, not repeated. Backward references are
to produced episodes only.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("D L P",
"D M D", "X P R", "L E D", "R G B"); 3LCD appears in this
draft only in the closing handoff, spoken there as in the
produced survey ("three L C D"). Numbers are written the way
the narrator says them ("nineteen seventy-seven", "nineteen
eighty-seven", "nineteen ninety-nine", "eight point three
million"). Narration as drafted: 780 words, ≈5:15 at the
series' measured pace. Beat headers below are planning aids
for this draft only — they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia articles "Digital Light Processing" and "Digital
micromirror device" (both fetched Dec 20, 2026) as the base,
with Texas Instruments' own DLP/DMD documentation governing
where it speaks — the DMD construction and binary
pulse-width modulation record behind the DMD article's
citations, TI's XPR (eXpanded Pixel Resolution) chipset
documentation for pixel shifting, and the BrilliantColor
white paper for what TI claims for its multi-segment wheels.
The ProjectorCentral technology comparison (Powell, 2009) is
used only for the white segment's measured consequence, a
review-source claim flagged as such in the Draft facts. The
places where the sources disagree with each other are
flagged in the Draft facts, not silently resolved.

## Beat 1 — A Chip Covered in Hinged Mirrors (clip: beat1.mp4)
"The Projectors episode lined the technologies up side by side; this one takes D L P apart, down to the chip. At its heart sits the D M D, the digital micromirror device, from Texas Instruments. Its surface is a grid of tiny aluminum mirrors — several hundred thousand on small chips, millions on large ones — and each mirror stands for one pixel. Every mirror rides on a yoke, held by two thin torsion hinges that twist as it moves. Tilt one way, about twelve degrees, and the mirror sends light through the lens: that pixel is on, and bright. Tilt the other way, and the same light is thrown aside, onto a heat sink called a light dump: that pixel is off, and dark. There is no in-between position, and no dimmer. A mirror is a switch, nothing more — and everything D L P does with brightness and color is built from how fast, and how cleverly, that switch is flipped. Hold on to that: one mirror, two positions, no third option hiding anywhere."

## Beat 2 — Gray Built from Time (clip: beat2.mp4)
"That switch flips thousands of times a second, and gray comes from time. A frame is sliced into binary bit planes, each one weighted: the first lasts one unit, the next two, then four, then eight, doubling every step. For each plane, a mirror is simply on or off. Add up the planes where it stayed on, and you get its share of the frame: on half the time, mid gray; on a sliver of the time, near black; on the whole time, full white. Stack enough planes, split and spread through the frame so no long flicker survives, and the chip builds over a thousand shades — ten bits' worth — from a mirror that only knows two. The idea has a birthday. At Texas Instruments, Larry Hornbeck began work on deformable mirrors in nineteen seventy-seven, chasing an analog device that never quite worked. In nineteen eighty-seven he made the mirrors digital instead — bistable, on or off, stopped hard in each direction — and the D M D was born. That stubborn simplicity is the whole trick: do one thing perfectly, millions of times, very fast."

## Beat 3 — One Chip, a Wheel, and Color in Sequence (clip: beat3.mp4)
"One chip has to make color from white light, so most home projectors add a spinning color wheel. The wheel is a disc of colored segments — red, green, and blue at minimum, turning in front of the lamp, in step with the chip, sometimes at several times the frame rate. The picture is never full color at any instant: it is a red picture, then a green one, then a blue one, fast enough that your eye fuses them into one. Move your eyes quickly across a bright edge on a dark background, and the fusion breaks. Each color field lands in a slightly different place, because your eye kept moving while the projector stayed put, and for a split second the edge splits into red, green, and blue fringes. That is the rainbow artifact: not a flaw in the picture, but your moving eye catching the sequence. Many wheels add one more segment: clear white. It lets unfiltered light straight through, and the white number leaps — while saturated color gains nothing at all. Hold that cost in mind. The next episode takes the other road, and shows exactly what that shortcut does to color."

## Beat 4 — Three Chips, Shifted Pixels, and New Light (clip: beat4.mp4)
"Give D L P three chips, and the wheel disappears. A prism splits white light into red, green, and blue, sends each color to its own D M D, then recombines the three pictures into one, all colors at once — no sequence, no rainbows. That is the D L P Cinema design, deployed in theaters from nineteen ninety-nine, the design that carried movies from film reels to files. At home, the mirrors got help from motion: with X P R pixel shifting, a native nineteen twenty by ten eighty chip shifts its whole image by half a pixel, four times inside one frame, putting eight point three million addressable pixels on screen — the basis on which these projectors are sold as four K. The light itself changed, too. The classic pairing was a lamp behind that wheel. L E D sources need no wheel at all: red, green, and blue emitters switch electronically, in sequence. Laser phosphor keeps a spinning wheel, but a phosphor one: blue laser light serves as blue directly, and excites a yellow phosphor whose light is split for red and green. Pure R G B laser brings its own three colors, sequenced the same electronic way. Next, three L C D: no mirrors, no sequence, and a very different answer on color."

---

Draft facts, for the record: Wikipedia base — "Digital
Light Processing" (DLP is a set of chipsets based on optical
micro-electro-mechanical technology using a digital
micromirror device; originally developed in 1987 by Larry
Hornbeck of Texas Instruments; single-chip color via a color
wheel between a white lamp and the DMD, or via individual
LED or laser sources; wheel sectors in the primary additive
colors and in many cases white (clear), with newer systems
substituting cyan, magenta and yellow under BrilliantColor;
colors displayed sequentially, in early models one rotation
per frame, most systems now up to 10× the frame rate; the
rainbow effect as brief flashes of perceived red, blue and
green on high-contrast moving content or on a fast-moving
gaze, caused by the eye following motion while each color is
displayed at the same location for the whole frame; three-chip
systems split light with a prism, one DMD per primary,
recombined through the lens, found in higher-end home
theater, large venue and DLP Cinema systems; DLP Cinema
deployed and tested commercially since 1999, The Phantom
Menace the first movie entirely scanned and distributed to
theaters that year, the first commercial digital cinema
technology, approximately 85% market share worldwide as of
December 2011; XPR-era note in the Cons section: most modern
4K DLP projectors install only a Full HD DMD with a shifting
element) and "Digital micromirror device" (the DMD as the
MOEMS core of DLP; an array of millions of microscopic
mirrors, individually tilted many thousand times per second;
several hundred thousand mirrors in a rectangular array
corresponding to the pixels; mirrors individually rotated
±10–12° to an on or off state, on reflecting into the lens,
off directed elsewhere, usually onto a heatsink; grayscale
by toggling on and off very quickly, the ratio of on time to
off time determining the shade — binary pulse-width
modulation; contemporary chips up to 1024 shades of gray,
10 bits; mirrors of aluminum, around 16 micrometers across,
each mounted on a yoke connected to two support posts by
compliant torsion hinges; the TI project began as the
deformable mirror device in 1977 using micromechanical
analog light modulators, and the DMD was invented by Larry
Hornbeck in 1987). Primary and supporting sources, and what
each anchors:

- TI / DMD construction record (Hornbeck 1996 and the
  reliability and addressing literature cited by the DMD
  article): the aluminum mirror on a yoke over an SRAM cell,
  electrostatic addressing, every mirror moving at the same
  instant when the bias is removed — beat 1's hinge picture
  in plain words. The narration does not go below the hinge:
  SRAM cells, electrodes and bias voltage are bookkeeping
  here, not spoken text.
- Binary pulse-width modulation, worked in TI's own patent
  and controller literature (e.g. US 6,741,503; DLPC900
  documentation): a pixel's n-bit value is split into bit
  planes of relative durations 1, 2, 4, 8 … (2^0, 2^1, 2^2,
  2^3 in the 4-bit illustration, giving 16 equally spaced
  levels over 1/15, 2/15, 4/15, 8/15 of the period); longer
  bits are split and distributed through the field time to
  reduce artifacts — beat 2's weighted planes and its
  "split and spread" clause are this record in plain words.
  Beat 2's "over a thousand shades — ten bits' worth" is
  the DMD article's "up to 1024 shades of gray (10 bits)".
- TI XPR documentation and chipset data (DLP660TE /
  DLP470TE family; TI's XPR technology descriptions):
  XPR is TI's name — eXpanded Pixel Resolution — for an
  optical actuator that shifts the projected image by half
  a pixel between sub-frames. Two shipping forms matter:
  the 0.66-inch 2716×1528 chip shifted in 2 positions, and
  the 0.47-inch 1920×1080 chip shifted in 4 positions at
  240 Hz (four sub-frames per 60 Hz frame), each placing
  8.3 million addressable pixels on screen. Beat 4 teaches
  the 1080p 4-position form, the big consumer fact named
  in the commission, and the Draft facts record the
  2716×1528 form here so the narration is not read as
  claiming every XPR projector starts from 1080p.
- ProjectorCentral, "The Technology War: LCD vs. DLP"
  (Powell, 2009): when a color wheel has a white (clear)
  segment, the lumen output increases dramatically and the
  ANSI lumen rating rises sharply; most business-class DLP
  products carry white segments to boost the rating, most
  home-theater DLP products do not, because the segment can
  compromise color saturation and the balance of the image;
  on such a projector the white reading can run up to twice
  the sum of the red, green and blue readings. Beat 3's
  "the white number leaps — while saturated color gains
  nothing at all" is the qualitative half of this, and
  nothing more: the measured ratio and the color-brightness
  comparison itself are Episode 33's teaching, withheld
  here on purpose (see withheld claims).
- Laser-phosphor architecture, as documented across TI-
  ecosystem and manufacturer literature: a blue laser diode
  array is the pump and the blue source; blue light striking
  a spinning phosphor wheel is converted to yellow, and
  dichroic filtering splits that yellow into red and green;
  the wheel spins to spread heat. Beat 4's two sentences are
  the mainstream single-chip layout stated at that level —
  see disagreement (5) for the variants this compresses.
- DLP Cinema record (Wikipedia, from TI and trade sources):
  commercial deployment from 1999; June 1999, Star Wars:
  Episode I — The Phantom Menace, first movie entirely
  scanned and distributed to theaters, four theaters with
  digital projectors for its release; Toy Story 2 later in
  1999 the first movie entirely created, edited and
  distributed digitally. Beat 4 speaks only the deployment
  date and the film-to-files role; the named films are
  bookkeeping here (see withheld claims).

Disagreements and loose ends, flagged rather than resolved:
(1) **Mirror tilt is stated as a range, not a number.** The
DMD article gives ±10–12°; TI-era summaries variously say
10°, 12°, or ±12°. The narration follows the top of the
sourced range ("about twelve degrees") and asserts no exact
figure. (2) **Mirror size belongs to two eras.** The DMD
article's mirrors are "around 16 micrometers across"; the
DLP article gives DMD pixel pitch "5.4 μm or less" for newer
chips. Both are true of their generations; the narration
therefore speaks no mirror size at all, only counts
("several hundred thousand… millions"), on which both
articles agree. (3) **Switching speed has no single sourced
number.** The DMD article says "many thousand times per
second"; secondary TI coverage ranges from 5,000 to over
10,000 flips per second, and retail-era material goes far
higher. The narration keeps the Wikipedia wording
("thousands of times a second") and no draft number beyond
it. (4) **"Wobulation" and XPR are related, not identical.**
Wikipedia's DLP article explains the mirror-count gap with
"wobulation" — the older HP/TI term for a half-pixel
diagonal shift doubling the addressed resolution from a
half-count mirror array (the 960×1080 rear-projection era).
TI's current consumer term is XPR, with the 2-position and
4-position forms above; whether the result is "true 4K" is
disputed in the review literature — TI and the Consumer
Technology Association count individually addressable
pixels and accept it, reviewers note the pixels are neither
native nor simultaneous and overlap on screen. The
narration uses TI's current name (X P R), says
"addressable pixels" — TI's own careful wording — and
closes with "the basis on which these projectors are sold
as four K", which reports the marketing claim without
adopting or refuting it. (5) **Laser phosphor has more
than one layout.** The beat-4 form (blue direct, yellow
phosphor split into red and green) is the mainstream
single-chip design; segmented phosphor wheels that emit
red, green and yellow sequentially, and hybrid red-LED
designs, also ship. The narration describes the mainstream
form without claiming it is the only one; no variant is
named in the spoken text. (6) **The white segment and
BrilliantColor are separate mechanisms that sources blur.**
Wikipedia's DLP article presents white (clear) segments
and the later cyan/magenta/yellow substitution under
BrilliantColor in one paragraph; TI's BrilliantColor paper
is about recapturing lamp energy with additional color
filters and processing, not about the clear segment. The
narration keeps them apart by teaching only the clear
white segment and never naming BrilliantColor in the
spoken text. (7) **1977 was not the DMD.** Both Wikipedia
articles and Hornbeck's own accounts agree on the shape —
1977: TI's deformable-mirror project, analog modulators;
1987: Hornbeck's digital, bistable invention — but
secondary sources routinely compress this into "working on
the DMD since 1977". Beat 2 keeps the two dates as two
different devices, which is the sourced version.
(8) **The off state's destination is named three ways.**
The DMD article says "usually onto a heatsink"; the DLP
article quotes Barco's term "light dump" for the same heat
sink; the wobulation literature says "beam dump". The
narration carries the first two ("a heat sink called a
light dump") and treats them as one part, as the sources
do. (9) **DLP Cinema's 85% share is a dated figure.**
Wikipedia states it as of December 2011 in the cinema
section and "around 2011" in the introduction; no current
share is sourced. Beat 4 therefore claims the historical
role only, with its 1999 date, and no share number at all.

Withheld claims, with reasons: (a) **The color-brightness
measure and its numbers** — Color Light Output, the
white-versus-color lumen comparison, and Powell's
up-to-twice ratio: Episode 33's core teaching, set up by
beat 3 and deliberately not taught here, per the
commission's no-front-running rule. (b) **"35 trillion
colors" for three-chip systems** — a DLP.com marketing
figure carried by Wikipedia with no measurement behind it;
the narration says "all colors at once" and stops.
(c) **Current DLP Cinema market share** — only the 2011
figure is sourced (see disagreement 9); a present-day
share would be a guess. (d) **The named 1999 films** —
The Phantom Menace and Toy Story 2 anchor the cinema
record in the sources, but the narration's point is the
technology's role, and the film titles would spend words
the beat needs for XPR and light sources; recorded here
instead. (e) **Mirror pitch and size figures** (16 μm
mirrors, 5.4 μm pitch) — era-dependent and mutually
confusing without a generation attached (see disagreement
2); counts carry the beat. (f) **BrilliantColor's claimed
brightness gain (up to 50% in TI's white paper) and the
LED gamut claim (over 140% of NTSC, Samsung-era)** —
vendor and era claims respectively, neither needed by the
beats; the white paper is cited above only for what the
mechanism is. (g) **The first DMD product** — the DMD
article calls the 1990 DMD2000 airline ticket printer "the
first analog DMD product", a wording that sits awkwardly
against the same article's 1987 digital invention; the
episode's history beat ends at the invention, and the
printer is left out rather than narrated from a muddled
line. (h) **Laser speckle, lamp aging curves and
replacement costs** — speckle and lamp-versus-laser life
were already spent in Episode 31's beat 5; repeating them
here would repeat the survey, which the commission forbids.
(i) **Stuck-mirror failure modes** (white dots, seal
failure, the 2007–2013 glue issue in the DMD article) —
real and sourced, but service trivia, not color teaching;
left out. None of the addressing electronics, patent
numbers, chip part numbers beyond the XPR forms above, or
arithmetic in this section are in the spoken text beyond
what the narration itself states; they are bookkeeping for
production.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 25 to Episode 24; in-text references updated by topic. No teaching content, facts or hedges changed.

Reference update (Dec 21, 2026, FINAL 108-episode map): this episode's number is unchanged (24); in-text references updated by topic for the final order (Light at Episodes 35–43, Optics and Lenses at 44–51, Cameras at 52–57). No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 04:46 EST rulings): this episode moved from Episode 24 to Episode 26 — Screens (23) and CRT (24) now precede the Projectors survey (25), so the projector family runs 25–28. In-text references updated by topic (survey 23→25, 3LCD 25→27, LCoS 26→28). No teaching content, facts or hedges changed.

Section split (Dec 21, 2026, 04:56 EST ruling): this episode moved from Episode 26 to Episode 32 — "Displays and Projectors" split into Screens (22–30) and Projectors (31–34), and this episode sits in Projectors. In-text references updated by topic (survey 25→31, 3LCD 27→33, LCoS 28→34). No teaching content, facts or hedges changed.
