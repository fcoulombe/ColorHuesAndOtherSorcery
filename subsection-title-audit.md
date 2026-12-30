# Sub-section title audit — manuscript name vs on-screen title, all 17 episodes

*Read-only audit, Nov 27, 2026. No episode files were edited and nothing was rendered.
Question audited: when the narration reaches a manuscript sub-section, does on-screen
text show THAT SUB-SECTION'S NAME (owner ruling, Nov 27, 2026; Context.md visual
standard #4)? Manuscript sub-section lists are from `series-episode-map.md`,
cross-checked against each episode's `source.md` headings.*

Classes: **TITLED-OK** = a title is on screen at the beat start (or within ~2 s of the
sub-section's start, incl. a timed mid-beat title) and its text is the manuscript name
or a minor trim. **TITLED-WRONG** = a title appears at the right moment but the text is
not the manuscript name (planning label / joke / invented elaboration).
**UNTITLED** = no title when the narration reaches the sub-section (no header, or the
sub-section starts mid-beat with no timed title).

## Summary

| Ep | Folder | Sub-sections | TITLED-OK | TITLED-WRONG | UNTITLED | Verdict |
|----|--------|----|----|----|----|---------|
| 1 | ep1-intro | 3 | 3 | 0 | 0 | IN REWORK — being aligned by another worker |
| 2 | ep2-whats-a-color-model | 5 | 0 | 4 | 1 | ACTIVE REWORK — needs manuscript-name headers + 1 mid-beat title (CMYK) |
| 3 | ep3-hsv | 4 | 3 | 0 | 1 | ACTIVE REWORK — needs 1 mid-beat title (Lightness); dual title sources conflict |
| 4 | ep4-lms-pantone-xyz | 3 | 3 | 0 | 0 | Already aligned (headers); panels.py carries elaborated duplicates |
| 5 | ep5-color-space | 5 | 3 | 2 | 0 | Text-only fixes — portrait panel titles rename 2 sub-sections; landscape exact |
| 6 | ep6-dynamic-range | 2 | 2 | 0 | 0 | Already aligned in the current build |
| 7 | ep20-light-perception | 4 | 4 | 0 | 0 | Already aligned |
| 8 | ep9-bt-standards | 6 | 6 | 0 | 0 | Already aligned on names; timed cards for Rec.709/Rec.2100 land ~5–9 s late |
| 9 | ep21-optics-lenses | 6 | 6 | 0 | 0 | Already aligned |
| 10 | ep22-display-fundamentals | 4 | 4 | 0 | 0 | Already aligned (top level; detail lives in Ep11/Ep12) |
| 11 | ep23-projectors | 8 | 5 | 0 | 3 | Needs 3 mid-beat titles in beat 5 (LED, Laser-phosphor, RGB laser) |
| 12 | ep24-screens | 7 | 5 | 0 | 2 | Needs 2 mid-beat titles in beat 6 (Plasma, IPS/VA) |
| 13 | ep7-sdr | 3 | 3 | 0 | 0 | Already aligned |
| 14 | ep10-ycbcr | 5 | 4 | 1 | 0 | Text-only fix — opening sub-section (beats 1–2) carries invented titles |
| 15 | ep12-dci-p3 | 2 | 2 | 0 | 0 | Already aligned on the current build (stale build.py disagrees) |
| 16 | ep13-hdr | 9 | 5 | 1 | 3 | Needs mid-beat titles (ACES, HDR10+, Metadata) + a "Transfer" title decision |
| 17 | ep25-paint | 6 | 3 | 0 | 3 | Needs 3 mid-beat titles in beat 6 (Magenta, Yellow, Black) |
| **Total** | | **82** | **61** | **8** | **13** | |

**Fix scope:** 8 renames (text-only) and 13 missing titles. Every UNTITLED case is a
mid-beat start inside a survey beat — no episode except Ep1 (overlay chips) and Ep8
(in-clip cards) currently has any timed mid-beat title mechanism, so those 13 are the
real build work; the 8 WRONG cases are string changes.

## Cross-cutting findings

- **Dual title sources.** Several episodes carry two divergent title systems —
  `build_umbrella.py` HEADERS (overlaid at segment starts), `panels.py` TITLES
  (portrait panel frames), and in-clip headers in `make_clips.py`. Where they diverge
  (Ep3, Ep4, Ep5-portrait, Ep9/Ep11/Ep12 beat 1, Ep13 minor, Ep15's stale `build.py`),
  fixing only one list does not fix the episode. Classifications below follow the
  source each build actually draws, and flag the divergent one.
- **Combined headers.** Where one beat-start header names two sub-sections
  ("Rec.601 and Rec.709", "HDR10 / HDR10+", "Cyan, magenta, yellow, black"), only the
  FIRST-named sub-section is counted TITLED-OK — it is the one reached while the
  header is up. The later ones are UNTITLED unless a timed title exists.
- **Descriptor suffixes.** A title that keeps the manuscript name intact and appends
  an accurate descriptor ("Spectral Locus: the horseshoe", "BT.1886 — the SDR display
  curve", "H.273 / CICP — code points") is counted TITLED-OK, following the owner's
  existing Ep5 calibration. A title that REPLACES the name ("Gamut: the triangle" for
  "Color Gamut") is TITLED-WRONG.
- **Diagram labels are not titles.** Persistent chart/diagram row labels and
  highlight rings inside `make_clips.py` pages (Ep11 beat 5, Ep16, Ep17 beat 6) are
  present from frame 1 and are not timed to the sub-section's start; they are not
  counted as titles. If they were, Ep11's 3, Ep16's ACES/HDR10+ and Ep17's 3
  UNTITLED cases would flip — the pattern they suggest (a timed title card per
  survey item) is the natural fix.
- **Source/map discrepancies** are noted per episode (Ep6's heading is
  "Gamma/ITU-BT.1886" in source.md vs "Gamma Correction" in the map; Ep13's is
  "Transfer: Gamma" vs "sRGB transfer function"; Ep4's episode order reverses the
  source order; Ep17's IPS/VA-style splits, etc.).

---

## Episode 1 — ep1-intro — IN REWORK

**IN REWORK — being aligned by another worker.** Current state, noted briefly:
`overlays.py` on disk already carries the Nov 27, 2026 text pass — HEADERS use the
manuscript names verbatim for all three Intro-tab sub-sections: "Color" (beat 2),
"Real World Application" (beat 3), "The Dress: Perception" (beat 6). The remaining
beats carry plain content titles, as the standard allows: beat 1 opener
"It started with a question about sRGB", beats 4–5 continuing Real World Application
("Everyone thinks they understand color", "Everything reads color differently"),
beat 7 closer "How color actually works". Headers show 3.6 s; support chips carry key
terms at first spoken mention. On the current code: 3 sub-sections, 3 TITLED-OK,
0 TITLED-WRONG, 0 UNTITLED. Not deep-audited here.

---

## Episode 2 — ep2-whats-a-color-model — ACTIVE REWORK in progress

- Sub-sections: 5 | TITLED-OK: 0 | TITLED-WRONG: 4 | UNTITLED: 1
- Verdict: No manuscript sub-section gets an exact-name title; RGB and Color Depth get elaborated beat-start headers, Additive and Subtractive get only elaborated timed SUPPORT chips mid-beat, and CMYK gets no title at all when it starts mid-beat.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| RGB Color Model | Chapter 2 — "RGB: three primaries" (whole beat) | "RGB: three primaries" — beat start, 0.0–2.9 s, `overlays.py` HEADERS[1]; identical in `panels.py` TITLES[1] | TITLED-WRONG — invented elaboration | Contains "RGB" but never says "RGB Color Model"; ": three primaries" is an invented subtitle, not a minor trim. No source.md exists for Ep2 (see uncertainties). |
| Color Depth | Chapter 4 — "Color depth: which numbers are allowed" (whole beat; Chapters 5–6 continue it — see Extra beats) | "Color depth: allowed numbers" — beat start, 0.0–2.9 s, `overlays.py` HEADERS[3]; identical in `panels.py` TITLES[3] | TITLED-WRONG — invented elaboration | Head phrase matches, but ": allowed numbers" is an added elaboration, not the manuscript name alone. Narration does not name "color depth" until ~7.9 s into the beat, though the whole beat is dedicated to it. |
| (Additive color — unheaded in Doc) | Chapter 3 — "Many kinds of models" — **starts MID-BEAT** | No header at that point. Beat header is "Many kinds of models" (0.0–2.9 s, `overlays.py` HEADERS[2] / `panels.py` TITLES[2]). Only timed item: SUPPORT chip "ADDITIVE: start from black, add light" — anchored to "start from black", ~17.5–22.1 s, `overlays.py` SUPPORT[2] | TITLED-WRONG — invented elaboration | **Mid-beat start:** narration reaches "Some are additive" at ~16.2 s into the 44.478 s beat. The chip lands within ~1.3 s of that, so timing is right, but it is a support chip, not a header, and its text is an elaborated sentence, not "(Additive color)". If chips are not counted as titles, this becomes UNTITLED. |
| CMYK Color Model | Chapter 3 — "Many kinds of models" — **starts MID-BEAT** | None at its start. Nearest items: list chip "HSV · YCbCr · LMS · RGB · CMYK · …" at ~3.4–8.0 s (`overlays.py` SUPPORT[2]) and chip "SUBTRACTIVE: start from white, take light away" at ~23.4–28.0 s | UNTITLED | **Mid-beat start:** "That is C M Y K: cyan, magenta, yellow, and black, the printer's inks" begins at ~29.7 s into the beat — ~22 s after the list chip that merely mentions CMYK among five models, and after the Subtractive chip has ended. No title naming CMYK appears when narration reaches it. |
| Subtractive Color | Chapter 3 — "Many kinds of models" — **starts MID-BEAT** | No header at that point (beat header "Many kinds of models", 0.0–2.9 s). Only timed item: SUPPORT chip "SUBTRACTIVE: start from white, take light away" — anchored to "start from white", ~23.4–28.0 s, `overlays.py` SUPPORT[2] | TITLED-WRONG — invented elaboration | **Mid-beat start:** "Others are subtractive" begins at ~22.0 s into the beat; the chip lands ~1.4 s later, so timing is right, but it is a support chip whose text elaborates rather than showing "Subtractive Color". Interleaved with CMYK in the same passage. If chips are not counted as titles, this becomes UNTITLED. |

Extra beats: Chapter 1 — "A color model is math" (HEADERS[0] / TITLES[0]) — opener, maps to no listed sub-section; plain content title, acceptable. Chapter 5 — "Quantization: the staircase" (HEADERS[4]) — no listed sub-section named Quantization; appears to continue Color Depth; plain content title, acceptable. Chapter 6 — "Banding: when steps show" (HEADERS[5]) — banding demonstration + recap; plain content title, acceptable. Chapter 3 additionally name-checks HSV, YCbCr and LMS, none of which are Ep2 manuscript sub-sections.
Mapping uncertainties: Ep2 has NO source.md — the manuscript list, order and the "(Additive color — unheaded)" status could not be cross-checked against ## headings; mapping relies on the series-map list + script.md. Whether Chapters 5 (Quantization) and 6 (Banding) sit inside the manuscript's "Color Depth" sub-section or are unheaded continuations cannot be verified without source.md. Whether `overlays.py` SUPPORT chips count as "titles" is the swing factor for Additive/Subtractive.

---

## Episode 3 — ep3-hsv — ACTIVE REWORK in progress

- Sub-sections: 4 | TITLED-OK: 3 | TITLED-WRONG: 0 | UNTITLED: 1
- Verdict: Landscape in-clip headers use the exact manuscript names for HSV/HSL, Hue and Saturation, but Lightness starts mid-beat in Beat 4 with no timed title — and panels.py carries a second, conflicting set of elaborated titles.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| HSV / HSL | Beat 1 — "Why reshape RGB" | "HSV / HSL" — beat start, 0–3.2 s in-clip header, `make_clips.py` render(1). Conflicting: "Why reshape RGB?" in `panels.py` TITLES[0] | TITLED-OK | Exact manuscript name in the file the current build uses for the topic header (build_umbrella.py: "the beat's topic header is inside the animated clip itself"; panels.py used for caption timing). source.md ## heading is exactly "HSV / HSL". The panels.py variant, if it ever reached screen, would be TITLED-WRONG (invented question). |
| What is a Hue | Beat 2 — "Hue: the angle" (whole beat) | "What is a Hue" — beat start, 0–3.2 s in-clip header, `make_clips.py` render(2). Conflicting: "Hue: the angle" in `panels.py` TITLES[1] | TITLED-OK | Verbatim manuscript heading (source.md ## "What is a Hue"). Panels variant is an invented elaboration. **Correction (Nov 28, 2026):** at the owner's direction, the manuscript heading was amended to "What is a Hue?" so it matches its sibling headings ("What is Saturation?", "What is Lightness?"); source.md, panels.py TITLES[1] and the make_clips.py render(2) argument were updated to the corrected form. The quotations in this row preserve the pre-correction state as audited. |
| What is Saturation? | Beat 3 — "Saturation: purity" (whole beat) | "What is Saturation?" — beat start, 0–3.2 s in-clip header, `make_clips.py` render(3). Conflicting: "Saturation: purity" in `panels.py` TITLES[2] | TITLED-OK | Verbatim manuscript heading, including the question mark (source.md ## "What is Saturation?"). Panels variant is an invented elaboration. |
| What is Lightness? | Beat 4 — "Value vs Lightness" — **starts MID-BEAT** | "What is Lightness?" — but only at beat start, 0–3.2 s in-clip header, `make_clips.py` render(4); no timed title later in the beat. Conflicting: "Value vs Lightness" in `panels.py` TITLES[3] | UNTITLED | **Mid-beat start:** Beat 4 opens on Value ("H S V calls it value…"); Lightness is first named ~one-third through the beat (~11 s in) — long after the exact-name header has faded at 3.2 s. Text is right, timing is not. Value itself has no manuscript sub-section. |

Extra beats: Beat 5 — in-clip header "HSV / HSL Geometries" (`make_clips.py` render(5)); panels variant "Two geometries" (TITLES[4]) — geometry comparison, no new sub-section; plain content title, acceptable. Beat 6 — in-clip header "HSV — the same colors, human coordinates" (render(6)); panels variant "Recap: human coordinates" (TITLES[5]) — recap; the make_clips version is a plain content title (acceptable), while the panels version's "Recap:" prefix is a planning/structure label (not acceptable) if that variant is used.
Mapping uncertainties: Dual title sources conflict on every beat — `make_clips.py` in-clip headers (exact manuscript names) vs `panels.py` TITLES (elaborated). Classification follows build_umbrella.py/build.py, which place the topic header inside the clip and use panels.py for captions; panels.py is still imported on every build and its frames exist in panels/, so if any portrait path still displays a panel frame, Beats 1–3 would flip to TITLED-WRONG. source.md ## headings match the map list exactly, in order.

---

## Episode 4 — ep4-lms-pantone-xyz

- Sub-sections: 3 | TITLED-OK: 3 | TITLED-WRONG: 0 | UNTITLED: 0
- Verdict: All three manuscript sub-sections get exact-name headers at their beat starts in build.py/build_umbrella.py; the only issues are a reordered episode (source order is Pantone → XYZ → LMS), elaborated duplicate titles in panels.py, and LUV having no sub-section or title despite being in the episode title.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| Pantone | Beat 5 — "Pantone: the physical library" (whole beat) | "Pantone" — beat start, 0–~2.9 s, `build.py` and `build_umbrella.py` HEADERS[4], rendered to headers/header-{landscape,portrait}-beat5.png. Variant: "Pantone: the physical library" in `panels.py` TITLES[4] | TITLED-OK | Exact manuscript name in the segment-start header actually overlaid by the builds. source.md ## heading is exactly "Pantone". Order discrepancy: Pantone is first in source.md but last of the three in the episode. Panels variant is an invented elaboration. |
| CIE 1931 XYZ | Beat 3 — "CIE 1931 XYZ: the standard observer" (starts it); Beat 4 continues it | "CIE 1931 XYZ" — beat start, 0–~2.9 s, `build.py` / `build_umbrella.py` HEADERS[2]. Variant: "CIE 1931 XYZ: the standard observer" in `panels.py` TITLES[2] | TITLED-OK | Exact manuscript name (source.md ## "CIE 1931 XYZ"). Beat 4 starts no new sub-section: its header is "Mixing in XYZ — and its flaw" (build HEADERS[3]) / "Mixing on a line — and the flaw" (panels TITLES[3]). LUV is first mentioned mid-Beat 4 ("later models, C I E L U V and C I E L A B…") — LUV is named in the episode title but has NO manuscript sub-section, so it is not classified; no title names LUV at that point. |
| LMS | Beat 1 — "LMS: a model built from the eye itself" (starts it); Beat 2 continues it | "LMS" — beat start, 0–~2.9 s, `build.py` / `build_umbrella.py` HEADERS[0]. Variant: "LMS: the eye itself" in `panels.py` TITLES[0] | TITLED-OK | Exact manuscript name (source.md ## "LMS"). Beat 2 starts no new sub-section: its header is "LMS at work — chromatic adaptation" (build HEADERS[1]) / "LMS at work" (panels TITLES[1]). Order discrepancy: LMS is last in source.md but first in the episode. |

Extra beats: Beat 2 — "LMS at work — chromatic adaptation" (build HEADERS[1]) — continuation of LMS; plain content title, acceptable. Beat 4 — "Mixing in XYZ — and its flaw" (build HEADERS[3]) — continuation of CIE 1931 XYZ, also where LUV is mentioned; plain content title, acceptable. Beat 6 — "Eye, math, and ink" (build HEADERS[5]) — recap; plain content title, acceptable; its panels variant "Recap: eye, math, ink" (TITLES[5]) carries a "Recap:" planning/structure prefix (not acceptable) if that variant is used.
Mapping uncertainties: Dual title sources conflict — build HEADERS (exact names) vs panels.py TITLES (elaborated, on portrait panel frames). Classification follows the build HEADERS; if a portrait path still shows the panel frame persistently, all three sub-sections would also carry an elaborated title and would need re-classifying as TITLED-WRONG on that path. Heading text in source.md matches the map list exactly for all three; only the order differs (source: Pantone, CIE 1931 XYZ, LMS; episode: LMS, CIE 1931 XYZ, Pantone).

---

## Episode 5 — ep5-color-space

- Sub-sections: 5 | TITLED-OK: 3 | TITLED-WRONG: 2 | UNTITLED: 0
- Verdict: Landscape is fully compliant; the portrait panel titles rename 2 of 5 sub-sections with invented elaborations — the episode passes or fails depending on format.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| Color Gamut | Beat 2 | Landscape: "Color Gamut" — beat start, 0–3.2 s in-clip header, `make_clips.py` render(2). Portrait: "Gamut: the triangle" — persistent panel-frame title, whole beat, `panels.py` TITLES[1] | TITLED-WRONG | Subtype: invented elaboration (portrait only). "Color" dropped and descriptor appended. Landscape is exact. source.md ## heading is "Color Gamut" — no discrepancy. |
| Spectral Locus | Beat 3 | Landscape: "Spectral Locus" — beat start, 0–3.2 s, `make_clips.py` render(3). Portrait: "Spectral locus: the horseshoe" — persistent, `panels.py` TITLES[2] | TITLED-OK | Portrait appends an accurate descriptor to the intact name — near/exact. |
| Primary Colors | Beat 4 | Landscape: "Primary Colors" — beat start, 0–3.2 s, `make_clips.py` render(4). Portrait: "Primaries: Adobe RGB is bigger" — persistent, `panels.py` TITLES[3] | TITLED-WRONG | Subtype: invented elaboration (portrait only). Manuscript name "Primary Colors" is replaced, not trimmed. Landscape is exact. |
| White Points | Beat 6 | Landscape: "White Points" — beat start, 0–3.2 s, `make_clips.py` render(6). Portrait: "White points: white is a definition" — persistent, `panels.py` TITLES[5] | TITLED-OK | Portrait keeps the name intact (case only) plus an accurate suffix drawn from the narration — near, same pattern as Spectral Locus. |
| Transfer Function | Beat 7 | Landscape: "Transfer Function" — beat start, 0–3.2 s, `make_clips.py` render(7). Portrait: "Transfer function" — persistent, `panels.py` TITLES[6] | TITLED-OK | Exact in both formats (case only in portrait). |

Extra beats: Beat 1 (opener, covers the unheaded color-space definition preceding "Color Gamut" in source.md) — landscape "What is a Color Space?" (`make_clips.py` render(1)), portrait "Model vs space" (TITLES[0]): plain content titles, acceptable, though the two formats disagree with each other. Beat 5 "Remapping is geometry" (landscape "Remapping Is Geometry", `make_beat5_diagram.py`; portrait TITLES[4]) — no manuscript sub-section covers remapping; a bridge elaborating Color Gamut. Plain content title, acceptable.
Mapping uncertainties: (1) Which format the owner judges — if portrait is authoritative (it is the format linked in chat per series convention), the tally stands; judged on landscape alone this episode would be 5/5 TITLED-OK. (2) `build.py` is stale (NBEATS=6) vs `build_umbrella.py` (NBEATS=7); audit used build_umbrella.py + current clips as current.

---

## Episode 6 — ep6-dynamic-range

- Sub-sections: 2 | TITLED-OK: 2 | TITLED-WRONG: 0 | UNTITLED: 0
- Verdict: Both manuscript sub-sections are titled exactly at their beat starts in the current build — but only because `build_umbrella.py` HEADERS supersede a divergent, non-compliant `panels.py` TITLES list.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| Gamma Correction | Starts Beat 3; spans Beats 3–5 (Beat 4 = why gamma works, Beat 5 = BT.1886, both inside the source section) | "Gamma Correction" — Beat 3 start, header overlay 0–2.9 s, `build_umbrella.py` HEADERS[2], rendered to `headers/` for both formats | TITLED-OK | Exact manuscript name per the series map. DISCREPANCY vs map: source.md ## heading is verbatim "Gamma/ITU-BT.1886", not "Gamma Correction" — "Gamma correction" is the body's term. |
| Tone mapping | Starts Beat 6; spans Beats 6–7 (Beat 7 toe/shoulder = filmic-curve anatomy within tone mapping) | "Tone Mapping" — Beat 6 start, header overlay 0–2.9 s, `build_umbrella.py` HEADERS[5] | TITLED-OK | Case-only difference from manuscript "Tone mapping". No mid-beat start: Beat 6 narration opens with "Tone mapping is the modern, smarter squeeze." Note: source.md does carry a "## Tone mapping" heading, despite the map's "unheaded" note. |

Extra beats: Beat 1 "Dynamic Range" (HEADERS[0]) and Beat 2 "Dynamic Range Compression" (HEADERS[1]) — cover the Dynamic Range material heading the episode in source.md (unheaded section before "Gamma/ITU-BT.1886"); plain content titles, acceptable. Continuation beats inside sub-sections, also plain content titles, acceptable: Beat 4 "Why Gamma Works" (HEADERS[3]), Beat 5 "ITU-R BT.1886" (HEADERS[4]), Beat 7 "The Toe and the Shoulder" (HEADERS[6]).
Mapping uncertainties: (1) `panels.py` TITLES diverge from the on-screen HEADERS — "Gamma: a deliberate bend" (Beat 3), "Why gamma works: your eyes" (Beat 4), "BT.1886: gamma as transfer function" (Beat 5), "The toe and the shoulder" (Beat 7). Per build_umbrella.py's docstring panels.py "now serves captions only" and its panel PNGs are not composited, so these were NOT counted as on-screen; if any older portrait render still composites them, Beat 3's "Gamma: a deliberate bend" would be TITLED-WRONG (invented elaboration). (2) `build.py` HEADERS is a stale 6-item version (no Beat 7 header). Audit used build_umbrella.py (7 headers) as current.

---

## Episode 7 — ep20-light-perception

- Sub-sections: 4 | TITLED-OK: 4 | TITLED-WRONG: 0 | UNTITLED: 0
- Verdict: Fully compliant — every sub-section is titled with its exact manuscript name at its beat start, in one consistent title system.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| The Human Visual System | Starts Beat 1; spans Beats 1–4 (rods, cones, LMS are all inside this section in source.md) | "The Human Visual System" — Beat 1 start, header overlay 0–2.9 s, `build_umbrella.py` HEADERS[0] = `build.py` HEADERS[0] = `panels.py` TITLES[0] | TITLED-OK | Exact. source.md ## heading identical — no discrepancy. |
| Light | Beat 5 | "Light" — Beat 5 start, header overlay 0–2.9 s, `build_umbrella.py` HEADERS[4] = `panels.py` TITLES[4] | TITLED-OK | Exact. Beat 5 narration opens on the sub-section ("So what is the light itself?"). |
| Color Temperature | Beat 6 | "Color Temperature" — Beat 6 start, header overlay 0–2.9 s, `build_umbrella.py` HEADERS[5] = `panels.py` TITLES[5] | TITLED-OK | Exact. |
| Contrast | Beat 7 | "Contrast" — Beat 7 start, header overlay 0–2.9 s, `build_umbrella.py` HEADERS[6] = `panels.py` TITLES[6] | TITLED-OK | Exact. Beat 7 narration opens "Finally, contrast: …". |

Extra beats: Beats 2–4 are continuations inside "The Human Visual System" (no new sub-section starts): Beat 2 "Rods — night vision", Beat 3 "Cones — daylight detail", Beat 4 "LMS — your input color space" (HEADERS[1–3] = TITLES[1–3]) — plain content titles, acceptable; none is planning language.
Mapping uncertainties: None on titles. In-clip text in make_clips.py (e.g. "THE ELECTROMAGNETIC SPECTRUM", "BLACK BODY — heating up") is diagram labelling, not beat titles.

---

## Episode 8 — ep9-bt-standards

- Sub-sections: 6 | TITLED-OK: 6 | TITLED-WRONG: 0 | UNTITLED: 0
- Verdict: Compliant on names — the combined beats are rescued by combined beat-start headers plus timed in-clip cards — but the timed cards for the second-named standard in Beats 3 and 4 land noticeably after the narration reaches it.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| Rec.601 | Beat 3 (combined Rec.601+709) — starts MID-BEAT: narration spends its first ~26–30% on the "whole package" intro before "Rec. six oh one, from nineteen eighty-two" | "Rec.601 and Rec.709" — beat start, header overlay 0–2.9 s, `panels.py` TITLES[2] via `build_umbrella.py` HEADERS; plus timed in-clip card "Rec.601 — 1982" sliding in at u≥0.30 of the beat (details at u≥0.44), `make_clips.py` b3n | TITLED-OK | Combined header names it before it starts; the timed card lands within ~2 s of where the narration reaches Rec.601. Source heading is the fuller "ITU-R BT Recommendation 601 (Rec.601/BT.601)" — series-map name is a minor trim of it. |
| Rec.709 | Beat 3 — starts MID-BEAT at ~44% of the narration by word share | "Rec.601 and Rec.709" — beat start, 0–2.9 s, `panels.py` TITLES[2]; plus timed in-clip card "Rec.709 — 1990s" sliding in at u≥0.58 (details at u≥0.74), `make_clips.py` b3n | TITLED-OK | Saved by the combined beat-start header. Caveat: the timed card itself is late — u 0.58 vs narration reaching Rec.709 at ~0.44, roughly 7–9 s into the 709 passage on a ~60 s beat. If the owner requires a title at the moment of the mid-beat start (not just at beat start), this one is effectively late-titled. |
| Rec.2020 | Beat 4 (combined Rec.2020+2100) — starts at beat start | "Rec.2020 and Rec.2100" — beat start, 0–2.9 s, `panels.py` TITLES[3]; plus timed in-clip card "Rec.2020 — 2012" at u≥0.05, `make_clips.py` b4n | TITLED-OK | Exact name, doubly titled (header + near-immediate card). |
| Rec.2100 | Beat 4 — starts MID-BEAT at ~50% of the narration by word share | "Rec.2020 and Rec.2100" — beat start, 0–2.9 s, `panels.py` TITLES[3]; plus timed in-clip card "Rec.2100 — 2016" sliding in at u≥0.58 (details at u≥0.72), `make_clips.py` b4n | TITLED-OK | Same pattern as Rec.709: combined header satisfies the beat-start rule; the timed card lags the narration start by ~8% of the beat (~4–5 s). |
| BT.1886/Gamma | Beat 5 (alone, per the Nov 26–27 restructure) | "BT.1886 — the SDR display curve" — beat start, 0–2.9 s, `panels.py` TITLES[4] via `build_umbrella.py` HEADERS | TITLED-OK | Near: core name "BT.1886" verbatim at beat start with an accurate descriptor suffix (same pattern as Ep5's accepted "Spectral locus: the horseshoe"); the "/Gamma" element is not in the title, though the beat's narration is explicitly the gamma-2.4 curve. Source heading: "ITU-R BT.1886 / Gamma". Borderline — if suffixes are disallowed, this drops to TITLED-WRONG. |
| H.273/CICP | Beat 6 (alone) | "H.273 / CICP — code points" — beat start, 0–2.9 s, `panels.py` TITLES[5] via `build_umbrella.py` HEADERS | TITLED-OK | Near: name intact (spacing only vs manuscript "H.273/CICP") plus accurate suffix. Source heading: "ITU-T H.273 / CICP". |

Extra beats: Beat 1 "ITU-R Recommendations" (TITLES[0]) — opener covering the unheaded ITU-R intro material in source.md; plain content title, acceptable. Beat 2 "One picture: the triangle" (TITLES[1]) — bridge covering the primaries/white-point table material in source.md; plain content title, acceptable. Note `headers/` still contains stale beat7 header PNGs from before the 7→6 beat restructure; no current build references a beat 7.
Mapping uncertainties: (1) The Rec.709 / Rec.2100 calls rest on the rule as written — a title at beat start counts — because the combined headers name both standards up front; under a stricter "title when the narration reaches it" reading, both would be late by ~5–9 s via their timed cards. (2) The BT.1886/Gamma suffix call. (3) Mid-beat start fractions are estimated from narration word share, not measured audio timestamps; card timings (u thresholds) are exact from make_clips.py.

---

## Episode 9 — ep21-optics-lenses

- Sub-sections: 6 | TITLED-OK: 6 | TITLED-WRONG: 0 | UNTITLED: 0
- Verdict: Clean 1-beat-per-sub-section mapping; every sub-section gets its manuscript name as the beat-start header.

Method note (also Ep10–Ep12): the authoritative on-screen headers are the HEADERS lists in `build_umbrella.py` (identical in `build.py`), which regenerate `headers/header-{landscape,portrait}-beatN.png` and are overlaid 0–2.9 s at each segment start; `panels.py` TITLES are a separate, sometimes divergent list and are flagged wherever they disagree.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| Luminance | Beat 2 — "Luminance" | "Luminance" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS / `headers/`; also `panels.py` TITLES | TITLED-OK | Exact manuscript name. In-clip reinforcement in make_clips.py: "LUMINANCE = luminous intensity / unit area". No discrepancy vs source.md ## Luminance. |
| Candela | Beat 3 — "Candela" | "Candela" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES | TITLED-OK | Exact. In-clip: "CANDELA (cd) — SI unit of luminous intensity". |
| Exposure | Beat 4 — "Exposure" | "Exposure" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES | TITLED-OK | Exact. In-clip: "EXPOSURE = time × aperture × scene luminance". |
| F-Number | Beat 5 — "F-number" | "F-Number" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES | TITLED-OK | Exact, incl. capitalisation matching source.md ## F-Number. In-clip: "f-NUMBER = focal length ÷ entrance-pupil diameter". |
| Exposure Range | Beat 6 — "Exposure range" | "Exposure Range" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES | TITLED-OK | No body text in Doc — link only in source.md; narration does cover it, grounded in the linked Wikipedia article per script.md header / manifest note. In-clip: "EXPOSURE RANGE — stops = log₂ (contrast ratio)". |
| White Balance | Beat 7 — "White balance" | "White Balance" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES | TITLED-OK | Exact. In-clip: "WHITE BALANCE — interpreting the light". |

Extra beats: Beat 1 — "Lenses bend light" (script heading) is the opener, covering the un-headed lens intro text in source.md (no manuscript sub-section). Current on-screen title: "Optic and Lenses" at beat start, 0–2.9 s, `build_umbrella.py` HEADERS — a plain content/episode title, acceptable, not planning language. Discrepancy inside the episode's own files: `panels.py` TITLES[0] is "Lenses bend light", which is NOT what the generated headers show.
Mapping uncertainties: none. source.md ## headings match the series-map list exactly and in order.

---

## Episode 10 — ep22-display-fundamentals

- Sub-sections: 4 | TITLED-OK: 4 | TITLED-WRONG: 0 | UNTITLED: 0
- Verdict: All four top-level sub-sections are titled exactly at their beat starts; the only problems are structural — the source imports Ep11/Ep12 detail that this episode's narration only previews.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| Contrast Ratio | Beat 1 — "Contrast Ratio" | "Contrast Ratio" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS / `headers/`; also `panels.py` TITLES | TITLED-OK | Exact. Narration reaches it after a short opener preamble inside the same beat, still under the beat-start header. |
| TV/CRT tube | Beat 2 — "TV / CRT tube" | "TV / CRT tube" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES | TITLED-OK | Exact manuscript name as given in the series map. Discrepancy: source.md has no standalone heading for it — it sits under the combined ## TV / CRT tube vs Projector vs Screens. |
| Projectors | Beat 3 — "Projectors" | "Projectors" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES | TITLED-OK | Exact for the top-level sub-section. Narration is an overview only (names the two jobs generically, defers detail to Ep11). No individual chip/light-source names are narrated or titled in this beat. |
| Screens | Beat 4 — "Screens" | "Screens" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES | TITLED-OK | Exact for the top-level sub-section. Narration is an overview only (LCD family vs emissive family) and defers detail to Ep12; no individual screen technologies are narrated or titled in this beat. |

Extra beats: Beat 5 — "The pattern: no free lunch" maps to no manuscript sub-section; it is a recap/bridge. Current on-screen title: "The pattern: no free lunch" at beat start, 0–2.9 s, `build_umbrella.py` HEADERS — plain content title, acceptable. Note: `panels.py` TITLES truncates it to "The pattern", which is not what the generated headers show.
Mapping uncertainties: (1) source.md structure differs from the series-map list: headings are ## Contrast Ratio, ## TV / CRT tube vs Projector vs Screens (combined umbrella), ## Projectors (imported from the Doc's Episode 11 section) with ### By imaging chip / ### By light source, and ## Screens (imported from Episode 12); the individual technologies appear as plain text lines, not headings. (2) The Screens import ends with bare plain lines "IPS" / "VA" with no body text, and Beat 4's narration never mentions IPS or VA. Counted here as part of the Ep12 material, not as Ep10 sub-sections; if counted for Ep10 they would be UNTITLED — not covered in narration.

---

## Episode 11 — ep23-projectors

- Sub-sections: 8 | TITLED-OK: 5 | TITLED-WRONG: 0 | UNTITLED: 3
- Verdict: Chip beats are perfectly titled; the single light-source survey beat (Beat 5) leaves LED, Laser-phosphor and RGB laser with no title when their narration starts.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| DLP | Beat 2 — "DLP: millions of mirrors" | "DLP" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS / `headers/`; also `panels.py` TITLES | TITLED-OK | Minor trim only: source.md heading is ### DLP (Digital Light Processing); the expansion is not shown, the name is. |
| 3LCD/LCD | Beat 3 — "3LCD: three panels, one prism" | "3LCD" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES | TITLED-OK | Minor trim: drops "/ LCD" from source.md ### 3LCD / LCD; core name exact. |
| LCoS | Beat 4 — "LCoS: the home-cinema pick" | "LCoS" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES | TITLED-OK | Minor trim only: source.md heading is ### LCoS (Liquid Crystal on Silicon); expansion not shown. |
| UHP lamp | Beat 5 — "Light sources: lamp, LED, laser" (starts at beat start) | Header: "Light sources" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; in-clip title: "UHP lamp — ageing over its life" — from frame 1, throughout the beat, `make_clips.py` b5 | TITLED-OK | Beat 5 is a survey beat covering all four light sources in successive sentences; UHP is the first, so it starts at the beat start. The generic header alone would be wrong, but the in-clip top title names "UHP lamp" verbatim at that moment. |
| LED | Beat 5 — starts MID-BEAT, 2nd sentence | No title at that moment. Only title at beat start is "Light sources" (generic group header, `build_umbrella.py` HEADERS). "LED" appears only as a persistent gamut-bar row label — rows ("UHP lamp", …), ("LED", …), ("Laser-phosphor ≈ DCI-P3", …), ("RGB laser → Rec.2020", …) all drawn from frame 1 in `make_clips.py` b5 | UNTITLED | Sub-section starts mid-beat with no timed mid-beat title. A chart row label visible from frame 1 is a diagram label, not a title timed to (~2 s of) the LED sentence. |
| Laser-phosphor | Beat 5 — starts MID-BEAT, 3rd sentence | No title at that moment; beat-start header is only "Light sources". "Laser-phosphor ≈ DCI-P3" appears only as a persistent gamut-bar row label from frame 1, `make_clips.py` b5 (a highlight ring moves to that row during its sentence, but no title appears) | UNTITLED | Sub-section starts mid-beat with no timed mid-beat title. |
| RGB laser | Beat 5 — starts MID-BEAT, 4th sentence | No title at that moment; beat-start header is only "Light sources". "RGB laser → Rec.2020" appears only as a persistent gamut-bar row label from frame 1, plus the persistent line "RGB laser flaw: speckle", `make_clips.py` b5 | UNTITLED | Sub-section starts mid-beat with no timed mid-beat title. Source name is ### RGB laser / pure laser; neither form is titled. |
| RGBW / white-vs-color brightness (note) | Beat 6 — "White brightness is not color brightness" | "White vs color brightness" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES. In-clip: "RGBW wheel: white segment" and closing "White brightness ≠ color brightness", from frame 1, `make_clips.py` b6 | TITLED-OK | This is a "Note:" in source.md, not a heading. Minor trim: header drops "RGBW", but the white-vs-color concept is the beat's opening sentence, and "RGBW" is named in the in-clip wheel label. The RGBW specifics arrive mid-beat with no separate timed title. |

Extra beats: Beat 1 — "A projector throws light" (script heading) maps to no manuscript sub-section; it is an opener introducing the two group headings (## By imaging chip / ## By light source in source.md). Current on-screen title: "How a projector makes color" at beat start, 0–2.9 s, `build_umbrella.py` HEADERS — plain content title, acceptable. Discrepancy: `panels.py` TITLES[0] is "A projector throws light", which is not what the generated headers show.
Mapping uncertainties: (1) The two group headings in source.md (## By imaging chip — how the picture is made, ## By light source — where the color comes from) are not in the supplied sub-section list and are not counted; Beat 5's header "Light sources" is a trimmed echo of the second group heading. (2) Whether the persistent gamut-bar row labels in Beat 5 should count as "titles" is a judgement call — classified here as diagram labels, not titles, because they all appear at frame 1 rather than when each sub-section's narration begins.

---

## Episode 12 — ep24-screens

- Sub-sections: 7 | TITLED-OK: 5 | TITLED-WRONG: 0 | UNTITLED: 2
- Verdict: Beats 2–5 are titled 1:1; the closing survey beat (Beat 6) packs MicroLED, Plasma and IPS/VA into one beat, and only MicroLED gets a title at its start.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| LCD/LED-LCD | Beat 2 — "LCD / LED-LCD" | "LCD" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS / `headers/`; also `panels.py` TITLES | TITLED-OK | Minor trim: drops "/ LED-LCD" from source.md ## LCD / LED-LCD. Narration frames it as "the classic LCD, sold as an LED TV", so the dropped half is covered in speech, not on screen. In-clip diagram labels only (make_clips.py b2). |
| Mini-LED | Beat 3 — "Mini LED" | "Mini LED" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES | TITLED-OK | Punctuation-only difference from manuscript "Mini-LED" (hyphen dropped). In-clip: "LOCAL DIMMING — zones follow the picture". |
| QLED | Beat 4 — "QLED" | "QLED" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES | TITLED-OK | Exact. In-clip: "QUANTUM DOTS — blue in, pure red + green out". |
| OLED | Beat 5 — "OLED" | "OLED" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES | TITLED-OK | Exact. |
| MicroLED | Beat 6 — "MicroLED, plasma, and the recap" (starts at beat start) | "MicroLED + Plasma" — beat start, 0–2.9 s, `build_umbrella.py` HEADERS; also `panels.py` TITLES. In-clip panel heading: "MicroLED — inorganic LED per pixel" (landscape) / "MicroLED — LED per subpixel" (portrait), from frame 1, `make_clips.py` b6 | TITLED-OK | MicroLED is the first topic in the survey beat, so the combined beat-start header names it at its start. The header is combined/anticipatory for Plasma — see next row. |
| Plasma (historic) | Beat 6 — starts MID-BEAT, 3rd sentence ("Before all of these came plasma…") | No title at that moment. The only header is the combined "MicroLED + Plasma" at beat start, 0–2.9 s — shown ~half a beat before the plasma narration begins. In-clip panel heading "PLASMA (historic) — gas cells" is drawn from frame 1 for the whole beat, `make_clips.py` b6 | UNTITLED | Sub-section starts mid-beat with no timed mid-beat title; the combined header and the split-screen panel heading both anticipate it from frame 1 rather than appearing within ~2 s of when narration reaches plasma. source.md heading is ## Plasma (historic). |
| IPS/VA | Beat 6 — starts MID-BEAT, near the end, final topic sentence | No title at that moment; beat-start header is only "MicroLED + Plasma". Only on-screen trace: footer line "LCD panel variants exist too: IPS · VA" drawn from frame 1 in the recap strip, `make_clips.py` b6 | UNTITLED | No body text in Doc — bare headings in source.md (## IPS, ## VA, "(Bare headings in the Doc — no body text.)"), a discrepancy vs the series map, which lists them as a single "IPS/VA" entry. Narration reaches them only as a single recap line; a persistent footer label is not a title. Counted here as one entry, as mapped. |

Extra beats: Beat 1 — "A grid of pixels, and a family name" (script heading) maps to no manuscript sub-section; it covers the un-headed Screens preamble in source.md. Current on-screen title: "Screens Technology" at beat start, 0–2.9 s, `build_umbrella.py` HEADERS — plain content/episode title, acceptable. Discrepancy: `panels.py` TITLES[0] is "A grid of pixels — one family name", which is not what the generated headers show.
Mapping uncertainties: (1) "IPS/VA" is one entry in the supplied list but two separate bare headings (## IPS, ## VA) in source.md; if counted separately, both are UNTITLED and the totals become Sub-sections: 8, UNTITLED: 3. (2) Plasma's classification turns on timing strictness: a combined header naming it exists, but at the wrong moment (beat start, for the previous sub-section); if anticipatory combined headers counted as titled, Plasma would move to TITLED-OK.

---

## Episode 13 — ep7-sdr

- Sub-sections: 3 | TITLED-OK: 3 | TITLED-WRONG: 0 | UNTITLED: 0
- Verdict: All three mapped sub-sections are titled at their beat starts, but the source headings do not match the series map (see notes) and Beat 2 is an extra beat with no mapped sub-section.

Method note (also Ep14–Ep17): all five episodes draw beat titles the same way — one header per beat from `build_umbrella.py` HEADERS (mirrored in `panels.py` TITLES; Ep17's build uses panels.TITLES directly), faded in at beat start and out at 2.6 s (~2.9 s total). No episode has an overlays.py, and no build has a timed mid-beat header mechanism — the only mid-beat text is diagram labels/highlight rings inside make_clips.py.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| SDR | Beat 1 — "Standard Dynamic Range" | "Standard Dynamic Range" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES) | TITLED-OK | Header is the spelled-out form of "SDR"; the source text itself gives "Standard-dynamic-range video (SDR video)". Discrepancy: source.md has no "## SDR" heading — the SDR material is the unheaded intro paragraph before "## sRGB". |
| sRGB | Beat 3 — "sRGB" | "sRGB" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES) | TITLED-OK | Exact match to source.md ## sRGB. Note the beat order: sRGB is Beat 3, after the extra Gamma beat. |
| sRGB transfer function | Beat 4 — "The sRGB Transfer Function" | "sRGB Transfer Function" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS; `panels.py` TITLES variant: "The sRGB Transfer Function" | TITLED-OK | Minor article difference between the two files; the drawn header is the build version. Discrepancy: the source.md heading for this body text is actually "## Transfer: Gamma", not "sRGB transfer function" — the body under it is the sRGB transfer-function text the beat paraphrases. |

Extra beats: Beat 2 — "Gamma" (beat start, `build_umbrella.py` HEADERS) — maps to no mapped sub-section; it covers SDR's gamma EOTF / BT.1886 (from the SDR intro) and corresponds in part to the source's "## Transfer: Gamma" heading. "Gamma" is a plain content title, acceptable. Also in source.md: "## sRGB / Rec601 / Rec709" is an empty heading (no body) that appears in neither the series map nor the episode — no narration covers it and no title exists; if it were counted it would be UNTITLED / not covered.
Mapping uncertainties: Whether "Transfer: Gamma" should be counted as its own sub-section (covered jointly by Beats 2 and 4, titled "Gamma" and "sRGB Transfer Function") instead of the map's "sRGB transfer function" — the source and the map disagree on the heading name.

---

## Episode 14 — ep10-ycbcr

- Sub-sections: 5 | TITLED-OK: 4 | TITLED-WRONG: 1 | UNTITLED: 0
- Verdict: Four of five sub-sections get verbatim (or near-verbatim) beat-start titles; the opening family/luma sub-section is split across two beats, neither titled with its manuscript name.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| Y'CbCr family + luma vs luminance | Beats 1–2 — "Why Y'CbCr exists" (family definition) and "Luma and color difference" (luma vs luminance, BT.601 weights) | Beat 1: "Why Y'CbCr exists" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES); Beat 2: "Luma and color difference" — beat start, 0–~2.9 s — same files | TITLED-WRONG | Subtype: invented elaboration. The sub-section starts at Beat 1, whose title is an invented question-style label, not the manuscript name; Beat 2's title is a descriptive paraphrase, also not the manuscript name. Source discrepancy: this material is the unheaded preamble of source.md (repeated under "## Y'CbCr / YUV") — there is no heading literally named "Y'CbCr family + luma vs luminance". |
| Conversion sRGB→Y'CbCr | Beat 3 — "Conversion sRGB to Y'CbCr" | "Conversion sRGB to Y'CbCr" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES) | TITLED-OK | Matches source.md ## Conversion sRGB to Y'CbCr (arrow rendered as "to"). Note-only in the Doc (author instruction, no body), but narration does cover it, grounded per script.md in the linked Wikipedia article. |
| Range Full vs TV | Beat 4 — "Range — full vs TV" | "Range — full vs TV" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES) | TITLED-OK | Case/punctuation variant of source.md ## Range Full vs TV. Note-only in the Doc (no body), but narration does cover it — limited/TV range 16–235 vs full 0–255 and the mismatch artefacts. |
| Chroma subsampling | Beat 5 — "Chroma subsampling" | "Chroma subsampling" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES) | TITLED-OK | Exact as mapped; source.md heading is spelled "## Chroma Sub Sampling" (three words) — same name, spacing only. |
| Plane layout and bit depth | Beat 6 — "Plane layout" | "Plane layout" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES) | TITLED-OK | Trimmed title: drops "and bit depth" from source.md ## Plane Layout and Bit depth. The dropped half is also barely covered — Beat 6 narration covers packed vs planar layout, YUV420 and FourCC, with no bit-depth discussion. If a trailing-clause drop is not accepted as a minor trim, this row flips to TITLED-WRONG. |

Extra beats: none — all six beats map to mapped sub-sections (Beats 1 and 2 share the first one).
Mapping uncertainties: The first sub-section spans two beats with two different non-manuscript titles; counted once as TITLED-WRONG at its start (Beat 1). The "Plane layout" trim judgement above.

---

## Episode 15 — ep12-dci-p3

- Sub-sections: 2 | TITLED-OK: 2 | TITLED-WRONG: 0 | UNTITLED: 0
- Verdict: Both manuscript sub-sections are titled exactly at their beat starts in the current (umbrella) build; the stale pre-expansion build.py disagrees.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| DCI-P3 | Beat 1 — "DCI-P3" | "DCI-P3" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES) | TITLED-OK | Exact match. Discrepancy: source.md has no "##" headings at all — the whole DCI-P3 tab is two sentences of running text mentioning DCI-P3 and Display P3, so both sub-section names come from that text, not from headings. |
| Display P3 | Beat 2 — "Display P3" (expanded Nov 26–27) | "Display P3" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES) | TITLED-OK | Exact match. Stale-file warning: build.py still has NBEATS = 3 and HEADERS = ["DCI-P3", "Display P3", "The wide-gamut yardstick"] (pre-expansion) — build_umbrella.py (NBEATS = 4, four headers) and panels.py agree with the current 4-beat script.md, and headers/ contains four beat headers. |

Extra beats: Beat 3 — "Same triangle, different white" (beat start, `build_umbrella.py` HEADERS / `panels.py` TITLES) — the Nov 26–27 comparison beat, maps to no manuscript sub-section; plain content title, acceptable. Beat 4 — "The wide-gamut yardstick" (beat start, same files) — series cross-reference closer, no manuscript sub-section; plain content title, acceptable.
Mapping uncertainties: None on the current build; the only risk is someone rebuilding from the stale build.py, which would misalign/drop headers for Beats 3–4.

---

## Episode 16 — ep13-hdr

- Sub-sections: 9 | TITLED-OK: 5 | TITLED-WRONG: 1 | UNTITLED: 3
- Verdict: The survey structure defeats the one-title-per-beat scheme: ACES, HDR10+ and Metadata all begin mid-beat with no timed title, and the Transfer section is split into two component titles that never name it.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| Wide Color Gamut | Beat 2 — "Wide color gamut" | "Wide Color Gamut" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES) | TITLED-OK | Exact match to source.md ## Wide Color Gamut. Beat 1 previews the widening gamut, but the sub-section's substance starts here. |
| ACES | Beat 2, final sentence only — "And Aces, the Academy's encoding system, was built for exactly this job." | None at that moment — Beat 2's header is "Wide Color Gamut"; no timed mid-beat title exists | UNTITLED | Starts MID-BEAT (last sentence of Beat 2). Not a title, but worth noting: make_clips.py Beat 2's base image carries the boxed diagram label "ACES — the Academy's system, built for exactly this" from frame 1, and a highlight ring moves to it on that sentence — a diagram annotation, not an on-screen section title. |
| Transfer: PQ/HLG | Beats 3–4 — "PQ" and "HLG" | Beat 3: "PQ" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES); Beat 4: "HLG" — beat start, 0–~2.9 s — same files | TITLED-WRONG | Subtype: invented elaboration (component titles substituted for the section name). No title ever reads "Transfer: PQ/HLG" (source.md: "## Transfer: PQ / HLOG"); the section is split so each half is titled only with its own acronym. If the two halves were scored separately, each would be TITLED-OK for its half. |
| HDR (Rec.2100) | Beat 1 — "What HDR is" (the package: PQ/HLG, Rec.2020 gamut, 10/12-bit, "standardized as Rec.2100") | "High Dynamic Range" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES) | TITLED-OK | Spelled-out form of "HDR"; the episode title (EP_TITLE) is "What is HDR?" with the same expansion. Source discrepancy: the source.md heading is just "## HDR" — "(Rec.2100)" is in the body, not the heading. |
| HDR10 | Beat 5, first ~half — static metadata, ST 2086, MaxCLL/MaxFALL | "HDR10 / HDR10+" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES) | TITLED-OK | Combined two-format header, but HDR10 is the first format the beat reaches, while the header is up. In-clip support (make_clips.py Beat 5 base image, from frame 1): "HDR10 — static metadata, set once for the whole film". |
| HDR10+ | Beat 5, final sentence (~59% through the beat by word share) — "HDR ten plus makes that metadata dynamic…" | None at that moment — the beat-start header "HDR10 / HDR10+" has faded ~20+ s earlier; no timed mid-beat title exists | UNTITLED | Starts MID-BEAT — the key survey-beat case. In-clip support only: make_clips.py Beat 5 base image labels a row "HDR10+ / Dolby Vision — dynamic, per scene:" from frame 1 (which also pre-names Dolby Vision a beat early), and the highlight ring/playhead moves to it on the HDR10+ sentence — diagram annotation, not a title. |
| Dolby Vision | Beat 6 — "Dolby Vision" | "Dolby Vision" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES) | TITLED-OK | Exact match to source.md ## Dolby Vision, and this sub-section does start at a beat start — unlike HDR10+ immediately before it in the survey sequence. |
| Hybrid Log (HLG format) | Beat 4, chiefly the final sentence | "HLG" — beat start, 0–~2.9 s — `build_umbrella.py` HEADERS (= `panels.py` TITLES) | TITLED-OK | Acronym form of the manuscript name; the beat is wholly HLG, so the title is up when the HLG topic starts. Caveat: the two source sections — "### Hybrid Log (HLOG) Gamma" under Transfer, and the standalone "## Hybrid Log" format section — are merged into this one beat, and the format-specific sentence itself lands at the beat's end, after the header has faded. Source also spells it "HLOG" in the Transfer heading vs "HLG" for the format. |
| Metadata (static/dynamic, dual-layer) | Beats 5–6, interleaved — static metadata in Beat 5's HDR10 half, dynamic in Beat 5's HDR10+ sentence and Beat 6, dual-layer in Beat 6 | None — no header in any beat reads "Metadata"; Beat 5 header is "HDR10 / HDR10+", Beat 6 header is "Dolby Vision" | UNTITLED | Starts at Beat 5's start in substance (static metadata is the beat's first topic) but under another sub-section's title, and its dynamic/dual-layer parts start mid-beat in both beats. Source structure: ## Metadata with ### Static metadata, ### Dynamic metadata, ### Dual-layer video — none of those four strings ever appears as a title. Diagram labels in make_clips.py are annotations, not titles. |

Extra beats: none — every beat maps to at least one mapped sub-section (Beat 1 = HDR, Beat 2 = Wide Color Gamut + ACES tail, Beats 3–4 = Transfer halves, Beat 5 = HDR10/HDR10+/Metadata, Beat 6 = Dolby Vision/Metadata).
Mapping uncertainties: (1) "Transfer: PQ/HLG" scored as one sub-section per the map — split-title treatment is the judgement call documented in its row. (2) "Hybrid Log" vs the Transfer section's HLG subsection are duplicates/overlaps in the source itself; the episode merges them, so the same Beat 4 header serves both rows. (3) HDR10's combined header: scored OK because HDR10 is reached first; a stricter "title text must be the name alone" reading would make it TITLED-WRONG.

---

## Episode 17 — ep25-paint

- Sub-sections: 6 | TITLED-OK: 3 | TITLED-WRONG: 0 | UNTITLED: 3
- Verdict: The two big sections (Subtractive Color, CMYK) are titled fine, but the four color sub-sections are crammed into Beat 6 under one combined header — only Cyan, named first, is reached while it counts; Magenta, Yellow and Black start mid-beat untitled.

| Manuscript sub-section | Beat(s) | Current on-screen title (verbatim + timing + source file) | Class | Notes |
|---|---|---|---|---|
| Subtractive Color (dyes/pigments/painting, Kubelka–Munk) | Beats 1–4 — Beat 1 the general principle; Beats 2–3 the layer/filter model; Beat 4 Kubelka–Munk | "Subtractive color" — Beat 1 start, 0–~2.9 s — `panels.py` TITLES (build_umbrella.py HEADERS = panels.TITLES) | TITLED-OK | British spelling/lowercase "color" vs source.md ## Subtractive Color — spelling variant only. The sub-section spans four beats; its Kubelka–Munk tail gets its own beat title at Beat 4 (see Extra beats). |
| CMYK | Beat 5 — "CMYK" | "CMYK" — beat start, 0–~2.9 s — `panels.py` TITLES (via `build_umbrella.py` HEADERS) | TITLED-OK | Exact match to source.md ## CMYK. Beat 5 also covers the CMYK section's black-ink rationale (K plate), which belongs to this source section. |
| Cyan | Beat 6, sentences 1–2 (after the one-sentence intro "So meet the three filters, as colors.") | "Cyan, magenta, yellow, black" — Beat 6 start, 0–~2.9 s — `panels.py` TITLES (via `build_umbrella.py` HEADERS) | TITLED-OK | Combined four-name header; Cyan is the first name and is reached within the first ~10% of the beat, effectively at the header. Borderline on timing (header fades at 2.9 s, Cyan begins just after the intro sentence). In-clip support: make_clips.py Beat 6 row label "CYAN / Absorbs RED" is on screen from frame 1 with a sentence-synced highlight ring — a diagram row, not a title. |
| Magenta | Beat 6, sentences 3–4 | None at that moment — Beat 6's combined header has long faded; no timed mid-beat title exists | UNTITLED | Starts MID-BEAT. Only support is the persistent make_clips.py Beat 6 diagram row "MAGENTA / Absorbs GREEN", visible from frame 1 and ring-highlighted on these sentences — not a title. |
| Yellow | Beat 6, sentence 5 | None at that moment — same Beat 6 situation as Magenta | UNTITLED | Starts MID-BEAT. Only support is the persistent diagram row "YELLOW / Absorbs BLUE", ring-highlighted on this sentence — not a title. |
| Black | Beat 6, final sentence | None at that moment — same Beat 6 situation; "black" appears in Beat 6's combined beat-start header but is reached only at the beat's end | UNTITLED | Starts MID-BEAT (last sentence). Only support is the persistent diagram row "BLACK (K) / Absorbs EVERYTHING", ring-highlighted on the final sentence — not a title. |

Extra beats: Beat 2 — "One layer of paint", Beat 3 — "Mixing layers", Beat 4 — "Kubelka–Munk" (all beat start, `panels.py` TITLES via `build_umbrella.py` HEADERS) — these are not extra topics but continuation beats of the single Subtractive Color sub-section, split out by the episode; all three are plain content titles, acceptable, not planning language. Beat 4's title additionally matches the Kubelka–Munk component named in the mapped sub-section's parenthetical. No beat maps to none of the manuscript material.
Mapping uncertainties: (1) Cyan's TITLED-OK rests on the combined-header/first-named logic also used for Ep16's HDR10 — under a strict "title must be showing within ~2 s of the sub-section's first sentence" reading, Cyan flips to UNTITLED and Ep17 becomes 2 OK / 4 UNTITLED. (2) Whether the Beat 6 diagram rows should count as titles at all — scored here as annotations, consistent with Ep16's ACES/HDR10+ rows; if they counted, Magenta/Yellow/Black (and ACES/HDR10+) would all flip to titled.

---

*End of audit. Method: manuscript lists from `series-episode-map.md` cross-checked
against `source.md` headings; beat/narration spans from `script.md` (+ `panels.py`
NARR where needed, mid-beat start points estimated by narration word share);
on-screen titles read from the title source each build actually draws —
`build_umbrella.py` HEADERS, `overlays.py` HEADERS/SUPPORT, `make_clips.py` in-clip
headers, `panels.py` TITLES — with divergences between sources flagged per episode.
Nothing was synced to the Mac; this file lives on the VM only.*
