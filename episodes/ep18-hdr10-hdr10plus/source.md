# Episode 18 — source note

The episode's source is the owner-approved script draft of
Dec 6, 2026 (files/doc-review/ep18-hdr10-script-draft-2026-12-06.md),
used verbatim as the narration in script.md. The episode is the
deep dive behind Episode 15's (What is HDR?) beat 5, which surveyed
static vs dynamic metadata in a single beat; it does not repeat or
contradict it. Episode 19 (What is Dolby Vision?) beat 3 leans on
this episode's HDR10+ treatment as "the open rival"; this episode
never names or explains that system — beat 4's closing lines point
at the next episode only.

Draft facts, for the record: HDR10 (formally the HDR10 Media
Profile) was announced on August 27, 2015, by the Consumer
Electronics Association (the narration uses the body's current
name, Consumer Technology Association); its static-metadata
carriage is defined in CTA-861.3 ("HDR Static Metadata Extensions,"
published as CEA-861.3 at the time). The profile fixes the recipe
the narration lists: SMPTE ST 2084 (PQ) transfer function, BT.2020
primaries, 10-bit depth, and static metadata. SMPTE standardised
the Mastering Display Color Volume metadata as ST 2086 in October
2014; it carries the mastering display's primaries
(chromaticities), white point, and maximum and minimum luminance.
MaxCLL (Maximum Content Light Level — the brightest pixel in the
content) and MaxFALL (Maximum Frame-Average Light Level — the
highest frame average) are defined in CTA-861.3 and the Blu-ray
specifications, not inside ST 2086 itself; the narration keeps them
as "the second part," matching the HDR episode's beat 5. HDR10 is
the mandatory baseline HDR format on Ultra HD Blu-ray. Tone
mapping: PQ code values decode to absolute luminance (up to 10,000
nits); a display whose peak is smaller than the master's must map
the content's range onto its own, and the static metadata supplies
the source endpoints for that mapping — the encoded pixels are
never modified. HDR10+ was announced on April 20, 2017, by Samsung
(with Amazon Video); on August 28, 2017, Samsung, Panasonic and
20th Century Fox formed HDR10+ Technologies LLC to run it as an
open, royalty-free platform. Its dynamic metadata is standardised
as SMPTE ST 2094-40; per scene (as often as every frame) it carries
the scene's maximum and average luminance, the distribution of its
brightness values, and tone-curve parameters, authored at
mastering. Backward compatibility: the HDR10+ stream is an HDR10
base (the same PQ picture and static metadata) plus the dynamic
metadata carried alongside it; an HDR10-only display ignores that
data and tone-maps from the static metadata. None of the standard
numbers are spoken as digits; the designations are carried on
screen by timed name chips (ST 2084, CTA-861.3 shown-only, ST 2086,
MaxCLL, MaxFALL, ST 2094-40).
