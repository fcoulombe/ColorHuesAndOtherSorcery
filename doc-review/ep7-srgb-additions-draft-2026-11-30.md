# Ep7 additions — manuscript drafts (Nov 30, 2026)

APPROVED by the owner Nov 30, 2026 and ADDED to the Google Doc's SDR tab
the same day, verified by re-reading the Doc. Draft 1 replaced the thin
paragraph in the "Transfer: Gamma → sRGB" section (the section heading,
the Wikipedia link and the formula image were kept; only the paragraph
was replaced). Draft 2 was inserted as a new Heading-2 section,
"sRGB in graphics APIs: Vulkan, Metal, Direct3D", immediately after that
section, before the "Y'CbCr" heading. The [OLD] Color Fundamental tab
was not touched. This file is kept as the record of what was added.
Correction (Nov 30, 2026): the owner replaced OpenGL with Direct3D —
the API trio is Vulkan / Metal / Direct3D. The Google Doc section and
Draft 2 below were corrected the same day: the heading now reads
"sRGB in graphics APIs: Vulkan, Metal, Direct3D", the texture format
list now ends with DXGI_FORMAT_R8G8B8A8_UNORM_SRGB in Direct3D, and the
framebuffer sentence now uses a render-target view in an _SRGB format
on the swapchain image for Direct3D. The same pass also added the
"Why do these formats exist?" paragraph after the section's intro
paragraph, in both the Doc and Draft 2 below.
Correction (Nov 30, 2026, later the same day): the owner corrected the
view framing — views are how sRGB is handled in most APIs, not a
Direct3D quirk. The Google Doc section and Draft 2 below were corrected
again the same day: the old "Vulkan/Metal sRGB swapchain vs Direct3D
views" contrast is gone; both the Textures and Framebuffers paragraphs
now put the conversion in the view (mutable-format / typeless images
can carry an sRGB view and a plain view of the same bytes, conversion
on or off per use), and a closing "Compute: no view, no conversion"
paragraph was added — storage-image writes perform no sRGB conversion,
so compute output bypasses the hardware conversion unless the shader
encodes by hand or hands off to a view-based pass.
Source check (Nov 30, 2026): the manuscript's SDR tab treats the sRGB
transfer function in one paragraph ("close to Gamma 2.2", linear part
near 0.04045) with the formula as an embedded image; the constants
12.92 / 1.055 / 0.055 / 0.0031308 appear nowhere in the document.
Graphics-API coverage (Vulkan / Metal / OpenGL, textures, framebuffers,
blending) is zero — the API section below is entirely new content.

## Draft 1 — replacement/expansion for the SDR tab's "Transfer: Gamma → sRGB" section

## sRGB transfer function

The sRGB curve is often described as "gamma 2.2", but it is not a pure power curve, and it is not gamma 2.4 either. It is a piecewise function, defined in two segments. To decode an sRGB value V (0 to 1) back to linear light L:

- if V ≤ 0.04045: L = V / 12.92
- if V > 0.04045: L = ((V + 0.055) / 1.055)^2.4

Encoding linear light back to sRGB is the exact inverse:

- if L ≤ 0.0031308: V = 12.92 × L
- if L > 0.0031308: V = 1.055 × L^(1/2.4) − 0.055

The two thresholds are the same point seen from opposite sides: 0.04045 in encoded values is 0.0031308 in linear values (0.04045 / 12.92 = 0.0031308). Below that point the curve is a straight line; above it, a power curve with exponent 2.4 — but with an offset (the +0.055 / 1.055) that a pure gamma doesn't have. Taken as a whole, the two segments approximate a gamma of about 2.2 across the full range.

Why the straight segment? A pure power curve has a slope that grows without bound as the value approaches zero — near black, the tiniest change in linear light would demand a huge swing in the encoded value, and the tiniest rounding error in the encoded value would explode back into a large error in light. The linear segment replaces that infinite slope with a fixed, gentle one (1/12.92), so the darkest values stay well-behaved. The constants are not arbitrary: 12.92, 0.055 and 1.055 are chosen so the two segments meet exactly at the threshold — same value, same slope, no kink. At 8 bits per channel this is what keeps the darkest ~20 code values usable instead of crushing them into indistinguishable noise, and the segment also compensates for the viewing-glare term in the EOTF by making small signals darker than a pure power function would.

