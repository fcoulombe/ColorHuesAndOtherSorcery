# Episode 20 — source note

The episode's source is the owner-approved script draft of
Dec 3, 2026 (files/doc-review/ep-rgbm-script-draft-2026-12-03.md),
used verbatim as the narration in script.md. The episode leans on
Episode 6 (dynamic range), Episode 8 (sRGB texture hardware decode)
and Episode 15 (HDR / PQ) and re-teaches none of them; it needs no
pointer beat — the problem it solves is stated in its own first
lines.

Draft facts, for the record: RGBE is Greg Ward's encoding from the
Radiance rendering system and its .hdr picture format — three
eight-bit mantissas and one shared exponent byte (a power of two
that scales all three channels back up at decode). RGBM replaces
the exponent with a plain multiplier and was popularised in the
mobile era (engine and SDK lightmap/probe encodings, notably
Unity's); the stored colour is the true colour divided by the
multiplier, alpha holds the multiplier itself scaled against a
maximum chosen per texture at encode time, and decode is one
multiply: colour out = stored colour x alpha x maximum. Turning
the maximum up widens the range but stretches the same 256 steps
across it (dark gradients band); turning it down keeps the steps
fine but clips bright values sooner. Because all three channels
share one multiplier, their proportions — the hue — never change.
Texture filtering averages the ENCODED values (colours and
multipliers separately), which is not the encoding of the average
light, so high-contrast edges fringe and mipmaps inherit the error
at every level; the data RGBM usually carries (lightmaps, probes,
gentle gradients) is soft, which is why the flaw is survivable.
RGBM's place: wherever the data is HDR and the hardware budget is
not — lightmaps, light probes and reflection probes, and a long
career in mobile HDR on phones/tablets whose GPUs lacked half-float
textures or charged too much for them and had no HDR block
compression at all. The hardware understands none of it: it sees an
ordinary eight-bit texture and an alpha channel; the HDR-ness is a
convention between the encoder and one multiply in the shader.
None of the bookkeeping (Ward, Radiance, Unity) is in the spoken
text except where it serves the story.
