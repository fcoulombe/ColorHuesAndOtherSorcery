# Fact-check — Episode 21, "What is HDR Color Data?"

**Date:** Dec 20, 2026 · **Requested by:** the owner ("Ep21 is very good. I think I have to vet some of the claims you make since it sometime goes beyond my knowledges")
**Scope:** Ep21 only — the new half-float / OpenEXR episode inserted before RGBM.
**Method:** every checkable factual claim was extracted from the actual narration (`script.md`, verbatim the owner-approved draft of Dec 20, 2026; `panels.py` DISPLAY text carries the same words) and verified against primary sources where reachable: the OpenEXR Technical Introduction (openexr.com), IEEE 754 binary16 parameters, SMPTE ST 2065-4:2013 (the published standard text on pub.smpte.org), Microsoft's Advanced Color / scRGB documentation, the Khronos OpenGL ES extension specifications, and Greg Ward's Radiance format documentation. All arithmetic (byte counts, the 4K frame size, stop counts, relative step sizes) was recomputed for this audit. Pure framing/opinion lines were skipped.
**This is an audit only — no episode file was changed. Fixes are the owner's decision.**

## Headline result

**32 claims checked: 31 CORRECT · 1 IMPRECISE (minor) · 0 WRONG.**

| Beat | Claims | Correct | Imprecise | Wrong |
|---|---|---|---|---|
| 1 — The Wall at One | 6 | 6 | 0 | 0 |
| 2 — Anatomy of a Half Float | 9 | 8 | 1 | 0 |
| 3 — Where Half Float Lives | 11 | 11 | 0 | 0 |
| 4 — Eight Bytes a Pixel | 6 | 6 | 0 | 0 |
| **Total** | **32** | **31** | **1** | **0** |

