# Source anchors — What is SDR in Blender? (Ep164)

Authored Dec 30, 2026 in the appendix production wave. This episode
inherits the audit of the PRODUCED source episode,
episodes/blender-color (script + source.md, produced Dec 21, 2026
from the owner-approved draft): every load-bearing claim below was
anchored there BEFORE that episode's recording, and the anchors are
carried here unchanged. The prep sheet
(doc-review/appendix-production-prep-2026-12-30.md, Ep164) fixes the
inheritance: beats 2–3 substantially, beat 4's AgX material, beat 1
re-framed.

## Substance sources (carried from the source episode)

- **The Blender Manual, Color Management chapter** (read Dec 20,
  2026 for the source episode): OpenColorIO ships inside Blender as
  its color-management library, with a configuration; images enter
  through named color spaces; rendering and compositing happen in a
  scene-linear space; the monitor shows a VIEW — a rendering of the
  scene, not the scene itself. → beat 1.
- **Working space = Linear Rec. 709** (the manual): the Rec. 709
  primaries with the encoding curve removed, so values are
  proportional to light — doubling light doubles values. → beat 1's
  "linear Rec. seven oh nine" and "Double the photons, and values
  double".
- **Texture and data discipline** (the manual): color textures
  arrive display-encoded (sRGB) and are converted into the working
  space before rendering; an unconverted texture renders
  mathematically wrong. Data that is not color (normal maps,
  roughness maps, masks) is flagged Non-Color and no transform
  touches it. → beat 2.
- **Renders out** (the manual): the render is kept in floating
  point in the scene-linear space; OpenEXR is the recommended
  intermediate file, storing the scene with nothing rendered away;
  saving a display file (PNG) applies the view on the way out, while
  the EXR keeps the scene intact for compositing, grading or a
  future display. → beat 2's close, "The file outlives the display".
- **Filmic — Wikipedia, "Filmic"** (read Dec 20, 2026 for the source
  episode): before Filmic, Blender's standard view was a plain
  conversion that clipped scene-linear brightness flat (skies to
  featureless white, lamps blown out). Troy Sobotka contributed
  Filmic in 2017; it rolls highlights off gently, keeps contrast
  through the middle tones and lets bright colors desaturate as
  cameras do; it became the default view. → beat 3, whole.
- **AgX** (facts as in the source draft, honored exactly): Blender 4
  (2023) replaced Filmic as the default view with AgX, Sobotka's
  successor — some 16.5 stops of range, with overexposed colors
  heading toward white the way film and real cameras behave, fixing
  Filmic's famous flaw (a hard-pushed color, e.g. a neon sign,
  wandering through hues never in the scene on its way to white).
  Filmic remains in the list, marked deprecated, so old files still
  match themselves. → beat 4.
- **Khronos PBR Neutral** (source draft facts): a neutral view
  transform from the Khronos Group, built for product work, so a
  rendered material matches the sRGB color it was fed. → beat 4.
- **Configuration swapping** (the manual, via the source episode):
  Blender can be pointed at a different OpenColorIO configuration
  instead of its shipped one. The source episode taught the
  mechanism (the standard environment variable, ACES configurations
  included); per the prep sheet this episode re-aims the passage
  forward in ONE clause — "The configuration can be swapped for a
  studio's own — the machinery of this appendix's finale" — because
  OpenColorIO is the appendix's finale (Ep172), named here only as
  the destination. No mechanism is taught in this episode.

## Framing (prep-sheet rulings, not factual claims)

- Beat 1 names OpenColorIO once, as the library this appendix ends
  with — no "library from three episodes ago" (the source episode's
  framing, written when OCIO preceded it). "The same architecture
  the last three episodes built" becomes "the architecture this
  appendix opened with" — the appendix's opening episodes in general
  terms, no numbers, no spoken episode numbers anywhere.
- Beat 4's close is the prep sheet's: all this view machinery exists
  because the render holds more than an SDR screen can show — the
  handoff to Ep165, "What is HDR in Blender?", by title.

## Deliberately not claimed (carried from the source draft)

- The source draft's withheld list (see
  files/doc-review/ep67-color-in-blender-script-draft-2026-12-20.md)
  is honored exactly; nothing withheld there is claimed here.
- Dropped in the tightening (recorded in manifest.md): the
  declared-display passage (sRGB monitors vs Apple Display P3), the
  additivity example (two one-lamp renders), and the
  config-borrowing mechanism — none is contradicted, only omitted or
  re-aimed per the prep sheet.
