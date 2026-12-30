# Capitalization Audit — Series-Wide On-Screen Text

**Date:** Dec 7, 2026 · **Requested by:** owner ("A lot of the text looks unprofessional because it's not well capitalized" — "This is all over the place")
**Scope:** Ep1–14 and Ep20–28 (all produced episodes except Ep15–19, which are covered by the parallel HDR fix pass). **Audit only — no episode files were changed.**
**APPLIED Dec 7, 2026:** all 423 corrections applied to the Ep1–14 and Ep20–28 sources, plus the two wrong-episode-number fixes (Ep10 panels.py "Episode 14 · BT Standards" → "Episode 10 · BT Standards"; Ep14 title_only.py "EPISODE 15" → "EPISODE 14") and two disclosed same-diagram completions (Ep11 "decoded with 601" → "Decoded with 601"; Ep12 portrait "left edge," → "Left edge,") — 427 strings in total. Per-episode notes are in each episode's manifest.md. Rebuilds pending; published-episode re-uploads HELD (owner decision Dec 7, 2026).

## Method

Every string literal in each episode's viewer-facing visual sources (`panels.py`, `build_umbrella.py` HEADERS, `make_clips.py`, `make_portrait_clips.py` / `make_portrait.py`, `overlays.py`, `diagrams.py`, `anim.py`, `make_beat*.py`, `make_ch*.py`, `caption_sys.py`, `title_only.py`, `fast_title.py` — whichever exist) was dumped with file+line and judged only if actually drawn on screen. Excluded: NARR/DISPLAY narration lists (spoken spellings such as "s R G B" are deliberate), code strings (paths, fonts, ffmpeg args, dict keys), comments/docstrings, subtitle machinery, literal API identifiers drawn as themselves (Vulkan enums, `VkSamplerYcbcrConversion`), all-caps heading styles, split-sentence continuation lines, and pure data (numbers, units alone, axis ticks, single-word data labels, values like "120 nits").

## Style applied (owner standard, Dec 7, 2026)

- **Title Case** for titles/headers/diagram titles (principal words capitalized; a/an/the/of/in/on/to/and/or stay lowercase unless first).
- **Sentence case** for sentence-style labels/annotations — capital first word, canonical forms inside.
- **Canonical forms** for proper nouns and acronyms/standard names: sRGB, Rec. 709 / Rec. 2020 / Rec. 2100 (space after "Rec."), BT.709/BT.2020/BT.2100, ST 2084, ST 2086, ST 2094-40, HDR10, HDR10+, Dolby Vision, PQ, HLG, DCI-P3, Display P3, CIE XYZ, LMS, HSV, HSL, LUT, ACES, Vulkan, Blu-ray; Y′CbCr (prime) in display titles.

Each unique defective string is counted once per episode, even when it recurs across files (e.g. `panels.py` TITLES duplicated in `build_umbrella.py` HEADERS).

## Headline

**423 unique defective strings across 23 episodes** — 103 title-case, 307 sentence-case, 13 canonical-form.

Two systematic patterns explain most of it:

1. **TITLES/HEADERS lists written in sentence case.** The subsection titles in `panels.py` (and often `build_umbrella.py`) were never Title Cased in most episodes — this hits nearly every episode.
2. **Lowercase as a design idiom in `make_clips.py` diagram labels.** Ep8, Ep9, Ep11, Ep13, Ep20, Ep21 and Ep22 draw their diagram sub-labels/captions in all-lowercase under capitalised or ALL-CAPS headings. That idiom is exactly what the sentence-case rule flags, and it produces the long tails (Ep21: 54 sentence-case defects; Ep9: 48; Ep20: 42).

Canonical forms are in good shape overall: sRGB, DCI-P3, Display P3, Rec. 2020, BT.709/2020, ST 2084, Vulkan are correct almost everywhere. The exceptions are concentrated in Ep10 (every drawn "Rec.NNNN" lacks the space — 10 defects) and one ASCII-apostrophe "Y'CbCr" in Ep12's titles.

## Ranking — published episodes (Ep1–14): fixing needs rebuild + re-upload

| Rank | Episode | Title-case | Sentence-case | Canonical | Total |
|---|---|---|---|---|---|
| 1 | Ep9 — LUT | 4 | 48 | 0 | **52** |
| 2 | Ep13 — Y′CbCr Texture | 4 | 31 | 0 | **35** |
| 3 | Ep11 — Y′CbCr | 3 | 29 | 0 | **32** |
| 4 | Ep10 — BT Standards | 2 | 9 | 10 | **21** |
| 4 | Ep12 — Y′CbCr Matrix | 8 | 12 | 1 | **21** |
| 6 | Ep8 — sRGB Texture | 1 | 19 | 0 | **20** |
| 7 | Ep5 — Color Space | 6 | 10 | 0 | **16** |
| 8 | Ep1 — Intro | 12 | 0 | 0 | **12** |
| 9 | Ep6 — Dynamic Range | 7 | 4 | 0 | **11** |
| 9 | Ep4 — LMS/Pantones/LUV/XYZ | 9 | 2 | 0 | **11** |
| 11 | Ep7 — SDR | 0 | 5 | 1 | **6** |
| 11 | Ep3 — HSV | 4 | 2 | 0 | **6** |
| 13 | Ep2 — Color Model | 5 | 0 | 0 | **5** |
| 14 | Ep14 — DCI-P3 | 3 | 0 | 0 | **3** |
| | **Published subtotal** | **68** | **171** | **12** | **251** |

