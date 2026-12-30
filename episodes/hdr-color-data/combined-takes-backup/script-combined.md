# Episode 21 — What is HDR Color Data?

Displayed as Episode 21. New episode inserted immediately before
RGBM (owner decision, Dec 20, 2026): the uncompressed HDR *linear*
member of the storage family — half float, its file home OpenEXR,
and its GPU home RGBA16F. PQ, HLG and HDR10 (Episodes 16–18) are
the uncompressed HDR non-linear encodings and already sit earlier;
RGBM (22) and BC6H (23) both measure themselves against this
episode's format. Script is the owner-approved draft of Dec 20,
2026 (files/doc-review/ep21-halffloat-script-draft-2026-12-20.md;
title set by the owner the same day, replacing the draft's working
title "What is Half Float?"), used verbatim; production ordered by
the owner Dec 20, 2026. Narration 730 words, 4 beats. "H D R",
"G P U(s)", "R G B A sixteen F", "sc R G B", "Open E X R" and
"R G B M" are letter-spaced for the TTS voice; panels.py carries
the display version for captions (HDR / GPU / RGBA16F / scRGB /
OpenEXR / EXR / RGBM / ACES). It does NOT explain RGBM's or BC6H's
mechanisms: RGBE is named only as the shared-exponent ancestor
(one sentence, no mechanism), BC6H is never named — both episodes
keep their own material. The closing handoff to RGBM is by topic,
never by position.

## Beat 1 — The Wall at One (clip: beat1.mp4)
"Start with the ordinary texture every picture so far has lived in. Eight bits per channel: two hundred and fifty-six steps, spread evenly between zero and one. For a finished picture, that is plenty. For light itself, it fails at both ends. At the top, light does not stop at one. In a linear pipeline, one is only the brightness you chose to call reference — a sun disc can sit a thousand times higher. An integer texture clips all of it to the same flat value. At the bottom, the even spacing runs out: in the shadows each step is a large fraction of the light actually there, and smooth gradients break into bands. More integer bits only move the wall: the steps stay even, wasted on the huge values and starved at the tiny ones. What light needs is a step that grows with the value it measures: precision that floats."

## Beat 2 — Anatomy of a Half Float (clip: beat2.mp4)
"So take sixteen bits and spend them differently. One bit holds the sign, five bits hold an exponent — a power of two that scales everything else — and ten bits hold the mantissa, the value's digits. That is a half float: the sixteen-bit member of the floating-point family your shaders already use at thirty-two bits. The exponent buys the range: from near zero up to sixty-five thousand, five hundred and four — about thirty stops of light. The mantissa sets the price: one thousand and twenty-four steps inside each doubling, roughly three decimal digits. But the steps are not even — and that is the right trade for light. Double the value and the step doubles with it — the gap between neighbours is never more than about a tenth of a percent of the value itself. Fine steps in the shadows, where your eye counts every one. Coarse steps in the highlights, where a tenth of a percent is invisible. Light is measured in ratios — stops, doublings — and this number's precision works the same way."

## Beat 3 — Where Half Float Lives (clip: beat3.mp4)
"On the G P U, it is a first-class texture format — R G B A sixteen F, four half channels — sampled, filtered and blended natively by the hardware. Render into it, and brightness piles up far past one, waiting for tone mapping. It is also the sc R G B of the swapchain episode: floating point, linear, below zero and above one. On disk, half float has a home that was designed around it: Open E X R. Industrial Light and Magic built the format for movie production, and released it as open source in two thousand and three. Half is a native pixel type in the format, next to thirty-two-bit float for the channels that need more, like depth. And a file is not limited to four channels: it carries as many named channels as the work needs — depth, motion vectors, mattes — with compression that is mostly lossless. Why build a file format around a sixteen-bit float? Because film needed both ends at once: the range of scanned film and rendered light, with fine steps where the eye looks for them. It became the standard H D R file of film and visual effects — and it is where Aces keeps its production images: half floats, in E X R files. The instinct is older than half float, though: years earlier, the Radiance format was already sharing one exponent across three colour channels. Remember that shape. It comes back."

## Beat 4 — Eight Bytes a Pixel (clip: beat4.mp4)
"None of it is free. Four channels at two bytes apiece is eight bytes a pixel — twice the ordinary eight-bit texture, and one four K frame runs about sixty-six megabytes before mipmaps. Worse, textures are not just stored; they are sampled, constantly, so the bandwidth bill comes due every frame. And the hardware has not always been willing to pay. Older and mobile G P Us lacked half-float textures outright, or would store them but not filter them, or charged so much that the budget broke anyway. That gap is where the rest of this family lives. Where half float is on offer, it is simply the answer — light, stored as light, nothing to decode. Where it is not — where all the hardware gives you is an ordinary eight-bit texture and an alpha channel — you smuggle the range through instead. And that is where R G B M comes in."
