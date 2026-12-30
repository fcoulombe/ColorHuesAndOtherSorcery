# Displays expansion plan — Decision R (Dec 20, 2026, late evening)

Owner decision: the produced **Projectors** and **Screens**
episodes STAY as survey/intro episodes, and the display
technologies each get a full episode of their own. As first ruled
(Decision R), seven deep-dives were inserted around the surveys;
amendment 1 the same evening added Shutter Speed (42), ISO (44)
and Contrast (45) to Photography and Cameras; amendment 2 added
**Display Calibration** (34) closing the section; amendment 3
(FINAL) added a standalone **CRT** episode (23) as the first of
the technology episodes and split the combined MicroLED and
Plasma episode into **Plasma** (32) and **MicroLED** (33),
standalone. The section grows 3 → 13 episodes (22–34); the
series lands at **101 episodes**, Rainbow the finale at Ep101.

Records state after this pass: `build-tools/sections.json` (101
episodes, 15 sections), series map, Context.md, publishing
checklist, release calendar and the TOC record all carry the
101-episode order. The six deep-dive drafts (DLP, 3LCD, LCoS,
LCD and Mini LED, QLED, OLED) were written Dec 20, 2026 and
renumbered with the section (doc-review/ep25-dlp … ep31-oled
script drafts); the CRT, Plasma, MicroLED and Display
Calibration drafts are commissioned separately. Cards were
regenerated for the nine produced episodes whose numbers
changed (Projectors 24, Screens 28, Optics and Lenses 40,
RGBM 63, OpenEXR 64, BC6H 65, CICP 71, Paint 72, Light and
Perception 98); finals are NOT re-joined in this pass — the Mac
rebuilds own the re-joins, as in the Phase 2 renumber.

## New Displays and Projectors map (22–34)

| # | Episode | Status |
|---|---------|--------|
| 22 | Display Fundamentals | produced, unchanged |
| 23 | What is CRT? | NEW (slug `crt`, amendment 3) |
| 24 | Projectors Technology | produced survey — STAYS (was 23) |
| 25 | What is DLP? | NEW (slug `dlp`) |
| 26 | What is 3LCD? | NEW (slug `3lcd`) |
| 27 | What is LCoS? | NEW (slug `lcos`) |
| 28 | Screens Technology | produced survey — STAYS (was 24) |
| 29 | What is LCD and Mini LED? | NEW (slug `lcd-mini-led`) |
| 30 | What is QLED? | NEW (slug `qled`) |
| 31 | What is OLED? | NEW (slug `oled`) |
| 32 | What is Plasma? | NEW standalone (slug `plasma`, amendment 3) |
| 33 | What is MicroLED? | NEW standalone (slug `microled`, amendment 3) |
| 34 | What is Display Calibration? | NEW (slug `display-calibration`, amendment 2) — closes the section |

## Cross-cutting scoping rulings

- **Color brightness (white vs color)** — the Projectors survey's
  beat 6 ("White brightness is not color brightness") is scoped
  into **Ep26 3LCD, beat 3**, as the DLP-comparison payoff: 3LCD's
  simultaneous color is exactly the architecture where color light
  output equals white light output. Ep25 DLP beat 2 sets up the
  premise (the wheel's white segment) so the payoff has both sides.
  No separate color-brightness episode.
- **Projector light sources** — the survey's beat 5 (UHP lamp, LED,
  laser-phosphor, RGB laser, laser speckle) gets no standalone
  episode; the depth is scoped **across DLP / 3LCD / LCoS as each
  architecture uses them**: DLP takes the wheel-era lamp → LED /
  laser sequential color (which deletes the wheel) and RGB-laser
  speckle; 3LCD takes the lamp heritage → laser-phosphor mainstream;
  LCoS takes laser-phosphor as fitted to home-cinema models. Every
  claim in survey beat 5 lands in at least one deep-dive.
