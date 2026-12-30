# Cameras — Trim-vs-Split Proposal (Dec 28, 2026)

**Status: PROPOSAL ONLY.** Prepared at the owner's direction (Color chat, Dec 28, 2026): the six
produced Cameras episodes run 800–805 narration words (finals 5:40–5:55) — over the series
ceiling — and the owner commissioned trim proposals, then steered twice: (1) the section has
only six produced episodes, so where one genuinely carries two topics, prefer a **split** that
grows the section over cutting the material away; (2) every created or substantially reworked
episode gets **genuine 3D animation sequences** costed into its production note. Nothing has
been changed, re-recorded, renumbered, or produced. All figures come from the six `script.md`
files as they stand. The owner rules per episode (or on the package) before any production —
the pattern of the Light and Optics passes.

**Method.** Word counts are narration-only (the quoted beat text in `script.md`,
whitespace-split — the series' counting method); the six totals are 803 / 805 / 801 / 802 /
805 / 800. Segment durations are the real beat boundaries from each episode's `chapters.md`
(intro card at 0:00, beat 1 at 0:10; beat 4's segment runs to the built final's duration less
the ~7 s outro card). Estimated durations are quoted at the standard's nominal pace
(132 wpm, + ~17 s of intro/outro cards per episode); this fleet's measured pace is
~0.41 s/word, so built finals should land ~10% under the quoted estimates — the estimates are
conservative in the safe direction.

**The standard** (settled Dec 23, 2026; enforcement gate added Dec 28, 2026): ~450 words /
~3 min standard, ~530 / ~4 min complex, ~660 words / 5:00 hard ceiling; a bigger topic splits
into more episodes rather than running long. All six episodes were recorded Dec 20, 2026,
under the superseded ~800-word drafting template, before the standard existed. Nothing over
5:00 is staged or published without the owner's explicit per-episode override.

**The split test** (the Light test): a split is honest only where the episode genuinely
contains two self-standing topics and each half opens and closes on its own. No honest seam =
say so, as with Scattering and Rainbow in the Light proposal and Lens Aberration in the Optics
proposal.

**Production rules carried into every plan below** (standing): any changed line means the
whole beat is re-recorded (Rueful Umbrella), timings re-derived, subtitles regenerated in all
tracks; a beat with no changed line keeps its recorded take and subtitle tracks whole. Split-off
episodes inherit their beats' takes the same way; new opening/close narration is recorded as
new material, never spliced into an inherited take.

---

## Current visuals vs the 3D bar (all six episodes)

All six were built Dec 20, 2026 under the same pattern, documented in each `make_clips.py`:
cinematic photographic plates carry the scene beats, and **everything explanatory is flat
PIL/numpy 2D drawing** — ladders, bars, cone diagrams, panels, chips. **None of the six has a
genuine 3D sequence**: no ray tracing, no 3D geometry, no computed optics anywhere in the six
renderers. Against the Dec 26–27 bar (Light and Optics: real geometry, computed Snell /
thin-film / photon physics, openings that act out the concept), all six are flat-graphics
episodes with photographic plates. The plates themselves are in the Ep1 register and survive
any rework; the mechanisms — iris, curtains, cones, glare paths — are drawn schematics, not
simulations. Per the owner's steer, every recommendation below therefore carries a 3D note:
one genuine 3D opening sequence that acts out the episode's concept, plus the mechanism beats
that must convert from drawings to computed 3D. The genuinely diagrammatic material (stop
ladders, EV rungs, the ratio bars, the tone curve) stays drawn, per the standing craft rule.

| Ep | What the visuals are today | Meets the 3D bar? |
|---|---|---|
| 55 Exposure | Dusk/snow plates + drawn product bars, stop ladder, EV ladder, placement diagram | No — all mechanisms drawn |
| 56 Shutter Speed | Waterfall/propeller/flash plates + drawn curtain & leaf mechanics, rolling-shutter field, rotary disc, sync diagram | No — mechanics drawn, artifacts illustrated not simulated |
| 57 F-Number | Iris/DoF plates + drawn two-lens comparison, root-two ladder, cone diagram, two-walls curve, eye sketch | No — the cancellation and the cones are drawn, not traced |
| 58 ISO | Film still-life / night plates + drawn grain fields, gain chain, noise figures, invariance panels | No — noise is speckled on, not simulated from photon counts |
| 59 Contrast | Fog/sun/glare plates + drawn ratio bars, source diagrams, glare arithmetic, tone curve | No — the glare wash is asserted by arithmetic panel, not rendered |
| 60 White Balance | Forge/mixed-light plates + drawn kelvin ruler, page panels, gain sliders, patch grid, raw/JPEG panels | No — the black body and the gains are drawn, not computed |

---

## Recommendation table

| Ep | Episode | Now | Recommendation | Result |
|---|---|---|---|---|
| 55 | What is Exposure? | 803 w · 5:48 | **TRIM** (deep; no honest split) | 614 w · ≈4:56 |
| 56 | What is Shutter Speed? | 805 w · 5:42 | **SPLIT** + parent trim | 528 w · ≈4:17 + **What is Rolling Shutter?** ≈264 w · ≈2:17 |
| 57 | What is an F-Number? | 801 w · 5:52 | **SPLIT** + parent trim | 530 w · ≈4:18 + **What is Depth of Field?** ≈246 w · ≈2:09 |
| 58 | What is ISO? | 802 w · 5:40 | **SPLIT** + parent trim | 529 w · ≈4:17 + **What is ISO Invariance?** ≈281 w · ≈2:25 |
| 59 | What is Contrast? | 805 w · 5:46 | **SPLIT** + parent trim | 531 w · ≈4:18 + **What is Veiling Glare?** ≈269 w · ≈2:19 |
| 60 | What is White Balance? | 800 w · 5:51 | **TRIM** (deepest honest; do not trim further) | 623 w · ≈5:00 |

Every split parent lands at 528–531 words — the complex band. The four split-offs land at
246–281 words (≈2:09–2:25): short episodes, but inside the fleet's existing range (Ep11 built
at 2:38), and each is a complete named topic rather than a fragment. The two trims land at
614 and 623 words — under the 660 cap and, at this fleet's measured pace, ≈4:35–4:40 built;
both are flagged in their sections as over the 530 planning target, with the deeper cuts
named and declined.

