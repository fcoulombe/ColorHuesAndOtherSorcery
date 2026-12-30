# What is Camera RAW? — production stub

- **Slug:** camera-raw · **Episode:** 54 of 172 (Cameras §, directly
  after Demosaicing Ep53; next is Exposure Ep55) · **Status:** IN
  PRODUCTION (commissioned Dec 30, 2026: "Keep producing what you
  haven't produced"; a first production crew died in a daemon restart
  with only script.md + source.md written — this run started clean
  from those two locked files).
- **Script:** 4 beats, 452 narration words (verified from script.md
  before recording) — The Mosaic, Kept / Numbers with Room to Move /
  The Price of Keeping Everything / The Negative.
- **Facts:** anchored in source.md (Adobe DNG specification
  conventions; maker containers; 12/14-bit counts vs JPEG 8-bit;
  white balance as metadata; hedged file-size claim, no MB figures).
- **Visuals:** flat 2D pipeline construction for Beat 1; computed
  demos from the episode's real plates for Beats 2–4 (Bayer-sample +
  bilinear demosaic, per-channel white-balance gains, channel
  inversion and grades — all in make_clips.py, numpy/PIL).
- **Build route:** MAC (series standard). VM does authoring,
  narration, timings (run on the Mac with the small ASR model for
  this episode), subtitles, cards, proof frames and the manifest;
  the Mac renders clips and finals.
- **Plates:** plates/foliage.jpg and plates/facade.jpg, copied from
  episodes/mitchell-filtering/plates/ with reuse sidecar notes
  alongside.
