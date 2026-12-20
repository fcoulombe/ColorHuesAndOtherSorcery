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

Series order (folder names match the episode numbers —
30-episode order: Ep11 split Dec 4, 2026; HDR10/HDR10+ insertion
and the folder rename pass Dec 6, 2026; CICP moved up to 21 on
Dec 8, 2026 and back to 29 on Dec 19, 2026, folders renamed to
match both times):
1. `ep1-intro/` — Intro: Colors are complicated (series opener)
2. `ep2-whats-a-color-model/` — What's a Color Model (Color Fundamental arc)
3. `ep3-hsv/` — What is a Color Model? HSV
4. `ep4-lms-pantone-xyz/` — What is a Color Model? LMS, Pantones, LUV, XYZ
5. `ep5-color-space/` — What is a Color Space?
6. `ep6-dynamic-range/` — What is Dynamic Range?
7. `ep7-sdr/` — What is SDR? (Standard Dynamic Range)
8. `ep8-srgb-texture/` — What is an sRGB texture?
9. `ep9-lut/` — What is a LUT? (produced Dec 3, 2026 — finals 307.37 s landscape / 307.43 s portrait, 8 subtitle streams)
10. `ep10-bt-standards/` — What is ITU Recommendations BT Standards?
11. `ep11-ycbcr/` — What is YCbCr? (split Dec 4, 2026 — the model + new origins beat)
12. `ep12-ycbcr-matrix/` — What is YCbCr matrix? (split Dec 4, 2026 — the combined episode's beats 3–6)
13. `ep13-ycbcr-texture/` — What is a YCbCr texture?
14. `ep14-dci-p3/` — What is DCI-P3? (source tab is two sentences — short episode)
15. `ep15-hdr/` — What is HDR? (High Dynamic Range)
16. `ep16-pq/` — What is PQ?
17. `ep17-hlog/` — What is HLOG?
18. `ep18-hdr10-hdr10plus/` — What is HDR10 and HDR10+? (inserted Dec 6, 2026 — production is a separate task; folder holds cards + placeholder for now)
19. `ep19-dolby-vision/` — What is Dolby Vision?
20. `ep20-swapchain-colorspace/` — What is VK_EXT_swapchain_colorspace?
21. `ep21-rgbm/` — What is RGBM?
22. `ep22-bc6h/` — What is BC6H?
23. `ep23-light-perception/` — What is Light and Perception?
24. `ep24-optics-lenses/` — What is Optic and Lenses?
25. `ep25-display-fundamentals/` — Display Fundamentals
26. `ep26-projectors/` — Projectors Technology
27. `ep27-screens/` — Screens Technology
28. `ep28-paint/` — How does paint work? (paint tab has no paint-specific research — built only from its subtractive-mixing material; see its source.md)
29. `ep29-h273-cicp/` — What is H.273 / CICP? (produced Dec 8, 2026; moved here from Ep21 Dec 19, 2026)
30. `ep30-rainbow/` — What is a rainbow? (script draft only — folder does not exist yet; series finale)

Shared series assets stay in `../episode/` (sting MP4s, dub track) and
`../cover-page-image.png`. Production rules: no presenter to camera;
accurate diagrams drawn programmatically; visuals text-free (words live in
script/panels/captions for localization — see `../i18n/`); every episode
ships landscape 1280x720 + native portrait 720x1280, each with and without
the sting.