**Split + trim combination:** each split parent still needs its light trim (the parents run
586–605 words once the split-off leaves); no split-off needs a trim — each is already short.
The two tools stack only in that direction.

## Series impact (recommended package)

Four splits add four episodes: the series goes 168 → 172, and the produced Cameras block
reads 55 Exposure · 56 Shutter Speed · **57 What is Rolling Shutter? (new)** · 58 F-Number ·
**59 What is Depth of Field? (new)** · 60 ISO · **61 What is ISO Invariance? (new)** ·
62 Contrast · **63 What is Veiling Glare? (new)** · 64 White Balance. Everything from today's
Ep61 (Display Fundamentals) onward shifts +4. Per the owner's steer, the consequence is
records-only — sections.json, the episode map, the dashboard, the Facebook TOC, playlist
order — with one mechanical exception he should see stated: cards print no numbers, but card
**hues** derive from within-section position under the adopted v2 scheme, so Cameras episodes
after each insertion point (and the split-offs themselves) need their intro/outro cards
regenerated and finals re-joined. That is machine cost, no creative cost, and no other
section's hues move (anchors are per-section, positions inside other sections unchanged).
The unproduced trio (Ep52–54: Bayer Filter, Demosaicing, Camera RAW) is untouched and still
precedes the block.

---

## Ep55 — What is Exposure? (803 words, 5:48)

| Beat | Topic | Words | Segment |
|---|---|---|---|
| 1 — The Definition Is One Line; the Craft Is the Rest | Definition; reciprocity; the family of equivalent settings | 193 | 79 s |
| 2 — Stops, and the Two Honest Controls | The stop; aperture and shutter; their prices (DoF, motion) | 197 | 80 s |
| 3 — Exposure Value: One Number for the Light Itself | EV defined; EV at ISO 100 describes the scene; the ladder of scenes | 193 | 82 s |
| 4 — The Third Control, and Where to Stand in the Range | ISO preview; placement inside the sensor's range; the HDR cheat | 220 | ~90 s |

**SPLIT — NO HONEST SEAM.** The episode is one argument — the bargain and its three
currencies — and its beats lean on each other in sequence (Beat 1's close promises "the next
three beats"; Beat 3's close is "the last beat's negotiation"). Every candidate seam fails
the Light test:

- **After Beat 2** (390 / 413): the back half holds two topics — EV (Beat 3) and ISO +
  placement (Beat 4). "What is Exposure Value?" abandons placement, which is the parent's
  climax and its HDR handoff; no single "What is…?" title covers both halves.
- **After Beat 3** (583 / 220): Beat 4 alone is two topics (an ISO preview and placement) and
  opens mid-argument ("The third control" presumes the first two in the same sitting).
- **Beat 3 alone as "What is Exposure Value?"**: EV is a genuine named topic, but the beat is
  193 words; a split-off would need ~150+ words of new narration to stand as an episode —
  that is a commission for a new episode, not a split of this one. Noted here so the owner
  can commission it separately if he wants EV in the TOC; it is not counted in the package.

**TRIM — recommended: 803 → 614 (−189), ≈4:56.** This is the deepest honest trim; it lands
under the 660-word cap (and ≈4:35 at the fleet's measured pace) but over the 530 planning
target — stated plainly. The next cuts available would take Beat 3's EV ladder or Beat 4's
placement passage, and both are load-bearing: EV is the section's only treatment of the
concept, and placement is the episode's payoff and the HDR bridge.

- Beat 1 — 193 → 141 (−52): delete S6, "Double one, halve the other, same total, as far as
  the light budget goes." (14 w — the same trade S5 just worked in the other direction;
  second example). Delete S3, "Start with the shape of the bargain." (7 w — throat-clear;
  S4 opens the substance). Compress S1 (52→38 — the lenses-episode callback tightens; the
  lux-seconds definition survives verbatim in substance), S7 (44→34 — reciprocity named, the
  ladder and the rung choice survive; the "whole ladder of them" flourish trims) and S2
  (24→17 — the roadmap sentence tightens).
- Beat 2 — 197 → 166 (−31): delete S2, "Everything in exposure is counted in stops." (7 w —
  restates S1). Compress S6 (35→25 — the 1/500 vs 1/125 example keeps both settings, loses a
  clause), S9 (34→26 — the shutter's price; the hummingbird survives) and S8 (26→20 — the
  aperture's price; the depth-of-field forward promise survives — its stale episode number
  is repaired in the same re-record, see the flags section).
- Beat 3 — 193 → 147 (−46): delete S6, "Hazy sun is fourteen; bright cloud with no shadows,
  thirteen." (10 w — the ladder's middle rungs; S5's sunlight and S7's indoor fall bracket
  the scale). Delete S9, "Everything else is the last beat's negotiation, conducted inside
  the budget the number sets." (14 w — recap close pointing back at Beat 2; S8's light meter
  closes the beat on substance). Compress S3 (36→27), S4 (31→24 — the turn from settings to
  scene survives whole) and S7 (24→18).
