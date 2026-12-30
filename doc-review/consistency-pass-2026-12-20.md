# Cross-Section Consistency Pass — Dec 20, 2026

Against the FINAL 88-episode order (order of record:
`optics-light-split-plan-2026-12-20.md`). Scope: all script drafts in
`files/doc-review/`. Produced episode folders, `sections.json` and
production records were NOT touched.

## 1. Renumbering — DONE

48 draft files renamed (filename prefix + header + every in-text episode
reference, each resolved by TOPIC against the final table, never by blind
numeric shift). ~450 in-text references updated across the set. Photography
(Ep25–29, 31–33) and Light (Ep86, Ep87) drafts verified already at final
numbers. The Ep21A draft stays Ep21 (its OpenEXR references fixed to 51).

- Codecs: ep24→46 Image Codec Fundamentals · ep25→47 TGA/JPEG/PNG ·
  ep26→48 Hardware · ep27→49 BC7 · ep28→53 Video Codec Fundamentals ·
  ep29→54 H.264 · ep30→55 H.265 · ep31→56 VP9 · ep32→57 AV1 ·
  ep22→51 OpenEXR
- Measurement: ep48→65 · ep49→66 PSNR · ep50→67 Delta E · ep51→68
  Metamerism · ep52→69 Gamut Coverage
- Alpha: ep28→34 · ep29→35 Painter's · ep30→36 Porter-Duff · ep31→37
  Premultiplied · ep32→38 Blend Modes · ep33→39 Linear vs Gamma
- Software: ep34→40 OCIO · ep35→41 ACES · ep36→42 Resolve · ep37→43
  Blender · ep38→44 Unreal · ep39→45 ICC
- Paint: ep54→60 CMYK · ep55→61 Ink vs Paint · ep56→62 Yellow vs Green ·
  ep57→63 RYB · ep58→64 Kubelka-Munk
- Filtering: ep64→70 Point Sampling · ep65→71 Bilinear · ep66→72
  Mipmapping · ep67→73 Trilinear · ep68→74 Anisotropic
- Anti-Aliasing: ep69→75 Aliasing · ep70→76 Supersampling · ep71→77 MSAA ·
  ep72→78 FXAA · ep73→79 TAA
- Convolution: ep74→80 Kernel · ep75→81 Gaussian Blur · ep76→82
  Sharpening · ep77→83 Edge Detection · ep78→84 Bilateral Filter
- Rainbow: ep29 (Dec 4 draft) → ep88

Deliberately left as historical citations (annotating them is the owner's
call): Ep62 cites the paint plan's own "Ep71 in the plan's numbering";
Ep40 cites the software plan's "43–48"; Ep88 lines 9–10 keep the dated
Dec 4, 2026 record ("29-episode order", "Ep11 split (Dec 4)").

## 2. Closing lines — DONE (the two mandated fixes)

- **Ep84 Bilateral Filter** no longer closes the series. Beat 4's ending
  now reads: "…That closes the convolution section: five episodes of small
  grids moving over pixels, each one somebody's answer to a picture that
  did not look right. One stretch of the series remains — the light
  itself, and what it does before any of this machinery gets to it. That
  is where we go next." Header/placement notes adjusted to match; the
  change is documented in its Draft facts (item 5), which also records
  that the series now closes with Ep88.
- **Ep88 Rainbow** closes the series for real. Its Dec 4 closing —
  "The series began with color being complicated. It ends with a
  raindrop taking sunlight apart, and geometry putting it back together
  as an arc of light." — is TRUE again at position 88 and was KEPT
  verbatim; no edit made. (Its placement line's predecessor was updated
  to Ep87 Absorption.)

## 3. Wikipedia mapping — DONE

