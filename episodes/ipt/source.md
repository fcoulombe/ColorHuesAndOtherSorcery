# What is IPT? — claims anchors (source.md)

Audited Dec 30, 2026, before recording, against the primary source:
Fritz Ebner & Mark D. Fairchild, "Development and Testing of a Color
Space (IPT) with Improved Hue Uniformity", Proc. IS&T 6th Color
Imaging Conference, 1998, pp. 8–13 — and the owner-supplied verified
fact spine for this episode.

- **Definition / origin / date.** IPT is a color space published by
  Ebner & Fairchild in 1998, designed with hue uniformity as its
  single priority: colors of the same perceived hue should lie on a
  straight line (constant hue angle) from the neutral axis.
  Narration: "Their space, published in 1998, is IPT — and it has one
  job above all others." ✓
- **The CIELAB failure it answers.** Lines of constant perceived hue
  curve in CIELAB, most visibly in the blues, where holding the hue
  angle fixed and raising chroma drifts the perceived color toward
  purple. The bend was quantified by the Hung & Berns
  constant-perceived-hue data (CRT gamut loci, 1995) and confirmed by
  Ebner & Fairchild's own constant-hue data. Narration matches; the
  on-screen Lab curve in beats 1 and 3 is computed from real
  conversions (see make_clips.py), not drawn freehand. ✓
- **The letters.** I = intensity (the lightness dimension);
  P = the red–green dimension, dominated by the protan (red)
  response — the dimension protanopes lose; T = the yellow–blue
  dimension, named for the tritan response. The authors also noted
  the reading "Image Processing Transform"; the space was built to
  be used, e.g. for gamut mapping. Narration matches (the "(red)"
  gloss is carried on screen in beat 2's P chip). ✓
- **Pipeline (shown on screen with the real matrices, computed in
  make_clips.py).** XYZ, already adapted to D65 → LMS via IPT's
  Hunt-Pointer-Estevez variant:
  L = 0.4002 X + 0.7075 Y − 0.0807 Z;
  M = −0.2280 X + 1.1500 Y + 0.0612 Z;
  S = 0.9184 Z
  → each response raised to the signed 0.43 power (sign preserved)
  → I = 0.4 L′ + 0.4 M′ + 0.2 S′;
  P = 4.455 L′ − 4.851 M′ + 0.396 S′;
  T = 0.8056 L′ + 0.3572 M′ − 1.1628 S′. ✓ (Ebner & Fairchild 1998.)
- **Ranges.** I runs 0–1; P and T run roughly −1 to +1. Narration:
  "roughly", hedged. ✓
- **Validation.** IPT was fitted and tested against the Hung & Berns
  and the Ebner & Fairchild constant-hue data sets, and judged at
  least as uniform as table-based hue corrections derived directly
  from those data. Lightness, chroma and Munsell spacing were design
  checks and were not hurt. Narration: "it matched table-based hue
  corrections built directly from the data" / "lightness, chroma and
  Munsell spacing were design checks, and held" — hedged to
  "matched", never "beat everything". ✓
- **Legacy.** IPT never became an industry standard the way CIELAB
  did (no profile system routes through it). Dolby took its
  structure and built ICtCp on it for HDR video (Ep126, the previous
  episode — narration: "The previous episode met its descendant").
  OKLab (Ep122) follows the same cone-space-plus-power architecture,
  its hue behavior fitted in the same constant-hue data tradition.
  ✓
- **Deliberate omission / handoff.** IPT is not a color appearance
  model: it assumes chromatic adaptation is handled before it (its
  input is D65-adapted XYZ). CAM16 (Ep128, next) models the viewing
  conditions themselves. Narration: "it assumes adaptation is
  handled before it starts. Modeling the viewing conditions
  themselves is a bigger job — and that job is next: CAM16." ✓
- **Cross-references.** Previous Ep126 ICtCp and Next Ep128 CAM16
  are named by topic, not by episode number, in narration; OKLab is
  referenced as "earlier in this atlas" without a number. No episode
  above 133 is referenced by number anywhere. ✓
- **Withheld:** no claim that IPT is a standard or ships in profile
  systems (it does not); no numeric uniformity score (the paper's
  RMS figures are data-set-specific and are not quoted); the signed
  power is stated as 0.43 exactly as published, with no claim that
  it is a cube root (it is not — the distinction is OKLab's beat,
  Ep122).
- **Resume audit (Dec 30, 2026, second crew).** Re-verified the
  inherited script and make_clips.py against the fact spine above:
  the HPE matrix, the signed 0.43 power, the IPT opponent matrix and
  the I 0-1 / P,T ~-1..1 ranges in make_clips.py match Ebner &
  Fairchild (1998) exactly as listed; narration claims (hue
  uniformity priority, Hung & Berns + Ebner & Fairchild constant-hue
  data, table-based corrections "matched" not beaten, protan/tritan
  letter readings, Image Processing Transform, ICtCp descendant,
  OKLab same architecture, adaptation assumed upstream, CAM16
  handoff) all match the spine. No deviations found; no narration
  changes were needed. No episode above 133 is referenced by number
  in narration. Word count re-measured: 529 (panels.NARR whitespace
  count), sentence counts [6, 7, 7, 8].
