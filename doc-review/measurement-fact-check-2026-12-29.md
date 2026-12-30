# Measurement Section Fact Check — Ep84–88 (Dec 29, 2026)

Method: the Light/Cameras/Screens/Paint method — one claim per
independently checkable assertion in the recorded narration (script.md,
which each episode's header confirms was used verbatim from the
owner-approved draft; the English subtitle track,
subtitles/<slug>.en.srt, was spot-checked against it and carries the
flagged lines verbatim), recomputed where computable, checked against
primary/authoritative sources where a claim turns on a verifiable fact
(CIE/Wikipedia colorimetry records for the 1931/1964 observers, Wang,
Bovik, Sheikh & Simoncelli 2004 for PSNR/SSIM, Mahy et al. 1994 and
CIE Publication 142-2001 / Sharma, Wu & Dalal 2005 for Delta E,
ITU-R BT.2124-0 (01/2019) for ΔE ITP, CIE 015 special metamerism
index definitions, and TFTCentral's Pointer's-gamut study — the
episodes' governing source per their source.md files — for gamut
coverage). Framing and evaluation lines are counted once each.
Cross-references were checked against the CURRENT 172-episode order
in files/build-tools/sections.json: Measurement is Ep84–88, preceded
by Ep83 Kubelka-Munk (Paint) and followed by Ep89 Image Codec
Fundamentals (Image Codecs).

## Totals

**157 claims — 151 CORRECT · 5 IMPRECISE · 1 WRONG**

| Episode | Claims | Correct | Imprecise | Wrong |
|---|---|---|---|---|
| Ep84 What is Measurement? | 34 | 32 | 2 | 0 |
| Ep85 What is PSNR? | 33 | 31 | 1 | 1 |
| Ep86 What is Delta E? | 34 | 33 | 1 | 0 |
| Ep87 What is Metamerism? | 27 | 27 | 0 | 0 |
| Ep88 What is Gamut Coverage? | 29 | 28 | 1 | 0 |

