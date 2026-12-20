# Episode 8 — What is an sRGB Texture?

Displayed as Episode 8. Split from Episode 13 (What is SDR?) on
Dec 1, 2026 (owner decision): Ep7's six-beat cut ran ~7.8 minutes
against the series' ~3-minute format, and its last two beats — sRGB
texture sampling and sRGB framebuffer/swapchain blending, the
graphics-API material — stand alone as this episode. The beats moved
with their Rueful Umbrella narration (audio-umbrella/), clips,
panels/clips code and translated scripts; the folder number (18) is
the production number — the series' 18th folder — while the display
number is 8. Narration: ~800 words, 3 beats, assembled at atempo
0.92. Acronyms are written spaced for the TTS voice ("s R G B");
panels.py carries the display version for captions.

Beat 1 was added Dec 2, 2026 (owner): "when to use the sRGB texture"
— the why before the how. It opens the episode and carries the Ep7
continuity pointer (the transfer-function episode) itself. The
texture-sampling beat (now beat 2) originally opened with that same
pointer as a framing sentence recorded for the Dec 1 split; on
Dec 2, 2026 the beat was re-recorded whole with the owner's singular
GPU line ("A modern G P U implements…", fixing a "GPO" fusion the
plural "G P Us" produced), and the framing sentence was then trimmed
off the head of that take (kept whole as
audio-umbrella/beat2-pre-renumber.bak.mp3) so the pointer is not
repeated mid-episode. The pre-singular spliced take is kept as
audio-umbrella/beat1-pre-singular.bak.mp3 (its old beat-1 number).

No Hindi script: Hindi narration scripts exist for Episodes 1–6
only. Beat 1's translations are COMPLETE (Dec 4, 2026): the
fr/es/it/pa/zh beat-1 lists in make_subtitles.py were filled that
day (pt-BR and pt-PT already had beat 1), and since the
translations live inline in that generator — it rewrites the
script.<lang>.md files from its lists on every run — all seven
translated tracks now carry the full three beats.

## Beat 1 — When do you use an sRGB texture? (clip: beat1.mp4)
"In the last episode, we took the s R G B transfer function apart: the power curve, the linear toe, the exact constants. So when do you actually use it? The rule is short. When you want to render in linear space, you use s R G B textures on the way in and an s R G B framebuffer on the way out — and you usually need both: the texture view decodes your colors to linear as they are sampled, the framebuffer view encodes the finished image as it is written, and everything in between stays linear. And you want linear space the moment you start doing any three D shading at all, any lighting, because light does not add up in encoded values. Take a sphere lit by a single light. Shaded in linear light, its brightness falls smoothly, and where the surface has turned halfway away from the light, the shading is exactly half. Do the same math in gamma space, on the encoded values, and at that same halfway point the sphere is not half as bright — it is down near a fifth. The falloff lies."

## Beat 2 — sRGB Texture Sampling (clip: beat2.mp4)
"None of this is just theory. A modern G P U implements the s R G B curve in hardware, and every graphics A P I exposes it through s R G B pixel formats. Those formats exist so you never write the conversion by hand. The alternative is hand-writing that piecewise function in shader code, on every texture fetch and every output: it costs instructions, and hand-rolled conversions usually cheat, swapping the real function for a plain power curve, two point two or two point four. That is not the exact s R G B function, and it drifts near black, exactly where the linear toe does its work. The hardware path does the true conversion, exactly, for free. And in most A P Is, s R G B is not really a property of the image itself. The image is created in a plain format, and its bytes are ordinary s R G B encoded values. The conversion lives in the view: sample through an s R G B view, and the hardware decodes each texel to linear light, before the value reaches your shader. That decode is also what makes filtering correct. Bilinear, trilinear, and anisotropic filtering average neighboring texels, and averaging only works in linear light. Filter the encoded values instead, and the averages come out wrong: edges and gradients turn visibly too dark. It is one of the most common color bugs in real-time graphics. So the rule: color textures, albedo, diffuse maps, photos, are authored in s R G B and sampled through an s R G B view, decoded exactly once, on sampling. Data textures are not colors. Normal maps, roughness, metalness, masks: those are sampled through plain views. Run one through an s R G B view, and the hardware will helpfully decode it, and corrupt your data."

## Beat 3 — sRGB Framebuffer Blending (clip: beat3.mp4)
"The same trick waits at the other end of the pipeline: the framebuffer. And here too, the view does the work. Most framebuffer and swapchain images are created in a plain format, in Vulkan, in Metal, in Direct3D alike, and rendered through an s R G B view. Where the image is created mutable, the same bytes can also carry a plain view: choose the s R G B view and the conversion is on, choose the plain view and it is off. Render through the s R G B view, and every shading calculation stays in linear light; the hardware encodes each finished color to s R G B as it writes it out. Blending is where it matters most. When a translucent fragment lands on the target, the G P U decodes the stored pixel back to linear, blends it with the incoming color, and re-encodes the result on store. The blend itself happens in linear space, where adding and averaging light actually means something. Blend in encoded space instead, and translucent overlaps come out too dark, with a visible fringe where they meet. Multisample resolve plays by the same rule: on an s R G B view, it averages in linear too, which is why edges against bright backgrounds stop going dark. Compute is the gap in this system. A compute shader does not write through a view: it writes to a storage image, and storage image writes perform no s R G B conversion. So a compute pass that produces displayable color tends to bypass the hardware conversion entirely. It must either perform the s R G B encode itself, by hand, with the cost and the approximation risk from earlier, or hand its linear result to a later pass that writes through an s R G B view. Everything else is fixed-function hardware. The conversion costs nothing."