- **Surveys are not re-cut.** Each deep-dive opens with a backward
  reference only ("the survey lined the three chips up side by
  side; this episode takes one apart") — no front-running, per the
  series rule.
- The Screens survey's beat 6 name-checks IPS/VA with no detail
  (its source sections in the manuscript were bare headings). The
  panel-variant depth is scoped into Ep29 beat 2 and must be
  sourced from Wikipedia at drafting time, not from the manuscript.

## Ep23 — What is CRT? (slug `crt`)

Added by amendment 3 (Dec 20, 2026): a standalone CRT episode,
FIRST among the technology episodes, right after Display
Fundamentals. Seed: the CRT material inside the produced
Display Fundamentals episode (the tube as the original display
technology) and the book manuscript's Displays chapter.

Beats:
1. **The Tube** — an electron gun painting phosphors inside a
   vacuum tube; shadow mask and aperture grille keeping the
   three beams on their own phosphor dots.
2. **The Scan** — the raster: line by line, field by field;
   interlace, refresh, and why a CRT flickers on camera but
   not to the eye.
3. **Color on the Tube** — phosphor triads, purity and
   convergence, degaussing; the warm, forgiving color of the
   broadcast era.
4. **Why It Ruled, Why It Left** — blacks, motion and latency
   nothing flat has quite matched, against size, weight and
   power; the flat-panel takeover.

Primary Wikipedia source: **"Cathode-ray tube"**.
Draft commissioned separately (not part of the original seven
deep-dive outlines below).

## Ep25 — What is DLP? (slug `dlp`)

Seed: Projectors beat 2 — "D L P builds the picture with mirrors"
(DMD, millions of tilting mirrors, one chip + color wheel,
sequential color, rainbow fringes, three-chip cinema).

Beats:
1. **A Chip Full of Mirrors** — the DMD as a MEMS device: one
   micromirror per pixel on a hinge, electrostatic tilt; grayscale
   is time, not voltage — pulse-width modulation at thousands of
   switches per second.
2. **Color in Sequence** — the single-chip design: the spinning
   color wheel (RGB segments, the clear/white segment), sequential
   color fused by the eye; the rainbow effect (color breakup) —
   who sees it, and why eye movement triggers it.
3. **Three Chips, No Wheel** — cinema DLP: one DMD per color
   behind a prism, no wheel and no rainbows; DLP Cinema's takeover
   of film projection as the proof of the architecture.
4. **Pixel Shifting and the Modern DMD** — XPR pixel-shifting to
   4K from smaller chips; LED and RGB-laser sequential color
   deleting the wheel (and bringing laser speckle with it); the
   mirror off-state leak that caps native contrast.

Adds beyond the survey beat: the PWM grayscale mechanism, wheel
segment layouts, the physiology and fixes of the rainbow effect,
3-chip optics in depth, pixel shifting. The survey names all of
these in ~40 seconds; the episode gives each its mechanism.
Primary Wikipedia sources: **"Digital Light Processing"**,
**"Digital micromirror device"**.

## Ep26 — What is 3LCD? (slug `3lcd`)

Seed: Projectors beat 3 — "Three L C D takes the opposite route"
(white split into RGB, one panel per color, prism recombination,
no rainbow effect, color brightness equals white brightness;
trade-offs: softer blacks, visible pixel grid).

Beats:
1. **Split the White** — dichroic mirrors dividing the white beam
   into red, green and blue paths; one transmissive LCD (HTPS)
   panel per color shaping its channel.
2. **Three Panels, One Prism** — the X-cube prism recombining the
   three channels into one picture; simultaneous color — all three
   colors at full duty cycle, all the time — which is why there is
   no rainbow effect to fix.
3. **Color Brightness Is the Brightness** — the payoff beat: with
   no white shortcut in the path, color light output equals white
   light output; set against single-chip DLP's white segment
   (Ep24's premise, the survey's beat-6 warning cashed in); the
   Color Light Output measurement and why the spec exists.
4. **The Trade-offs** — native contrast limits, three-panel
   convergence, dust on the open light path, panel heat and aging
   (inorganic panels as the answer); where 3LCD wins anyway
   (brightness per dollar, classrooms and boardrooms).

Adds beyond the survey beat: dichroic splitting and panel
technology in depth, the full color-brightness argument with its
measurement standard, convergence/dust/aging failure modes.
Primary Wikipedia sources: **"3LCD"**, **"LCD projector"**.

## Ep27 — What is LCoS? (slug `lcos`)

Seed: Projectors beat 4 — "L Co S is the reflective cousin"
(liquid crystal on a silicon mirror, best native contrast and
deepest blacks, smooth film-like image, costs more, usually less
bright).

Beats:
1. **Liquid Crystal on a Mirror** — the reflective architecture:
   an LC layer over a silicon backplane mirror; light traverses
   the layer twice, so a thin layer modulates like a thick one.
2. **Why the Blacks Win** — the normally-black mode and the high
   pixel fill factor (the circuitry hides under the mirror): no
   visible pixel grid, the smooth film-like image, and the best
   native contrast of the three projector chips.
3. **Two Brand Names, One Idea** — Sony SXRD and JVC D-ILA as
   implementations of the same LCoS family (Canon REALiS as the
   third name-check); what actually differs between them.
4. **The Price of Smooth** — cost, the brightness ceiling against
   DLP and 3LCD, panel response and motion handling; laser-phosphor
   light in home-cinema models; where LCoS lives (home cinema,
   near-eye displays).

Adds beyond the survey beat: the double-pass optics, fill factor
as the hidden variable behind both the contrast and the smooth
image, the vendor implementations, response-time limits.
Primary Wikipedia source: **"Liquid crystal on silicon"**.

## Ep29 — What is LCD and Mini LED? (slug `lcd-mini-led`)

Seeds: Screens beat 2 — "Start with the classic L C D" (constant
backlight, crystals twisting like shutters, black is dark grey,
cheap/bright/no burn-in) — and beat 3 — "Mini L E D keeps the same
L C D panel" (thousands of tiny LEDs, hundreds of local dimming
zones, blooming).

