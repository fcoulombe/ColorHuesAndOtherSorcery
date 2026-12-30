# Episode 13 — What is a YCbCr texture? — SCRIPT DRAFT (Dec 3, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 3, 2026 to the owner's
direction of the same day:

- The episode FOCUSES on the Vulkan extension
  VK_KHR_sampler_ycbcr_conversion. Metal and Direct3D have no
  out-of-the-box equivalent, so they get a brief contrast only
  (beat 4), not equal time.
- The intricacy to land: the conversion lives in a
  VkSamplerYcbcrConversion object that must be chained into BOTH the
  sampler creation and the image view creation, and the sampler must
  be an immutable sampler baked into the descriptor set layout.
- The full parameter set goes in: format, model, range, component
  mapping, chroma offsets, chroma filter, forceExplicitReconstruction
  — one object carries every decoding mode.
- The caveat: the conversion does NOT do sRGB decoding. There are no
  sRGB variants of the multi-planar formats; the conversion stops at
  nonlinear RGB, so a linear pipeline needs a hand-written transfer
  decode in the shader — echoing Episode 8's lesson.

Continuity: Episodes 11–12 (What is YCbCr? / What is YCbCr matrix?) already taught the
basics — why YCbCr exists, luma and color difference, the conversion
matrix, range, chroma subsampling, plane layout. This episode leans on
that and does not re-teach it; beat 1 carries the pointer.

Spoken-text rules applied: the narrator says plain "YCbCr", never
"Y prime CbCr". Raw Vulkan enum names are NOT read aloud — narration
names the concepts in plain words, and the enum spellings are carried
by the on-screen text listed in the visual notes. Target: ~600 words,
~4 minutes at the series' narration pace. Beat headers below are
planning aids for this draft only — they never reach the screen; the
on-screen subsection titles come from the manuscript.

## Beat 1 — Not just a texture (clip: beat1.mp4)
"In the last episode, we took YCbCr apart: luma and color difference, the conversion matrix, full and narrow range, chroma subsampling, and the plane layout. Now the practical question. A video decoder, or a camera, hands you a frame, and it does not arrive as one tidy RGB texture. It arrives as planes: a full-resolution luma plane, with smaller chroma planes beside it, maybe in separate memory entirely. Your shader wants one texture it can sample and get color. Something has to gather the planes, rebuild the missing chroma samples, and run the conversion matrix, on every sample, before your shader sees a single value. You could write all of that yourself, in every shader that touches video. Or the hardware can do it, the way it does for s R G B. That is what a YCbCr texture is."

Visual: a decoder/camera block emits a frame that splits apart as it travels — one full-size luma plane and two smaller chroma planes peeling away from each other, the chroma planes visibly lower-resolution. The planes converge into a sampler block; the chroma planes scale up to full size inside it (reconstruction), a matrix flashes, and a single finished RGB texture comes out the other side, sampled by a shader block that only ever sees one texture. On-screen title: "Not just a texture".

## Beat 2 — The conversion object (clip: beat2.mp4)
"Vulkan answers with a dedicated object: a sampler YCbCr conversion. You create it once, and it carries every choice the conversion needs. The format comes first: a multi-planar format. Two planes for the familiar four two oh layout — one luma plane, one plane holding both chroma channels — or three planes, each component on its own. Then the model: which conversion matrix to apply — six oh one, seven oh nine, or twenty twenty — or no matrix at all, for data already in R G B, or already separated. Then the range: full, or the narrow studio range, so the hardware expands the values correctly. A component mapping, in case the channels are stored in a different order. Where the chroma samples sit relative to the luma — centred on the corner sample, or halfway between — and how to rebuild them, nearest or linear. And one switch for the rare case where you want the reconstruction spelled out explicitly instead of trusting the sampler's own path. One object, every decoding mode. Set the parameters, and the sampler hands your shader finished R G B."

