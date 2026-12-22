# Episode 25 — What is LCD and Mini LED? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as a Displays and Projectors deep-dive, expanding two
beats of the produced Screens survey into a standalone
episode (plan: sections-refactor-plan-2026-12-20.md, Displays
expansion, decision R).

Placement: Episode 25, in the Screens section,
immediately after "What is CRT?" (Episode 24) and immediately
before "What is QLED?" (Episode 26). It expands the produced
Screens survey (Episode 23) — the first of the section's
flat-panel deep-dives: the survey stays the map, and this
episode walks the LCD ground in detail.

What survives from the produced episode: the seed is the
survey's beats 2 and 3 — the shutter sentence, the
never-fully-closed catch, and the Mini LED zone-and-blooming
sketch. Beat 1 below recalls that material in one breath, as
briefed, and does not repeat its explanations; everything
after that breath — the full layer stack, the panel variants,
the backlight layouts, the zone arithmetic, and the dimming
algorithm's trade-offs — is new, written for this draft from
the sources below. The survey carried no IPS or VA detail at
all (its source had bare headings and invented nothing); beat
2's panel-variant teaching here is therefore entirely new,
and sourced, not recovered.

Continuity: this episode teaches one panel and one backlight.
Its spine, returned to in every beat, is that Mini LED is a
backlight, not a panel — the panel is still an L C D. It does
NOT teach quantum dots (that is Episode 26's subject: QLED is
named at most in the closing handoff, with no mechanism), and
it does not teach any emissive, per-pixel panel (that is
Episode 27's subject: no emissive mechanism is explained
here). It stays consistent with the survey: the crystals
never block the light completely, black is a dark gray on a
plain backlight, and blooming is Mini LED's characteristic
flaw. Backward references are to the survey only, where true.