Beats:
1. **Shutters in Front of a Lamp** — the full LCD stack: backlight,
   rear polarizer, the LC layer twisting with voltage, color
   filters, front polarizer; why the shutter never fully closes
   and black is a dark grey — the contrast ceiling is structural.
2. **Panels Within the Family** — TN, IPS and VA: the alignment
   variants behind the survey's closing name-check; viewing
   angles, native contrast and response as the three-way trade.
3. **Mini LED: A Thousand Dimming Zones** — the backlight shrinks
   to thousands of tiny LEDs grouped in local dimming zones that
   follow the picture; zone counts, dimming behaviour, and the
   HDR highlight jump over edge-lit LCD.
4. **Blooming** — the halo: light spilling across zone boundaries
   around bright objects on black; the zone-count race and its
   economics; where LCD + Mini LED still wins (peak brightness,
   price, no burn-in).

Adds beyond the survey beats: the complete layer stack, the panel
variants with real depth (unsourced in the manuscript — Wikipedia
carries this beat), dimming-zone behaviour, blooming mechanics.
Primary Wikipedia sources: **"Liquid-crystal display"**,
**"LED-backlit LCD display"** (local dimming / Mini-LED material;
confirm the Mini-LED article title in the mapping at drafting).

## Ep30 — What is QLED? (slug `qled`)

Seed: Screens beat 4 — "Q L E D is still an L C D underneath"
(quantum dot film, size sets color, blue absorbed and re-emitted
as pure red/green, wide gamut and brightness, black level still
the backlight's).

Beats:
1. **Dots Whose Size Is Their Color** — quantum confinement:
   nanocrystals so small that their diameter sets the emission
   wavelength; near-perfect spectral purity, tuned by growing the
   dot, not by filtering.
2. **A Film in the Light Path** — the QD enhancement film over a
   blue LED backlight: blue passes through to serve as the blue
   channel itself, the dots convert the rest into pure red and
   green; gamut to full DCI-P3 and past it, at high brightness,
   with no burn-in.
3. **A Brand, Not a Panel** — QLED is a marketing name for an LCD
   with a QD film: the black level and contrast are still the
   LCD's (Ep28's ceiling); the survey's "family name" warning
   cashed in — read the mechanism, not the badge.
4. **Dots Meet Emissive: QD-OLED** — quantum-dot color converters
   printed over blue OLED pixels: conversion instead of a film,
   per-pixel light instead of a backlight (bridge to Ep30);
   cadmium-free dots as the manufacturing footnote.

Adds beyond the survey beat: the confinement physics, the film's
optics (blue as a channel, not just a pump), the brand/mechanism
disentangling, and the QD-OLED bridge the survey could only
name-check inside its OLED beat.
Primary Wikipedia source: **"Quantum dot display"** (the "QLED"
term article redirects there — confirm at drafting).

## Ep31 — What is OLED? (slug `oled`)

