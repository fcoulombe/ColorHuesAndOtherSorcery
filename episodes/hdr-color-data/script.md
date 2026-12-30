# Episode 21 — What is HDR Color Data?

Displayed as Episode 21, closing the HDR section (Episodes 15–21)
after "What is VK_EXT_swapchain_colorspace?" (Episode 20), and
followed by "What is OpenEXR?" (Episode 22, opening the codec
sections). This is Episode A of the Ep21 split (owner decision F,
Dec 20, 2026; plan: files/doc-review/ep21-split-plan-2026-12-20.md;
draft: files/doc-review/ep21a-hdr-color-data-script-draft-2026-12-20.md,
approved for production Dec 20, 2026). The produced combined
Episode 21 of Dec 20, 2026 split in two: this episode keeps the
title, the number and the half-float subject; the OpenEXR material
became Episode 22. The combined cut is archived in this folder
(combined-takes-backup/ and archive/).

The episode is the uncompressed HDR *linear* member of the storage
family — half float and its GPU home RGBA16F. PQ, HLG and HDR10
(Episodes 16–18) are the non-linear encodings and sit earlier;
RGBM and BC6H still measure themselves against this episode's
format. Beats 1, 2 and 4 keep the combined episode's approved
narration verbatim, with two exceptions: beat 2's
relative-spacing sentence carries the Dec 20, 2026 fact audit's
corrected wording ("across its working range, …" — the audit's
only imprecise claim of 32), and beat 4's last two sentences moved
to Episode 22's close (they set up RGBM), replaced here first by a
new closing that handed off to the file format by topic. That
handoff sentence was itself replaced after publication (Dec 20,
2026, owner's decision: it read as promising OpenEXR next, which
is false in the final order) by the HDR section close — "The
H D R story ends with the number itself: light, stored as light" —
so the episode no longer names OpenEXR at all. Beat 3 is new
around its first three sentences, which stand verbatim. "H D R", "G P U(s)",
"R G B A sixteen F", "sc R G B" and "Open E X R" are letter-spaced
for the TTS voice; panels.py carries the display version for
captions (HDR / GPU / RGBA16F / scRGB / OpenEXR).

## Beat 1 — The Wall at One (clip: beat1.mp4)
"Start with the ordinary texture every picture so far has lived in. Eight bits per channel: two hundred and fifty-six steps, spread evenly between zero and one. For a finished picture, that is plenty. For light itself, it fails at both ends. At the top, light does not stop at one. In a linear pipeline, one is only the brightness you chose to call reference — a sun disc can sit a thousand times higher. An integer texture clips all of it to the same flat value. At the bottom, the even spacing runs out: in the shadows each step is a large fraction of the light actually there, and smooth gradients break into bands. More integer bits only move the wall: the steps stay even, wasted on the huge values and starved at the tiny ones. What light needs is a step that grows with the value it measures: precision that floats."

## Beat 2 — Anatomy of a Half Float (clip: beat2.mp4)
"So take sixteen bits and spend them differently. One bit holds the sign, five bits hold an exponent — a power of two that scales everything else — and ten bits hold the mantissa, the value's digits. That is a half float: the sixteen-bit member of the floating-point family your shaders already use at thirty-two bits. The exponent buys the range: from near zero up to sixty-five thousand, five hundred and four — about thirty stops of light. The mantissa sets the price: one thousand and twenty-four steps inside each doubling, roughly three decimal digits. But the steps are not even — and that is the right trade for light. Double the value and the step doubles with it — across its working range, the gap between neighbours is never more than about a tenth of a percent of the value itself. Fine steps in the shadows, where your eye counts every one. Coarse steps in the highlights, where a tenth of a percent is invisible. Light is measured in ratios — stops, doublings — and this number's precision works the same way."

## Beat 3 — Half Float on the GPU (clip: beat3.mp4)
"On the G P U, it is a first-class texture format — R G B A sixteen F, four half channels — sampled, filtered and blended natively by the hardware. Render into it, and brightness piles up far past one, waiting for tone mapping. It is also the sc R G B of the swapchain episode: floating point, linear, below zero and above one. That below zero is not an error: in sc R G B, a negative value is how the format names a color more saturated than its own primaries, so the range stretches in both directions. And because the values are linear, the arithmetic of rendering simply works. Light adds to light; a hundred lamps pile into one pixel; nothing clips until you decide it does. Exposure, bloom, tone mapping — the whole H D R finishing chain runs on numbers like these, in buffers like these, before a display ever sees a value. It is also why the swapchain could offer this format to the display at all: what the renderer produced is already what the display pipeline expects. The number is not an encoding the hardware has to unpack first. It is the hardware's own way of holding light."

## Beat 4 — Eight Bytes a Pixel (clip: beat4.mp4)
"None of it is free. Four channels at two bytes apiece is eight bytes a pixel — twice the ordinary eight-bit texture, and one four K frame runs about sixty-six megabytes before mipmaps. Worse, textures are not just stored; they are sampled, constantly, so the bandwidth bill comes due every frame. And the hardware has not always been willing to pay. Older and mobile G P Us lacked half-float textures outright, or would store them but not filter them, or charged so much that the budget broke anyway. That gap is where the rest of this family lives. Where half float is on offer, it is simply the answer — light, stored as light, nothing to decode. And on disk, light stored as light still needs somewhere to live. A working format is not a file: a file gets saved, shipped and archived, and opened years later by tools that have never met your renderer. Half float found that home early — a file format designed around it from the first byte, built inside a film studio. The H D R story ends with the number itself: light, stored as light."