This is the cleanest audit the series has had. Every hard number lands: the 1/5/10 bit layout, 65,504, the ~30 stops, 1,024 steps per doubling, 8 bytes a pixel, and the ≈66 MB 4K frame all recompute exactly, and the history (ILM, early 2003, ACES in half-float EXR, Radiance's shared exponent) matches the primary documents — including the OpenEXR Technical Introduction's own wording at several points. The single flag is a precision point about the subnormal tail in beat 2, ranked below with splice-ready corrected wording.

## Needs fixing — shortlist

### 1. IMPRECISE (minor) — Beat 2: "never more than about a tenth of a percent"
> "Double the value and the step doubles with it — the gap between neighbours is never more than about a tenth of a percent of the value itself."

True across the **normal** range: within any power-of-two interval the relative step runs from 2⁻¹¹ up to 2⁻¹⁰ ≈ 0.098% of the value, so "never more than about a tenth of a percent" is exact there. It stops being true in the **subnormal tail** — below the smallest normal (≈6.1×10⁻⁵, the "near zero" end the same beat invokes), the step size freezes at 2⁻²⁴ while the values keep shrinking, so the relative gap grows past a tenth of a percent and reaches 100% at the smallest subnormal. The OpenEXR Technical Introduction makes exactly this distinction: 30 f-stops "without loss of precision, and an additional 10 f-stops at the low end with some loss of precision." [S1, S2]
**Proposed correction:** "Double the value and the step doubles with it — across its working range, the gap between neighbours is never more than about a tenth of a percent of the value itself."
(If he wants the tail acknowledged rather than fenced off: "…never more than about a tenth of a percent of the value itself — until the numbers fade out in a thin tail near zero, where the steps stop shrinking and precision thins with them.")

## Precision notes — checked, correct as spoken, recorded so he doesn't have to re-derive them

- **"About thirty stops" (beat 2)** is the *normal* range: 65,504 ÷ 6.1×10⁻⁵ ≈ 1.07×10⁹ ≈ 2³⁰. The format's full reach including subnormals is ~40 stops, the last ~10 at thinning precision — which is the OpenEXR document's own summary ("10⁹ or 30 f-stops without loss of precision, and an additional 10 f-stops at the low end"). The narration's pairing of "near zero" with "about thirty stops" matches the primary source's framing. [S1]
- **"One 4 K frame runs about sixty-six megabytes" (beat 4)** assumes UHD 4K, 3840×2160: 3840 × 2160 × 8 B = 66,355,200 B ≈ 66 MB in decimal megabytes (63.3 MiB in binary units). DCI 4K (4096×2160) would be ≈71 MB. The figure is right for the resolution every other episode in the series means by 4K.
- **scRGB (beat 3)** is described in its swapchain form — floating point, linear, below zero and above one — which is exactly how Microsoft documents the FP16 swapchain color space (DXGI_FORMAT_R16G16B16A16_FLOAT treated as scRGB, no enforced clamp). [S3] The original IEC 61966-2-2 document also defines fixed-point encodings (16-bit and 12-bit) whose stored range clamps to −0.5…+7.5; the episode's referent is explicitly "the scRGB of the swapchain episode," so the floating-point description is the right one. [S4]
- **"Sampled, filtered and blended natively" (beat 3)** is a present-tense claim about modern hardware and holds there: RGBA16F is texture-filterable in core OpenGL 3.0+ / OpenGL ES 3.0+ and near-universally sampleable, filterable and blendable on current desktop GPUs (in Vulkan these remain per-format feature bits, but R16G16B16A16_SFLOAT support is effectively universal on desktop-class parts). Beat 4 itself supplies the historical and mobile exceptions, so the episode does not overclaim across time. [S8]
- **"A sun disc can sit a thousand times higher" (beat 1)** is an illustrative figure and a conservative one: the sun's luminance (~10⁹ cd/m²) sits roughly a million times above a typical reference white, so "a thousand times" understates rather than overstates. No fix needed.

## Beat 1 — The Wall at One (6 claims: 6 correct)

| # | Claim (short form) | Verdict | Source / note |
|---|---|---|---|
| 1 | Eight bits per channel: 256 steps, spread evenly between zero and one | CORRECT | 2⁸ = 256 levels, uniformly spaced in an integer encoding — definitional |
| 2 | In a linear pipeline, 1.0 is only the brightness chosen as reference, not a physical ceiling | CORRECT | Scene-linear working convention; values above 1.0 are meaningful scene light, which is the premise of every linear pipeline (and of scRGB/HDR encodings) [S3, S6] |
| 3 | A sun disc can sit a thousand times higher than reference | CORRECT | Illustrative and conservative — see precision notes |
| 4 | An integer texture clips everything above 1.0 to the same flat value | CORRECT | Integer formats saturate at their maximum code value — definitional |
| 5 | At the bottom, each even step is a large fraction of the light actually there, so smooth gradients break into bands | CORRECT | A fixed step Δ is a fraction Δ/v of the value v, growing without bound as v → 0 — the standard banding mechanism in shadows |
| 6 | More integer bits only move the wall: the steps stay even, wasted on huge values, starved at tiny ones | CORRECT | Fixed-point spacing is uniform at any bit depth; relative precision still degrades toward zero — definitional |

## Beat 2 — Anatomy of a Half Float (9 claims: 8 correct · 1 imprecise)

| # | Claim (short form) | Verdict | Source / note |
|---|---|---|---|
| 1 | One bit sign, five bits exponent, ten bits mantissa | CORRECT | IEEE 754 binary16 layout; stated identically in the OpenEXR Technical Introduction's HALF section [S1, S2] |
| 2 | A half float is the sixteen-bit member of the floating-point family shaders already use at thirty-two bits | CORRECT | binary16 alongside binary32 in IEEE 754; FP32 is the default shader precision — fair framing [S2] |
| 3 | The exponent buys the range: from near zero up to 65,504 | CORRECT | Largest finite binary16 = (2 − 2⁻¹⁰) × 2¹⁵ = 65,504; smallest positive subnormal 2⁻²⁴ ≈ 6.0×10⁻⁸ ("near zero") [S1, S2] |
| 4 | About thirty stops of light | CORRECT | Normal range spans ≈2³⁰ (see precision notes); the OpenEXR document's own figure [S1] |
| 5 | 1,024 steps inside each doubling | CORRECT | 2¹⁰ mantissa values per power-of-two interval; the Technical Introduction: "color resolution is 1024 steps per f-stop" [S1] |
| 6 | Roughly three decimal digits | CORRECT | 11-bit significand ⇒ ≈3.3 significant decimal digits; "roughly three" is the right rounding [S2] |
| 7 | "The gap between neighbours is never more than about a tenth of a percent of the value itself" | **IMPRECISE** (minor) | See shortlist #1 — exact for normals (max relative step 2⁻¹⁰ ≈ 0.098%), fails in the subnormal tail [S1, S2] |
| 8 | Double the value and the step doubles with it; fine steps in shadows, coarse in highlights | CORRECT | Spacing within a binade is constant and doubles between binades — the defining property of floating point [S2] |
| 9 | A tenth of a percent is invisible in the highlights | CORRECT | Luminance difference thresholds (Weber fraction) are on the order of 1–2% under ordinary viewing, an order of magnitude coarser than 0.1% — the step sits far below visibility; stated as perceptual framing and consistent with the perception literature the series already leans on |

## Beat 3 — Where Half Float Lives (11 claims: 11 correct)

| # | Claim (short form) | Verdict | Source / note |
|---|---|---|---|
| 1 | On the GPU, RGBA16F is a first-class texture format — sampled, filtered and blended natively by the hardware | CORRECT | Modern-hardware scope — see precision notes [S8] |
| 2 | Render into it and brightness piles up far past one, waiting for tone mapping | CORRECT | Half-float render targets hold unclamped scene-linear values > 1.0 until the display transform — the standard HDR rendering pipeline [S3] |
| 3 | It is also the scRGB of the swapchain episode: floating point, linear, below zero and above one | CORRECT | Microsoft: the FP16 swapchain is treated as scRGB — "sRGB primaries with linear gamma," values "outside the normalized [0, 1] range," below 0 and above 1 [S3, S4] |
| 4 | Industrial Light and Magic built OpenEXR for movie production | CORRECT | Technical Introduction: "Starting in 1999, Industrial Light & Magic developed OpenEXR, a high-dynamic-range image file format for use in digital visual effects production" [S1] |
| 5 | ILM released it as open source in 2003 | CORRECT | Technical Introduction: "In early 2003… ILM released OpenEXR as an open-source C++ library"; ILM's own history agrees [S1, S9] |
| 6 | Half is a native pixel type in the format, next to 32-bit float for the channels that need more, like depth | CORRECT | The format's three channel types are HALF, FLOAT, UINT; the Technical Introduction's table: FLOAT is "used where the range or precision of 16-bit number is not sufficient (for example, depth channels)" — the narration tracks it almost word for word [S1] |
| 7 | A file is not limited to four channels: it carries as many named channels as the work needs — depth, motion vectors, mattes | CORRECT | Technical Introduction: "OpenEXR images can contain an arbitrary number and combination of image channels," naming depth and motion vectors among its examples; mattes are ordinary named channels [S1] |
| 8 | Compression that is mostly lossless | CORRECT | Technical Introduction: "Most of the data compression methods currently implemented in OpenEXR are lossless" (the lossy minority: B44, PXR24, DWAA/DWAB) [S1] |
| 9 | It became the standard HDR file of film and visual effects | CORRECT | ILM: OpenEXR "has since been widely-used," was ILM's main image format on every picture it contributed to from 2000, and received an Academy Scientific and Technical Award in 2007; it is now an Academy Software Foundation project [S9] |
| 10 | ACES keeps its production images in it: half floats, in EXR files | CORRECT | SMPTE ST 2065-4 (the ACES Image Container) is derived from OpenEXR and specifies channel values "of type half (16-bit floating-point)"; the ACES2065-1 encoding it carries (ST 2065-1) is the ACES production/archival encoding [S5, S6] |
| 11 | The instinct is older than half float: years earlier, the Radiance format was already sharing one exponent across three color channels | CORRECT | Ward's Radiance picture format (RGBE, documented in Graphics Gems II, 1991 — over a decade before OpenEXR's 2003 release): the three floating-point values are scaled "to share a common 8-bit exponent, taken from the brightest of the three," each then truncated to an 8-bit mantissa [S7] |

