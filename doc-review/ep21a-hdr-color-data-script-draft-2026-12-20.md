# Episode 21 — What is HDR Color Data? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no new narration
recorded, no clips built. Written Dec 20, 2026 as Episode A of the
Ep21 split (decision F, Dec 20, 2026; plan:
ep21-split-plan-2026-12-20.md). The produced Episode 21 of Dec 20,
2026 splits in two: this episode keeps the title, the number and
the half-float subject; the OpenEXR material becomes Episode 51,
"What is OpenEXR?", in the Image Codecs section.

Placement: Episode 21, closing the H D R section (Episodes 15–21)
after "What is VK_EXT_swapchain_colorspace?" (Episode 20), and
followed by "Display Fundamentals" (Episode 22). The closing
handoff to OpenEXR (Episode 51, in the Image Codecs section) is
by topic, never by position.

What survives from the produced episode: beats 1, 2 and 4 are the
approved narration, verbatim, with exactly two exceptions — beat
2's relative-spacing sentence adopts the fact audit's corrected
wording (below), and beat 4's last two sentences move to Episode
51's close (they set up RGBM, which now precedes OpenEXR — RGBM
is Episode 50, immediately before it), replaced here by a new
closing that hands off to the file format by topic.
Beat 3 is new: the produced beat 3 gave the G P U three sentences
before leaving for the file format; here those three sentences
stand verbatim as the beat's opening and the beat is built out to
full length around them. Roughly 71% of the narration below is the
approved text.

The audit correction (fact-check of Dec 20, 2026, shortlist #1 —
the produced episode's only imprecise claim): "the gap between
neighbours is never more than about a tenth of a percent of the
value itself" is exact across the normal range but fails in the
subnormal tail. Beat 2 below reads "across its working range, the
gap between neighbours is never more than about a tenth of a
percent of the value itself" — the audit's proposed wording,
adopted. No other audited claim is altered; the audit verified the
remaining 31 correct, and no new claim in the new beat-3 material
goes beyond the audit's own sources (scRGB's below-zero values as
extended range, per Microsoft's Advanced Color documentation and
IEC 61966-2-2 as cited in the audit; linear accumulation and the
tone-mapping wait, audit beat-3 claims #2–#3).

Continuity: the episode stays the uncompressed H D R *linear*
member of the storage family — PQ, HLG and HDR10 (Episodes 16–18)
are the non-linear encodings, RGBM and BC6H still measure
themselves against this episode's format, and neither mechanism is
explained here. Beat 3 agrees with Episode 20's beat 2 (scRGB as
floating point, no curve, below zero and above one) and with
Episode 15 (production formats store the picture as sixteen-bit
half-floats). OpenEXR is named exactly once, in the closing
handoff; its episode comes much later in the order (Episode 51).

Spoken-text rules applied: plain speakable narration, series tone.
Letter acronyms are spaced for the TTS voice ("H D R", "G P U",
"R G B A sixteen F", "sc R G B", "Open E X R"); ACES is not named
in this episode. Numbers are written the way the narrator says
them. Narration as drafted: 733 words, ≈4:57 at the series'
measured pace. Beat headers below are planning aids for this draft
only — they never reach the screen.

## Beat 1 — The Wall at One (clip: beat1.mp4)
"Start with the ordinary texture every picture so far has lived in. Eight bits per channel: two hundred and fifty-six steps, spread evenly between zero and one. For a finished picture, that is plenty. For light itself, it fails at both ends. At the top, light does not stop at one. In a linear pipeline, one is only the brightness you chose to call reference — a sun disc can sit a thousand times higher. An integer texture clips all of it to the same flat value. At the bottom, the even spacing runs out: in the shadows each step is a large fraction of the light actually there, and smooth gradients break into bands. More integer bits only move the wall: the steps stay even, wasted on the huge values and starved at the tiny ones. What light needs is a step that grows with the value it measures: precision that floats."

## Beat 2 — Anatomy of a Half Float (clip: beat2.mp4)
"So take sixteen bits and spend them differently. One bit holds the sign, five bits hold an exponent — a power of two that scales everything else — and ten bits hold the mantissa, the value's digits. That is a half float: the sixteen-bit member of the floating-point family your shaders already use at thirty-two bits. The exponent buys the range: from near zero up to sixty-five thousand, five hundred and four — about thirty stops of light. The mantissa sets the price: one thousand and twenty-four steps inside each doubling, roughly three decimal digits. But the steps are not even — and that is the right trade for light. Double the value and the step doubles with it — across its working range, the gap between neighbours is never more than about a tenth of a percent of the value itself. Fine steps in the shadows, where your eye counts every one. Coarse steps in the highlights, where a tenth of a percent is invisible. Light is measured in ratios — stops, doublings — and this number's precision works the same way."

