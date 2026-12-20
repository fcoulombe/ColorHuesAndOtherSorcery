# Episode 20 — What is VK_EXT_swapchain_colorspace?
> Numbering: renumbered Dec 20, 2026 (sections refactor) — this is Episode 20 of 40; files/build-tools/sections.json is the authoritative order. Header remarks below date from production and may cite the numbering of their time.


Displayed as Episode 20. New episode in the HDR arc (owner decisions
Dec 3–4, 2026): placed immediately after Episode 15 (What is HDR?),
so this is Episode 16 in the 29-episode order settled Dec 4, 2026.
The subject is the Vulkan extension VK_EXT_swapchain_colorspace, and
the core idea is the owner's framing: the swapchain color space is
SIGNALING, not conversion. A VkColorSpaceKHR value, paired with a
surface format in VkSurfaceFormatKHR, declares what the pixels in
the swapchain images MEAN. Nothing converts anything for you — the
application must render and encode into that declared meaning, and
the compositor/display interprets the images accordingly. It is the
display-side mirror of the texture story: sRGB textures declare how
to decode; the swapchain color space declares how the output will
be read. Script is the owner-approved draft of Dec 3, 2026
(files/doc-review/ep16-swapchain-colorspace-script-draft-2026-12-03.md),
used verbatim; production green-lit by the owner Dec 4, 2026.
Narration 711 words, 4 beats (12/12/9/11 sentences), assembled at
atempo 0.92. Raw enum spellings (VK_COLOR_SPACE_...) are NOT read
aloud — narration names the concepts in plain words, and the enum
spellings are carried by the on-screen text in the clips. Letter
acronyms are written spaced for the TTS voice ("H D R", "P Q",
"H L G", "s R G B", "G P U"); panels.py carries the display version
for captions (HDR / PQ / HLG / sRGB / scRGB / BT.709 / BT.2020 /
D65 / HDR10 / ST 2084 / Display P3 / GPU / RGB). Mastering-display
metadata (VK_EXT_hdr_metadata) gets exactly one sentence in beat 4
— it is a companion, not part of this extension.

## Beat 1 — A label, not a conversion (clip: beat1.mp4)
"The last episodes took H D R apart — P Q, H L G, Dolby Vision — and left one question hanging. Your pipeline now finishes with pixels encoded for H D R — how does the display know that is what they are? Pixels are just numbers. Nothing in an eight bit value says s R G B, P Q, or linear light. The meaning has to travel with the image — in Vulkan, as a declaration. Creating a swapchain, you choose a surface format: a pixel format, and beside it, a color space. The format says how the bits are stored. The color space says what the values mean: which primaries, which white point, which transfer function the presentation engine assumes. And notice what it does not do: it converts nothing. The encoding is the application's job, in its shaders. The declaration just tells the other side how to read what you wrote. It mirrors the texture story: an s R G B texture declares how incoming values get decoded; this declares how outgoing values will be read."

## Beat 2 — The menu of meanings (clip: beat2.mp4)
"Start with the default. Base Vulkan knows exactly one color space: s R G B nonlinear, the s R G B of the whole series. The extension opens the menu. Display P three comes in two forms: nonlinear, with its own transfer curve, and linear, the same wide primaries bare. Extended s R G B is the interesting one. Its linear form is sc R G B: s R G B primaries, floating point, no curve, values below zero and above one — a linear wide range working space. Its nonlinear form keeps the sc R G B encoding over the same range. B T seven oh nine comes as a pair, linear and nonlinear. The B T twenty twenty entry is linear only: the full wide gamut from the H D R episodes, no transfer curve — a working space, not a delivery encoding; its nonlinear forms are separate entries on the menu — P Q and H L G, under Rec. twenty one hundred. Adobe R G B gets its own linear and nonlinear pair. And at the end of the menu, pass through: values used exactly as is. No primaries, no curve, no interpretation promised — that one is between you and the display, and the presentation engine keeps its hands off."

## Beat 3 — The HDR signals (clip: beat3.mp4)
"Two values exist purely to signal H D R — the two encodings you have already met, wearing name tags. H D R ten, S T twenty eighty four means: twenty twenty primaries, D sixty five white point, and the P Q transfer function. H D R ten, H L G swaps in the hybrid log gamma curve, for the same primaries and white point. Now the part that matters. Choosing one of these does not make anything H D R. It makes a promise. Everything upstream of the swapchain has to keep it: render in linear, tone map into the P Q or the H L G encoding, scale to the brightness that encoding expects. The declaration is the last step of an H D R pipeline, not a switch that creates one. Get the upstream half wrong — declare P Q over pixels that were never encoded as P Q — and the display will faithfully decode the wrong picture, exactly as instructed."

## Beat 4 — The negotiation (clip: beat4.mp4)
"And you do not get to simply choose. Before any swapchain exists, you ask the surface what it supports: a list of pairs, format plus color space. Your pick has to be on it. The same format can appear several times — the same eight bit format, once as s R G B, once as Display P three — because the format is only storage. The pair is the contract. What the list contains depends on the whole display path: the G P U, the driver, the compositor, the cable, the panel. A laptop screen may offer nothing past s R G B; plug in an H D R television and the P Q pair appears. So wide gamut and H D R output are a negotiation with the display path, not a setting you flip. One companion rides separately: the mastering display metadata — peak brightness, mastering gamut — travels in its own extension, not in the color space value. The color space says what the pixels mean. Everything else is up to you."