## Draft 2 — new section for the SDR tab, right after Draft 1: "sRGB in graphics APIs"

## sRGB in graphics APIs: Vulkan, Metal, Direct3D

Everything above is not just theory — modern GPUs implement the sRGB transfer function in hardware, and every graphics API exposes it through sRGB pixel formats. Use them, and the conversions happen for free, in exactly the right places. Ignore them, and you get the classic "washed out" or "too dark" render.

Why do these formats exist? Because the alternative is converting by hand, in shaders. A hand-written conversion costs shader instructions on every texture fetch and every output write. Worse, it is almost never the exact function: hand-rolled code usually approximates sRGB with a plain power curve — gamma 2.2, or 2.4 — which leaves out the offset and the linear toe, so it drifts precisely where the toe matters most, near black. The sRGB formats move the conversion into fixed-function hardware, which performs the exact, spec-defined conversion at no shader cost at all. It is probably the most optimal way to do a perfect sRGB conversion.

**Textures: conversion on sampling.** In most APIs, sRGB is not really a property of the image itself. The image is created in a plain format, and the conversion lives in the view used to sample it: an sRGB view format such as `VK_FORMAT_R8G8B8A8_SRGB` on a mutable-format Vulkan image, a Metal texture view with `MTLPixelFormatRGBA8Unorm_sRGB`, or a Direct3D shader-resource view typed as `DXGI_FORMAT_R8G8B8A8_UNORM_SRGB`. The underlying bytes are still ordinary sRGB-encoded values. When the GPU samples through that view, the hardware decodes each texel to linear light before the value reaches the shader. This also fixes filtering: bilinear, trilinear and anisotropic filtering average texels, and averaging is only correct in linear light. Filtering encoded values directly averages the wrong numbers and produces visibly darkened edges and gradients — one of the most common color bugs in real-time graphics. The rule that follows: color textures (albedo, diffuse, photos) are authored in sRGB and sampled through an sRGB view so they are decoded exactly once, on sampling. Data textures — normal maps, roughness, metalness, masks — are not colors and must be sampled through plain UNORM views; decode one as sRGB and the hardware will "helpfully" corrupt your data.

**Framebuffers and swapchains: conversion on write, blending in linear.** The same trick exists at the other end of the pipeline, and here too the view does the work. Most framebuffer and swapchain images are created in a plain format, then rendered through an sRGB view — a mutable-format Vulkan image with an sRGB view format, a Metal drawable or texture view in its sRGB pixel format, or a Direct3D render-target view in an `_SRGB` format. The swapchain is not an exception: its image is likewise viewed as sRGB. Where the image is created mutable — with a format list in Vulkan, or as a typeless resource in Direct3D — the same bytes can also have a plain view. Choose the sRGB view and the conversion is on; choose the plain view and it is off. Render through the sRGB view, and all shading math happens in linear light, with the hardware encoding the final color to sRGB as it is written out. Blending is the important part: when a translucent fragment lands on a framebuffer through an sRGB view, the GPU decodes the stored pixel back to linear, blends it with the incoming linear fragment color, and re-encodes the result on store. The blend itself therefore happens in linear space, where addition and averaging are physically meaningful. Blend in encoded space instead and translucent overlaps come out too dark, with visible fringes. Two practical notes: the conversion costs nothing (it is fixed-function hardware), but blending still happens at the framebuffer's bit depth, so an 8-bit sRGB target blends with 8-bit-encoded precision; and multisample resolve on an sRGB target likewise averages in linear, which is why edges against bright backgrounds stop looking dark once the target is viewed as sRGB.

**Compute: no view, no conversion.** Compute is the gap in this system. A compute shader does not write through one of these conversion views; it writes to a storage image, and storage-image writes perform no sRGB conversion. A compute pass that produces displayable color therefore tends to bypass the hardware conversion entirely. It must either perform the sRGB encode itself — by hand, with the cost and approximation risk above — or hand its linear result to a later pass that writes through an sRGB view.

---

Placement: Draft 1 replaces/expands the SDR tab's "Transfer: Gamma → sRGB"
section; Draft 2 follows it in the same tab — matching the episode plan
(beat 4 rewritten; new beats 5 = texture sampling + linear filtering,
6 = framebuffer/swapchain + linear blending).