## Beat 3 — Half Float on the G P U (clip: beat3.mp4)
"On the G P U, it is a first-class texture format — R G B A sixteen F, four half channels — sampled, filtered and blended natively by the hardware. Render into it, and brightness piles up far past one, waiting for tone mapping. It is also the sc R G B of the swapchain episode: floating point, linear, below zero and above one. That below zero is not an error: in sc R G B, a negative value is how the format names a color more saturated than its own primaries, so the range stretches in both directions. And because the values are linear, the arithmetic of rendering simply works. Light adds to light; a hundred lamps pile into one pixel; nothing clips until you decide it does. Exposure, bloom, tone mapping — the whole H D R finishing chain runs on numbers like these, in buffers like these, before a display ever sees a value. It is also why the swapchain could offer this format to the display at all: what the renderer produced is already what the display pipeline expects. The number is not an encoding the hardware has to unpack first. It is the hardware's own way of holding light."

## Beat 4 — Eight Bytes a Pixel (clip: beat4.mp4)
"None of it is free. Four channels at two bytes apiece is eight bytes a pixel — twice the ordinary eight-bit texture, and one four K frame runs about sixty-six megabytes before mipmaps. Worse, textures are not just stored; they are sampled, constantly, so the bandwidth bill comes due every frame. And the hardware has not always been willing to pay. Older and mobile G P Us lacked half-float textures outright, or would store them but not filter them, or charged so much that the budget broke anyway. That gap is where the rest of this family lives. Where half float is on offer, it is simply the answer — light, stored as light, nothing to decode. And on disk, light stored as light still needs somewhere to live. A working format is not a file: a file gets saved, shipped and archived, and opened years later by tools that have never met your renderer. Half float found that home early — a file format designed around it from the first byte, built inside a film studio. Its name is Open E X R, and it gets an episode of its own much later in this series, when the file formats get their turn. The H D R story ends with the number itself: light, stored as light."

---

Draft facts, for the record: everything carried over from the
produced episode was verified claim by claim in the Dec 20, 2026
fact audit (files/doc-review/ep21-hdr-color-data-fact-check-2026-
12-20.md): 32 claims, 31 correct, 1 imprecise — the imprecision is
beat 2's relative-spacing line, corrected in this draft with the
audit's own proposed wording ("across its working range…"; the
exact statement is that the relative step within any power-of-two
interval runs from 2^-11 up to 2^-10 ≈ 0.098% for normal values,
and degrades only in the subnormal tail below ≈6.1×10^-5, where
the OpenEXR Technical Introduction itself fences off "an
additional 10 f-stops at the low end with some loss of
precision"). The half-float parameters are IEEE 754 binary16
(1/5/10, bias 15, max 65,504, 1,024 steps per f-stop, ~30 stops of
normal range), as in the produced episode's source.md. New
material is confined to beat 3 and beat 4's close. Beat 3's new
claims: (1) scRGB's negative values extend the gamut beyond the
primaries — Microsoft's Advanced Color documentation describes the
FP16 scRGB swapchain as using values "outside the normalized
[0, 1] range," below 0 and above 1, with sRGB primaries, and
IEC 61966-2-2 defines the same extended coordinate range (audit
sources S3, S4); the narration's "more saturated than its own
primaries" is the standard plain-language form of that extension
and makes no numeric claim. (2) Linear accumulation and the
finishing chain (exposure, bloom, tone mapping over unclamped
half-float buffers) restate audit beat-3 claims #2–#3, verified
correct there. (3) "What the renderer produced is already what the
display pipeline expects" is the swapchain episode's own premise
(Episode 20: the FP16 format is both a render format and a
presentable swapchain format), restated, not extended. Beat 4's
close makes one historical claim — the file format was "designed
around it from the first byte, built inside a film studio" —
which is Episode 51's verified subject (OpenEXR Technical
Introduction: developed at Industrial Light & Magic starting in
1999 specifically as a high-dynamic-range format around 16-bit
floating-point pixel data); it is a topic handoff, and no OpenEXR
fact beyond it is asserted here.

Positional corrections (Dec 20, 2026, applying the cross-section
consistency pass): the placement note no longer says this
episode is "followed by What is OpenEXR?" — Episode 22 (Display
Fundamentals) follows; OpenEXR is Episode 51, thirty episodes
later, and the header no longer describes it as "opening the
Codecs section". The note about the moved sentences had the
RGBM direction inverted — RGBM (Episode 50) precedes OpenEXR,
not follows it. Beat 4's final sentence ("It opens the next
part of this series, and its name is Open E X R") is replaced:
the close now names OpenEXR as a much later episode's subject
and ends on the H D R section close. The continuity note's
"its episode is next" is corrected the same way. No teaching
content, facts or hedges were changed.