Spoken-text rules applied: plain speakable narration, series tone.
Letter acronyms are spaced for the TTS voice ("L C D", "I P S",
"V A", "H D R"). Numbers are written the way the narrator says
them ("eight point three million", "two thousand five hundred
and ninety-six"). American "color" spelling throughout.
Narration as drafted: 793 words, ≈5:20 at the series' measured
pace. Beat headers below are planning aids for this draft only —
they never reach the screen.

Factual base (per the owner's standing direction): the Wikipedia
articles "Liquid-crystal display", "LED-backlit LCD" and
"In-plane switching" (fetched Dec 20, 2026) as the base — the
layer stack and twisted nematic mechanism, the edge-lit /
direct-lit / full-array taxonomy, the Mini LED definition, and
the IPS account — with the panel-contrast ranges and the
product zone counts traced to the sources those articles and
the panel literature rest on, and the tablet example traced to
Apple's own support page for the display in question. The
places where the sources disagree with each other are flagged
in the Draft facts, not silently resolved.

## Beat 1 — The Shutter That Never Quite Closes (clip: beat1.mp4)
"The screens survey gave you the short version in one breath: an L C D shines a backlight through liquid crystal shutters, and Mini L E D keeps that same panel and upgrades the backlight. This episode is the long version, and it starts with the warning that runs through everything that follows. Mini L E D is a backlight, not a panel. The panel is still an L C D. Follow one ray from the back. A backlight makes the light. A first polarizer lets through only one orientation of it. Then comes the liquid crystal layer itself: long molecules that twist as the voltage across them changes, a trick inherited from the oldest design, twisted nematic, where the molecules rest in a helix and unwind under drive. The twist steers the light's polarization, deciding how much survives the second polarizer. On the way, red, green, and blue filters give each subpixel its color. Voltage is the dimmer, set separately for every subpixel. But the shutter never fully closes. Even at its darkest, some backlight leaks through, so black is really a dark gray, and the panel's own contrast, with no help from the backlight, stays limited."

## Beat 2 — Two Ways to Arrange the Crystals, Two Ways to Light Them (clip: beat2.mp4)
"How the crystals are arranged decides what that contrast is worth. In an I P S panel, the crystals lie flat, parallel to the glass, and rotate in that same plane when voltage comes on. Because they never tilt up toward you, color and brightness hold steady far off to the side — I P S is the wide-angle panel. The price is the leak: a typical I P S panel manages about a thousand to one in native contrast, so its blacks stay gray in a dark room. A V A panel makes the opposite trade. Its crystals stand upright, perpendicular to the glass, when no voltage is applied, and that upright wall blocks far better — three thousand to one, often five thousand to one, in native contrast, with deep blacks head-on. Tilt your head, though, and the picture washes out: gamma and color shift as you move off center. Behind either panel, the plain backlight comes in two layouts. Edge-lit sets put lights around the rim and spread them across with a guide plate: thin and cheap, but coarse. Full-array sets spread lights in a grid directly behind the panel — the layout serious dimming needs."

## Beat 3 — Thousands of Small Lights, and the Arithmetic That Limits Them (clip: beat3.mp4)
"Mini L E D rebuilds that full-array backlight. Instead of a few hundred ordinary lights, it packs in thousands of smaller ones, grouped into local dimming zones that brighten and dim independently, following the picture above them. As of twenty twenty-six, ordinary full-array sets count zones in the dozens to a few hundred; Mini L E D sets run from a few hundred to several thousand in flagship televisions. Now do the arithmetic the spec sheet leaves out. A four K picture holds about eight point three million pixels. Spread a few hundred zones across them, and each zone serves tens of thousands of pixels. Even two thousand zones leaves each zone serving thousands of pixels. A zone is not a pixel. It is a blunt instrument: one brightness decision shared by a whole patch of picture. The tablet example makes the same point from the other end. Apple's twelve point nine inch iPad Pro, from twenty twenty-one, fits over ten thousand Mini L E Ds into two thousand five hundred and ninety-six zones — and even there, each zone covers over two thousand pixels. Better backlight, same panel. The zones got smaller. They never became pixels."

## Beat 4 — Blooming, Lag, and the Best an LCD Can Be (clip: beat4.mp4)
"That bluntness has a visible signature: blooming. Put a bright object smaller than its zone on a dark background — a moon, a subtitle, a star — and the zone has to light up whole to show it. The dark pixels inside that zone get the light too, lifted by a backlight they cannot fully block, and a soft halo blooms around the object. The dimming algorithm lives inside that trade. Light a zone boldly and shadow detail survives, but halos grow. Dim cautiously and the halo shrinks, but small bright things dull and dark detail crushes. Smooth the decisions over time and the picture steadies, but a moving highlight can drag its light behind it, a step late. No setting wins outright; every maker tunes the compromise differently, which is why two sets with the same zone count can look different. Judged honestly, Mini L E D is still the best an L C D has ever been: the brightest H D R highlights, the deepest blacks the shutter allows, in the best televisions, monitors, and tablets on offer. Next, the same panel learns a new trick with color itself — and that is Q L E D."

---

Draft facts, for the record: Wikipedia base — "Liquid-crystal
display" (an LCD uses the light-modulating properties of
liquid crystals combined with polarizers; liquid crystals do
not emit light directly but use a backlight or reflector;
each pixel is a layer of molecules between two transparent
electrodes and two polarizing filters whose transmission axes
are in most cases perpendicular; in a twisted nematic device
the surface alignment directions are perpendicular, the
molecules form a helical twist that rotates the polarization
of incident light, applied voltage untwists the center of the
layer so the polarization is no longer rotated and the light
is blocked by the second filter, and controlling the voltage
gives varying amounts of transmitted light, hence gray levels;
most color systems use the same technique with color filters
generating red, green, and blue subpixels) — beat 1's stack,
in the narration's order (backlight, polarizer, crystal layer,
color filter, polarizer), is this account in plain words.
"LED-backlit LCD" (four arrangements named in the current
article: edge-lit, direct-lit, full-array local dimming, and
Mini-LED; edge-lit LEDs form a line around the rim, with a
light-guide / diffusion plate spreading the light evenly;
direct-lit / full-array LEDs form an array directly behind
the screen, and individually controlled direct-lit clusters
are full array local dimming, FALD; backlit LCDs cannot
achieve true blacks because even in the off state black
pixels still allow some backlight through; local dimming
zones raise contrast but can produce a blooming / halo effect
on dark pixels in or adjacent to an illuminated zone; local
dimming gives much higher dynamic contrast at the cost of
detail in small bright objects on dark backgrounds, such as
star fields — beats 2, 3, and 4's mechanisms) and its Mini
LED section (Mini LED displays are LED-backlit LCDs using
thousands of miniature LEDs as the backlight source, enabling
hundreds to thousands of FALD zones, with improved contrast
and deeper blacks than conventional LED-backlit LCDs;
compared with emissive panels they can reach higher sustained
brightness and avoid burn-in, but may still show slight
blooming due to limited zone granularity; picture quality also
depends on the processing algorithms, whose effectiveness and
response speed affect contrast, haloing, and transitions
between zones; first commercialized in high-end televisions
in 2019, notably by TCL, then Samsung and LG; used since in
tablets and laptops) — beat 3's definition and range and
beat 4's algorithm sentence rest on this. Panel variants:
"In-plane switching" (molecules sandwiched between and aligned
parallel to two glass substrates, reoriented by an electric
field while remaining essentially parallel to the surfaces;
designed to remedy the poor viewing angle and color
reproduction of twisted nematic panels; IPS panels display
consistent, accurate color from all viewing angles) — beat
2's IPS mechanism and wide-angle claim. The vertical
alignment account (crystals naturally align vertically /
perpendicular to the substrates; with no voltage they remain
perpendicular, creating a black display between crossed
polarizers; with voltage they tilt and let light through) is
the "Liquid-crystal display" article's VA section — beat 2's
VA mechanism and its better blocking. Contrast ranges: the
narration's "about a thousand to one" for typical IPS and
"three thousand to one, often five thousand to one" for VA
are the standard panel-literature ranges (IPS typically
1,000:1 to 1,500:1 in current panel guides, VA typically
3,000:1 to 5,000:1), stated in the narration at the round,
widely replicated end of those ranges; see disagreement (2)
below. Zone arithmetic: a 4K frame is 3,840 by 2,160 =
8,294,400 pixels, spoken as "about eight point three million";
8.3 million divided by a few hundred zones is tens of
thousands of pixels per zone (at 500 zones, ≈16,600 per zone),
and divided by 2,000 zones is still ≈4,150 per zone — beat
3's two arithmetic lines are that division in words, with the
zone counts hedged as ranges, not model claims. Tablet
example: Apple Support, "About the Liquid Retina XDR display
on iPad Pro" (12.9-inch model: IPS LCD panel, 2,732 by 2,048
= about 5.6 million pixels; over 10,000 mini-LEDs grouped
into over 2,500 individually controlled local dimming zones;
Apple itself notes the blooming trade-off, that LED zones are
larger than the LCD pixel size, and that custom algorithms
control the mini-LED and LCD layers separately) and the
"LED-backlit LCD" article's precise figure (over 10,000 LEDs
divided into 2,596 dimming zones, 2021 model) — beat 3's
spoken "two thousand five hundred and ninety-six" is the
precise published figure; 5.6 million divided by 2,596 is
≈2,157, hence "over two thousand pixels" per zone. Flagship
range: the Wikipedia range (hundreds to thousands of zones)
is corroborated for current flagships by 2025 model
reporting (for example TCL's 2025 ranges running from a few
hundred zones on smaller models to over 5,000 on its largest
flagships, with counts varying by screen size) — the
narration claims only "a few hundred zones to several
thousand in flagship televisions, as of twenty twenty-six,"
and names no television model or per-model count.

