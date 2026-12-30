# Card Hue Map — measured intro-card hues across the series

Dec 27, 2026 · Owner observation: "Look at the color card. We have too many sections starting with orange."

**Verdict: confirmed.** Of the 11 sections whose opening episode has a rendered final, **5 open in the orange band (15–55°)**: Color Fundamentals (28.8°), Alpha Compositing (34.9°), Light and Perception (54.0°, amber edge), Optics and Lenses (41.4°) and Projectors (20.3°). Cameras' first produced episode (Ep55 Exposure, 31.0°) is orange too, making **6 of the 12 "first cards" a viewer can actually meet orange or amber**. All six sit inside a single 33.7°-wide cluster (20.3–54.0°).

Method: settled intro-card frame (6.5 s) of each episode's landscape with-intro-outro master (Mac finals canonical; staging-package masters cross-checked on six episodes — identical values). Dominant hue = circular median hue of saturated pixels (S ≥ 0.35), the same method as the Dec 27 card-match passes; spot values reproduce those passes within ~1° (Ep22: 34.9 vs 34.3; Ep30: 54.0 vs 52.2–53.2; Ep35: 24.7 vs 24.0). 79 of the 168 episodes have rendered finals; 14 of 19 sections have at least one.

Strip chart: `files/hidden_files/card-hue-map-2026-12-27/hue-strip.png`

## Section openers

| Section | Opener | Measured | Color | Nominal | Note |
|---|---|---|---|---|---|
| Color Fundamentals | Ep1 Colors Are Complicated | 28.8° | orange ⚠ ORANGE | 0.0° | |
| SDR | Ep7 What is SDR? | 132.7° | green | 105.0° | |
| HDR | Ep15 What is HDR? | 152.3° | teal-green | 125.1° | |
| Alpha Compositing | Ep22 What is Alpha? | 34.9° | orange ⚠ ORANGE | 7.7° | |
| Light and Perception | Ep30 What is Light and Perception? | 54.0° | amber ⚠ ORANGE | 27.7° | |
| Optics and Lenses | Ep42 What is Optic and Lenses? | 41.4° | orange ⚠ ORANGE | 237.8° | |
| Cameras | Ep52 (no final) | — | — | 172.9° | First final: Ep55 What is Exposure? — 31.0° orange ⚠ ORANGE |
| Screens | Ep61 Display Fundamentals | 303.5° | purple | 330.5° | |
| Projectors | Ep70 Projectors Technology | 20.3° | orange ⚠ ORANGE | 128.1° | |
| Paint | Ep74 How does paint work? | 207.5° | sky blue | 318.1° | |
| Measurement | Ep80 (no finals in section) | — | — | 63.1° | |
| Image Codecs | Ep85 (no final) | — | — | 30.7° | First final: Ep89 What is RGBM? — 108.7° green |
| Video Codecs | Ep92 (no final) | — | — | 273.2° | First final: Ep97 What is H.273 / CICP? — 167.6° teal-green |
| Filtering | Ep98 What is Point Sampling? | 266.6° | violet | 18.3° | |
| Anti-Aliasing | Ep105 (no finals in section) | — | — | 260.8° | |
| Convolution | Ep111 (no final) | — | — | 5.9° | First final: Ep112 What is Gaussian Blur? — 285.2° purple |
| Color Spaces and Models | Ep116 (no finals in section) | — | — | 333.4° | |
| Blend Modes | Ep130 (no finals in section) | — | — | 98.5° | |
| Color in Software | Ep155 (no final) | — | — | 296.2° | First final: Ep168 What is OpenColorIO? — 140.4° green |

## Collisions between openers (≤ 30° apart)

The five orange openers are not just the same color family — they are nearly the *same color*:

| Pair | Δ |
|---|---|
| Ep1 Fundamentals 28.8° ↔ Ep22 Alpha 34.9° | 6.1° |
| Ep22 Alpha 34.9° ↔ Ep42 Optics 41.4° | 6.5° |
| Ep1 Fundamentals 28.8° ↔ Ep70 Projectors 20.3° | 8.5° |
| Ep1 Fundamentals 28.8° ↔ Ep42 Optics 41.4° | 12.6° |
| Ep30 Light 54.0° ↔ Ep42 Optics 41.4° | 12.6° |
| Ep22 Alpha 34.9° ↔ Ep70 Projectors 20.3° | 14.6° |
| Ep22 Alpha 34.9° ↔ Ep30 Light 54.0° | 19.1° |
| Ep42 Optics 41.4° ↔ Ep70 Projectors 20.3° | 21.1° |
| Ep1 Fundamentals 28.8° ↔ Ep30 Light 54.0° | 25.2° |