## Ranking — unpublished episodes (Ep20–28): fixing needs source fix + rebuild only

| Rank | Episode | Title-case | Sentence-case | Canonical | Total |
|---|---|---|---|---|---|
| 1 | Ep21 — RGBM | 5 | 54 | 0 | **59** |
| 2 | Ep20 — Swapchain Colorspace | 6 | 42 | 0 | **48** |
| 3 | Ep22 — BC6H | 6 | 38 | 0 | **44** |
| 4 | Ep26 — Projectors | 6 | 0 | 1 | **7** |
| 5 | Ep23 — Light and Perception | 3 | 1 | 0 | **4** |
| 5 | Ep28 — Paint | 4 | 0 | 0 | **4** |
| 7 | Ep25 — Display Fundamentals | 3 | 0 | 0 | **3** |
| 8 | Ep24 — Optics and Lenses | 1 | 1 | 0 | **2** |
| 9 | Ep27 — Screens | 1 | 0 | 0 | **1** |
| | **Unpublished subtotal** | **35** | **136** | **1** | **172** |

**Worst offenders overall:** Ep21 RGBM (59), Ep9 LUT (52), Ep20 Swapchain (48), Ep22 BC6H (44). **Cleanest:** Ep27 Screens (1), Ep24 Optics and Lenses (2), Ep14 DCI-P3 (3), Ep25 Display Fundamentals (3).

---

## Per-episode detail — published (Ep1–14)

### Ep1 — Intro (`ep1-intro`) — 12 defects (title-case 12, sentence-case 0, canonical 0)

All 7 portrait TITLES, 4 of 6 landscape HEADERS, and the episode title are sentence case instead of Title Case. No canonical-form defects anywhere in Ep1–5 — sRGB, YCbCr, CIE XYZ, LMS, HSV/HSL, Adobe RGB, D65/D50, OETF/EOTF/OOTF are canonical wherever drawn.

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:30 | The question | The Question | title-case |
| panels.py:31 | So what are colors anyway? | So What Are Colors Anyway? | title-case |
| panels.py:35 | The dress: it ends in a brain | The Dress: It Ends in a Brain | title-case |
| overlays.py:62 | It started with a question about sRGB | It Started With a Question About sRGB | title-case |
| overlays.py:56 (recurs build_umbrella.py:300) | Colors are complicated | Colors Are Complicated | title-case |

Borderline excluded: split-sentence second lines (panels.py:96 "at the VFX studio I was working at", :166 "quietly, unless color is defined strictly", :115 "of color hell", ellipsis continuations :120/:137); all-caps display strings are a design style, letters correct.

### Ep2 — Color Model (`ep2-whats-a-color-model`) — 5 defects (title-case 5, sentence-case 0, canonical 0)

The TITLES/HEADERS list is shared verbatim by panels.py and overlays.py; 4 of its 6 entries plus the episode title are defective.

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:12 / overlays.py:35 | A color model is math | A Color Model Is Math | title-case |
| panels.py:12 / overlays.py:37 | Many kinds of models | Many Kinds of Models | title-case |
| panels.py:13 / overlays.py:39 | Quantization: the staircase | Quantization: The Staircase | title-case |
| panels.py:13 / overlays.py:40 | Banding: when steps show | Banding: When Steps Show | title-case |
| overlays.py:32 / build_umbrella.py:284 | What is a Color Model? | What Is a Color Model? | title-case |

Borderline excluded: chip "e.g. red = (255, 0, 0)" ("e.g." is conventionally lowercase; chip is a data example); split-sentence second lines; single-word data notes ("smooth" / "banding" / "posterized").

### Ep3 — HSV (`ep3-hsv`) — 6 defects (title-case 4, sentence-case 2, canonical 0)

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:42 | What is a Hue? | What Is a Hue? | title-case |
| panels.py:43 | What is Saturation? | What Is Saturation? | title-case |
| panels.py:46 (render title at make_clips.py:1154) | HSV — the same colors, human coordinates | HSV — The Same Colors, Human Coordinates | title-case |
| build_umbrella.py:169 (recurs make_clips.py:879) | What is Lightness? | What Is Lightness? | title-case |
| make_clips.py:1053 | grey centre → vivid edge | Grey centre → vivid edge | sentence-case |
| make_clips.py:1060 | black base → bright rim | Black base → bright rim | sentence-case |

Not counted: build_umbrella.py:313 EP_TITLE "What is a Color Model? HSV" — its only consumer, make_title(), is retired (both calls commented out), so the string is never drawn; it would be a title-case defect (and a wrong episode name) if revived. "Value vs Lightness" is correct ("vs" stays lowercase).

### Ep4 — LMS/Pantones/LUV/XYZ (`ep4-lms-pantone-xyz`) — 11 defects (title-case 9, sentence-case 2, canonical 0)

All 6 portrait TITLES are defective, plus 3 further HEADERS strings in build_umbrella.py that differ from the panels versions.

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:34 | LMS: the eye itself | LMS: The Eye Itself | title-case |
| panels.py:36 | CIE 1931 XYZ: the standard observer | CIE 1931 XYZ: The Standard Observer | title-case |
| panels.py:39 | Recap: eye, math, ink | Recap: Eye, Math, Ink | title-case |
| build_umbrella.py:152 | LMS at work — chromatic adaptation | LMS at Work — Chromatic Adaptation | title-case |
| build_umbrella.py:153 | Eye, math, and ink | Eye, Math, and Ink | title-case |
| anim.py:526 | every step: X +0.042 · Y +0.092 · Z −0.028 | Every step: X +0.042 · Y +0.092 · Z −0.028 | sentence-case |
| anim.py:944 (recurs :948) | one ink formula each | One ink formula each | sentence-case |

