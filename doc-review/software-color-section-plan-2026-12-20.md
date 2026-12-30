# Color in Software section — planned expansion (SCOPING)

Directed by François, Dec 20, 2026 ("Then we need another section to
explain how color work in softwares. What is opencolorio, What is
color in Davinci resolve, I'm not sure what else but there has to be
more"), scope and placement approved the same day ("Looks good").
Status: scoping only, no drafts commissioned.

## The gap this fills

The series explains color science and imaging technique but never how
working software actually manages color. It also has no ACES episode
anywhere — ACES is pronounced in the HDR block's narration and never
gets its own; in this section it is the keystone, because OpenColorIO
is mostly the plumbing that carries ACES.

## Episodes (43–48)

43. **What is OpenColorIO?** — the open-source color-management
    framework under nearly every pro tool: configs, color spaces,
    transforms. Born at Sony Pictures Imageworks, now an Academy
    Software Foundation project.
44. **What is ACES?** — the Academy Color Encoding System: input
    transforms in, the rendering transform, output transforms out;
    why productions standardize on it.
45. **What is Color in DaVinci Resolve?** — Resolve Color Management,
    DaVinci Wide Gamut / Intermediate as the working space, timeline
    vs output color space.
46. **What is Color in Blender?** — Filmic's replacement by AgX, and
    Blender shipping an OCIO config: the free tool most viewers have
    actually touched.
47. **What is Color in Unreal Engine?** — the ACES filmic tonemapper,
    working vs display space; François's professional home turf.
48. **What are ICC Profiles?** — the other color-management world:
    Photoshop, ColorSync, LittleCMS. OCIO and ICC solve the same
    problem with opposite philosophies; the contrast closes the
    section.

Scoped but NOT adopted: **What is Color in Nuke?** and **What is
Color in Unity?** — alternates, same status as the measurement and
convolution alternates.

## Placement

Ruled Dec 20, 2026: immediately after Convolution (38–42), closing
the technique cluster before Image Codecs. Series becomes 73
episodes; Image Codecs shift to 49–55, Video Codecs 56–61,
Light/Optics/Perception 62–64, Displays and Projectors 65–67,
Paint 68, Measurement 69–73.

## Status

Scoping, Dec 20, 2026. Script drafts wait for François's word, same
as the alpha, filtering, anti-aliasing and convolution drafts.
