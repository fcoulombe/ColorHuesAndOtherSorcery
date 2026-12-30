# Source anchors — What is Camera RAW? (Ep54)

Authored Dec 30, 2026. Anchored in the raw-format documentation
conventions (Adobe DNG specification, "Digital Negative", 2004;
maker raw containers) and the Ep52/Ep53 records.

- "Raw" is not an acronym: it is the English word, styled RAW by
  convention. Stated plainly in beat 1.
- A raw file stores the sensor readout (one value per photosite,
  in the mosaic's arrangement, before demosaicing) plus metadata
  (exposure settings, white-balance setting as data, camera/lens
  identity). White balance in raw is metadata, applied at render,
  not baked into the counts — the beat-2 claim.
- Bit depth: camera sensors commonly digitize at 12 or 14 bits
  per photosite ("typically" is spoken); JPEG stores 8 bits per
  channel = 256 levels per channel. 12 bits = 4,096 and 14 bits =
  16,384 levels; narration says only "thousands" — the on-screen
  figures, if shown, must be 4,096 / 16,384 exactly.
- Linearity: raw counts are proportional to the incident light
  (before any tone curve / gamma encoding) — "twice the photons,
  twice the number", no curve applied. (Encoding curves are the
  SDR section's shipped material, Ep7–14; named only as "curve".)
- DNG: Adobe's Digital Negative (the name is spoken in full),
  an openly documented container offered as a common raw format;
  maker containers (Canon / Nikon / Sony named as examples)
  remain proprietary and per-model — hence new cameras can
  outrun old converters. No extension names (.CR3/.NEF/.ARW)
  are spoken.
- File size: "commonly several times the size" of the same
  camera's JPEG — hedged, no MB figures spoken or shown (they
  vary by model and compression option; some raws are losslessly
  compressed, which the "no compression losses taken" phrasing
  respects — lossless keeps every count).
- Digital negative: the analogy is the industry's own term
  (Adobe named DNG for it); the print/revisability framing is
  the standard statement of raw workflow.
- WITHHELD: no claim that raw always yields better images, no
  dynamic-range stop figures, no brand feature comparisons.