Remaining title-case defects: panels.py:35 "LMS at work", panels.py:37 "Mixing on a line — and the flaw", panels.py:38 "Pantone: the physical library", build_umbrella.py:153 "Mixing in XYZ — and its flaw". Not counted: build_umbrella.py:245 EP_TITLE — same retired make_title() situation as Ep3, never drawn.

### Ep5 — Color Space (`ep5-color-space`) — 16 defects (title-case 6, sentence-case 10, canonical 0)

Split personality: the in-clip diagram titles in make_clips.py / make_beat5_diagram.py are already correct Title Case ("The Chromaticity Diagram", "Transfer Function", "Remapping Is Geometry", "White Points"), while the panels.py TITLES list carrying the same titles is not.

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:26 | Model vs space | Model vs Space | title-case |
| panels.py:26 | The chromaticity diagram | The Chromaticity Diagram | title-case |
| panels.py:26 | Remapping is geometry | Remapping Is Geometry | title-case |
| panels.py:26 | White points: white is a definition | White Points: White Is a Definition | title-case |
| panels.py:26 | Transfer function | Transfer Function | title-case |
| make_beat1_grab.py:431 (same string at build_umbrella.py:195) | What is a Color Space? | What Is a Color Space? | title-case |
| panels.py:215 | spectral locus | Spectral locus | sentence-case |
| panels.py:217 | line of purples | Line of purples | sentence-case |
| make_clips.py:885 | scene light | Scene light | sentence-case |
| make_clips.py:951 | picture signal | Picture signal | sentence-case |
| make_clips.py:741 | black body | Black body | sentence-case |

Remaining sentence-case defects: panels.py:253 "light → charge → bytes" and "signal → light" (descriptor lines under the "Camera:"/"Display:" labels); make_clips.py:809 "a black body, heated"; make_clips.py:952 "charge → code"; make_beat5_diagram.py:150 "stretched · rotated · sheared".

### Ep6 — Dynamic Range (`ep6-dynamic-range`) — 11 defects (title-case 7, sentence-case 4, canonical 0)

All 7 title defects are the panels.py TITLES list (sentence case). The build_umbrella.py HEADERS versions of the same topics are correctly Title Cased, but the panels TITLES are still drawn on the portrait panels.

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:36 | Dynamic range: count in stops | Dynamic Range: Count in Stops | title-case |
| panels.py:37 | The squeeze | The Squeeze | title-case |
| panels.py:39 | Why gamma works: your eyes | Why Gamma Works: Your Eyes | title-case |
| panels.py:41 | Tone mapping | Tone Mapping | title-case |
| make_portrait_clips.py:273 | ▼ shadows crushed → flat black | ▼ Shadows crushed → flat black | sentence-case |
| make_clips.py:318 | → flat black | → Flat black | sentence-case |

Remaining: title-case — panels.py:38 "Gamma: a deliberate bend", :40 "BT.1886: gamma as transfer function", :42 "The toe and the shoulder". Sentence-case — make_clips.py:327 "→ flat white", make_portrait_clips.py:276 "▲ highlights clipped → flat white". Borderline excluded: make_clips.py:462/463 "the old CRT response, kept" / "as standard" — continuation lines of a capitalised annotation.

### Ep7 — SDR (`ep7-sdr`) — 6 defects (title-case 0, sentence-case 5, canonical 1)

TITLES (panels.py:21-24) and HEADERS (build_umbrella.py:208) are all correct, including canonical "sRGB".

| File:line | Current | Corrected | Category |
|---|---|---|---|
| make_clips.py:260 | Rec.709 / sRGB | Rec. 709 / sRGB | canonical-form |
| make_clips.py:692 | join point | Join point | sentence-case |
| make_clips.py:704 | encoding: linear light → sRGB value | Encoding: linear light → sRGB value | sentence-case |
| make_clips.py:723 | linear toe | Linear toe | sentence-case |
| make_clips.py:727 | the toe is straight — the power curve is not | The toe is straight — the power curve is not | sentence-case |

Remaining defect: make_clips.py:725 "pure γ rears up". Borderline excluded: make_clips.py:299 "— the whole range" (dash-led continuation); panels.py:34 DISPLAY transform producing "Rec.709" (narration transform, out of scope — the drawn instance is counted at make_clips.py:260).

### Ep8 — sRGB Texture (`ep8-srgb-texture`) — 20 defects (title-case 1, sentence-case 19, canonical 0)

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:21 (recurs build_umbrella.py:281) | When do you use an sRGB texture? | When Do You Use an sRGB Texture? | title-case |
| make_clips.py:244 | sample: decode to linear | Sample: decode to linear | sentence-case |
| make_clips.py:268 | light does not add up in encoded values | Light does not add up in encoded values | sentence-case |
| make_clips.py:403 | an sRGB view would corrupt the data | An sRGB view would corrupt the data | sentence-case |
| make_clips.py:594 | no decode — average the codes | No decode — average the codes | sentence-case |

