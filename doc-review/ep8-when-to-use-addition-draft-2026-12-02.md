# Ep8 addition — manuscript draft (Dec 2, 2026)

ADDED Dec 2, 2026 to the Google Doc's SDR tab as a new Heading-2
section, "When do you use sRGB textures and framebuffers?",
immediately after the "sRGB in graphics APIs: Vulkan, Metal,
Direct3D" section (before the "Y'CbCr" heading), verified by
re-reading the tab. It mirrors Episode 8's new beat 1 (added the same
day, owner: "when to use the sRGB texture" — the why before the how).
The [OLD] Color Fundamental tab was not touched. This file is kept
as the record of what was added, like the Nov 30, 2026 Ep7 record.

## When do you use sRGB textures and framebuffers?

**The short answer:** use sRGB textures and an sRGB framebuffer — you usually need both — whenever you want to render in linear space. The texture view decodes your colors to linear as they are sampled, and the framebuffer view encodes the finished image back to sRGB as it is written, so everything in between stays linear. And you usually want linear space the moment you start doing 3D rendering with any shading at all: light does not add up in encoded values, so lighting math done on them is wrong from the start.

**One sphere shows it.** Light a sphere and shade it in linear space: the brightness falls smoothly across the surface, and where the surface has turned halfway away from the light — where the normal's dot product with the light direction is 0.5 — the shading is exactly half as bright. Shade the same sphere in gamma space, doing the math on the encoded values, and at that same halfway point the sphere is not half as bright — it is down near a fifth (the encoded halfway value, 0.5, is only about 0.21 in linear light). The gradient falls in the wrong place, and every lit surface rendered that way inherits the error.
