# Series episode map — section-structured index

**Sections refactor (Dec 20, 2026, owner decisions A/B/C):** the series is
grouped into sections, each with its own sub-index; episode folders are
**numberless slugs** (`episodes/<slug>/`). The single source of truth for
the order is `build-tools/sections.json` — `build_all.py`, `clean_all.py`,
`gen_dashboard.py` and the card hues all derive from it. Flat episode
numbers below are DERIVED (position in the concatenated sections) and
remain the conversational reference. One playlist per section
plus the master playlist; BC6H is cross-listed in the HDR playlist
(playlist property only — its home section is Codecs). A reshuffle = edit sections.json,
regenerate cards for renumbered episodes, fix chains/records, rebuild
those episodes — no folder ever renames again. **Decision D (Dec 20,
2026):** DCI-P3 closes the SDR section (Ep14) instead of heading HDR —
P3 is a gamut, not an HDR format. **Decision E (Dec 20, 2026, as
corrected the same day):** Swapchain (Ep20) is a full member of the
HDR section and closes it — the HDR section is Ep15–20. HDR Color
Data (Ep21) heads the Codecs section (Ep21–33) instead: the episode
goes into OpenEXR, a file-format topic. Flat order unchanged.
**Decision G (Dec 20, 2026):** Rainbow leaves the finale slot and
joins the Light, Optics and Perception section as its last episode
(Ep36); Display Fundamentals, Projectors and Screens shift to
Ep37–39, Paint becomes the last episode of the series (Ep40), and
the Finale designation is gone.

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

## Section 4 · Image and Video Codecs

- **21 · 4.1 — What is HDR Color Data?** (`hdr-color-data`) — produced
- **22 · 4.2 — What is RGBM?** (`rgbm`) — produced
- **23 · 4.3 — What is BC6H?** (`bc6h`) — produced — cross-listed in the HDR playlist
- **24 · 4.4 — Image Codec Fundamentals** (`image-codec-fundamentals`) — planned
- **25 · 4.5 — TGA/JPEG/PNG** (`tga-jpeg-png`) — planned
- **26 · 4.6 — Hardware Image Codecs (DXT/ASTC)** (`hardware-image-codecs`) — planned
- **27 · 4.7 — BC7** (`bc7`) — planned
- **28 · 4.8 — Video Codec Fundamentals** (`video-codec-fundamentals`) — planned
- **29 · 4.9 — H.264** (`h264`) — planned
- **30 · 4.10 — H.265** (`h265`) — planned
- **31 · 4.11 — VP9 and Family** (`vp9-and-family`) — planned
- **32 · 4.12 — AV1** (`av1`) — planned
- **33 · 4.13 — What is H.273 / CICP?** (`h273-cicp`) — produced

## Section 5 · Light, Optics and Perception

- **34 · 5.1 — What is Light and Perception?** (`light-perception`) — produced
- **35 · 5.2 — What is Optic and Lenses?** (`optics-lenses`) — produced
- **36 · 5.3 — What is a rainbow?** (`rainbow`) — script-drafted

## Section 6 · Displays and Projectors

- **37 · 6.1 — Display Fundamentals** (`display-fundamentals`) — produced
- **38 · 6.2 — Projectors Technology** (`projectors`) — produced
- **39 · 6.3 — Screens Technology** (`screens`) — produced

## Section 7 · Paint

- **40 · 7.1 — How does paint work?** (`paint`) — produced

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
is Episode 28). A new finale, Episode 29 "What is a rainbow?", was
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
   Lookup tables for colour: precompute a transform once, then each pixel is a table read · 1D LUTs per channel (transfer functions) · 3D LUTs as a lattice over RGB, with interpolation · the math-vs-table trade-offs · LUTs as creative artifacts (grades, film emulation, show LUTs, game looks) · the limits (frozen snapshot, lattice precision)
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
    PQ base + dynamic per-scene metadata and colourist trims · HDR10+ as the open rival · the licensed, certified ecosystem
20. **What is VK_EXT_swapchain_colorspace?** — PRODUCED Dec 4, 2026 (folder ep20-swapchain-colorspace; renamed from ep16-swapchain-colorspace Dec 6, 2026 to match the episode number) — **was 16, then 19** (moved after Dolby Vision Dec 6, 2026; renumbered to 20 by the HDR10/HDR10+ insertion)
    The swapchain colour space as signalling, not conversion: VkColorSpaceKHR paired with the surface format · the menu of meanings · the HDR signals (PQ, HLG) · negotiating with the surface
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
    By imaging chip: DLP · 3LCD/LCD · LCoS — By light source: UHP lamp · LED · Laser-phosphor · RGB laser · RGBW / white-vs-colour brightness note
27. **Screens Technology** (Displays tab) — TEXT — **was 28** (renumbered Dec 19, 2026 in the CICP move back)
    LCD/LED-LCD · Mini-LED · QLED · OLED · MicroLED · Plasma (historic) · IPS/VA (bare headings, no text)
28. **How does paint work?** (Paint tab) — TEXT, source-quality problem — **was 29** (renumbered Dec 19, 2026 in the CICP move back)
29. **What is H.273 / CICP?** — PRODUCED Dec 8, 2026 (folder ep29-h273-cicp; renamed from ep21-h273-cicp Dec 19, 2026 to match the episode number) — **was 21** (moved back Dec 19, 2026, owner decision: the episode is codec/format-specific and belongs towards the end, after the codecs material, immediately before the rainbow finale; this reverses the Dec 8, 2026 move up)
    The dictionary for labeling pictures: three code points (primaries / transfer / matrix) riding in streams and files (H.264/H.265 VUI, MP4 colr/nclx, AV1, PNG cICP) · the range flag · 2 = unspecified, and what breaks when the label is wrong or missing
    No paint-specific research in the tab; the paint-relevant material is the subtractive cluster: Subtractive Color (dyes/pigments/painting, Kubelka–Munk) · CMYK · Cyan · Magenta · Yellow · Black. The rest of the tab duplicates the general survey from Episodes 1–29.
30. **What is a rainbow?** — SCRIPT DRAFT Dec 4, 2026 (doc-review/) — not yet produced; series finale (owner decision Dec 4, 2026) — **was 29** (renumbered Dec 6, 2026)
    How rainbows work, explained by animating light: refraction and dispersion in raindrops · the 42° primary bow · the 51° secondary bow with reversed colours

Open structural notes (author's call, not yet raised as tasks):
- Transfer Function sits in both Ep 5 (subheading) and Ep 6 (title) — overlap.
- Episodes 2–4 share the "What is a Color Model?" title stem — a 3-part arc.
- More Color Fundamental tab (Colorfulness/Chroma/Lightness/Brightness…) has no Episode tag yet.
- Episodes 26 and 27 (was 11 and 12) split out material that Episode 25's section (was 10) also covers (Projectors, Screens) — Ep 25 stays as mapped (fundamentals + overview); 26/27 go deep.
- Ep 14's tab (was 15) is two sentences; Ep 28's tab has no paint-specific research. Both will be built short, at the length the material supports, with source-quality notes in their manifests (owner's instruction, Nov 25, 2026: paraphrase, don't pad, don't invent).
- Ep 15's title typo "Hight" corrected to "High" on the title card, same treatment as Ep 2's "CMKY".
