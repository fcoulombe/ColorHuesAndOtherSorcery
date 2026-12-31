# Source anchors — What is HDR in Substance Painter? (Ep171)

Authored Dec 30, 2026 in the appendix production wave. Every
load-bearing claim was audited against primary sources BEFORE
recording (spine per doc-review/appendix-production-prep-2026-12-30.md,
Ep171 section: Adobe's Substance 3D Painter documentation — the
Color Management and Color Management with OpenColorIO pages, read
Dec 30, 2026):

- **Separate import/export defaults per bit depth.** The OCIO color
  settings carry separate import and export color-space defaults for
  8-bit, 16-bit and floating-point images — three depths, each with
  its own in/out defaults. → beat 2's "eight-bit, sixteen-bit and
  floating-point files each carry their own default color spaces,
  for import and for export".
- **HDR environment lighting, with an override.** Painter lights its
  viewport with HDR environment maps, and the environment map's
  color space can be overridden in the settings. → beat 1's closing
  sentence: the viewport is lit by HDR environment maps "whose color
  space can be overridden when a map needs it".
- **Floating-point storage and export keep scene-linear values past
  one.** Texture work can be stored and exported in floating point —
  EXR is among the export formats — so scene-linear values,
  including values past one, survive to the renderer. → beat 1's
  float-storage ladder (two, four, sixteen) and beat 3's export
  contrast: an ordinary 8-bit export clips everything past one to
  white, while the float EXR export carries the values intact. The
  16-bit row in the beat-3 visual is the integer middle case (finer
  steps, same ceiling of one) — a derived presentation of the
  documented per-depth export settings, not a separate doc claim.
- **Under the ACES configs, the working space is ACEScg.** Painter
  ships ACES 1.0.3 and ACES 1.2 OCIO configurations (alongside the
  Substance config, whose working space is Linear); under the ACES
  configs the working space is ACEScg. ACEScg is scene-referred —
  values proportional to scene light, unbounded above one (the
  appendix's scene-referred concept, Ep160's subject, cited by
  concept, never by number). → beat 2's "Choose one of the Aces
  configurations Painter ships, and the working space is Aces C G"
  and "Painted values are scene values". ACES appears ONLY as this
  real-world config family Painter ships; no ACES episode is
  presented or implied anywhere in the episode.
- **The $colorSpace keyword.** Painter's export configuration
  supports the $colorSpace keyword, which writes the export's color
  space into the exported file's name. → beat 3's closing sentences
  (narration says "a color space keyword" in spoken form; the
  literal keyword is recorded here and shown on screen in
  make_clips.py).
- **Beat 4's three questions** are the appendix's own frame
  (Ep159–161's architecture: what comes in, where the work happens,
  what goes out), applied to the five tools of the SDR/HDR pairs
  (Resolve, Blender, Unreal, Unity, Substance Painter). The close
  names the series' final episode BY TITLE only — "What is
  OpenColorIO?" (Ep172, already produced) — and states no episode
  number in narration.
- **Withheld:** any claim about painting HDR values with specific
  brush tooling beyond the documented float storage / import /
  export facts (per the prep sheet's withheld item) — the script
  speaks only of values being stored, imported and exported in
  floating point, never of a particular brush, fill or generator
  writing past-one values; any claim about which integer 16-bit
  container a given export preset chooses; version-specific UI
  paths beyond the documented settings.
