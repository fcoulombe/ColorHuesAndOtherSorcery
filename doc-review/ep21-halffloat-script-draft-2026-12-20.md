# Episode 21 — What is HDR Color Data? — SCRIPT DRAFT (Dec 20, 2026)

Title set by the owner Dec 20, 2026 ("what is hdr color data"),
replacing the working title "What is Half Float?" — the episode is
about how HDR color data itself is stored when nothing encodes or
compresses it, with half float and OpenEXR as the core formats.

STATUS: APPROVED and PRODUCED Dec 20, 2026 (owner: "Generate the
episode"). Built end to end on the VM as
episodes/ep21-hdr-color-data/ — finals: landscape 312.33 s,
portrait 312.37 s, 8 subtitle tracks each; collected in files/out/;
see that folder's manifest.md. (Below is the original draft note.)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 to the owner's
direction of the same day: add an episode on uncompressed HDR linear
storage — the format RGBM and BC6H both measure themselves against —
with OpenEXR given a substantial, named treatment as half float's file
home.

Placement: Episode 21, immediately before "What is RGBM?". On the
owner's approval the series becomes 31 episodes and Episodes 21–30
renumber (RGBM → 22, BC6H → 23, …, Rainbow → 31); that renumber is a
separate step executed after this draft is approved, and nothing in
the narration below depends on the new number — the closing handoff
to RGBM is by topic, never by position. François asked for OpenEXR to
be treated as the core file format, not a passing mention: beat 3 is
built around it.

Continuity: the episode fills the one gap in the HDR storage family.
PQ, HLG and HDR10 (Episodes 16–18) are the uncompressed HDR
*non-linear* encodings and already sit earlier; this episode is the
uncompressed *linear* member. It agrees with Episode 20's beat 2,
where scRGB is "s R G B primaries, floating point, no curve, values
below zero and above one" — beat 3 names scRGB as this same idea at
the swapchain. It stays consistent with Episode 15, which already
says production formats like ACES store the picture as sixteen-bit
half-floats. It does NOT explain RGBM's or BC6H's mechanisms: RGBE
is named only as the shared-exponent ancestor (one sentence, no
mechanism), and BC6H is never named at all — both episodes keep
their own material.

Spoken-text rules applied: plain speakable narration, series tone.
Letter acronyms are spaced for the TTS voice ("H D R", "G P U",
"R G B M", "sc R G B"); ACES is written "Aces" because
the series says it as a word; OpenEXR is spoken "Open E X R".
Numbers are written the way the narrator says them ("sixty-five
thousand, five hundred and four"); bit-level values, the IEEE 754
name and the file-size arithmetic live in the draft facts below,
not in the spoken text. Narration as drafted: 730 words,
≈4:56 at the series' measured pace. Beat headers below are
planning aids for this draft only — they never reach the screen.

## Beat 1 — The Wall at One (clip: beat1.mp4)
"Start with the ordinary texture every picture so far has lived in. Eight bits per channel: two hundred and fifty-six steps, spread evenly between zero and one. For a finished picture, that is plenty. For light itself, it fails at both ends. At the top, light does not stop at one. In a linear pipeline, one is only the brightness you chose to call reference — a sun disc can sit a thousand times higher. An integer texture clips all of it to the same flat value. At the bottom, the even spacing runs out: in the shadows each step is a large fraction of the light actually there, and smooth gradients break into bands. More integer bits only move the wall: the steps stay even, wasted on the huge values and starved at the tiny ones. What light needs is a step that grows with the value it measures: precision that floats."

## Beat 2 — Anatomy of a Half Float (clip: beat2.mp4)
"So take sixteen bits and spend them differently. One bit holds the sign, five bits hold an exponent — a power of two that scales everything else — and ten bits hold the mantissa, the value's digits. That is a half float: the sixteen-bit member of the floating-point family your shaders already use at thirty-two bits. The exponent buys the range: from near zero up to sixty-five thousand, five hundred and four — about thirty stops of light. The mantissa sets the price: one thousand and twenty-four steps inside each doubling, roughly three decimal digits. But the steps are not even — and that is the right trade for light. Double the value and the step doubles with it — the gap between neighbours is never more than about a tenth of a percent of the value itself. Fine steps in the shadows, where your eye counts every one. Coarse steps in the highlights, where a tenth of a percent is invisible. Light is measured in ratios — stops, doublings — and this number's precision works the same way."

## Beat 3 — Where Half Float Lives (clip: beat3.mp4)
"On the G P U, it is a first-class texture format — R G B A sixteen F, four half channels — sampled, filtered and blended natively by the hardware. Render into it, and brightness piles up far past one, waiting for tone mapping. It is also the sc R G B of the swapchain episode: floating point, linear, below zero and above one. On disk, half float has a home that was designed around it: Open E X R. Industrial Light and Magic built the format for movie production, and released it as open source in two thousand and three. Half is a native pixel type in the format, next to thirty-two-bit float for the channels that need more, like depth. And a file is not limited to four channels: it carries as many named channels as the work needs — depth, motion vectors, mattes — with compression that is mostly lossless. Why build a file format around a sixteen-bit float? Because film needed both ends at once: the range of scanned film and rendered light, with fine steps where the eye looks for them. It became the standard H D R file of film and visual effects — and it is where Aces keeps its production images: half floats, in E X R files. The instinct is older than half float, though: years earlier, the Radiance format was already sharing one exponent across three color channels. Remember that shape. It comes back."

## Beat 4 — Eight Bytes a Pixel (clip: beat4.mp4)
"None of it is free. Four channels at two bytes apiece is eight bytes a pixel — twice the ordinary eight-bit texture, and one four K frame runs about sixty-six megabytes before mipmaps. Worse, textures are not just stored; they are sampled, constantly, so the bandwidth bill comes due every frame. And the hardware has not always been willing to pay. Older and mobile G P Us lacked half-float textures outright, or would store them but not filter them, or charged so much that the budget broke anyway. That gap is where the rest of this family lives. Where half float is on offer, it is simply the answer — light, stored as light, nothing to decode. Where it is not — where all the hardware gives you is an ordinary eight-bit texture and an alpha channel — you smuggle the range through instead. And that is where R G B M comes in."

---

Draft facts, for the record: a half float is IEEE 754 binary16 —
1 sign bit, 5 exponent bits (bias 15), 10 mantissa bits. Largest
finite value 65,504; smallest positive normal 2^-14 ≈ 0.000061;
neighbouring values near 1.0 are 2^-10 ≈ 0.001 apart, so the
relative step is never worse than about 0.1% of the value — the
narration's "about a tenth of a percent". Ten mantissa bits give
1,024 representable steps per power-of-two interval, i.e. per
f-stop; the OpenEXR Technical Introduction (openexr.com) puts the
16-bit float range at 10^9, "30 f-stops without loss of precision,
and an additional 10 f-stops at the low end with some loss of
precision" (the subnormal tail) — the narration's "about thirty
stops". RGBA16F is 4 channels × 2 bytes = 8 bytes per pixel, twice
RGBA8's 4 bytes; a 3840 × 2160 frame at 8 bytes per pixel is
66,355,200 bytes ≈ 66 megabytes, before mipmaps. OpenEXR facts are
from the same Technical Introduction: developed at Industrial
Light & Magic starting in 1999 for digital visual effects
production and released as an open-source library in early 2003;
channel data types are HALF (16-bit float, "for regular image
data"), FLOAT (32-bit, "used where the range or precision of
16-bit is not sufficient, for example depth") and UINT; an image
"can contain an arbitrary number and combination of image
channels"; and "most of the available compression methods are
lossless" — all as the narration states them. ACES2065-1, the
ACES working encoding, is specified as 16-bit half-float data in
OpenEXR files (SMPTE ST 2065-4, the ACES container), which is
also what Episode 15 already tells the viewer. Radiance's RGBE —
three 8-bit mantissa bytes sharing one 8-bit exponent byte — dates
to Greg Ward's Radiance system in the late 1980s; the RGBM episode
takes up RGBE's mechanism in its own beat 2, so this draft names
the shape and stops. The beat-4 hardware history mirrors the RGBM
episode's own beat 4 ("G P Us lacked half-float textures, or
charged too much for them"); the "store but not filter" case is
the mobile-era split between half-float storage and half-float
linear filtering support. None of the bit layouts, standard names
or arithmetic above are in the spoken text beyond what the
narration itself states; they are bookkeeping for production.
