# Episode 17 — What is PQ? — SCRIPT DRAFT (Dec 3, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 3, 2026 to the owner's
direction of the same day: "an episode to take apart pq, then log,
then dolby vision" — this is the first of that arc.

Placement: Episode 17, in the HDR arc — after Episode 15 (What is
HDR?) and Episode 16 (What is VK_EXT_swapchain_colorspace?), and before
HLOG (18), Dolby Vision (19) and the RGBM and BC6H pair (Episodes
20–21). 29-episode order, Dec 4, 2026.

Continuity: Episode 14 already introduced PQ at survey level — the
Perceptual Quantizer, S T twenty eighty-four, zero to ten thousand
nits, twelve bits with no visible banding where a power curve would
need fifteen. This episode extends that treatment, it does not repeat
or contradict it: the deep-dive is WHY the curve has that shape, what
"absolute" buys you, and where the encode actually happens in a real
pipeline. Episode 16's swapchain labelling is picked up in beat 4.
The motivating gap is the owner's own Vulkan thread: no graphics API
converts linear to PQ in hardware — there is no PQ format and no PQ
sampler — so the encode is hand-coded in the shader, and this episode
says so plainly.

Spoken-text rules applied: plain speakable narration, series tone.
"P Q" and "H L G" spaced as in Episode 14. Standard and function
names are spoken as names; the EOTF constants and formula are carried
by on-screen text in the visual notes, never read aloud. Narration as
drafted: 601 words, ≈4:05 at the series' narration pace. Beat
headers below are planning aids for this draft only — they never
reach the screen; the on-screen subsection titles come from the
manuscript.

## Beat 1 — An absolute curve (clip: beat1.mp4)
"Two episodes back, P Q got a paragraph. This one takes it apart. P Q — the Perceptual Quantizer — began as research at Dolby into how vision actually responds to light, and was published openly as S M P T E standard S T twenty eighty-four. Its defining property is that it is absolute. A P Q code value does not mean a fraction of whatever your display happens to manage. It means a fixed amount of light: code zero is black, code one is ten thousand nits, and every value in between lands on a specific luminance, on every display, everywhere. Gamma never promised that. Gamma is relative — a shape — and the same code can be a hundred nits on one screen and four hundred on another. P Q is not a shape. It is a scale, like a ruler: the numbers are the light itself."

Visual: a horizontal code-value axis, 0 to 1, draws itself; as the narration names the endpoints, fixed luminance labels pin onto it — 0 nits at code 0, 10,000 nits at code 1 — and the whole axis locks into place as a ruler with tick marks. Contrast inset: a gamma curve whose nit labels slide up and down as a "display brightness" dial beside it is turned, the same code value reading different luminances; the gamma inset greys out as the PQ ruler stays fixed. On-screen text: SMPTE ST 2084; Perceptual Quantizer (PQ). On-screen title: "An absolute curve".

## Beat 2 — Why "perceptual" (clip: beat2.mp4)
"The name is the design brief. Human vision does not respond to light evenly. We can tell two dark greys apart when they differ by a whisper, while two bright whites need a far bigger gap before any difference shows. Models of that threshold — Barten's model is the one P Q leans on — say how big a step can be at every brightness before it becomes visible. P Q spends its codes along that threshold. Equal code steps track equal perceived steps, from black all the way to ten thousand nits. So ten bits of P Q are almost never wasted on a step too small to see, and almost never leave a step big enough to band. A plain power curve stretched over the same range cannot say that: it would need something like fifteen bits to stay invisible everywhere. The curve is the eye, drawn as a function."

Visual: a just-noticeable-difference threshold curve is drawn across a logarithmic luminance axis (dark at left, 10,000 nits at right) — the allowed step size growing with brightness. Code steps are then laid along the PQ curve one by one, each rendered as a block of equal PERCEIVED height even as its luminance width grows; beside it, a power curve's steps are shown alternately too fine (wasted, hatched) and too coarse (a visible band flashes in a gradient). A counter ticks the power curve's bit cost up toward 15 while PQ's stops at 10. On-screen text: Barten model — just-noticeable differences; 10 bits of PQ ≈ 15 bits of power curve. On-screen title: "Why perceptual".

