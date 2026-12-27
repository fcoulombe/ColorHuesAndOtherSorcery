# Series episode map — section-structured index

**Sections refactor (Dec 20, 2026, owner decisions A/B/C):** the series is
grouped into sections, each with its own sub-index; episode folders are
**numberless slugs** (`episodes/<slug>/`). The single source of truth for
the order is `build-tools/sections.json` — `build_all.py`, `clean_all.py`,
`gen_dashboard.py` and the card hues all derive from it. Flat episode
numbers below are DERIVED (position in the concatenated sections) and
remain the conversational reference. One playlist per section
plus the master playlist; BC6H is cross-listed in the HDR playlist
(playlist property only — its home section is Image Codecs). A reshuffle = edit sections.json,
regenerate cards for renumbered episodes, fix chains/records, rebuild
those episodes — no folder ever renames again. **Decision D (Dec 20,
2026):** DCI-P3 closes the SDR section (Ep14) instead of heading HDR —
P3 is a gamut, not an HDR format. **Decision E (Dec 20, 2026, as
corrected the same day):** Swapchain (Ep20) is a full member of the
HDR section and closes the published HDR block. **Decision G (Dec 20,
2026):** Rainbow joins the perception material at the end of the
series (see the final order below). **Split pass (Dec 20, 2026 —
Decisions F, H, I, J, K, L, M, N, O):** the Ep21 split was produced —
Episode A "What is HDR Color Data?" closes HDR at Ep21, Episode B
"What is OpenEXR?" is new in Image Codecs, immediately before BC6H;
the Codecs section split into Image Codecs and Video Codecs (H); new
sections ruled the same day: Alpha Compositing (I), Color in
Software, Paint expanded to six episodes, Measurement (J), and
Filtering / Anti-Aliasing / Convolution (O). **FINAL ORDER (Dec 20,
2026, evening — plan of record: doc-review/optics-light-split-plan-
2026-12-20.md):** Light/Optics/Perception SPLITS — Displays and
Projectors at Ep22–24; a new Photography and Cameras section at
Ep25–33 (Optics and Lenses at Ep30); Alpha Compositing Ep34–39;
Color in Software Ep40–45; Image Codecs Ep46–52; Video Codecs
Ep53–58; Paint Ep59–64; Measurement Ep65–69; Filtering Ep70–74;
Anti-Aliasing Ep75–79; Convolution Ep80–84; and a new closing
section, Light, at Ep85–88 (Light and Perception, Scattering,
Absorption, Rainbow — Rainbow closes the series again). Series
total: **88 episodes, 15 sections**.

**Decision R (Dec 20, 2026, late evening — Displays expansion,
Photography amendment, Display Calibration amendment, CRT/Plasma
amendment — FINAL):** the produced Projectors (Ep24) and Screens
(Ep28) episodes STAY as survey/intro episodes. Displays and
Projectors runs Ep22–34 (13 episodes): Display Fundamentals (22,
produced); CRT (23 — NEW standalone, amendment 3, first of the
technology episodes); the Projectors survey (24, produced); DLP
(25), 3LCD (26) and LCoS (27); the Screens survey (28, produced);
LCD and Mini LED (29), QLED (30), OLED (31), Plasma (32 — NEW
standalone, split out of the combined MicroLED and Plasma draft
by amendment 3), MicroLED (33 — standalone) and Display
Calibration (34 — NEW, amendment 2, closes the section).
Photography and Cameras runs Ep35–46 (Optics and Lenses at Ep40),
including the amendment-1 additions Shutter Speed (42), ISO (44)
and Contrast (45). Downstream: Alpha Compositing Ep47–52; Color
in Software Ep53–58; Image Codecs Ep59–65 (RGBM 63, OpenEXR 64,
BC6H 65); Video Codecs Ep66–71 (CICP 71); Paint Ep72–77;
Measurement Ep78–82; Filtering Ep83–87; Anti-Aliasing Ep88–92;
Convolution Ep93–97; Light Ep98–101 (Light and Perception 98,
Rainbow 101 — Rainbow closes the series). Series total: **101
episodes, 15 sections**. The intermediate 95- and 98-episode
states were written or briefed the same evening and superseded
by amendments 2 and 3 before the records landed.
Scoping plan: doc-review/displays-expansion-plan-2026-12-20.md.

**Dec 21, 2026 (FOUR rulings — CRT move, phenomena move, new
Optics and Lenses section — FINAL):** (1) CRT moves within
Displays and Projectors from Ep23 to Ep27, immediately before
Screens — the projector family now runs Projectors survey
(23, produced), DLP (24), 3LCD (25) and LCoS (26), then CRT
(27) and Screens (28, produced); the rest of Displays and
Projectors is unchanged (Ep22–34). (2+3) The five phenomena
episodes — Reflection, Refraction, Diffraction, Interference,
Polarization — LEAVE Photography and Cameras and join the
closing Light section, relative order kept, after Light and
Perception and before Scattering. (4) A NEW standalone section,
Optics and Lenses (Ep35–42), sits between Displays and
Projectors and Photography and Cameras: the produced survey
episode Optics and Lenses opens it at Ep35, plus seven new
planned episodes — Convex Lens (36), Concave Lens (37), Focal
Length (38), Lens Aberration (39), Lens Coating (40), Aspheric
Lens (41) and Zoom Lens (42) (drafts commissioned separately;
records only). Photography and Cameras keeps six camera
episodes at Ep43–48 (Exposure 43, Shutter Speed 44, F-Number
45, ISO 46, Contrast 47, White Balance 48). Downstream: Alpha
Compositing Ep49–54; Color in Software Ep55–60; Image Codecs
Ep61–67 (RGBM 65, OpenEXR 66, BC6H 67); Video Codecs
Ep68–73 (CICP 73); Paint Ep74–79; Measurement Ep80–84;
Filtering Ep85–89; Anti-Aliasing Ep90–94; Convolution
Ep95–99; Light Ep100–108 (Light and Perception 100,
Reflection 101, Refraction 102, Diffraction 103, Interference
104, Polarization 105, Scattering 106, Absorption 107, Rainbow
108 — Rainbow closes the series). Series total: **108
episodes, 16 sections**. Scoping plan:
doc-review/optics-section-plan-2026-12-21.md.

**Dec 21, 2026 (FIFTH ruling — Light section moves up, Photography
and Cameras renamed Cameras — FINAL):** the whole Light section
moves up to sit immediately after Displays and Projectors, before
Optics and Lenses; "Photography and Cameras" is renamed
**Cameras**. Light runs Ep35–43 (Light and Perception 35,
Reflection 36, Refraction 37, Diffraction 38, Interference 39,
Polarization 40, Scattering 41, Absorption 42, Rainbow 43 —
Rainbow closes the Light section, no longer the series).
Optics and Lenses runs Ep44–51 (survey 44, Convex Lens 45,
Concave Lens 46, Focal Length 47, Lens Aberration 48, Lens
Coating 49, Aspheric Lens 50, Zoom Lens 51). Cameras runs
Ep52–57. Downstream: Alpha Compositing Ep58–63; Color in
Software Ep64–69; Image Codecs Ep70–76 (RGBM 74, OpenEXR 75,
BC6H 76); Video Codecs Ep77–82 (CICP 82); Paint Ep83–88;
Measurement Ep89–93; Filtering Ep94–98; Anti-Aliasing
Ep99–103; Convolution Ep104–108 — Bilateral Filter (108)
closes the series. Series total: **108 episodes, 16 sections**.

**Dec 21, 2026 (04:46 EST rulings — Displays internal reorder,
Light section renamed):** (1) Screens and CRT move BEFORE the
projector family within Displays and Projectors: Display
Fundamentals (22), Screens (23, produced), CRT (24), Projectors
(25, produced), DLP (26), 3LCD (27), LCoS (28); Episodes 29–34
unchanged. (2) The Light section (Ep35–43) is renamed **Light
and Perception** — name only; its episodes and order are
unchanged. Series total unchanged: **108 episodes, 16
sections**.

**Dec 21, 2026 (04:56 EST ruling — Displays and Projectors
SPLITS into Screens and Projectors; supersedes the Displays
half of the 04:46 EST rulings):** the display block becomes
TWO sections, Screens first. **Screens (22–30):** Display
Fundamentals (22), Screens (23, produced), CRT (24), LCD and
Mini LED (25), QLED (26), OLED (27), Plasma (28), MicroLED
(29), Display Calibration (30, closes Screens). **Projectors
(31–34):** Projectors (31, produced), DLP (32), 3LCD (33),
LCoS (34). Numbers 22–34 are preserved as a block and
everything from Ep35 on is unchanged (the Light and
Perception rename stands). Series total unchanged: **108
episodes, 17 sections**.

**Dec 21, 2026 (COLOR-FIRST PASS — owner adopted in the publishing
chat Dec 21, 2026, 10:57 EST, "Adopt the color-first order";
implementation confirmed Dec 21, 2026, 18:55 EST):** the sections
are REORDERED so the directly color-relevant material comes first
and the highly-related-but-not-directly-color material moves
later. **Alpha Compositing (22–27)** and **Color in Software
(28–33)** now sit immediately after HDR, followed by **Paint
(34–39)** and **Measurement (40–44)**; the codec sections form
the bridge (Image Codecs 45–51, Video Codecs 52–57); the
hardware / perception / capture block follows (Screens 58–66,
Projectors 67–70, Light and Perception 71–79, Optics and Lenses
80–87, Cameras 88–93); Filtering (94–98), Anti-Aliasing
(99–103) and Convolution (104–108) are unchanged at the end.
Episodes 1–21 keep their numbers. Internal episode order inside
each section is unchanged. Series total unchanged: **108
episodes, 17 sections**. Spoken cross-reference audit under the
new order: doc-review/color-first-xref-audit-2026-12-21.md.

**Dec 21, 2026 (CAMERA TRIO + ATLAS PASS — owner ruling in the
publishing chat, ~21:33 EST, "Add the camera trio and set up the
atlas section"; SETUP ONLY — no drafting, narration or production
commissioned):** three capture episodes are inserted at the FRONT
of Cameras — **What is a Bayer Filter? (88), What is Demosaicing?
(89), What is Camera RAW? (90)** — ahead of the existing six
(Exposure 91, Shutter Speed 92, F-Number 93, ISO 94, Contrast 95,
White Balance 96). Cameras runs **Ep88–96** (9 episodes).
Everything after Cameras shifts +3: Filtering (97–101),
Anti-Aliasing (102–106), Convolution (107–111). The CORE series
is now **111 episodes** and still closes with Bilateral Filter
(Ep111). A new final section, **Color Spaces and Models
(Ep112+)**, is an OPEN-ENDED atlas / living reference — NOT part
of the closed core curriculum — opening with 14 starter entries
(Ep112–125: CIELAB, CIELUV, OKLab, OKLCH, Munsell Color System,
Natural Color System, ICtCp, IPT, CAM16, Adobe RGB, ProPhoto RGB,
ACEScg, scRGB, YCoCg), recorded as stubs under a fixed entry
template (problem solved; coordinates; primaries / white point /
transfer function where relevant; linear vs encoded; where used;
conversion pitfalls). Series total: **125 episodes, 18
sections** (111 core + 14 atlas stubs, atlas open-ended).
Cross-reference audit for the +3 tail shift:
doc-review/atlas-shift-xref-audit-2026-12-21.md.

**Dec 23, 2026 (BLEND MODES ATLAS PASS — owner ruling in the
Color chat, Dec 23, 2026: a section at the end that explains
blend modes one at a time, for anyone who wants to know about
obscure blend modes; SETUP ONLY — no drafting, narration or
production commissioned):** a SECOND open-ended atlas section,
**Blend Modes (Ep126+)**, is appended AFTER Color Spaces and
Models — nothing renumbers; the atlases grow by appending at
the end. It opens with 20 starter entries (Ep126–145: Dissolve,
Darken, Color Burn, Linear Burn, Darker Color, Lighten, Color
Dodge, Lighter Color, Vivid Light, Linear Light, Pin Light,
Hard Mix, Difference, Exclusion, Subtract, Divide, Hue,
Saturation, Color, Luminosity) — one episode per standard
editor blend mode NOT already treated elsewhere in the series:
Ep26 (What is Additive Blending?) treats Plus / Linear Dodge in
depth, and Normal is the over operator itself (Ep24, What is
Porter-Duff?) and gets no atlas entry. Multiply, Screen, Overlay,
Soft Light and Hard Light — formerly surveyed in Ep26 — are
treated in this atlas (entries 147–151), after Ep26's Dec 2026
refocus made it a purely additive episode, recorded as
stubs under a fixed entry template (the formula; its neutral
element; darkens, lightens, or both; separable or
non-separable; where editors expose it; behaviour in linear
and HDR data). Series total: **145 episodes, 19 sections**
(111 core + 14 color-spaces atlas stubs + 20 blend-modes atlas
stubs, both atlases open-ended).

**Dec 23, 2026 (ALPHA-TO-COVERAGE PASS — owner ruling in the
Color chat, Dec 23, 2026, 17:07 EST, "Add Alpha-to-Coverage in
Anti-Aliasing after MSAA (Convolution and the atlases shift +1)";
SETUP ONLY — no drafting, narration or production commissioned):**
a NEW episode, **What is Alpha-to-Coverage? (Ep105)**, is
inserted in Anti-Aliasing immediately after MSAA (Ep104), so
Anti-Aliasing runs **Ep102–107** (6 episodes). Everything from
old Ep105 onward shifts +1: FXAA (106), TAA (107), Convolution
(Ep108–112; Bilateral Filter, Ep112, still closes the CORE
series), Color Spaces and Models atlas (Ep113–126), Blend Modes
atlas (Ep127–146). The CORE series is now **112 episodes**. The
calendar stays keyed by POSITION: every episode from old Ep105
onward takes the next weekly Wednesday slot (Bilateral Filter
lands Wed Dec 6, 2028; the last Blend Modes slot becomes Wed
Aug 1, 2029). Series total: **146 episodes, 19 sections**
(112 core + 14 color-spaces atlas stubs + 20 blend-modes atlas
stubs, both atlases open-ended). Cross-reference audit for the
+1 tail shift: doc-review/a2c-shift-xref-audit-2026-12-23.md.