- Beat 4 — 220 → 160 (−60): delete S4, "On film, the sensitivity is baked into the emulsion;
  in a digital camera it is mostly amplification, gain applied to the sensor's signal after
  the light has landed." (28 w — a preview of Ep58's Beats 1–2, where film truth and gain
  are told in full; S1–S3 plus S5 carry the preview this episode needs, and Ep58's opening
  quote of S1 is untouched). Compress S6 (24→15 — grain/speckle in one clause), S9 (39→29 —
  the placement stakes; the blow/crush pair survives), S10 (27→20 — the slide and the HDR
  cheat survive) and S2 (25→19).
- **Survives untouched:** the definition itself, "there is never one correct setting,"
  "the side effects are the photograph," and the closing line — "The H D R episodes earlier
  in this series begin exactly there."

**Production cost.** All 4 beats carry at least one change → **4 whole-beat re-records**;
no beat is a pure deletion. Visuals orphaned: Beat 3's EV-14/EV-13 rung chips (deleted S6)
and Beat 4's mostly-amplification band (deleted S4); the ISO chips and noise panel stay,
re-timed to the compressed S6. **3D note:** the episode needs a genuine 3D opening — a real
camera at dusk in 3D (physical iris, shutter, sensor plane) where two equivalent exposures
accumulate charge on the sensor side by side, brightness × time made visible as the same
total arriving by two routes. Beat conversions: Beat 2's iris and shutter sweep become the
physical 3D iris/curtain from the opening's rig; Beat 4's placement diagram becomes a 3D
scene whose highlight/shadow span slides against the sensor's rendered range. The product
bars and both ladders stay drawn (genuinely diagrammatic). Cost: 1 new 3D opening + 2 beat
conversions; the dusk and snow plates survive as scene dressing.

