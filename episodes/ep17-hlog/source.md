# Episode 18 — source note

The episode's source is the owner-approved script draft of
Dec 3, 2026 (files/doc-review/ep18-hlog-script-draft-2026-12-03.md),
used verbatim as the narration in script.md. The episode extends
Episode 15's (What is HDR?) survey-level introduction of HLG and
Episode 17's (What is PQ?) deep-dive on the sibling curve; it does
not repeat or contradict them. The manuscript's HDR material
supports the survey treatment; the deep-dive here follows the
draft's facts.

Draft facts, for the record: HLG (Hybrid Log-Gamma) was developed
by the BBC and NHK and is standardized alongside PQ in ITU-R
BT.2100 (it also exists as ARIB STD-B67). The transfer function is
piecewise: a square-root (gamma-family) segment for signal values
up to 0.5 and a natural-logarithm segment above, joined at the
knee — the source of "hybrid". It is scene-referred and relative:
signal is produced against a nominal 1,000-nit reference peak and
carries no luminance of its own; the display applies the OOTF,
whose system gamma is γ = 1.2 + 0.42 × log10(Lw / 1000), growing
with the display's peak luminance Lw. BT.2100 defines no metadata
for HLG — neither static nor dynamic. Backward compatibility
follows from the lower segment matching the SDR gamma-family
curve: an SDR display shows an acceptable ordinary picture, which
is a compromise rendering, not a dedicated SDR grade. In Vulkan
the HLG signal is what Episode 16's VK_COLOR_SPACE_HDR10_HLG_EXT
swapchain colour space labels. Episode 15's survey wording (BBC +
NHK; gamma shadows, log highlights; SDR backward compatible;
BT.2020 primaries, ten-bit) is preserved and extended, not
repeated verbatim. None of the constants are in the spoken text;
they are on-screen material.
