# What is OKLab? — claims anchors (source.md)

Audited Dec 30, 2026, before recording, against the primary source:
Björn Ottosson, "A perceptual color space for image processing",
December 2020, ottosson.github.io. No load-bearing claim beyond the
commissioned fact spine is made in narration.

- **Origin.** OKLab was created by Björn Ottosson and published in
  December 2020 as a blog post — not a committee standard; it spread
  by adoption. Narration: "In December 2020, Björn Ottosson — a
  graphics programmer, not a committee — published a complete color
  space in a single blog post." ✓ (Ottosson 2020, title page/post.)
- **Pipeline (spoken in words, matrices shown on screen).** Linear
  sRGB → matrix M1 → LMS cone responses → signed cube root → matrix
  M2 → (L, a, b). L is lightness 0–1; a is the green–red axis; b is
  the blue–yellow axis. ✓ (Ottosson 2020, "OkLab" section.)
- **M1 (linear sRGB → LMS).** Rows: [0.4122214708, 0.5363325363,
  0.0514459929] / [0.2119034982, 0.6806995451, 0.1073969566] /
  [0.0883024619, 0.2817188376, 0.6299787005]. Shown on screen in
  make_clips.py and used for every computed swatch there. ✓
- **M2 (LMS′ → Lab).** L row [0.2104542553, 0.7936177850,
  −0.0040720468]; a row [1.9779984951, −2.4285922050, 0.4505937099];
  b row [0.0259040371, 0.7827717662, −0.8086757660]. Shown on screen
  and used for every computed swatch. ✓
- **Fitting.** OKLab was fitted by numerical optimization:
  lightness/chroma targets derived from CAM16 data, hue-linearity
  targets from the IPT work (Ebner & Fairchild constant-hue data);
  its structure (cone space + cube root + opponent matrix) follows
  IPT. Narration: "Ottosson tuned its numbers by numerical
  optimization, against two targets: lightness and chroma behavior
  drawn from CAM16 data, and hue linearity drawn from the IPT work —
  the constant-hue measurements of Ebner and Fairchild. The
  structure follows IPT as well." ✓ (Ottosson 2020, derivation
  sections.)
- **Headline fix vs CIELAB.** Constant-hue blues stay blue — no drift
  toward purple as chroma/lightness change (CIELAB's known defect,
  covered in Ep120; Hung & Berns 1995 as anchored in the CIELAB
  episode's source.md). Narration: "Hold a hue fixed in CIELAB and
  raise its chroma, and a blue slides toward purple… Lines of
  constant hue stay straight, blue stays blue." The beat-3 ramps in
  make_clips.py are computed with the real CIELAB and OKLab
  transforms, so the drift (and its absence) on screen is the actual
  math, not an illustration. ✓
- **Purpose.** Designed for image processing: gradients, blending,
  resizing, color manipulation in graphics — simple, invertible,
  cheap. Narration: "designed for image processing" is carried by
  the post's own title and by beat 4's use list; "it runs backwards
  just as cheaply" states invertibility without a speed figure. ✓
- **Adoption.** CSS Color 4 defines the oklab() and oklch()
  functions; OKLab has also been adopted in design tooling and
  graphics libraries since 2021. Narration: "CSS Color 4 gives every
  browser oklab and oklch as native functions, and design tools and
  graphics libraries have followed since 2021." ✓ (CSS Color 4
  specification; Ottosson 2020 follow-ups.)
- **Signed cube root trap.** Out-of-gamut colors produce negative
  cone responses; a naive pow() returns NaN — the cube root must be
  signed. Narration: "a naive power function answers not a number;
  the signed root carries the sign through and survives." ✓
  (Ottosson 2020, implementation notes.)
- **Cross-references.** Previous Ep121 CIELUV (not spoken; packaging
  chain only). CIELAB is "two episodes back" (Ep120 → Ep122) ✓.
  Next Ep123 OKLCH, the cylindrical form — closing handoff: "Spin it
  into polar coordinates… That sibling, OKLCH, is next." No episode
  above 133 is referenced by number in narration (no numbers are
  spoken at all). ✓
- **Withheld:** no claim that OKLab is perfect or fully uniform (it
  is a better fit, not an exact one — narration says only that
  constant-hue lines "stay straight" in the blue test shown, the
  post's headline result); no numeric error figures; no claim about
  HDR use; OKLCH's own formulas are left to Ep123.