**Cross-references.** Beat 1's "The lenses episode gave exposure its definition" — true
(Ep42), untouched. Beat 2 S8's "Episode Ninety-Three will spend a whole visit on it" —
stale number (see flags); under the recommended package the promise's substance becomes
literally true (Depth of Field gets its own episode), and the number is corrected in
Beat 2's re-record. Beat 4 S11's HDR handoff — true (HDR precedes), untouched. Beat 4 S1
must survive verbatim: Ep58 opens by quoting it ("The exposure episode called I S O the odd
control…") — it does.

---

## Ep56 — What is Shutter Speed? (805 words, 5:42)

| Beat | Topic | Words | Segment |
|---|---|---|---|
| 1 — A Number That Is a Length of Time | Speed = duration; the ladder of times; rounded rungs | 196 | 80 s |
| 2 — Curtains, Leaves, and Lines of Pixels | Focal-plane, leaf and electronic shutters | 199 | 77 s |
| 3 — The Frame Is Not an Instant | Rolling shutter; motion blur; the 180° shutter | 204 | 84 s |
| 4 — Sync Speed, and the Law That Fails at the Edges | Flash sync; high-speed sync; reciprocity failure | 206 | ~84 s |

**SPLIT — recommended.** Beat 3 is a second, self-standing topic: the artifacts of time
inside the frame. It opens on its own premise ("A photograph feels like an instant.") and
closes complete ("The blur was never the error. It was the information."). Rolling shutter
is the phenomenon people recognize by name; motion blur is taught as its friendlier face —
one topic, the sweep, exactly the family shape the Convex Lens split-off used. The parent
keeps the control, its machines and its edges (Beats 1, 2, 4) and closes on Beat 4's
reciprocity failure, its natural climax.

| New episode | Beats | Words | Est. duration |
|---|---|---|---|
| What is Shutter Speed? | 1 + 2 + 4 (trimmed) | 528 | ≈4:17 |
| **What is Rolling Shutter? (new)** | 3, inherited whole + new opening & close | ≈264 (204 existing + ~60 new) | ≈2:17 |

**New narration the split-off needs:** an opening beat (~45 words) that re-grounds the
premise without Beats 1–2 in the sitting — the shutter's bargain was a length of time; this
episode is what happens *inside* that time, because no frame is exposed all at once — and a
one-line close (~15 words) handing to the aperture ("the other honest control gets its own
visit next"). Beat 3's recorded take, subtitles and visuals inherit whole; no line inside
Beat 3 changes. **Seam repair (one):** Beat 2's close, "But line by line is not all at once,
and that gap is the next beat's subject," becomes "…and that gap gets the next episode to
itself" — repaired inside Beat 2's trim re-record, no extra cost.

**Parent trim: 601 → 528 (−73).**
- Beat 1 — 196 → 171 (−25): compress S5 (18→11 — the seconds enumeration tightens; the slow
  end's texture survives in Beat 4's long exposures), S8 (42→30 — the dial-rounding aside
  compresses; the exact doubling and the interchangeability point survive) and S7 (25→19).
- Beat 2 — 199 → 175 (−24): compress S4 (18→12), S6 (22→16) and S8 (29→22 — the leaf's price
  survives; Beat 4's sync passage depends on it and is untouched in substance); the S11 seam
  repair above (~17→12).
- Beat 4 — 206 → 182 (−24): compress S3 (35→28 — the sync-speed definition and its range
  survive), S9 (30→23 — the latent-image mechanism survives), S5 (26→20 — high-speed sync's
  cost survives) and S10 (12→8 — Schwarzschild and the correction tables survive).
- **Survives untouched:** "A shutter speed is not really a speed," the whole of Beat 3
  (in the split-off), "The blur was never the error. It was the information," and the
  parent's close — "It is the one that decides what time does to a picture."

**TRIM-only fallback (if the owner declines the split): ≈590 words, ≈4:55** — deletions
(Beat 1 S5, Beat 4 S5's high-speed-sync passage) plus the compressions above across all
four beats. It stays over the 530 target; the next material on the block would be Beat 2's
leaf shutter, which Beat 4's sync passage stands on. Not recommended.

**Production cost.** Parent: **3 whole-beat re-records** (Beats 1, 2, 4). Split-off: Beat 3
inherited whole (take, subtitles, visuals); **2 short new recordings** (opening beat, close
line). No visual is orphaned — Beat 3's rolling-shutter field and rotary disc move with it.
**3D note:** the parent needs a genuine 3D opening — a focal-plane shutter in 3D, curtains
sweeping a sensor while a propeller turns in front of it, the slit visible as a travelling
band of light. Beat conversions: Beat 2's curtain/leaf mechanics rebuild in 3D on the
opening's rig (the leaf's blades opening inside the time they measure); Beat 4's sync
diagram becomes the same rig firing a flash pulse through the slit. The split-off's opening
is the package's most natural 3D sequence: a 3D street scene (car, poles, propeller) read
out line by line with the readout timing *computed*, so the lean, the slant and the bent
propeller are simulated, not drawn — its inherited Beat 3 visuals are then re-rendered from
that simulation for the rolling-shutter passage, while the 180°-disc passage stays drawn.
Cost: parent 1 opening + 2 conversions; split-off 1 opening + 1 beat re-render in 3D.

**Cross-references.** Beat 1 S1's "The exposure episode put three controls on the table" —
true (Ep55 immediately precedes), untouched, and stays true in every package. Beat 4 S7's
"The exposure episode stated reciprocity as a law" — true, untouched. No spoken episode
numbers anywhere in the episode. Split candidate in the bin: none — Beat 4's reciprocity
failure was considered and declined (it is the parent's climax and a callback to Ep55, not
a standalone phenomenon).

---

## Ep57 — What is an F-Number? (801 words, 5:52)

| Beat | Topic | Words | Segment |
|---|---|---|---|
| 1 — A Ratio, Because Brightness Is a Ratio | f = focal length ÷ pupil; the two-lens cancellation | 199 | 81 s |
| 2 — The Ladder of Square Roots of Two | The √2 ladder; the iris; direction of travel | 186 | 78 s |
| 3 — Depth of Field: What the Aperture Does to Sharpness in Depth | Circle of confusion; the thin cone; the photographer's dial | 196 | 79 s |
| 4 — Two Walls, and the Tax the Glass Collects | Aberration/diffraction walls; transmittance; the T-stop; the eye | 220 | ~97 s |

**SPLIT — recommended, the cleanest of the six.** Beat 3 is depth of field: a phenomenon
with its own name, its own mechanism, and a promise the series itself already made —
Exposure's Beat 2 told the viewer a whole visit would be spent on it. The seam is clean on
both sides. In the parent, Beat 4 follows Beat 2 with no repair at all: nothing in Beat 4
references depth of field, and Beat 2's close (the direction of travel) is complete. Beat 3
opens and closes as a unit; only its first line needs replacing (below). The parent keeps
the number, its ladder, and the glass's taxes (Beats 1, 2, 4) and closes on the pupil of
the eye.

| New episode | Beats | Words | Est. duration |
|---|---|---|---|
| What is an F-Number? | 1 + 2 + 4 (trimmed) | 530 | ≈4:18 |
| **What is Depth of Field? (new)** | 3 + new opening line & close | ≈246 (196 existing + ~50 new) | ≈2:09 |

**New narration the split-off needs:** a replacement opening line (~35 words) stating the
aperture's price fresh — the F-number episode set the pupil's size; this episode is what
that size does to sharpness in depth — and a one-line close (~15 words) handing back to the
parent's remaining subject, sharpness itself. Because the opening line changes, Beat 3 is a
**whole-beat re-record** in the split-off (its visuals inherit; the take does not). Its
first line as recorded — "Last episode promised this visit" — is in any case wrong: the
promise was made in Exposure (Ep55), not in the immediately preceding episode; see the
flags section. The split-off is the package's shortest episode; the fallback below is the
alternative if the owner prefers one longer episode to a short one.

**Parent trim: 605 → 530 (−75).**
- Beat 1 — 199 → 176 (−23): compress S1 (30→22 — the lenses-episode definition tightens;
  the ratio survives verbatim in substance), S7 (24→18) and S11 (31→22 — the cancellation
  stated once, cleanly).
- Beat 2 — 186 → 160 (−26): compress S3 (44→34 — the square-law derivation survives whole),
  S5 (34→24 — the third-stops aside compresses; the iris walking the ladder survives) and
  S1 (32→26 — the ring's numbers survive).
- Beat 4 — 220 → 194 (−26): compress S2 (25→18), S8 (30→21 — the reflection tax survives;
  its two stale episode numbers are repaired in the same re-record, see flags), S11
  (26→19 — the eye's sliding F-number survives) and S4 (13→10 — the diffraction pointer
  survives, its stale number repaired likewise).
- **Survives untouched:** "That cancellation is the point of the number," the whole of
  Beat 3 (in the split-off), "the numbers are rounded powers of root two," and the close —
  "The pupil is the original aperture."

**TRIM-only fallback (if the owner declines the split): ≈640 words, ≈5:03 nominal /
≈4:40 measured** — the compressions above plus an Optics-depth pass over Beat 3 (the cone
passage and the other-hands passage compress ~35 words). Over the 530 target; the material
that would take it lower is the T-stop passage, which is the episode's title-adjacent
payoff. Not recommended.

**Production cost.** Parent: **3 whole-beat re-records** (Beats 1, 2, 4). Split-off: **1
whole-beat re-record** (Beat 3, for its opening line) + the new close recorded with it; its
visuals inherit and re-time. No visual is orphaned — the DoF plate and cone diagram move
with Beat 3. **3D note:** the parent's opening is the Optics machinery turned on this
episode's claim: two real 3D lenses (100 mm and 200 mm at f/4) with ray bundles traced
through their actual pupils onto their sensors, the image growing as the collected light
grows until the brightnesses *measure* equal — the cancellation computed, not asserted.
Beat conversions: Beat 2's iris becomes a physical 3D iris walking the ladder; Beat 4's
Airy disk is computed from the shrinking pupil (diffraction simulated, the two-walls curve
itself stays drawn). The split-off's opening: a 3D portrait scene rendered through a
variable aperture — focus thrown, then the pupil closing and the discs shrinking until
foreground stones and horizon read sharp — depth of field rendered by the geometry, the
thin-cone diagram then drawn over the render it explains. Cost: parent 1 opening + 2
conversions; split-off 1 opening + its inherited beat re-rendered in 3D.

**Cross-references.** Beat 1 S1's "The lenses episode defined the F number in one line" —
true (Ep42), untouched. Beat 2 S3's "matching the shutter's ladder from the last episode" —
true (Shutter Speed immediately precedes), and stays true in every package (no split
inserts between them). Beat 4 S4's "diffraction, Episode Seventy-Four's tax" and S8's
"Episode Seventy-Two's four percent, which Episode Seventy-Five's coatings fight" — stale
numbers from an old map (today: Diffraction Ep35, Reflection Ep31, Lens Coating Ep49);
repaired inside Beat 4's re-record at no extra cost — see flags. Beat 3 S1's stale promise
line is repaired by the split itself.

---

## Ep58 — What is ISO? (802 words, 5:40)

| Beat | Topic | Words | Segment |
|---|---|---|---|
| 1 — On Film, the Number Was True | Emulsion speed; grains; the ASA/ISO scale; sensitivity chosen at loading | 181 | 72 s |
| 2 — On a Sensor, the Number Is Gain | Photons counted first; quantum efficiency; gain; base ISO | 199 | 77 s |
| 3 — The Noise Was Never the ISO's Fault | Shot noise (Poisson wobble); read noise; gain's one kindness | 196 | 79 s |
| 4 — Invariance, Second Natives, and the Honest Relabel | ISO invariance and its hedges; dual native ISO; EI | 226 | ~95 s |

**SPLIT — recommended.** Beat 4 is a written arc with one theme: past a point, the ISO
number stops meaning what it claims. Invariance is the head (the dial stops mattering);
dual native ISO is the same insight built into hardware (the dial restarts honestly); EI
is the same insight as a label (the dial renamed honestly). It is the episode's longest
beat and its most argued-about subject — invariance is the phenomenon photographers
recognize and dispute by name. The parent closes perfectly without it: Beat 3's last pair
— "The clean picture was never bought with the I S O dial. It was bought with photons, or
it was not bought." — is a complete episode ending. Other seams fail: Beat 3 (shot noise)
opens with a question that presumes Beat 2 ("Then why do high-I S O pictures look noisy")
and is the explanatory core the parent cannot lose.

| New episode | Beats | Words | Est. duration |
|---|---|---|---|
| What is ISO? | 1 + 2 + 3 (trimmed) | 529 | ≈4:17 |
| **What is ISO Invariance? (new)** | 4, inherited whole + new opening beat | ≈281 (226 existing + ~55 new) | ≈2:25 |

**New narration the split-off needs:** one opening beat (~55 words) that re-grounds the
two facts the arc stands on — a sensor's sensitivity never changes; the dial is gain
applied after the photons are counted, and the noise belongs to the light — after which
Beat 4's first line ("Follow that logic and a strange claim falls out") lands on the new
opening's logic and the beat inherits **whole**: take, subtitles, hedges exactly as
recorded (the invariance hedges stay exactly as drafted — never strengthened). Its close
(the film-rating button, S8) stands as recorded. No seam repairs inside Beat 4.

**Parent trim: 576 → 529 (−47).**
- Beat 1 — 181 → 159 (−22): compress S5 (50→36 — the ASA-built scale and the ISO 58300
  designation survive as a clause; the big-grain mechanism survives) and S6 (33→25 — the
  price written into the physics survives).
- Beat 2 — 199 → 183 (−16): compress S2 (43→33 — photons counted before the dial, quantum
  efficiency named, all survive) and S11 (21→15 — the volume metaphor survives).
- Beat 3 — 196 → 187 (−9): compress S10 (38→29 — read noise and gain's one kindness
  survive whole).
- **Survives untouched:** "On film, the number was simply true," "What moves is gain,"
  "Not one extra photon is caught," both photon-count examples (the 1% and the 10%
  wobble), and the parent's new close — "It was bought with photons, or it was not bought."

**TRIM-only fallback (if the owner declines the split): ≈565 words, ≈4:42** — the parent
compressions above, plus Beat 4 cut to invariance alone: delete S7, "And the cinema world
relabels the dial honestly: E I, exposure index — a rating you choose, telling meter and
monitor where to place the exposure around a sensitivity that never changes." (32 w) and
S8, "Film shooters invented that honesty too: rate the roll at a number the box never
claimed, and settle the difference in the developer." (23 w), and compress S6's
dual-native passage (45→30). The losses are named plainly: EI and the film-rating close
leave the series, and dual native survives only in compressed form. Not recommended —
the split keeps all of it.

**Production cost.** Parent: **3 whole-beat re-records** (Beats 1, 2, 3). Split-off:
Beat 4 inherited whole; **1 short new recording** (the opening beat). No visual is
orphaned — the invariance comparison and dual-native path diagrams move with Beat 4.
**3D note:** the parent's opening is a photon-level simulation: a 3D night street where
photons arrive sparsely and accumulate per pixel in real Poisson fashion, the wobble
visible as the image builds — shot noise computed, replacing today's speckled-on grain
fields. Beat conversions: Beat 2's gain chain becomes a 3D pixel well (photons → electrons
→ the gain stage turning up), rendered once and reused by the split-off's opening, which
shows the same night scene captured at two gains with the shadows pulled up side by side —
the sameness *measured off the renders*, which is the invariance claim performed. Cost:
parent 1 opening + 1 conversion; split-off 1 opening built on the parent's scene + its
inherited panels re-timed.

**Cross-references.** Beat 1 S1 quotes Ep55's Beat 4 S1 ("called I S O the odd control —
the one that does not touch the light") — true, and the quoted line survives Ep55's trim
verbatim, so the quote stays exact. No spoken episode numbers anywhere in the episode.
Split candidate in the bin under the fallback only: EI (exposure index) — under the
recommended split it is not cut at all; it rides in the split-off as the arc's third panel.

---

## Ep59 — What is Contrast? (805 words, 5:46)

| Beat | Topic | Words | Segment |
|---|---|---|---|
| 1 — The Ratio Itself | The luminance ratio; Weber/Michelson aside; contrast vs dynamic range | 196 | 77 s |
| 2 — The World's Contrast, and Lighting's Hand in It | Ratios around the world; hard vs spread sources; placement's bill | 192 | 79 s |
| 3 — The Lens Spends Contrast Before the Sensor Sees It | Veiling glare; the floor-raising arithmetic (1000:1 → under 100:1) | 219 | 90 s |
| 4 — After Capture, Contrast Is a Pencil, Not a Source | The tone curve; capture vs display contrast; section survey close | 198 | ~83 s |

**SPLIT — recommended.** The episode genuinely contains three topics, and Beat 3 is the
one that stands alone: veiling glare is a physical phenomenon with a mechanism (doubly
bounced stray light), a measurable effect (the floor rises; the ratio collapses), and a
name of its own. It is also the episode's longest beat and its deepest dive — the lens's
theft sits between the scene's ratio (Beats 1–2) and the curve's reshaping (Beat 4), and
each side reads complete without it. The parent closes on Beat 4's section survey, which
still surveys the section honestly with glare named in one clause (repair below). The
alternative split — Beat 4 as "What is a Tone Curve?" — was considered and declined: the
curve beat is a distinction (capture vs display), not a phenomenon with a mechanism, and
its close is the section's survey, which belongs to the parent.

| New episode | Beats | Words | Est. duration |
|---|---|---|---|
| What is Contrast? | 1 + 2 + 4 (trimmed) | 531 | ≈4:18 |
| **What is Veiling Glare? (new)** | 3, inherited whole + new opening beat | ≈269 (219 existing + ~50 new) | ≈2:19 |

**New narration the split-off needs:** one opening beat (~50 words) that re-grounds the
ratio in two sentences — a scene arrives carrying a ratio of brightest to darkest, and
before the sensor can spend it, the lens stands in between — after which Beat 3's first
line ("Before the sensor can spend that budget, the lens takes a cut") lands on the new
opening's "budget" and the beat inherits **whole**: take, subtitles, and the 1000:1
arithmetic exactly as recorded. Its close (S11, sharp-vs-contrast) stands. **Seam repairs
(two, both inside beats already being re-recorded):** Beat 4 S6's loss list — "What the
glare washed out, what the exposure placed outside the span, what clipped at either end" —
drops its glare item (the glare now lives in the next episode; the sentence keeps its
other two items), and Beat 4 S10's "that is the next episode's question" is re-pointed,
since White Balance no longer follows immediately: "— and that is the section's closing
question."

**Parent trim: 586 → 531 (−55).**
- Beat 1 — 196 → 174 (−22): compress S4 (38→24 — Weber and Michelson survive as a named
  clause; the letters-and-stripes detail trims) and S3 (39→31 — the working definition and
  its spec-sheet ratios survive).
- Beat 2 — 192 → 180 (−12): compress S8 (25→18 — cloud and softbox survive) and S4
  (24→19 — sunlit stone against shade survives).
- Beat 4 — 198 → 177 (−21): compress S6 (30→22, with the glare-item repair above), S3
  (27→20 — Ep6's curve survives; the toe and shoulder survive) and S8 (29→23 — the section
  survey survives in full scope).
- **Survives untouched:** "One is the shelf. The other is what you ask it to hold,"
  "Contrast is the bill that placement pays," the whole of Beat 3 (in the split-off), and
  "Capture contrast is earned in the world, through glass; display contrast is spent from
  whatever was earned."

**TRIM-only fallback (if the owner declines the split): ≈645 words, ≈4:53** — the parent
compressions plus an Optics-depth pass over Beat 3 (the stray-light passage and the
arithmetic compress ~45 words; the worked example survives). Over the 530 target; the
material below that line is Beat 2's world tour, which is the episode's evidence. Not
recommended.

**Production cost.** Parent: **3 whole-beat re-records** (Beats 1, 2, 4 — the two seam
repairs ride inside Beat 4's). Split-off: Beat 3 inherited whole; **1 short new
recording** (the opening beat). No visual is orphaned — the glare plate and the arithmetic
panel move with Beat 3. **3D note:** the parent's opening is a 3D street in hard sun —
stone, tree shade, a chrome glint — with the scene's luminance ratio *measured off the
render* as the camera moves from fog to full sun (Beat 2's world tour reuses the scene
under three lightings). The split-off's opening is the Optics thin-film machinery pointed
at stray light: a real multi-element 3D lens barrel with computed double-bounce paths,
the bounced fraction accumulating on the sensor as a visible wash while the shadow floor
rises — the 1000:1 → under 100:1 collapse measured from the render, replacing today's
asserted arithmetic panel; Beat 3's inherited visuals re-render from that simulation.
Cost: parent 1 opening (+ scene relights for Beat 2); split-off 1 opening + 1 beat
re-render in 3D.

**Cross-references.** Beat 1 S8's "Dynamic range, in Episode six" — **true** (Ep6 is
Dynamic Range in the current order) and Beat 4 S3's "Episode six bent that curve" — true;
both untouched. Beat 3 S2's "The reflection episode counted the toll" and S10's "the
interference episode's coatings" — no numbers spoken; true (Ep31, Ep36), and they travel
with the split-off unharmed. Beat 4 S10's white-balance pointer is repaired as above.
Split candidate in the bin: none under the recommendation — the tone-curve split was
declined, not binned (its material stays in the parent).

---

## Ep60 — What is White Balance? (800 words, 5:51)

| Beat | Topic | Words | Segment |
|---|---|---|---|
| 1 — Light Has a Temperature, and the Scale Runs Backwards | Black body; the kelvin ladder; warm/cool trap; CCT | 187 | 81 s |
| 2 — Your Eye Cheats, and the Sensor Refuses To | Chromatic adaptation; the sensor's raw count; the WB definition | 192 | 81 s |
| 3 — The Correction Is Three Volume Knobs | Channel gains; gray world and its failures; mixed light; the gray card | 208 | 89 s |
| 4 — Where the Decision Lives: Film, Raw, and the Right to Change Your Mind | Film balances; raw vs JPEG; neutrality as a choice; series close | 213 | ~83 s |

**SPLIT — NO HONEST SEAM, and the one candidate is declined on other grounds.** The
episode is a single chain: the ruler (Beat 1) → why a correction is needed (Beat 2) → the
correction (Beat 3) → where the decision lives (Beat 4). Beat 2's definition of white
balance stands on Beat 1's ladder ("if lamplight is *that* orange" presumes the 2,700 K
bulb in the same sitting), and Beat 3 presumes Beat 2's definition. The one named-topic
candidate, Beat 1 as "What is Color Temperature?", is declined: colour temperature already
has a home in the series — Ep30 (Light and Perception) treats it in its own right — so a
Cameras split-off would duplicate an existing episode to solve a length problem. Beat 2
(chromatic adaptation) is likewise declined: it carries the episode's definition (S8) and
is the motivation the whole episode stands on.

**TRIM — recommended: 800 → 623 (−177), ≈5:00 — and do not trim further.** This lands
under the 660-word cap (≈4:25 at the fleet's measured pace; the nominal-pace estimate
sits at the ceiling, stated plainly). It is over the 530 planning target, and the document
says why rather than hiding it: the next cuts available are Beat 3's gray-world failure
(the episode's best teaching passage) and Beat 4's raw/JPEG distinction (the episode's
practical payoff) — cutting either guts the topic to hit a number. As the section's finale,
carrying the series' capture-side close, this is the one episode of the six where the
recommendation is to accept the cap-level trim and let the owner decide whether the
finale earns the override the gate requires.

- Beat 1 — 187 → 151 (−36): compress S8 (34→24 — correlated color temperature and the
  unsayable tint survive), S6 (35→27 — the warm/cool trap survives whole), S2 (36→29 —
  the black-body naming survives), S5 (22→16 — the daylight rungs survive) and S4
  (18→13 — bulb and tungsten survive).
- Beat 2 — 192 → 156 (−36): compress S8 (39→30 — the definition survives verbatim in
  substance), S4 (30→22 — chromatic adaptation named, the walk between rooms survives),
  S3 (33→26), S7 (29→21 — the orange page survives), S9 (15→11) and S6 (16→12).
- Beat 3 — 208 → 158 (−50): delete S7, "Or the failure no single setting can fix: mixed
  light." (10 w — a herald line; S8 states the failure itself, in full). Compress S5
  (49→36 — the gray world assumption stated whole), S6 (40→28 — the lawn failure keeps
  its picture and its skin-tone consequence), S2 (36→27 — the three-knob fix survives)
  and S9 (23→17 — the gray card survives).
- Beat 4 — 213 → 158 (−55): delete S8, "Keep a sunset's fire instead of correcting it
  away." (9 w — the second of S6's two worked examples; the window-light example, S7,
  survives compressed). Compress S2 (38→27 — two film balances and the gel survive),
  S4 (46→34 — raw's note-not-application survives whole), S5 (34→25 — the baked JPEG
  survives), S7 (14→10) and S1 (16→12).
- **Survives untouched:** "Warm and cool describe the room; kelvin describes the furnace
  that would match it," "Because your visual system cheats, continuously and well,"
  "Three volume knobs, set once for the whole picture," "measure the light, do not infer
  it," and the series close — "White balance is the camera admitting that color is an
  interpretation — and handing it to you."

**Production cost.** All 4 beats carry at least one change → **4 whole-beat re-records**;
one beat (Beat 3) contains the package's only outright deletion besides Ep55's. Visuals
orphaned: none — every cut is a compression or a single-sentence deletion whose timed
overlay (the sunset panel in Beat 4) trims with its sentence; the mixed-light plate stays
for S8. **3D note:** the opening is a genuine black-body sequence: a real 3D block of
perfectly absorbing material in a dark foundry, heated through the kelvin range with its
glow *computed* from Planck's law at each temperature, the camera dollying as the ladder
rungs are spoken — replacing today's forge plate + drawn ruler (the ruler itself stays
drawn over the render, hedges intact). Beat conversions: Beat 2's page panels become a
3D lamplit room rendered twice — as the sensor counts it and as adaptation discounts it;
Beat 3's gains are applied to that same rendered room (the gray-world average computed
from the render, the lawn failure shown on a rendered lawn). Beat 4's raw/JPEG panels
stay drawn (genuinely diagrammatic). Cost: 1 new 3D opening + 2 beat conversions; the
forge and mixed-light plates survive as dressing.

