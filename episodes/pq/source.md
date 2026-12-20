# Episode 17 — source note

The episode's source is the owner-approved script draft of
Dec 3, 2026 (files/doc-review/ep17-pq-script-draft-2026-12-03.md),
used verbatim as the narration in script.md. The episode extends
Episode 15's (What is HDR?) survey-level introduction of PQ; it
does not repeat or contradict it. Episode 16's swapchain labelling
is picked up in beat 4. The manuscript's HDR material supports the
survey treatment; the deep-dive here follows the draft's facts.

Draft facts, for the record: PQ is SMPTE ST 2084 (published 2014),
standardising Dolby's Perceptual Quantizer work, which was designed
against Barten's model of human contrast sensitivity so that
quantisation steps stay at or below the visibility threshold across
0–10,000 cd/m². The EOTF is the rational function with constants
m1 = 0.1593017578125, m2 = 78.84375, c1 = 0.8359375, c2 = 18.8515625,
c3 = 18.6875; computed anchor points: code 0.50 ≈ 92.6 nits, code
0.75 ≈ 985 nits, code 1.0 = 10,000 nits exactly. HDR10 delivers PQ
at 10 bits; Episode 15's "twelve bits, no visible banding; a power
curve would need fifteen" is the same design claim with margin, and
beat 2 is worded to sit consistently with it. HDR10 masters are
commonly 1,000 or 4,000 nits (MaxCLL). No graphics API offers a PQ
image format or hardware encode: Vulkan signals PQ only as a
swapchain colour space (VK_COLOR_SPACE_HDR10_ST2084_EXT, Episode
16); the encode itself is application shader code after tone
mapping. None of the constants are in the spoken text; they are
on-screen material.