## Beat 4 — Eight Bytes a Pixel (6 claims: 6 correct)

| # | Claim (short form) | Verdict | Source / note |
|---|---|---|---|
| 1 | Four channels at two bytes apiece is eight bytes a pixel | CORRECT | 4 × 2 B = 8 B — arithmetic |
| 2 | Twice the ordinary eight-bit texture | CORRECT | RGBA8 = 4 × 1 B = 4 B/px; 8 B is exactly twice |
| 3 | One 4K frame runs about sixty-six megabytes before mipmaps | CORRECT | Recomputed: 3840 × 2160 × 8 B = 66,355,200 B ≈ 66 MB (UHD 4K — see precision notes) |
| 4 | Textures are sampled constantly, so the bandwidth bill comes due every frame | CORRECT | Framing, and the documented reason FP16's doubled footprint matters: the FP16 swapchain "doubles GPU bandwidth and memory consumption compared to the traditional UINT8 pixel formats" [S3] |
| 5 | Older and mobile GPUs lacked half-float textures outright, or would store them but not filter them | CORRECT | In the OpenGL ES 2.0 era, half-float textures were an extension (OES_texture_half_float) and linear filtering needed a second, rarer extension (OES_texture_half_float_linear) — Khronos's own 2013 device survey: 782/1180 devices with half-float textures, only 417/1180 with half-float *filtering*. ES 3.0 later made half-float filtering core [S8] |
| 6 | Or charged so much (bandwidth/performance) that the budget broke anyway | CORRECT | Framing consistent with #4 and with the era's documented fallback to packed formats (the RGBM episode's own premise); no precise figure is claimed |

