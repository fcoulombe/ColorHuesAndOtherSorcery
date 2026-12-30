# Source anchors — What is CMYK? (Ep84)

Carried from the approved draft's fact record
(files/doc-review/ep84-cmyk-script-draft-2026-12-20.md).
Wikipedia base: "CMYK color model" (fetched Dec 20, 2026), with
"Subtractive color" (§ CMY and CMYK) and "Primary color"
(§ Subtractive models).

- Subtractive process: inks reduce the light reflected from the
  white substrate; white is the paper, not an ink. Four-color
  printing first implemented in the 1890s for newspaper
  illustrations and comic strips.
- Halftoning: a press prints a dot or nothing; continuous tones
  come from varying dot size/spacing. 20% magenta coverage reads
  as pink. Without halftoning the four inks yield only eight
  colors (three primaries, three secondaries, white, near-black).
  Overlapping rosette dots mix subtractively; light reflected
  from side-by-side dots and the paper between them mixes
  partitively (additively) in the eye — the beat-2 close.
- The K plate: 100% C+M+Y gives a dark, imperfect (muddy brown)
  black; black ink cuts ink consumption, dries faster, avoids
  paper distortion/tearing, keeps fine text sharp under slight
  misregistration, and costs less than three colored inks.
  K = the key plate (the draft follows the article's gloss; the
  "K avoids confusion with blue" folk account is NOT used).
- Rich black: a dark area printed CMY then overlaid with black.
  UCR / GCR set how much of a gray is built from CMY vs swapped
  for black ink; UCA runs the same dial in reverse.
- Photographic counterexample: purely photographic processes
  almost never include a K component — their CMY dyes are far
  more transparent and registration error is absent.
- Conversion: RGB and CMYK are both device-dependent; no
  universal formula exists. Conversion runs through ICC profiles
  in color management software, with a chosen strategy for
  out-of-gamut colors (clip vs slide = rendering-intent choice;
  the intent names are not spoken). Standards bodies (Fogra,
  ECI, SWOP) publish colorimetric CMYK standards — named
  generically in the narration. Extended-gamut systems
  (CMYKOG, Hexachrome) add orange and green inks.
- PRODUCTION RULES from the draft's flags: Ep83's absorption-band
  figures are NOT repeated here (filters are named only by the
  channel each absorbs, so the two episodes cannot contradict);
  dot gain and Neugebauer primaries are recorded in the draft
  but deliberately not named in narration or on screen.
