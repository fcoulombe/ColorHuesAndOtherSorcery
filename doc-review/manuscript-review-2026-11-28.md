# Manuscript review — "Color Science for Computer Graphics"

Reviewed 2026-11-28, read-only. Scope: factual/technical errors first, then misleading or imprecise passages, internal inconsistencies, and writing problems (with an ear for how the text will sound as spoken narration). The [OLD] Color Fundamental tab was not deep-reviewed; it is covered only in the divergence notes at the end.

A general note before the findings: most of the manuscript is reference text pasted from Wikipedia, and those pastes are almost all accurate as far as they go. The real problems concentrate in three places: your own connective prose (where two genuine misconceptions live), the Ep8 primaries table (one empty row), and a handful of pasted claims that have gone stale or that contradict each other across tabs.

## Top findings

1. **"LMS maps to RGB" is wrong** (Color Fundamental → Episode 7, and repeated in [OLD]). LMS does not map to RGB; no RGB primary isolates a cone class. This is the one place the manuscript teaches a misconception. Details + rewrite below.
2. **The gamut triangle does not use "3 coordinates"** (Episode 5, Color Gamut; repeated in [OLD]). A chromaticity diagram is 2D — a point on the triangle needs two coordinates (x, y). As written, this will mislead every learner who later meets xyY.
3. **The DCI-P3 row of the Ep8 primaries table is empty.** Every other row is filled and correct. The missing values are supplied below.
4. **Ep8's intro files Rec.2020 under HDR; its own pasted Rec.2020 text says SDR.** "Rec.2020/Rec.2100 are common with HDR videos" contradicts the Rec.2020 paste two pages later ("UHDTV with standard dynamic range (SDR) and wide color gamut"). Rec.2100 is the HDR standard; Rec.2020 is SDR-with-WCG whose primaries 2100 reuses.
5. **The Pantone count is stale.** "As of 2019 it has 2161 colors" was true in 2019; Pantone added 229 colors in February 2023, for 2,390 total. For a 2026 publication the number should be updated or the date kept and made explicit.
6. **The CRT blurb contradicts itself.** Pro: "no fixed native resolution." Con: "low resolution." Both can't stand. "Perfect blacks" is also overstated — and inconsistent with the "excellent / near-perfect blacks" phrasing used elsewhere in the series.
7. **"Sun light is quoted to be pure white light"** (Camera → White Balance). There is no such thing as "pure white light" to quote; sunlight's spectrum varies and daylight whites are defined by the D illuminants, not by sunlight itself.
8. **Ep3 defines the wrong "Lightness."** The pasted definitions under "What is Saturation?" / "What is Lightness?" are the CIE *perceptual* attributes. HSV/HSL's own S and L are geometric coordinates of the RGB cube — HSL's L is just (max+min)/2 and is not CIE lightness. A learner who takes the pastes as definitions of the HSV/HSL axes will be misled.
9. **"HLOG" is not a thing.** The HDR tab's headings say "HLOG" twice; the transfer function is HLG (Hybrid Log-Gamma, ARIB STD-B67). The same tab uses HLG correctly further down, so the tab disagrees with itself.
10. **BT.1886 is not simply "a gamma 2.4 power law."** The standard's whole point is the black-level offset: L = a·(max(V+b, 0))^2.4, with a and b derived from the display's white and black. It reduces to a pure 2.4 power law only when black is exactly 0.

---

## TL;DR / Cover Page

Clean — nothing to flag. (The TL;DR topic list includes "Camera"; note the manuscript contains no camera-sensor material anywhere — see the Camera section.)

## Intro — Episode Blueprint

- **Beat 1 narration — "And that picked my interest."** WRITING. The idiom is *piqued*: "And that piqued my interest." (The same error is in the Intro tab — fix both.)
- **Beat 3 narration — "you are back-paddling."** WRITING. The idiom is *back-pedalling* (from pedals, not paddles): "Then you are back-pedalling, applying fixes…" (Also in the Intro tab as "back paddle" — fix both.)
- Everything else in this tab checked out, including the dress description — "blue and black, or white and gold" is the correct pairing here (the Intro tab gets it wrong; see below).

