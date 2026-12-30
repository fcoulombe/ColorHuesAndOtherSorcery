# Section Hue Scheme v2 — Randomized Within Section (Golden-Angle Walk)

Dec 28, 2026 · Owner direction (Dec 28, 2026, ~04:24 EST): *"You had a way to randomize colors, I would say make sure the first is random and then make sure all the episodes in that section are random to that first color. That way they don't all start with same color and subsequent episodes are different color too."*

**DESIGN ONLY — no cards, builds, uploads, `sections.json` or generator code were changed.** This proposal supersedes the within-section rule of the Dec 27, 2026 section-based scheme (doc-review/section-hue-scheme-proposal-2026-12-27.md) if adopted; the section anchors from that scheme are kept unchanged. Preview strip: `files/hidden_files/section-hue-scheme-v2-2026-12-28/hue-strip-v2.png` — same visual language as the two Dec 27 strips, all 168 slots.

## The rule in plain language

Every section keeps its **anchor hue** — the well-separated "random" first color from the Dec 27 scheme (Ep1 stays at measured 35°, the series' one orange opener). The opener sits exactly on the anchor. From there, instead of creeping +5° per episode inside one color family, each next episode **jumps the golden angle, +137.508°**, around the wheel — the fleet's original randomization walk, restarted from each section's anchor. So a section's episodes are all different colors, scattered around the whole wheel, while the 19 openers stay exactly as audited in the Dec 27 scheme: maximally separated, one orange, no two closer than 17.6°.

```
nominal_hue(section s, position i) = ( anchor[s] + (i - 1) x 137.508 deg ) mod 360
measured (on card)                = nominal + 27 deg   (card artwork offset, unchanged)
```

- **Opener = anchor, exactly** (i = 1 → offset 0). All 19 openers are identical to the adopted Dec 27 scheme — nothing about section identity or opener separation changes.
- **Step = golden angle (137.508°).** Consecutive episodes inside a section are always exactly 137.5° apart (verified below) — near-complementary, the largest contrast a repeating step can sustain. No two episodes in a section ever share an exact hue (verified: no duplicates in any of the 19 sections, including 25-episode Blend Modes).
- **No window, no fold.** Episodes range over the full wheel; a section no longer reads as one color family — that is the point of the change.
- **Append-stable.** A hue depends only on (section, position in section), never on the global episode number — appending to the open-ended atlases changes no existing episode's hue, same guarantee as v1.

## Offset convention

Hues are stated both ways: **nominal** = the generator value stored/keyed per section anchor in `sections.json`; **measured** = nominal + 27°, what the viewer sees on the rendered card (the artwork's consistent offset, unchanged from v1). Distances are identical in both columns.

## Opener table (all 19 sections, series order — unchanged from v1)

| # | Section | Opener | Nominal (generator) | Measured (on card) | Color |
|---|---|---|---|---|---|
| 1 | Color Fundamentals | Ep1 | 8.0° | **35.0°** | orange |
| 2 | SDR | Ep7 | 154.3° | **181.3°** | cyan-azure |
| 3 | HDR | Ep15 | 295.2° | **322.2°** | rose |
| 4 | Alpha Compositing | Ep22 | 101.4° | **128.4°** | green-teal |
| 5 | Light and Perception | Ep30 | 242.3° | **269.3°** | violet |
| 6 | Optics and Lenses | Ep42 | 48.6° | **75.6°** | yellow-green |
| 7 | Cameras | Ep52 | 189.5° | **216.5°** | blue |
| 8 | Screens | Ep61 | 330.4° | **357.4°** | red |
| 9 | Projectors | Ep70 | 136.7° | **163.7°** | teal |
| 10 | Paint | Ep74 | 277.6° | **304.6°** | magenta |
| 11 | Measurement | Ep80 | 83.8° | **110.8°** | green-teal |
| 12 | Image Codecs | Ep85 | 224.7° | **251.7°** | violet-blue |
| 13 | Video Codecs | Ep92 | 31.0° | **58.0°** | yellow |
| 14 | Filtering | Ep98 | 171.9° | **198.9°** | cyan-azure |
| 15 | Anti-Aliasing | Ep105 | 312.8° | **339.8°** | rose |
| 16 | Convolution | Ep111 | 119.1° | **146.1°** | green-teal |
| 17 | Color Spaces and Models | Ep116 | 259.9° | **286.9°** | violet |
| 18 | Blend Modes | Ep130 | 66.2° | **93.2°** | green |
| 19 | Color in Software | Ep155 | 207.1° | **234.1°** | violet-blue |

## Separation metrics (computed over all 168 episodes)

| Check | v1 (adopted Dec 27) | v2 (this proposal) |
|---|---|---|
| Closest pair among the 19 openers | 17.6° | **17.6°** (unchanged — anchors kept; five pairs sit at 17.6°, e.g. Ep15 HDR ↔ Ep74 Paint) |
| Consecutive-section opener distance | 140.9–166.3° | **140.8–166.3°** (unchanged) |
| Openers in the orange band (15–55°) | 1 of 19 | **1 of 19** (Ep1 only, by design) |
| Consecutive episodes WITHIN a section | 5.0° | **137.5°** (exactly the golden angle, every pair, every section — verified) |
| Episodes sharing an exact hue inside a section | 13 distinct hues per section (fold re-uses) | **none** — every episode in a section has a distinct hue |
| Worst binge seam (last episode of a section → next opener) | ≥ 95.9° | **16.7°** (Optics Ep51 → Cameras Ep52 opener) — see honest notes |

## Collision audit — the honest part

**Within a section.** The golden-angle walk is near-periodic at 21 steps: 21 × 137.508° = 2887.7° ≡ 7.7° (mod 360). Only one section is long enough to reach it — **Blend Modes (25 episodes)** — and it produces exactly **4 near-pairs at 7.7°**:

- Blend Modes: Ep130 (position 1) ↔ Ep151 (position 22) — 7.7° apart
- Blend Modes: Ep131 (position 2) ↔ Ep152 (position 23) — 7.7° apart
- Blend Modes: Ep132 (position 3) ↔ Ep153 (position 24) — 7.7° apart
- Blend Modes: Ep133 (position 4) ↔ Ep154 (position 25) — 7.7° apart

The first of these is the opener itself (Ep130) vs Ep151, 21 episodes later. The next-nearest within-section returns are the 13-step echoes at 12.4°, which occur in the two long atlases (Color Spaces and Models, Blend Modes) — visible on the strip as similar-but-not-equal colors deep into those sections. No other section has any pair closer than 20.1° (the 8-step return). In practice: inside a 25-entry reference atlas consumed one entry at a time, two entries 21 apart sharing a near-hue is a minor cost; it is the price of a pure golden walk with no fold.

**Across sections.** Randomization means episodes from *different* sections land near each other freely — this is expected and is the accepted trade of the owner's direction (identity is carried by the openers, which stay 17.6°+ apart, and by titles). Quantified: of 13,158 cross-section episode pairs, **428 pairs (about 3%) land within 5° of each other** — close to the 2.8% a uniform scatter predicts. These pairs are almost never adjacent in series order; the one place adjacency bites is the binge seam below.

**Binge seams.** Because a section's last episode now sits anywhere on the wheel, the jump into the next section's opener is uncontrolled: the worst seam is **Optics Ep51 (Zoom Lens, measured 233.2°) → Cameras Ep52 opener (measured 216.5°), only 16.7° apart** — two similar colors back to back across that one seam. v1 guaranteed ≥ 95.9° at every seam. If that seam matters, a one-off remedy exists (rotate the Cameras walk by half a step, +68.8°, leaving its opener untouched) — listed here as an option, **not** built into the rule.

## Per-section episode tables (nominal / measured)

All 168 episodes, in series order. Produced-episode sections come first in series order like everything else; statuses are as recorded in sections.json (its production flags lag reality in places — hues depend only on section + position, not status).

### Color Fundamentals (Ep1–6) — anchor nominal 8.0° / measured 35.0°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 1 | 1 | Colors Are Complicated | 8.0° | 35.0° |
| 2 | 2 | What is a Color Model? | 145.5° | 172.5° |
| 3 | 3 | What is a Color Model? HSV | 283.0° | 310.0° |
| 4 | 4 | What is a Color Model? LMS, Pantones, LUV, XYZ | 60.5° | 87.5° |
| 5 | 5 | What is a Color Space? | 198.0° | 225.0° |
| 6 | 6 | What is Dynamic Range? | 335.5° | 2.5° |

### SDR (Ep7–14) — anchor nominal 154.3° / measured 181.3°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 7 | 1 | What is SDR? | 154.3° | 181.3° |
| 8 | 2 | What is an sRGB Texture? | 291.8° | 318.8° |
| 9 | 3 | What is a LUT? | 69.3° | 96.3° |
| 10 | 4 | What is ITU Recommendations BT Standards? | 206.8° | 233.8° |
| 11 | 5 | What is Y′CbCr? | 344.3° | 11.3° |
| 12 | 6 | What is Y′CbCr Matrix? | 121.8° | 148.8° |
| 13 | 7 | What is Y′CbCr Texture? | 259.3° | 286.3° |
| 14 | 8 | What is DCI-P3? | 36.9° | 63.9° |

### HDR (Ep15–21) — anchor nominal 295.2° / measured 322.2°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 15 | 1 | What is HDR? | 295.2° | 322.2° |
| 16 | 2 | What is PQ? | 72.7° | 99.7° |
| 17 | 3 | What is HLOG? | 210.2° | 237.2° |
| 18 | 4 | What is HDR10 and HDR10+? | 347.7° | 14.7° |
| 19 | 5 | What is Dolby Vision? | 125.2° | 152.2° |
| 20 | 6 | What is VK_EXT_swapchain_colorspace? | 262.7° | 289.7° |
| 21 | 7 | What is HDR Color Data? | 40.2° | 67.2° |

### Alpha Compositing (Ep22–29) — anchor nominal 101.4° / measured 128.4°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 22 | 1 | What is Alpha? | 101.4° | 128.4° |
| 23 | 2 | What is Painter's Algorithm? | 238.9° | 265.9° |
| 24 | 3 | What is Porter-Duff? | 16.4° | 43.4° |
| 25 | 4 | What is Premultiplied Alpha? | 153.9° | 180.9° |
| 26 | 5 | What is Linear vs Gamma Blending? | 291.4° | 318.4° |
| 27 | 6 | What is Order-Independent Transparency? | 68.9° | 95.9° |
| 28 | 7 | What is Screen-Door Transparency? | 206.4° | 233.4° |
| 29 | 8 | What is Additive Blending? | 344.0° | 11.0° |

### Light and Perception (Ep30–41) — anchor nominal 242.3° / measured 269.3°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 30 | 1 | What is Light and Perception? | 242.3° | 269.3° |
| 31 | 2 | What is Reflection? | 19.8° | 46.8° |
| 32 | 3 | What is the Fresnel Effect? | 157.3° | 184.3° |
| 33 | 4 | What is Refraction: Snell's Law? | 294.8° | 321.8° |
| 34 | 5 | What is Refraction: Dispersion and Critical Angle? | 72.3° | 99.3° |
| 35 | 6 | What is Diffraction? | 209.8° | 236.8° |
| 36 | 7 | What is Interference? | 347.3° | 14.3° |
| 37 | 8 | What is Iridescence? | 124.9° | 151.9° |
| 38 | 9 | What is Polarization? | 262.4° | 289.4° |
| 39 | 10 | What is Scattering? | 39.9° | 66.9° |
| 40 | 11 | What is Absorption? | 177.4° | 204.4° |
| 41 | 12 | What is a Rainbow? | 314.9° | 341.9° |

### Optics and Lenses (Ep42–51) — anchor nominal 48.6° / measured 75.6°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 42 | 1 | What is Optic and Lenses? | 48.6° | 75.6° |
| 43 | 2 | What is a Convex Lens? | 186.1° | 213.1° |
| 44 | 3 | What is a Real Image? | 323.6° | 350.6° |
| 45 | 4 | What is a Concave Lens? | 101.1° | 128.1° |
| 46 | 5 | What is Focal Length? | 238.6° | 265.6° |
| 47 | 6 | What is Angle of View? | 16.1° | 43.1° |
| 48 | 7 | What is Lens Aberration? | 153.6° | 180.6° |
| 49 | 8 | What is a Lens Coating? | 291.2° | 318.2° |
| 50 | 9 | What is an Aspheric Lens? | 68.7° | 95.7° |
| 51 | 10 | What is a Zoom Lens? | 206.2° | 233.2° |

### Cameras (Ep52–60) — anchor nominal 189.5° / measured 216.5°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 52 | 1 | What is a Bayer Filter? | 189.5° | 216.5° |
| 53 | 2 | What is Demosaicing? | 327.0° | 354.0° |
| 54 | 3 | What is Camera RAW? | 104.5° | 131.5° |
| 55 | 4 | What is Exposure? | 242.0° | 269.0° |
| 56 | 5 | What is Shutter Speed? | 19.5° | 46.5° |
| 57 | 6 | What is F-Number? | 157.0° | 184.0° |
| 58 | 7 | What is ISO? | 294.5° | 321.5° |
| 59 | 8 | What is Contrast? | 72.1° | 99.1° |
| 60 | 9 | What is White Balance? | 209.6° | 236.6° |

### Screens (Ep61–69) — anchor nominal 330.4° / measured 357.4°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 61 | 1 | Display Fundamentals | 330.4° | 357.4° |
| 62 | 2 | Screens Technology | 107.9° | 134.9° |
| 63 | 3 | What is CRT? | 245.4° | 272.4° |
| 64 | 4 | What is LCD and Mini LED? | 22.9° | 49.9° |
| 65 | 5 | What is QLED? | 160.4° | 187.4° |
| 66 | 6 | What is OLED? | 297.9° | 324.9° |
| 67 | 7 | What is Plasma? | 75.4° | 102.4° |
| 68 | 8 | What is MicroLED? | 213.0° | 240.0° |
| 69 | 9 | What is Display Calibration? | 350.5° | 17.5° |

### Projectors (Ep70–73) — anchor nominal 136.7° / measured 163.7°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 70 | 1 | Projectors Technology | 136.7° | 163.7° |
| 71 | 2 | What is DLP? | 274.2° | 301.2° |
| 72 | 3 | What is 3LCD? | 51.7° | 78.7° |
| 73 | 4 | What is LCoS? | 189.2° | 216.2° |

### Paint (Ep74–79) — anchor nominal 277.6° / measured 304.6°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 74 | 1 | How does paint work? | 277.6° | 304.6° |
| 75 | 2 | What is CMYK? | 55.1° | 82.1° |
| 76 | 3 | What is the Difference Between Ink and Paint? | 192.6° | 219.6° |
| 77 | 4 | Why Does Paint Use Yellow Instead of Green? | 330.1° | 357.1° |
| 78 | 5 | What is RYB? | 107.6° | 134.6° |
| 79 | 6 | What is Kubelka-Munk? | 245.1° | 272.1° |

### Measurement (Ep80–84) — anchor nominal 83.8° / measured 110.8°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 80 | 1 | What is Measurement? | 83.8° | 110.8° |
| 81 | 2 | What is PSNR? | 221.3° | 248.3° |
| 82 | 3 | What is Delta E? | 358.8° | 25.8° |
| 83 | 4 | What is Metamerism? | 136.3° | 163.3° |
| 84 | 5 | What is Gamut Coverage? | 273.8° | 300.8° |

### Image Codecs (Ep85–91) — anchor nominal 224.7° / measured 251.7°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 85 | 1 | Image Codec Fundamentals | 224.7° | 251.7° |
| 86 | 2 | TGA/JPEG/PNG | 2.2° | 29.2° |
| 87 | 3 | Hardware Image Codecs (DXT/ASTC) | 139.7° | 166.7° |
| 88 | 4 | BC7 | 277.2° | 304.2° |
| 89 | 5 | What is RGBM? | 54.7° | 81.7° |
| 90 | 6 | What is OpenEXR? | 192.2° | 219.2° |
| 91 | 7 | What is BC6H? | 329.7° | 356.7° |

### Video Codecs (Ep92–97) — anchor nominal 31.0° / measured 58.0°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 92 | 1 | Video Codec Fundamentals | 31.0° | 58.0° |
| 93 | 2 | H.264 | 168.5° | 195.5° |
| 94 | 3 | H.265 | 306.0° | 333.0° |
| 95 | 4 | VP9 and Family | 83.5° | 110.5° |
| 96 | 5 | AV1 | 221.0° | 248.0° |
| 97 | 6 | What is H.273 / CICP? | 358.5° | 25.5° |

### Filtering (Ep98–104) — anchor nominal 171.9° / measured 198.9°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 98 | 1 | What is Point Sampling? | 171.9° | 198.9° |
| 99 | 2 | What is Bilinear Filtering? | 309.4° | 336.4° |
| 100 | 3 | What is Mipmapping? | 86.9° | 113.9° |
| 101 | 4 | What is Trilinear Filtering? | 224.4° | 251.4° |
| 102 | 5 | What is Anisotropic Filtering? | 1.9° | 28.9° |
| 103 | 6 | What is Mitchell Filtering? | 139.4° | 166.4° |
| 104 | 7 | What is Lanczos Resampling? | 276.9° | 303.9° |

### Anti-Aliasing (Ep105–110) — anchor nominal 312.8° / measured 339.8°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 105 | 1 | What is Aliasing? | 312.8° | 339.8° |
| 106 | 2 | What is Supersampling? | 90.3° | 117.3° |
| 107 | 3 | What is MSAA? | 227.8° | 254.8° |
| 108 | 4 | What is Alpha-to-Coverage? | 5.3° | 32.3° |
| 109 | 5 | What is FXAA? | 142.8° | 169.8° |
| 110 | 6 | What is TAA? | 280.3° | 307.3° |

### Convolution (Ep111–115) — anchor nominal 119.1° / measured 146.1°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 111 | 1 | What is a Convolution Kernel? | 119.1° | 146.1° |
| 112 | 2 | What is Gaussian Blur? | 256.6° | 283.6° |
| 113 | 3 | What is Sharpening? | 34.1° | 61.1° |
| 114 | 4 | What is Edge Detection? | 171.6° | 198.6° |
| 115 | 5 | What is a Bilateral Filter? | 309.1° | 336.1° |

### Color Spaces and Models (Ep116–129) — anchor nominal 259.9° / measured 286.9°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 116 | 1 | What is CIELAB? | 259.9° | 286.9° |
| 117 | 2 | What is CIELUV? | 37.4° | 64.4° |
| 118 | 3 | What is OKLab? | 174.9° | 201.9° |
| 119 | 4 | What is OKLCH? | 312.4° | 339.4° |
| 120 | 5 | What is the Munsell Color System? | 89.9° | 116.9° |
| 121 | 6 | What is the Natural Color System? | 227.4° | 254.4° |
| 122 | 7 | What is ICtCp? | 4.9° | 31.9° |
| 123 | 8 | What is IPT? | 142.5° | 169.5° |
| 124 | 9 | What is CAM16? | 280.0° | 307.0° |
| 125 | 10 | What is Adobe RGB? | 57.5° | 84.5° |
| 126 | 11 | What is ProPhoto RGB? | 195.0° | 222.0° |
| 127 | 12 | What is ACEScg? | 332.5° | 359.5° |
| 128 | 13 | What is scRGB? | 110.0° | 137.0° |
| 129 | 14 | What is YCoCg? | 247.5° | 274.5° |

### Blend Modes (Ep130–154) — anchor nominal 66.2° / measured 93.2°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 130 | 1 | What is Dissolve? | 66.2° | 93.2° |
| 131 | 2 | What is Darken? | 203.7° | 230.7° |
| 132 | 3 | What is Color Burn? | 341.2° | 8.2° |
| 133 | 4 | What is Linear Burn? | 118.7° | 145.7° |
| 134 | 5 | What is Darker Color? | 256.2° | 283.2° |
| 135 | 6 | What is Lighten? | 33.7° | 60.7° |
| 136 | 7 | What is Color Dodge? | 171.2° | 198.2° |
| 137 | 8 | What is Lighter Color? | 308.8° | 335.8° |
| 138 | 9 | What is Vivid Light? | 86.3° | 113.3° |
| 139 | 10 | What is Linear Light? | 223.8° | 250.8° |
| 140 | 11 | What is Pin Light? | 1.3° | 28.3° |
| 141 | 12 | What is Hard Mix? | 138.8° | 165.8° |
| 142 | 13 | What is Difference? | 276.3° | 303.3° |
| 143 | 14 | What is Exclusion? | 53.8° | 80.8° |
| 144 | 15 | What is Subtract? | 191.3° | 218.3° |
| 145 | 16 | What is Divide? | 328.8° | 355.8° |
| 146 | 17 | What is Hue? | 106.3° | 133.3° |
| 147 | 18 | What is Saturation? | 243.8° | 270.8° |
| 148 | 19 | What is Color? | 21.3° | 48.3° |
| 149 | 20 | What is Luminosity? | 158.9° | 185.9° |
| 150 | 21 | What is Multiply? | 296.4° | 323.4° |
| 151 | 22 | What is Screen? | 73.9° | 100.9° |
| 152 | 23 | What is Overlay? | 211.4° | 238.4° |
| 153 | 24 | What is Soft Light? | 348.9° | 15.9° |
| 154 | 25 | What is Hard Light? | 126.4° | 153.4° |

### Color in Software (Ep155–168) — anchor nominal 207.1° / measured 234.1°

| Ep | Pos | Episode | Nominal | Measured |
|---|---|---|---|---|
| 155 | 1 | What is a Working Color Space? | 207.1° | 234.1° |
| 156 | 2 | What is a Scene-Referred Color Space? | 344.6° | 11.6° |
| 157 | 3 | What is a Color Pipeline? | 122.1° | 149.1° |
| 158 | 4 | What is SDR in DaVinci Resolve? | 259.6° | 286.6° |
| 159 | 5 | What is HDR in DaVinci Resolve? | 37.1° | 64.1° |
| 160 | 6 | What is SDR in Blender? | 174.6° | 201.6° |
| 161 | 7 | What is HDR in Blender? | 312.1° | 339.1° |
| 162 | 8 | What is SDR in Unreal Engine? | 89.7° | 116.7° |
| 163 | 9 | What is HDR in Unreal Engine? | 227.2° | 254.2° |
| 164 | 10 | What is SDR in Unity? | 4.7° | 31.7° |
| 165 | 11 | What is HDR in Unity? | 142.2° | 169.2° |
| 166 | 12 | What is SDR in Substance Painter? | 279.7° | 306.7° |
| 167 | 13 | What is HDR in Substance Painter? | 57.2° | 84.2° |
| 168 | 14 | What is OpenColorIO? | 194.7° | 221.7° |

## What adoption would take (not done here)

1. `hue_for()` in the card generator changes from the v1 fold rule to `anchor + (position − 1) × 137.508° (mod 360)` — anchors in `sections.json` do not change.
2. Re-key cost is the same shape as v1's implementation (card pair regenerated + re-join per episode; no beat re-renders, durations/subtitles unchanged): the 28 unpublished finals re-keyed under v1 on Dec 27–28 would re-key again, and the published 40 remain a later batch on the owner's word — partial adoption is still to be avoided within whichever wave runs.
3. Nothing else in the Dec 27 scheme changes: title-only cards, intro/outro pairs matched (same hue function), landscape card as thumbnail.

*Computed Dec 28, 2026 from `files/build-tools/sections.json` (168 episodes, 19 sections, anchors as recorded). No files outside this proposal and its strip were modified.*