Cameras' Ep55 (31.0°) falls inside the same cluster (Δ ≤ 10.7° from Ep1, Ep22 and Ep70). The only other opener pair within 30° is the green pair Ep7 SDR 132.7° ↔ Ep15 HDR 152.3° (Δ 19.6°). Every other true opener sits at least ~59° from its nearest fellow opener.

## Why it happens — three stacked causes

**1. The golden-angle walk keeps landing section starts in the red-orange wedge.** A section opener's nominal hue advances by (section length × 137.508°) mod 360 from the previous opener. An 8-episode section advances it only **+20.1°** (8 × 137.508° = 1100.06° ≈ 3 full turns + 20°), so an opener barely moves. The early length sequence does the damage: Fundamentals (6, +105.0°) → SDR at 105.0°; SDR (8, +20.1°) → HDR at 125.1°; HDR (7, +242.6°) → Alpha at 7.7°; Alpha (8, +20.1°) → Light at 27.7°. Nominally, **6 of the 19 openers sit in the 345–35° red-orange wedge** (Ep1 0.0°, Ep22 7.7°, Ep111 5.9°, Ep98 18.3°, Ep30 27.7°, Ep85 30.7°).

**2. The artwork offset turns nominal red into measured orange.** Current-generation cards measure a consistent ≈ +27° above nominal (median offset ≈ +27° across Ep1–41). Every nominal hue in the 0–28° range therefore renders at 28–55° — orange/amber instead of red. Ep1 would be pure red at nominal 0.0°; it measures 28.8°, orange.

**3. Older card generations rotated two more openers into orange from elsewhere on the wheel.** Measured-minus-nominal offsets cluster into distinct generations (see below). Optics + Cameras cards sit ≈ +165° off the current formula: Optics' opener is nominally blue (237.8°) but measures orange (41.4°), and Cameras' Ep55 is nominally blue (225.4°) but measures orange (31.0°). The pre-standardization ≈ −110° generation rotated Projectors' opener from nominal green (128.1°) to orange (20.3°). So of the six orange first cards, three are inherent to the formula (Ep1, Ep22, Ep30) and three are generation artifacts (Ep42, Ep55, Ep70).

## Card generations found in the finals (measured − nominal offset)

| Offset cluster | Episodes | Count |
|---|---|---|
| +24° to +30° (current formula) | Ep1–41 (Fundamentals → Light) | 41 |
| +162° to +168° | Optics Ep42–51, Cameras Ep55–60 | 16 |
| +57° to +62° | Paint Ep75–79, Filtering Ep99–102 | 8 |
| −107° to −112° | Screens Ep62, Projectors Ep70, Paint Ep74, Image Codecs Ep89–91, Filtering Ep98/103/104 | 9 |
| −27° | Screens Ep61 alone | 1 |
| −73° | Video Codecs Ep97 (CICP) alone | 1 |
| +141° to +146° | Convolution Ep112/114 | 2 |
| −143.5° | Color in Software Ep168 (OCIO) alone | 1 |

Within each cluster the golden-angle spacing between neighbors is intact — each generation is internally consistent, just rotated against the current formula. A side effect: identical measured hues recur across sections (Ep57 F-Number and Ep61 Display Fundamentals both 303.5°; Ep60 White Balance and Ep62 Screens both 359.3°). Sections are also split across generations in two places: Paint (opener Ep74 in the −110° cluster, Ep75–79 in the +59° cluster) and Screens (Ep61 at −27°, Ep62 at −109°).

## Full per-episode table (all 79 episodes with finals)

