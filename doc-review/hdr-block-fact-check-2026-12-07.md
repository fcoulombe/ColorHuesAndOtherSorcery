# HDR block fact-check — Episodes 15–19

**Date:** Dec 7, 2026 · **Requested by:** the owner ("I don't know enough about HDR. Can you fact check the statements that you make about HDR, PQ, HLOG, Dolby etc")
**Scope:** Ep15 "What is HDR?", Ep16 "What is PQ?", Ep17 "What is HLOG?", Ep18 "What is HDR10 and HDR10+?", Ep19 "What is Dolby Vision?"
**Method:** every checkable factual claim was extracted from the actual narration (`panels.py` NARR, cross-checked against `script.md`) and verified against the standard or primary source where reachable (ITU-R BT.2100, SMPTE ST 2084 / ST 2086 / ST 2094-40, CTA-861.3, Dolby's own documentation and white paper, BBC/NHK HLG material via ARIB STD-B67 / BT.2100), with Wikipedia's format articles as the secondary check. PQ code-value figures were recomputed from the ST 2084 EOTF formula for this audit. Pure framing/opinion lines were skipped.
**This is an audit only — no episode file was changed. Fixes are the owner's decision.**

## Headline result

**80 claims checked: 72 CORRECT · 7 IMPRECISE · 1 WRONG.**

| Episode | Claims | Correct | Imprecise | Wrong |
|---|---|---|---|---|
| Ep15 — What is HDR? | 21 | 19 | 2 | 0 |
| Ep16 — What is PQ? | 16 | 15 | 1 | 0 |
| Ep17 — What is HLOG? | 14 | 13 | 1 | 0 |
| Ep18 — What is HDR10 and HDR10+? | 14 | 12 | 2 | 0 |
| Ep19 — What is Dolby Vision? | 15 | 13 | 1 | 1 |
| **Total** | **80** | **72** | **7** | **1** |

The block is in good shape: every number that matters (PQ's 0–10,000-nit scale, ≈92 nits at code 0.5, ≈1,000 nits at code 0.75, the 12-bit/15-bit banding comparison, the gamut coverage percentages, the HDR10 recipe, ST 2094-40, Dolby Vision's 2014 debut and ≥99% P3 mastering requirement) checks out. The problems are concentrated in one wrong historical claim about Dolby Vision's layers, and in HLG's backward-compatibility story, which is told more strongly than the standard supports.

## Needs fixing — shortlist, ranked by severity

### 1. WRONG — Ep19, beat 1: Dolby Vision's dual-layer heritage
> "Its heritage is dual-layer: early profiles carried a base layer that any H D R ten display could show, plus an enhancement layer that rebuilt the full-quality picture on top."

The early dual-layer Dolby Vision profiles (Profiles 0, 2 and 4, now deprecated) were built on an **SDR** base layer — that was the compatibility they offered. The HDR10 base layer belongs to Profile 7, the Ultra HD Blu-ray profile (and the deprecated Profile 6). HDR10 also did not exist when Dolby Vision launched in 2014, so no early profile could have been built to be shown by an HDR10 display. [S12, profiles table + Dual layer]
**Proposed correction:** "Its heritage is dual-layer: the first profiles paired a base layer an ordinary S D R display could show with an enhancement layer that rebuilt the full-quality picture on top — and on Ultra H D Blu-ray, that base layer is H D R ten itself."

### 2. IMPRECISE — Ep17, beat 2: "the dark half is literally the S D R curve"
> "And because the dark half is literally the S D R curve, an S D R display does not need to understand any of this: it reads the signal as an ordinary picture, highlights and all, rolled off by the log segment instead of clipped."

Two problems. (a) HLG's lower segment is a square-root (gamma) **camera** curve, designed to be compatible with SDR's gamma curve — it is not literally the SDR display curve, and an SDR display does not "roll off" anything; it simply shows the signal through its own EOTF, and the highlights arrive pre-compressed by the log encoding. (b) The compatibility has a condition the episode never states: HLG is backward compatible with SDR **UHDTV** — a legacy SDR set that cannot interpret BT.2020 color shows desaturated colors and hue shifts, because HLG travels in a Rec. 2020 container. [S5]
**Proposed correction:** "And because the dark half follows the same kind of gamma curve S D R cameras have always used, an S D R display that understands the Rec. twenty twenty container can still show a watchable picture: it reads the signal as an ordinary picture, with the highlights compressed by the log segment instead of clipped."

### 3. IMPRECISE — Ep15, beat 4: HLG backward compatibility, unqualified
> "Because the shadow half matches S D R, H L G is backward compatible: an S D R display can still show a watchable picture."

Same missing qualifier as #2: the compatibility holds for SDR displays that can handle the BT.2020 container; on Rec. 709-only SDR displays the picture shows color distortion (desaturation and hue shifts). [S5]
**Proposed correction:** "Because the shadow half follows the familiar gamma curve, H L G is backward compatible: an S D R display that can handle the Rec. twenty twenty container can still show a watchable picture."

### 4. IMPRECISE — Ep15, beat 2: "sixteen bits are recommended for wide-gamut work"
> "A wider gamut stretches the same bits further apart, so sixteen bits are recommended for wide-gamut work, to keep gradients smooth."

No HDR standard recommends 16 bits for wide-gamut delivery: BT.2100 specifies 10 or 12 bits per sample. 16-bit **half-float** is real, but it is the ACES/production interchange encoding (ACES2065-1 files are 16-bit half-floats), chosen for scene-linear HDR work — not a general recommendation that follows from gamut width. As spoken, the sentence invents a recommendation and misattributes its reason. [S1, S8]
**Proposed correction:** "A wider gamut stretches the same bits further apart — which is why H D R delivery uses ten or twelve bits, and why production formats like Aces store the picture as sixteen-bit half-floats, to keep gradients smooth."

### 5. IMPRECISE — Ep18, beat 1: "the baseline format on every Ultra H D Blu-ray"
> "It became the floor of the whole industry: the baseline format on every Ultra H D Blu-ray, and the one H D R format every H D R display is expected to play."

HDR10 is the mandatory baseline **of the Ultra HD Blu-ray specification** — every HDR disc must carry it and every player must play it — but a minority of Ultra HD Blu-ray discs are SDR-only and carry no HDR10 stream at all, so "on every Ultra HD Blu-ray" overstates it. [S9]
**Proposed correction:** "It became the floor of the whole industry: the mandatory baseline of Ultra H D Blu-ray — every H D R disc carries it, and every player has to play it — and the one H D R format every H D R display is expected to play."

### 6. IMPRECISE — Ep16, beat 4: the mastering peak "travels with it"
> "Content is mastered to a thousand, four thousand, or ten thousand nits, and those numbers travel with it. The display reads them and tone maps the master down to its own peak…"

The PQ signal itself carries no numbers: PQ code values are absolute, but the mastering peak reaches the display as **metadata of the delivery format** (ST 2086 mastering-display metadata and MaxCLL in HDR10; Dolby Vision's metadata). A bare PQ stream has no peak field to read. The sentence as spoken credits PQ itself with carrying them. [S2, S9]
**Proposed correction:** "Content is mastered to a thousand, four thousand, or ten thousand nits, and in formats like H D R ten those numbers travel with it as metadata. The display reads them and tone maps the master down to its own peak — a negotiation that only works because both sides agree on what the code values are."

### 7. IMPRECISE — Ep19, beat 3: HDR10+ metadata "authored in much the same way"
> "H D R ten plus — last episode's subject — does a similar job on the same P Q base: dynamic metadata, scene by scene, authored in much the same way."

The similarity is real, but the authorship differs in kind: Dolby Vision trims are authored by the colorist per target display, whereas HDR10+ (ST 2094-40) metadata is normally **generated from the picture** — per-scene MaxSCL / average-MaxRGB measurements, a luminance distribution histogram, and (in Profile B) Bézier tone-curve parameters for a targeted display peak. It is measured statistics plus curve parameters, not hand-authored trims. [S11, S13]
**Proposed correction:** "H D R ten plus — last episode's subject — does a similar job on the same P Q base: dynamic metadata, scene by scene — but where Dolby's trims are authored by the colorist, H D R ten plus metadata is measured from the picture itself: scene statistics and tone-curve parameters, generated at mastering."

### 8. IMPRECISE (minor) — Ep18, beat 1: who announced HDR10 in 2015
> "In twenty fifteen, the Consumer Technology Association announced it…"

HDR10 was announced on 27 August 2015 by the **Consumer Electronics Association**; the body renamed itself the Consumer Technology Association in November 2015. Same organisation, wrong name for the date. (The episode's own production notes already record this nuance.) [S9]
**Proposed correction:** "In twenty fifteen, the Consumer Electronics Association — the body now called the Consumer Technology Association — announced it…"

---

## Ep15 — What is HDR? (21 claims: 19 correct · 2 imprecise · 0 wrong)

| # | Beat | Claim (short form) | Verdict | Source / note |
|---|---|---|---|---|
| 1 | 1 | HDR video is a package: PQ or HLG transfer functions replace the gamma curve | CORRECT | BT.2100 defines HDR-TV on PQ/HLG instead of the traditional gamma [S1] |
| 2 | 1 | The gamut widens, up to Rec. 2020 | CORRECT | BT.2100's wide gamut is Rec. 2020's [S1] |
| 3 | 1 | Bit depth grows to ten or twelve bits | CORRECT | BT.2100 specifies 10- or 12-bit samples [S1] |
| 4 | 1 | That package is what Rec. 2100 standardizes | CORRECT | [S1] (metadata formats like HDR10/Dolby Vision sit on top; the sentence is about the signal package) |
| 5 | 2 | Rec. 2020 covers 75.8%, DCI-P3 53.6%, Rec. 709 35.9% of visible color | CORRECT | Exact figures for CIE 1931 coverage [S7]. Note: strictly, area of the CIE 1931 xy chromaticity diagram, not a color volume — the standard shorthand, used the same way by the sources |
| 6 | 2 | "Sixteen bits are recommended for wide-gamut work" | **IMPRECISE** | See shortlist #4 |
| 7 | 2 | ACES is the Academy's encoding system, built for this (HDR/WCG) job | CORRECT | Academy system; supports HDR + WCG; ACES2065-1 encloses the full visible gamut [S8] |
| 8 | 3 | PQ is published as SMPTE ST 2084 | CORRECT | Standardized by SMPTE in 2014 [S2] |
| 9 | 3 | PQ values 0–1 map onto 0–10,000 cd/m² (nits) | CORRECT | [S2] |
| 10 | 3 | PQ is built around how we perceive banding | CORRECT | Based on the human visual perception of banding (Barten model) [S2, S3] |
| 11 | 3 | 12-bit PQ shows no visible banding; a power curve to the same range would need 15 bits | CORRECT | Stated almost verbatim in the PQ literature [S2, S4] |
| 12 | 3 | PQ is the engine inside HDR10, HDR10+ and Dolby Vision | CORRECT | PQ is the basis of all three [S2]. Footnote: Dolby Vision Profile 8.4 uses an HLG base layer — a corner case, not a contradiction [S12] |
| 13 | 4 | HLG was developed jointly by the BBC and NHK | CORRECT | [S5] |
| 14 | 4 | HLG: shadows follow gamma, highlights switch to a logarithmic curve ("hybrid") | CORRECT | Lower half gamma, upper half log [S5] |
| 15 | 4 | "Because the shadow half matches SDR, HLG is backward compatible: an SDR display can still show a watchable picture" | **IMPRECISE** | See shortlist #3 |
| 16 | 4 | The HLG format pairs BT.2020 primaries with 10-bit depth | CORRECT | HLG format = HLG transfer + BT.2020 primaries + 10-bit [S5] |
| 17 | 5 | HDR10 carries static metadata: ST 2086 records the mastering display's color volume; MaxCLL = brightest pixel; MaxFALL = brightest average frame | CORRECT | [S9]. Precision note: MaxCLL/MaxFALL are defined in CTA-861.3, not in ST 2086 — the sentence does not claim they are |
| 18 | 5 | HDR10+ makes the metadata dynamic, scene by scene or frame by frame | CORRECT | [S10] |
| 19 | 6 | Dolby Vision launched in 2014 and was the first HDR format available | CORRECT | Introduced 2014, "the first available HDR format" [S12] |
| 20 | 6 | Dolby Vision uses dynamic metadata, per shot or per frame | CORRECT | ST 2094-10 dynamic metadata per scene/frame [S12] |
| 21 | 6 | Some Dolby Vision profiles deliver two layers (base + enhancement); its mastering displays must cover at least 99% of DCI-P3 | CORRECT | Dual-layer profiles exist (Profile 7) [S12]; Dolby's mastering-display requirements: PQ, ≥1,000 cd/m², gamut at least 99% of P3 [S12, S14] |

## Ep16 — What is PQ? (16 claims: 15 correct · 1 imprecise · 0 wrong)

| # | Beat | Claim (short form) | Verdict | Source / note |
|---|---|---|---|---|
| 1 | 1 | PQ began as research at Dolby into how vision responds to light | CORRECT | Developed by Dolby [S2, S3] |
| 2 | 1 | PQ was published as SMPTE standard ST 2084 | CORRECT | [S2] |
| 3 | 1 | PQ is absolute: code 0 is black, code 1 is 10,000 nits, every value is a fixed luminance on every display | CORRECT | PQ is display-referred/absolute, 0–10,000 cd/m² [S2]. (Displays may tone-map in practice; the claim is about what the code values *mean*, which is correct) |
| 4 | 1 | Gamma is relative: the same code can be 100 nits on one screen and 400 on another | CORRECT | Gamma defines a relative shape, not absolute luminance; SDR's 100-nit figure is a reference, not a property of the code. Fair simplification |
| 5 | 2 | Barten's model is the threshold model PQ leans on | CORRECT | PQ was built from Barten's contrast-sensitivity work [S3, S4] |
| 6 | 2 | PQ spends its codes along that threshold; equal code steps track equal perceived steps | CORRECT | Design goal of the curve: steps held at/below the visibility threshold across the range [S3, S4] |
| 7 | 2 | Ten bits of PQ are almost never wasted and almost never leave a step big enough to band | CORRECT | Dolby's own position: 12-bit is visually transparent for noise-free content; 10-bit is acceptable for natural content (camera noise dithers) — the episode's "almost never" hedge matches [S4] |
| 8 | 2 | A plain power curve over the same range would need something like fifteen bits | CORRECT | [S2] |
| 9 | 3 | The PQ function is a rational function — a ratio of polynomials, raised to a power — with constants fitted to the perceptual model | CORRECT | Matches the ST 2084 EOTF's closed form [S2] |
| 10 | 3 | Half code value lands near ninety nits | CORRECT | Recomputed from the ST 2084 formula for this audit: code 0.5 = **92.2 nits** |
| 11 | 3 | Three quarters up the code space is only about a thousand nits | CORRECT | Recomputed: code 0.75 = **983 nits** |
| 12 | 3 | The last quarter of the codes covers 1,000 → 10,000 nits | CORRECT | Recomputed: code 0.75 ≈ 983 nits, code 1.0 = 10,000 nits |
| 13 | 4 | Content is mastered to 1,000, 4,000 or 10,000 nits | CORRECT | The standard mastering peaks in PQ workflows [S9, S12] |
| 14 | 4 | "…and those numbers travel with it. The display reads them and tone maps…" | **IMPRECISE** | See shortlist #6 |
| 15 | 4 | Nothing in the pipeline computes in PQ; no graphics hardware encodes it; there is no PQ texture format or sampler — in Vulkan (every API) the encode is a shader function you write | CORRECT | No fixed-function PQ conversion exists analogous to sRGB formats; HDR presentation paths (Vulkan HDR10 swapchains included) put the transfer function in the shader, and the swapchain color space only labels the result [S15, S16]. Scope note: this is a claim about graphics APIs' conversion hardware, which is the episode's context |
| 16 | 4 | The swapchain color space only labels the result | CORRECT | A color-space selection changes how texels are interpreted, not the texels [S16] |

## Ep17 — What is HLOG? (14 claims: 13 correct · 1 imprecise · 0 wrong)

| # | Beat | Claim (short form) | Verdict | Source / note |
|---|---|---|---|---|
| 1 | 1 | PQ is one of the two transfer functions BT.2100 standardizes; HLG is the other | CORRECT | BT.2100 defines exactly PQ and HLG [S1] |
| 2 | 1 | HLG was developed jointly by the BBC and NHK | CORRECT | [S5] |
| 3 | 1 | HLG was shaped by live broadcast: one signal, sent once, to every screen; no shot-by-shot mastering session | CORRECT | HLG was designed for broadcasting, where per-format metadata is not backward compatible, can go out of sync, and costs bandwidth [S5] |
| 4 | 1 | Like PQ, HLG pairs BT.2020 primaries with ten-bit depth | CORRECT | HLG format: BT.2020 primaries, 10-bit [S5] |
| 5 | 2 | The lower half of the signal follows a gamma curve; the upper half is logarithmic | CORRECT | [S5] |
| 6 | 2 | The handover ("knee") is about halfway up the signal | CORRECT | The two segments join at signal value 0.5 (scene-linear 1/12) in the HLG OETF [S5, S6] |
| 7 | 2 | In the log half, each doubling of light takes the same step of signal | CORRECT | Property of the logarithmic segment [S5] |
| 8 | 2 | "The dark half is literally the S D R curve… an S D R display reads the signal as an ordinary picture, highlights and all, rolled off by the log segment instead of clipped" | **IMPRECISE** | See shortlist #2 |
| 9 | 3 | HLG is scene-referred and relative: a code value is not a number of nits | CORRECT | HLG encodes relative scene light [S5, S6] |
| 10 | 3 | HLG is produced against a nominal reference and the display maps it to its own peak | CORRECT | BT.2100 HLG reference nominal peak luminance is 1,000 cd/m²; rendering scales to the display's peak [S1, S6] |
| 11 | 3 | The OOTF's system gamma grows with the display's peak brightness, so a brighter screen renders the same signal with more contrast | CORRECT | γ_system = 1.2 + 0.42·log₁₀(Lw/1000) — 1.2 at 1,000 nits, rising with peak luminance [S6] |
| 12 | 3 | HLG carries no metadata — not per-scene, not static, none | CORRECT | HLG does not use metadata [S5, S6] |
| 13 | 4 | PQ is absolute and display-referred, built for mastered content; HLG is relative and scene-referred, built for live broadcast | CORRECT | The standard characterisation of the two BT.2100 systems [S1, S5] |
| 14 | 4 | The SDR viewer of an HLG broadcast sees a decent picture, not the picture a dedicated SDR grade would give | CORRECT | Compatibility picture is acceptable by design (subject to the BT.2020 caveat in #8); a dedicated SDR grade is a separate, optimised production [S5] |

## Ep18 — What is HDR10 and HDR10+? (14 claims: 12 correct · 2 imprecise · 0 wrong)

| # | Beat | Claim (short form) | Verdict | Source / note |
|---|---|---|---|---|
| 1 | 1 | HDR10 was announced in 2015 by the Consumer Technology Association | **IMPRECISE** (minor) | See shortlist #8 — announced 27 Aug 2015 by the Consumer *Electronics* Association, renamed CTA that November [S9] |
| 2 | 1 | HDR10 is a profile: PQ (ST 2084) + Rec. 2020 color + 10 bits + metadata | CORRECT | The HDR10 Media Profile definition [S9] |
| 3 | 1 | The recipe was open and free for anyone to build to | CORRECT | HDR10 is open and royalty-free [S9] |
| 4 | 1 | "The baseline format on every Ultra H D Blu-ray" | **IMPRECISE** | See shortlist #5 |
| 5 | 1 | HDR10 is the one HDR format every HDR display is expected to play | CORRECT | HDR10 is the universal baseline across HDR displays and platforms [S9] |
| 6 | 2 | ST 2086 describes the mastering display: its RGB primaries, white point, and brightest and darkest light it could show | CORRECT | ST 2086 = mastering display color volume: primaries, white point, min/max luminance [S9] |
| 7 | 2 | MaxCLL is the single brightest pixel in the film; MaxFALL is the brightest frame average | CORRECT | Standard definitions [S9]. Precision note: both are defined in CTA-861.3 (carried with the ST 2086 data), which the episode does not contradict |
| 8 | 2 | The metadata touches no pixel; a PQ picture is absolute, up to 10,000 nits | CORRECT | [S2, S9] |
| 9 | 2 | The display tone-maps using the metadata — mastering peak and content peak against its own peak — instead of guessing (clip everything, or squash everything) | CORRECT | This is the documented role of ST 2086 + MaxCLL/MaxFALL in display tone mapping [S9]. The clip-or-squash pair is a fair statement of the no-metadata defaults |
| 10 | 3 | In 2017 Samsung, Panasonic and 20th Century Fox formed an alliance around HDR10+ | CORRECT | The three founded HDR10+ Technologies LLC on 28 Aug 2017 [S10]. Completeness note: HDR10+ itself was first announced in April 2017 by Samsung with Amazon Video — the episode's sentence is about the alliance, which is correctly dated and attributed |
| 11 | 3 | HDR10+'s dynamic metadata is standardised as ST 2094-40, open and royalty-free like HDR10 | CORRECT | [S10]. Nuance: royalty-free, but the specification is distributed through the HDR10+ adopter/certification programme rather than published openly — "open" here means the licensing model, as with HDR10 |
| 12 | 3 | At mastering, every scene gets metadata: its brightest pixel, its average brightness, how its light is spread between dark and bright, and parameters for the tone curve itself | CORRECT | ST 2094-40 carries MaxSCL, average MaxRGB, the distribution-MaxRGB histogram, and (Profile B) Bézier tone-curve parameters plus a targeted display peak [S11]. Precision note: "brightest pixel" = the per-component MaxSCL values, and "average brightness" = the average of per-pixel MaxRGB — plain-language equivalents, not errors |
| 13 | 3 | The metadata updates at every cut and the display re-draws its curve for the scene it is showing | CORRECT | HDR10+ metadata is scene-by-scene or frame-by-frame [S10] |
| 14 | 4 | HDR10+ is HDR10 plus a layer: the same PQ picture and static metadata underneath; an HDR10-only display ignores the extra layer and plays the stream correctly | CORRECT | HDR10+ is additive dynamic metadata on an HDR10 base; HDR10-only displays ignore it [S10]. (The "layer" is metadata carried as SEI data, not a second picture layer — the episode uses the word for the metadata, and says so) |

## Ep19 — What is Dolby Vision? (15 claims: 13 correct · 1 imprecise · 1 wrong)

| # | Beat | Claim (short form) | Verdict | Source / note |
|---|---|---|---|---|
| 1 | 1 | Dolby Vision launched in 2014, the first HDR format on the market | CORRECT | Introduced 2014, "the first available HDR format" [S12] |
| 2 | 1 | It reached the market before HDR10 existed | CORRECT | HDR10 was announced in 2015 [S9, S12] |
| 3 | 1 | The base signal is the same ST 2084 PQ, "in its fullest form at twelve bits" | CORRECT | Dolby Vision includes PQ, up to 12-bit for some profiles (FEL) [S12]. Note: most delivered Dolby Vision is 10-bit at the decoder (Profiles 5/8), and Profile 5 uses Dolby's IPTPQc2 color encoding — the sentence's "fullest form" hedge keeps it accurate |
| 4 | 1 | "Its heritage is dual-layer: early profiles carried a base layer that any H D R ten display could show, plus an enhancement layer…" | **WRONG** | See shortlist #1 — the early dual-layer profiles (0/2/4) had **SDR** base layers; the HDR10 base layer is Profile 7 (Ultra HD Blu-ray) / deprecated Profile 6 [S12] |
| 5 | 1 | Most delivery today is a single layer of PQ plus metadata | CORRECT | Streaming delivery is dominated by single-layer profiles (5, 8) [S12] |
| 6 | 1 | Dolby Vision metadata is authored shot by shot | CORRECT | Dynamic metadata per shot or frame; L2/L8 trims manually generated per frame or scene [S12] |
| 7 | 2 | The mastering system measures every scene: brightest pixel, averages, color volume (analysis) | CORRECT | Dolby Vision analysis generates per-shot L1 metadata (min / average / max) before trims are authored [S12, S13] |
| 8 | 2 | The colorist authors trims on top of the measurements — scene by scene, in the fullest form shot by shot or frame by frame — for lesser displays' peak brightness and gamut, checked against real target displays | CORRECT | Trims are defined per target display (nits + color space) and authored/reviewed against target displays via the Content Mapping Unit [S12, S13] |
| 9 | 2 | At home the set reads the trims for its class of display; tone mapping still happens in the TV but follows the colorist's map | CORRECT | [S12, S13] |
| 10 | 3 | HDR10+ does a similar job on the same PQ base: dynamic metadata, scene by scene | CORRECT | [S10] |
| 11 | 3 | HDR10+ metadata is "authored in much the same way" as Dolby Vision's | **IMPRECISE** | See shortlist #7 |
| 12 | 3 | HDR10+ is an open, royalty-free standard; Dolby Vision is Dolby's (proprietary) | CORRECT | [S10, S12] |
| 13 | 3 | The badge split on TV boxes (some one system, some the other, a few both) is a licensing/manufacturer decision, not a technical limit of the set | CORRECT | Consistent with the licensing record (e.g. Samsung's non-adoption of Dolby Vision is a business position); stated as market framing, and accurate as such [S10, S12] |
| 14 | 4 | Dolby Vision is a licensed, certified ecosystem end to end: Dolby's authoring tools, certified mastering displays, licensed decoders, displays tuned/certified against Dolby's targets | CORRECT | Dolby Vision is a proprietary, licensed solution with certification for devices and defined mastering-display requirements [S12, S13, S14] |
| 15 | 4 | "P Q is a curve: a standard, free for anyone to use" (vs. Dolby Vision as a product built on it) | CORRECT | PQ is the open SMPTE standard underneath the royalty-free HDR10 profile [S2, S9]. Footnote: SMPTE sells the ST 2084 document itself; "free to use" refers to implementing the curve/format, which is the sentence's meaning |

## Sources

- **[S1]** ITU-R BT.2100 (Rec. 2100) — PQ/HLG transfer functions, Rec. 2020 gamut, 10/12-bit, HLG nominal peak 1,000 cd/m²: https://en.wikipedia.org/wiki/BT.2100
- **[S2]** Perceptual Quantizer / SMPTE ST 2084 — 0–10,000 cd/m², Barten basis, 12-bit transparency, 15-bit power-curve comparison, EOTF formula (used to recompute the code-value anchors): https://en.wikipedia.org/wiki/Perceptual_quantizer
- **[S3]** SMPTE ETIA 2015 session report — Dolby's Scott Miller on PQ as a 12-bit curve fit to Barten's observations over 0–10,000 nits: https://www.smpte.org/blog/etia-2015-introduction-image-quality?hs_amp=true
- **[S4]** "UHD and HDR — the Dolby View," The Broadcast Bridge (Patrick Griffis, Dolby) — 12-bit needed for noise-free content, 10-bit acceptable for natural content: https://www.thebroadcastbridge.com/content/entry/5857/uhd-hdr-dolby-view?cat_id=
- **[S5]** Hybrid log–gamma — BBC/NHK, ARIB STD-B67, lower-half gamma / upper-half log, SDR-UHDTV compatibility and its BT.2020 limitation, no metadata, HLG format = BT.2020 + 10-bit: https://en.wikipedia.org/wiki/Hybrid_Log-Gamma
- **[S6]** EBU R 167 HLG Display Adaptation Calculator documentation — BT.2100-3 / BT.2390-12 system gamma γ = 1.2 + 0.42·log₁₀(Lw/1000), relative scene light: https://qc.ebu.io/apps/r167/
- **[S7]** Rec. 2020 — CIE 1931 coverage: Rec. 2020 75.8%, DCI-P3 53.6%, Rec. 709 35.9%: https://en.wikipedia.org/wiki/Rec._2020
- **[S8]** Academy Color Encoding System — ACES2065-1 encloses the visible gamut; ACES files encoded in 16-bit half-floats: https://en.wikipedia.org/wiki/Academy_Color_Encoding_System
- **[S9]** HDR10 — announced 27 Aug 2015 by the Consumer Electronics Association (now CTA); PQ + BT.2020 + 10-bit; ST 2086 + MaxCLL/MaxFALL (CTA-861.3); mandatory baseline of Ultra HD Blu-ray; royalty-free: https://cinemaconfig.com/reference/hdr10 and https://lexikon.andresmarder.com/en/hdr10
- **[S10]** HDR10+ — announced Apr 2017 (Samsung + Amazon Video); HDR10+ Technologies LLC founded 28 Aug 2017 by Samsung, Panasonic, 20th Century Fox; ST 2094-40; royalty-free; backward compatible with HDR10: https://en.wikipedia.org/wiki/HDR10%2B
- **[S11]** HDR10+ metadata format (ST 2094-40) — MaxSCL, average MaxRGB, distribution-MaxRGB percentiles, targeted display luminance, Bézier curve data (Profile B): https://deepwiki.com/quietvoid/hdr10plus_tool/3.1-hdr10+-metadata-format
- **[S12]** Dolby Vision — introduced 2014, first available HDR format; PQ + ST 2086 + ST 2094-10; profiles table (early dual-layer profiles 0/2/4 = SDR base; Profile 7 = Ultra HD Blu-ray dual layer; Profile 6 = HDR10, deprecated); mastering-display requirements incl. gamut ≥ 99% of P3; proprietary/licensed: https://en.wikipedia.org/wiki/Dolby_Vision
- **[S13]** Dolby Vision for Content Creators (Dolby Professional) — HDR master → shot-by-shot analysis → colorist trims against target displays via the Content Mapping Unit; Tier 1 reference display guidance: https://professional.dolby.com:443/content-creation/dolby-vision-for-content-creators/
- **[S14]** Dolby Vision Content Delivery for Home Distribution Specification v3.4 (Dolby) — master graded on a display of ≥1,000 nits, P3 gamut, PQ EOTF; L0/L1/L2 metadata structure: https://professional.dolby.com/siteassets/pdfs/dolbyvisioncontentdeliveryhomedistributionspecificationv3_4.pdf
- **[S15]** Khronos, "Vulkan, Forging Ahead" (Vulkan 1.4 launch deck) — HDR output steps put the transfer function in the shaders; metadata via vkSetHdrMetadataEXT: https://www.khronos.org/developers/linkto/vulkan-forging-ahead-siggasia24
- **[S16]** wgpu `SurfaceColorSpace` documentation — the shader applies the encoding transfer for every color space except sRGB texture formats, where the hardware encodes: https://wgpu.rs/doc/wgpu/enum.SurfaceColorSpace.html

*Audit prepared Dec 7, 2026. No episode files were modified.*
