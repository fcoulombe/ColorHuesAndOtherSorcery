# Source anchors — What is a Color Pipeline? (Ep161)

Authored Dec 30, 2026 in the appendix production wave. Design and
spine per doc-review/appendix-production-prep-2026-12-30.md (Ep161):
a synthesis of the Ep159/160 concept spines plus the shared
architecture of the three produced source episodes. Every
load-bearing claim was anchored BEFORE recording:

- **The five moves (beat 1).** The appendix's own spine, stated in
  the Ep159 design (doc-review prep sheet): one declared working
  space where the math happens; imports converted in at the door
  (input transforms); output rendered once, at the end, per screen.
  Ep160 supplies the scene-referred character of the working values
  (proportional to scene light, linear, unbounded). The five-move
  sequence — identify the input, convert to the working space,
  work, transform for the output, display — is the synthesis the
  prep sheet commissions; no single vendor document states it in
  this form, and the script presents it as the series' own diagram,
  not as a quotation.
- **OCIO vocabulary (beats 1–2).** Color spaces, roles, displays /
  views and input transforms are the OpenColorIO documentation's
  vocabulary, carried from the Ep159 spine (OCIO docs). "Input
  transform" = the conversion that restates incoming numbers in the
  working space; "output transform" = the conversion that renders
  finished working-space values for a specific display. The script
  defines both at exactly that level.
- **Resolve anchor (beats 1, 3).** episodes/davinci-resolve-color/
  source.md: the Resolve manual's color management chapter — Resolve
  Color Management identifies what comes in, decides where the
  grading happens, and renders for the target screen, met by the
  colorist as three menus (input, timeline, output) on a settings
  page, with no external config file. → beat 3's "settings page"
  preview. Per-tool settings detail is WITHHELD here (belongs to
  Ep162/163).
- **Blender anchor (beats 1, 3).** episodes/blender-color/source.md:
  the Blender Manual, Color Management chapter — Blender's color
  management is built on OpenColorIO, the library ships inside it
  with a configuration; images enter through named color spaces;
  rendering and compositing happen in a scene-linear space; what is
  seen is a view. → beat 3's "a view menu over an embedded library".
  Filmic/AgX and per-view detail are WITHHELD here (belong to
  Ep164/165).
- **Unreal anchor (beats 1, 3).** episodes/unreal-engine-color/
  source.md: Epic's UE 4.15 release notes and the UE5 Color
  Pipeline / Working Color Space documentation — the working color
  space is a project (engine) setting, and Unreal ships an
  OpenColorIO plug-in (a configuration asset; editor viewport and
  movie render queue can use the pipeline's spaces and views).
  → beat 3's "an engine setting plus a plug-in". Console variables,
  nit figures and per-setting detail are WITHHELD here (belong to
  Ep166/167).
- **Transforms as mathematics or baked table (beat 2).** A transform
  may be evaluated as a formula/curve or pre-sampled into a
  look-up table (LUT); the LUT is named in passing only — its own
  treatment is the series' earlier LUT episode (Ep9 in the current
  order), and no LUT construction, size or interpolation claim is
  made here.
- **The failure catalogue (beat 4)** — each failure is the negation
  of a documented rule in the anchors above, stated at that level:
  (a) double transform — applying the same conversion twice applies
  its curve twice (arithmetic, not a vendor claim); (b) unconverted
  texture — the Blender source script's own warning, carried
  verbatim in substance: a display-encoded color texture left
  unconverted leaves "the render quietly, mathematically wrong";
  (c) data through a color transform — the shared discipline of all
  three source scripts: data that is not color (normal maps,
  roughness, masks) is flagged non-color / marked as data so no
  transform touches it; running it through one corrupts the data's
  meaning (normals encode direction, not color); (d) display-
  referred round-trip — Ep160's spine: display-referred values are
  bounded to the device (0 to 1, the look baked); scene values
  passed through that bound are clipped to it and the headroom
  above one is not recoverable downstream.
- **Withheld:** all per-tool settings detail (menu names beyond the
  interface level used in beat 3, defaults, version specifics);
  any claim that all tools use OpenColorIO (they do not — Resolve
  implements the architecture privately and meets it as built-in
  menus, per its source anchor; the script's beat 3 says only that
  Blender's library is embedded and Unreal's is a plug-in); ACES
  system detail (ACES may be named factually where a tool
  implements it — this episode does not need it and does not name
  it); spectral or precision claims of any kind.
