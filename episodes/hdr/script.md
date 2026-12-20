# Episode 15 — What is HDR? (High Dynamic Range)
> Numbering: renumbered Dec 20, 2026 (sections refactor) — this is Episode 15 of 40; files/build-tools/sections.json is the authoritative order. Header remarks below date from production and may cite the numbering of their time.


Color Fundamental arc, Episode 15. Source: source.md in this folder (the Doc's
"HDR" tab), paraphrased into spoken narration — never read verbatim.
Voice: Helio (avocado_v2:MAI_03), assembled at atempo 0.92 like Episodes 1–15.
Acronyms are written spaced or spelled out for the TTS voice ("H D R",
"P Q", "H L G"); panels.py carries the display version for captions.
Narration: ~434 words (display count), 6 beats. Title card: "What is HDR?" with subtitle
line "High Dynamic Range" (the Doc's title spells it "Hight" — corrected).

## Beat 1 — What HDR is (clip: beat1.mp4)
"What is H D R? High dynamic range video is not one trick. It is a package. New transfer functions, P Q or H L G, replace the old gamma curve. The color gamut widens, all the way up to Rec. twenty twenty. And the bit depth grows to ten or twelve bits, so the bigger range does not fall apart into bands. That whole package is what Rec. twenty-one hundred standardizes, and Episode Ten takes that standard apart."

## Beat 2 — Wide color gamut (clip: beat2.mp4)
"Start with color. Measure a gamut against every color a human can see, the C I E nineteen thirty-one diagram, and the gaps are stark. Rec. twenty twenty covers seventy-five point eight percent of all visible colors. D C I P three covers fifty-three point six percent. Rec. seven oh nine, the old S D R standard, covers just thirty-five point nine percent. A wider gamut stretches the same bits further apart — which is why H D R delivery uses ten or twelve bits, and why production formats like Aces store the picture as sixteen-bit half-floats, to keep gradients smooth. And Aces, the Academy's encoding system, was built for exactly this job."

## Beat 3 — PQ (clip: beat3.mp4)
"Now the transfer function. P Q, the Perceptual Quantizer, published as S M P T E S T twenty eighty-four, replaces gamma completely. Its values, from zero to one, map onto zero to ten thousand candelas per square meter: ten thousand nits. It is built around how we actually perceive banding. Twelve bits of P Q show no visible banding at all, where a simple power curve stretched to the same range would need fifteen bits. P Q is the engine inside H D R ten, H D R ten plus, and Dolby Vision."

## Beat 4 — HLG (clip: beat4.mp4)
"H L G, Hybrid Log-Gamma, takes a different road. It was developed jointly by the B B C and N H K. In the shadows it behaves like the familiar gamma curve. In the highlights it switches to a logarithmic curve, which is where the hybrid name comes from. Because the shadow half follows the familiar gamma curve, H L G is backward compatible: an S D R display that can handle the Rec. twenty twenty container can still show a watchable picture. The H L G format itself pairs B T twenty twenty primaries with ten-bit depth."

## Beat 5 — Static vs dynamic metadata (clip: beat5.mp4)
"Brightness that extreme needs instructions. H D R ten carries static metadata: one description for the whole film. S T twenty eighty-six records the mastering display's color volume, while Max C L L and Max F A L L record the brightest pixel and the brightest average frame. Useful, but fixed. H D R ten plus makes that metadata dynamic: it updates scene by scene, or even frame by frame, so every display tone-maps with the full picture, not one average guess."

## Beat 6 — Dolby Vision (clip: beat6.mp4)
"Dolby Vision came first. Launched in twenty fourteen, it was the first H D R format available. It also uses dynamic metadata, adjusting the picture per shot or per frame, to match what your display can actually do. Some profiles deliver two layers: a base layer, plus an enhancement layer that rebuilds the full-quality image on top. And its mastering displays must cover at least ninety-nine percent of D C I P three. H D R, in the end, is range, color, and instructions, working together."
