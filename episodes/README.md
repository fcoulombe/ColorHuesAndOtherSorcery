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

Series order (folder names match the episode numbers — final
25-episode order, rename pass Dec 3, 2026):
1. `ep1-intro/` — Intro: Colors are complicated (series opener)
2. `ep2-whats-a-color-model/` — What's a Color Model (Color Fundamental arc)
3. `ep3-hsv/` — What is a Color Model? HSV
4. `ep4-lms-pantone-xyz/` — What is a Color Model? LMS, Pantones, LUV, XYZ
5. `ep5-color-space/` — What is a Color Space?
6. `ep6-dynamic-range/` — What is dynamic range?
7. `ep7-sdr/` — What is SDR? (Standard Dynamic Range)
8. `ep8-srgb-texture/` — What is an sRGB texture?
9. `ep9-bt-standards/` — What is ITU Recommendations BT Standards?
10. `ep10-ycbcr/` — What is Y'CbCr / YUV?
11. `ep11-ycbcr-texture/` — What is a YCbCr texture?
12. `ep12-dci-p3/` — What is DCI-P3? (source tab is two sentences — short episode)
13. `ep13-hdr/` — What is HDR? (High Dynamic Range)
14. `ep14-swapchain-colorspace/` — What is VK_EXT_swapchain_colorspace? (script draft only — folder does not exist yet)
15. `ep15-pq/` — What is PQ? (script draft only — folder does not exist yet)
16. `ep16-hlog/` — What is HLOG? (script draft only — folder does not exist yet)
17. `ep17-dolby-vision/` — What is Dolby Vision? (script draft only — folder does not exist yet)
18. `ep18-rgbm/` — What is RGBM? (script draft only — folder does not exist yet)
19. `ep19-bc6h/` — What is BC6H? (script draft only — folder does not exist yet)
20. `ep20-light-perception/` — What is Light and Perception?
21. `ep21-optics-lenses/` — What is Optic and Lenses?
22. `ep22-display-fundamentals/` — Display Fundamentals
23. `ep23-projectors/` — Projectors Technology
24. `ep24-screens/` — Screens Technology
25. `ep25-paint/` — How does paint work? (paint tab has no paint-specific research — built only from its subtractive-mixing material; see its source.md)

Shared series assets stay in `../episode/` (sting MP4s, dub track) and
`../cover-page-image.png`. Production rules: no presenter to camera;
accurate diagrams drawn programmatically; visuals text-free (words live in
script/panels/captions for localization — see `../i18n/`); every episode
ships landscape 1280x720 + native portrait 720x1280, each with and without
the sting.