**Cross-references.** No spoken episode numbers anywhere in the episode. Beat 4 S10's
"That closes the capture side of the series" stays true in every package — White Balance
remains the section's (and the capture side's) last episode; all four recommended splits
insert before it. Split candidates in the bin: none — Color Temperature and Chromatic
Adaptation were both examined and declined above, with reasons.

---

## Cross-reference and stale-number flags (production-phase repairs)

These ride along with whichever routes the owner picks; nothing here is changed by this
proposal. All six scripts were written against older episode maps, and their spoken
numbers and positional claims were checked against the current 168-episode order.

1. **Stale spoken episode numbers — pre-existing.** Exposure Beat 2's "Episode
   Ninety-Three will spend a whole visit on it" (depth of field — no such episode exists
   today; under the recommended package Depth of Field becomes the new episode after
   F-Number, and the line is corrected in Exposure Beat 2's re-record, which its trim
   already requires). F-Number Beat 4's "diffraction, Episode Seventy-Four's tax"
   (Diffraction is Ep35 today), "Episode Seventy-Two's four percent" (Reflection, Ep31)
   and "Episode Seventy-Five's coatings" (Lens Coating, Ep49) — all three repaired inside
   Beat 4's re-record, which its trim already requires. Beats never re-recorded keep
   their numbers; every beat named above is re-recorded under every package on the table,
   so no stale number survives the recommended package.
