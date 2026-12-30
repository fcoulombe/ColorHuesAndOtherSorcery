# CHAOS — episodes

Show renamed "CHAOS" (subtitle: "Color, Hues, And Other Sorcery") on
Nov 26, 2026 — final name, superseding an interim pick of "Colors Are
Hard" the same day. The sting, outro and episode title cards carry the
CHAOS branding; "Color Science for Computer Graphics" is now only the
manuscript Doc's title.

Every episode lives in its own folder and must be re-creatable from scratch
from that folder: `script.md` (words), `clips/` (archived generated clips —
prompts in the manifest, but regeneration will not be identical, so the
clips are kept), `audio/` (archived TTS narration), `panels/` + `panels.py`
(portrait frames and captions), `build.py` (run it to rebuild all outputs
into `out/`), `manifest.md` (inputs, prompts, assignments, known issues).

Series order (folders are NUMBERLESS slugs now — the order lives in
`../build-tools/sections.json`, the single source of truth from the
Dec 20, 2026 sections refactor; episode numbers are derived from an
episode's flat position in that file, so a reshuffle edits
sections.json and renumbers records, never folders):

## Color Fundamentals
1. `intro/` — Colors Are Complicated (series opener)
2. `whats-a-color-model/` — What is a Color Model? (Color Fundamental arc)
3. `hsv/` — What is a Color Model? HSV
4. `lms-pantone-xyz/` — What is a Color Model? LMS, Pantones, LUV, XYZ
5. `color-space/` — What is a Color Space?
6. `dynamic-range/` — What is Dynamic Range?

## SDR
7. `sdr/` — What is SDR? (Standard Dynamic Range)
8. `srgb-texture/` — What is an sRGB Texture?
9. `lut/` — What is a LUT? (produced Dec 3, 2026 — finals 307.37 s landscape / 307.43 s portrait, 8 subtitle streams)
10. `bt-standards/` — What is ITU Recommendations BT Standards?
11. `ycbcr/` — What is Y′CbCr? (split Dec 4, 2026 — the model + new origins beat)
12. `ycbcr-matrix/` — What is Y′CbCr Matrix? (split Dec 4, 2026 — the combined episode's beats 3–6)
13. `ycbcr-texture/` — What is Y′CbCr Texture?

## HDR
14. `dci-p3/` — What is DCI-P3? (source tab is two sentences — short episode)
15. `hdr/` — What is HDR? (High Dynamic Range)
16. `pq/` — What is PQ?
17. `hlog/` — What is HLOG?
18. `hdr10-hdr10plus/` — What is HDR10 and HDR10+? (inserted Dec 6, 2026 — production is a separate task; folder holds cards + placeholder for now)
19. `dolby-vision/` — What is Dolby Vision?

## Image and Video Codecs
20. `swapchain-colorspace/` — What is VK_EXT_swapchain_colorspace? (bridge into the Codecs section)
21. `hdr-color-data/` — What is HDR Color Data? (NEW — produced Dec 20, 2026; finals 312.33 s landscape / 312.38 s portrait; owner-approved "very good")
22. `rgbm/` — What is RGBM?
23. `bc6h/` — What is BC6H? (home section is Codecs; cross-listed in the HDR playlist)
24. `image-codec-fundamentals/` — Image Codec Fundamentals (planned — script draft in `../doc-review/`, no folder yet)
25. `tga-jpeg-png/` — TGA/JPEG/PNG (planned — script draft in `../doc-review/`, no folder yet)
26. `hardware-image-codecs/` — Hardware Image Codecs (DXT/ASTC) (planned — script draft in `../doc-review/`, no folder yet)
27. `bc7/` — BC7 (planned — script draft in `../doc-review/`, no folder yet)
28. `video-codec-fundamentals/` — Video Codec Fundamentals (planned — script draft in `../doc-review/`, no folder yet)
29. `h264/` — H.264 (planned — script draft in `../doc-review/`, no folder yet)
30. `h265/` — H.265 (planned — script draft in `../doc-review/`, no folder yet)
31. `vp9-and-family/` — VP9 and Family (planned — script draft in `../doc-review/`, no folder yet)
32. `av1/` — AV1 (planned — script draft in `../doc-review/`, no folder yet)
33. `h273-cicp/` — What is H.273 / CICP? (produced Dec 8, 2026; moved here from Ep21 Dec 19, 2026)

## Light, Optics and Perception
34. `light-perception/` — What is Light and Perception?
35. `optics-lenses/` — What is Optic and Lenses?

## Displays and Projectors
36. `display-fundamentals/` — Display Fundamentals
37. `projectors/` — Projectors Technology
38. `screens/` — Screens Technology

## Paint
39. `paint/` — How does paint work? (paint tab has no paint-specific research — built only from its subtractive-mixing material; see its source.md)

## Finale (outside the sections)
40. `rainbow/` — What is a Rainbow? (script draft only — folder does not exist yet; series finale)

Shared series assets stay in `../episode/` (sting MP4s, dub track) and
`../cover-page-image.png`. Production rules: no presenter to camera;
accurate diagrams drawn programmatically; visuals text-free (words live in
script/panels/captions for localization — see `../i18n/`); every episode
ships landscape 1280x720 + native portrait 720x1280, each with and without
the sting.