**Dec 23, 2026 (BLEND MODES ATLAS APPEND PASS — owner ruling
in the Color chat, Dec 23, 2026, 18:07 EST, approving the full
Ep26 package with Option 1 of the Ep26 proposal §3.3; SETUP
ONLY — no drafting, narration or production commissioned):**
five entries are APPENDED at the end of the Blend Modes atlas —
Multiply (Ep147), Screen (Ep148), Overlay (Ep149), Soft Light
(Ep150), Hard Light (Ep151) — the five modes formerly surveyed
in Ep26, moved here because Ep26's refocus made it a purely
additive episode (What is Additive Blending?). Nothing
renumbers; the atlases grow by appending at the end. The
calendar stays keyed by POSITION: the five take the next weekly
Wednesday slots after Wed Aug 1, 2029 (Wed Aug 8, Aug 15,
Aug 22, Aug 29 and Sep 5, 2029). Series total: **151 episodes,
19 sections** (112 core + 14 color-spaces atlas stubs + 25
blend-modes atlas stubs, both atlases open-ended).

**Dec 24, 2026 (ORDER-INDEPENDENT TRANSPARENCY INSERT PASS —
owner ruling in the Color chat, Dec 24, 2026, 13:37 EST, "After
Premultiplied Alpha, before Additive Blending"; SETUP ONLY — no
drafting, narration or production commissioned):** a NEW
episode, **What is Order-Independent Transparency? (Ep26)**, is
inserted in Alpha Compositing immediately after Premultiplied
Alpha (Ep25), so Alpha Compositing runs **Ep22–28** (7
episodes). Everything from old Ep26 onward shifts +1: Additive
Blending (27), Linear vs Gamma Blending (28), Color in Software
(Ep29–34), Paint (Ep35–40), Measurement (Ep41–45), Image Codecs
(Ep46–52), Video Codecs (Ep53–58), Screens (Ep59–67),
Projectors (Ep68–71), Light and Perception (Ep72–80), Optics
and Lenses (Ep81–88), Cameras (Ep89–97), Filtering (Ep98–102),
Anti-Aliasing (Ep103–108), Convolution (Ep109–113; Bilateral
Filter, Ep113, still closes the CORE series), Color Spaces and
Models atlas (Ep114–127), Blend Modes atlas (Ep128–152). The
CORE series is now **113 episodes**. The calendar stays keyed
by POSITION: every episode from old Ep26 onward takes the next
weekly Wednesday slot (Bilateral Filter lands Wed Dec 13,
2028; the last Color Spaces slot becomes Wed Mar 21, 2029;
Blend Modes run Wed Mar 28 – Wed Sep 12, 2029). Series total:
**152 episodes, 19 sections** (113 core + 14 color-spaces
atlas stubs + 25 blend-modes atlas stubs, both atlases
open-ended). Cross-reference audit for the +1 tail shift:
doc-review/oit-insert-xref-audit-2026-12-24.md.

**Dec 24, 2026 (SCREEN-DOOR TRANSPARENCY INSERT PASS + LINEAR
VS GAMMA BLENDING REPOSITION — owner rulings in the Color
chat, Dec 24, 2026: 23:42 EST, "In Alpha, after OIT", and
23:44 EST, Linear vs Gamma Blending moves to before
Premultiplied Alpha; SETUP ONLY — no drafting, narration or
production commissioned):** a NEW episode, **What is
Screen-Door Transparency? (Ep28)**, is inserted in Alpha
Compositing immediately after Order-Independent Transparency
(Ep27), and **Linear vs Gamma Blending is repositioned within
the section to Ep25**, immediately after Porter-Duff. Alpha
Compositing FINAL order: **Ep22–29** (8 episodes) — Alpha
(22), Painter's Algorithm (23), Porter-Duff (24), Linear vs
Gamma Blending (25), Premultiplied Alpha (26),
Order-Independent Transparency (27), Screen-Door Transparency
(28), Additive Blending (29 — now the section finale).
Everything after Alpha Compositing shifts +1 for the insert
(the Linear move is inside the section): Color in Software
(Ep30–35), Paint (Ep36–41), Measurement (Ep42–46), Image
Codecs (Ep47–53), Video Codecs (Ep54–59), Screens
(Ep60–68), Projectors (Ep69–72), Light and Perception
(Ep73–81), Optics and Lenses (Ep82–89), Cameras
(Ep90–98), Filtering (Ep99–103), Anti-Aliasing
(Ep104–109), Convolution (Ep110–114; Bilateral Filter,
Ep114, still closes the CORE series), Color Spaces and Models
atlas (Ep115–128), Blend Modes atlas (Ep129–153). The
CORE series is now **114 episodes**. The calendar stays keyed
by POSITION: every episode from old Ep29 onward takes the next
weekly Wednesday slot (Bilateral Filter lands Wed Dec 20,
2028; the last Color Spaces slot becomes Wed Mar 28, 2029;
Blend Modes run Wed Apr 4 – Wed Sep 19, 2029). Series total:
**153 episodes, 19 sections** (114 core + 14 color-spaces
atlas stubs + 25 blend-modes atlas stubs, both atlases
open-ended). Cross-reference audit for the insert +
reposition: doc-review/screen-door-insert-xref-audit-2026-12-24.md.

**Dec 25, 2026 (APPENDIX RESTRUCTURE PASS — owner rulings in the Color
chat, Dec 24, 2026: Software appendix 23:52–23:54 EST; Light and
Perception after Alpha 23:54 EST; Optics after Light 23:55 EST;
Cameras after Optics 23:55 EST; Screens after Cameras 23:55 EST;
Projectors after Screens 23:55 EST; SETUP ONLY — no drafting,
narration or production commissioned):** five sections move up
directly behind Alpha Compositing — Light and Perception
(Ep30–38), Optics and Lenses (Ep39–46), Cameras (Ep47–55),
Screens (Ep56–64), Projectors (Ep65–68) — with their internal
order unchanged, and Color in Software leaves the core entirely
to become a 14-episode APPENDIX at the very end of the series
(Ep148–161), after the Blend Modes atlas: three concept episodes
(What is a Working Color Space? 148, What is a Scene-Referred
Color Space? 149, What is a Color Pipeline? 150), SDR/HDR pairs
for DaVinci Resolve (151–152), Blender (153–154), Unreal Engine
(155–156), Unity (157–158) and Substance Painter (159–160), and
What is OpenColorIO? (161) — the existing produced episode — as
the finale. The produced tool episodes (Color in DaVinci
Resolve / Color in Blender / Color in Unreal Engine) are the
source material for their SDR/HDR split pairs; their folders stay
untouched on disk. Paint (Ep69–74), Measurement (Ep75–79), Image
Codecs (Ep80–86), Video Codecs (Ep87–92), Filtering (Ep93–97),
Anti-Aliasing (Ep98–103) and Convolution (Ep104–108) keep their
relative order behind the moved block; Bilateral Filter (Ep108)
still closes the CORE series, now 108 episodes. **ACES and ICC
Profiles are DISPLACED — AWAITING OWNER RULING:** neither is in
the new structure; their folders and production stay untouched
on disk, and nothing is deleted. The calendar stays keyed by
POSITION: every episode from old Ep30 onward takes the next
weekly Wednesday slot (Bilateral Filter lands Wed Nov 8, 2028;
the last Color Spaces slot becomes Wed Feb 14, 2029; Blend Modes
run Wed Feb 21 – Wed Aug 8, 2029; the Color in Software appendix
runs Wed Aug 15 – Wed Nov 14, 2029). Series total: **161
episodes, 19 sections** (108 core + 14 color-spaces atlas stubs +
25 blend-modes atlas stubs + 14 software appendix episodes; the
atlases and the appendix are open-ended). Cross-reference audit
for the restructure: doc-review/appendix-restructure-xref-audit-2026-12-25.md.


**Dec 26, 2026 (LIGHT SECTION SPLIT PASS — owner approved the
recommended package of doc-review/light-section-split-proposal-
2026-12-26.md, Color chat, Dec 26, 2026; RECORDS ONLY — no
drafting, narration or production commissioned in this pass):**
Light and Perception expands 9 → 13 episodes (Ep30–42).
Reflection (Ep31) SPLITS: beats 1–2 stay as What is Reflection?;
beats 3–4 become a NEW episode, What is the Fresnel Effect?
(Ep32, slug fresnel-effect). Refraction (Ep33) SPLITS THREE
WAYS: beats 1–2 stay; beat 3 becomes What is Dispersion? (Ep34,
slug dispersion) and beat 4 becomes What is Total Internal
Reflection? (Ep35, slug total-internal-reflection). Interference
(Ep37) SPLITS: beats 1–2 stay; beats 3–4 become What is Thin-Film
Interference? (Ep38, slug thin-film-interference). The four new
episodes are setup-only stubs; production is pending and inherits
the parents' recorded beats (seam repairs in the split proposal
and doc-review/light-split-xref-audit-2026-12-26.md).
Diffraction (Ep36), Polarization (Ep39), Scattering (Ep40),
Absorption (Ep41) and Rainbow (Ep42) keep their content and
renumber; the Scattering and Rainbow trims to the 5:00 ceiling
are PENDING PRODUCTION WORK, not done in this pass. Everything
from old Ep39 (Optics and Lenses) onward shifts +4: Optics and
Lenses Ep43–50, Cameras Ep51–59, Screens Ep60–68, Projectors
Ep69–72, Paint Ep73–78, Measurement Ep79–83, Image Codecs
Ep84–90 (RGBM 88, OpenEXR 89, BC6H 90), Video Codecs Ep91–96
(CICP 96), Filtering Ep97–101, Anti-Aliasing Ep102–107 (MSAA
104, Alpha-to-Coverage 105, FXAA 106, TAA 107), Convolution
Ep108–112 — Bilateral Filter (Ep112) still closes the CORE
series, now 112 episodes; the Color Spaces and Models atlas
takes Ep113–126, the Blend Modes atlas Ep127–151, and the Color
in Software appendix Ep152–165, still closing with What is
OpenColorIO? (Ep165). ACES and ICC Profiles remain DISPLACED —
AWAITING OWNER RULING (unchanged). The calendar stays keyed by
POSITION: every episode from old Ep39 onward takes a Wednesday
slot four weeks later (Bilateral Filter lands Wed Dec 6, 2028;
the last Color Spaces slot becomes Wed Mar 14, 2029; Blend Modes
run Wed Mar 21 – Sep 5, 2029; the Color in Software appendix runs
Wed Sep 12 – Dec 12, 2029). Series total: **165 episodes, 19
sections** (112 core + 14 color-spaces atlas stubs + 25
blend-modes atlas stubs + 14 software appendix episodes; the
atlases and the appendix are open-ended). Cross-reference audit
for the split: doc-review/light-split-xref-audit-2026-12-26.md.


**Dec 26, 2026 (MITCHELL-LANCZOS INSERT PASS — owner ruling in the
Color chat, Dec 26, 2026, 11:12 EST: "Add both after Anisotropic
and produce them in full"; RECORDS ONLY in this pass — full
production of both episodes is commissioned and dispatched
separately):** TWO new episodes are inserted at the END of
Filtering, immediately after Anisotropic Filtering (Ep101):
What is Mitchell Filtering? (Ep102, slug mitchell-filtering) and
What is Lanczos Resampling? (Ep103, slug lanczos-resampling),
closing the section at seven episodes (Ep97–103). The owner
flagged both topics as missing from Filtering (Lanczos first,
then Mitchell). Everything from Anti-Aliasing onward shifts +2:
Anti-Aliasing Ep104–109 (MSAA 106, Alpha-to-Coverage 107, FXAA
108, TAA 109), Convolution Ep110–114 — Bilateral Filter (Ep114)
still closes the CORE series, now 114 episodes; the Color
Spaces and Models atlas takes Ep115–128, the Blend Modes atlas
Ep129–153, and the Color in Software appendix Ep154–167, still
closing with What is OpenColorIO? (Ep167). ACES and ICC
Profiles remain DISPLACED — AWAITING OWNER RULING (unchanged).
The calendar stays keyed by POSITION: every episode from old
Ep102 onward takes a Wednesday slot two weeks later (Bilateral
Filter lands Wed Dec 20, 2028; the last Color Spaces slot
becomes Wed Mar 28, 2029; Blend Modes run Wed Apr 4 – Sep 19,
2029; the Color in Software appendix runs Wed Sep 26 – Dec 26,
2029). NO cards regenerated (Dec 26, 2026 card ruling: cards
are title-only; numbers live only at publish and in the TOC).
The live Facebook TOC post still shows the 165-episode order —
the TOC record carries 167; re-mirroring is a separate owner go.
Series total: **167 episodes, 19 sections** (114 core + 14
color-spaces atlas stubs + 25 blend-modes atlas stubs + 14
software appendix episodes; the atlases and the appendix are
open-ended). Cross-reference audit for the insert:
doc-review/mitchell-lanczos-insert-xref-audit-2026-12-26.md
(3 spoken numbered mentions falsified — the three "Episode One
Hundred Two" citations of Aliasing in Supersampling, MSAA and
TAA, healed by the Light split this morning and un-healed by
this shift; 1 seam item: Anisotropic Filtering's beat-4
five-filter summation).