`wikipedia-mapping-2026-12-20.md`: 52 existing rows renumbered by topic;
12 rows added (Ep25 Reflection, 26 Refraction, 27 Diffraction,
28 Interference, 29 Polarization, 30 Optics and Lenses [produced],
31 Exposure, 32 F-Number, 33 White Balance, 85 Light and Perception
[produced], 86 Scattering, 87 Absorption), harvested from the drafts'
Draft facts / produced episodes' source.md. Rows now run continuously
25–88: **64 mapped episodes**. Gaps summary renumbered and extended to
17 items (new: Ep30 and Ep85 are composite multi-article episodes with no
single Wikipedia primary; Ep86's closing rendering beat is not from its
Wikipedia bases; Ep87's lemon account has no single fetched source).

## 4. Duplicated beats — verified, all policed pairs HOLD

- **Ep8 vs Ep39 (Linear vs Gamma):** Ep39 does not re-teach Ep8 beat 3;
  it recalls the warning in one breath and adds the numbers, the
  coverage-weighting/hue-shift mechanics, and the full linear pipeline.
  Verified against the produced Ep8 script.
- **Ep2 vs Ep60 (CMYK):** Ep60 defers the model concept to Ep2 and the
  subtractive mechanism to Ep59; its substance (halftoning, rich black,
  UCR/GCR, conversion) is new.
- **Filtering vs Anti-Aliasing boundary:** holds on both sides. Filtering
  drafts name aliasing only to defer it to Ep75 and never teach a cure;
  AA drafts mention filtering/mips only to disclaim or route back. One
  line to eyeball at production: Ep79 TAA beat 4, "It smooths shader
  aliasing and texture edges along with silhouettes" — an effect claim,
  not filtering teaching.
- **Ep87 Absorption vs Ep61/Ep64:** two sentences + one clause of overlap;
  no re-teaching of pigment mixing or Kubelka-Munk. Ep87's Paint bridge
  is a correct backward reference.
- **Ep30 (produced Optics) debts:** all Photography drafts defer
  correctly; only by-design one-breath definitional recalls (Ep31
  exposure, Ep32 F-number, Ep33 white balance). Nobody repeats Ep30's
  luminance/candela beats; Ep31 deliberately does NOT restate Ep30's
  exposure-range figures (≈5.5 stops digital video / ≈14 stops film).
- **Watch items:** (a) the standard-observer facts (Wright/Guild, 17
  observers, 1931 vs 1964) are taught in Ep65 beat 3 and re-stated in
  Ep68 beat 4 narration — framed as leaning on Ep65, but the facts are
  repeated; a trim candidate at production. (b) Ep51 OpenEXR's
  compression shelf now sits AFTER Ep46's general codec recipe and
  Ep47's RLE/DEFLATE teaching, so its framing reads as a backward
  reference and the conceptual overlap is larger than when OpenEXR came
  first (see §5A).

## 5. Cross-reference findings — FLAGGED for François (not fixed)

### A. OpenEXR / Ep21A ordering cluster (narration-level, needs his call)
- Ep51 header calls OpenEXR the codecs "section opener" — Ep46 opens it.
  "Immediately before RGBM (50)" is inverted: RGBM immediately PRECEDES
  OpenEXR. Beat 4's narration hands off to RGBM as the next episode
  ("And that is where RGBM comes in").
- Ep21A: "followed by What is OpenEXR? (Episode 51)"; "they set up RGBM,
  which now follows OpenEXR" (RGBM precedes it); beat 4 close: "It opens
  the next part of this series, and its name is OpenEXR" — OpenEXR is 30
  episodes later, not next. (Production note: the produced Ep21/Ep51
  folders are the production agent's; these are the DRAFT texts.)

### B. Codec adjacency claims
- Ep46 placement: "It follows BC6H (Episode 52, the last of the HDR
  block…)" — wrong both ways (52 is after 46; BC6H closes Image Codecs).
- Ep49: "immediately before Video Codec Fundamentals (53)" (50–52
  intervene) and "links back to Episode 52 (BC6H)… already covered"
  (wrong direction).
- Ep53: "immediately after Episode 49 (BC7)" — direction right,
  immediacy wrong.
- Ep54's "Episodes 46–53" parenthetical omits RGBM/OpenEXR/BC6H (50–52).
- Several codec drafts still say the combined "Image and Video Codecs
  section"; the final structure splits it (Image 46–52, Video 53–58).

### C. Measurement false-finality claims
- Ep65 header: "the closing section of the 88-episode order" — four
  sections follow. Placement: "immediately after Episode 59 (Paint, the
  closing episode of the craft block)" — Ep65 actually follows Ep64, and
  Ep59 OPENS the Paint section. Continuity assumes "the light and
  perception episodes built the eye" — Ep85 is now AFTER Measurement.
- Ep68 beat 4: "The Paint episode ended the craft block with pigments
  mixed to match" — Ep59 no longer ends any block.
- Ep69 header/placement/beat 1 call it the series' last episode / "the
  last measurement in this series" — it is the last of the Measurement
  section only; 19 episodes follow.

### D. Alpha / Software direction problems
- Ep38 Blend Modes beat 1 narration: "light — as this series established
  back in the Light episode — simply adds" — Light and Perception is
  Ep85, AFTER Ep38. Front-running in narration; its continuity note's
  "legitimate backward reference" claim is now false.
- Ep34 Alpha placement: "It follows Episode 24 (Screens) by position
  only" — Ep33 White Balance actually precedes it.
- Ep37 Premultiplied beat 3 teaches OpenEXR's premultiplied convention in
  narration (Ep51's topic at Ep37; introduced as a format fact, and the
  draft self-flags it). Ep34's opening storage roll-call leans on PNG
  (47), BC7 (49), RGBM (50), BC6H (52) — all later; topic-only and
  self-flagged, but "This series has stored alpha for a long time" is
  the borderline phrasing.
- Ep41 ACES beat 2 and Ep43 Blender beat 2 state OpenEXR facts as plain
  facts (Ep51 topic) without referencing the episode — minor, both
  self-flagged in their drafts.

### E. Convolution finality claims outside Ep84
- Ep80 placement: Convolution is "the final section of the series" —
  Light (85–88) follows.
- Ep83 beat 4 narration: "The last filter of this section, and of this
  series, computes its weights fresh…" — Bilateral is last of
  Convolution, not of the series.
- Relative-distance quirks (pre-existing, unchanged by the renumber):
  Ep80 "the edge detectors, two episodes from now" (Ep83 is three
  later); Ep84 "the plain Gaussian blur from two episodes ago" (Ep81 is
  three earlier).

### F. Minor
- Ep29 Polarization's "three episodes back" (Screens) was corrected to
  "five episodes back" during verification — the only in-verification fix
  beyond the renumber.
- Ep38's line 1 has pre-existing mojibake where the em dash belongs
  (predates this pass).

## 6. Contradictions cross-check — none found

- Gamut percentages are consistent everywhere: Ep69's sRGB 69.4% /
  DCI-P3 86.9% / Rec. 2020 99.9% of Pointer's gamut (TFTCentral, CIE 1931
  xy) match produced Ep14's figures; the colour-science Monte-Carlo
  volume recomputation (82.07 / 88.30 / 99.93) is flagged inside Ep69's
  own Draft facts as the known disagreement, and the u′v′ variants
  (85.5 / 99.7) are labelled as u′v′.
- Stop counts: no draft contradicts another. No Measurement draft states
  stop counts; Ep31 declines to restate Ep30's exposure-range figures.
- Codec numeric hedges (BC1 8:1-vs-32-bit vs 6:1-vs-24-bit; H.265's
  49.3% subjective vs 35.4% objective bitrate saving; AV1's ~30% maker
  claim; the On2 price discrepancy) are each flagged inside their own
  draft's facts and contradicted nowhere else.
