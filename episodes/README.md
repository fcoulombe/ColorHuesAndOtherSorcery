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

Series order (folder names match the episode numbers — renamed Dec 3, 2026):
1. `ep1-intro/` — Intro: Colors are complicated (series opener)
2. `ep2-whats-a-color-model/` — What's a Color Model (Color Fundamental arc)
3. `ep3-hsv/` — What is a Color Model? HSV
4. `ep4-lms-pantone-xyz/` — What is a Color Model? LMS, Pantones, LUV, XYZ
5. `ep5-color-space/` — What is a Color Space?
6. `ep6-dynamic-range/` — Dynamic Range, Transfer Function and Tone Mapping
7. `ep7-sdr/` — What is SDR? (Standard Dynamic Range)
8. `ep8-srgb-texture/` — What is an sRGB texture?
9. `ep9-ycbcr/` — What is Y'CbCr / YUV?
10. `ep10-ycbcr-texture/` — What is a YCbCr texture? (planned — not yet produced; folder does not exist yet)
11. `ep11-dci-p3/` — What is DCI-P3? (source tab is two sentences — short episode)
12. `ep12-hdr/` — What is HDR? (High Dynamic Range)
13. `ep13-light-perception/` — Light and Perception
14. `ep14-bt-standards/` — What is ITU Recommendations BT Standards?
15. `ep15-optics-lenses/` — Optic and Lenses
16. `ep16-display-fundamentals/` — Display Fundamentals
17. `ep17-projectors/` — Projectors Technology
18. `ep18-screens/` — Screens Technology
19. `ep19-paint/` — How does paint work? (paint tab has no paint-specific research — built only from its subtractive-mixing material; see its source.md)

Shared series assets stay in `../episode/` (sting MP4s, dub track) and
`../cover-page-image.png`. Production rules: no presenter to camera;
accurate diagrams drawn programmatically; visuals text-free (words live in
script/panels/captions for localization — see `../i18n/`); every episode
ships landscape 1280x720 + native portrait 720x1280, each with and without
the sting.