Visual: the conversion object drawn as a single panel that assembles piece by piece; each parameter lights up as the narration names it, with the real spellings as on-screen text (format: VK_FORMAT_G8_B8R8_2PLANE_420_UNORM and a 3-plane format; ycbcrModel: …_RGB_IDENTITY / …_YCBCR_IDENTITY / …_BT_601 / …_BT_709 / …_BT_2020; ycbcrRange: …_ITU_FULL / …_ITU_NARROW; component mapping swizzle; x/y chroma offsets: cosited-even / midpoint; chromaFilter: nearest / linear; forceExplicitReconstruction). As the model flips 601 → 709 → 2020, the decoded RGB swatch beside the panel shifts subtly. On-screen title: "The conversion object".

## Beat 3 — The catch: immutable samplers (clip: beat3.mp4)
"Here is where it gets intricate. The conversion object does nothing on its own. It has to be chained into two other objects before it works. It goes into the sampler creation, so the sampler knows how to convert what it fetches. And it goes into the image view creation, so the view knows the image is multi-planar, and which plane is which. Miss either one, and the setup is invalid. And there is a stronger rule. A sampler carrying a conversion cannot be an ordinary sampler, bound on the fly. It has to be baked into the descriptor set layout as an immutable sampler: fixed when the layout is created, unchangeable afterwards. So the conversion is not a runtime choice. It is part of the shape of your pipeline. One layout, one immutable sampler, one decoding mode. Want a different matrix, or a different range? That is a different sampler, in a different layout. Everything is decided up front."

Visual: the conversion panel sprouts two chain links that animate into two neighbouring blocks labelled "sampler" (VkSamplerYcbcrConversionInfo in VkSamplerCreateInfo) and "image view" (the same info in VkImageViewCreateInfo); removing either link greys the whole assembly out with an "invalid" mark. Then the sampler slides into a slot in a descriptor set layout block and the slot locks shut; an attempt to swap the sampler at bind time bounces off. A second decoding mode appears as a second, separate layout beside the first. On-screen title: "The catch: immutable samplers".

## Beat 4 — The other catch: no sRGB decode (clip: beat4.mp4)
"One more catch, and it is the annoying one. The conversion stops at encoded R G B. There are no s R G B variants of these multi-planar formats, and the conversion object holds no transfer decode: what your shader receives is nonlinear R G B, still carrying its transfer curve. If the frame is only being shown, that may be exactly what you want. But plug it into a linear rendering pipeline — light it, blend it, composite it — and you owe one more step: decode the transfer function yourself, in the shader, by hand. The very thing the s R G B formats exist to spare you, back on your plate. And notice: Vulkan is the one with the object at all. Metal has no equivalent: two plane textures from the camera frame, and the conversion matrix written by hand in the fragment shader. Direct3D has no sampler object either: separate views per plane and shader conversion, or a separate video processor pass that converts the whole frame as its own operation. Vulkan's way is the intricate one. It is also the only one where the conversion is simply sampling."

Visual: a sampled RGB value travels along a pipeline into a "linear rendering" block and hits a visible gap stamped "no sRGB decode here"; a hand-written shader block drops into the gap to bridge it. Then two smaller contrast cards slide in beneath: Metal — two plane textures feeding a fragment shader with a matrix written inside it; Direct3D — per-plane views plus shader code, or a separate video-processor box converting the frame on its own. The Vulkan path stays on top, lit. On-screen title: "The other catch: no sRGB decode".

---

Draft facts, for the record: the extension is
VK_KHR_sampler_ycbcr_conversion (#157), promoted to core in Vulkan 1.1
with the samplerYcbcrConversion feature optional there and required
in Vulkan 1.4; conversion samplers work only with combined image
sampler descriptors; planes can live in disjoint memory bound
per-plane. None of that bookkeeping is in the spoken text except where
it serves the story — it is covered in the companion book-section
draft (ep12-book-section-draft-2026-12-03.md).