| Ep | Title | Section | Measured | Color | Nominal | Offset |
|---|---|---|---|---|---|---|
| 1 | Colors Are Complicated | Color Fundamentals | 28.8° | orange | 0.0° | +28.8° |
| 2 | What is a Color Model? | Color Fundamentals | 164.3° | teal-green | 137.5° | +26.8° |
| 3 | What is a Color Model? HSV | Color Fundamentals | 300.0° | purple | 275.0° | +25.0° |
| 4 | What is a Color Model? LMS, Pantones, LUV, XYZ | Color Fundamentals | 82.1° | yellow-green | 52.5° | +29.5° |
| 5 | What is a Color Space? | Color Fundamentals | 215.4° | sky blue | 190.0° | +25.4° |
| 6 | What is Dynamic Range? | Color Fundamentals | 355.6° | red | 327.5° | +28.1° |
| 7 | What is SDR? | SDR | 132.7° | green | 105.0° | +27.6° |
| 8 | What is an sRGB Texture? | SDR | 268.4° | violet | 242.6° | +25.9° |
| 9 | What is a LUT? | SDR | 46.0° | amber | 20.1° | +26.0° |
| 10 | What is ITU Recommendations BT Standards? | SDR | 187.3° | teal | 157.6° | +29.7° |
| 11 | What is Y′CbCr? | SDR | 321.2° | magenta | 295.1° | +26.2° |
| 12 | What is Y′CbCr Matrix? | SDR | 100.0° | yellow-green | 72.6° | +27.4° |
| 13 | What is Y′CbCr Texture? | SDR | 235.9° | blue | 210.1° | +25.8° |
| 14 | What is DCI-P3? | SDR | 17.6° | orange | 347.6° | +30.0° |
| 15 | What is HDR? | HDR | 152.3° | teal-green | 125.1° | +27.2° |
| 16 | What is PQ? | HDR | 286.9° | purple | 262.6° | +24.3° |
| 17 | What is HLOG? | HDR | 68.7° | yellow | 40.1° | +28.6° |
| 18 | What is HDR10 and HDR10+? | HDR | 205.3° | sky blue | 177.6° | +27.6° |
| 19 | What is Dolby Vision? | HDR | 340.9° | magenta | 315.1° | +25.8° |
| 20 | What is VK_EXT_swapchain_colorspace? | HDR | 119.1° | green | 92.7° | +26.4° |
| 21 | What is HDR Color Data? | HDR | 257.5° | violet | 230.2° | +27.3° |
| 22 | What is Alpha? | Alpha Compositing | 34.9° | orange | 7.7° | +27.3° |
| 23 | What is Painter's Algorithm? | Alpha Compositing | 172.7° | teal-green | 145.2° | +27.6° |
| 24 | What is Porter-Duff? | Alpha Compositing | 308.6° | purple | 282.7° | +25.9° |
| 25 | What is Premultiplied Alpha? | Alpha Compositing | 89.4° | yellow-green | 60.2° | +29.2° |
| 26 | What is Linear vs Gamma Blending? | Alpha Compositing | 222.2° | sky blue | 197.7° | +24.5° |
| 27 | What is Order-Independent Transparency? | Alpha Compositing | 5.0° | red | 335.2° | +29.8° |
| 28 | What is Screen-Door Transparency? | Alpha Compositing | 140.4° | green | 112.7° | +27.7° |
| 29 | What is Additive Blending? | Alpha Compositing | 275.0° | violet | 250.2° | +24.8° |
| 30 | What is Light and Perception? | Light and Perception | 54.0° | amber | 27.7° | +26.3° |
| 31 | What is Reflection? | Light and Perception | 195.0° | sky blue | 165.2° | +29.8° |
| 32 | What is the Fresnel Effect? | Light and Perception | 328.4° | magenta | 302.7° | +25.7° |
| 33 | What is Refraction: Snell's Law? | Light and Perception | 106.5° | green | 80.3° | +26.2° |
| 34 | What is Refraction: Dispersion and Critical Angle? | Light and Perception | 245.5° | blue | 217.8° | +27.7° |
| 35 | What is Diffraction? | Light and Perception | 24.7° | orange | 355.3° | +29.4° |
| 36 | What is Interference? | Light and Perception | 159.6° | teal-green | 132.8° | +26.8° |
| 37 | What is Iridescence? | Light and Perception | 295.0° | purple | 270.3° | +24.7° |
| 38 | What is Polarization? | Light and Perception | 77.1° | yellow-green | 47.8° | +29.3° |
| 39 | What is Scattering? | Light and Perception | 211.6° | sky blue | 185.3° | +26.2° |
| 40 | What is Absorption? | Light and Perception | 349.5° | red | 322.8° | +26.7° |
| 41 | What is a Rainbow? | Light and Perception | 127.8° | green | 100.3° | +27.4° |
| 42 | What is Optic and Lenses? | Optics and Lenses | 41.4° | orange | 237.8° | +163.6° |
| 43 | What is a Convex Lens? | Optics and Lenses | 181.8° | teal | 15.3° | +166.4° |
| 44 | What is a Real Image? | Optics and Lenses | 316.5° | magenta | 152.8° | +163.6° |
| 45 | What is a Concave Lens? | Optics and Lenses | 96.0° | yellow-green | 290.4° | +165.6° |
| 46 | What is Focal Length? | Optics and Lenses | 230.1° | blue | 67.9° | +162.2° |
| 47 | What is Angle of View? | Optics and Lenses | 13.2° | red | 205.4° | +167.8° |
| 48 | What is Lens Aberration? | Optics and Lenses | 147.7° | teal-green | 342.9° | +164.8° |
| 49 | What is a Lens Coating? | Optics and Lenses | 282.4° | violet | 120.4° | +162.1° |
| 50 | What is an Aspheric Lens? | Optics and Lenses | 63.3° | yellow | 257.9° | +165.4° |
| 51 | What is a Zoom Lens? | Optics and Lenses | 201.4° | sky blue | 35.4° | +166.0° |
| 55 | What is Exposure? | Cameras | 31.0° | orange | 225.4° | +165.5° |
| 56 | What is Shutter Speed? | Cameras | 167.5° | teal-green | 2.9° | +164.5° |
| 57 | What is F-Number? | Cameras | 303.5° | purple | 140.4° | +163.1° |
| 58 | What is ISO? | Cameras | 85.0° | yellow-green | 278.0° | +167.0° |
| 59 | What is Contrast? | Cameras | 218.0° | sky blue | 55.5° | +162.6° |
| 60 | What is White Balance? | Cameras | 359.3° | red | 193.0° | +166.4° |
| 61 | Display Fundamentals | Screens | 303.5° | purple | 330.5° | -27.0° |
| 62 | Screens Technology | Screens | 359.3° | red | 108.0° | -108.7° |
| 70 | Projectors Technology | Projectors | 20.3° | orange | 128.1° | -107.7° |
| 74 | How does paint work? | Paint | 207.5° | sky blue | 318.1° | -110.5° |
| 75 | What is CMYK? | Paint | 155.2° | teal-green | 95.6° | +59.6° |
| 76 | What is the Difference Between Ink and Paint? | Paint | 290.2° | purple | 233.1° | +57.1° |
| 77 | Why Does Paint Use Yellow Instead of Green? | Paint | 72.1° | yellow | 10.6° | +61.5° |
| 79 | What is Kubelka-Munk? | Paint | 344.2° | magenta | 285.6° | +58.6° |
| 89 | What is RGBM? | Image Codecs | 108.7° | green | 220.7° | -112.0° |
| 90 | What is OpenEXR? | Image Codecs | 248.9° | blue | 358.2° | -109.4° |
| 91 | What is BC6H? | Image Codecs | 27.6° | orange | 135.7° | -108.1° |
| 97 | What is H.273 / CICP? | Video Codecs | 167.6° | teal-green | 240.8° | -73.2° |
| 98 | What is Point Sampling? | Filtering | 266.6° | violet | 18.3° | -111.7° |
| 99 | What is Bilinear Filtering? | Filtering | 213.8° | sky blue | 155.8° | +58.0° |
| 100 | What is Mipmapping? | Filtering | 353.3° | red | 293.3° | +60.0° |
| 101 | What is Trilinear Filtering? | Filtering | 131.1° | green | 70.8° | +60.3° |
| 102 | What is Anisotropic Filtering? | Filtering | 266.7° | violet | 208.3° | +58.4° |
| 103 | What is Mitchell Filtering? | Filtering | 233.4° | blue | 345.8° | -112.4° |
| 104 | What is Lanczos Resampling? | Filtering | 15.9° | orange | 123.3° | -107.4° |
| 112 | What is Gaussian Blur? | Convolution | 285.2° | purple | 143.4° | +141.8° |
| 114 | What is Edge Detection? | Convolution | 203.7° | sky blue | 58.4° | +145.3° |
| 168 | What is OpenColorIO? | Color in Software | 140.4° | green | 283.8° | -143.5° |

Sections with no finals yet (openers nominal only): Measurement (Ep80, 63.1°), Anti-Aliasing (Ep105, 260.8°), Color Spaces and Models (Ep116, 333.4°), Blend Modes (Ep130, 98.5°). Cameras' opener Ep52 (nominal 172.9°), Image Codecs' Ep85 (30.7° — would also land orange if produced to formula), Video Codecs' Ep92 (273.2°), Convolution's Ep111 (5.9° — nominal red, would render orange) and Color in Software's Ep155 (296.2°) have no finals.

No cards, builds or uploads were changed by this audit.
