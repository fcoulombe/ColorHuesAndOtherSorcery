# Source anchors — What is SDR in Substance Painter? (Ep170)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026), per the appendix production prep
sheet (doc-review/appendix-production-prep-2026-12-30.md, Ep170
section). Spine: Adobe's Substance 3D Painter documentation — the
7.4 release notes, the Color Management page, and the Color
Management with OpenColorIO page.

- **OCIO color management arrived in Painter 7.4, on OCIO v2.** The
  7.4 release notes (released Nov 24, 2021) introduce color
  management based on OpenColorIO v2. → beat 3's "November twenty
  twenty-one … Painter seven point four … O C I O — version two".
  The script says the month and year only; the exact day (Nov 24)
  is recorded here, not narrated.
- **Project color management engines: Legacy, OpenColorIO, Adobe
  ACE.** The Color Management page lists the three engines a project
  can choose. **Legacy is the default**, and it is the pre-7.4
  behaviour preserved: predefined color management in which color
  textures are read as sRGB and the work happens in Linear sRGB,
  with gamma correction handled by Painter's built-in rules — no
  configuration file is read. → beat 2 entire, and beat 3's engine
  list ("Legacy, O C I O, or Adobe's own A C E").
- **Shipped OCIO configurations.** The Color Management with
  OpenColorIO page documents the configurations Adobe ships:
  **Substance** (working space Linear), **ACES 1.0.3** and
  **ACES 1.2** (working space ACEScg), or a **Custom** configuration
  supplied by the user/studio. → beat 3's config list, spoken as
  "one point zero point three, and one point two … Aces C G".
  ACES is named only as the real-world configuration family Painter
  ships — never as an episode of this series (prep-sheet rule).
- **The project stores its configuration.** Under OpenColorIO, the
  project's configuration is stored with the project as its
  config.ocio file. → beat 3's close: "stored inside the project,
  in its config dot ocio file — the declaration travels with the
  work".
- **Channel table — color-managed vs data.** The docs predefine
  which channels are color-managed and which pass through as data:
  - Color-managed (color): base color, diffuse, coat color,
    scattering color, transmissive color (the docs' list continues
    beyond these; the script names the documented head of the list
    and does not claim it is exhaustive).
  - Data / passthrough: roughness, metalness, normal, ambient
    occlusion (likewise the documented head of the data list).
  → beat 4's two kinds and its named channels, in the docs' order.
- **Viewport display transform per view.** Under color management
  the viewport's display transform is switchable per view. → beat
  4's "a display transform that can be switched per view".
- **Export color spaces per bit depth; $colorSpace keyword.** The
  OCIO settings carry export color-space choices set per bit depth,
  and the export filename keyword $colorSpace writes the texture's
  color space into the exported file's name. → beat 4's export
  sentence, spoken "the dollar colorSpace keyword can stamp that
  space straight into the exported filename".
- **Beat 1's problem is framing, not a doc claim:** color is chosen
  by eye in Painter's viewport and the exported texture is rendered
  elsewhere; the episode asserts only that differing interpretations
  of the same values change the rendered result — the appendix's
  standing thesis (Ep159–161), computed on screen in make_clips.py
  (the same values displayed as sRGB vs reinterpreted as linear and
  re-encoded), not attributed to Adobe's documentation.
- **Withheld:** per-version changes after 7.4 (engine/config details
  are stated at the 7.4 introduction level the prep sheet audited);
  the floating-point / HDR side of the same pages (8/16-bit vs
  float defaults, environment-map override, EXR export) — that is
  Ep171's spine, untouched here beyond the closing handoff by title;
  any claim about how other applications interpret Painter exports
  beyond the generic renderer handoff of beat 1.