Seed: Screens beat 5 — "O L E D throws the backlight away"
(every subpixel its own light, perfect blacks, infinite contrast,
instant response; ABL; burn-in; WOLED's white subpixel vs QD-OLED).

Beats:
1. **Every Pixel Its Own Light** — the organic emissive stack:
   injected charges recombining in organic layers; per-pixel
   on/off, true black, infinite contrast, near-instant response.
2. **The Brightness Ceiling** — ABL, the auto brightness limiter:
   why full-screen white dims while small highlights blaze, and
   why OLED brightness specs quote tiny windows; power as the
   real budget.
3. **Wear: Burn-in and Aging** — organic emitters age with use,
   blue fastest; differential aging → image retention vs permanent
   burn-in; compensation cycles and pixel refreshing as the
   industry's mitigations.
4. **Two Ways to Build White** — WOLED's white subpixel: brightness
   bought with saturated-color volume at high luminance; QD-OLED's
   all-blue stack + QD conversion (Ep29's bridge) as the answer;
   color volume, not peak white, as the real contest.

Adds beyond the survey beat: ABL mechanics and spec-reading,
aging/compensation in depth, and the WOLED-vs-QD-OLED color-volume
argument at full length.
Primary Wikipedia source: **"OLED"** (QD-OLED coverage lives
there and in "Quantum dot display" — confirm at drafting).

## Ep32 — What is Plasma? (slug `plasma`)

Split out of the combined MicroLED and Plasma episode by
amendment 3 (Dec 20, 2026); the combined draft
(doc-review/ep31-microled-plasma-script-draft-2026-12-20.md)
is superseded and the re-draft is commissioned separately.
Seed: Screens beat 6 — "Before all of these came plasma" (gas
cells glowing per pixel, great blacks and motion, heavy/hot/
power-hungry, discontinued around 2014–2016).

Beats:
1. **The Plasma Cell** — a xenon/neon discharge making
   ultraviolet that excites RGB phosphors, one cell per
   subpixel: per-pixel light a decade before OLED.
2. **The Emissive Decade** — blacks, motion and viewing angles
   that made plasma the connoisseur screen of the 2000s, at
   42-inches-and-up scale.
3. **The Costs** — power, heat and weight; the cell-size floor
   that made small and 4K panels impractical; burn-in care.
4. **Why Plasma Died** — LCD's price collapse closing the
   market (production ended 2014–2016); what plasma's decade
   taught the emissive era that followed.

Adds beyond the survey beat: cell physics and the
discontinuation told with its causes instead of as an obituary
line.
Primary Wikipedia source: **"Plasma display"**.

## Ep33 — What is MicroLED? (slug `microled`)

Split out of the combined MicroLED and Plasma episode by
amendment 3 (Dec 20, 2026); the combined draft is superseded
and the re-draft is commissioned separately.
Seed: Screens beat 6 — "Micro L E D is the promised best of
both" (per-pixel inorganic LEDs, perfect blacks, LCD-level
brightness, no burn-in, extremely expensive, only built very
large).

Beats:
1. **The Inorganic Ideal** — each subpixel a microscopic
   inorganic LED: OLED's per-pixel control with LCD-class
   brightness, no organic wear, wide gamut — the spec sheet
   with no trade-off left.
2. **The Mass-Transfer Problem** — millions of microscopic
   dies must be placed, perfect, per panel: yield and cost;
   why MicroLED ships as modular wall tiles at flagship
   prices.
3. **The Road Down-Market** — repair and bonding workarounds,
   smaller dies, transfer printing; what has to break for
   MicroLED to reach a television price.
4. **Where It Lands First** — walls, watches and AR: the
   sizes where the economics already work, and the wait for
   the living room.

Adds beyond the survey beat: manufacturing economics (mass
transfer, yield) as MicroLED's actual story.
Primary Wikipedia source: **"MicroLED"**.

## Ep34 — What is Display Calibration? (slug `display-calibration`)

Added by amendment 2 (Dec 20, 2026), closing the Displays and
Projectors section. No survey beat seeds it — Display
Fundamentals names accuracy as the goal; this episode is how
a display is made to hit it. Draft commissioned separately.

Beats:
1. **What Calibration Is** — targets, not vibes: white point
   (D65), EOTF (gamma / PQ), gamut primaries; a display is
   calibrated against a standard, not a preference.
2. **Measuring** — colorimeters and spectrophotometers, test
   patterns, and the measurement report (Delta E) that says
   how far off the panel sits.
3. **Correcting** — panel controls first, then profiles and
   3D LUTs: calibration changes the signal path, profiling
   describes it (ICC).
4. **Calibration in Practice** — the sRGB/D65 home setup, HDR
   calibration and its limits, and when the factory state is
   already good enough.

Primary Wikipedia sources: **"Color calibration"**, **"ICC
profile"**.

## Not in this plan

- The Photography amendment episodes (Ep42 Shutter Speed, Ep44
  ISO, Ep45 Contrast) — drafts commissioned separately; no
  scoping here.
- Any change to the produced surveys or to Display Fundamentals.
- YouTube section playlists for the expanded section (a later
  Chrome session, on the owner's word, like the other sections).

## Addendum (Dec 21, 2026) — superseding placements

The Dec 21, 2026 rulings (108-episode map, sections.json) supersede this plan's placements in part: CRT moves within Displays from Episode 23 to Episode 27, immediately before Screens — the projector family (Projectors survey 23, DLP 24, 3LCD 25, LCoS 26) runs first, then CRT 27, Screens 28; the rest of Displays is unchanged (22–34). Series total is now 108 episodes in 16 sections.