## Intro (Episode 1)

- **"The Dress: Perception" — "people could not agree on whether it was blue or gold."** ERROR — CERTAIN. The dress debate was blue-and-black vs white-and-gold; "blue or gold" mixes one term from each side. Your Blueprint tab has it right. Fix: "…could not agree on whether it was blue and black, or white and gold."
- **Framestore / Maxime Masse naming.** INCONSISTENT. This tab names them ("My question was aimed at Framestore's head of lookdev Maxime Olivier Masse"); the Episode Blueprint tab — the rework — anonymizes to "the head of lookdev at the VFX studio I was working at." The two tabs tell the story two different ways; the Blueprint is the newer decision, so this tab is the stale one. (Flagging only — no change made.)
- **"why money should be sank into this."** WRITING. "…why money should be *sunk* into this."
- Minor, same family: "straight forward" (×2) for "straightforward," "battlescar" for "battle scar." A spell-check pass catches all of these.

## Color Fundamental

### Episode 2: What is a Color Model? RGB and CMKY

- **Heading — "RGB and CMKY."** WRITING (known flag, confirmed). Transposed letters: "CMYK." It sits in the episode heading, so it propagates anywhere the heading is copied.
- **"Green" — "It has 295–350 different shades."** WRITING. This is a Wikipedia factoid with no primary source and no meaning a listener can use (295–350 shades of what, counted how?). It will only invite the question you can't answer. Cut it. (It also lives in the [OLD] tab.)
- The rest of Ep2's pastes (color model definition, RGB, color depth quantization, additive/subtractive, CMYK) check out.

### Episode 3: What is a Color Model? HSV

- **"What is Saturation?" / "What is Lightness?" pastes.** IMPRECISE — CERTAIN, and the most substantive Ep3 issue. The pasted texts define the CIE perceptual attributes: saturation as "colorfulness judged in proportion to brightness," lightness as "a prediction of how an illuminated color will appear to a standard observer." But the episode is about HSV/HSL, where S and L are not those things: they are coordinates derived from the RGB cube's max/min channels, and HSL's lightness in particular — (max + min)/2 — has no perceptual uniformity at all. A viewer who learns "lightness = perceptual prediction" here will be confused the first time an HSL picker shows a "lightness" of 50% on a dark blue and a blazing yellow. Suggested fix — add one bridging sentence in your own voice at the top of the HSV/HSL section: "Careful: the S and L in HSV and HSL are not the perceptual saturation and lightness from color science. They are just geometry — positions inside the RGB cube, computed from its brightest and darkest channels. The names are borrowed, and they lie a little." The pastes can then stay as the "real" definitions, clearly separated from the model coordinates.
- **"HSV / HSL" intro sentence — "Hue Saturation Lightness/Value are 2 color models that rearrange the geometry of RGB…"** WRITING. As written it reads as if "Hue Saturation Lightness/Value" were one thing. Rewrite: "HSV and HSL are two color models that rearrange the geometry of RGB — trading the cube's x, y, z for a hue angle, a saturation, and a value (or lightness) — in an attempt to be more intuitive than the cube."
- **"What is a Hue?"** — the CIECAM02 definition paste is correct but heavy for narration. The [OLD] tab holds a simpler formulation you may prefer for the spoken version (see divergence notes).

### Episode 4: What is a Color Model? LMS, Pantones, LUV, XYZ

- **Title promises LUV; no subsection delivers it.** INCONSISTENT (known flag, confirmed). The episode's sections are Pantone, CIE 1931 XYZ, and LMS. CIELUV appears only inside the XYZ paste ("remedied in subsequent color models such as CIELUV and CIELAB"). Either a short LUV subsection belongs here, or LUV comes out of the title.
- **"Pantone" — "as of 2019 it has 2161 colors."** ERROR (outdated figure) — CERTAIN. Pantone added 229 colors (224 mixed + 5 new base inks) in February 2023; the Matching System now totals 2,390. The sentence is honestly dated, so it is not false — but a viewer in 2026 hears "Pantone has 2,161 colors." Fix: "…standardized color reproduction system; it currently holds 2,390 colors." (Same stale figure in the [OLD] tab.)
- The CIE 1931 XYZ and LMS pastes check out.

