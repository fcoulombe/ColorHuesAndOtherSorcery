# Source anchors — What is SDR in Unity? (Ep168)

Authored Dec 30, 2026 in the appendix production wave. Design and
spine per doc-review/appendix-production-prep-2026-12-30.md (Ep168):
the Unity Manual's "Linear or gamma workflow" page, read Dec 30,
2026. Every load-bearing claim was anchored BEFORE recording:

- **The Color Space project setting (beat 1).** Unity Manual,
  "Linear or gamma workflow": the Color Space setting lives at
  Edit > Project Settings > Player > Other Settings > Rendering,
  and offers exactly two values, Linear and Gamma. It is a single
  project-wide rendering setting. → beat 1's "one setting",
  "Player settings, under Other Settings, in the Rendering
  section", "exactly two choices: Linear, and Gamma".
- **Linear decodes on the way in (beat 2).** The Manual: in the
  Linear workflow, textures authored in gamma space are decoded
  by the GPU's sRGB sampler when sampled, so shader inputs arrive
  as linear values proportional to light. Lighting and blending
  are then performed in linear space. → beat 2's sampler passage
  and "values proportional to light".
- **Linear blending is the mathematically correct blending
  (beat 2).** The Manual contrasts the two workflows on exactly
  this point: with linear rendering, blending happens in linear
  space and is mathematically correct; in the Gamma workflow,
  blending happens in the nonlinear (gamma) space. The script's
  "overlapping transparencies and glows mix the way light mixes"
  and the closing contrast of beat 2 are stated at that level.
- **Gamma uses values as stored; the math does not change
  (beat 2).** The Manual: in the Gamma workflow, texture values
  are used as stored — no sRGB decoding is applied — while shader
  math still treats its inputs as if they were linear. → beat 2's
  "Values are used exactly as stored, yet the shader math still
  treats them as if they were linear", and the consequence the
  script draws: the same scene is lit and blended in a nonlinear
  space and looks systematically different, especially where
  lights overlap (the overlap emphasis is the series' own
  linear-vs-gamma register, carried from
  episodes/linear-vs-gamma-blending — a synthesis, not a Manual
  quotation).
- **The sRGB (Color Texture) checkbox (beat 3).** The Manual and
  the texture import documentation: each texture carries a
  per-texture sRGB (Color Texture) option; when it is set, the
  sRGB sampler decoding applies to that texture; when it is
  cleared, sampling bypasses the decoding and the values pass
  through as stored. Data textures — normal maps, roughness,
  masks — leave the checkbox off, because their values are data,
  not color, and decoding them would change their meaning.
  → beat 3 entire: "color in, data untouched", stated as the
  appendix's convert-at-the-door thesis wearing a checkbox.
- **The return trip (beat 4).** The Manual's linear workflow
  holds rendering results in floating point and converts at the
  end for display; the script states this at exactly that level
  ("held in floating point", "converts only once, at the very
  end"). The render pipelines' tonemapping is named at OPTION
  level only, per the prep sheet: the pipelines offer tonemapping
  modes named Neutral and ACES. No curve shape, parameter or
  pipeline-specific behaviour is claimed for either option —
  that depth belongs to the HDR pair partner, Ep169.
- **Withheld:** version-specific defaults and pipeline
  differences (built-in vs URP vs HDRP setting locations beyond
  the Player setting the Manual documents); any claim about
  which workflow a given Unity version defaults to for new
  projects; mobile/GPU sampler performance claims; the exact
  sRGB piecewise curve (the series' own sRGB episodes carry it);
  ACES and Neutral tonemapping internals (option names only,
  above); any claim that Gamma projects are simply "wrong" —
  the Manual presents Gamma as a supported workflow whose
  lighting and blending differ, and the script's "not simply
  broken, but systematically different" honors that.
