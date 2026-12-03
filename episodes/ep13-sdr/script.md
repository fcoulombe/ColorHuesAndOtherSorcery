# Episode 13 — What is SDR?

Color Fundamental arc, Episode 13. Source: source.md in this folder (the Doc's
"SDR" tab — three short sections), paraphrased into spoken narration — never
read verbatim. Voice: Rueful Umbrella (avocado_v2:vd2_somber_umbrella) in
audio-umbrella/, assembled at atempo 0.92 like the rest of the series.
Acronyms are written spaced for the TTS voice ("S D R", "s R G B");
panels.py carries the display version for captions.
Narration: ~510 words, 4 beats.

REWORK (Nov 30, 2026, owner direction): beat 4 rewritten to explain the
sRGB transfer function properly (full piecewise definition both
directions), and two new beats appended — sRGB texture sampling with
linear filtering, and sRGB framebuffers/swapchains with linear blending
(graphics-API content that is not in the manuscript; drafts mirrored in
files/doc-review/ep7-srgb-additions-draft-2026-11-30.md).

VIEWS CORRECTION (Dec 1, 2026, owner): beats 5–6 reframed — sRGB lives
in the VIEW, not the image, in most APIs (the book's SDR-tab section was
corrected the same way). Beat 5: the image is plain, you sample through
an sRGB view; data textures go through plain views. Beat 6: the
Vulkan/Metal-vs-Direct3D swapchain contrast is deleted — framebuffer
and swapchain images are created plain and rendered through an sRGB
view in all three APIs, mutable images can carry both views — and a
compute passage added (no view → no conversion: storage writes bypass
it). Beats 5–6 re-recorded; old takes kept as
audio-umbrella/beat5-pre-views.bak.mp3 / beat6-pre-views.bak.mp3.

SPLIT (Dec 1, 2026, owner decision): the six-beat cut ran ~7.8 minutes
against the series' ~3-minute format, so beats 5–6 MOVED to the new
episodes/ep18-srgb-hardware/ (displayed as Episode 8, "What is sRGB
Hardware Acceleration?") — narration, clips, panels/clips code and all
six translated scripts went with them. This episode is back to the
four beats below (plain 198.738 s). See manifest.md for the full entry.

## Beat 1 — Standard Dynamic Range (clip: beat1.mp4)
"S D R stands for standard dynamic range. It is the video world we inherited from the old cathode ray tube, the C R T. Its limits are the tube's limits. Peak brightness sits around one hundred candelas per square meter. Black sits around zero point one. Divide one by the other and you get roughly a thousand to one: that is the whole range. And color is just as bounded, limited to the Rec. seven oh nine, s R G B gamut we met earlier."

## Beat 2 — Gamma (clip: beat2.mp4)
"Like everything in the S D R world, its transfer function is gamma. S D R signals are encoded with a gamma curve, and on the display side the reference is B T eighteen eighty-six, the standard that formalized that curve. We already bent signals with gamma in Episodes five and six, so consider this a pointer, not a repeat: gamma is simply how S D R moves between light and numbers."

## Beat 3 — sRGB (clip: beat3.mp4)
"Now the color space at the heart of S D R: s R G B, standard R G B. It was created by H P and Microsoft in nineteen ninety-six, and later standardized by the I E C, the International Electrotechnical Commission. It was built around typical H D T V viewing conditions. Today it is the color space of the web. When an image carries no color profile at all, the web simply assumes s R G B. Essentially every untagged image online is treated as s R G B."

## Beat 4 — The sRGB Transfer Function (clip: beat4.mp4)
"The s R G B curve is usually called gamma two point two, but it is not a pure power curve, and it is not plain gamma two point four either. It is two functions joined at a single point. To decode: if an s R G B value is zero point zero four zero four five or less, divide by twelve point nine two to get linear light. Above that point, add zero point zero five five, divide by one point zero five five, and raise the result to the power two point four. Encoding is the exact inverse: below zero point zero zero three one three zero eight in linear, multiply by twelve point nine two; above it, the inverse power, same offset. The two thresholds are the same point seen from both sides: divide the first by twelve point nine two and you land exactly on the second. Why the straight piece? A pure power curve's slope climbs toward infinity near zero, so the tiniest rounding error in the signal would explode into a large error in light. The straight segment replaces that infinite slope with a fixed, gentle one: one over twelve point nine two. The constants are chosen, not arbitrary: they make the two segments meet at the threshold with the same value and the same slope. No kink. Across the whole range, the pair still behaves like roughly gamma two point two. And at eight bits per channel, that toe keeps the darkest twenty code values or so usable, instead of crushing them into noise."