Cleanest episode: Ep87 Metamerism (every checkable claim verified,
including the CIE special metamerism index procedure, the
field-size metamerism term, and both of its backward references —
to Ep84's standard observer and to the Paint section, Ep78–83).
The section's measurement science is otherwise sound throughout:
the PSNR definition and its 30–50 dB band, the SSIM boat
demonstration, the Mahy 2.3 re-measurement, the CIEDE2000 five
corrections, the ΔE ITP 720 scaling, and all three Pointer's-gamut
percentages recompute or source-verify exactly (see Verified
highlights). The one WRONG item is a series-structure casualty
(renumbering), not a measurement error — the same defect class as
the Screens and Paint registers.

## WRONG — itemized for the owner's rulings pile (narration untouched)

1. **Ep85 beat 1:** "Every codec episode in this series made the
   same promise in different words: the same picture, for fewer
   bits." — Past tense, and false in the current order. At Ep85 no
   codec episode has happened yet: Image Codecs is Ep89–95 and
   Video Codecs is Ep96–101, both *after* Measurement (Ep84–88).
   The line is a survivor of the locked 108-episode map (Dec 21,
   2026; the script header still cites it, Episodes 89–93) in
   which the codec sections preceded Measurement; the Dec 24–28
   restructures moved Measurement ahead of them, falsifying the
   back-reference. The recorded English subtitle track carries it
   verbatim (psnr.en.srt, first narration line; re-verified in
   place Dec 29, 2026). Recorded, not fixed; the owner's ruling is
   still owed. Any re-record should be decided together with
   Ep85's length-gate ruling (§ Trim sketches) so beat 1 is
   recorded once — a forward-looking reframe ("Every codec episode
   to come will make the same promise…") preserves the beat's
   function without a structural change.

## IMPRECISE — itemized for the owner's rulings pile

1. **Ep84 beat 3:** "Every tristimulus value ever since is computed
   through those curves." — True of the 1931 2° observer only.
   Tristimulus values under the supplementary observer are computed
   through the 1964 10° curves — which the same beat introduces
   two sentences later. An over-broad absolute placed immediately
   before its own exception.
2. **Ep84 beat 3 close:** the eye inside every measurement is "an
   average of seventeen people from the nineteen twenties, chosen
   once and never re-measured." The 1931 observer has indeed never
   been *replaced*, but color matching was re-measured: the 1964
   10° observer the episode itself cites rests on new experiments
   (Stiles & Burch; Speranskaya — 49 observers), and later
   re-measurements exist without displacing the standard. "Never
   re-measured" overstates "never superseded," and contradicts
   the beat's own 1964 sentence.
3. **Ep85 beat 4:** SSIM's average is "a score between zero and
   one, where one means identical." SSIM's range is −1 to 1:
   negative values occur for anti-correlated structure. In
   practice natural-image distortions score 0–1 (the five boats
   run 0.69–0.99), so the simplification is harmless on the
   episode's own example, but as a statement of the scale it
   truncates the bottom half.
4. **Ep86 beat 4:** CIEDE2000 "miscounts even ordinary blue at
   television brightness." The sourced claim (the episode's own
   source.md, quoting Wikipedia's Color difference / BT.2124
   discussion) is specific: "even in BT.709 blue primary
   CIEDE2000 is underpredicting the error." The narration drops
   both the specificity (the BT.709 blue *primary*) and the
   direction (*under*predicting), leaving a generic "ordinary
   blue… miscounts" that a listener cannot check and that reads
   as a blanket blue failure rather than one primary's
   underprediction. The companion limits in the same sentence —
   not reliable below 1 cd/m², not verified above 100 cd/m² —
   are verbatim-correct.
5. **Ep88 beat 2:** "a quarter of the colors the physical world
   produces sit outside s R G B." Recomputed from the episode's
   own verified figure two sentences earlier: 100 − 69.4 =
   **30.6%** of Pointer's gamut lies outside sRGB — closer to a
   third than a quarter. The "quarter" understates the gap the
   beat is arguing for by 5.6 points.

## Cross-references — verified in place against the 172 order

- **Ep84 beat 4 close** ("the rest of this section… the next
  episodes open them one at a time") — PSNR (Ep85), Delta E
  (Ep86), Metamerism (Ep87) and Gamut Coverage (Ep88) follow in
  that order. ✓
- **Ep85 beat 4 close** ("not how far apart two pictures are, but
  how different two colors look… a metric of its own — and a
  fifty-year argument") — Delta E is the next episode (Ep86);
  1976→2019/2026 is the ~fifty-year span the episode recounts. ✓
- **Ep86 beat 3** ("The series has been somewhere brighter") and
  **beat 4** ("the wide gamuts of the HDR episodes") — HDR is
  Ep15–21, well before Measurement. ✓
- **Ep86 beat 4 close** ("The next episode is about what happens
  when the light, or the eyes, change") — Metamerism (Ep87)
  follows, and is exactly that. ✓
- **Ep87 beat 2** ("arithmetic the series met at the very
  beginning") — the spectrum-to-three-numbers crush is Color
  Fundamentals material (Ep1–6). ✓
- **Ep87 beat 4** ("The measurement episode introduced the
  standard observer") — Ep84 beat 3, three episodes back. ✓
- **Ep87 beat 4 close** ("The Paint section mixed pigments to
  match") — Paint (Ep78–83) immediately precedes Measurement. ✓
- **Ep88 beats 1/4** ("A gamut, from the earlier episodes";
  "the way the measurement episode taught") — gamuts are treated
  from Ep14 (DCI-P3) onward, and Ep84 is the section opener. ✓
- **Ep88 beat 4** ("a delta E under one light, a P S N R on one
  picture, a match for one observer") — Ep86, Ep85 and Ep87
  respectively, all inside the section just presented. ✓
- The one falsified reference is Ep85 beat 1's codec
  back-reference (WRONG 1, above). No spoken episode *numbers*
  occur anywhere in the section's narration, so no numeric
  citation was available to be falsified.

## Verified highlights (recomputed or primary-sourced)

- Ep84: Wright (Imperial College, 10 observers) + Guild
  (National Physical Laboratory, 7) = **17 observers** ✓; 1931
  adoption, 2° field ≈ a thumbnail at arm's length ✓; 1964
  supplementary 10° observer ✓; the light/object/observer triad
  as the three components of a color specification ✓; tristimulus
  colorimeter (3–4 filter channels approximating the color-matching
  functions, direct XYZ, fast/cheap, spectral-mismatch failure on
  spiky LED/laser spectra), reflectance/transmittance
  spectrophotometer (spectral fingerprint; color under any
  illuminant computable from curve + illuminant), and
  spectroradiometer (spectrum of the light itself) correctly
  distinguished ✓; 45/0 and diffuse geometries, white-tile
  calibration, D65/tungsten condition-dependence ✓.
- Ep85: PSNR = 10·log₁₀(MAX²/MSE), MAX = 255 at 8 bits, MSE = 0 ⇒
  infinite, typical lossy 8-bit range **30–50 dB** — all verbatim
  against the standard reference ✓ (recomputed form). Wang,
  Bovik, Sheikh & Simoncelli (IEEE Trans. Image Processing,
  2004): Fig. 2 alters the 8-bit "Boat" image five ways, each
  adjusted to **MSE = 210** — mean shift (MSSIM 0.9900), contrast
  stretch (0.9168), salt-and-pepper noise (0.7748), blur (0.7052),
  JPEG (0.6949). The episode's five damages, its "brightened
  almost untouched," and its beat-4 ordering (brightened near the
  top, blurred and compressed falling away) all match the paper's
  caption values ✓. SSIM's luminance × contrast × structure
  window product ✓.
- Ep86: ΔE from German *Empfindung* ✓; the family's design
  anchor "1.0 = a JND" ✓ (with the episode itself reporting the
  CIE76 exception); CIE76 = Euclidean distance in CIELAB,
  √((ΔL\*)² + (Δa\*)² + (Δb\*)²) ✓ (recomputed form); Mahy, Van
  Eycken & Oosterlinck (1994) and the **≈2.3** CIE76 JND ✓;
  CIE94's L/C/H split with chroma-growing weights (S_C =
  1 + 0.045C, S_H = 1 + 0.015C) and its graphic-arts (k_L = 1) /
  textiles (k_L = 2) parameter sets ✓; CIEDE2000 (CIE
  Publication 142-2001) and its **five corrections** — lightness,
  chroma and hue weighting functions, the near-neutral a\*-axis
  (G-factor) adjustment, and the blue-region rotation term R_T
  near hue 275°, where the earlier formulas overestimated
  differences ✓; "twenty-some steps… not a distance in any honest
  geometric sense" ✓ (the formula runs ~20 steps and violates the
  triangle inequality); ΔE ITP per ITU-R BT.2124-0 (01/2019):
  abandons Lab for display-referred ICtCp, ITP rescaling
  (I = I, T = 0.5C_T, P = C_P), distance × **720** so that 1 =
  the potential of a just-noticeable difference under the most
  sensitive adaptation state ✓ — the episode's "most critical
  viewing the standard can define" follows the Recommendation's
  own framing.
- Ep87: metamer definition (different spectra, identical
  tristimulus values for one illuminant/observer) ✓; the
  many-to-one spectrum→3-numbers crush and its guarantee of
  collisions ✓; reflectance × illuminant product and illuminant
  metamerism ✓; the CIE **special metamerism index** — pair
  matched under the reference illuminant, color difference
  recomputed under a test illuminant — stated exactly ✓;
  observer metamerism factors (cone pigment variation, lens
  yellowing with age, L:M cone balance) ✓; **field-size
  metamerism** is the attested term for the 2°/10° disagreement ✓.
- Ep88: Pointer (Color Research & Application, 1980), 4,089 real
  surface samples ("thousands," as the narration hedges it) ✓;
  TFTCentral (Jansen, updated Feb 19, 2014) coverage of Pointer's
  gamut, CIE 1931 xy: **sRGB 69.4%, DCI-P3 86.9%, Rec. 2020
  99.9%** ✓ — all three read back against the study in place;
  DCI-P3 in CIE 1976 u′v′: **85.5%** ✓ (same study, same page).
  The xy-stretches-greens/crushes-blues charge against the
  diagram ✓ (MacAdam); coverage ≠ overlap — coverage counts
  only the reference's enclosed share and is silent about a
  triangle's excess outside it ✓ (the standard distinction, and
  the episode's own source.md records the flagged area-vs-volume
  recomputation disagreement — colour-science's 3D Monte Carlo
  sRGB 82.07% / DCI-P3 88.30% — which is precisely why the
  narration's framing of its figures as xy-diagram areas
  matters, and why it holds).

## Narration word counts

Counting rule: the spoken text of script.md only — the four
quoted narration blocks per episode, whitespace-split, spoken
forms counted as written ("two hundred and fifty-five" = 4 words;
spaced acronym letters each count). Headers, beat titles, clip
notes and the production preamble are excluded. (The .en.srt
tracks count lower because subtitles carry the display form —
digits and unspaced acronyms — not because narration differs.)

Length standard: ~450 words standard, ~530 complex, hard cap
~660; nothing over 5:00 staged without the owner's per-episode
override. All five scripts are ~790-word template episodes and
all five estimated durations exceed the ceiling.

| Episode | Words | by beat | Est. duration (given) | Implied rate |
|---|---|---|---|---|
| Ep84 Measurement | **758** | 176 / 195 / 195 / 192 | ~5:49 | 130.3 wpm |
| Ep85 PSNR | **816** | 183 / 187 / 208 / 238 | ~6:05 | 134.1 wpm |
| Ep86 Delta E | **783** | 187 / 163 / 219 / 214 | ~6:02 | 129.8 wpm |
| Ep87 Metamerism | **768** | 169 / 190 / 211 / 198 | ~5:44 | 134.0 wpm |
| Ep88 Gamut Coverage | **817** | 207 / 211 / 211 / 188 | ~6:10 | 132.5 wpm |

Section total: **3,942 words**. Every episode is over the ~660
hard cap as well as over 5:00 — a trim (not a split) is the
standing preference, since a split renumbers everything
downstream of Ep88.

## Trim sketches (proposals only — narration untouched)

Targets are computed at each episode's own measured rate:
target words = current words × 300 s ÷ current duration, i.e.
the largest narration that lands at exactly 5:00; sketches cut
to that figure. In production, cutting slightly past it
(~10 words) buys headroom against rate drift.

| Episode | Words now | Target ≤5:00 | Words to cut |
|---|---|---|---|
| Ep84 Measurement | 758 | 652 | **106** (14.0%) |
| Ep85 PSNR | 816 | 671 | **145** (17.8%) |
| Ep86 Delta E | 783 | 649 | **134** (17.1%) |
| Ep87 Metamerism | 768 | 670 | **98** (12.8%) |
| Ep88 Gamut Coverage | 817 | 662 | **155** (18.9%) |

- **Ep84 Measurement — cut 106** (B1 −22 → 154; B2 −28 → 167;
  B3 −30 → 165; B4 −26 → 166). B1: compress the opening
  inventory ("every X Y Z triple, every gamut percentage, every
  claim a display box makes") and state the coat metaphor once
  instead of twice. B2: tighten the colorimeter's job description
  (the white-point example can go — the spiky-spectrum failure
  cannot) and the spectrophotometer's "or passes through"
  elaboration. B3: compress the dark-room staging (circle,
  lamps, adjustment) to one sentence — keep 17 observers, 1931,
  2°, the 1964 10° addition intact; if the owner rules on
  IMPRECISE 1–2, both fixes land inside this same beat's
  re-record at no extra length. B4: the four conditions
  (light / observer / geometry / calibration) stay as a list;
  cut the "trusted from last month" aside and shorten the
  two-laboratories parable.
- **Ep85 PSNR — cut 145** (B1 −30 → 153; B2 −35 → 152; B3 −35 →
  173; B4 −45 → 193). B1: the MSE build-up can lose its
  "so positive and negative errors cannot cancel" gloss
  (squaring's purpose returns implicitly in B3); if the owner
  rules on WRONG 1, its forward-looking reframe is length-neutral
  and lands in this same pass. B2: the three virtues
  (cheap / unambiguous / smooth) stay, but the
  standards-papers-contracts triad compresses to one item.
  B3: keep all five boats and the MSE = 210 tuning — they are
  the episode's verified core — and cut the flat-sky/busy-texture
  aside to a single clause. B4 (the longest beat in the
  section): SSIM's three comparisons stay; the closing
  "what PSNR is still for" restates B2's inside-one-encoder
  point almost verbatim and is the section's clearest
  redundancy — compress it by half.
- **Ep86 Delta E — cut 134** (B1 −25 → 162; B2 −30 → 133;
  B3 −40 → 179; B4 −39 → 175). B1: compress the factory
  framing and the "space refusing to cooperate" preview — the
  four-formula roadmap stays. B2: keep the formula, the yellow /
  grey / blue non-uniformity triad and Mahy's 2.3; cut the
  "ruler's first mark" restatement of the same point. B3: the
  densest beat — CIE94's mechanism can lose the
  graphic-arts/textiles aside's second clause, and CIEDE2000's
  five corrections can be enumerated without the "failure data"
  framing sentence; keep the five-correction list and the blue
  rotation term verbatim in substance. B4: keep the 1 / 100
  cd/m² limits and the full ΔE ITP construction (ICtCp, ITP,
  ×720, JND = 1); cut the "new continent" restatement of the
  1976 ambition, which B1 already made. If the owner rules on
  IMPRECISE 4, restoring "BT.709 blue primary…
  underpredicting" costs ~4 words inside this beat's allowance.
- **Ep87 Metamerism — cut 98** (B1 −18 → 151; B2 −25 → 165;
  B3 −28 → 183; B4 −27 → 171). The lightest trim in the
  section. B1: the swatch story stays whole in outline; cut
  "Nothing faded. Nothing changed hands." to one of the two.
  B2: the shopping-list analogy can go — the crush arithmetic
  carries the point alone; keep the screen-as-metamer passage
  intact. B3: keep the reflectance × illuminant mechanism and
  the special metamerism index procedure verbatim in substance;
  compress the lamp-change catalogue (daylight/tungsten/LED) to
  two examples. B4: the three observer-variation causes
  (pigments / lens / cone balance) compress to one sentence;
  keep field-size metamerism and the Paint callback — both
  verified cross-references.
- **Ep88 Gamut Coverage — cut 155** (B1 −35 → 172; B2 −35 →
  176; B3 −40 → 171; B4 −45 → 143). The heaviest trim, and the
  section's most redundant episode: B4 restates B1's box claim
  and B3's coverage point at length. B1: cut the
  "printed with the confidence of a benchmark" staging and state
  the three condition-questions (of what / how / which shape)
  once. B2: keep Pointer, 1980, and all three verified
  percentages (69.4 / 86.9 / 99.9) untouched; compress the
  sample-type catalogue (paint, fabric, skin, foliage…) and —
  if the owner rules on IMPRECISE 5 — "a quarter" becomes
  "nearly a third" at zero length cost in this same pass.
  B3: all three misleading ways stay (area vs volume, diagram
  choice with the 86.9 / 85.5 pair, coverage vs overlap); cut
  the "ranking can shuffle" elaboration. B4: compress the
  section-close moral by half — the paperwork reading of
  "100% DCI-P3" and the 86.9 callback stay, the
  what/who/whose litany can be stated once instead of twice.

*Register prepared Dec 29, 2026 as part of the Measurement
section preparation program. No narration was changed; every
item above is a ruling for the owner, in the standing
rulings-pile form.*
