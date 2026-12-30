# Excitation purity — book insert (draft, Nov 24, 2026)

Placement suggestion: Human Visual System / CIE xy section, as the bridge from
chromaticity to gamut — right after dominant wavelength is introduced, before
perceptual saturation (CIELAB chroma / CIELUV saturation).

## Draft text

Dominant wavelength tells you a color's hue; excitation purity tells you how
far it has travelled from white toward being a pure spectral color.

On the CIE 1931 xy diagram, draw a line from the white point through the
color's chromaticity and extend it until it hits the boundary of the diagram —
the spectral locus, or, for purples, the line of purples that closes the
horseshoe. Excitation purity, p_e, is the ratio of the two distances:

p_e = distance(white point → color) / distance(white point → boundary point)

- p_e = 0 at the white point itself: no chromatic content at all.
- p_e = 1 on the boundary: a single wavelength (or a pure purple).
- p_e = 0.5 is halfway: the same dominant wavelength, diluted halfway toward white.

Formally, with (x_n, y_n) the white point and (x_I, y_I) the boundary point on
that same line:

p_e = sqrt( ((x − x_n)^2 + (y − y_n)^2) / ((x_I − x_n)^2 + (y_I − y_n)^2) )

Together, dominant wavelength + excitation purity + luminance specify a color
stimulus completely — this was the CIE's standard way of describing lights and
filters, and it is still the natural language for asking how monochromatic an
LED or laser source is (a laser sits near 1; a phosphor LED or display primary
sits well inside).

For graphics, the payoff is gamut. The spectral locus is 100% purity and white
is 0%, so every real display primary is a compromise in between — the display's
triangle lives inside the horseshoe precisely because it cannot produce
100%-pure colors.

The caveat: purity is a property of the stimulus, not of perception. Equal
steps in p_e do not look equally more saturated across hues or brightness
levels, and the value changes if you change the white point. That gap is why
later spaces — CIELAB chroma, CIELUV saturation, CIECAM02, OkLab — rebuild
"saturation" perceptually instead of geometrically.

## Verification notes (not part of the draft)

- Definition, formula, white-point / perimeter-point notation, and the
  line-of-purples case are as given in Wikipedia, "Colorfulness — Excitation
  purity" (page crawled Mar 31, 2026; read Nov 24, 2026):
  https://en.wikipedia.org/wiki/Colorfulness#Excitation_purity
  Its excitation-purity reference [13] is to the CIE 1931 color space.
- One nuance to decide before using it: the same page notes that computing
  purity in a different space (e.g. CIELAB or CIELUV) yields different results —
  the draft sticks to CIE 1931 xy, which is the classic definition.
- "Colorimetric purity" is a related but different quantity (defined via
  luminance proportions rather than chromaticity distances) — not covered in
  this insert; add a one-line disambiguation if the book mentions it elsewhere.
- The diagram on that page (Excitation_Purity.svg, Wikimedia Commons) shows
  contours of constant purity as shrunken copies of the spectral locus around
  the white point — a candidate figure, consistent with the book's preference
  for Wikimedia / freely licensed images.