## Beat 3 — The shape of the function (clip: beat3.mp4)
"So what does the function actually look like? Not a power law — there is no single exponent you can quote. The P Q transfer function is a rational function: a ratio of polynomials, raised to a power, its constants fitted to the perceptual model. Run it backwards and it encodes; run it forwards and a code value becomes nits. The shape those constants produce is steep where the eye is sensitive and generous where it is not. Half code value lands near ninety nits. Three quarters of the way up the code space, you are only at a thousand nits. The last quarter of the codes covers the climb from a thousand to ten thousand — headroom the curve reserves for specular highlights and the sun, where the eye happily accepts big steps. Every code value is an address on that scale."

Visual: the PQ EOTF curve draws itself on log-luminance axes, visibly unlike the gamma curve ghosted behind it. Three markers light up in turn as the narration reaches them: code 0.50 → ≈93 nits; code 0.75 → ≈1,000 nits; code 1.00 → 10,000 nits, with the final quarter of the axis highlighted as "highlight headroom". The full formula with its constants (m1, m2, c1, c2, c3) sits as on-screen text at the side — shown, never spoken. On-screen title: "The shape of the function".

## Beat 4 — A delivery encoding, applied by hand (clip: beat4.mp4)
"Because the scale is absolute, the peak of a master is a real number, not a hope. Content is mastered to a thousand, four thousand, or ten thousand nits, and those numbers travel with it. The display reads them and tone maps the master down to its own peak — a negotiation that only works because both sides agree on what the code values are. And one last, practical fact. Nothing in your pipeline computes in P Q, and no graphics hardware encodes it for you. There is no P Q texture format, and no P Q sampler. In Vulkan — in every A P I — the encode is a function you write in your shader, run once, after the tone map, on the finished frame. The swapchain color space from the last episode only labels the result. P Q is where a pipeline ends: a delivery encoding, spent at the boundary, and nowhere else."

Visual: a pipeline draws left to right — linear render, tone map, then a shader block stamped "PQ encode — written by hand" — and the finished frame exits with the Ep15 swapchain tag clipped on. Above the pipeline, a format list scrolls with one empty, greyed slot where a "PQ format" would sit, stamped "does not exist". Mastering badges pin onto the content as named: 1,000 / 4,000 / 10,000 nits, and a display block tone maps the 4,000-nit master down to its own smaller peak, both sides reading the same ruler from beat 1. On-screen title: "A delivery encoding".

---

Draft facts, for the record: PQ is SMPTE ST 2084 (published 2014),
standardising Dolby's Perceptual Quantizer work, which was designed
against Barten's model of human contrast sensitivity so that
quantisation steps stay at or below the visibility threshold across
0–10,000 cd/m². The EOTF is the rational function with constants
m1 = 0.1593017578125, m2 = 78.84375, c1 = 0.8359375, c2 = 18.8515625,
c3 = 18.6875; computed anchor points: code 0.50 ≈ 92.6 nits, code
0.75 ≈ 985 nits, code 1.0 = 10,000 nits exactly. HDR10 delivers PQ at
10 bits; Episode 14's "twelve bits, no visible banding; a power curve
would need fifteen" is the same design claim with margin, and beat 2
is worded to sit consistently with it. HDR10 masters are commonly
1,000 or 4,000 nits (MaxCLL). No graphics API offers a PQ image
format or hardware encode: Vulkan signals PQ only as a swapchain
color space (VK_COLOR_SPACE_HDR10_ST2084_EXT, Episode 16); the
encode itself is application shader code after tone mapping. None of
the constants are in the spoken text; they are on-screen material.