Disagreements and loose ends, flagged rather than resolved:
(1) **There is no standalone Wikipedia article titled "Mini
LED."** The task brief named it as a base source; as of the
Dec 20, 2026 fetch, Mini LED coverage lives inside
"LED-backlit LCD" (its Mini LED section, quoted above).
The draft follows that article and flags the brief's
assumption rather than citing an article that does not
exist under that title. (2) **IPS contrast is a moving
target.** Standard IPS is widely quoted at about 1,000:1,
but newer IPS Black panels are quoted at 2,000:1 and above.
The narration says "a typical I P S panel" and "about a
thousand to one," which is true of the standard panels the
survey's audience owns; the exception is recorded here and
deliberately not spoken, since a generational footnote would
stall beat 2. Production should not print a contrast figure
on screen without the "typical" qualifier. (3) **VA viewing
angles are quoted two ways.** Panel spec sheets commonly
list VA at 178 degrees, the same headline figure as IPS,
while panel guides and reviews consistently report earlier
gamma and color shift off-center for VA. The narration
follows the observed behaviour ("washes out", "shift as you
move off center") and uses no degree figure for either
panel, so the spec-sheet headline never has to be spoken.
(4) **Zone counts disagree by source and by size.** The same
television family is published with different counts by the
maker, by reviewers who count zones from test patterns, and
across screen sizes (some makers, Samsung among them, do not
publish a count at all). That is why the narration speaks
only in ranges for televisions and reserves its one precise
count for the iPad Pro, where Apple and Wikipedia agree on
the figure's basis (see above: Apple says "over 2,500,"
Wikipedia gives 2,596 — the narration speaks the precise
figure and this note records Apple's rounder form).
(5) **Mini LED chip size has no agreed threshold.** Sources
put the chips at roughly 50 to 200 micrometers, 100 to 200
micrometers, or simply under 0.2 millimeters, with no single
international standard behind any of them. The narration
therefore says only "much smaller ones" and withholds every
micrometer figure (see withheld claims). (6) **The Berkeley
diminishing-returns result is not spoken.** The
"LED-backlit LCD" article cites a 2016 University of
California, Berkeley study suggesting perceived enhancement
levels off at about 60 zones for common material. Modern
flagship practice (thousands of zones, visibly reduced
blooming on HDR highlights and subtitles) sits in tension
with reading that result as "60 is enough"; the study's
conditions are narrower than the narration could fairly
carry, so the result is recorded here and withheld from the
spoken text rather than flattened into either claim.

Withheld claims, with reasons: exact Mini LED chip dimensions
(no agreed definition — disagreement (5)); per-model
television zone counts beyond the spoken range (size- and
source-dependent, fast-moving — disagreement (4)); dynamic
contrast marketing figures (maker-defined, not comparable
across brands, and the episode's contrast teaching is
explicitly native contrast); twisted nematic as a modern
buying option, including its fast response and narrow angles
(real, and in the base article, but TN survives in this
episode only as the historical root of the twist mechanism —
a third variant would break beat 2's clean IPS-versus-VA
trade); dual-cell LCD (a second monochrome LCD layer used as
a per-pixel modulator in a few professional panels — real,
but a different architecture that would blur this episode's
spine); response times and IPS glow (real panel behaviours,
cut for scope — neither changes the contrast story the
episode tells); and any quantum-dot or emissive mechanism
(Episodes 30 and 31 own those — QLED is named only in beat
4's closing handoff, with no mechanism, as briefed). None of
the micrometer sizes, per-model counts, or study conditions
above are in the spoken text beyond what the narration itself
states; they are bookkeeping for production.

Renumbering (Dec 21, 2026, 108-episode map): this episode's number is unchanged (29); one stale cross-reference was corrected by topic in the withheld claims (quantum dots and emissive panels are Episodes 30 and 31). No teaching content, facts or hedges changed.

Reference update (Dec 21, 2026, 04:46 EST rulings): this episode's number is unchanged (29); its placement context was updated — it now follows LCoS (Episode 28), and the Screens survey it expands is Episode 23 (Screens and CRT moved before the projector family). No teaching content, facts or hedges changed.

Section split (Dec 21, 2026, 04:56 EST ruling): this episode moved from Episode 29 to Episode 25 — "Displays and Projectors" split into Screens (22–30) and Projectors (31–34), and this episode sits in Screens, immediately after CRT (24). In-text references updated by topic (QLED 30→26, OLED 31→27). No teaching content, facts or hedges changed.
