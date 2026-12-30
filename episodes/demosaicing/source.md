# Source anchors — What is Demosaicing? (Ep53)

Authored Dec 30, 2026. Anchored in the standard demosaicing
literature (bilinear and gradient/edge-directed interpolation as
the textbook baseline methods) and the Bayer patent's sampling
geometry (US 3,971,065, checked Dec 30, 2026).

- Neighbourhood geometry (RGGB tile): a red site has green
  neighbours orthogonally (4) and blue neighbours diagonally (4);
  bilinear green-at-red = mean of the 4 orthogonal greens,
  blue-at-red = mean of the 4 diagonal blues. Exact.
- Bilinear demosaicing = per-channel bilinear interpolation of
  the sampled channels; named as "the simplest estimate", not the
  only one.
- Green sampled at twice the density of red/blue (Bayer tile
  fractions) — its reconstruction is the most faithful, and
  luminance/detail rides on it (patent's luminance framing, Ep52).
- Artifacts named are the canonical failure modes in the
  literature: false color (chroma fringing at high-contrast
  edges), zipper effect (alternating on/off interpolation along
  edges), moiré (subject frequency beating against the CFA
  sampling frequency). No artifact is quantified.
- Edge-directed methods: choose/in weight the interpolation
  direction by local gradients — interpolate along the edge, not
  across it. Stated generically ("better algorithms... measure
  the gradients"); no named algorithm is claimed.
- Optical low-pass filter: a deliberate slight blur ahead of the
  sensor that suppresses frequencies the grid cannot sample,
  trading sharpness against moiré/false color — standard camera
  hardware, stated with "many cameras" (some omit it; the hedge
  is deliberate).
- "Every JPEG a camera has ever written passed through a
  demosaicing" — true for Bayer-family single-sensor cameras,
  the episode's established subject; Foveon/three-sensor
  exceptions were named in Ep52 as family variants and are not
  re-litigated here.
- Converter variance: the same raw file renders visibly
  differently across converters because demosaicing is an
  estimation choice — a plain statement of the algorithm's
  non-uniqueness, no product named.
- WITHHELD: no named modern algorithms (AHD, DCB, learned
  methods), no performance rankings, no figures for artifact
  rates.