**Dec 26, 2026 (OPTICS SPLIT PASS — owner approved the
recommended mix of doc-review/optics-trim-proposals-2026-12-26.md,
Color chat, Dec 26, 2026, 14:24 EST: "Go with the recommended
mix — series to 169"; RECORDS ONLY in this pass — the split and
trim production is commissioned and dispatched separately):**
TWO episodes in Optics and Lenses SPLIT. What is a Convex Lens?
(Ep44) keeps beats 1–2; its beats 3–4 become What is a Real
Image? (Ep45, slug real-image). What is Focal Length? (Ep47)
keeps beats 1–2; its beats 3–4 become What is Angle of View?
(Ep48, slug angle-of-view). Optics and Lenses now runs Ep43–52
(10 episodes): Optics and Lenses (43), Convex Lens (44), Real
Image (45), Concave Lens (46), Focal Length (47), Angle of View
(48), Lens Aberration (49), Lens Coating (50), Aspheric Lens
(51), Zoom Lens (52). The other five Optics episodes (Concave
Lens, Lens Aberration, Lens Coating, Aspheric Lens, Zoom Lens)
are TRIMMED to the length standard in the parallel production —
no structural change for them here. Everything from old Ep51
(Cameras) onward shifts +2: Cameras Ep53–61, Screens Ep62–70,
Projectors Ep71–74, Paint Ep75–80, Measurement Ep81–85, Image
Codecs Ep86–92 (RGBM 90, OpenEXR 91, BC6H 92), Video Codecs
Ep93–98 (CICP 98), Filtering Ep99–105, Anti-Aliasing Ep106–111
(MSAA 108, Alpha-to-Coverage 109, FXAA 110, TAA 111),
Convolution Ep112–116 — Bilateral Filter (Ep116) still closes
the CORE series, now 116 episodes; the Color Spaces and Models
atlas takes Ep117–130, the Blend Modes atlas Ep131–155, and the
Color in Software appendix Ep156–169, still closing with What
is OpenColorIO? (Ep169). ACES and ICC Profiles remain
DISPLACED — AWAITING OWNER RULING (unchanged). The release
calendar is NOT recomputed: it stays SUPERSEDED/IGNORED under
the owner's Dec 26, 2026 ruling ("Ignore release calendar we
re gonna change strategy and post sections"). NO cards
regenerated in this pass (Dec 26, 2026 card ruling: cards are
title-only; production owns the cards for the nine affected
Optics folders at their 169 positions). The live Facebook TOC
post still shows the 165-episode order — the TOC record carries
169; re-mirroring is a separate owner go. Series total: **169
episodes, 19 sections** (116 core + 14 color-spaces atlas stubs
+ 25 blend-modes atlas stubs + 14 software appendix episodes;
the atlases and the appendix are open-ended). Cross-reference
audit for the split: doc-review/optics-split-xref-audit-2026-12-26.md
(2 spoken positional lines falsified — Convex beat 2's and
Concave beat 4's "two episodes from now"; 1 seam repair in
Focal Length beat 1; 0 numbered citations newly falsified in
the tail; a 9-mention stale-number catalogue for the seven
Optics scripts with their correct 169 values).


**Dec 27, 2026 (REFRACTION MERGE PASS — owner ruling in the
Color chat, Dec 27, 2026: "Actually, let's combine dispersion
and critical angles"; the Refraction family titles and the
matched intro/outro card instruction are his from the same
conversation): Refraction (Ep33) is RETITLED "What is
Refraction: Snell's Law?" (title only), and Dispersion
(old Ep34) and the Critical Angle (old Ep35) MERGE into one
episode at Ep34 — "What is Refraction: Dispersion and
Critical Angle?" (new slug dispersion-and-critical-angle;
Dispersion's beat becomes beat 1, Critical Angle's beat
becomes beat 2, narration inherited verbatim). Light and
Perception contracts 13 → 12 episodes (Ep30–41); everything
from old Ep36 onward renumbers −1 (OpenColorIO closes at
Ep168; Bilateral Filter closes the core at Ep115). NO cards
regenerated for the renumbered tail (Dec 26, 2026 card
ruling: cards are title-only); the merged episode's cards
are generated fresh as a matched pair at its position-34
hue (217.8°). The live Facebook TOC post still shows the
165-episode order — the TOC record carries 168;
re-mirroring is a separate owner go. Series total: **168
episodes, 19 sections** (115 core + 14 color-spaces atlas
stubs + 25 blend-modes atlas stubs + 14 software appendix
episodes; the atlases and the appendix are open-ended).

**Dec 27, 2026 (ALPHA 25/26 SWAP PASS — owner ruling in the
Color chat, Dec 27, 2026, by tap on the swap option):** within
Alpha Compositing, **What is Premultiplied Alpha?** and **What
is Linear vs Gamma Blending?** swap positions — Premultiplied
Alpha becomes **Ep25** and Linear vs Gamma Blending becomes
**Ep26** — so Porter-Duff's (Ep24) closing line ("it is the
next episode: premultiplied alpha") is true. RECORDS ONLY: no
narration re-recorded, nothing rebuilt, no card regenerated;
both episodes are already PUBLIC on YouTube (Dec 27, 2026)
with title-only cards, and their baked card hues now sit one
slot off the position formula — accepted by the owner. The
YouTube metadata pass (playlist order, description headers
and chains, end screens) runs separately. NOT fixed by the
swap (rulings pile, narration untouched): Porter-Duff's Plus
"two episodes from now" line, Premultiplied Alpha's closing
"That is the next episode" line (pointing at additive
effects), and Linear vs Gamma Blending's section-exit close.
Series total: **168 episodes, 19 sections** (unchanged).
Mapping: hidden_files/alpha-25-26-swap-mapping-2026-12-27.json.

## Section 1 · Color Fundamentals

- **1 · 1.1 — Colors Are Complicated** (`intro`) — produced
- **2 · 1.2 — What is a Color Model?** (`whats-a-color-model`) — produced
- **3 · 1.3 — What is a Color Model? HSV** (`hsv`) — produced
- **4 · 1.4 — What is a Color Model? LMS, Pantones, LUV, XYZ** (`lms-pantone-xyz`) — produced
- **5 · 1.5 — What is a Color Space?** (`color-space`) — produced
- **6 · 1.6 — What is Dynamic Range?** (`dynamic-range`) — produced

## Section 2 · SDR

- **7 · 2.1 — What is SDR?** (`sdr`) — produced
- **8 · 2.2 — What is an sRGB Texture?** (`srgb-texture`) — produced
- **9 · 2.3 — What is a LUT?** (`lut`) — produced
- **10 · 2.4 — What is ITU Recommendations BT Standards?** (`bt-standards`) — produced
- **11 · 2.5 — What is Y′CbCr?** (`ycbcr`) — produced
- **12 · 2.6 — What is Y′CbCr Matrix?** (`ycbcr-matrix`) — produced
- **13 · 2.7 — What is Y′CbCr Texture?** (`ycbcr-texture`) — produced
- **14 · 2.8 — What is DCI-P3?** (`dci-p3`) — produced

## Section 3 · HDR

- **15 · 3.1 — What is HDR?** (`hdr`) — produced
- **16 · 3.2 — What is PQ?** (`pq`) — produced
- **17 · 3.3 — What is HLOG?** (`hlog`) — produced
- **18 · 3.4 — What is HDR10 and HDR10+?** (`hdr10-hdr10plus`) — produced
- **19 · 3.5 — What is Dolby Vision?** (`dolby-vision`) — produced
- **20 · 3.6 — What is VK_EXT_swapchain_colorspace?** (`swapchain-colorspace`) — produced
- **21 · 3.7 — What is HDR Color Data?** (`hdr-color-data`) — produced — Episode A of the Ep21 split (Dec 20, 2026); closes the HDR section

## Section 4 · Alpha Compositing

