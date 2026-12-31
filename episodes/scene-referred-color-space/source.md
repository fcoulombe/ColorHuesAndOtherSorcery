# Source anchors — What is a Scene-Referred Color Space? (Ep160)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026), per the appendix production prep
sheet (doc-review/appendix-production-prep-2026-12-30.md, Ep160):

- **Scene-referred means proportional to the scene's light.** The
  prep sheet's Ep160 spine (ACES documentation): scene-referred
  values represent the scene itself — proportional to its light,
  linear (doubling the light doubles the number), and unbounded,
  with no fixed ceiling, so highlights far above one stay
  distinct. The lamp / window / sun ladder (relative brightness
  1 / 10 / 1000 in make_clips.py) is that proportionality stated
  as a schematic ratio, not a measured scene. The wording follows
  the spine's instruction: "unbounded / no fixed ceiling", never
  "infinite". → beat 1.
- **The opening recap is Ep159's audited claim, carried.** "One
  declared home where the math happens, chosen once and
  load-bearing" is the previous episode's working-space
  definition (its source.md anchors it in the OpenColorIO
  documentation model); this episode asks what kind of numbers
  belong in that space. → beat 1's first sentence.
- **Display-referred is the bounded other kind.** Display-referred
  values describe one particular device: bounded to the range
  from zero to one that a single device can show, with the look
  (contrast, brightness, a chosen rendering) already decided
  when the file was made; anything past the ceiling clips and
  flattens into one identical white. The sRGB photograph on a
  phone is the everyday specimen, exactly as the spine sets it.
  The claim is made at concept level about the encoding kind,
  not about any one device's specific rendering. → beat 2.
- **Why work scene-referred: the math behaves like light.** The
  spine's beat-3 ladder: doubling light doubles values (a second
  identical lamp); exposure is a single multiply shifting the
  whole scene; compositing and grading keep headroom because
  layers can add past one without destroying the highlights they
  carry; a value above one is information to spend later, not an
  error to fix; and the rendering for a particular screen
  happens once, at the very end (Ep159's audited output rule).
  The beat-3 demos compute exactly this: two lamp renders added
  as arrays, and one multiply applied to the whole ladder. →
  beat 3.
- **ACEScg and scRGB are the already-met specimens.** The spine
  names the series' HDR spaces — ACEScg, the ACES system's
  working space, and scRGB, the floating-point format built for
  high dynamic range — as scene-referred. Both are named here at
  exactly that level: kind, not primaries, white point, or
  encoding detail. → beat 4's second sentence.
- **ACES2065-1 is the archival scene-referred encoding.** ACES
  documentation, per the spine: ACES2065-1 is the scene-referred
  archive encoding of the ACES family, designed to hold the
  scene itself, not a rendering of it. The narration names the
  encoding and that design purpose only — it does not name its
  AP0 primaries, and no primaries or gamut claim is made. →
  beat 4's third sentence.
- **OCIO's scene_linear role is the same idea as a configuration
  label.** OCIO's documentation (per the spine: the scene_linear
  role family) assigns a configuration's scene-linear working
  space through the scene_linear role. → beat 4's fourth
  sentence — see the flag below on its exact phrasing.
- **Every tool in this appendix keeps its work scene-referred.**
  This is the prep sheet's beat-4 claim verbatim, and it is what
  licenses the next episode's single shared pipeline diagram
  (Ep161). It claims the appendix's five tools keep their work
  in scene-referred numbers; it does not claim they all use the
  same working space, library, or configuration. → beat 4's
  fifth and sixth sentences.
- **Flag — one narration phrasing goes a step past the spine.**
  Beat 4 says "the working spaces carry the scene linear role".
  In the OCIO model the scene_linear role is a single role a
  configuration assigns to its scene-linear (reference / working)
  space; the plural phrasing ("the working spaces carry the
  role") is looser than the documented model and than the
  spine's "scene_linear role family". The sentence's teaching
  point — the role names this episode's very idea inside a
  configuration — is supported; the plural wording is flagged
  here and in manifest.md, and panels.py is left untouched per
  the authoring instruction (any fix is the owner's call before
  recording).
- **Withheld:** spectral-precision claims of any kind; any
  camera-native / camera-raw scene-referred claim (the narration
  makes none — no camera data claim is audited or asserted);
  AP0 primaries and any specific space's primaries, white point,
  or numeric range beyond the schematic 1 / 10 / 1000 ladder;
  "infinite" range wording; and any substance about OpenColorIO
  beyond the scene_linear role label (OCIO's own episode is
  Ep172, not front-run here).
