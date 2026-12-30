# What is Demosaicing? — production stub

- **Slug:** demosaicing · **Episode:** 53 of 172 (Cameras section,
  position 2; directly after What is a Bayer Filter? Ep52; next is
  What is Camera RAW? Ep54) · **Status:** IN PRODUCTION
  (commissioned Dec 30, 2026: "Keep producing what you haven't
  produced").
- **Script:** 4 beats, 456 narration words (verified from
  panels.py NARR before recording) — Two Missing Colors at Every
  Pixel / Borrowing from the Neighbors / Edges Are Where It Lies /
  The Invisible Half of Every Photograph.
- **Claim record:** source.md — neighbourhood geometry from the
  Bayer patent's sampling geometry (US 3,971,065); bilinear and
  gradient/edge-directed interpolation as the textbook baseline
  methods; canonical failure modes (false color, zipper effect,
  moiré) named without quantification; no named modern algorithms.
- **Visuals:** every demonstration is COMPUTED in numpy/PIL from
  the episode's photographic plates: Bayer sampling (RGGB),
  bilinear demosaicing and a gradient-corrected / edge-directed
  demosaicing are implemented in make_clips.py and their real
  outputs rendered — including the facade false-color fringing
  and the stripe-pattern moiré (plus its optical low-pass
  pre-blur reduction).
- **Build route:** MAC. VM does authoring, narration, timings,
  subtitles, cards and the manifest; the Mac renders clips and
  finals.
- **Plates:** plates/foliage.jpg (ivy wall) and plates/facade.jpg
  (glass facade) — reused byte-identical from
  episodes/mitchell-filtering/plates/ (Dec 30, 2026); reuse notes
  alongside (plates/*.reuse-note.md).
- **Cards:** nominal hue 327.0° (Cameras position 2, scheme v2
  golden angle).
