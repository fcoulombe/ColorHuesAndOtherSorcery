# Episode 13 — What is Y′CbCr Texture?
> Numbering: renumbered Dec 20, 2026 (sections refactor) — this is Episode 13 of 40; files/build-tools/sections.json is the authoritative order. Header remarks below date from production and may cite the numbering of their time.


Displayed as Episode 13. New episode (owner decision, Dec 3, 2026):
the graphics-API companion to Episode 11 (What is Y'CbCr / YUV?) the
way Episode 8 is the companion to Episode 7 — Ep11 teaches what YCbCr
is; this episode covers how you actually sample it. The episode
focuses on the Vulkan extension VK_KHR_sampler_ycbcr_conversion
(Metal and Direct3D have no out-of-the-box equivalent and get a
brief contrast in beat 4 only), the immutable-sampler intricacy,
the full conversion parameter set, and the caveat that the
conversion performs no sRGB decode. Script approved by the owner
Dec 3, 2026 ("sound good overall"); narration ~680 words, 4 beats,
assembled at atempo 0.92. The narrator says plain "YCbCr", never
"Y prime CbCr"; letter acronyms are written spaced for the TTS
voice ("s R G B"); panels.py carries the display version for
captions. Raw Vulkan enum names are never read aloud — they are
carried by the on-screen text in the clips.

## Beat 1 — Not just a texture (clip: beat1.mp4)
"In the last episode, we took YCbCr apart: luma and colour difference, the conversion matrix, full and narrow range, chroma subsampling, and the plane layout. Now the practical question. A video decoder, or a camera, hands you a frame, and it does not arrive as one tidy R G B texture. It arrives as planes: a full-resolution luma plane, with smaller chroma planes beside it, maybe in separate memory entirely. Your shader wants one texture it can sample and get colour. Something has to gather the planes, rebuild the missing chroma samples, and run the conversion matrix, on every sample, before your shader sees a single value. You could write all of that yourself, in every shader that touches video. Or the hardware can do it, the way it does for s R G B. That is what a YCbCr texture is."

## Beat 2 — The conversion object (clip: beat2.mp4)
"Vulkan answers with a dedicated object: a sampler YCbCr conversion. You create it once, and it carries every choice the conversion needs. The format comes first: a multi-planar format. Two planes for the familiar four two oh layout — one luma plane, one plane holding both chroma channels — or three planes, each component on its own. Then the model: which conversion matrix to apply — six oh one, seven oh nine, or twenty twenty — or no matrix at all, for data already in R G B, or already separated. Then the range: full, or the narrow studio range, so the hardware expands the values correctly. A component mapping, in case the channels are stored in a different order. Where the chroma samples sit relative to the luma — centred on the corner sample, or halfway between — and how to rebuild them, nearest or linear. And one switch for the rare case where you want the reconstruction spelled out explicitly instead of trusting the sampler's own path. One object, every decoding mode. Set the parameters, and the sampler hands your shader finished R G B."

## Beat 3 — The catch: immutable samplers (clip: beat3.mp4)
"Here is where it gets intricate. The conversion object does nothing on its own. It has to be chained into two other objects before it works. It goes into the sampler creation, so the sampler knows how to convert what it fetches. And it goes into the image view creation, so the view knows the image is multi-planar, and which plane is which. Miss either one, and the setup is invalid. And there is a stronger rule. A sampler carrying a conversion cannot be an ordinary sampler, bound on the fly. It has to be baked into the descriptor set layout as an immutable sampler: fixed when the layout is created, unchangeable afterwards. So the conversion is not a runtime choice. It is part of the shape of your pipeline. One layout, one immutable sampler, one decoding mode. Want a different matrix, or a different range? That is a different sampler, in a different layout. Everything is decided up front."

## Beat 4 — The other catch: no sRGB decode (clip: beat4.mp4)
"One more catch, and it is the annoying one. The conversion stops at encoded R G B. There are no s R G B variants of these multi-planar formats, and the conversion object holds no transfer decode: what your shader receives is nonlinear R G B, still carrying its transfer curve. If the frame is only being shown, that may be exactly what you want. But plug it into a linear rendering pipeline — light it, blend it, composite it — and you owe one more step: decode the transfer function yourself, in the shader, by hand. The very thing the s R G B formats exist to spare you, back on your plate. And notice: Vulkan is the one with the object at all. Metal has no equivalent: two plane textures from the camera frame, and the conversion matrix written by hand in the fragment shader. Direct3D has no sampler object either: separate views per plane and shader conversion, or a separate video processor pass that converts the whole frame as its own operation. Vulkan's way is the intricate one. It is also the only one where the conversion is simply sampling."
