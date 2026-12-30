# What is CAM16? — claims anchors (source.md)

Audited Dec 30, 2026, before recording, against the commissioned fact
spine. Primary sources: Li et al. 2017 and CIE 248:2022.

- **Definition.** CAM16 is a color APPEARANCE model: unlike CIELAB,
  its inputs include the viewing conditions, because the same XYZ
  stimulus genuinely looks different under different conditions.
  Narration: "CAM16 is a color appearance model: it takes the room
  as an input, alongside the color." ✓ (Li et al. 2017, abstract /
  model inputs.)
- **Viewing-condition inputs.** The adopted white, the adapting
  luminance, the background, and the surround (average / dim /
  dark) are model inputs. Narration lists exactly these four, with
  the surround glossed as living room / dim office / cinema —
  narration colour for the standard average/dim/dark categories,
  flagged as gloss, not a standard's wording. ✓
- **Hunt effect.** Colorfulness rises with luminance level.
  Narration: "colorfulness rises as the light level rises." ✓
- **Stevens effect.** Perceived contrast rises with luminance.
  Narration: "perceived contrast rises with luminance too." ✓
- **Simultaneous contrast / background.** The background pushes
  apparent lightness (a patch on a dark background looks lighter
  than the identical patch on a bright background). Narration:
  "a dark background and a bright one push its apparent lightness
  in opposite directions." ✓ — and beat 1's visual demonstrates it
  with an IDENTICAL-RGB patch on two backgrounds (honest demo).
- **Correlates.** Lightness J, brightness Q, chroma C,
  colorfulness M, saturation s, hue angle h and hue composition H.
  J/C/h are the relative (white-referenced) trio; Q/M are the
  absolute companions; s is relative-to-brightness in the model —
  narration groups Q/M/s as "absolute partners" only loosely:
  the spoken line is "Their absolute partners are Q, brightness;
  M, colorfulness; and s, saturation, plus H, hue composition,"
  followed by "J and C describe the color relative to its setting;
  Q and M describe it on an absolute scale" — the precise
  absolute claim is made only for Q and M. ✓ (Li et al. 2017,
  correlate definitions.)
- **Publication.** Changjun Li, Zhiqiang Li, Zhifeng Wang, Yang Xu,
  Ming Ronnier Luo, Guihua Cui, Manuel Melgosa, Michael H. Brill
  and Michael Pointer, "Comprehensive color solutions: CAM16,
  CAT16, and CAM16-UCS", Color Research & Application 42(6):
  703–718, 2017 (DOI 10.1002/col.22131) — ten authors total.
  Narration: "in 2017, in a paper by Changjun Li and nine
  co-authors." ✓
- **Repair of CIECAM02.** CIECAM02 (CIE 159:2004) did chromatic
  and luminance adaptation in two different spaces and could break
  down (implausible / negative results for some saturated colors,
  famously some blues). CAM16 performs both adaptations in ONE
  space, is simpler, predicts visual data as well as or better
  than CIECAM02, and removes the breakdowns. Narration matches,
  hedged exactly as the spine states. ✓ (Li et al. 2017.)
- **Three parts.** CAM16 (the model), CAT16 (its chromatic
  adaptation transform, replacing CAT02 — the transform modern
  color management uses to move colors between whites), and
  CAM16-UCS (a uniform color space built from the correlates, for
  color differences, replacing CAM02-UCS). Narration names all
  three and CAT02 as the replaced transform; CAM02-UCS is not
  named in narration (kept here as the anchor). ✓
- **CIE adoption.** The CIE adopted the model as CIECAM16,
  CIE 248:2022 — the current CIE color appearance model for
  color management systems. Narration: "in CIE 248, in 2022 —
  its current color appearance model for color management
  systems." ✓
- **HCT.** Google's HCT color system (Material Design / Material
  You dynamic color) is built on CAM16: HCT takes its hue and
  chroma from CAM16 and its tone from CIELAB's L*. Narration
  matches. ✓ (Google Material Color Utilities documentation.)
- **Cross-references.** Previous Ep127 IPT (IPT deliberately
  assumes adaptation is handled before it and models no viewing
  conditions — CAM16 is the opposite bet); Next Ep129 Adobe RGB
  (the atlas turns from appearance models back to working
  spaces). No episode above 133 is referenced by number. ✓
- **Visual honesty.** No full CAM16 implementation is claimed.
  Beat 1's dim/bright rendering is a simplified demonstration
  computed in make_clips.py: the same base color with its chroma
  scaled by a luminance factor (the Hunt direction) and its
  contrast scaled likewise (the Stevens direction), labelled on
  screen as effects, not as CAM16 outputs. The simultaneous-
  contrast patch is a genuinely identical RGB on two backgrounds.
  The correlates diagram (beat 2) is a labelled diagram, not
  computed correlates. Source.md states this plainly, per the
  commission.
- **Withheld:** no CAM16 forward-model equations in narration or
  on screen (the full model is CIE 248's text); no claim that
  CAM16-UCS replaces anything by name in narration beyond
  "for measuring color differences"; surround glosses flagged
  as narration colour above.