2. **A positional claim already wrong as recorded:** F-Number Beat 3's "Last episode
   promised this visit" — the depth-of-field promise was made in Exposure (Ep55), two
   episodes earlier, not in Shutter Speed. Under the recommended split the line is
   replaced by the split-off's new opening; under the trim-only fallback it is reworded
   in Beat 3's re-record. Either way it does not survive.
3. **Positional handoffs the recommended package falsifies (repairs named in the episode
   plans):** Shutter Speed Beat 2's "the next beat's subject" (rolling shutter becomes
   the next *episode's* subject — repaired in Beat 2's re-record) and Contrast Beat 4's
   "the next episode's question" (Veiling Glare intervenes before White Balance —
   repaired in Beat 4's re-record). Under the trim-only fallbacks both lines stay true
   and untouched.
4. **Positional handoffs verified true under every package:** Shutter Speed Beat 1's
   "The exposure episode put three controls on the table"; Shutter Speed Beat 4's "The
   exposure episode stated reciprocity as a law"; ISO Beat 1's verbatim quote of
   Exposure Beat 4 S1 (protected in Ep55's trim plan); F-Number Beat 2's "the shutter's
   ladder from the last episode"; Contrast Beat 1 and Beat 4's two "Episode six"
   citations (Ep6 is Dynamic Range in the current order — the only spoken numbers in the
   six that are still correct); White Balance Beat 4's "That closes the capture side of
   the series."
5. **Title note (pre-existing, not a trim matter):** Ep57's script and card read "What
   is an F-Number?" while sections.json reads "What is F-Number?" — the discrepancy is
   already on the owner's rulings pile; the split-off's cards should be generated under
   whichever title he settles, and this proposal uses the card's form throughout.

## Closing ranking (the owner's steer: split where two topics genuinely live)

1. **Split Ep57 F-Number → + What is Depth of Field?** The cleanest case in the section:
   a named phenomenon, a promise the series already made on the record, seams that need
   one replaced line between them. Do this one even if the package is taken piecemeal.
2. **Split Ep58 ISO → + What is ISO Invariance?** Beat 4 is a single written arc whose
   subject photographers argue about by name; the parent closes on the strongest ending
   any of the six has ("It was bought with photons, or it was not bought."). No content
   is cut anywhere in the episode.
3. **Split Ep59 Contrast → + What is Veiling Glare?** A physical mechanism with its own
   arithmetic, currently the longest beat in the section, sitting between two beats that
   read complete without it. Two one-clause repairs ride in Beat 4's re-record.
4. **Split Ep56 Shutter Speed → + What is Rolling Shutter?** Clean seams and a named
   phenomenon; ranked fourth only because its parent needs the deepest compression of
   the four split parents and its split-off is short. The 3D case for it is the
   strongest in the package — the bent propeller should be computed, not drawn.
5. **Trim Ep55 Exposure → 614 words.** No honest seam; the deepest trim that keeps EV
   and placement. If the owner wants EV as its own episode, that is a new commission
   (~150+ words of new narration), not a split — it is noted in Ep55's section, not
   counted in the package.
6. **Trim Ep60 White Balance → 623 words, and no further.** The one episode where the
   recommendation is restraint: every remaining passage is load-bearing, it is the
   section's finale, and its overage is the drafting template's fault, not the
   episode's. It needs the owner's explicit override under the Dec 28 gate; this
   document recommends he give it.

**Package totals:** 4 splits + 2 trims; series 168 → 172 episodes; Cameras 6 → 10
produced episodes; 20 whole-beat re-records in the six parents (4 + 3 + 3 + 3 + 3 + 4),
1 further whole-beat re-record in the Depth of Field split-off, 5 short new recordings
across the four split-offs (openings and closes), and the 3D work costed per episode
above: 10 genuine 3D openings (6 parents + 4 split-offs) and 12 beat conversions or
re-renders in computed 3D. Nothing is staged or published over the ceiling: every
resulting episode estimates at or under 5:00 at the nominal pace, and the two cap-level
trims estimate ≈4:35–4:40 at the fleet's measured pace.