## Sources

- **[S1]** OpenEXR Technical Introduction (openexr.com) — HALF layout (1 sign / 5 exponent / 10 mantissa, range ≈6.0×10⁻⁸…6.5×10⁴, denormals below 6.1×10⁻⁵), "10⁹ or 30 f-stops without loss of precision, and an additional 10 f-stops at the low end with some loss of precision," "1024 steps per f-stop," the HALF/FLOAT/UINT channel-type table (FLOAT "for example, depth channels"), "arbitrary number and combination of image channels," "Most of the data compression methods currently implemented in OpenEXR are lossless," and the history ("Starting in 1999… In early 2003… released OpenEXR as an open-source C++ library"): https://openexr.com/en/rb-3.1/TechnicalIntroduction.html
- **[S2]** Half-precision floating-point format — IEEE 754 binary16 parameters: 1/5/10 layout, exponent bias 15, maximum 65,504, smallest normal 2⁻¹⁴ ≈ 6.10×10⁻⁵, smallest subnormal 2⁻²⁴ ≈ 5.96×10⁻⁸, ≈3.3 decimal digits: https://en.wikipedia.org/wiki/Half-precision_floating-point_format
- **[S3]** Microsoft Learn, "Use DirectX with Advanced Color on high/standard dynamic range displays" — FP16 swapchain (DXGI_FORMAT_R16G16B16A16_FLOAT) treated as scRGB ("BT.709/sRGB primaries with linear gamma"), "scRGB uses numeric values that are outside the normalized [0, 1] range," no enforced clamp in the FP16 form, FP16 "doubles GPU bandwidth and memory consumption compared to the traditional UINT8 pixel formats": https://docs.microsoft.com/en-us/windows/win32/direct3darticles/high-dynamic-range
- **[S4]** scRGB (IEC 61966-2-2:2003) — same primaries and white/black points as sRGB, coordinates allowed below zero and greater than one; the standard's fixed-point encodings clamp to −0.5…+7.5: https://en.wikipedia.org/wiki/ScRGB
- **[S5]** SMPTE ST 2065-4:2013, "ACES Image Container File Layout" (published standard text) — the container "is derived from the popular OpenEXR file format"; "The red, green, and blue components of pixels shall be as defined in SMPTE ST-2065-1"; "The pixel data shall be a sequence of values of type half (16-bit floating-point)": https://pub.smpte.org/doc/st2065-4/20130510-pub/st2065-4-2013.pdf
- **[S6]** Academy Color Encoding System — ACES2065-1 (ST 2065-1) is the principal scene-referred encoding for storing images; "Most ACES compliant image files are encoded in 16-bit half-floats, thus allowing ACES OpenEXR files to encode 30 stops of scene information"; ST 2065-4 "defines the correct encoding of ACES2065-1 still images within OpenEXR files": https://en.wikipedia.org/wiki/Academy_Color_Encoding_System
- **[S7]** Radiance (software) / the Radiance picture format documentation (Greg Ward) — Radiance "calculates light values as floating point triplets… The first [stage] scales the three floating point values to share a common 8-bit exponent, taken from the brightest of the three. Each value is then truncated to an 8-bit mantissa": https://en.wikipedia.org/wiki/Radiance_(software)
- **[S8]** Khronos OpenGL ES extension specifications OES_texture_half_float and OES_texture_half_float_linear (registry) — half-float textures as an ES 2.0 extension, LINEAR filtering as a separate extension; OpenGL ES 3.0 made 16-bit-per-component formats texture-filterable in core; Khronos public list, Feb 2013 (Kenneth Russell): OES_texture_half_float on 782/1180 devices vs OES_texture_half_float_linear on 417/1180: https://www.khronos.org/webgl/public-mailing-list/public_webgl/1302/msg00045.php
- **[S9]** Industrial Light & Magic, "OpenEXR Joins Academy Software Foundation Projects" (May 3, 2019) — "OpenEXR was developed in 1999 by ILM… It was released to the public as an open source library in 2003… OpenEXR is ILM's main image file format and has been used in all motion pictures that ILM contributes visual effects work to since 2000… honored with an Academy Scientific and Technical Award in 2007": https://www.ilm.com/openexr-joins-academy-software-foundation-projects/

*Audit prepared Dec 20, 2026. No episode files were modified.*