Remaining sentence-case defects (all make_clips.py): :245 "shading · lighting · blending", :246 "write: encode back to sRGB", :304 "halfway point · 0.50 linear → 188", :309 "same point · 0.21 linear → 128", :315 "half (188) lands here instead", :389 "black 0 · white 1 → 0.5 linear → ≈ 188", :391 "codes averaged → 128 · only ≈ 0.21 linear", :399 "albedo · diffuse · photos", :400 "authored in sRGB, decoded once, on sampling", :402 "normal · roughness · metalness · masks", :493 "fixed-function hardware — the exact conversion, for free", :651 "level 0 · codes 0 / 255" (recurs :665), :654 "level 0 · linear 0 / 1", :670 "only ≈ 0.21 linear — too dark", :923 "created plain in every API —". Borderline excluded: number-led step/data labels (:590/592, :657/:667, :659); :924/:926 are second lines of two-line panel sentences. The "gamma space" strings (:278, :390, :870) are correctly capitalised (and match the owner's preferred wording).

### Ep9 — LUT (`ep9-lut`) — 52 defects (title-case 4, sentence-case 48, canonical 0)

The 4 title defects are the whole TITLES/HEADERS set (both files, counted once each). The 48 sentence-case defects are almost all in make_clips.py: standalone sub-labels/captions drawn in a smaller/muted font under ALL-CAPS or capitalised headings, each starting lowercase.

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:21 (recurs build_umbrella.py:281) | Compute it once, look it up forever | Compute It Once, Look It Up Forever | title-case |
| panels.py:24 | The look in a file | The Look in a File | title-case |
| make_clips.py:348 | lookup table (LUT) | Lookup table (LUT) | sentence-case |
| make_clips.py:374 | the digital intermediate chain | The digital intermediate chain | sentence-case |
| make_clips.py:588 | why not LUT everything — or nothing? | Why not LUT everything — or nothing? | sentence-case |

Remaining title defects: panels.py:22 "One dimension, then three", :23 "Table or math?". Remaining sentence-case defects (make_clips.py): :278 "per pixel, every frame", :313 "answers written down", :330 "computed once", :332 "operations per pixel: 1 read", :349 "compute once → read per pixel", :377 "memory — spent once", :378 "arithmetic — spent on every pixel", :405 "one channel's curve", :426 "stored outputs", :452 "one list per channel is not enough", :492 "your color", :523 "the cell, magnified" (recurs :548), :555 "log image in", :560 "display buffer", :561 "input: 10-bit log", :607 "exact — no interpolation, no banding", :618 "parametric — updates live", :624 "no memory", :639 "one read", :643 "tone map", :660 "the whole chain — one read", :664 "interpolation free in hardware", :674 "display controller — its own LUT", :685 "measured data", :693 "film stock", :699 "a colorist's grade", :702 "no formula", :736 "the colorist's panel", :755 "the look itself — in a file you can email", :759 "film stock emulation", :760 "a show's signature grade", :771 "camera — shoots log", :774 "recorded: the negative stays flexible", :777 "monitor — the show LUT applied", :801 "one texture — the mood of a whole level", :810 "photographers call it a preset", :827 "adjust it? it stays frozen", :831 "change the grade — bake a new one", :832 "a snapshot, not the transform", :836 "it cannot look at the picture", :843 "same color in — same color out", :856 "make the lattice coarse…", :869 "a color outside the cube's range", :870 "no answer waiting", :877 "in the same small file". Borderline excluded: single-word data labels (:287 "matrix", :295 "curve", :522 "output", :875 "engineering", :876 "art"); data counters (:298, :623); :857 is the ellipsis-led second line of :856.

### Ep10 — BT Standards (`ep10-bt-standards`) — 21 defects (title-case 2, sentence-case 9, canonical 10)

The canonical pattern is systematic: every drawn "Rec.601 / Rec.709 / Rec.2020 / Rec.2100" lacks the space required by the canonical form (BT.709 / BT.2020 / BT.1886 / ST 2084 are all correct).

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:25 | Rec.601 and Rec.709 | Rec. 601 and Rec. 709 | canonical-form |
| panels.py:24 | One picture: the triangle | One Picture: The Triangle | title-case |
| panels.py:27 | BT.1886 — the SDR display curve | BT.1886 — The SDR Display Curve | title-case |
| make_clips.py:139 | how many pixels | How many pixels | sentence-case |
| make_beat1_diagram.py:240 | Rec.709 | Rec. 709 | canonical-form |

Remaining canonical defects: panels.py:26 "Rec.2020 and Rec.2100"; make_clips.py:207 "Rec.601 — 1982", :212 "Rec.709 — 1990s", :222 "Rec.601 — SD", :222 "Rec.709 — HD", :239 "Rec.2020 — 2012", :250 "Rec.2100 — 2016"; make_beat1_diagram.py:241 "Rec.2020". Remaining sentence-case defects: make_clips.py:139 "how many pictures / second", "which red, green, blue", "how light becomes a signal"; :273 "the HDTV standard" (name-chip sub); make_beat1_diagram.py:197 "formal documents — each one a series + a number", :240 "high-definition television" (recurs :289), :241 "ultra high definition · wide gamut" (recurs :299), :242 "the PQ transfer function". Borderline excluded: all of make_clips.py beat 6 — that beat was moved out of the episode (render guarded off), so those strings are not drawn in the current episode. Non-capitalization note: panels.py:77 reads "Episode 14 · BT Standards" — a wrong episode number, not a capitalization defect.

### Ep11 — Y′CbCr (`ep11-ycbcr`) — 32 defects (title-case 3, sentence-case 29, canonical 0)

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:19 (recurs build_umbrella.py:276) | Y'CbCr family | Y′CbCr Family | title-case |
| panels.py:21 | The remap is the saving | The Remap Is the Saving | title-case |
| make_clips.py:513 | the same brightness, stored three times — the redundancy | The same brightness, stored three times — the redundancy | sentence-case |
| make_clips.py:1008 (recurs :1018) | decoded with 709 | Decoded with 709 | sentence-case |
| make_clips.py:1716 | one television channel — color gets the scraps | One television channel — color gets the scraps | sentence-case |

Remaining title defect: panels.py:20 "Television roots". Remaining sentence-case defects (make_clips.py): :548 "brightness once — the color channels carry only differences", :555 "the losses hide in fine color detail — and the saturated corners", :574 "the photo", :574 "back to RGB", :575 "the difference ×4", :578 "the difference lives only on the color edges", :933 "the shares of luminance — primaries + D65" (portrait variant), :934 "each primary's share of luminance" (landscape variant), :1194 "full color at every pixel", :1195 "half the horizontal color resolution", :1196 "a quarter of the color samples", :1301 "left edge, halfway down" (portrait split across :1295/:1296, counted once), :1303 "dead centre", :1440 "the 4 × 2 block the notation counts", :1446 "the edges stay sharp — they live in the luma", :1449 "color fringing — color off the edges it belongs to", :1625 "the broadcast picture", :1643 "already in millions of homes", :1645 "color set" (recurs :1648), :1646 "black-and-white set" (recurs :1649), :1648 "new — few homes", :1677 "brightness — one signal", :1685 "color — a narrower signal", :1715 "one television channel" (portrait variant), :1747 "the same split, digitised — that is Y′CbCr". No canonical defects: "Rec. 709" is correctly spaced (:878) and the Y′ forms in make_clips.py are canonical.

### Ep12 — Y′CbCr Matrix (`ep12-ycbcr-matrix`) — 21 defects (title-case 8, sentence-case 12, canonical 1)

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:19 | The conversion is a matrix | The Conversion Is a Matrix | title-case |
| panels.py:22 | Chroma subsampling | Chroma Subsampling | title-case |
| panels.py:20 (recurs build_umbrella.py:283) | Conversion sRGB to Y'CbCr | Conversion sRGB to Y′CbCr | canonical-form (ASCII apostrophe instead of the prime ′ required in YCbCr display titles) |
| make_clips.py:539 (recurs :1179, :1407) | BT.601 matrix | BT.601 Matrix | title-case |
| make_clips.py:1620 | full color at every pixel | Full color at every pixel | sentence-case |
| make_clips.py:1872 | the edges stay sharp — they live in the luma | The edges stay sharp — they live in the luma | sentence-case |

Remaining title-case: "Range — full vs TV" (panels.py:21), "Plane layout" (panels.py:23), "The way back — the inverse" (make_clips.py:384), "Back again: the inverse matrix" (make_clips.py:1196), "BT.709 matrix" (make_clips.py:1375). Remaining sentence-case: "the shares of luminance — primaries + D65" (:1359) and landscape variant "each primary's share of luminance" (:1360), "decoded with 601" / "decoded with 709" (:1434/:1444), "half the horizontal color resolution" (:1621), "a quarter of the color samples" (:1622), "left edge, halfway down" (:1727), "dead centre" (:1723), "the 4 × 2 block the notation counts" (:1866), "color fringing — color off the edges it belongs to" (:1875). Borderline excluded: all-caps ruler headings ("LIMITED ("TV") — luma 16–235") are intentional styling; "YUV420 planar — the most common video layout" (YUV is the FourCC-era name the diagram itself discusses).

### Ep13 — Y′CbCr Texture (`ep13-ycbcr-texture`) — 35 defects (title-case 4, sentence-case 31, canonical 0)

All four TITLES/HEADERS are defective, and this episode's in-diagram labels are lowercase almost throughout.

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:21 | Not just a texture | Not Just a Texture | title-case |
| panels.py:24 | The other catch: no sRGB decode | The Other Catch: No sRGB Decode | title-case |
| make_clips.py:350 | luma plane — full resolution | Luma plane — full resolution | sentence-case |
| make_clips.py:691 | immutable sampler | Immutable sampler | sentence-case |
| make_clips.py:878 | no sRGB decode here | No sRGB decode here | sentence-case |

Remaining title-case: "The conversion object" (panels.py:22), "The catch: immutable samplers" (panels.py:23). Remaining sentence-case (all make_clips.py): :299 "or camera", :301 "conversion in hardware", :302 "wants one texture", :320 "matrix by hand", :367 "chroma planes — smaller, separate memory", :396 "…or the same work by hand, in every shader", :406 "done in hardware", :479 "one object — every decoding mode", :625 "decoded RGB", :741 "fixed when the layout is created", :748 "a different one", :750 "cannot swap at bind time", :770 "conversion object", :771 "lighting · blending · compositing", :784 "no conversion object", :790 "plane textures", :794 "fragment shader", :800 "by hand", :801 "two plane textures from the camera frame;", :813 "no sampler object", :816 "plane 0 view" / "plane 1 view", :833 "separate pass", :834 "per-plane views plus shader conversion,", :855 "decode by hand", :868 "frame planes", :902 "still nonlinear", :902 "decoded — by hand". Borderline excluded: literal Vulkan API identifiers drawn as labels ("VkSamplerYcbcrConversion", "ycbcrModel"/"ycbcrRange", VK_SAMPLER_YCBCR enums, "YCBCR_601/709/2020" chips) are the actual API spellings; field:value spec labels ("model: BT.709") treated as data; "sRGB formats do this in hardware — Episode 8" (:912) legitimately begins with canonical "sRGB".

### Ep14 — DCI-P3 (`ep14-dci-p3`) — 3 defects (title-case 3, sentence-case 0, canonical 0)

The cleanest published episode: sRGB, DCI-P3, Display P3, Rec. 2020, SMPTE are canonical throughout, and every annotation starts with a capital. These are all three defects:

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:24 (recurs make_clips.py:315, make_portrait_clips.py:298, make_clips.py:330) | Pointer's gamut | Pointer's Gamut | title-case |
| panels.py:26 | Same triangle, different white | Same Triangle, Different White | title-case |
| make_clips.py:378 (recurs make_portrait_clips.py:353) | Cinema screen | Cinema Screen | title-case |

Non-capitalization observation: title_only.py:30 contains the string "EPISODE 15" inside the Ep14 folder — a wrong episode number, not a capitalization defect; flagged in case that file is stale.

---

## Per-episode detail — unpublished (Ep20–28)

### Ep20 — Swapchain Colorspace (`ep20-swapchain-colorspace`) — 48 defects (title-case 6, sentence-case 42, canonical 0)

All four TITLES/HEADERS are defective, and make_clips.py uses lowercase as the default style for on-screen lines. Canonical forms (BT.709, BT.2020, ST 2084, HDR10, Display P3, Adobe RGB, Vulkan) are all correct in prose.

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:21 | A label, not a conversion | A Label, Not a Conversion | title-case |
| panels.py:23 | The HDR signals | The HDR Signals | title-case |
| make_clips.py:259 | pixels are just numbers — the meaning travels with the image | Pixels are just numbers — the meaning travels with the image | sentence-case |
| make_clips.py:344 | extended sRGB — linear (scRGB) | Extended sRGB — linear (scRGB) | sentence-case |
| make_clips.py:557 | VkSurfaceFormatKHR — the pairs on offer | VkSurfaceFormatKHR — The Pairs on Offer | title-case |

Remaining title-case: "The menu of meanings" (panels.py:22), "The negotiation" (panels.py:24), "sRGB texture" (make_clips.py:321). Remaining sentence-case (make_clips.py): :227 "renders + encodes", :234 "white point", :263 "in Vulkan, as a declaration", :269 "the swapchain image", :276 "how the bits are stored", :278 "color space", :279 "what the values mean", :288 "transfer function", :309 "it converts nothing — the encoding is the application's job, in its shaders", :318 "the pipeline", :322 "declares how incoming values", :325 "swapchain color space", :327 "declares how outgoing values", :333 "the texture story, mirrored", :341 "base Vulkan — the default", :345 "extended sRGB — nonlinear", :363 "one swapchain image — many possible declarations", :366 "the menu", :367 "opened by the extension", :390 "(blank — no interpretation promised)", :428 "one finished frame", :450 "the display decodes:", :458 "choosing one does not make anything HDR", :466–467 the four pipeline-step labels "render in linear" / "tone map" / "encode PQ / HLG" / "scale to brightness", :502 "the declaration is the last step of an HDR pipeline", :506 "declared: PQ", :514 "exactly as instructed", :516 "declared PQ — never encoded as PQ", :520 "the display decodes the picture you promised", :544 "asks the surface", :579 "your pick has to be on the list", :582 "the pair is the contract", :598 "the whole display path decides the list", :601 "…and the PQ pair appears", :604 "a negotiation with the display path — not a setting you flip", :620 "a companion rides separately:", :623 "the color space says what the pixels mean". Borderline excluded: Vulkan enum literals and code identifiers (literal API spellings); "scRGB — floating point, no curve" (:411) begins with canonical scRGB; axis ticks "below 0" / "above 1" are data.

### Ep21 — RGBM (`ep21-rgbm`) — 59 defects (title-case 5, sentence-case 54, canonical 0)

The worst episode in the series: nearly every on-screen line in make_clips.py is lowercase. All four TITLES/HEADERS are defective.

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:21 | HDR in an eight-bit texture | HDR in an Eight-Bit Texture | title-case |
| panels.py:23 | Filtering the wrong numbers | Filtering the Wrong Numbers | title-case |
| make_clips.py:182 | the trick: smuggle the brightness through anyway | The trick: smuggle the brightness through anyway | sentence-case |
| make_clips.py:496 | mobile HDR | Mobile HDR | sentence-case |
| make_clips.py:546 | RGBM texel | RGBM Texel | title-case |

Remaining title-case: "The shared multiplier" (panels.py:22), "Where it earns its keep" (panels.py:24). Remaining sentence-case (make_clips.py): :160 "a lightmap / reflection probe", :174 "stops at 1.0", :176 "everything brighter clips", :187 "divide by one shared multiplier", :199 "pulled down into the range an 8-bit texture can hold", :226 "the multiplier itself goes into alpha — the channel you were not using", :230 "at sampling: read M back out, multiply once", :245 "stored × M → original brightness restored", :255 "four eight-bit channels, carrying light far beyond one", :282 "the idea is older than it sounds", :284 "three color bytes + shared exponent", :288 "three color bytes + shared multiplier", :302 "stored = true color ÷ multiplier", :304 "alpha holds the multiplier itself, scaled against a maximum you choose", :309 "decode is one multiply:", :310 "color = stored × (alpha × max)", :315 "the maximum is a dial", :328 "maximum range", :332 "brightest storable light", :349 "steps stay fine — but bright values clip sooner", :354 "a smooth dark gradient", :357 "one shared number — proportions never change", :371 "multiplier sweeping — brightness …x, hue fixed", :374 "the brightness is compressed.", :377 "the hue is untouched.", :414 "two neighbouring texels", :415 "bright texel", :416 "dark texel", :421 "bilinear sample", :422 "on the edge", :426 "the hardware averages the stored values — colors and multipliers, separately", :432 "hardware: average stored, then decode", :437 "fringe pixel", :441 "correct: decode first, then average the light", :446 "true in-between", :450 "it shows where brightness changes fastest — high-contrast edges", :459 "too bright, or too dark —", :470 "mipmaps inherit the error", :472 "the data is soft — lightmaps, probes, gentle gradients", :477 "you are filtering numbers that are not light — and the edges know", :491 "wherever the data is HDR and the hardware budget is not", :494–496 card sublabels "baked lighting with real range", "the same reason", "phones and tablets" and sibling card "light + reflection probes" (:495), :534 "eight-bit textures only", :552 "an ordinary 8-bit texture + alpha", :554 "encoder + one shader multiply", :555 "half-float texel", :563 "not available here", :565 "the hardware understands none of it — it sees an ordinary texture and an alpha channel", :568 "when the hardware offers you real HDR storage, you take it". Borderline excluded: data/formula readouts ("brightness: {val}", texel readouts :393–397, :435/:444); number-start lines (:173, :346); continuation lines (:294, :461, :474, :539); single-word labels.

### Ep22 — BC6H (`ep22-bc6h`) — 44 defects (title-case 6, sentence-case 38, canonical 0)

All four TITLES/HEADERS are defective.

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:21 | A format built for HDR | A Format Built for HDR | title-case |
| panels.py:24 | Compression, or a trick | Compression, or a Trick | title-case |
| make_clips.py:156 | the same HDR texture, two very different prices | The same HDR texture, two very different prices | sentence-case |
| make_clips.py:412 | HDR lightmap | HDR Lightmap | title-case |
| make_clips.py:439 | no alpha channel | No alpha channel | sentence-case |

Remaining title-case: "How the block works" (panels.py:22), "Where BC6H lives" (panels.py:23), "HDR source texture" (make_clips.py:412). Remaining sentence-case (make_clips.py): :159 "half float", :192 "stored in 4x4 blocks", :197 "the difference is what those bits mean", :212 "linear values — a straight ramp, no curve", :221 "unsigned half", :222 "signed half", :248 "sixteen HDR pixels in 128 bits", :295 "one 4x4 block, magnified", :309 "endpoint A", :310 "endpoint B", :311 "endpoints + per-pixel indices", :319 "read a pixel: blend by its index", :334 "partitions: two regions, two gradients", :336 "a hard edge stays hard — no smearing", :339 "lossy — but the endpoints are half floats,", :348 "decode: texture unit, at sampling — free", :351 "filtering averages decoded, linear light", :364 "the standard compressed home for HDR data", :372 "environment map — sky, highlights, sun discs", :395 "sampled from every reflective surface", :407 "bandwidth saving matters as much as memory", :417 "linear light, compressed", :443 "alpha belongs to BC7 — the family's eight-bit member", :450 "you compress, you sample, you get light", :463 "the same problem — HDR data, limited bits", :473 "hardware decompresses at sampling", :474 "filtering averages decoded light", :475 "nothing in your shader", :476 "linear light from the start —", :479 "an ordinary eight-bit texture", :480 "multiplier parked in alpha", :481 "one multiply in your shader —", :504 "one is compression", :507 "the other is a trick", :513 "desktop and console — BC6H is there", :516 "eight-bit-only hardware — RGBM, the trick stays". Borderline excluded: number-start data lines (:194, :159–160, :401); continuation second lines (:341, :478, :482); Vulkan enum literals ("VK_FORMAT_BC6H_UFLOAT_BLOCK" / "VK_FORMAT_BC6H_SFLOAT_BLOCK"); range values are data.

### Ep23 — Light and Perception (`ep23-light-perception`) — 4 defects (title-case 3, sentence-case 1, canonical 0)

The 3 title defects are identical in panels.py TITLES and build_umbrella.py HEADERS (counted once each).

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:18 (recurs build_umbrella.py:121) | Rods — night vision | Rods — Night Vision | title-case |
| panels.py:19 (recurs build_umbrella.py:121) | Cones — daylight detail | Cones — Daylight Detail | title-case |
| panels.py:20 (recurs build_umbrella.py:121) | LMS — your input color space | LMS — Your Input Color Space | title-case |
| make_clips.py:185 | →  maps to  R G B | →  Maps to  R G B | sentence-case |

Borderline excluded: all-caps diagram headings with a lowercase qualifier after the dash/equals ("BLACK BODY — heating up", "VISIBLE BAND — zoomed") — the all-caps heading style; single-word spectrum labels "radio" / "infrared" / "ultraviolet" (make_clips.py:205) are single-word data labels.

### Ep24 — Optics and Lenses (`ep24-optics-lenses`) — 2 defects (title-case 1, sentence-case 1, canonical 0)

Only 2 defects exist; both are shown.

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:33 | Lenses bend light | Lenses Bend Light | title-case |
| make_clips.py:127 | your eye | Your eye | sentence-case |

Note: the landscape HEADERS version of the panels defect is "Optic and Lenses" (build_umbrella.py:276), which is clean — this defect is panels-only. Borderline excluded: formula headings ("LUMINANCE = luminous intensity / unit area", "EXPOSURE = time × aperture × scene luminance", "f-NUMBER = focal length ÷ entrance-pupil diameter") — lowercase terms after "=" are formula text, and "f-number" is the standard photographic spelling; make_clips.py:278 "or a mood / style" is the continuation line of :277; "nit" in "Luminance: cd/m² = nit" is a lowercase unit name.

### Ep25 — Display Fundamentals (`ep25-display-fundamentals`) — 3 defects (title-case 3, sentence-case 0, canonical 0)

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:12 (recurs build_umbrella.py:152) | TV / CRT tube | TV / CRT Tube | title-case |
| panels.py:12 | The pattern | The Pattern | title-case |
| build_umbrella.py:152 | The pattern: no free lunch | The Pattern: No Free Lunch | title-case |

make_clips.py is clean: every drawn diagram string there is either all-caps ("BRIGHTEST WHITE", "CATHODE RAY TUBE", "PHOSPHOR SCREEN", "LIGHT SOURCE") or a capital-first sentence.

### Ep26 — Projectors (`ep26-projectors`) — 7 defects (title-case 6, sentence-case 0, canonical 1)

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:32 | A projector throws light | A Projector Throws Light | title-case |
| build_umbrella.py:276 | How a projector makes color | How a Projector Makes Color | title-case |
| panels.py:36 (recurs build_umbrella.py:277) | Light sources | Light Sources | title-case |
| panels.py:37 (recurs build_umbrella.py:277) | White vs color brightness | White vs Color Brightness | title-case |
| build_umbrella.py:318 | RGB laser | RGB Laser | title-case |
| make_clips.py:249 | RGB laser → Rec.2020 | RGB laser → Rec. 2020 | canonical-form |

Remaining title-case defect: build_umbrella.py:317 "Laser-phosphor" → "Laser-Phosphor" (MID_TITLES). Borderline excluded: "Laser-phosphor ≈ DCI-P3" (make_clips.py:249) and "RGB laser flaw: speckle" (:262) are sentence-case chart labels and correct as such — "Laser-phosphor" is counted only for its MID_TITLES title use; "The spec-sheet trap" (make_clips.py:267) is a capital-first sentence-style heading and passes; fast_title.py's only string (EP_TITLE) is clean.

### Ep27 — Screens (`ep27-screens`) — 1 defect (title-case 1, sentence-case 0, canonical 0)

The cleanest episode in the series; the only defect:

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:18 | A grid of pixels — one family name | A Grid of Pixels — One Family Name | title-case |

(Panels-only: HEADERS in build_umbrella.py:184 use "Screens Technology" instead.) Borderline excluded: all-caps-led stack labels with lowercase qualifiers ("PICTURE STATE — crystals twist, light passes", "PLASMA (historic) — gas cells", "QUANTUM DOTS — blue in, pure red + green out") — the all-caps heading style; make_clips.py:169-170 "…but ~{n}% leaks → black is GREY" is a continuation of the "BLACK STATE — crystals closed…" stack label; "Spectrum: broad blue → narrow, pure peaks · wide gamut (DCI-P3)" (:262) is correct sentence case with canonical DCI-P3.

### Ep28 — Paint (`ep28-paint`) — 4 defects (title-case 4, sentence-case 0, canonical 0)

All four are in panels.py TITLES and recur verbatim as the landscape/portrait headers, because build_umbrella.py:273 sets `HEADERS = panels.TITLES` (counted once each).

| File:line | Current | Corrected | Category |
|---|---|---|---|
| panels.py:34 | Subtractive color | Subtractive Color | title-case |
| panels.py:35 | One layer of paint | One Layer of Paint | title-case |
| panels.py:36 | Mixing layers | Mixing Layers | title-case |
| panels.py:39 | Cyan, magenta, yellow, black | Cyan, Magenta, Yellow, Black | title-case |

Borderline excluded: make_clips.py:321 "from its components takes a more complex model:" is the second line of the two-line sentence headed :320; :317 "…and comes out green" is a leading-ellipsis continuation; "ADDITIVE: a screen emits light" / "SUBTRACTIVE: paint removes it" (:190-191) are all-caps-led with a sentence after the colon; "(key)" in "With the K (key) plate instead:" (:375) is a standard lowercase parenthetical gloss.

---

## Notes for the fix decision

- **Published Ep1–14 (251 defects):** any fix means editing the sources, rebuilding both cuts, and re-uploading — the same cost class as the Ep5 republish. The bulk is mechanical: TITLES lists (fix once in `panels.py`/`build_umbrella.py`) plus the lowercase-label idiom in Ep8/Ep9/Ep11/Ep13's `make_clips.py`.
- **Unpublished Ep20–28 (172 defects):** source fix + the already-planned rebuild only — no re-upload cost. Ep21/Ep20/Ep22 (151 of the 172) are the same lowercase-label idiom and can be swept mechanically in `make_clips.py` + TITLES.
- Two non-capitalization wrongs spotted in passing (not counted): Ep10 panels.py:77 says "Episode 14 · BT Standards" (wrong episode number), and Ep14 title_only.py:30 says "EPISODE 15" (wrong episode number; file may be stale). Ep3/Ep4 also carry retired `make_title()` EP_TITLE strings with a wrong episode name ("What is a Color Model? HSV" / "…LMS, Pantones, LUV, XYZ") — never drawn, but they would surface if that code path is revived.
