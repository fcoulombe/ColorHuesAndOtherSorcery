# Source anchors — What is HDR in Unity? (Ep169)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026), per the appendix production prep
sheet (doc-review/appendix-production-prep-2026-12-30.md, Ep169
section):

- **HDRP enables HDR output in Player settings.** Unity's HDRP
  documentation page "High Dynamic Range (HDR) Output": HDR output
  is enabled via the Player setting "Use display in HDR mode";
  current versions expose the pair Allow HDR Display Output + Use
  HDR Display Output. → beat 3's "you tick Use Display in HDR Mode;
  current versions split it into allowing HDR and using the HDR
  display output".
- **URP enables it via its own setting.** Unity's URP HDR Output
  documentation exposes "Allow HDR Display Output". → beat 3's "the
  universal render pipeline offers its own Allow HDR Display Output".
- **HDR output requires the Linear color space.** Both the HDRP and
  URP HDR-output pages state the prerequisite: the project Color
  Space must be Linear; gamma projects cannot use HDR display
  output. → beat 3's "the project must run in the linear color
  space — gamma projects are simply not offered the door".
- **HDR tonemapping is anchored in nits.** The HDR output docs
  define the tonemapping anchors in nits: Paper White, minimum
  brightness and maximum brightness; the values are detected from
  the connected display when it reports them, or set manually.
  → beat 3's three anchors and beat 4's negotiation framing.
- **Modes: Neutral and ACES.** Per the HDRP HDR-output docs:
  Neutral tonemapping performs range reduction following BT.2390
  by default; ACES tonemapping ships as fixed presets targeting
  displays with peaks of 1000, 2000 and 4000 nits. → beat 4, stated
  at exactly that level ("by default"; "presets aimed at displays
  peaking at…").
- **Unlit / UI brightness follows Paper White.** In HDR output
  mode, the docs anchor unlit material and user-interface
  brightness to Paper White, so interface elements do not scale
  with the scene's peak. → beat 4's "unlit materials and the user
  interface sit at paper white".
- **HDR rendering itself is older than HDR output.** Unity's
  long-standing camera HDR setting renders the scene into a
  floating-point buffer with values past 1.0, unclipped, and bloom
  is computed from that over-range data — the standard documented
  behaviour of the camera HDR + post-processing path. → beat 1
  (float buffer, values of four or sixteen as illustrative scene
  values, bloom from the past-1 region) and beat 2 (the tonemapper
  as the SDR presentation the same scene has always received;
  HDR output adds a wider presentation, it does not replace
  tonemapping).
- **SDR fallback.** A build with HDR output enabled still presents
  through tonemapping on displays that do not support HDR output —
  stated at the level of the docs' presentation model. → beat 4's
  closing fallback sentence.
- **Withheld:** per-platform / per-OS HDR support matrices and
  version-by-version setting renames beyond the documented
  Allow + Use pair (moving targets); any specific paper-white nit
  figure (docs expose it as a settable/detected value, not a fixed
  constant — the script names no number); swapchain format detail
  (belongs to the swapchain episode, not this one).