- **22 · 4.1 — What is Alpha?** (`alpha`) — planned — moved from Ep58 to Ep22 in the Dec 21, 2026 color-first pass
- **23 · 4.2 — What is Painter's Algorithm?** (`painters-algorithm`) — planned — moved from Ep59 to Ep23 in the Dec 21, 2026 color-first pass
- **24 · 4.3 — What is Porter-Duff?** (`porter-duff`) — planned — fuller working title: "Porter-Duff: Src-Over and Friends" (the episode title for now is the short form, owner's ruling Dec 20, 2026) — moved from Ep60 to Ep24 in the Dec 21, 2026 color-first pass
- **25 · 4.4 — What is Premultiplied Alpha?** (`premultiplied-alpha`) — planned — moved from Ep61 to Ep25 in the Dec 21, 2026 color-first pass — moved from Ep25 to Ep26 in the Dec 24, 2026 Screen-Door Transparency insert pass (Linear vs Gamma Blending repositioned ahead of it within Alpha Compositing) — moved from Ep26 to Ep25 in the Dec 27, 2026 Alpha 25/26 swap pass (owner ruling, Color chat, Dec 27, 2026 — swapped with Linear vs Gamma Blending so Porter-Duff's closing line names the true next episode; records only, the episode is already PUBLIC on YouTube)
- **26 · 4.5 — What is Linear vs Gamma Blending?** (`linear-vs-gamma-blending`) — planned — moved from Ep28 to Ep25 in the Dec 24, 2026 Linear vs Gamma Blending reposition (owner ruling, Color chat, Dec 24, 2026, 23:44 EST — within Alpha Compositing, to before Premultiplied Alpha) — moved from Ep25 to Ep26 in the Dec 27, 2026 Alpha 25/26 swap pass (owner ruling, Color chat, Dec 27, 2026 — swapped with Premultiplied Alpha; records only, the episode is already PUBLIC on YouTube)
- **27 · 4.6 — What is Order-Independent Transparency?** (`order-independent-transparency`) — planned — NEW episode inserted after Premultiplied Alpha in the Dec 24, 2026 Order-Independent Transparency pass (owner ruling, Color chat, Dec 24, 2026, 13:37 EST; SETUP ONLY — no draft, narration or production commissioned)
- **28 · 4.7 — What is Screen-Door Transparency?** (`screen-door-transparency`) — planned — NEW episode inserted after Order-Independent Transparency in the Dec 24, 2026 Screen-Door Transparency insert pass (owner ruling, Color chat, Dec 24, 2026, 23:42 EST; SETUP ONLY — no draft, narration or production commissioned) — moved from Ep26 to Ep27 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 within Alpha Compositing)
- **29 · 4.8 — What is Additive Blending?** (`additive-blend-modes`) — planned — moved from Ep27 to Ep29 in the Dec 24, 2026 Screen-Door Transparency insert pass (Screen-Door Transparency inserted ahead of it; Linear vs Gamma Blending repositioned within Alpha Compositing) — now the Alpha Compositing section finale

## Section 5 · Light and Perception

- **30 · 5.1 — What is Light and Perception?** (`light-perception`) — produced — heads the Light and Perception section (split of Light/Optics/Perception, owner plan Dec 20, 2026); the section moved up beside Displays and Projectors in the Dec 21, 2026 fifth ruling (was Ep98 in the 101-episode map, Ep100 in the four-rulings map) and was renamed Light and Perception in the Dec 21, 2026 (04:46 EST) pass — moved from Ep72 to Ep73 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep73 to Ep30 in the Dec 25, 2026 appendix restructure pass — the Light and Perception section expanded 9 → 13 around it in the Dec 26, 2026 Light section split pass (Reflection, Refraction and Interference splits); its number is unchanged
- **31 · 5.2 — What is Reflection?** (`reflection`) — planned — in the Light and Perception section (moved from Photography and Cameras Dec 21, 2026; was Ep35 in the 101-episode map) — moved from Ep73 to Ep74 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep74 to Ep31 in the Dec 25, 2026 appendix restructure pass — SPLIT in the Dec 26, 2026 Light section split pass: beats 1–2 stay here; beats 3–4 become What is the Fresnel Effect? (Ep32)
- **32 · 5.3 — What is the Fresnel Effect?** (`fresnel-effect`) — planned — NEW episode split off Reflection (beats 3–4) in the Dec 26, 2026 Light section split pass (owner approved the recommended package, Color chat, Dec 26, 2026; SETUP ONLY — stub folder created, production pending)
- **33 · 5.4 — What is Refraction: Snell's Law?** (`refraction`) — planned — in the Light and Perception section (moved from Photography and Cameras Dec 21, 2026; was Ep36 in the 101-episode map) — moved from Ep74 to Ep75 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep75 to Ep32 in the Dec 25, 2026 appendix restructure pass — SPLIT THREE WAYS in the Dec 26, 2026 Light section split pass: beats 1–2 stay here; beat 3 becomes What is Dispersion? (Ep34) and beat 4 becomes What is Total Internal Reflection? (Ep35) — RETITLED in the Dec 27, 2026 Refraction merge pass (owner ruling, Color chat, Dec 27, 2026): "What is Refraction?" → "What is Refraction: Snell's Law?" (title only; slug, position and content unchanged)
- **34 · 5.5 — What is Refraction: Dispersion and Critical Angle?** (`dispersion-and-critical-angle`) — produced — MERGED in the Dec 27, 2026 Refraction merge pass (owner ruling, Color chat, Dec 27, 2026: "Actually, let's combine dispersion and critical angles"): What is Dispersion? (old Ep34, slug dispersion) becomes beat 1 and What is the Critical Angle? (old Ep35, slug total-internal-reflection) becomes beat 2 of one episode, narration inherited verbatim from both (Dispersion 215 words / 9 sentences; Critical Angle 206 words / 13 sentences); produced in the merge pass in episodes/dispersion-and-critical-angle/ (the two source folders stay on disk untouched)
- **35 · 5.6 — What is Diffraction?** (`diffraction`) — planned — in the Light and Perception section (moved from Photography and Cameras Dec 21, 2026; was Ep37 in the 101-episode map) — moved from Ep75 to Ep76 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep76 to Ep33 in the Dec 25, 2026 appendix restructure pass — moved from Ep33 to Ep36 in the Dec 26, 2026 Light section split pass — moved from Ep36 to Ep35 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **36 · 5.7 — What is Interference?** (`interference`) — planned — in the Light and Perception section (moved from Photography and Cameras Dec 21, 2026; was Ep38 in the 101-episode map) — moved from Ep76 to Ep77 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep77 to Ep34 in the Dec 25, 2026 appendix restructure pass — SPLIT in the Dec 26, 2026 Light section split pass: beats 1–2 stay here; beats 3–4 become What is Thin-Film Interference? (Ep38) — moved from Ep37 to Ep36 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **37 · 5.8 — What is Iridescence?** (`thin-film-interference`) — planned — NEW episode split off Interference (beats 3–4) in the Dec 26, 2026 Light section split pass (owner approved the recommended package, Color chat, Dec 26, 2026; SETUP ONLY — stub folder created, production pending) — RETITLED in the Dec 26, 2026 retitle pass (owner ruling, Color chat, Dec 26, 2026): "What is Thin-Film Interference?" → "What is Iridescence?" (title only; slug, position and content unchanged) — moved from Ep38 to Ep37 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **38 · 5.9 — What is Polarization?** (`polarization`) — planned — in the Light and Perception section (moved from Photography and Cameras Dec 21, 2026; was Ep39 in the 101-episode map) — moved from Ep77 to Ep78 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep78 to Ep35 in the Dec 25, 2026 appendix restructure pass — moved from Ep35 to Ep39 in the Dec 26, 2026 Light section split pass — moved from Ep39 to Ep38 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **39 · 5.10 — What is Scattering?** (`scattering`) — planned — moved from Ep78 to Ep79 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep79 to Ep36 in the Dec 25, 2026 appendix restructure pass — moved from Ep36 to Ep40 in the Dec 26, 2026 Light section split pass — moved from Ep40 to Ep39 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **40 · 5.11 — What is Absorption?** (`absorption`) — planned — moved from Ep79 to Ep80 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep80 to Ep37 in the Dec 25, 2026 appendix restructure pass — moved from Ep37 to Ep41 in the Dec 26, 2026 Light section split pass — moved from Ep41 to Ep40 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **41 · 5.12 — What is a Rainbow?** (`rainbow`) — script-drafted — closes the Light and Perception section at Ep80 (fifth ruling, Dec 21, 2026; no longer the series finale) — moved from Ep80 to Ep81 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep81 to Ep38 in the Dec 25, 2026 appendix restructure pass — moved from Ep38 to Ep42 in the Dec 26, 2026 Light section split pass — moved from Ep42 to Ep41 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 6 · Optics and Lenses

- **42 · 6.1 — What is Optic and Lenses?** (`optics-lenses`) — produced — heads the Optics and Lenses section (Dec 21, 2026; moved from Photography and Cameras, was Ep40 in the 101-episode map and Ep35 in the four-rulings map) — moved from Ep81 to Ep82 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep82 to Ep39 in the Dec 25, 2026 appendix restructure pass — moved from Ep39 to Ep43 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep43 to Ep42 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **43 · 6.2 — What is a Convex Lens?** (`convex-lens`) — planned — NEW (Dec 21, 2026, new Optics and Lenses section); draft delivered Dec 21, 2026 — moved from Ep82 to Ep83 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep83 to Ep40 in the Dec 25, 2026 appendix restructure pass — moved from Ep40 to Ep44 in the Dec 26, 2026 Light section split pass (+4 tail shift) — SPLIT in the Dec 26, 2026 Optics split pass: beats 1–2 stay; beats 3–4 become What is a Real Image? (Ep45) — moved from Ep44 to Ep43 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **44 · 6.3 — What is a Real Image?** (`real-image`) — planned — NEW episode split off Convex Lens (beats 3–4) in the Dec 26, 2026 Optics split pass (owner approved the recommended mix of doc-review/optics-trim-proposals-2026-12-26.md, Color chat, Dec 26, 2026, 14:24 EST: "Go with the recommended mix — series to 169"; production commissioned and in flight — dispatched separately; stub folder created in this pass) — moved from Ep45 to Ep44 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **45 · 6.4 — What is a Concave Lens?** (`concave-lens`) — planned — NEW (Dec 21, 2026, new Optics and Lenses section); draft delivered Dec 21, 2026 — moved from Ep83 to Ep84 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep84 to Ep41 in the Dec 25, 2026 appendix restructure pass — moved from Ep41 to Ep45 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep45 to Ep46 in the Dec 26, 2026 Optics split pass (+1 in-section shift) — moved from Ep46 to Ep45 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **46 · 6.5 — What is Focal Length?** (`focal-length`) — planned — NEW (Dec 21, 2026, new Optics and Lenses section); draft delivered Dec 21, 2026 — moved from Ep84 to Ep85 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep85 to Ep42 in the Dec 25, 2026 appendix restructure pass — moved from Ep42 to Ep46 in the Dec 26, 2026 Light section split pass (+4 tail shift) — SPLIT in the Dec 26, 2026 Optics split pass: beats 1–2 stay; beats 3–4 become What is Angle of View? (Ep48) — moved from Ep47 to Ep46 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **47 · 6.6 — What is Angle of View?** (`angle-of-view`) — planned — NEW episode split off Focal Length (beats 3–4) in the Dec 26, 2026 Optics split pass (owner approved the recommended mix of doc-review/optics-trim-proposals-2026-12-26.md, Color chat, Dec 26, 2026, 14:24 EST; production commissioned and in flight — dispatched separately; stub folder created in this pass) — its beat 4 carries the Lens Aberration handoff, verified still true — moved from Ep48 to Ep47 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **48 · 6.7 — What is Lens Aberration?** (`lens-aberration`) — planned — NEW (Dec 21, 2026, new Optics and Lenses section); draft delivered Dec 21, 2026 — moved from Ep85 to Ep86 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep86 to Ep43 in the Dec 25, 2026 appendix restructure pass — moved from Ep43 to Ep47 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep47 to Ep49 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep49 to Ep48 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **49 · 6.8 — What is a Lens Coating?** (`lens-coating`) — planned — NEW (Dec 21, 2026, new Optics and Lenses section); draft delivered Dec 21, 2026 — moved from Ep86 to Ep87 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep87 to Ep44 in the Dec 25, 2026 appendix restructure pass — moved from Ep44 to Ep48 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep48 to Ep50 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep50 to Ep49 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **50 · 6.9 — What is an Aspheric Lens?** (`aspheric-lens`) — planned — NEW (Dec 21, 2026, new Optics and Lenses section); draft delivered Dec 21, 2026 — moved from Ep87 to Ep88 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep88 to Ep45 in the Dec 25, 2026 appendix restructure pass — moved from Ep45 to Ep49 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep49 to Ep51 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep51 to Ep50 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **51 · 6.10 — What is a Zoom Lens?** (`zoom-lens`) — planned — NEW (Dec 21, 2026, new Optics and Lenses section); draft delivered Dec 21, 2026 — moved from Ep88 to Ep89 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep89 to Ep46 in the Dec 25, 2026 appendix restructure pass — moved from Ep46 to Ep50 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep50 to Ep52 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep52 to Ep51 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 7 · Cameras

- **52 · 7.1 — What is a Bayer Filter?** (`bayer-filter`) — atlas-pass stub — NEW (Dec 21, 2026, camera trio; setup only, no draft commissioned) — moved from Ep90 to Ep47 in the Dec 25, 2026 appendix restructure pass — moved from Ep47 to Ep51 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep51 to Ep53 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep53 to Ep52 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **53 · 7.2 — What is Demosaicing?** (`demosaicing`) — atlas-pass stub — NEW (Dec 21, 2026, camera trio; setup only, no draft commissioned) — moved from Ep91 to Ep48 in the Dec 25, 2026 appendix restructure pass — moved from Ep48 to Ep52 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep52 to Ep54 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep54 to Ep53 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **54 · 7.3 — What is Camera RAW?** (`camera-raw`) — atlas-pass stub — NEW (Dec 21, 2026, camera trio; setup only, no draft commissioned) — moved from Ep92 to Ep49 in the Dec 25, 2026 appendix restructure pass — moved from Ep49 to Ep53 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep53 to Ep55 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep55 to Ep54 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **55 · 7.4 — What is Exposure?** (`exposure`) — planned — moved from Ep92 to Ep93 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep93 to Ep50 in the Dec 25, 2026 appendix restructure pass — moved from Ep50 to Ep54 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep54 to Ep56 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep56 to Ep55 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **56 · 7.5 — What is Shutter Speed?** (`shutter-speed`) — planned — NEW (owner amendment to Decision R, Dec 20, 2026); draft delivered Dec 20, 2026 — moved from Ep93 to Ep94 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep94 to Ep51 in the Dec 25, 2026 appendix restructure pass — moved from Ep51 to Ep55 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep55 to Ep57 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep57 to Ep56 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **57 · 7.6 — What is F-Number?** (`f-number`) — planned — moved from Ep94 to Ep95 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep95 to Ep52 in the Dec 25, 2026 appendix restructure pass — moved from Ep52 to Ep56 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep56 to Ep58 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep58 to Ep57 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **58 · 7.7 — What is ISO?** (`iso`) — planned — NEW (owner amendment to Decision R, Dec 20, 2026); draft delivered Dec 20, 2026 — moved from Ep95 to Ep96 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep96 to Ep53 in the Dec 25, 2026 appendix restructure pass — moved from Ep53 to Ep57 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep57 to Ep59 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep59 to Ep58 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **59 · 7.8 — What is Contrast?** (`contrast`) — planned — NEW (owner amendment to Decision R, Dec 20, 2026); draft delivered Dec 20, 2026 — moved from Ep96 to Ep97 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep97 to Ep54 in the Dec 25, 2026 appendix restructure pass — moved from Ep54 to Ep58 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep58 to Ep60 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep60 to Ep59 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **60 · 7.9 — What is White Balance?** (`white-balance`) — planned — moved from Ep97 to Ep98 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep98 to Ep55 in the Dec 25, 2026 appendix restructure pass — moved from Ep55 to Ep59 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep59 to Ep61 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep61 to Ep60 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 8 · Screens

- **61 · 8.1 — Display Fundamentals** (`display-fundamentals`) — produced — moved from Ep59 to Ep60 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep60 to Ep56 in the Dec 25, 2026 appendix restructure pass — moved from Ep56 to Ep60 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep60 to Ep62 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep62 to Ep61 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **62 · 8.2 — Screens Technology** (`screens`) — produced — survey episode — STAYS as the screen survey (Decision R, Dec 20, 2026); moved to Ep23 in the Dec 21, 2026 (04:46 EST) reorder; heads the Screens section's technology episodes after the Dec 21, 2026 (04:56 EST) split; the flat-panel deep-dives follow at Ep62–66 — moved from Ep60 to Ep61 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep61 to Ep57 in the Dec 25, 2026 appendix restructure pass — moved from Ep57 to Ep61 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep61 to Ep63 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep63 to Ep62 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **63 · 8.3 — What is CRT?** (`crt`) — planned — NEW standalone (Decision R amendment 3, Dec 20, 2026) — moved within the display block Dec 21, 2026: to Ep27 in the four-rulings pass, to Ep24 in the 04:46 EST reorder, and confirmed at Ep24 in the 04:56 EST split, immediately after Screens; draft: doc-review/ep60-crt-script-draft-2026-12-20.md — moved from Ep61 to Ep62 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep62 to Ep58 in the Dec 25, 2026 appendix restructure pass — moved from Ep58 to Ep62 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep62 to Ep64 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep64 to Ep63 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **64 · 8.4 — What is LCD and Mini LED?** (`lcd-mini-led`) — planned — NEW deep-dive (Decision R, Dec 20, 2026) — expands the Screens survey's LCD and Mini LED beats; moved from Ep29 to Ep25 in the Dec 21, 2026 (04:56 EST) split; scoping plan doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep61-lcd-mini-led-script-draft-2026-12-20.md — moved from Ep62 to Ep63 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep63 to Ep59 in the Dec 25, 2026 appendix restructure pass — moved from Ep59 to Ep63 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep63 to Ep65 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep65 to Ep64 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **65 · 8.5 — What is QLED?** (`qled`) — planned — NEW deep-dive (Decision R, Dec 20, 2026) — expands the Screens survey's QLED beat; moved from Ep30 to Ep26 in the Dec 21, 2026 (04:56 EST) split; scoping plan doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep62-qled-script-draft-2026-12-20.md — moved from Ep63 to Ep64 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep64 to Ep60 in the Dec 25, 2026 appendix restructure pass — moved from Ep60 to Ep64 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep64 to Ep66 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep66 to Ep65 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **66 · 8.6 — What is OLED?** (`oled`) — planned — NEW deep-dive (Decision R, Dec 20, 2026) — expands the Screens survey's OLED beat; moved from Ep31 to Ep27 in the Dec 21, 2026 (04:56 EST) split; scoping plan doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep63-oled-script-draft-2026-12-20.md — moved from Ep64 to Ep65 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep65 to Ep61 in the Dec 25, 2026 appendix restructure pass — moved from Ep61 to Ep65 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep65 to Ep67 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep67 to Ep66 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **67 · 8.7 — What is Plasma?** (`plasma`) — planned — NEW standalone (Decision R amendment 3, Dec 20, 2026) — split out of the combined MicroLED and Plasma draft (doc-review/ep31-microled-plasma-script-draft-2026-12-20.md, superseded); renumbered draft: doc-review/ep64-plasma-script-draft-2026-12-20.md — moved from Ep65 to Ep66 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep66 to Ep62 in the Dec 25, 2026 appendix restructure pass — moved from Ep62 to Ep66 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep66 to Ep68 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep68 to Ep67 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **68 · 8.8 — What is MicroLED?** (`microled`) — planned — NEW standalone (Decision R amendment 3, Dec 20, 2026) — split out of the combined MicroLED and Plasma draft (doc-review/ep31-microled-plasma-script-draft-2026-12-20.md, superseded); renumbered draft: doc-review/ep65-microled-script-draft-2026-12-20.md — moved from Ep66 to Ep67 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep67 to Ep63 in the Dec 25, 2026 appendix restructure pass — moved from Ep63 to Ep67 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep67 to Ep69 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep69 to Ep68 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **69 · 8.9 — What is Display Calibration?** (`display-calibration`) — planned — NEW (Decision R amendment 2, Dec 20, 2026) — closes the Screens section (moved from Ep34 to Ep30 in the Dec 21, 2026 (04:56 EST) split); draft: doc-review/ep66-display-calibration-script-draft-2026-12-20.md — moved from Ep67 to Ep68 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep68 to Ep64 in the Dec 25, 2026 appendix restructure pass — moved from Ep64 to Ep68 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep68 to Ep70 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep70 to Ep69 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 9 · Projectors

- **70 · 9.1 — Projectors Technology** (`projectors`) — produced — survey episode — STAYS as the projector survey (Decision R, Dec 20, 2026); moved to Ep25 in the Dec 21, 2026 (04:46 EST) reorder, then to Ep31 in the 04:56 EST split, where it OPENS the new Projectors section; the deep-dives follow at Ep69–71 — moved from Ep68 to Ep69 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep69 to Ep65 in the Dec 25, 2026 appendix restructure pass — moved from Ep65 to Ep69 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep69 to Ep71 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep71 to Ep70 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **71 · 9.2 — What is DLP?** (`dlp`) — planned — NEW deep-dive (Decision R, Dec 20, 2026) — expands the Projectors survey's DLP beat; scoping plan doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep68-dlp-script-draft-2026-12-20.md — moved from Ep69 to Ep70 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep70 to Ep66 in the Dec 25, 2026 appendix restructure pass — moved from Ep66 to Ep70 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep70 to Ep72 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep72 to Ep71 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **72 · 9.3 — What is 3LCD?** (`3lcd`) — planned — NEW deep-dive (Decision R, Dec 20, 2026) — expands the Projectors survey's 3LCD beat; carries the color-brightness payoff (white vs color brightness, scoped here per the plan); scoping plan doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep69-3lcd-script-draft-2026-12-20.md — moved from Ep70 to Ep71 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep71 to Ep67 in the Dec 25, 2026 appendix restructure pass — moved from Ep67 to Ep71 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep71 to Ep73 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep73 to Ep72 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **73 · 9.4 — What is LCoS?** (`lcos`) — planned — NEW deep-dive (Decision R, Dec 20, 2026) — expands the Projectors survey's LCoS beat and closes the Projectors section; scoping plan doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep70-lcos-script-draft-2026-12-20.md — moved from Ep71 to Ep72 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep72 to Ep68 in the Dec 25, 2026 appendix restructure pass — moved from Ep68 to Ep72 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep72 to Ep74 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep74 to Ep73 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 10 · Paint

- **74 · 10.1 — How does paint work?** (`paint`) — produced — moved from Ep35 to Ep36 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep36 to Ep69 in the Dec 25, 2026 appendix restructure pass — moved from Ep69 to Ep73 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep73 to Ep75 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep75 to Ep74 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **75 · 10.2 — What is CMYK?** (`cmyk`) — planned — moved from Ep36 to Ep37 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep37 to Ep70 in the Dec 25, 2026 appendix restructure pass — moved from Ep70 to Ep74 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep74 to Ep76 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep76 to Ep75 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **76 · 10.3 — What is the Difference Between Ink and Paint?** (`ink-vs-paint`) — planned — moved from Ep37 to Ep38 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep38 to Ep71 in the Dec 25, 2026 appendix restructure pass — moved from Ep71 to Ep75 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep75 to Ep77 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep77 to Ep76 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **77 · 10.4 — Why Does Paint Use Yellow Instead of Green?** (`yellow-vs-green`) — planned — moved from Ep38 to Ep39 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep39 to Ep72 in the Dec 25, 2026 appendix restructure pass — moved from Ep72 to Ep76 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep76 to Ep78 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep78 to Ep77 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **78 · 10.5 — What is RYB?** (`ryb`) — planned — moved from Ep39 to Ep40 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep40 to Ep73 in the Dec 25, 2026 appendix restructure pass — moved from Ep73 to Ep77 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep77 to Ep79 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep79 to Ep78 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **79 · 10.6 — What is Kubelka-Munk?** (`kubelka-munk`) — planned — moved from Ep40 to Ep41 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep41 to Ep74 in the Dec 25, 2026 appendix restructure pass — moved from Ep74 to Ep78 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep78 to Ep80 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep80 to Ep79 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 11 · Measurement

- **80 · 11.1 — What is Measurement?** (`measurement`) — planned — moved from Ep41 to Ep42 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep42 to Ep75 in the Dec 25, 2026 appendix restructure pass — moved from Ep75 to Ep79 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep79 to Ep81 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep81 to Ep80 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **81 · 11.2 — What is PSNR?** (`psnr`) — planned — moved from Ep42 to Ep43 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep43 to Ep76 in the Dec 25, 2026 appendix restructure pass — moved from Ep76 to Ep80 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep80 to Ep82 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep82 to Ep81 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **82 · 11.3 — What is Delta E?** (`delta-e`) — planned — moved from Ep43 to Ep44 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep44 to Ep77 in the Dec 25, 2026 appendix restructure pass — moved from Ep77 to Ep81 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep81 to Ep83 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep83 to Ep82 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **83 · 11.4 — What is Metamerism?** (`metamerism`) — planned — moved from Ep44 to Ep45 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep45 to Ep78 in the Dec 25, 2026 appendix restructure pass — moved from Ep78 to Ep82 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep82 to Ep84 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep84 to Ep83 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **84 · 11.5 — What is Gamut Coverage?** (`gamut-coverage`) — planned — moved from Ep45 to Ep46 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep46 to Ep79 in the Dec 25, 2026 appendix restructure pass — moved from Ep79 to Ep83 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep83 to Ep85 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep85 to Ep84 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 12 · Image Codecs

- **85 · 12.1 — Image Codec Fundamentals** (`image-codec-fundamentals`) — planned — moved from Ep46 to Ep47 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep47 to Ep80 in the Dec 25, 2026 appendix restructure pass — moved from Ep80 to Ep84 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep84 to Ep86 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep86 to Ep85 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **86 · 12.2 — TGA/JPEG/PNG** (`tga-jpeg-png`) — planned — moved from Ep47 to Ep48 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep48 to Ep81 in the Dec 25, 2026 appendix restructure pass — moved from Ep81 to Ep85 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep85 to Ep87 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep87 to Ep86 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **87 · 12.3 — Hardware Image Codecs (DXT/ASTC)** (`hardware-image-codecs`) — planned — moved from Ep48 to Ep49 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep49 to Ep82 in the Dec 25, 2026 appendix restructure pass — moved from Ep82 to Ep86 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep86 to Ep88 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep88 to Ep87 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **88 · 12.4 — BC7** (`bc7`) — planned — moved from Ep49 to Ep50 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep50 to Ep83 in the Dec 25, 2026 appendix restructure pass — moved from Ep83 to Ep87 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep87 to Ep89 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep89 to Ep88 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **89 · 12.5 — What is RGBM?** (`rgbm`) — produced — moved from Ep50 to Ep51 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep51 to Ep84 in the Dec 25, 2026 appendix restructure pass — moved from Ep84 to Ep88 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep88 to Ep90 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep90 to Ep89 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **90 · 12.6 — What is OpenEXR?** (`openexr`) — produced — Episode B of the Ep21 split (Dec 20, 2026); immediately before BC6H per Decision H — moved from Ep51 to Ep52 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep52 to Ep85 in the Dec 25, 2026 appendix restructure pass — moved from Ep85 to Ep89 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep89 to Ep91 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep91 to Ep90 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **91 · 12.7 — What is BC6H?** (`bc6h`) — produced — cross-listed in the HDR playlist — moved from Ep52 to Ep53 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep53 to Ep86 in the Dec 25, 2026 appendix restructure pass — moved from Ep86 to Ep90 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep90 to Ep92 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep92 to Ep91 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 13 · Video Codecs

- **92 · 13.1 — Video Codec Fundamentals** (`video-codec-fundamentals`) — planned — moved from Ep53 to Ep54 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep54 to Ep87 in the Dec 25, 2026 appendix restructure pass — moved from Ep87 to Ep91 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep91 to Ep93 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep93 to Ep92 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **93 · 13.2 — H.264** (`h264`) — planned — moved from Ep54 to Ep55 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep55 to Ep88 in the Dec 25, 2026 appendix restructure pass — moved from Ep88 to Ep92 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep92 to Ep94 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep94 to Ep93 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **94 · 13.3 — H.265** (`h265`) — planned — moved from Ep55 to Ep56 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep56 to Ep89 in the Dec 25, 2026 appendix restructure pass — moved from Ep89 to Ep93 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep93 to Ep95 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep95 to Ep94 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **95 · 13.4 — VP9 and Family** (`vp9-and-family`) — planned — moved from Ep56 to Ep57 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep57 to Ep90 in the Dec 25, 2026 appendix restructure pass — moved from Ep90 to Ep94 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep94 to Ep96 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep96 to Ep95 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **96 · 13.5 — AV1** (`av1`) — planned — moved from Ep57 to Ep58 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep58 to Ep91 in the Dec 25, 2026 appendix restructure pass — moved from Ep91 to Ep95 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep95 to Ep97 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep97 to Ep96 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **97 · 13.6 — What is H.273 / CICP?** (`h273-cicp`) — produced — moved from Ep58 to Ep59 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep59 to Ep92 in the Dec 25, 2026 appendix restructure pass — moved from Ep92 to Ep96 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep96 to Ep98 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep98 to Ep97 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 14 · Filtering

- **98 · 14.1 — What is Point Sampling?** (`point-sampling`) — planned — moved from Ep98 to Ep99 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep99 to Ep93 in the Dec 25, 2026 appendix restructure pass — moved from Ep93 to Ep97 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep97 to Ep99 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep99 to Ep98 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **99 · 14.2 — What is Bilinear Filtering?** (`bilinear-filtering`) — planned — moved from Ep99 to Ep100 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep100 to Ep94 in the Dec 25, 2026 appendix restructure pass — moved from Ep94 to Ep98 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep98 to Ep100 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep100 to Ep99 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **100 · 14.3 — What is Mipmapping?** (`mipmapping`) — planned — moved from Ep100 to Ep101 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep101 to Ep95 in the Dec 25, 2026 appendix restructure pass — moved from Ep95 to Ep99 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep99 to Ep101 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep101 to Ep100 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **101 · 14.4 — What is Trilinear Filtering?** (`trilinear-filtering`) — planned — moved from Ep101 to Ep102 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep102 to Ep96 in the Dec 25, 2026 appendix restructure pass — moved from Ep96 to Ep100 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep100 to Ep102 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep102 to Ep101 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **102 · 14.5 — What is Anisotropic Filtering?** (`anisotropic-filtering`) — planned — moved from Ep102 to Ep103 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep103 to Ep97 in the Dec 25, 2026 appendix restructure pass — moved from Ep97 to Ep101 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep101 to Ep103 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep103 to Ep102 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **103 · 14.6 — What is Mitchell Filtering?** (`mitchell-filtering`) — planned — NEW episode inserted at the end of Filtering in the Dec 26, 2026 Mitchell-Lanczos insert pass (owner ruling, Color chat, Dec 26, 2026, 11:12 EST: "Add both after Anisotropic and produce them in full"; full production commissioned and in flight — dispatched separately; stub folder created in this pass) — moved from Ep102 to Ep104 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep104 to Ep103 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **104 · 14.7 — What is Lanczos Resampling?** (`lanczos-resampling`) — planned — NEW episode inserted at the end of Filtering, after Mitchell Filtering, in the Dec 26, 2026 Mitchell-Lanczos insert pass (owner ruling, Color chat, Dec 26, 2026, 11:12 EST; full production commissioned and in flight — dispatched separately; stub folder created in this pass) — closes the Filtering section — moved from Ep103 to Ep105 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep105 to Ep104 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 15 · Anti-Aliasing

- **105 · 15.1 — What is Aliasing?** (`aliasing`) — planned — moved from Ep103 to Ep104 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep104 to Ep98 in the Dec 25, 2026 appendix restructure pass — moved from Ep98 to Ep102 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep102 to Ep104 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep104 to Ep106 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep106 to Ep105 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **106 · 15.2 — What is Supersampling?** (`supersampling`) — planned — moved from Ep104 to Ep105 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep105 to Ep99 in the Dec 25, 2026 appendix restructure pass — moved from Ep99 to Ep103 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep103 to Ep105 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep105 to Ep107 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep107 to Ep106 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **107 · 15.3 — What is MSAA?** (`msaa`) — planned — moved from Ep105 to Ep106 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep106 to Ep100 in the Dec 25, 2026 appendix restructure pass — moved from Ep100 to Ep104 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep104 to Ep106 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep106 to Ep108 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep108 to Ep107 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **108 · 15.4 — What is Alpha-to-Coverage?** (`alpha-to-coverage`) — planned — NEW episode inserted after MSAA in the Dec 23, 2026 Alpha-to-Coverage pass (owner ruling, Color chat, Dec 23, 2026, 17:07 EST; SETUP ONLY — no draft, narration or production commissioned) — moved from Ep107 to Ep101 in the Dec 25, 2026 appendix restructure pass — moved from Ep101 to Ep105 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep105 to Ep107 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep107 to Ep109 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep109 to Ep108 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **109 · 15.5 — What is FXAA?** (`fxaa`) — planned — moved from Ep107 to Ep108 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep108 to Ep102 in the Dec 25, 2026 appendix restructure pass — moved from Ep102 to Ep106 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep106 to Ep108 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep108 to Ep110 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep110 to Ep109 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **110 · 15.6 — What is TAA?** (`taa`) — planned — moved from Ep108 to Ep109 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep109 to Ep103 in the Dec 25, 2026 appendix restructure pass — moved from Ep103 to Ep107 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep107 to Ep109 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep109 to Ep111 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep111 to Ep110 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 16 · Convolution

- **111 · 16.1 — What is a Convolution Kernel?** (`convolution-kernel`) — planned — moved from Ep109 to Ep110 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep110 to Ep104 in the Dec 25, 2026 appendix restructure pass — moved from Ep104 to Ep108 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep108 to Ep110 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep110 to Ep112 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep112 to Ep111 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **112 · 16.2 — What is Gaussian Blur?** (`gaussian-blur`) — planned — moved from Ep110 to Ep111 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep111 to Ep105 in the Dec 25, 2026 appendix restructure pass — moved from Ep105 to Ep109 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep109 to Ep111 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep111 to Ep113 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep113 to Ep112 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **113 · 16.3 — What is Sharpening?** (`sharpening`) — planned — moved from Ep111 to Ep112 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep112 to Ep106 in the Dec 25, 2026 appendix restructure pass — moved from Ep106 to Ep110 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep110 to Ep112 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep112 to Ep114 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep114 to Ep113 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **114 · 16.4 — What is Edge Detection?** (`edge-detection`) — planned — moved from Ep112 to Ep113 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep113 to Ep107 in the Dec 25, 2026 appendix restructure pass — moved from Ep107 to Ep111 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep111 to Ep113 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep113 to Ep115 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep115 to Ep114 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **115 · 16.5 — What is a Bilateral Filter?** (`bilateral-filter`) — planned — moved from Ep113 to Ep114 in the Dec 24, 2026 Screen-Door Transparency insert pass — closes the CORE series at Ep108 (core finale; the open-ended Color Spaces and Models atlas follows) — moved from Ep114 to Ep108 in the Dec 25, 2026 appendix restructure pass — moved from Ep108 to Ep112 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep112 to Ep114 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep114 to Ep116 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep116 to Ep115 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 17 · Color Spaces and Models

**OPEN-ENDED ATLAS / LIVING REFERENCE — not part of the closed core curriculum (core = Ep1–108).** One episode per color space or model, under a fixed entry template: problem it solves; coordinates; primaries / white point / transfer function where relevant; linear vs encoded; where used; conversion pitfalls. Starter entries are stubs only (Dec 21, 2026) — no folders, drafts or production commissioned; new entries append at the end without renumbering the core.

- **116 · 17.1 — What is CIELAB?** (`cielab`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep115 to Ep109 in the Dec 25, 2026 appendix restructure pass — moved from Ep109 to Ep113 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep113 to Ep115 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep115 to Ep117 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep117 to Ep116 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **117 · 17.2 — What is CIELUV?** (`cieluv`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep116 to Ep110 in the Dec 25, 2026 appendix restructure pass — moved from Ep110 to Ep114 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep114 to Ep116 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep116 to Ep118 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep118 to Ep117 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **118 · 17.3 — What is OKLab?** (`oklab`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep117 to Ep111 in the Dec 25, 2026 appendix restructure pass — moved from Ep111 to Ep115 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep115 to Ep117 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep117 to Ep119 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep119 to Ep118 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **119 · 17.4 — What is OKLCH?** (`oklch`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep118 to Ep112 in the Dec 25, 2026 appendix restructure pass — moved from Ep112 to Ep116 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep116 to Ep118 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep118 to Ep120 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep120 to Ep119 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **120 · 17.5 — What is the Munsell Color System?** (`munsell-color-system`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep119 to Ep113 in the Dec 25, 2026 appendix restructure pass — moved from Ep113 to Ep117 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep117 to Ep119 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep119 to Ep121 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep121 to Ep120 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **121 · 17.6 — What is the Natural Color System?** (`natural-color-system`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep120 to Ep114 in the Dec 25, 2026 appendix restructure pass — moved from Ep114 to Ep118 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep118 to Ep120 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep120 to Ep122 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep122 to Ep121 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **122 · 17.7 — What is ICtCp?** (`ictcp`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep121 to Ep115 in the Dec 25, 2026 appendix restructure pass — moved from Ep115 to Ep119 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep119 to Ep121 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep121 to Ep123 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep123 to Ep122 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **123 · 17.8 — What is IPT?** (`ipt`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep122 to Ep116 in the Dec 25, 2026 appendix restructure pass — moved from Ep116 to Ep120 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep120 to Ep122 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep122 to Ep124 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep124 to Ep123 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **124 · 17.9 — What is CAM16?** (`cam16`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep123 to Ep117 in the Dec 25, 2026 appendix restructure pass — moved from Ep117 to Ep121 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep121 to Ep123 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep123 to Ep125 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep125 to Ep124 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **125 · 17.10 — What is Adobe RGB?** (`adobe-rgb`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep124 to Ep118 in the Dec 25, 2026 appendix restructure pass — moved from Ep118 to Ep122 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep122 to Ep124 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep124 to Ep126 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep126 to Ep125 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **126 · 17.11 — What is ProPhoto RGB?** (`prophoto-rgb`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep125 to Ep119 in the Dec 25, 2026 appendix restructure pass — moved from Ep119 to Ep123 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep123 to Ep125 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep125 to Ep127 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep127 to Ep126 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **127 · 17.12 — What is ACEScg?** (`acescg`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep126 to Ep120 in the Dec 25, 2026 appendix restructure pass — moved from Ep120 to Ep124 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep124 to Ep126 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep126 to Ep128 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep128 to Ep127 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **128 · 17.13 — What is scRGB?** (`scrgb`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep127 to Ep121 in the Dec 25, 2026 appendix restructure pass — moved from Ep121 to Ep125 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep125 to Ep127 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep127 to Ep129 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep129 to Ep128 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **129 · 17.14 — What is YCoCg?** (`ycocg`) — atlas stub (open-ended reference section; added Dec 21, 2026) — moved from Ep128 to Ep122 in the Dec 25, 2026 appendix restructure pass — moved from Ep122 to Ep126 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep126 to Ep128 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep128 to Ep130 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep130 to Ep129 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 18 · Blend Modes

**OPEN-ENDED ATLAS / LIVING REFERENCE — not part of the closed core curriculum (core = Ep1–108).** One episode per standard editor blend mode not already treated elsewhere in the series: Ep29 (What is Additive Blending?) treats Plus / Linear Dodge in depth, and Normal is the over operator itself (Ep24, What is Porter-Duff?) and gets no atlas entry. Multiply, Screen, Overlay, Soft Light and Hard Light — formerly surveyed in Ep29 — are treated in this atlas (entries 143–147), after Ep29's Dec 2026 refocus made it a purely additive episode, under a fixed entry template: the formula; its neutral element (the top-layer value that leaves the base unchanged); darkens, lightens, or both; separable (per-channel) or non-separable (component); where editors expose it; behaviour in linear and HDR data. Starter entries are stubs only (Dec 23, 2026) — no folders, drafts or production commissioned; new entries append at the end without renumbering the core. The first 20 entries (Ep123–142) are the starter entries of Dec 23, 2026; Ep143–147 were appended the same day (BLEND MODES ATLAS APPEND PASS), each holding a stub folder with the entry template.

- **130 · 18.1 — What is Dissolve?** (`dissolve`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep129 to Ep123 in the Dec 25, 2026 appendix restructure pass — moved from Ep123 to Ep127 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep127 to Ep129 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep129 to Ep131 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep131 to Ep130 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **131 · 18.2 — What is Darken?** (`darken`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep130 to Ep124 in the Dec 25, 2026 appendix restructure pass — moved from Ep124 to Ep128 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep128 to Ep130 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep130 to Ep132 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep132 to Ep131 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **132 · 18.3 — What is Color Burn?** (`color-burn`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep131 to Ep125 in the Dec 25, 2026 appendix restructure pass — moved from Ep125 to Ep129 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep129 to Ep131 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep131 to Ep133 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep133 to Ep132 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **133 · 18.4 — What is Linear Burn?** (`linear-burn`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep132 to Ep126 in the Dec 25, 2026 appendix restructure pass — moved from Ep126 to Ep130 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep130 to Ep132 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep132 to Ep134 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep134 to Ep133 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **134 · 18.5 — What is Darker Color?** (`darker-color`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep133 to Ep127 in the Dec 25, 2026 appendix restructure pass — moved from Ep127 to Ep131 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep131 to Ep133 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep133 to Ep135 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep135 to Ep134 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **135 · 18.6 — What is Lighten?** (`lighten`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep134 to Ep128 in the Dec 25, 2026 appendix restructure pass — moved from Ep128 to Ep132 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep132 to Ep134 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep134 to Ep136 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep136 to Ep135 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **136 · 18.7 — What is Color Dodge?** (`color-dodge`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep135 to Ep129 in the Dec 25, 2026 appendix restructure pass — moved from Ep129 to Ep133 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep133 to Ep135 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep135 to Ep137 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep137 to Ep136 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **137 · 18.8 — What is Lighter Color?** (`lighter-color`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep136 to Ep130 in the Dec 25, 2026 appendix restructure pass — moved from Ep130 to Ep134 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep134 to Ep136 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep136 to Ep138 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep138 to Ep137 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **138 · 18.9 — What is Vivid Light?** (`vivid-light`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep137 to Ep131 in the Dec 25, 2026 appendix restructure pass — moved from Ep131 to Ep135 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep135 to Ep137 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep137 to Ep139 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep139 to Ep138 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **139 · 18.10 — What is Linear Light?** (`linear-light`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep138 to Ep132 in the Dec 25, 2026 appendix restructure pass — moved from Ep132 to Ep136 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep136 to Ep138 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep138 to Ep140 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep140 to Ep139 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **140 · 18.11 — What is Pin Light?** (`pin-light`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep139 to Ep133 in the Dec 25, 2026 appendix restructure pass — moved from Ep133 to Ep137 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep137 to Ep139 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep139 to Ep141 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep141 to Ep140 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **141 · 18.12 — What is Hard Mix?** (`hard-mix`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep140 to Ep134 in the Dec 25, 2026 appendix restructure pass — moved from Ep134 to Ep138 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep138 to Ep140 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep140 to Ep142 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep142 to Ep141 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **142 · 18.13 — What is Difference?** (`difference`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep141 to Ep135 in the Dec 25, 2026 appendix restructure pass — moved from Ep135 to Ep139 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep139 to Ep141 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep141 to Ep143 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep143 to Ep142 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **143 · 18.14 — What is Exclusion?** (`exclusion`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep142 to Ep136 in the Dec 25, 2026 appendix restructure pass — moved from Ep136 to Ep140 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep140 to Ep142 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep142 to Ep144 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep144 to Ep143 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **144 · 18.15 — What is Subtract?** (`subtract`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep143 to Ep137 in the Dec 25, 2026 appendix restructure pass — moved from Ep137 to Ep141 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep141 to Ep143 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep143 to Ep145 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep145 to Ep144 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **145 · 18.16 — What is Divide?** (`divide`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep144 to Ep138 in the Dec 25, 2026 appendix restructure pass — moved from Ep138 to Ep142 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep142 to Ep144 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep144 to Ep146 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep146 to Ep145 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **146 · 18.17 — What is Hue?** (`hue`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep145 to Ep139 in the Dec 25, 2026 appendix restructure pass — moved from Ep139 to Ep143 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep143 to Ep145 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep145 to Ep147 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep147 to Ep146 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **147 · 18.18 — What is Saturation?** (`saturation`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep146 to Ep140 in the Dec 25, 2026 appendix restructure pass — moved from Ep140 to Ep144 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep144 to Ep146 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep146 to Ep148 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep148 to Ep147 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **148 · 18.19 — What is Color?** (`color`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep147 to Ep141 in the Dec 25, 2026 appendix restructure pass — moved from Ep141 to Ep145 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep145 to Ep147 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep147 to Ep149 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep149 to Ep148 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **149 · 18.20 — What is Luminosity?** (`luminosity`) — atlas stub (open-ended reference section; added Dec 23, 2026) — moved from Ep148 to Ep142 in the Dec 25, 2026 appendix restructure pass — moved from Ep142 to Ep146 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep146 to Ep148 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep148 to Ep150 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep150 to Ep149 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **150 · 18.21 — What is Multiply?** (`multiply`) — atlas stub (open-ended reference section; appended Dec 23, 2026, BLEND MODES ATLAS APPEND PASS — formerly surveyed in Ep27) — moved from Ep149 to Ep143 in the Dec 25, 2026 appendix restructure pass — moved from Ep143 to Ep147 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep147 to Ep149 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep149 to Ep151 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep151 to Ep150 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **151 · 18.22 — What is Screen?** (`screen`) — atlas stub (open-ended reference section; appended Dec 23, 2026, BLEND MODES ATLAS APPEND PASS — formerly surveyed in Ep27) — moved from Ep150 to Ep144 in the Dec 25, 2026 appendix restructure pass — moved from Ep144 to Ep148 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep148 to Ep150 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep150 to Ep152 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep152 to Ep151 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **152 · 18.23 — What is Overlay?** (`overlay`) — atlas stub (open-ended reference section; appended Dec 23, 2026, BLEND MODES ATLAS APPEND PASS — formerly surveyed in Ep27) — moved from Ep151 to Ep145 in the Dec 25, 2026 appendix restructure pass — moved from Ep145 to Ep149 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep149 to Ep151 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep151 to Ep153 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep153 to Ep152 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **153 · 18.24 — What is Soft Light?** (`soft-light`) — atlas stub (open-ended reference section; appended Dec 23, 2026, BLEND MODES ATLAS APPEND PASS — formerly surveyed in Ep27) — moved from Ep152 to Ep146 in the Dec 25, 2026 appendix restructure pass — moved from Ep146 to Ep150 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep150 to Ep152 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep152 to Ep154 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep154 to Ep153 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **154 · 18.25 — What is Hard Light?** (`hard-light`) — atlas stub (open-ended reference section; appended Dec 23, 2026, BLEND MODES ATLAS APPEND PASS — formerly surveyed in Ep27) — moved from Ep153 to Ep147 in the Dec 25, 2026 appendix restructure pass — moved from Ep147 to Ep151 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep151 to Ep153 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep153 to Ep155 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep155 to Ep154 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

## Section 19 · Color in Software

**APPENDIX — not part of the closed core curriculum (core = Ep1–108).** Color in Software closes the series as an appendix (Dec 25, 2026, appendix restructure pass): three concept episodes (Working Color Space, Scene-Referred Color Space, Color Pipeline), SDR/HDR episode pairs for DaVinci Resolve, Blender, Unreal Engine, Unity and Substance Painter, and OpenColorIO — the existing produced episode — as the finale. The produced tool episodes (Color in DaVinci Resolve, Color in Blender, Color in Unreal Engine) are the source material for their SDR/HDR split pairs; their folders stay untouched on disk. Entries are stubs only (Dec 25, 2026) — no drafts or production commissioned; the appendix is open-ended and grows by appending at the end, like the atlases. **ACES and ICC Profiles are DISPLACED — AWAITING OWNER RULING:** neither is in the new structure; their folders and production stay untouched on disk, and nothing is deleted.

- **155 · 19.1 — What is a Working Color Space?** (`working-color-space`) — appendix stub — NEW (Dec 25, 2026, Color in Software appendix; setup only, no draft commissioned) — moved from Ep148 to Ep152 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep152 to Ep154 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep154 to Ep156 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep156 to Ep155 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **156 · 19.2 — What is a Scene-Referred Color Space?** (`scene-referred-color-space`) — appendix stub — NEW (Dec 25, 2026, Color in Software appendix; setup only, no draft commissioned) — moved from Ep149 to Ep153 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep153 to Ep155 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep155 to Ep157 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep157 to Ep156 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **157 · 19.3 — What is a Color Pipeline?** (`color-pipeline`) — appendix stub — NEW (Dec 25, 2026, Color in Software appendix; setup only, no draft commissioned) — moved from Ep150 to Ep154 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep154 to Ep156 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep156 to Ep158 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep158 to Ep157 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **158 · 19.4 — What is SDR in DaVinci Resolve?** (`davinci-resolve-sdr`) — appendix stub — NEW (Dec 25, 2026, Color in Software appendix; setup only, no draft commissioned) — moved from Ep151 to Ep155 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep155 to Ep157 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep157 to Ep159 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep159 to Ep158 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **159 · 19.5 — What is HDR in DaVinci Resolve?** (`davinci-resolve-hdr`) — appendix stub — NEW (Dec 25, 2026, Color in Software appendix; setup only, no draft commissioned) — moved from Ep152 to Ep156 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep156 to Ep158 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep158 to Ep160 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep160 to Ep159 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **160 · 19.6 — What is SDR in Blender?** (`blender-sdr`) — appendix stub — NEW (Dec 25, 2026, Color in Software appendix; setup only, no draft commissioned) — moved from Ep153 to Ep157 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep157 to Ep159 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep159 to Ep161 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep161 to Ep160 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **161 · 19.7 — What is HDR in Blender?** (`blender-hdr`) — appendix stub — NEW (Dec 25, 2026, Color in Software appendix; setup only, no draft commissioned) — moved from Ep154 to Ep158 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep158 to Ep160 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep160 to Ep162 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep162 to Ep161 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **162 · 19.8 — What is SDR in Unreal Engine?** (`unreal-engine-sdr`) — appendix stub — NEW (Dec 25, 2026, Color in Software appendix; setup only, no draft commissioned) — moved from Ep155 to Ep159 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep159 to Ep161 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep161 to Ep163 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep163 to Ep162 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **163 · 19.9 — What is HDR in Unreal Engine?** (`unreal-engine-hdr`) — appendix stub — NEW (Dec 25, 2026, Color in Software appendix; setup only, no draft commissioned) — moved from Ep156 to Ep160 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep160 to Ep162 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep162 to Ep164 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep164 to Ep163 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **164 · 19.10 — What is SDR in Unity?** (`unity-sdr`) — appendix stub — NEW (Dec 25, 2026, Color in Software appendix; setup only, no draft commissioned) — moved from Ep157 to Ep161 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep161 to Ep163 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep163 to Ep165 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep165 to Ep164 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **165 · 19.11 — What is HDR in Unity?** (`unity-hdr`) — appendix stub — NEW (Dec 25, 2026, Color in Software appendix; setup only, no draft commissioned) — moved from Ep158 to Ep162 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep162 to Ep164 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep164 to Ep166 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep166 to Ep165 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **166 · 19.12 — What is SDR in Substance Painter?** (`substance-painter-sdr`) — appendix stub — NEW (Dec 25, 2026, Color in Software appendix; setup only, no draft commissioned) — moved from Ep159 to Ep163 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep163 to Ep165 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep165 to Ep167 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep167 to Ep166 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **167 · 19.13 — What is HDR in Substance Painter?** (`substance-painter-hdr`) — appendix stub — NEW (Dec 25, 2026, Color in Software appendix; setup only, no draft commissioned) — moved from Ep160 to Ep164 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep164 to Ep166 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep166 to Ep168 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep168 to Ep167 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)
- **168 · 19.14 — What is OpenColorIO?** (`opencolorio`) — planned — moved from Ep29 to Ep30 in the Dec 24, 2026 Screen-Door Transparency insert pass (+1 tail shift) — moved from Ep30 to Ep161 in the Dec 25, 2026 appendix restructure pass (Color in Software becomes the closing appendix; OpenColorIO is its finale) — moved from Ep161 to Ep165 in the Dec 26, 2026 Light section split pass (+4 tail shift) — moved from Ep165 to Ep167 in the Dec 26, 2026 Mitchell-Lanczos insert pass (+2 tail shift) — moved from Ep167 to Ep169 in the Dec 26, 2026 Optics split pass (+2 tail shift) — moved from Ep169 to Ep168 in the Dec 27, 2026 Refraction merge pass (−1 tail shift)

---

# Pre-refactor record (kept for provenance)

Everything below this line is the historical log as it stood before the
Dec 20, 2026 sections refactor, in the Dec 19, 2026 numbering (30 episodes,
RGBM 21 … CICP 29, Rainbow 30). The per-episode production notes remain
valid — identify episodes by TITLE, not by the numbers below. The current
index is the section-structured list above.

# Series episode map — from the Google Doc's "Episode N" tags

Snapshot read Nov 25, 2026, ~18:28 EST, while the author was still editing
(count grew during the read). Source: Doc "Color Science for Computer Graphics".
Status key: BUILT = episode produced; TEXT = manuscript text exists in the Doc.

**Reordered Nov 28, 2026 (owner decision):** the old episodes 13–16 (SDR,
Y'CbCr, DCI-P3, HDR) moved up to positions 7–10; the old 7–12 shifted to
11–16. The list below is the NEW canonical order; each moved episode notes
its old number. Folder slugs are unchanged — the number is presentation,
not identity. The Google Doc's "Episode N" tags were renumbered to match
on the same day.

**Split Dec 1, 2026 (owner decision):** Episode 7's beats 5–6 (sRGB
texture sampling + sRGB framebuffer blending — the graphics-API
material) became a NEW Episode 8, "What is sRGB Hardware
Acceleration?" (folder ep18-srgb-hardware, the 18th production
folder), and the old Episodes 8–17 shifted to 9–18. The series is
now 18 episodes. Episodes 1–6 (published) are unmoved. The Google
Doc's tags were NOT renumbered for this split (the book is parked;
the new episode's material lives in the SDR tab's API section).

**Rename + new Episode 10 (Dec 3, 2026, owner decision):** the episode
folders were renamed to match the episode numbers (full old → new
mapping in Context.md), and a NEW Episode 10, "What is a YCbCr
texture?", was added — planned, not yet produced. It covers sampler
YCbCr conversion in graphics APIs (VK_KHR_sampler_ycbcr_conversion and
the Metal/Direct3D counterparts), building on Episode 9's theory;
Ep 9 itself is unchanged. The series is now 19 episodes; the old
Episodes 10–18 shifted to 11–19 below. A matching section is planned
for the manuscript's Y'CbCr tab.

**Rename pass to 25 episodes (Dec 3, 2026, owner decisions):** BT
Standards moved to Episode 9, immediately after the sRGB texture
episode; six new HDR-arc episodes were drafted as Episodes 14–19
(VK_EXT_swapchain_colorspace, PQ, HLOG, Dolby Vision, RGBM, BC6H —
script drafts in doc-review/, not yet produced, no folders yet); and
the single rename pass renamed the folders to the final order below
(full old → new mapping in Context.md). The series is now 25
episodes. The Google Doc's tags were NOT renumbered for this (the
book is parked).

**LUT insertion + rename pass to 27 episodes (Dec 3, 2026, owner
decision, later the same day):** a NEW Episode 9, "What is a LUT?",
was inserted immediately after the sRGB texture episode, and
everything from the old Episode 9 on shifted +1; the rename pass
renamed the produced folders to the order below (full old → new
mapping in Context.md). The manuscript has NO LUT coverage at all,
so a book-section draft for the SDR tab was drafted alongside the
episode script draft (both in doc-review/, awaiting the owner's
approval; the Doc is untouched). The series is now 27 episodes.
The Google Doc's tags were NOT renumbered for this either.

**Swapchain move (Dec 6, 2026, owner decision):**
VK_EXT_swapchain_colorspace moved from Episode 16 to Episode 19,
after the PQ (16), HLOG (17) and Dolby Vision (18) episodes whose
encodings the swapchain declaration labels. P3 (14) and HDR (15)
unmoved. Folder slugs unchanged. Cards/outros regenerated at the
new numbers' golden-angle hues (PQ 262.6°, HLOG 40.1°, Dolby Vision
177.6°, swapchain 315.1°) and the four episodes re-joined. The
Google Doc carries no Episode tags for these four topics (they were
draft-only additions), so no Doc tags change. NOTE: the reference
audit for this move flagged narration cross-references that break
under the new order (swapchain's "last episode" beats, PQ's "two
episodes back" and "swapchain … from the last episode") — flagged
to the owner, NOT rewritten (the owner later approved fixes for
all five lines the same day; see Context.md).

**HDR10/HDR10+ insertion (Dec 6, 2026, owner decision):** a NEW
Episode 18, "What is HDR10 and HDR10+?" (folder
ep18-hdr10-hdr10plus), was inserted BEFORE Dolby Vision — the
series had no dedicated HDR10/HDR10+ episode (only Ep15's survey
beat and the Dolby Vision episode's rival beat). Dolby Vision →
19, swapchain → 20, and everything after shifted +1; the series
is now 30 episodes. Folder slugs unchanged. Cards generated for
the new Ep18 (hue 177.6°) and regenerated for Dolby Vision
(315.1°), swapchain (92.7°) and every produced downstream
episode; publishing assets re-mapped by episode number (ep18 =
HDR10+, ep19 = Dolby Vision, ep20 = swapchain, ep21–28 fresh).
Finals NOT rebuilt on the VM — Mac builds own the re-joins. The
Dec 6 Unlisted stagings of Dolby Vision and swapchain are
SUPERSEDED-PENDING (old episode numbers in their descriptions,
old-hue cards/thumbnails) and get re-staged after the rebuilds;
the uploads are not deleted. Reference audit: ONE spoken line
breaks — Dolby Vision beat 3's "met briefly back in the H D R
episode" for HDR10+ — flagged to the owner, NOT rewritten. The
new episode's script/production is a separate task. The Google
Doc carries no Episode tags for the inserted or shifted topics,
so no Doc tags change.

**Ep11 split + rename pass 3 to 29 episodes (Dec 4, 2026, owner
decisions):** the combined "What is Y'CbCr / YUV?" episode split in
two — Episode 11, "What is Y′CbCr?" (the model: old beats 1–2 plus a
NEW origins beat on the analog-TV roots, recorded for the split),
and Episode 12, "What is Y′CbCr matrix?" (the old beats 3–6:
conversion matrix, range, chroma subsampling, plane layout). The
YCbCr texture episode became Episode 13 and everything after it
shifted +1 (the HDR-arc drafts are now Episodes 16–21, H.273/CICP
is Episode 28). A new finale, Episode 29 "What is a Rainbow?", was
added the same day (script draft in doc-review/). The series is
now 29 episodes. The Google Doc's tags were NOT renumbered for
this either.

**CICP move reversed (Dec 19, 2026, owner decision):** Episode 21,
"What is H.273 / CICP?", moved back to Episode 29, immediately
before the rainbow finale — the episode is specific to video
codecs and formats, so it belongs towards the end of the series,
after the codecs material, rather than inside the HDR block; this
reverses the Dec 8, 2026 move up. Episodes 22–29 (RGBM, BC6H,
Light and Perception, Optics and Lenses, Display Fundamentals,
Projectors, Screens, Paint) each shifted down one number to
21–28. Folder slugs were renamed to match the same day (full
old → new mapping in Context.md), intro/outro cards regenerated
at the new numbers' golden-angle hues, and the nine episodes
rebuilt. The same pass spliced a corrected beat-4 line into the
CICP episode (unspecified defaults are resolution-based: BT.601
for SD, BT.709 for HD — H.273 itself defines no default). The
Google Doc carries no Episode tags for these episodes, so no
Doc tags change.

1. **Colors are complicated** (Intro tab) — BUILT (7-beat version Nov 25)
   Color · Real World Application · The Dress: Perception
2. **What is a Color Model? RGB and CMKY** [sic] (Color Fundamental) — BUILT as "What is a Color Model?"
   RGB Color Model · Color Depth · (Additive color, unheaded) · CMYK Color Model · Subtractive Color
3. **What is a Color Model? HSV** (Color Fundamental) — TEXT
   HSV / HSL · What is a Hue · What is Saturation? · What is Lightness?
4. **What is a Color Model? LMS, Pantones, LUV, XYZ** (Color Fundamental) — TEXT
   Pantone · CIE 1931 XYZ · LMS (LUV named in title, no subsection yet)
5. **What is a Color Space?** (Color Fundamental) — TEXT
   Color Gamut · Spectral Locus · Primary Colors · White Points · Transfer Function
6. **What is Dynamic Range?** (Color Fundamental) — TEXT
   Gamma Correction · Tone mapping (unheaded)
7. **What is SDR? (Standard Dynamic Range)** (SDR tab) — TEXT, moderately thin — **was 13**
   SDR (CRT-based, ~100 cd/m², Rec.709/sRGB, gamma EOTF) · sRGB · sRGB transfer function (gamma ~2.2 + linear toe)
8. **What is an sRGB Texture?** (split from Ep 7, Dec 1, 2026; renamed Dec 2, 2026) — BUILT as ep8-srgb-texture (folder renamed Dec 3, 2026)
   when to use sRGB textures and framebuffers (the linear-rendering rule, lit-sphere proof; beat added Dec 2, 2026) · sRGB texture sampling (views, linear filtering) · sRGB framebuffer/swapchain blending (linear blending, MSAA resolve, compute bypass)
9. **What is a LUT?** — PRODUCED Dec 3, 2026 from the approved script draft (doc-review/ep9-lut-script-draft-2026-12-03.md, used verbatim): finals 307.37 s landscape / 307.43 s portrait, 8 subtitle streams (no Hindi), −15.93/−15.95 LUFS; no manuscript coverage exists (a book-section draft for the SDR tab rides with the script draft — still unapproved, manuscript untouched)
   Lookup tables for color: precompute a transform once, then each pixel is a table read · 1D LUTs per channel (transfer functions) · 3D LUTs as a lattice over RGB, with interpolation · the math-vs-table trade-offs · LUTs as creative artifacts (grades, film emulation, show LUTs, game looks) · the limits (frozen snapshot, lattice precision)
10. **What is ITU Recommendations BT Standards?** (Color Fundamental) — TEXT — **was 8** (moved to 9 on Dec 3, 2026, right after the sRGB texture episode; shifted to 10 by the LUT insertion later the same day)
    Rec.601 · Rec.709 · Rec.2020 · Rec.2100 · BT.1886/Gamma · H.273/CICP
11. **What is Y′CbCr?** (Y'CbCr tab) — PRODUCED (split Dec 4, 2026; folder ep11-ycbcr; restructured Dec 4, 2026 — weighted-sum beat folded into Ep12's opening, new closing beat "The remap is the saving"; finals 157.63 s) — **was 14** (as the combined episode)
   Y'CbCr family · Television roots (NEW beat, written for the split: black-and-white compatibility + bandwidth forced the luminance/chrominance split; PAL's YUV, NTSC's YIQ; digital Y'CbCr is that split digitised) · Luma vs luminance
12. **What is Y′CbCr Matrix?** — PRODUCED (split Dec 4, 2026; folder ep12-ycbcr-matrix — the combined episode's beats 3–6; beat 1 extended Dec 4, 2026 with the folded weighted-sum opening, plane-layout Y′ cells flattened to one uniform grey; finals 216.23 s)
   Conversion sRGB→Y'CbCr · Range Full vs TV · Chroma subsampling (incl. chroma sample offset) · Plane layout and bit depth
13. **What is Y′CbCr Texture?** — PRODUCED Dec 3, 2026 (folder ep13-ycbcr-texture)
   Sampler YCbCr conversion in graphics APIs: VK_KHR_sampler_ycbcr_conversion (the conversion object, multi-planar formats) and the Metal/Direct3D counterparts · builds on Ep 11–12's theory (subsampling, plane layout, range)
14. **What is DCI-P3?** (DCI-P3 tab) — TEXT, EXTREMELY thin (two sentences) — **was 15**
   DCI-P3 (2005, Digital Cinema Initiatives, DCDM) · Display P3 (Apple variant)
15. **What is HDR? (Hight Dynamic Range)** [sic] (HDR tab) — TEXT — **was 16**
    Wide Color Gamut · ACES · Transfer: PQ/HLG · HDR (Rec.2100) · HDR10 · HDR10+ · Dolby Vision · Hybrid Log (HLG format) · Metadata (static/dynamic, dual-layer)
16. **What is PQ?** — PRODUCED Dec 4, 2026 (folder ep16-pq; renamed from ep17-pq Dec 6, 2026 to match the episode number) — **was 17** (moved up Dec 6, 2026 in the swapchain move)
    ST 2084 taken apart: the absolute, display-referred curve · the Barten-model shape · mastering peaks · the encode is hand-coded (no hardware conversion)
17. **What is HLOG?** — PRODUCED Dec 4, 2026 (folder ep17-hlog; renamed from ep18-hlog Dec 6, 2026 to match the episode number) — **was 18** (moved up Dec 6, 2026)
    Hybrid Log-Gamma: gamma in the shadows, log in the highlights · scene-referred and relative · no metadata · broadcast's one-signal answer
18. **What is HDR10 and HDR10+?** — NEW (inserted Dec 6, 2026, owner decision; folder ep18-hdr10-hdr10plus) — production is a separate task; folder holds the card-identity placeholder + generated cards for now
    Owner's shape (Dec 6, 2026): a quick history of HDR10 and HDR10+ · the metadata (static: ST 2086 / MaxCLL / MaxFALL) and how it integrates into the tone-mapping calculation · dynamic metadata (HDR10+, scene by scene)
19. **What is Dolby Vision?** — PRODUCED Dec 4, 2026 (folder ep19-dolby-vision) — **was 19, then 18** (swapchain move Dec 6, 2026; renumbered back to 19 by the HDR10/HDR10+ insertion, Dec 6, 2026)
    PQ base + dynamic per-scene metadata and colorist trims · HDR10+ as the open rival · the licensed, certified ecosystem
20. **What is VK_EXT_swapchain_colorspace?** — PRODUCED Dec 4, 2026 (folder ep20-swapchain-colorspace; renamed from ep16-swapchain-colorspace Dec 6, 2026 to match the episode number) — **was 16, then 19** (moved after Dolby Vision Dec 6, 2026; renumbered to 20 by the HDR10/HDR10+ insertion)
    The swapchain color space as signalling, not conversion: VkColorSpaceKHR paired with the surface format · the menu of meanings · the HDR signals (PQ, HLG) · negotiating with the surface
21. **What is RGBM?** — PRODUCED Dec 4, 2026 (folder ep21-rgbm; renamed from ep22-rgbm Dec 19, 2026 to match the episode number) — **was 22** (renumbered Dec 19, 2026 in the CICP move back; before that it was 21 until the Dec 8, 2026 CICP move)
    HDR in an eight-bit texture: divide by a shared multiplier, park it in alpha · filtering the encoded values · lightmaps, probes, mobile HDR
22. **What is BC6H?** — PRODUCED Dec 4, 2026 (folder ep22-bc6h; renamed from ep23-bc6h Dec 19, 2026 to match the episode number) — **was 23** (renumbered Dec 19, 2026 in the CICP move back)
    The block-compression format built for HDR: linear half-float-range values in 4×4 blocks · environment maps and HDR lightmaps · no alpha (that is BC7)
23. **What is Light and Perception?** (Color Fundamental) — TEXT — **was 24** (renumbered Dec 19, 2026 in the CICP move back)
    The Human Visual System · Light · Color Temperature · Contrast
24. **What is Optic and Lenses?** (Camera tab) — TEXT — **was 25** (renumbered Dec 19, 2026 in the CICP move back)
    Luminance · Candela · Exposure · F-Number · Exposure Range (link only) · White Balance
25. **Display Fundamentals** (Displays tab) — TEXT — **was 26** (renumbered Dec 19, 2026 in the CICP move back)
    Contrast Ratio · TV/CRT tube · Projectors (chip + light source) · Screens (IPS/VA bare)
26. **Projectors Technology** (Displays tab) — TEXT — **was 27** (renumbered Dec 19, 2026 in the CICP move back)
    By imaging chip: DLP · 3LCD/LCD · LCoS — By light source: UHP lamp · LED · Laser-phosphor · RGB laser · RGBW / white-vs-color brightness note
27. **Screens Technology** (Displays tab) — TEXT — **was 28** (renumbered Dec 19, 2026 in the CICP move back)
    LCD/LED-LCD · Mini-LED · QLED · OLED · MicroLED · Plasma (historic) · IPS/VA (bare headings, no text)
28. **How does paint work?** (Paint tab) — TEXT, source-quality problem — **was 29** (renumbered Dec 19, 2026 in the CICP move back)
29. **What is H.273 / CICP?** — PRODUCED Dec 8, 2026 (folder ep29-h273-cicp; renamed from ep21-h273-cicp Dec 19, 2026 to match the episode number) — **was 21** (moved back Dec 19, 2026, owner decision: the episode is codec/format-specific and belongs towards the end, after the codecs material, immediately before the rainbow finale; this reverses the Dec 8, 2026 move up)
    The dictionary for labeling pictures: three code points (primaries / transfer / matrix) riding in streams and files (H.264/H.265 VUI, MP4 colr/nclx, AV1, PNG cICP) · the range flag · 2 = unspecified, and what breaks when the label is wrong or missing
    No paint-specific research in the tab; the paint-relevant material is the subtractive cluster: Subtractive Color (dyes/pigments/painting, Kubelka–Munk) · CMYK · Cyan · Magenta · Yellow · Black. The rest of the tab duplicates the general survey from Episodes 1–29.
30. **What is a Rainbow?** — SCRIPT DRAFT Dec 4, 2026 (doc-review/) — not yet produced; series finale (owner decision Dec 4, 2026) — **was 29** (renumbered Dec 6, 2026)
    How rainbows work, explained by animating light: refraction and dispersion in raindrops · the 42° primary bow · the 51° secondary bow with reversed colors

Open structural notes (author's call, not yet raised as tasks):
- Transfer Function sits in both Ep 5 (subheading) and Ep 6 (title) — overlap.
- Episodes 2–4 share the "What is a Color Model?" title stem — a 3-part arc.
- More Color Fundamental tab (Colorfulness/Chroma/Lightness/Brightness…) has no Episode tag yet.
- Episodes 26 and 27 (was 11 and 12) split out material that Episode 25's section (was 10) also covers (Projectors, Screens) — Ep 25 stays as mapped (fundamentals + overview); 26/27 go deep.
- Ep 14's tab (was 15) is two sentences; Ep 28's tab has no paint-specific research. Both will be built short, at the length the material supports, with source-quality notes in their manifests (owner's instruction, Nov 25, 2026: paraphrase, don't pad, don't invent).
- Ep 15's title typo "Hight" corrected to "High" on the title card, same treatment as Ep 2's "CMKY".
