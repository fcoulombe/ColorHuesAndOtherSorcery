# Source anchors — What is a Working Color Space? (Ep159)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026), per the appendix production prep
sheet (doc-review/appendix-production-prep-2026-12-30.md, Ep159):

- **The vocabulary is OpenColorIO's documentation vocabulary.**
  OCIO's documentation names the moving parts this episode uses in
  its generic form: color spaces (a declared meaning for numbers),
  roles (a named job a space is assigned in a configuration),
  displays and views (the declared renderings a display offers),
  and input transforms (the conversion that brings an asset from
  its own space into the working space). The episode teaches the
  architecture in that vocabulary without teaching OCIO itself —
  OCIO's substance is the appendix's final episode and is only
  named here as its last stop. → beats 2–4's "declared space",
  "input transform", "display transform built for that screen".
- **A working space is where the math happens.** In the OCIO model
  the working (scene-linear / reference) space is the single space
  conversions pass through and work is done in; the episode's
  "one space where the math happens — whatever each asset arrived
  as" is that model stated plainly. → beat 2.
- **Linear and wide.** A working space is linear (values
  proportional to light, so doubling light doubles the numbers —
  arithmetic such as adding lights and blending images behaves)
  and wide (built to hold the colors cameras and renderers
  produce, not bounded by one smaller screen's gamut). Both are
  design properties of working spaces in the documented model,
  stated here at concept level, with no specific primaries,
  encodings, or numeric ranges claimed. → beat 2's ladder and
  container demos (schematic, not a named space's diagram).
- **Chosen once, and load-bearing.** The working space is a
  production-level declaration: assets are authored and results
  are interpreted against it, so changing it midway changes the
  meaning of work already done. This is the documented role of
  the declaration (and the produced Unreal source episode's
  working-space passage states the same load-bearing property
  for its engine setting). → beat 2's close.
- **ACES documentation as the worked example.** The ACES
  documentation presents a framework built on exactly this idea:
  a production declares a working space up front (ACEScg in the
  ACES system) and input/output transforms connect assets and
  displays to it. The episode names Aces — pronounced as a word —
  only as "the best-known worked example of this design"; no
  ACES encodings, versions, or transform details are claimed,
  and ACES is never presented as an episode of this series
  (it is displaced). → beat 2's final sentence.
- **What is not color is never converted.** In the OCIO model,
  data (masks, normal maps, roughness and other non-color
  channels) is assigned a data / non-color role and passes
  through color transforms unconverted — converting it would
  corrupt the values it carries. → beat 3's door rule: color
  textures converted, data chips stamped Unconverted.
- **Rendering / output happens once, at the end, per display.**
  Displays and views in the OCIO vocabulary are the declared
  final renderings of working-space values for a specific
  screen; the same finished numbers yield a different rendering
  per display (television, phone, projector in the episode).
  The episode claims the architecture — output at the end, per
  screen, from one source — not any device's specific transform.
  → beat 4.
- **Withheld:** any claim that all tools use OCIO — they do not:
  DaVinci Resolve implements this architecture privately inside
  the tool, and Unity largely stands outside OCIO; the appendix's
  tool episodes (Ep162–171) carry those per-tool facts, and this
  episode claims none of them. Also withheld: any specific
  working space's primaries, white point, or encoding as "the"
  working space; spectral or numeric-range claims; and any
  substance about OpenColorIO beyond naming it as the appendix's
  final stop (no front-running of Ep172).
