# Ep13 — manuscript section draft (Dec 3, 2026)

DRAFT for the owner's approval. NOT yet added to the Google Doc — the
Doc stays untouched until he approves this text.

Placement: the manuscript's Y'CbCr tab, as a new section after the
existing YCbCr material (after "Plane Layout and Bit depth"), titled
"Sampler YCbCr conversion in graphics APIs". It is the book companion
to Episode 13, "What is a YCbCr texture?", and follows the pattern of
the SDR tab's "sRGB in graphics APIs" section: the earlier Y'CbCr
material explains what the encoding is; this section explains what a
graphics API does with it at sampling time. Owner's direction
(Dec 3, 2026): focus on Vulkan, which is the only one of the three
APIs with an out-of-the-box conversion object; Metal and Direct3D get
a short closing contrast. The sRGB caveat is his: the conversion does
not decode the transfer function, so a linear pipeline decodes by hand
in the shader.

---

## Sampler YCbCr conversion in graphics APIs

The Y'CbCr material above describes an encoding: luma, two color-difference components, subsampled chroma, values laid out in planes. A graphics API still has to answer a practical question — how does a shader sample it? A decoded video frame or a camera frame does not arrive as a single RGB texture. It arrives as planes: a full-resolution luma plane and smaller chroma planes, possibly in separate allocations of memory. To turn one sample of that into a color, something has to fetch from each plane, rebuild the chroma at full resolution, apply the conversion matrix for the right standard, and expand the range — per sample, before the shader's code runs. Of the three graphics APIs, only Vulkan builds this into the sampler itself, through `VK_KHR_sampler_ycbcr_conversion` (extension 157, promoted to core in Vulkan 1.1, where the `samplerYcbcrConversion` feature is optional, and required in Vulkan 1.4). Metal and Direct3D leave the work to the application, as the end of this section describes.

**The conversion object.** Vulkan puts every conversion choice into one dedicated object, a `VkSamplerYcbcrConversion`, created once with `vkCreateSamplerYcbcrConversion`. Its parameters are the complete description of a decoding mode:

- **Format.** A multi-planar format, such as `VK_FORMAT_G8_B8R8_2PLANE_420_UNORM` — the two-plane 4:2:0 layout, one plane of luma and one plane holding both chroma components interleaved, the layout the rest of the industry calls NV12 — or a three-plane format such as `VK_FORMAT_G8_B8_R8_3PLANE_420_UNORM`, with each component in its own plane. Each plane is addressed as its own aspect of the image, and the planes may live in disjoint memory, bound plane by plane — which is exactly how decoder and camera hardware tend to hand frames over.
- **Model** (`ycbcrModel`). Which conversion to perform: `VK_SAMPLER_YCBCR_MODEL_CONVERSION_BT_601`, `..._BT_709` or `..._BT_2020` select the matrix for that standard; `..._YCBCR_IDENTITY` skips the matrix but keeps chroma reconstruction, for data that is already separated components; `..._RGB_IDENTITY` turns the conversion off entirely.
- **Range** (`ycbcrRange`). `VK_SAMPLER_YCBCR_RANGE_ITU_FULL` or `..._ITU_NARROW` — the full and studio ranges from the earlier section, so the hardware expands narrow-range values correctly instead of the shader rescaling by hand.
- **Component mapping.** A `VkComponentMapping` swizzle, in case the stored component order is not the order the conversion expects.
- **Chroma offsets** (`xChromaOffset`, `yChromaOffset`). Where the chroma samples sit relative to the luma samples: `VK_CHROMA_LOCATION_COSITED_EVEN` (centred on the even, corner luma sample) or `VK_CHROMA_LOCATION_MIDPOINT` (halfway between samples). Getting this wrong shifts colors by half a texel; the object makes it an explicit choice instead of an assumption.
- **Chroma filter** (`chromaFilter`). `VK_FILTER_NEAREST` or `VK_FILTER_LINEAR` — how the subsampled chroma is rebuilt to full resolution during sampling.
- **Explicit reconstruction** (`forceExplicitReconstruction`). Normally the sampler may use its own internal path for chroma reconstruction. Setting this flag forces the reconstruction to follow the explicit, specified steps — rarely needed, but there when an application must match a reference decoder exactly.

One object carries all of it. Change any parameter and you have a different decoding mode, described completely, with nothing left for the shader to know.

**Chained in twice, and immutable.** The conversion object does nothing by itself, and wiring it up is the intricate part. It must be chained into two other creation calls: into the sampler, as a `VkSamplerYcbcrConversionInfo` in the `pNext` chain of `VkSamplerCreateInfo`, and into the image view, as the same structure in the `pNext` chain of `VkImageViewCreateInfo`, so the view knows the image is multi-planar and which aspect is which plane. Both are required; a conversion sampler used with a view that does not carry the same conversion is invalid. The stronger constraint is on the sampler: a sampler with a conversion chained in cannot be an ordinary sampler bound at draw time. It must be an *immutable sampler*, baked into the descriptor set layout when the layout is created. The decoding mode is therefore part of the pipeline's static shape, decided up front — a second matrix or a second range means a second immutable sampler in a second layout. Conversion samplers also work only with combined image sampler descriptors; there is no way to attach the conversion to a separate sampler at bind time and improvise.

**The catch: no sRGB decode.** The conversion stops at nonlinear RGB. There are no sRGB variants of the multi-planar YCbCr formats, and nothing in the conversion object performs a transfer decode: the value a shader receives is encoded RGB, still carrying its transfer curve. For a frame that goes straight to display, that is usually what you want. But feed the sampled result into a linear rendering pipeline — light it, blend it, composite it with rendered geometry — and the transfer decode is still owed, and now it has to be written by hand in the shader. It is the mirror image of the sRGB situation in the SDR tab: there, the formats exist precisely so the conversion is never hand-written, with its cost and its usual approximations. Here, the YCbCr half of the conversion is hardware, and the transfer half is back on the shader.

**Metal and Direct3D: no conversion object.** Neither API has an equivalent of the conversion object. In Metal, a camera or video frame arrives through `CVMetalTextureCache` as separate plane textures — an `r8Unorm` texture for luma and an `rg8Unorm` texture for the interleaved chroma of a 4:2:0 frame — and the application samples both and applies the conversion matrix, the range expansion and the chroma reconstruction itself, in the fragment shader; Apple's own ARKit sample code does exactly this. Direct3D likewise exposes planar formats such as `DXGI_FORMAT_NV12` and `DXGI_FORMAT_P010` through per-plane shader resource views, leaving the conversion to shader code. Its alternative is the fixed-function Video Processor (`ID3D11VideoProcessor` / `ID3D12VideoProcessor`), which converts a whole frame using a color space described by `DXGI_COLOR_SPACE_TYPE` — a capable converter, but a separate blit-style operation with its own pass and its own output surface, not something that happens as part of sampling. Vulkan's design is the most demanding to set up — a dedicated object, chained in two places, frozen into the layout — and it is the only one where converting YCbCr to RGB is, from the shader's point of view, just sampling a texture.
