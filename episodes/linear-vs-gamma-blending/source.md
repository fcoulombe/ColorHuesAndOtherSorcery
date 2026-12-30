# Source anchors — What is Linear vs Gamma Blending? (Ep63)

Carried from the approved draft's fact record
(files/doc-review/ep63-linear-vs-gamma-blending-script-draft-2026-12-20.md).
No dedicated Wikipedia article (Dec 20, 2026 mapping, gap
5). Base text: "Alpha compositing", § "Gamma correction",
with "Gamma correction" behind it; practitioner companion:
John Novak, "What Every Coder Should Know About Gamma"
(2016, author's blog — verified Dec 20, 2026).

- "Alpha compositing", § Gamma correction: typical images'
  RGB values "do not directly correspond to the physical
  light intensities, but are rather compressed by a gamma
  correction function"; programs "must decode the RGB
  values into a linear space (by undoing the
  gamma-compression), blend the linear light intensities,
  and re-apply the gamma compression to the result"; "When
  combined with premultiplied alpha, pre-multiplication is
  done in linear space, prior to gamma compression."
- Beat 2's worked numbers are Novak's example and check
  against the power law: code 0.5 (128 of 255) raised to
  2.2 is 0.218 — about 22% of the light, "roughly a fifth";
  a true half of the light encodes to 0.5^(1/2.2) = 0.730 —
  code 186. Black/white at 50% coverage: linear blend =
  half the light → re-encodes to 186; encoded average =
  128 — visibly, measurably too dark.
- Beat 2's checkerboard reference (inserted Dec 23, 2026,
  second rework): a fine black-and-white checkerboard, half
  its squares full on (code 255) and half off (code 0), emits
  exactly half the light BY CONSTRUCTION — half its pixels
  emit 1.0 and half emit 0.0, so the mean light is 0.5 with
  no exponent involved in the claim; it needs no external
  citation. The squint works because the eye averages the
  LIGHT the screen emits, not the codes that produced it.
  Production discipline: the on-screen melt is a Gaussian
  blur (σ = 3 px) computed on the DECODED (linear) board and
  encoded exactly once — averaging the codes instead would
  give 128, the very error the episode exposes. The melted
  board measures code 186 on the rendered frame, matching
  the patch pair (127.6 / 185.7) and the computed composite
  results (185.4 linear / 127.0 encoded).
- Beat 3: the error peaks at partial coverage and vanishes
  at 0 and at full coverage; each channel's error depends
  on that channel's values, so hue shifts too (Novak's
  framing: alpha compositing in sRGB space produces hue
  and brightness shifts). The dark seam at translucent
  boundaries is the fringe.
- The series' own scripts: Ep8 beat 3's warning ("Blend in
  encoded space instead, and translucent overlaps come out
  too dark, with a visible fringe where they meet") is
  recalled in beat 1 in substance; Ep61's straight-alpha
  filtering fringe is the SECOND cause, separated in beat
  3 as Ep61 promised; Ep13's hook is the debt beat 4's
  pipeline pays.
- PRODUCTION RULES from the draft's flags: (1) the
  exponent is "about two point two" — sRGB's true transfer
  function is piecewise (Ep7/Ep8 own that distinction);
  keep "about"/"roughly" on any on-screen restatement and
  print the worked numbers as ≈0.22 / 186 / 128. (2) Alpha
  and gamma: the source hedges ("the alpha channel may or
  may not undergo gamma-correction"); the episode teaches
  the linear-pipeline convention — alpha is coverage, a
  geometric quantity, carried linearly — and production
  follows the draft's position. (3) "Much shipped software
  blends in gamma space" stays unquantified; no product is
  named. (4) Series wording: "blend in gamma space", never
  "blend in encoded space" — except inside the recalled
  Ep8 sentence, which keeps its own wording.