### Episode 5: What is a Color Space?

- **"Color Gamut" — "One benefit of mapping it as a triangle is that it enables us to use 3 coordinates to map different colors within the gamut."** ERROR — CERTAIN. The chromaticity triangle is a 2D plot: every point on it is fixed by two coordinates (x and y; z is redundant since x+y+z=1). Three numbers only enter when you add luminance back (xyY) — and then you are no longer talking about the triangle. Fix: "One benefit of mapping it as a triangle is that every color inside it needs only two coordinates — its x and y on the diagram." (Same sentence in the [OLD] tab.)
- **"Spectral Locus" — "The weird shoe horn in the above diagram… mapped on a cartesian plan."** WRITING. Two typos in one breath: "horseshoe" and "plane." "The weird horseshoe in the above diagram will come back over and over. It represents all the colors visible to humans, mapped on a Cartesian plane."
- **"Primary Colors" — "A color space is a subset of a color model, where the primaries have been defined…"** IMPRECISE — LIKELY. A color space is not a *subset* of a model; it is a model made concrete — the model plus chosen primaries, white point, and transfer function. "Subset" will collide with your own Ep2 definition (model = abstract tuples, space = absolute mapping). Fix: "A color space is a color model with its primaries pinned down — directly as spectra, or indirectly through another space. sRGB and Adobe RGB are both color spaces built on the RGB model…"
- **"White Points" — "Please be aware this is a mapping to the color temperature" and "This represents the color of a black body when you heat it up to 6500 Kelvin."** IMPRECISE — CERTAIN on the physics, though it's the industry's everyday shorthand. D65 and D50 are standard *illuminants*, defined by full spectral power distributions, and they sit on the daylight locus — slightly off the blackbody (Planckian) locus. Their correlated color temperatures are ≈6504 K and ≈5003 K, not exactly 6500/5000, and a blackbody at 6500 K is not quite D65. For a series whose whole point is that these details matter, one clause fixes it: "You'll often see them quoted as color temperatures — 6500 K for D65, 5000 K for D50. That's the *correlated* color temperature: D65 is daylight, defined by its spectrum, and it sits close to — not exactly on — the blackbody curve." (Same passage in the [OLD] tab.)
- **"White Points" — "chromacity diagram."** WRITING. "Chromaticity." (Also in [OLD].)
- **"Remapping between color spaces is geometry" — "colors that land outside the target volume have no coordinates at home."** WRITING. "At home" is doing unexplained work and will stall a listener. The rest of this section is genuinely good — clear, correct (the 3×3 matrix for linear RGB↔RGB, the wide-gamut quantization cost). Rewrite of the one sentence: "And colors that land outside the target volume simply have no equivalent inside it: they must be clipped or compressed back in. That is gamut mapping."
- **Transfer Function placement.** INCONSISTENT (known flag, confirmed). A full "Transfer Function" section (OETF/EOTF/OOTF) sits here under Ep5, while Ep6's title is "Dynamic Range, Transfer Function and Tone Mapping" and Ep6 then covers gamma/BT.1886 and tone mapping without re-stating the OETF/EOTF frame. The material isn't duplicated word-for-word, but the topic is split across two episodes with the definitions in the first and the applications in the second. Worth one deliberate decision: definitions live in Ep5 and Ep6 says "as defined last episode," or the whole transfer-function block moves to Ep6.

### Episode 6: Dynamic Range, Transfer Function and Tone Mapping

- **The Wikipedia "Dynamic range" paragraph is pasted twice, back to back.** WRITING (redundancy). The identical paragraph ("Dynamic range (abbreviated DR, DNR…") appears, then an image marker, then the same paragraph again. Delete one copy.
- Everything else here checks out — the gamma paste is accurate, and "The toe and the shoulder" is your own writing and it's clean: the toe/shoulder mechanics, the contrast price at the extremes, and the "spend the range where the eye cares" framing are all correct. (Its "fourteen stops into eight" figures are illustrative, not claims — fine as written.)

