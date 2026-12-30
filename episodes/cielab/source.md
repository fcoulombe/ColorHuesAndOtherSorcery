# What is CIELAB? — claims anchors (source.md)

Audited Dec 30, 2026, before recording, against primary sources.

- **Definition / date.** CIE 1976 L*a*b* (CIELAB), defined by the CIE in
  1976; current standard text ISO/CIE 11664-4 (Colorimetry — Part 4:
  CIE 1976 L*a*b* colour space). Narration: "In 1976 the CIE …
  published its answer." ✓
- **Formulas (shown on screen, not spoken).** L* = 116 f(Y/Yn) − 16;
  a* = 500 [f(X/Xn) − f(Y/Yn)]; b* = 200 [f(Y/Yn) − f(Z/Zn)], with
  f(t) = t^(1/3) for t > δ³ and f(t) = t/(3δ²) + 4/29 otherwise,
  δ = 6/29 (δ³ ≈ 0.008856; linear slope ≈ 7.787). The two branches meet
  in value and slope at the threshold — narration: "the two pieces meet
  exactly." ✓ (ISO/CIE 11664-4 §5.1; CIE 15:2004.)
- **Reference whites.** D65 (Xn 95.0489, Yn 100, Zn 108.8840) is the
  CIE-recommended default for most industries; the printing industry
  uses D50 (96.4212, 100, 82.5188). Narration: "daylight D65 for
  screens, D50 in printing" / "the same sample computes to different
  Lab values under D65 and D50." ✓
- **Lightness compression.** The cube root gives L* an effective power
  of ≈ 0.43, matching photopic lightness response — narration hedges
  to "mimicking how lightness perception itself compresses." ✓
- **Opponent axes.** a* green(−)/red(+), b* blue(−)/yellow(+); the
  four unique hues of opponent theory — no reddish-green or
  bluish-yellow. ✓ (Standard CIELAB description; ISO/CIE 11664-4.)
- **ΔE*ab.** Euclidean distance in Lab (CIE76). "One unit designed to
  be about the smallest difference a careful eye can catch" — the
  space's design intent; kept hedged ("designed to be about"). The
  "two or three units is where a customer starts complaining" line is
  industry-practice colour, flagged as narration colour, not a
  standard's claim.
- **ICC PCS.** Lab (with XYZ) is the ICC profile connection space —
  narration: "the profile connection space at the center of the ICC
  system." ✓ (ICC.1 specification; widely documented.)
- **Blue hue bend.** Hung & Berns (1995), "Determination of constant
  hue loci for a CRT gamut…", Color Research & Application 20(5),
  285–295: lines of constant perceived hue curve in CIELAB, with large
  errors in the blue region (blue drifts toward purple as chroma
  grows at constant hue angle); Ebner & Fairchild (1998) confirmed.
  Narration matches. ✓
- **CIEDE2000.** The current recommended difference formula, computed
  on CIELAB coordinates (ISO/CIE 11664-6); narration calls it a patch
  that "scores differences inside Lab while forgiving its worst
  bends." The series' own Delta E episode (Ep86) owns the formulas.
- **Withheld:** no claim that Lab is device-independent without its
  white (it is not — the white is part of the spec); no numeric JND
  beyond the hedged design-intent line; a*/b* range left unstated in
  narration (unbounded; the −128…127 clamp is a software storage
  convention, shown nowhere).
