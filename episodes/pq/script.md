# Episode 16 — What is PQ?
> Numbering: renumbered Dec 20, 2026 (sections refactor) — this is Episode 16 of 40; files/build-tools/sections.json is the authoritative order. Header remarks below date from production and may cite the numbering of their time.


Displayed as Episode 16. HDR-arc episode (owner direction, Dec 3, 2026:
"an episode to take apart pq, then log, then dolby vision" — this is the
first of that arc), sitting after Episode 15 (What is HDR?) and before HLOG (17), HDR10/HDR10+
(18), Dolby Vision (19) and the RGBM and BC6H pair (Episodes 22–23). 29-episode order, Dec 4,
2026. Script is the owner-approved draft of Dec 3, 2026
(files/doc-review/ep17-pq-script-draft-2026-12-03.md), used verbatim;
production approved by the owner Dec 4, 2026. Narration 601 words, 4 beats,
assembled at atempo 0.92. "P Q" and "A P I" are letter-spaced for the TTS
voice; panels.py carries the display version for captions (PQ / API /
SMPTE ST 2084). The EOTF constants and formula are carried by the on-screen
text in the clips only; they are never spoken. Spoken anchors: code 0.5
lands near ninety nits, code 0.75 near a thousand nits, code 1.0 is ten
thousand nits — the scale is absolute, 0–10,000 nits.

## Beat 1 — An absolute curve (clip: beat1.mp4)
"One episode back, P Q got a paragraph. This one takes it apart. P Q — the Perceptual Quantizer — began as research at Dolby into how vision actually responds to light, and was published openly as S M P T E standard S T twenty eighty-four. Its defining property is that it is absolute. A P Q code value does not mean a fraction of whatever your display happens to manage. It means a fixed amount of light: code zero is black, code one is ten thousand nits, and every value in between lands on a specific luminance, on every display, everywhere. Gamma never promised that. Gamma is relative — a shape — and the same code can be a hundred nits on one screen and four hundred on another. P Q is not a shape. It is a scale, like a ruler: the numbers are the light itself."

## Beat 2 — Why "perceptual" (clip: beat2.mp4)
"The name is the design brief. Human vision does not respond to light evenly. We can tell two dark greys apart when they differ by a whisper, while two bright whites need a far bigger gap before any difference shows. Models of that threshold — Barten's model is the one P Q leans on — say how big a step can be at every brightness before it becomes visible. P Q spends its codes along that threshold. Equal code steps track equal perceived steps, from black all the way to ten thousand nits. So ten bits of P Q are almost never wasted on a step too small to see, and almost never leave a step big enough to band. A plain power curve stretched over the same range cannot say that: it would need something like fifteen bits to stay invisible everywhere. The curve is the eye, drawn as a function."

## Beat 3 — The shape of the function (clip: beat3.mp4)
"So what does the function actually look like? Not a power law — there is no single exponent you can quote. The P Q transfer function is a rational function: a ratio of polynomials, raised to a power, its constants fitted to the perceptual model. Run it backwards and it encodes; run it forwards and a code value becomes nits. The shape those constants produce is steep where the eye is sensitive and generous where it is not. Half code value lands near ninety nits. Three quarters of the way up the code space, you are only at a thousand nits. The last quarter of the codes covers the climb from a thousand to ten thousand — headroom the curve reserves for specular highlights and the sun, where the eye happily accepts big steps. Every code value is an address on that scale."

## Beat 4 — A delivery encoding, applied by hand (clip: beat4.mp4)
"Because the scale is absolute, the peak of a master is a real number, not a hope. Content is mastered to a thousand, four thousand, or ten thousand nits, and in formats like H D R ten those numbers travel with it as metadata. The display reads them and tone maps the master down to its own peak — a negotiation that only works because both sides agree on what the code values are. And one last, practical fact. Nothing in your pipeline computes in P Q, and no graphics hardware encodes it for you. There is no P Q texture format, and no P Q sampler. In Vulkan — in every A P I — the encode is a function you write in your shader, run once, after the tone map, on the finished frame. The swapchain colour space, when we get to it, only labels the result. P Q is where a pipeline ends: a delivery encoding, spent at the boundary, and nowhere else."