### Episode 7: Light and Perception

- **"This is very convenient since LMS maps to RGB."** ERROR — CERTAIN, and the review's most important catch. LMS does not map to RGB in any direct sense, and the convenience implied — one cone type per RGB channel — is the single most common misconception in this area. The L and M cone sensitivity curves overlap almost completely (their peaks, ≈564 nm and ≈534 nm, are both in the green-yellow), the L cone doesn't even peak at red wavelengths, and no display primary stimulates one cone class alone. RGB works because three primaries can *produce* any LMS triple within gamut — via a 3×3 matrix through XYZ — not because the channels correspond. Fix, in your voice: "This is convenient, but don't picture one cone type per RGB channel — it doesn't work that way. The L and M cones overlap heavily, and no primary talks to a single cone type. What RGB gives you is control: mix the three primaries and you can dial in almost any LMS response you want." (Same sentence in the [OLD] tab's "Light and Perception" section.)
- The following sentence — "LMS is essentially your input color space" — is a fair metaphor once the mapping claim above is fixed; keep it, but it currently leans on the wrong claim for support.
- **"rods and cones which communicate with the optical nerve."** WRITING. The term is *optic nerve*. (Also in [OLD].)
- **"They operates via trichromacy…"** WRITING. "They operate via trichromacy…" (Also in [OLD].)
- The light/color-temperature/blackbody pastes check out.

### Episode 8: What is ITU Recommendations BT Standards?

- **Primaries table — the DCI-P3 row is completely empty.** ERROR (omission) — CERTAIN. For the record, the missing row is: white x 0.314, y 0.351; R (0.680, 0.320); G (0.265, 0.690); B (0.150, 0.060). Every other row in the table — Rec.601-625 (EBU primaries), Rec.601-525 (SMPTE-C), Rec.709, sRGB, Rec.2020, Rec.2100, and the shared D65 white (0.3127, 0.3290) — is correct; see "Checked and correct."
- **Intro — "Rec.601/Rec.709 are common for SDR videos. Rec.2020/Rec.2100 are common with HDR videos."** INCONSISTENT — CERTAIN. The second sentence contradicts the tab's own Rec.2020 paste ("…ultra-high-definition television (UHDTV) with standard dynamic range (SDR) and wide color gamut (WCG)…"). Rec.2020 is an SDR standard; Rec.2100 is the HDR one, reusing 2020's primaries and white. Fix: "Rec.601/Rec.709 are the common SDR standards. Rec.2020 widens the gamut, still in SDR — and Rec.2100 takes those same primaries and adds HDR."
- **"ITU-R BT.1886 / Gamma" — "It is a gamma 2.4 transfer function (a power law with a 2.4 exponent)."** IMPRECISE — CERTAIN. See Top finding 10: BT.1886's EOTF is L = a·(max(V+b, 0))^2.4, where a and b are solved from the display's white (Lw) and black (Lb). Only when Lb = 0 does it collapse to a pure V^2.4 law. That offset is precisely why 1886 exists — a flat panel's black is not a CRT's black. One added sentence fixes it: "Strictly, it's a 2.4 power law with a black-level offset built in, so the curve can land on the display's real black instead of zero — it only becomes a pure gamma 2.4 when black is exactly 0." (Same sentence in the [OLD] tab.)
- The Rec.601/709/2020/2100 pastes and the H.273/CICP paste check out.

## More Color Fundamental

Clean. The colorfulness/chroma/saturation and lightness/brightness/luminance definitions are the standard CIE ones and are consistent with the Ep3 pastes (which is exactly why the Ep3 framing matters — these are the *perceptual* definitions, and this tab is their proper home).

## Camera (Episode 9)

- **"White Balance" — "Sun light is quoted to be pure white light."** ERROR — CERTAIN as a claim, and it will trip you in narration. Nothing in color science defines sunlight as "pure white": sunlight's spectrum shifts with time of day and atmosphere, and the reference whites (D50, D55, D65, D75) are standardized *daylight* distributions, not raw sunlight. Fix: "Not all lights are the same color. Daylight is our reference white — but even it shifts, from warm at sunrise to the neutral D65 of midday. Household fixtures run warmer still, toward yellow."
- **"Episode 9: Optic and Lenses."** WRITING. "Optics and Lenses."
- **Content gap (one line):** the tab named "Camera" contains optics and photometry (lenses, luminance, candela, exposure, f-number, white balance) but no sensor material at all — no Bayer/CFA, no photosites, no sensor dynamic range. If the series' Camera arc is meant to cover capture, that material doesn't exist in the manuscript yet.
- The photometry pastes (luminance, candela, cd/m²/nit, exposure, f-number) check out. Note the "Luminance" paste here duplicates the one in More Color Fundamental — harmless in a source doc, worth knowing.

## Displays (Episodes 10–12)

- **Ep10, CRT — "Pro: Perfect blacks, excellent color, no fixed native resolution. Con: Huge, heavy, dim, low resolution, discontinued."** Two problems in one blurb. (a) INCONSISTENT: "no fixed native resolution" (pro) vs "low resolution" (con) contradict each other — a CRT's real limitation is *maximum* resolution (and sharpness falls off well before it), not that it is "low resolution." (b) IMPRECISE: "Perfect blacks" overstates it — a CRT's black is excellent in a dark room, but the phosphor face reflects ambient light like every other screen. Rewrite: "Pro: Excellent, near-perfect blacks, excellent color, no fixed native resolution — it just scans at whatever you feed it. Con: Huge, heavy, dim, limited maximum resolution, discontinued." (This also matches the phrasing the series already uses.)
- **Headings — "Episode 11: Projectors Technology" / "Episode 12: Screens Technology."** WRITING. "Projector Technology" / "Screen Technology."
- The projector and screen technology notes (DLP/3LCD/LCoS, lamp/LED/laser-phosphor/RGB laser, LCD/Mini-LED/QLED/OLED/MicroLED/plasma) check out, including the RGBW white-segment caveat and the white-vs-color-brightness note. One nit: Ep12 ends with two bare words, "IPS / VA," with no content under them — either a stub to fill or a leftover to delete.
- Structural nit: Ep10's heading "TV / CRT tube vs Projector vs Screens" promises a three-way comparison, but only the CRT gets a blurb — projectors and screens are Ep11/Ep12. Harmless in a source doc.

## SDR (Episode 13)

- The content that exists checks out: the SDR definition (≈100 cd/m² peak, ≈0.1 cd/m² black, Rec.709/sRGB gamut, gamma EOTF), the sRGB history (HP/Microsoft 1996, IEC 61966-2-1:1999), and the sRGB transfer-function note (the 0.04045 linear segment; the darkest-levels argument) are all correct.
- Structural: three headings in this tab have no content under them — "## sRGB / Rec601 / Rec709," "## Transfer: Gamma," and a trailing "## Y'CbCr" (which belongs to Ep14 anyway). Placeholders, flagged so they don't get mistaken for finished sections.

## Y'CbCr (Episode 14)

- **Heading — "What is Y'CbCr / YUV?"** IMPRECISE (terminology) — LIKELY to draw comments from exactly your audience. YUV properly names the analog PAL-era encoding; the digital component encoding is Y'CbCr, and the analog component one is Y'PbPr — a distinction your own pasted text makes two paragraphs later ("YCBCR is intended for digital video, while YPBPR is designed for use in analog systems"). The "/ YUV" survives because tools (ffmpeg, FourCCs) use it loosely. Keep the title if you want the search term, but the episode should say once, early: "You'll see this called YUV everywhere — strictly, YUV is the old analog encoding; the digital one is Y'CbCr. Same family, different signals."
- **The intro paragraph is pasted twice in this tab** (once under the episode heading, once under "## Y'CbCr / YUV"), and the first copy trails off mid-sentence: **"It uses less bits than a full RGB and can pretty much reproduce"** — reproduce what? WRITING (duplication + truncation). Delete the first copy; if you keep the thought, finish it: "It spends fewer bits than full RGB — by subsampling the chroma, it throws away color detail your eyes barely register — and still reproduces the picture convincingly." ("Fewer bits," not "less bits," while you're there.)
- **Content gap (one line):** the two sections that are the episode's core — "Conversion sRGB to Y'CbCr" and "Range Full vs TV" — are still instructions to yourself ("Spend a good amount of time explaining…", "Explain the difference between the 2."), so the actual matrix coefficients (BT.601 Kr 0.299 / Kb 0.114; BT.709 0.2126 / 0.0722; BT.2020 0.2627 / 0.0593) and the limited-range code values (8-bit luma 16–235, chroma 16–240) appear nowhere in the manuscript. Not an error — but the episode's central numbers aren't in the Doc yet.
- The chroma-subsampling and packed/planar format pastes check out.

## DCI-P3 (Episode 15)

This is the strongest tab in the manuscript — and it is almost entirely your own writing. Checked line by line:

- "DCI-P3 vs Display P3" is **correct throughout**: shared primaries and identical triangles; DCI white (0.314, 0.351) at ~6300 K CCT; pure 2.6 gamma; DCP distribution as 12-bit X′Y′Z′; 48 cd/m² reference peak in a dark theater; Display P3 with D65 and the sRGB curve; "when a consumer device advertises P3 coverage, it means Display P3." All verified.
- One nuance worth a half-sentence: "It was introduced by Apple in 2015 and is specified in SMPTE EG 432-1." EG 432-1 is from 2010 — SMPTE defined the D65-white P3 variant five years before Apple's 2015 iMac adopted and named it "Display P3." As written it slightly implies the 2015 introduction produced the spec. Fix: "The D65 variant was defined by SMPTE in EG 432-1 (2010); Apple adopted it in 2015 and named it Display P3." IMPRECISE — CERTAIN, minor.

## HDR (Episode 16)

- **Heading — "What is HDR? (Hight Dynamic Range)."** WRITING. "High."
- **Headings — "## Transfer: PQ / HLOG" and "## Hybrid Log (HLOG) Gamma."** ERROR (terminology) — CERTAIN. The format is HLG — Hybrid Log-Gamma, standardized as ARIB STD-B67 and in Rec.2100. "HLOG" is not a name any standard uses, and the tab itself switches to the correct "HLG" in the later "## Hybrid Log" section, so the tab contradicts its own headings. Global fix: HLOG → HLG. (The [OLD] tab has the same "HLOG" heading.)
- **HLG is treated twice in this tab** — the full HLG paste under "Hybrid Log (HLOG) Gamma," and a second, shorter "HLG is an HDR format…" treatment under "## Hybrid Log" after the Dolby Vision section. WRITING (redundancy). Merge into one.
- **"ACES" — the paste ends mid-thought:** "These color spaces all have a few common characteristics:" — and then nothing; the list never arrives. WRITING (truncation). Either complete the paste (the characteristics are the AP0 primaries, half-float, etc.) or cut the colon sentence. (Same truncation in the [OLD] tab.)
- **"Perceptual Quantizer (PQ) / SMTPE ST 2084."** WRITING. "SMPTE." (Also in [OLD].)
- Everything else in this tab checks out — the PQ facts (0–10,000 cd/m², Dolby origin, SMPTE 2014 / Rec.2100 2016, 12-bit banding argument), the HDR10 definition block, HDR10+, Dolby Vision including the mastering-display requirements (≥1,000 cd/m², ≤0.005 cd/m² black, ≥200,000:1, ≥99% P3), and the static/dynamic metadata sections including ST 2094's four applications. See "Checked and correct."

## Paint (Episode 17)

The tab contains only the episode heading — no manuscript content exists for Ep17 in the Doc. Not an error; flagged so it's a known gap rather than a surprise.

## [OLD] Color Fundamental — divergence notes only

The [OLD] tab was not deep-reviewed, per instructions. On the claims it shares with the live tabs, I found **no material factual divergence**: the Pantone count, white-point passage, gamut passage, XYZ/LMS pastes, and HDR material are word-for-word the same as live — which means every error flagged above that exists in [OLD] (LMS→RGB, "3 coordinates," 2,161 Pantones, "chromacity," "SMTPE," "HLOG," the truncated ACES paste) is the *same* error carried in both copies, not an old error creeping forward. Fix them in the live tabs; the [OLD] copies can be ignored or deleted with the tab.

Two places where [OLD] arguably holds the better formulation:

- **Hue.** [OLD]'s own short section — "Hue can be represented by a single value that is an angle on a color wheel representing which color on the spectrum of colors. It is separate from the saturation or its lightness." — is plainer and far more speakable than the live Ep3's CIECAM02 paste. For narration, the old sentence is the better starting point.
- **Per-color sections.** [OLD] carries short Cyan/Magenta/Yellow/Black (and Red/Green/Blue) entries that the live Color Fundamental dropped. Nothing factual is lost — the live tabs cover the models without them — but if Ep2's CMYK section ever feels thin, that material is sitting there.

One structural warning: [OLD] contains a full second copy of the transfer-function / gamma / sRGB / HLG / PQ material inside Color Fundamental. The live structure (separate Ep6 and HDR tabs) supersedes it; just don't ever merge the tabs wholesale or you'll import the duplication.

---

## Checked and correct

Key claims I verified and found **right** — so you know they were checked, not skipped:

- **Ep8 primaries table** (all rows except the empty DCI-P3 one): Rec.601-625, Rec.601-525, Rec.709, sRGB, Rec.2020, Rec.2100 chromaticities, and the shared D65 white point (0.3127, 0.3290).
- **DCI-P3 vs Display P3**: DCI white (0.314, 0.351) ≈ 6300 K, gamma 2.6, 12-bit X′Y′Z′ DCP, 48 cd/m²; Display P3 = same primaries + D65 + sRGB curve, in SMPTE EG 432-1.
- **PQ / ST 2084**: 0–10,000 cd/m² range; developed by Dolby; SMPTE 2014, Rec.2100 2016; no visible banding at 12 bits where a power law would need ~15.
- **HDR10 definition**: PQ EOTF, 10-bit, BT.2020 primaries, ST 2086 + MaxCLL + MaxFALL static metadata, 4:2:0.
- **SDR reference numbers**: ≈100 cd/m² peak, ≈0.1 cd/m² black, Rec.709/sRGB gamut.
- **sRGB**: HP/Microsoft 1996; IEC 61966-2-1:1999; the 0.04045 breakpoint and linear-segment rationale.
- **Rec.601 history**: CCIR 1982; 720 luma / 360 chroma samples; 4:2:2.
- **Visible light**: 400–700 nm ≙ 750–420 THz, per the cited definition.
- **Photometry**: candela, cd/m² = nit, exposure in lux-seconds, f-number definition.
- **Wide-gamut RGB coverage figures** (77.6% Adobe Wide Gamut / 52.1% Adobe RGB / 35.9% sRGB) — correct as cited; note they are CIELAB *volume* percentages, not chromaticity-diagram areas, if you ever quote them aloud.
- **Dolby Vision mastering requirements** (≥1,000 cd/m², ≤0.005 cd/m², ≥200,000:1, ≥99% P3) and **HLG facts** (BBC/NHK, ARIB STD-B67, Rec.2100).
- **Display technology notes** in Ep11/Ep12, including laser-phosphor topping out around DCI-P3 and the RGBW white-segment caveat.

## Could not verify either way

- **"Green has 295–350 different shades"** — it's Wikipedia's sentence, but I could find no primary source or definition behind the count; flagged above as cut-worthy rather than wrong.
- **Illustrative numbers** — the toe/shoulder "fourteen stops into eight," the projector "3,000 lumens white / 1,500 color" example: clearly rhetorical, not checkable claims, and fine as they stand.
